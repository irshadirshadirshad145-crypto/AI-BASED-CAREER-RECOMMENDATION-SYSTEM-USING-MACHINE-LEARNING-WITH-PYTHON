import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import express from 'express';
import { createServer as createViteServer } from 'vite';
import type { ModelArtifactSummary, PredictionResponse, StudentAssessmentInput } from './src/types/career.ts';
import { runExportedRandomForest } from './src/utils/fallbackForest.ts';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const PYTHON_PROJECT_DIR = path.resolve(__dirname, 'career_recommendation_system');
const CHARTS_DIR = path.resolve(PYTHON_PROJECT_DIR, 'charts');
const PREDICT_CLI_PATH = path.resolve(PYTHON_PROJECT_DIR, 'predict_cli.py');
const ARTIFACT_JSON_PATH = path.resolve(__dirname, 'src', 'data', 'trainedModelArtifact.json');

const ALLOWED_PROJECT_FILES: Record<string, { description: string; binary: boolean }> = {
  'app.py': { description: 'Complete 5-page Streamlit web application', binary: false },
  'train_model.py': { description: 'Scikit-learn Random Forest training, evaluation & Joblib export pipeline', binary: false },
  'preprocessing.py': { description: 'Data cleaning, missing-value imputation, validation & feature encoder', binary: false },
  'career_data.py': { description: 'Career profiles separating job-market requirements from educational suggestions', binary: false },
  'build_dataset.py': { description: 'Realistic student dataset generator script', binary: false },
  'predict_cli.py': { description: 'Joblib model.pkl JSON inference & Matplotlib chart renderer', binary: false },
  'test_scenarios.py': { description: 'Automated test suite covering all 6 verification scenarios', binary: false },
  'dataset.csv': { description: 'Student career recommendation dataset (1,662 rows)', binary: false },
  'model.pkl': { description: 'Trained Scikit-learn Random Forest Classifier saved via Joblib', binary: true },
  'requirements.txt': { description: 'Python dependencies (Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn, Streamlit, Joblib)', binary: false },
  'README.md': { description: 'Setup, training, testing, and Streamlit launch documentation', binary: false },
};

const ALLOWED_CHARTS = new Set([
  'career_distribution.png',
  'confusion_matrix.png',
  'feature_importance.png',
  'model_metrics.png',
]);

function loadArtifactSummary(): ModelArtifactSummary {
  const raw = fs.readFileSync(ARTIFACT_JSON_PATH, 'utf-8');
  return JSON.parse(raw) as ModelArtifactSummary;
}

function invokePythonPredict(payload: StudentAssessmentInput): Promise<PredictionResponse | null> {
  return new Promise((resolve) => {
    if (!fs.existsSync(PREDICT_CLI_PATH)) {
      resolve(null);
      return;
    }

    const child = spawn('python3', [PREDICT_CLI_PATH], {
      cwd: PYTHON_PROJECT_DIR,
      shell: false,
      stdio: ['pipe', 'pipe', 'pipe'],
    });

    let stdout = '';
    let settled = false;

    const timer = setTimeout(() => {
      if (!settled) {
        settled = true;
        child.kill('SIGKILL');
        resolve(null);
      }
    }, 12000);

    child.stdout.on('data', (chunk: Buffer) => {
      stdout += chunk.toString('utf-8');
    });

    child.on('error', () => {
      if (!settled) {
        settled = true;
        clearTimeout(timer);
        resolve(null);
      }
    });

    child.on('close', (code) => {
      if (settled) return;
      settled = true;
      clearTimeout(timer);
      if (code !== 0 || !stdout.trim()) {
        resolve(null);
        return;
      }
      try {
        const parsed = JSON.parse(stdout) as PredictionResponse;
        resolve(parsed);
      } catch {
        resolve(null);
      }
    });

    child.stdin.write(JSON.stringify(payload));
    child.stdin.end();
  });
}

function sanitizeInputPayload(body: unknown): StudentAssessmentInput {
  const obj = typeof body === 'object' && body !== null ? (body as Record<string, unknown>) : {};
  const rawResponses =
    typeof obj.responses === 'object' && obj.responses !== null
      ? (obj.responses as Record<string, unknown>)
      : {};

  const toStringList = (val: unknown): string[] =>
    Array.isArray(val) ? val.filter((v): v is string => typeof v === 'string').slice(0, 40) : [];

  const toStr = (val: unknown, maxLen = 80): string =>
    typeof val === 'string' ? val.slice(0, maxLen) : '';

  const toRating = (val: unknown): number | null => {
    if (typeof val === 'number' && Number.isFinite(val) && val >= 1 && val <= 5) {
      return Math.round(val);
    }
    return null;
  };

  return {
    student_name: toStr(obj.student_name, 120),
    education_qualification: toStr(obj.education_qualification),
    degree_department: toStr(obj.degree_department),
    technical_skills: toStringList(obj.technical_skills),
    programming_knowledge: toStr(obj.programming_knowledge, 40),
    soft_skills: toStringList(obj.soft_skills),
    areas_of_interest: toStringList(obj.areas_of_interest),
    favourite_subjects: toStringList(obj.favourite_subjects),
    preferred_work_type: toStr(obj.preferred_work_type),
    responses: {
      q01_most_confident_skill: toStr(rawResponses.q01_most_confident_skill),
      q02_python_comfort: toRating(rawResponses.q02_python_comfort),
      q03_sql_familiarity: toRating(rawResponses.q03_sql_familiarity),
      q04_excel_comfort: toRating(rawResponses.q04_excel_comfort),
      q05_ml_algorithms: toStr(rawResponses.q05_ml_algorithms),
      q06_web_basics_familiarity: toRating(rawResponses.q06_web_basics_familiarity),
      q07_react_node_dev: toStr(rawResponses.q07_react_node_dev),
      q08_java_cpp_comfort: toRating(rawResponses.q08_java_cpp_comfort),
      q09_git_familiarity: toRating(rawResponses.q09_git_familiarity),
      q10_improve_next: toStringList(rawResponses.q10_improve_next),
      q11_enjoyed_work_type: toStr(rawResponses.q11_enjoyed_work_type),
      q12_team_vs_independent: toStr(rawResponses.q12_team_vs_independent),
      q13_core_activity_pref: toStr(rawResponses.q13_core_activity_pref),
      q14_technical_problem_solving: toRating(rawResponses.q14_technical_problem_solving),
      q15_practical_vs_research: toStr(rawResponses.q15_practical_vs_research),
      q16_problem_solving_conf: toRating(rawResponses.q16_problem_solving_conf),
      q17_analytical_thinking: toRating(rawResponses.q17_analytical_thinking),
      q18_tech_communication: toRating(rawResponses.q18_tech_communication),
      q19_creativity_rating: toRating(rawResponses.q19_creativity_rating),
      q20_leadership_comfort: toRating(rawResponses.q20_leadership_comfort),
      q21_team_collaboration: toRating(rawResponses.q21_team_collaboration),
      q22_attention_to_detail: toRating(rawResponses.q22_attention_to_detail),
      q23_top_tech_domain: toStr(rawResponses.q23_top_tech_domain),
      q24_ai_ml_interest: toRating(rawResponses.q24_ai_ml_interest),
      q25_data_viz_interest: toRating(rawResponses.q25_data_viz_interest),
      q26_web_mobile_interest: toRating(rawResponses.q26_web_mobile_interest),
      q27_sec_cloud_devops_interest: toStringList(rawResponses.q27_sec_cloud_devops_interest),
      q28_favourite_subject_top: toStr(rawResponses.q28_favourite_subject_top),
      q29_subject_cluster_pref: toStr(rawResponses.q29_subject_cluster_pref),
      q30_career_field_explore: toStringList(rawResponses.q30_career_field_explore),
    },
  };
}

async function startServer() {
  const app = express();
  app.use(express.json({ limit: '64kb' }));

  const cachedArtifact = loadArtifactSummary();
  const publicModelInfo: ModelArtifactSummary = {
    ...cachedArtifact,
    fallback_forest_trees: undefined,
  };

  app.get('/api/model-info', (_req, res) => {
    res.json(publicModelInfo);
  });

  app.post('/api/predict', async (req, res) => {
    const cleanedPayload = sanitizeInputPayload(req.body);
    const pythonResult = await invokePythonPredict(cleanedPayload);

    if (pythonResult) {
      if (!pythonResult.ok) {
        res.status(400).json(pythonResult);
        return;
      }
      res.json(pythonResult);
      return;
    }

    // Exact fallback over exported Scikit-learn decision trees if Python runtime is unavailable
    const fallbackResult = runExportedRandomForest(cleanedPayload, cachedArtifact);
    if (!fallbackResult.ok) {
      res.status(400).json(fallbackResult);
      return;
    }
    res.json(fallbackResult);
  });

  app.get('/api/charts/:chartName', (req, res) => {
    const chartName = req.params.chartName;
    if (!ALLOWED_CHARTS.has(chartName)) {
      res.status(404).json({ error: 'Chart not found' });
      return;
    }
    const resolved = path.resolve(CHARTS_DIR, chartName);
    if (!resolved.startsWith(CHARTS_DIR + path.sep) || !fs.existsSync(resolved)) {
      res.status(404).json({ error: 'Chart asset unavailable' });
      return;
    }
    res.sendFile(resolved);
  });

  app.get('/api/project-files', (_req, res) => {
    const files = Object.entries(ALLOWED_PROJECT_FILES).map(([name, meta]) => {
      const resolved = path.resolve(PYTHON_PROJECT_DIR, name);
      const exists = resolved.startsWith(PYTHON_PROJECT_DIR + path.sep) && fs.existsSync(resolved);
      const sizeBytes = exists ? fs.statSync(resolved).size : 0;
      return {
        name,
        description: meta.description,
        binary: meta.binary,
        sizeBytes,
      };
    });
    res.json({ directory: 'career_recommendation_system/', files });
  });

  app.get('/api/project-files/:filename', (req, res) => {
    const filename = req.params.filename;
    const meta = ALLOWED_PROJECT_FILES[filename];
    if (!meta) {
      res.status(404).json({ error: 'File not found' });
      return;
    }
    const resolved = path.resolve(PYTHON_PROJECT_DIR, filename);
    if (!resolved.startsWith(PYTHON_PROJECT_DIR + path.sep) || !fs.existsSync(resolved)) {
      res.status(404).json({ error: 'File unavailable on disk' });
      return;
    }

    if (req.query.download === '1') {
      res.download(resolved, filename);
      return;
    }

    if (meta.binary) {
      const stat = fs.statSync(resolved);
      res.json({
        name: filename,
        binary: true,
        sizeBytes: stat.size,
        content: `Binary Joblib artifact (${(stat.size / 1024).toFixed(1)} KB).\nLoad in Python using:\n\nimport joblib\nbundle = joblib.load("model.pkl")\nmodel = bundle["model"]`,
      });
      return;
    }

    const fullText = fs.readFileSync(resolved, 'utf-8');
    // For dataset.csv preview, cap inline viewer to first 120 lines while download returns full file
    const content =
      filename === 'dataset.csv'
        ? fullText.split('\n').slice(0, 121).join('\n') +
          `\n\n# ... Showing first 120 rows of ${fullText.split('\n').length - 1} total rows. Click "Download File" for the full CSV.`
        : fullText;

    res.json({
      name: filename,
      binary: false,
      sizeBytes: Buffer.byteLength(fullText, 'utf-8'),
      content,
    });
  });

  if (process.env.NODE_ENV !== 'production') {
    const vite = await createViteServer({
      server: { middlewareMode: true },
      appType: 'spa',
    });
    app.use(vite.middlewares);
  } else {
    const distDir = path.resolve(__dirname, 'dist');
    app.use(express.static(distDir));
    app.get('*', (_req, res) => {
      res.sendFile(path.join(distDir, 'index.html'));
    });
  }

  const port = Number(process.env.PORT) || 3000;
  app.listen(port, '0.0.0.0', () => {
    console.log(`Career Recommendation System server running at http://0.0.0.0:${port}`);
  });
}

startServer();
