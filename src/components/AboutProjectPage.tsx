import { useEffect, useState } from 'react';
import { Check, Copy, Download, FileCode2, FolderOpen } from 'lucide-react';
import type { ModelArtifactSummary, ProjectFileDescriptor } from '../types/career';

interface AboutProjectPageProps {
  modelInfo: ModelArtifactSummary;
}

export function AboutProjectPage({ modelInfo }: AboutProjectPageProps) {
  const [files, setFiles] = useState<ProjectFileDescriptor[]>([]);
  const [selectedFile, setSelectedFile] = useState<string>('app.py');
  const [fileContent, setFileContent] = useState<string>('');
  const [loadingFile, setLoadingFile] = useState<boolean>(false);
  const [copiedCmd, setCopiedCmd] = useState<boolean>(false);
  const [cmImgFailed, setCmImgFailed] = useState<boolean>(false);
  const [fiImgFailed, setFiImgFailed] = useState<boolean>(false);

  const { metrics, dataset_summary, feature_importances } = modelInfo;
  const cleaning = dataset_summary.cleaning_report;

  useEffect(() => {
    let active = true;
    fetch('/api/project-files')
      .then((res) => (res.ok ? res.json() : Promise.reject(new Error('Failed'))))
      .then((data: { files: ProjectFileDescriptor[] }) => {
        if (active && Array.isArray(data.files)) {
          setFiles(data.files);
        }
      })
      .catch(() => {});
    return () => {
      active = false;
    };
  }, []);

  useEffect(() => {
    let active = true;
    setLoadingFile(true);
    fetch(`/api/project-files/${encodeURIComponent(selectedFile)}`)
      .then((res) => (res.ok ? res.json() : Promise.reject(new Error('Failed'))))
      .then((data: { content: string }) => {
        if (active) {
          setFileContent(data.content ?? '');
        }
      })
      .catch(() => {
        if (active) setFileContent('Unable to load file preview.');
      })
      .finally(() => {
        if (active) setLoadingFile(false);
      });
    return () => {
      active = false;
    };
  }, [selectedFile]);

  const runCommands = `cd career_recommendation_system
pip install -r requirements.txt
python train_model.py
python test_scenarios.py
streamlit run app.py`;

  const handleCopyCommands = async () => {
    try {
      await navigator.clipboard.writeText(runCommands);
      setCopiedCmd(true);
      setTimeout(() => setCopiedCmd(false), 2000);
    } catch {
      // Clipboard may be unavailable inside restricted iframes
    }
  };

  return (
    <div className="space-y-7">
      {/* Dark Navy Header */}
      <section className="rounded-xl bg-[#0B132B] px-7 py-6 text-white border border-slate-800">
        <p className="text-xs font-medium text-purple-300">
          Python · Pandas · NumPy · Scikit-learn · Matplotlib · Seaborn · Streamlit · Joblib
        </p>
        <h1 className="mt-2 font-display text-2xl sm:text-3xl font-bold tracking-tight text-white">
          About Project & Machine Learning Evaluation
        </h1>
        <p className="mt-2 text-sm text-slate-300 max-w-3xl leading-relaxed">
          Complete transparency into the Random Forest training pipeline, data cleaning statistics,
          held-out test metrics, Seaborn/Matplotlib diagnostic plots, and the full downloadable
          Python & Streamlit source project.
        </p>
      </section>

      {/* Evaluation Metrics Strip */}
      <section className="grid grid-cols-2 lg:grid-cols-5 gap-4">
        <div className="rounded-xl bg-white border border-slate-200 p-5">
          <p className="text-xs text-slate-500 font-medium">Test Accuracy</p>
          <p className="mt-1.5 font-display text-2xl font-bold text-[#6D28D9] tabular-nums">
            {(metrics.accuracy * 100).toFixed(2)}%
          </p>
        </div>
        <div className="rounded-xl bg-white border border-slate-200 p-5">
          <p className="text-xs text-slate-500 font-medium">Precision (Weighted)</p>
          <p className="mt-1.5 font-display text-2xl font-bold text-[#0B132B] tabular-nums">
            {(metrics.precision_weighted * 100).toFixed(2)}%
          </p>
        </div>
        <div className="rounded-xl bg-white border border-slate-200 p-5">
          <p className="text-xs text-slate-500 font-medium">Recall (Weighted)</p>
          <p className="mt-1.5 font-display text-2xl font-bold text-[#0B132B] tabular-nums">
            {(metrics.recall_weighted * 100).toFixed(2)}%
          </p>
        </div>
        <div className="rounded-xl bg-white border border-slate-200 p-5">
          <p className="text-xs text-slate-500 font-medium">F1-Score (Weighted)</p>
          <p className="mt-1.5 font-display text-2xl font-bold text-[#0B132B] tabular-nums">
            {(metrics.f1_weighted * 100).toFixed(2)}%
          </p>
        </div>
        <div className="rounded-xl bg-white border border-slate-200 p-5 col-span-2 lg:col-span-1">
          <p className="text-xs text-slate-500 font-medium">5-Fold CV Accuracy</p>
          <p className="mt-1.5 font-display text-2xl font-bold text-[#0B132B] tabular-nums">
            {(metrics.cv_accuracy_mean * 100).toFixed(1)}%
          </p>
        </div>
      </section>

      {/* Diagnostic Visualizations: Seaborn Confusion Matrix + Matplotlib Feature Importance */}
      <section className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="rounded-xl bg-white border border-slate-200 p-6">
          <div className="pb-4 border-b border-slate-100">
            <h2 className="font-display text-lg font-bold text-[#0B132B]">
              Confusion Matrix (Seaborn Heatmap)
            </h2>
            <p className="text-xs text-slate-500 mt-0.5">
              Actual vs. predicted career labels on the held-out {metrics.test_samples}-sample test split.
            </p>
          </div>
          <div className="mt-4">
            {!cmImgFailed ? (
              <img
                src="/api/charts/confusion_matrix.png"
                alt="Seaborn confusion matrix heatmap of Random Forest predictions"
                referrerPolicy="no-referrer"
                onError={() => setCmImgFailed(true)}
                className="w-full h-auto rounded-lg"
              />
            ) : (
              <p className="text-xs text-slate-500 py-8 text-center">
                Confusion matrix chart generated at career_recommendation_system/charts/confusion_matrix.png
              </p>
            )}
          </div>
        </div>

        <div className="rounded-xl bg-white border border-slate-200 p-6">
          <div className="pb-4 border-b border-slate-100">
            <h2 className="font-display text-lg font-bold text-[#0B132B]">
              Top Feature Importances (Matplotlib)
            </h2>
            <p className="text-xs text-slate-500 mt-0.5">
              Most influential encoded skills, work styles, and subjects learned by the {metrics.n_estimators}-tree forest.
            </p>
          </div>
          <div className="mt-4">
            {!fiImgFailed ? (
              <img
                src="/api/charts/feature_importance.png"
                alt="Matplotlib horizontal bar chart of top 15 Random Forest feature importances"
                referrerPolicy="no-referrer"
                onError={() => setFiImgFailed(true)}
                className="w-full h-auto rounded-lg"
              />
            ) : (
              <div className="space-y-2 py-2">
                {feature_importances.slice(0, 12).map((feat) => (
                  <div key={feat.feature} className="flex items-center justify-between text-xs py-1 border-b border-slate-100">
                    <span className="text-slate-700">{feat.label}</span>
                    <span className="font-mono tabular-nums text-[#6D28D9] font-semibold">
                      {(feat.importance * 100).toFixed(2)}%
                    </span>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      </section>

      {/* Per-Class Classification Report Table & Data Cleaning Audit */}
      <section className="rounded-xl bg-white border border-slate-200 p-6 space-y-5">
        <div className="flex flex-wrap items-baseline justify-between gap-2 pb-4 border-b border-slate-100">
          <div>
            <h2 className="font-display text-lg font-bold text-[#0B132B]">
              Per-Class Classification Report
            </h2>
            <p className="text-xs text-slate-500 mt-0.5">
              Data cleaning: {cleaning.initial_rows} raw rows → {cleaning.final_rows} unique cleaned rows ·{' '}
              {cleaning.total_missing_cells_handled} missing cells imputed · {cleaning.duplicates_removed} duplicate rows removed.
            </p>
          </div>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse text-sm">
            <thead>
              <tr className="border-b border-slate-200 text-xs font-semibold text-slate-500">
                <th className="py-2.5 pr-4">Career Category</th>
                <th className="py-2.5 px-4 text-right">Precision</th>
                <th className="py-2.5 px-4 text-right">Recall</th>
                <th className="py-2.5 px-4 text-right">F1-Score</th>
                <th className="py-2.5 pl-4 text-right">Test Support</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {metrics.per_class.map((row) => (
                <tr key={row.career} className="hover:bg-slate-50/70 transition-colors">
                  <td className="py-2.5 pr-4 font-medium text-[#0B132B]">{row.career}</td>
                  <td className="py-2.5 px-4 text-right font-mono tabular-nums text-slate-700">
                    {(row.precision * 100).toFixed(1)}%
                  </td>
                  <td className="py-2.5 px-4 text-right font-mono tabular-nums text-slate-700">
                    {(row.recall * 100).toFixed(1)}%
                  </td>
                  <td className="py-2.5 px-4 text-right font-mono tabular-nums font-semibold text-[#6D28D9]">
                    {(row.f1_score * 100).toFixed(1)}%
                  </td>
                  <td className="py-2.5 pl-4 text-right font-mono tabular-nums text-slate-600">
                    {row.support}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>

      {/* Complete Python & Streamlit Project Explorer */}
      <section className="rounded-xl bg-white border border-slate-200 p-6 space-y-5">
        <div className="flex flex-wrap items-start justify-between gap-4 pb-4 border-b border-slate-100">
          <div>
            <h2 className="font-display text-lg font-bold text-[#0B132B]">
              Python & Streamlit Project Deliverable
            </h2>
            <p className="text-xs text-slate-500 mt-0.5">
              Inspect or download every source file inside{' '}
              <code className="font-mono text-[#6D28D9]">career_recommendation_system/</code>, including the trained Joblib{' '}
              <code className="font-mono text-[#6D28D9]">model.pkl</code>.
            </p>
          </div>
          <a
            href={`/api/project-files/${encodeURIComponent(selectedFile)}?download=1`}
            download={selectedFile}
            className="inline-flex items-center gap-2 rounded-lg bg-[#6D28D9] px-4 py-2 text-xs font-semibold text-white hover:bg-[#5B21B6] transition-colors whitespace-nowrap shrink-0"
          >
            <Download className="h-3.5 w-3.5" />
            <span>Download {selectedFile}</span>
          </a>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-12 gap-5">
          {/* File List */}
          <div className="lg:col-span-4 space-y-1">
            <div className="flex items-center gap-2 px-3 py-2 text-xs font-semibold text-slate-500">
              <FolderOpen className="h-4 w-4 text-[#6D28D9]" />
              <span className="font-mono">career_recommendation_system/</span>
            </div>
            {files.map((file) => {
              const active = file.name === selectedFile;
              return (
                <button
                  key={file.name}
                  type="button"
                  onClick={() => setSelectedFile(file.name)}
                  className={`w-full flex items-center justify-between gap-2 rounded-lg px-3 py-2 text-left text-xs transition-colors ${
                    active
                      ? 'bg-[#F5F3FF] text-[#4C1D95] font-semibold'
                      : 'text-slate-700 hover:bg-slate-50'
                  }`}
                >
                  <span className="flex items-center gap-2 min-w-0">
                    <FileCode2 className="h-3.5 w-3.5 shrink-0 text-slate-400" />
                    <span className="font-mono truncate">{file.name}</span>
                  </span>
                  <span className="font-mono text-[11px] text-slate-400 tabular-nums shrink-0">
                    {file.sizeBytes >= 1024
                      ? `${(file.sizeBytes / 1024).toFixed(1)} KB`
                      : `${file.sizeBytes} B`}
                  </span>
                </button>
              );
            })}
          </div>

          {/* Code / File Viewer */}
          <div className="lg:col-span-8 flex flex-col">
            <div className="flex items-center justify-between rounded-t-lg bg-[#0B132B] px-4 py-2.5 text-xs text-slate-300">
              <span className="font-mono text-white">{selectedFile}</span>
              <span className="text-slate-400 truncate max-w-xs">
                {files.find((f) => f.name === selectedFile)?.description ?? ''}
              </span>
            </div>
            <pre className="flex-1 max-h-[420px] overflow-auto rounded-b-lg bg-[#0F172A] p-4 text-xs leading-relaxed text-slate-200 font-mono">
              {loadingFile ? 'Loading file contents…' : fileContent}
            </pre>
          </div>
        </div>

        {/* Local Streamlit Run Commands */}
        <div className="pt-4 border-t border-slate-100">
          <div className="flex items-center justify-between gap-2 mb-2">
            <h3 className="text-sm font-bold text-[#0B132B]">
              Run Locally with Python & Streamlit
            </h3>
            <button
              type="button"
              onClick={handleCopyCommands}
              className="inline-flex items-center gap-1.5 rounded-md border border-slate-200 px-3 py-1.5 text-xs font-medium text-slate-700 hover:bg-slate-50 transition-colors whitespace-nowrap"
            >
              {copiedCmd ? (
                <>
                  <Check className="h-3.5 w-3.5 text-emerald-600" />
                  <span>Copied</span>
                </>
              ) : (
                <>
                  <Copy className="h-3.5 w-3.5" />
                  <span>Copy Commands</span>
                </>
              )}
            </button>
          </div>
          <pre className="rounded-lg bg-[#0B132B] p-4 text-xs text-slate-200 font-mono overflow-x-auto leading-relaxed">
            {runCommands}
          </pre>
        </div>
      </section>
    </div>
  );
}
