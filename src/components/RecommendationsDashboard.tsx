import { ArrowRight, CheckSquare, ClipboardList, Info, Square } from 'lucide-react';
import type { ModelArtifactSummary, PageRoute, PredictionResponse } from '../types/career';

interface RecommendationsDashboardProps {
  prediction: PredictionResponse | null;
  modelInfo: ModelArtifactSummary;
  learningProgress: Record<string, Record<number, boolean>>;
  onToggleRoadmapStep: (career: string, stepIndex: number) => void;
  onSelectCareerDetail: (career: string) => void;
  onNavigate: (page: PageRoute) => void;
}

export function RecommendationsDashboard({
  prediction,
  modelInfo,
  learningProgress,
  onToggleRoadmapStep,
  onSelectCareerDetail,
  onNavigate,
}: RecommendationsDashboardProps) {
  if (!prediction || !prediction.ok || !prediction.student_summary || !prediction.top_recommendations) {
    return (
      <section className="rounded-xl bg-white border border-slate-200 p-10 text-center max-w-2xl mx-auto mt-8">
        <div className="mx-auto flex h-12 w-12 items-center justify-center rounded-xl bg-slate-100 text-[#0B132B]">
          <ClipboardList className="h-6 w-6" />
        </div>
        <h1 className="mt-4 font-display text-2xl font-bold text-[#0B132B]">
          No Student Assessment Submitted Yet
        </h1>
        <p className="mt-2 text-sm text-slate-600 leading-relaxed max-w-md mx-auto">
          Complete the Student Assessment form so our trained Scikit-learn Random Forest model can
          analyse your skills, subjects, and interests and generate personalized career
          recommendations.
        </p>
        <div className="mt-6">
          <button
            type="button"
            onClick={() => onNavigate('assessment')}
            className="inline-flex items-center gap-2 rounded-lg bg-[#6D28D9] px-5 py-2.5 text-sm font-semibold text-white hover:bg-[#5B21B6] transition-colors whitespace-nowrap"
          >
            <span>Open Student Assessment</span>
            <ArrowRight className="h-4 w-4" />
          </button>
        </div>
      </section>
    );
  }

  const student = prediction.student_summary;
  const top3 = prediction.top_recommendations;
  const topCareer = top3[0];
  const allPredictions = prediction.all_predictions ?? [];
  const topProfile = modelInfo.career_profiles[topCareer.career];
  const roadmapSteps = topProfile?.educational_suggestions.learning_roadmap ?? [];
  const careerChecks = learningProgress[topCareer.career] ?? {};
  const completedSteps = roadmapSteps.filter((_, idx) => Boolean(careerChecks[idx])).length;
  const progressPct =
    roadmapSteps.length > 0 ? Math.round((completedSteps / roadmapSteps.length) * 100) : 0;

  const topExplanation = topCareer.explanation;
  const interestTotal = Math.max(topProfile?.aligned_interests.length ?? 1, 1);
  const subjectTotal = Math.max(topProfile?.aligned_subjects.length ?? 1, 1);
  const interestCoverage = Math.round(
    (topExplanation.matched_interests.length / interestTotal) * 100,
  );
  const subjectCoverage = Math.round(
    (topExplanation.matched_subjects.length / subjectTotal) * 100,
  );

  const alignmentBars = [
    {
      label: 'Technical Skills Coverage',
      value: Math.round(topExplanation.technical_skill_coverage),
      detail: `${topExplanation.matched_technical_skills.length} of ${topProfile?.verified_market_requirements.required_technical_skills.length ?? 0} core tools matched`,
    },
    {
      label: 'Soft Skills Coverage',
      value: Math.round(topExplanation.soft_skill_coverage),
      detail: `${topExplanation.matched_soft_skills.length} of ${topProfile?.verified_market_requirements.required_soft_skills.length ?? 0} core traits matched`,
    },
    {
      label: 'Areas of Interest Alignment',
      value: interestCoverage,
      detail:
        topExplanation.matched_interests.length > 0
          ? topExplanation.matched_interests.join(', ')
          : 'Broad exploratory interest pattern',
    },
    {
      label: 'Favourite Subjects Alignment',
      value: subjectCoverage,
      detail:
        topExplanation.matched_subjects.length > 0
          ? topExplanation.matched_subjects.join(', ')
          : 'Transferable academic background',
    },
  ];

  const maxProb = Math.max(...allPredictions.map((p) => p.confidence), 1);

  return (
    <div className="space-y-7">
      {/* Dark Navy Student Summary Banner */}
      <section className="rounded-xl bg-[#0B132B] px-7 py-6 text-white border border-slate-800">
        <div className="flex flex-wrap items-start justify-between gap-4">
          <div className="space-y-2">
            <p className="text-xs font-medium text-purple-300">
              {prediction.engine ?? 'Trained Random Forest Classifier'}
            </p>
            <h1 className="font-display text-2xl sm:text-3xl font-bold tracking-tight text-white">
              Career Dashboard — {student.student_name}
            </h1>
            <div className="flex flex-wrap items-center gap-x-2.5 gap-y-1 text-xs text-slate-300">
              <span>{student.education_qualification}</span>
              <span aria-hidden="true">·</span>
              <span>{student.degree_department}</span>
              <span aria-hidden="true">·</span>
              <span>Programming: {student.programming_knowledge}</span>
              <span aria-hidden="true">·</span>
              <span>Work Style: {student.preferred_work_type}</span>
              <span aria-hidden="true">·</span>
              <span>{student.questions_answered ?? 30} / 30 Questions Analysed</span>
            </div>
          </div>

          <button
            type="button"
            onClick={() => onNavigate('assessment')}
            className="rounded-lg border border-white/20 px-4 py-2 text-xs font-medium text-white hover:bg-white/10 transition-colors whitespace-nowrap shrink-0"
          >
            Run New Assessment
          </button>
        </div>
      </section>

      {prediction.advisory && (
        <div className="rounded-xl border border-amber-200 bg-amber-50 px-5 py-4 flex items-start gap-3 text-sm text-amber-900">
          <Info className="h-5 w-5 text-amber-700 shrink-0 mt-0.5" />
          <p>{prediction.advisory}</p>
        </div>
      )}

      {/* 4-Column Dashboard KPI Row */}
      <section aria-label="Dashboard summary metrics" className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4">
        <div className="rounded-xl bg-white border border-slate-200 p-5">
          <p className="text-xs font-medium text-slate-500">Total Career Categories</p>
          <p className="mt-2 font-display text-3xl font-bold text-[#0B132B] tabular-nums">
            {modelInfo.dataset_summary.total_career_categories}
          </p>
          <p className="mt-1 text-xs text-slate-600">Evaluated by Random Forest ensemble</p>
        </div>

        <div className="rounded-xl bg-white border border-slate-200 p-5">
          <p className="text-xs font-medium text-slate-500">Recommended Career</p>
          <p className="mt-2 font-display text-xl font-bold text-[#6D28D9] truncate" title={topCareer.career}>
            {topCareer.career}
          </p>
          <p className="mt-1 text-xs font-mono tabular-nums text-slate-600">
            Model confidence: {topCareer.confidence.toFixed(1)}%
          </p>
        </div>

        <div className="rounded-xl bg-white border border-slate-200 p-5">
          <p className="text-xs font-medium text-slate-500">Student Profile Inputs</p>
          <p className="mt-2 font-display text-3xl font-bold text-[#0B132B] tabular-nums">
            {student.technical_skills.length + student.soft_skills.length}
          </p>
          <p className="mt-1 text-xs text-slate-600 tabular-nums">
            {student.technical_skills.length} tech · {student.soft_skills.length} soft ·{' '}
            {student.areas_of_interest.length} interests
          </p>
        </div>

        <div className="rounded-xl bg-white border border-slate-200 p-5">
          <p className="text-xs font-medium text-slate-500">Learning Progress</p>
          <p className="mt-2 font-display text-3xl font-bold text-[#0B132B] tabular-nums">
            {progressPct}%
          </p>
          <p className="mt-1 text-xs text-slate-600 tabular-nums">
            {completedSteps} of {roadmapSteps.length} roadmap milestones
          </p>
        </div>
      </section>

      {/* Top 3 Career Recommendations */}
      <section className="space-y-4">
        <div className="flex flex-wrap items-baseline justify-between gap-2">
          <div>
            <h2 className="font-display text-xl font-bold text-[#0B132B]">
              Top 3 Career Recommendations
            </h2>
            <p className="text-sm text-slate-600">
              Ranked by Random Forest prediction probability with transparent feature explanations.
            </p>
          </div>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-5">
          {top3.map((rec) => {
            const isPrimary = rec.rank === 1;
            return (
              <article
                key={rec.career}
                className={`rounded-xl bg-white border p-6 flex flex-col justify-between ${
                  isPrimary ? 'border-[#6D28D9]' : 'border-slate-200'
                }`}
              >
                <div>
                  <div className="flex items-center justify-between gap-2 text-xs">
                    <span className={isPrimary ? 'font-semibold text-[#6D28D9]' : 'font-medium text-slate-500'}>
                      Rank #{rec.rank} {isPrimary ? '· Top Match' : ''}
                    </span>
                    <span className="font-mono font-semibold tabular-nums text-[#0B132B]">
                      {rec.confidence.toFixed(1)}% confidence
                    </span>
                  </div>

                  <h3 className="mt-2 font-display text-xl font-bold text-[#0B132B]">
                    {rec.career}
                  </h3>
                  <p className="mt-1 text-xs text-slate-500 leading-relaxed">{rec.tagline}</p>

                  <div className="mt-4 h-2 w-full rounded-full bg-slate-100 overflow-hidden">
                    <div
                      className={isPrimary ? 'h-full bg-[#6D28D9]' : 'h-full bg-slate-700'}
                      style={{ width: `${Math.min(rec.confidence, 100)}%` }}
                    />
                  </div>

                  <p className="mt-4 text-sm text-slate-700 leading-relaxed">
                    {rec.explanation.summary}
                  </p>

                  <div className="mt-4 pt-4 border-t border-slate-100 space-y-2.5 text-xs">
                    <div>
                      <span className="font-semibold text-slate-800">Matching Skills: </span>
                      <span className="text-slate-600">
                        {rec.explanation.matched_technical_skills.length > 0
                          ? rec.explanation.matched_technical_skills.join(', ')
                          : 'None yet (beginner entry pathway)'}
                      </span>
                    </div>
                    <div>
                      <span className="font-semibold text-slate-800">Missing Skills: </span>
                      <span className="text-slate-600">
                        {rec.explanation.missing_technical_skills.length > 0
                          ? rec.explanation.missing_technical_skills.slice(0, 4).join(', ')
                          : 'Strong core coverage achieved'}
                      </span>
                    </div>
                    <div>
                      <span className="font-semibold text-slate-800">Suggested Learning Path: </span>
                      <span className="text-slate-600">
                        {rec.explanation.suggested_learning_path &&
                        rec.explanation.suggested_learning_path.length > 0
                          ? rec.explanation.suggested_learning_path.slice(0, 2).join(' → ')
                          : 'See full roadmap in Career Details'}
                      </span>
                    </div>
                  </div>
                </div>

                <div className="mt-6 pt-4 border-t border-slate-100">
                  <button
                    type="button"
                    onClick={() => {
                      onSelectCareerDetail(rec.career);
                      onNavigate('details');
                    }}
                    className={`w-full inline-flex items-center justify-center gap-2 rounded-lg px-4 py-2.5 text-sm font-semibold transition-colors whitespace-nowrap ${
                      isPrimary
                        ? 'bg-[#6D28D9] text-white hover:bg-[#5B21B6]'
                        : 'border border-slate-300 bg-white text-[#0B132B] hover:bg-slate-50'
                    }`}
                  >
                    <span>View Career Details</span>
                    <ArrowRight className="h-4 w-4" />
                  </button>
                </div>
              </article>
            );
          })}
        </div>
      </section>

      {/* Analytics Row: Matplotlib Career Recommendation Chart + Skills & Interest Analysis */}
      <section className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-stretch">
        <div className="lg:col-span-7 rounded-xl bg-white border border-slate-200 p-6">
          <div className="flex flex-wrap items-baseline justify-between gap-2 pb-4 border-b border-slate-100">
            <div>
              <h2 className="font-display text-lg font-bold text-[#0B132B]">
                Career Recommendation Chart
              </h2>
              <p className="text-xs text-slate-500 mt-0.5">
                Probability distribution across all 10 career labels predicted by the Random Forest model.
              </p>
            </div>
            <span className="text-xs font-mono text-slate-500">
              {prediction.probability_chart_png ? 'Matplotlib Live Render' : 'Random Forest Probabilities'}
            </span>
          </div>

          <div className="mt-4">
            {prediction.probability_chart_png ? (
              <img
                src={`data:image/png;base64,${prediction.probability_chart_png}`}
                alt="Career recommendation probability bar chart rendered by Python Matplotlib"
                className="w-full h-auto rounded-lg"
              />
            ) : (
              <div className="space-y-3 py-2">
                {allPredictions.map((item, idx) => (
                  <div key={item.career} className="grid grid-cols-12 items-center gap-3 text-xs">
                    <span className="col-span-5 font-medium text-slate-800 truncate">
                      {item.career}
                    </span>
                    <div className="col-span-5 h-3 rounded-sm bg-slate-100 overflow-hidden">
                      <div
                        className={idx === 0 ? 'h-full bg-[#6D28D9]' : idx < 3 ? 'h-full bg-purple-400' : 'h-full bg-slate-300'}
                        style={{ width: `${(item.confidence / maxProb) * 100}%` }}
                      />
                    </div>
                    <span className="col-span-2 text-right font-mono tabular-nums text-slate-700 font-medium">
                      {item.confidence.toFixed(1)}%
                    </span>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>

        <div className="lg:col-span-5 rounded-xl bg-white border border-slate-200 p-6 flex flex-col justify-between">
          <div>
            <div className="pb-4 border-b border-slate-100">
              <h2 className="font-display text-lg font-bold text-[#0B132B]">
                Skills & Interest Analysis
              </h2>
              <p className="text-xs text-slate-500 mt-0.5">
                Profile coverage against {topCareer.career} competencies and domain signals.
              </p>
            </div>

            <div className="mt-5 space-y-5">
              {alignmentBars.map((bar) => (
                <div key={bar.label} className="space-y-1.5">
                  <div className="flex items-baseline justify-between gap-2 text-sm">
                    <span className="font-semibold text-[#0B132B]">{bar.label}</span>
                    <span className="font-mono text-xs font-semibold tabular-nums text-[#6D28D9]">
                      {bar.value}%
                    </span>
                  </div>
                  <div className="h-2.5 w-full rounded-full bg-slate-100 overflow-hidden">
                    <div
                      className="h-full bg-[#6D28D9] transition-all duration-200"
                      style={{ width: `${Math.min(bar.value, 100)}%` }}
                    />
                  </div>
                  <p className="text-xs text-slate-500">{bar.detail}</p>
                </div>
              ))}
            </div>
          </div>

          <div className="mt-6 pt-4 border-t border-slate-100 text-xs text-slate-600 space-y-1">
            <p className="font-semibold text-[#0B132B]">Submitted Assessment Summary</p>
            <p>
              <span className="text-slate-500">Interests:</span> {student.areas_of_interest.join(' · ')}
            </p>
            <p>
              <span className="text-slate-500">Subjects:</span> {student.favourite_subjects.join(' · ')}
            </p>
          </div>
        </div>
      </section>

      {/* Interactive Learning Progress Section */}
      <section className="rounded-xl bg-white border border-slate-200 p-6">
        <div className="flex flex-wrap items-baseline justify-between gap-4 pb-4 border-b border-slate-100">
          <div>
            <h2 className="font-display text-lg font-bold text-[#0B132B]">
              Learning Progress — {topCareer.career}
            </h2>
            <p className="text-xs text-slate-500 mt-0.5">
              Educational suggestion roadmap. Check off milestones as you complete them to track readiness.
            </p>
          </div>
          <span className="font-mono text-sm font-semibold tabular-nums text-[#6D28D9]">
            {completedSteps}/{roadmapSteps.length} completed ({progressPct}%)
          </span>
        </div>

        <div className="mt-4 divide-y divide-slate-100">
          {roadmapSteps.map((step, idx) => {
            const done = Boolean(careerChecks[idx]);
            return (
              <button
                key={step.step}
                type="button"
                onClick={() => onToggleRoadmapStep(topCareer.career, idx)}
                className="w-full py-3.5 flex items-start gap-3.5 text-left hover:bg-slate-50/70 px-2 rounded-lg transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#6D28D9]"
              >
                {done ? (
                  <CheckSquare className="h-5 w-5 text-[#6D28D9] shrink-0 mt-0.5" />
                ) : (
                  <Square className="h-5 w-5 text-slate-400 shrink-0 mt-0.5" />
                )}
                <div className="min-w-0 flex-1">
                  <div className="flex flex-wrap items-baseline justify-between gap-2">
                    <span
                      className={`text-sm font-semibold ${
                        done ? 'line-through text-slate-400' : 'text-[#0B132B]'
                      }`}
                    >
                      {step.step}
                    </span>
                    <span className="text-xs font-mono text-slate-500 tabular-nums">
                      {step.duration}
                    </span>
                  </div>
                  <p className="mt-0.5 text-xs text-slate-600">{step.focus}</p>
                </div>
              </button>
            );
          })}
        </div>
      </section>
    </div>
  );
}
