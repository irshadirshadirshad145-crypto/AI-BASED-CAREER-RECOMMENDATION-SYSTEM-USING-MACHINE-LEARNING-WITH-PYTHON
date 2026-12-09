import { CheckSquare, Square } from 'lucide-react';
import type { ModelArtifactSummary } from '../types/career';

interface CareerDetailsPageProps {
  modelInfo: ModelArtifactSummary;
  selectedCareer: string;
  onSelectCareer: (career: string) => void;
  learningProgress: Record<string, Record<number, boolean>>;
  onToggleRoadmapStep: (career: string, stepIndex: number) => void;
}

export function CareerDetailsPage({
  modelInfo,
  selectedCareer,
  onSelectCareer,
  learningProgress,
  onToggleRoadmapStep,
}: CareerDetailsPageProps) {
  const activeCareer = modelInfo.career_profiles[selectedCareer]
    ? selectedCareer
    : modelInfo.classes[0];
  const profile = modelInfo.career_profiles[activeCareer];
  const market = profile.verified_market_requirements;
  const edu = profile.educational_suggestions;
  const checks = learningProgress[activeCareer] ?? {};
  const doneCount = edu.learning_roadmap.filter((_, i) => Boolean(checks[i])).length;

  return (
    <div className="space-y-6">
      {/* Career Selector Bar */}
      <section className="rounded-xl bg-white border border-slate-200 p-4">
        <p className="text-xs font-medium text-slate-500 mb-3">
          Select Career Category ({modelInfo.classes.length} pathways)
        </p>
        <div className="flex flex-wrap gap-1.5">
          {modelInfo.classes.map((career) => {
            const active = career === activeCareer;
            return (
              <button
                key={career}
                type="button"
                onClick={() => onSelectCareer(career)}
                className={`rounded-lg px-3.5 py-2 text-xs font-medium transition-colors whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#6D28D9] ${
                  active
                    ? 'bg-[#6D28D9] text-white'
                    : 'bg-slate-100 text-slate-700 hover:bg-slate-200'
                }`}
              >
                {career}
              </button>
            );
          })}
        </div>
      </section>

      {/* Dark Navy Career Overview Banner */}
      <section className="rounded-xl bg-[#0B132B] px-7 py-7 text-white border border-slate-800">
        <p className="text-xs font-medium text-purple-300">
          Career Pathway Guide · Verified Requirements vs. Educational Suggestions
        </p>
        <h1 className="mt-2 font-display text-2xl sm:text-3xl font-bold tracking-tight text-white">
          {activeCareer}
        </h1>
        <p className="mt-2.5 text-sm sm:text-base text-slate-300 leading-relaxed max-w-3xl">
          {profile.description}
        </p>
        <div className="mt-4 flex flex-wrap items-center gap-x-3 gap-y-1 text-xs text-slate-300">
          <span>Aligned Work Styles: {profile.aligned_work_types.join(' / ')}</span>
          <span aria-hidden="true">·</span>
          <span>Core Academic Subjects: {profile.aligned_subjects.join(', ')}</span>
        </div>
      </section>

      {/* Two-Column Explicit Distinction: Verified Job-Market Requirements vs. Educational Suggestions */}
      <section className="grid grid-cols-1 lg:grid-cols-2 gap-6 items-start">
        {/* Column 1: Verified Job-Market Requirements */}
        <article className="rounded-xl bg-white border border-slate-200 p-6 space-y-6">
          <div className="border-b border-slate-200 pb-4">
            <p className="text-xs font-semibold text-[#0B132B] tracking-wide">
              Industry Hiring Baseline
            </p>
            <h2 className="mt-1 font-display text-xl font-bold text-[#0B132B]">
              Verified Job-Market Requirements
            </h2>
            <p className="mt-1.5 text-xs text-slate-600 leading-relaxed">
              {market.market_note}
            </p>
          </div>

          <div className="space-y-2">
            <h3 className="text-sm font-bold text-[#0B132B]">Required Technical Skills</h3>
            <p className="text-sm text-slate-700 leading-relaxed">
              {market.required_technical_skills.join(' · ')}
            </p>
          </div>

          <div className="space-y-2 pt-4 border-t border-slate-100">
            <h3 className="text-sm font-bold text-[#0B132B]">Required Soft Skills</h3>
            <p className="text-sm text-slate-700 leading-relaxed">
              {market.required_soft_skills.join(' · ')}
            </p>
          </div>

          <div className="space-y-2 pt-4 border-t border-slate-100">
            <h3 className="text-sm font-bold text-[#0B132B]">
              Recommended Programming Languages & Tools
            </h3>
            <ul className="list-disc pl-5 text-sm text-slate-700 space-y-1.5">
              {market.recommended_programming_languages.map((lang) => (
                <li key={lang}>{lang}</li>
              ))}
            </ul>
          </div>

          <div className="space-y-2 pt-4 border-t border-slate-100">
            <h3 className="text-sm font-bold text-[#0B132B]">Possible Entry-Level Job Roles</h3>
            <ul className="list-disc pl-5 text-sm text-slate-700 space-y-1.5">
              {market.entry_level_job_roles.map((role) => (
                <li key={role}>{role}</li>
              ))}
            </ul>
          </div>
        </article>

        {/* Column 2: Educational Suggestions */}
        <article className="rounded-xl bg-white border border-slate-200 p-6 space-y-6">
          <div className="border-b border-slate-200 pb-4">
            <p className="text-xs font-semibold text-[#6D28D9] tracking-wide">
              Guidance for Students & Portfolio Building
            </p>
            <h2 className="mt-1 font-display text-xl font-bold text-[#0B132B]">
              Educational Suggestions
            </h2>
            <p className="mt-1.5 text-xs text-slate-600 leading-relaxed">
              These projects, study topics, and timeline milestones are educational recommendations
              designed to help students bridge toward entry-level readiness—they are not mandatory
              hiring prerequisites.
            </p>
          </div>

          <div className="space-y-2">
            <h3 className="text-sm font-bold text-[#0B132B]">Suggested Beginner Projects</h3>
            <ul className="list-disc pl-5 text-sm text-slate-700 space-y-1.5">
              {edu.beginner_projects.map((proj) => (
                <li key={proj}>{proj}</li>
              ))}
            </ul>
          </div>

          <div className="space-y-2 pt-4 border-t border-slate-100">
            <h3 className="text-sm font-bold text-[#0B132B]">Recommended Courses & Study Topics</h3>
            <ul className="list-disc pl-5 text-sm text-slate-700 space-y-1.5">
              {edu.recommended_courses_topics.map((topic) => (
                <li key={topic}>{topic}</li>
              ))}
            </ul>
          </div>

          <div className="space-y-3 pt-4 border-t border-slate-100">
            <div className="flex items-baseline justify-between gap-2">
              <h3 className="text-sm font-bold text-[#0B132B]">Step-by-Step Learning Roadmap</h3>
              <span className="text-xs font-mono tabular-nums text-[#6D28D9] font-semibold">
                {doneCount}/{edu.learning_roadmap.length} done
              </span>
            </div>

            <div className="divide-y divide-slate-100">
              {edu.learning_roadmap.map((step, idx) => {
                const done = Boolean(checks[idx]);
                return (
                  <button
                    key={step.step}
                    type="button"
                    onClick={() => onToggleRoadmapStep(activeCareer, idx)}
                    className="w-full py-3 flex items-start gap-3 text-left hover:bg-slate-50/70 px-1.5 rounded-md transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#6D28D9]"
                  >
                    {done ? (
                      <CheckSquare className="h-4 w-4 text-[#6D28D9] shrink-0 mt-0.5" />
                    ) : (
                      <Square className="h-4 w-4 text-slate-400 shrink-0 mt-0.5" />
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
          </div>
        </article>
      </section>
    </div>
  );
}
