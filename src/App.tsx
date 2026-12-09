import { useEffect, useState } from 'react';
import { ArrowRight, Menu } from 'lucide-react';
import { AboutProjectPage } from './components/AboutProjectPage';
import { AssessmentPage } from './components/AssessmentPage';
import { CareerDetailsPage } from './components/CareerDetailsPage';
import { HomePage } from './components/HomePage';
import { RecommendationsDashboard } from './components/RecommendationsDashboard';
import { Sidebar } from './components/Sidebar';
import trainedArtifactData from './data/trainedModelArtifact.json';
import type {
  ModelArtifactSummary,
  PageRoute,
  PredictionResponse,
  StudentAssessmentInput,
} from './types/career';
import { runExportedRandomForest } from './utils/fallbackForest';

const PROGRESS_STORAGE_KEY = 'career_ml_learning_progress_v1';

const PAGE_LABELS: Record<PageRoute, string> = {
  home: 'Overview',
  assessment: 'Student Assessment',
  recommendations: 'Career Recommendations & Dashboard',
  details: 'Career Details',
  about: 'About Project & ML Evaluation',
};

const BUNDLED_ARTIFACT = trainedArtifactData as unknown as ModelArtifactSummary;

export default function App() {
  const [activePage, setActivePage] = useState<PageRoute>('home');
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const [modelInfo, setModelInfo] = useState<ModelArtifactSummary>(BUNDLED_ARTIFACT);
  const [prediction, setPrediction] = useState<PredictionResponse | null>(null);
  const [selectedCareerDetail, setSelectedCareerDetail] = useState<string>(
    BUNDLED_ARTIFACT.classes[0] ?? 'Data Analyst',
  );
  const [learningProgress, setLearningProgress] = useState<
    Record<string, Record<number, boolean>>
  >(() => {
    try {
      const saved = window.localStorage.getItem(PROGRESS_STORAGE_KEY);
      return saved ? (JSON.parse(saved) as Record<string, Record<number, boolean>>) : {};
    } catch {
      return {};
    }
  });

  useEffect(() => {
    fetch('/api/model-info')
      .then((res) => (res.ok ? res.json() : null))
      .then((data: ModelArtifactSummary | null) => {
        if (data && data.metrics && data.career_profiles) {
          setModelInfo((prev) => ({
            ...data,
            fallback_forest_trees: prev.fallback_forest_trees,
          }));
        }
      })
      .catch(() => {
        // Bundled trained artifact remains active
      });
  }, []);

  useEffect(() => {
    try {
      window.localStorage.setItem(PROGRESS_STORAGE_KEY, JSON.stringify(learningProgress));
    } catch {
      // Ignore storage quota restrictions
    }
  }, [learningProgress]);

  const handleToggleRoadmapStep = (career: string, stepIndex: number) => {
    setLearningProgress((prev) => {
      const currentCareer = prev[career] ?? {};
      return {
        ...prev,
        [career]: {
          ...currentCareer,
          [stepIndex]: !currentCareer[stepIndex],
        },
      };
    });
  };

  const handleSubmitAssessment = async (
    payload: StudentAssessmentInput,
  ): Promise<{ ok: boolean; errors?: string[] }> => {
    try {
      const res = await fetch('/api/predict', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      });
      const data = (await res.json()) as PredictionResponse;

      if (!res.ok || !data.ok) {
        return { ok: false, errors: data.errors ?? ['Validation failed. Please review your inputs.'] };
      }

      setPrediction(data);
      if (data.top_recommendations && data.top_recommendations.length > 0) {
        setSelectedCareerDetail(data.top_recommendations[0].career);
      }
      setActivePage('recommendations');
      window.scrollTo({ top: 0, behavior: 'smooth' });
      return { ok: true };
    } catch {
      // Fallback to exported Scikit-learn decision trees if API is unreachable
      const localResult = runExportedRandomForest(payload, BUNDLED_ARTIFACT);
      if (!localResult.ok) {
        return { ok: false, errors: localResult.errors };
      }
      setPrediction(localResult);
      if (localResult.top_recommendations && localResult.top_recommendations.length > 0) {
        setSelectedCareerDetail(localResult.top_recommendations[0].career);
      }
      setActivePage('recommendations');
      window.scrollTo({ top: 0, behavior: 'smooth' });
      return { ok: true };
    }
  };

  return (
    <div className="min-h-screen bg-[#F4F6FA] text-slate-900">
      <Sidebar
        activePage={activePage}
        onNavigate={(page) => {
          setActivePage(page);
          window.scrollTo({ top: 0, behavior: 'smooth' });
        }}
        hasPrediction={Boolean(prediction?.ok)}
        metrics={modelInfo.metrics}
        mobileOpen={mobileMenuOpen}
        onCloseMobile={() => setMobileMenuOpen(false)}
      />

      <div className="lg:pl-64 flex min-h-screen flex-col">
        {/* Clean Contextual Top Bar (Breadcrumb left, 1 primary CTA right) */}
        <header className="sticky top-0 z-20 flex h-16 items-center justify-between gap-4 border-b border-slate-200 bg-white/95 backdrop-blur-xs px-4 sm:px-8">
          <div className="flex items-center gap-3 min-w-0">
            <button
              type="button"
              onClick={() => setMobileMenuOpen(true)}
              aria-label="Open navigation menu"
              className="lg:hidden rounded-lg p-2 text-slate-600 hover:bg-slate-100 hover:text-slate-900"
            >
              <Menu className="h-5 w-5" />
            </button>
            <nav aria-label="Breadcrumb" className="flex items-center gap-2 text-sm min-w-0">
              <span className="hidden sm:inline text-slate-500 whitespace-nowrap">
                Career Recommendation System
              </span>
              <span className="hidden sm:inline text-slate-300" aria-hidden="true">
                /
              </span>
              <span className="font-display font-semibold text-[#0B132B] truncate">
                {PAGE_LABELS[activePage]}
              </span>
            </nav>
          </div>

          <div className="shrink-0">
            {activePage !== 'assessment' ? (
              <button
                type="button"
                onClick={() => {
                  setActivePage('assessment');
                  window.scrollTo({ top: 0, behavior: 'smooth' });
                }}
                className="inline-flex items-center gap-2 rounded-lg bg-[#6D28D9] px-4 py-2 text-xs font-semibold text-white hover:bg-[#5B21B6] transition-colors whitespace-nowrap shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#6D28D9]"
              >
                <span>{prediction?.ok ? 'New Assessment' : 'Start Assessment'}</span>
                <ArrowRight className="h-3.5 w-3.5" />
              </button>
            ) : (
              <button
                type="button"
                onClick={() => setActivePage('home')}
                className="rounded-lg border border-slate-200 px-3.5 py-2 text-xs font-medium text-slate-700 hover:bg-slate-50 transition-colors whitespace-nowrap shrink-0"
              >
                Back to Overview
              </button>
            )}
          </div>
        </header>

        {/* Main Workspace Canvas */}
        <main className="flex-1 mx-auto w-full max-w-[1220px] px-4 sm:px-8 py-7">
          {activePage === 'home' && (
            <HomePage
              modelInfo={modelInfo}
              onNavigate={(page) => {
                setActivePage(page);
                window.scrollTo({ top: 0, behavior: 'smooth' });
              }}
              onSelectCareerDetail={(career) => setSelectedCareerDetail(career)}
            />
          )}

          {activePage === 'assessment' && (
            <AssessmentPage
              options={modelInfo.options}
              onSubmitAssessment={handleSubmitAssessment}
            />
          )}

          {activePage === 'recommendations' && (
            <RecommendationsDashboard
              prediction={prediction}
              modelInfo={modelInfo}
              learningProgress={learningProgress}
              onToggleRoadmapStep={handleToggleRoadmapStep}
              onSelectCareerDetail={(career) => setSelectedCareerDetail(career)}
              onNavigate={(page) => {
                setActivePage(page);
                window.scrollTo({ top: 0, behavior: 'smooth' });
              }}
            />
          )}

          {activePage === 'details' && (
            <CareerDetailsPage
              modelInfo={modelInfo}
              selectedCareer={selectedCareerDetail}
              onSelectCareer={(career) => setSelectedCareerDetail(career)}
              learningProgress={learningProgress}
              onToggleRoadmapStep={handleToggleRoadmapStep}
            />
          )}

          {activePage === 'about' && <AboutProjectPage modelInfo={modelInfo} />}
        </main>
      </div>
    </div>
  );
}
