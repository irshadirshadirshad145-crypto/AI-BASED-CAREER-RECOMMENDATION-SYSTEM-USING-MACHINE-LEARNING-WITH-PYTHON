import { useState } from 'react';
import { ArrowRight, BookOpen, FileCode2 } from 'lucide-react';
import type { ModelArtifactSummary, PageRoute } from '../types/career';

interface HomePageProps {
  modelInfo: ModelArtifactSummary;
  onNavigate: (page: PageRoute) => void;
  onSelectCareerDetail: (career: string) => void;
}

export function HomePage({ modelInfo, onNavigate, onSelectCareerDetail }: HomePageProps) {
  const [chartFailed, setChartFailed] = useState(false);
  const { metrics, dataset_summary } = modelInfo;
  const cleaning = dataset_summary.cleaning_report;
  const distributionEntries = Object.entries(dataset_summary.career_distribution);
  const maxCount = Math.max(...distributionEntries.map(([, c]) => c), 1);

  return (
    <div className="space-y-8">
      {/* Hero Banner */}
      <section className="rounded-xl bg-[#0B132B] px-8 py-9 text-white border border-slate-800">
        <div className="max-w-3xl space-y-4">
          <p className="text-sm font-medium text-purple-300 tracking-wide">
            Python · Scikit-learn Random Forest · Joblib · Matplotlib & Seaborn
          </p>
          <h1 className="font-display text-3xl sm:text-4xl font-bold tracking-tight text-white headline-balance">
            AI-Based Career Recommendation System
          </h1>
          <p className="text-base leading-relaxed text-slate-300 max-w-2xl">
            Discover data-driven career pathways tailored to your education, technical skills,
            soft skills, areas of interest, and favourite subjects. Every recommendation is computed
            live by a trained Scikit-learn Random Forest Classifier—never hardcoded rules or
            external paid APIs.
          </p>
          <div className="pt-2 flex flex-wrap items-center gap-3">
            <button
              type="button"
              onClick={() => onNavigate('assessment')}
              className="inline-flex items-center gap-2 rounded-lg bg-[#6D28D9] px-5 py-2.5 text-sm font-semibold text-white hover:bg-[#5B21B6] transition-colors whitespace-nowrap shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-purple-300"
            >
              <span>Start Student Assessment</span>
              <ArrowRight className="h-4 w-4" />
            </button>
            <button
              type="button"
              onClick={() => onNavigate('about')}
              className="inline-flex items-center gap-2 rounded-lg border border-white/20 px-4 py-2.5 text-sm font-medium text-slate-100 hover:bg-white/10 transition-colors whitespace-nowrap shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-purple-300"
            >
              <FileCode2 className="h-4 w-4" />
              <span>Inspect Python ML Project</span>
            </button>
          </div>
        </div>
      </section>

      {/* Full-Width 4-Column KPI Row */}
      <section aria-label="Trained model metrics" className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4">
        <div className="rounded-xl bg-white border border-slate-200 p-5">
          <p className="text-xs font-medium text-slate-500">Career Categories</p>
          <p className="mt-2 font-display text-3xl font-bold text-[#0B132B] tabular-nums">
            {dataset_summary.total_career_categories}
          </p>
          <p className="mt-1 text-xs text-slate-600">Technology, analytics & design tracks</p>
        </div>

        <div className="rounded-xl bg-white border border-slate-200 p-5">
          <p className="text-xs font-medium text-slate-500">Cleaned Student Profiles</p>
          <p className="mt-2 font-display text-3xl font-bold text-[#0B132B] tabular-nums">
            {cleaning.final_rows.toLocaleString()}
          </p>
          <p className="mt-1 text-xs text-slate-600">
            {cleaning.total_missing_cells_handled} missing cells imputed · {cleaning.duplicates_removed} duplicates removed
          </p>
        </div>

        <div className="rounded-xl bg-white border border-slate-200 p-5">
          <p className="text-xs font-medium text-slate-500">Test Set Accuracy</p>
          <p className="mt-2 font-display text-3xl font-bold text-[#6D28D9] tabular-nums">
            {(metrics.accuracy * 100).toFixed(2)}%
          </p>
          <p className="mt-1 text-xs text-slate-600">
            Held-out split ({metrics.test_samples} test / {metrics.train_samples} train)
          </p>
        </div>

        <div className="rounded-xl bg-white border border-slate-200 p-5">
          <p className="text-xs font-medium text-slate-500">Weighted F1-Score</p>
          <p className="mt-2 font-display text-3xl font-bold text-[#0B132B] tabular-nums">
            {(metrics.f1_weighted * 100).toFixed(2)}%
          </p>
          <p className="mt-1 text-xs text-slate-600">
            5-Fold CV: {(metrics.cv_accuracy_mean * 100).toFixed(1)}% ± {(metrics.cv_accuracy_std * 100).toFixed(1)}%
          </p>
        </div>
      </section>

      {/* Two-Column Split: ML Pipeline + Real Matplotlib Distribution Chart */}
      <section className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-stretch">
        <div className="lg:col-span-5 rounded-xl bg-white border border-slate-200 p-6 flex flex-col justify-between">
          <div>
            <h2 className="font-display text-xl font-bold text-[#0B132B]">
              How the ML Pipeline Works
            </h2>
            <p className="mt-1.5 text-sm text-slate-600">
              End-to-end supervised classification built with Pandas, NumPy, Scikit-learn, and Joblib.
            </p>

            <ol className="mt-6 space-y-5 divide-y divide-slate-100">
              <li className="pt-0">
                <p className="text-sm font-semibold text-[#0B132B]">
                  01. Data Cleaning & Deterministic Encoding
                </p>
                <p className="mt-1 text-sm text-slate-600 leading-relaxed">
                  Missing values are imputed with column modes and multi-label skills, interests,
                  and subjects are encoded into {metrics.feature_count} numeric features without
                  train/serve skew.
                </p>
              </li>
              <li className="pt-4">
                <p className="text-sm font-semibold text-[#0B132B]">
                  02. Random Forest Probability Inference
                </p>
                <p className="mt-1 text-sm text-slate-600 leading-relaxed">
                  A {metrics.n_estimators}-tree balanced Random Forest Classifier saved in{' '}
                  <code className="font-mono text-xs text-[#6D28D9]">model.pkl</code> evaluates
                  your profile and ranks the top 3 career paths with prediction confidence.
                </p>
              </li>
              <li className="pt-4">
                <p className="text-sm font-semibold text-[#0B132B]">
                  03. Explainable Career & Learning Roadmap
                </p>
                <p className="mt-1 text-sm text-slate-600 leading-relaxed">
                  See exactly which selected skills and interests drove each match, separate
                  verified employer expectations from educational study plans, and track your
                  roadmap progress.
                </p>
              </li>
            </ol>
          </div>

          <div className="mt-6 pt-5 border-t border-slate-100 flex items-center justify-between gap-4">
            <button
              type="button"
              onClick={() => onNavigate('details')}
              className="inline-flex items-center gap-1.5 text-sm font-semibold text-[#6D28D9] hover:text-[#5B21B6] transition-colors whitespace-nowrap"
            >
              <BookOpen className="h-4 w-4" />
              <span>Browse All 10 Career Guides</span>
            </button>
            <button
              type="button"
              onClick={() => onNavigate('assessment')}
              className="text-sm font-medium text-slate-600 hover:text-slate-900 transition-colors whitespace-nowrap"
            >
              Take Assessment →
            </button>
          </div>
        </div>

        <div className="lg:col-span-7 rounded-xl bg-white border border-slate-200 p-6 flex flex-col justify-between">
          <div>
            <div className="flex items-baseline justify-between gap-4">
              <h2 className="font-display text-xl font-bold text-[#0B132B]">
                Training Dataset Distribution
              </h2>
              <span className="text-xs font-mono text-slate-500 tabular-nums">
                Matplotlib · dataset.csv
              </span>
            </div>
            <p className="mt-1 text-sm text-slate-600">
              Balanced representation across all 10 supported career labels after cleaning and
              deduplication.
            </p>
          </div>

          <div className="mt-5">
            {!chartFailed ? (
              <img
                src="/api/charts/career_distribution.png"
                alt="Training dataset distribution across all 10 career categories rendered by Matplotlib"
                referrerPolicy="no-referrer"
                onError={() => setChartFailed(true)}
                className="w-full h-auto rounded-lg border border-slate-100"
              />
            ) : (
              <div className="space-y-2.5 py-2">
                {distributionEntries.map(([career, count]) => (
                  <div key={career} className="grid grid-cols-12 items-center gap-3 text-xs">
                    <span className="col-span-5 text-slate-700 font-medium truncate">{career}</span>
                    <div className="col-span-6 h-3 rounded-sm bg-slate-100 overflow-hidden">
                      <div
                        className="h-full bg-[#6D28D9]"
                        style={{ width: `${(count / maxCount) * 100}%` }}
                      />
                    </div>
                    <span className="col-span-1 text-right font-mono tabular-nums text-slate-700">
                      {count}
                    </span>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      </section>

      {/* Supported Career Pathways Directory */}
      <section className="rounded-xl bg-white border border-slate-200 p-6">
        <div className="flex flex-wrap items-baseline justify-between gap-4 pb-5 border-b border-slate-100">
          <div>
            <h2 className="font-display text-xl font-bold text-[#0B132B]">
              Possible Career Categories
            </h2>
            <p className="mt-1 text-sm text-slate-600">
              Select any career below to inspect verified job-market competencies and educational study roadmaps.
            </p>
          </div>
          <span className="text-xs text-slate-500">
            Model target labels · not guaranteed recommendations
          </span>
        </div>

        <div className="mt-5 grid grid-cols-1 md:grid-cols-2 xl:grid-cols-5 gap-4">
          {modelInfo.classes.map((career) => {
            const profile = modelInfo.career_profiles[career];
            return (
              <button
                key={career}
                type="button"
                onClick={() => {
                  onSelectCareerDetail(career);
                  onNavigate('details');
                }}
                className="group text-left rounded-lg border border-slate-200 p-4 hover:border-[#6D28D9] hover:bg-slate-50/70 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#6D28D9]"
              >
                <p className="font-display text-sm font-bold text-[#0B132B] group-hover:text-[#6D28D9] transition-colors">
                  {career}
                </p>
                <p className="mt-1.5 text-xs text-slate-600 leading-relaxed line-clamp-3">
                  {profile?.short_tagline}
                </p>
              </button>
            );
          })}
        </div>
      </section>
    </div>
  );
}
