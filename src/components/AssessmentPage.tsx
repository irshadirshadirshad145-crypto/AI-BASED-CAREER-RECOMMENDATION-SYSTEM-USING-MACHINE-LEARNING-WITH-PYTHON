import { useState, type FormEvent } from 'react';
import { AlertCircle, Check, Loader2, RotateCcw, Sparkles } from 'lucide-react';
import type {
  AssessmentQuestionResponses,
  ModelArtifactSummary,
  StudentAssessmentInput,
} from '../types/career';
import {
  countAnsweredQuestions,
  EMPTY_QUESTION_RESPONSES,
  validateAssessmentClient,
} from '../utils/fallbackForest';

interface AssessmentPageProps {
  options: ModelArtifactSummary['options'];
  onSubmitAssessment: (payload: StudentAssessmentInput) => Promise<{ ok: boolean; errors?: string[] }>;
}

const EMPTY_FORM: StudentAssessmentInput = {
  student_name: '',
  education_qualification: '',
  degree_department: '',
  technical_skills: [],
  programming_knowledge: '',
  soft_skills: [],
  areas_of_interest: [],
  favourite_subjects: [],
  preferred_work_type: '',
  responses: { ...EMPTY_QUESTION_RESPONSES },
};

const PROFICIENCY_SCALE = [
  { value: 1, label: 'None' },
  { value: 2, label: 'Beginner' },
  { value: 3, label: 'Intermediate' },
  { value: 4, label: 'Proficient' },
  { value: 5, label: 'Advanced' },
];

const CONFIDENCE_SCALE = [
  { value: 1, label: 'Very Low' },
  { value: 2, label: 'Low' },
  { value: 3, label: 'Moderate' },
  { value: 4, label: 'High' },
  { value: 5, label: 'Very High' },
];

const INTEREST_SCALE = [
  { value: 1, label: 'Not at all' },
  { value: 2, label: 'Slightly' },
  { value: 3, label: 'Moderately' },
  { value: 4, label: 'Very' },
  { value: 5, label: 'Passionate' },
];

const VERIFICATION_SCENARIOS: Array<{ label: string; payload: StudentAssessmentInput }> = [
  {
    label: '1. Python, SQL & Excel',
    payload: {
      student_name: 'Aarav Patel',
      education_qualification: "Bachelor's Degree",
      degree_department: 'Mathematics & Statistics',
      technical_skills: ['Python', 'SQL', 'Excel', 'Data Visualization'],
      programming_knowledge: 'Intermediate',
      soft_skills: ['Analytical Thinking', 'Attention to Detail', 'Communication'],
      areas_of_interest: ['Data & Analytics', 'Business & Strategy'],
      favourite_subjects: ['Statistics & Probability', 'Database Systems'],
      preferred_work_type: 'Analytical & Research-Oriented',
      responses: {
        q01_most_confident_skill: 'SQL',
        q02_python_comfort: 4,
        q03_sql_familiarity: 5,
        q04_excel_comfort: 5,
        q05_ml_algorithms: 'Studied concepts only',
        q06_web_basics_familiarity: 2,
        q07_react_node_dev: 'Never used',
        q08_java_cpp_comfort: 2,
        q09_git_familiarity: 3,
        q10_improve_next: ['Power BI / Tableau', 'Statistics'],
        q11_enjoyed_work_type: 'Analytical & Research-Oriented',
        q12_team_vs_independent: 'Balanced independent & team',
        q13_core_activity_pref: 'Analysing data & insights',
        q14_technical_problem_solving: 4,
        q15_practical_vs_research: 'Mostly practical with some research',
        q16_problem_solving_conf: 4,
        q17_analytical_thinking: 5,
        q18_tech_communication: 4,
        q19_creativity_rating: 3,
        q20_leadership_comfort: 3,
        q21_team_collaboration: 4,
        q22_attention_to_detail: 5,
        q23_top_tech_domain: 'Data & Analytics',
        q24_ai_ml_interest: 3,
        q25_data_viz_interest: 5,
        q26_web_mobile_interest: 2,
        q27_sec_cloud_devops_interest: ['Not currently interested'],
        q28_favourite_subject_top: 'Statistics & Probability',
        q29_subject_cluster_pref: 'Statistics',
        q30_career_field_explore: ['Data & Analytics', 'Business & Product Analysis'],
      },
    },
  },
  {
    label: '2. Programming & Software Dev',
    payload: {
      student_name: 'Rohan Sharma',
      education_qualification: 'Undergraduate (Pursuing)',
      degree_department: 'Computer Science & Engineering',
      technical_skills: ['Java', 'C++', 'Python', 'System Design', 'Git & Version Control'],
      programming_knowledge: 'Advanced',
      soft_skills: ['Problem Solving', 'Critical Thinking', 'Team Collaboration'],
      areas_of_interest: ['Software Architecture', 'Web & App Development'],
      favourite_subjects: ['Algorithms & Data Structures', 'Computer Science'],
      preferred_work_type: 'Coding & Building Systems',
      responses: {
        q01_most_confident_skill: 'Java',
        q02_python_comfort: 4,
        q03_sql_familiarity: 4,
        q04_excel_comfort: 2,
        q05_ml_algorithms: 'Studied concepts only',
        q06_web_basics_familiarity: 3,
        q07_react_node_dev: 'Built small web apps',
        q08_java_cpp_comfort: 5,
        q09_git_familiarity: 5,
        q10_improve_next: ['System Design', 'Docker & Kubernetes'],
        q11_enjoyed_work_type: 'Coding & Building Systems',
        q12_team_vs_independent: 'Balanced independent & team',
        q13_core_activity_pref: 'Coding & engineering',
        q14_technical_problem_solving: 5,
        q15_practical_vs_research: 'Hands-on practical projects',
        q16_problem_solving_conf: 5,
        q17_analytical_thinking: 4,
        q18_tech_communication: 4,
        q19_creativity_rating: 3,
        q20_leadership_comfort: 3,
        q21_team_collaboration: 4,
        q22_attention_to_detail: 4,
        q23_top_tech_domain: 'Software Architecture',
        q24_ai_ml_interest: 3,
        q25_data_viz_interest: 2,
        q26_web_mobile_interest: 4,
        q27_sec_cloud_devops_interest: ['Cloud Computing (AWS/Azure/GCP)'],
        q28_favourite_subject_top: 'Algorithms & Data Structures',
        q29_subject_cluster_pref: 'Programming',
        q30_career_field_explore: ['Software & Backend Engineering', 'Web & Frontend Engineering'],
      },
    },
  },
  {
    label: '3. Design & Creativity',
    payload: {
      student_name: 'Meera Nair',
      education_qualification: "Bachelor's Degree",
      degree_department: 'Design & Visual Arts',
      technical_skills: ['Figma', 'UI Prototyping', 'User Research', 'HTML/CSS'],
      programming_knowledge: 'Beginner',
      soft_skills: ['Creativity', 'Empathy & User Focus', 'Communication'],
      areas_of_interest: ['Design & User Experience'],
      favourite_subjects: ['Art & Visual Design', 'Psychology & Human Behavior'],
      preferred_work_type: 'Creative & Design-Focused',
      responses: {
        q01_most_confident_skill: 'Figma',
        q02_python_comfort: 1,
        q03_sql_familiarity: 1,
        q04_excel_comfort: 2,
        q05_ml_algorithms: 'No experience',
        q06_web_basics_familiarity: 4,
        q07_react_node_dev: 'Tried tutorials',
        q08_java_cpp_comfort: 1,
        q09_git_familiarity: 2,
        q10_improve_next: ['UI Prototyping', 'User Research', 'HTML/CSS'],
        q11_enjoyed_work_type: 'Creative & Design-Focused',
        q12_team_vs_independent: 'Highly collaborative team',
        q13_core_activity_pref: 'Designing interfaces & experiences',
        q14_technical_problem_solving: 3,
        q15_practical_vs_research: 'Hands-on practical projects',
        q16_problem_solving_conf: 4,
        q17_analytical_thinking: 3,
        q18_tech_communication: 4,
        q19_creativity_rating: 5,
        q20_leadership_comfort: 4,
        q21_team_collaboration: 5,
        q22_attention_to_detail: 5,
        q23_top_tech_domain: 'Design & User Experience',
        q24_ai_ml_interest: 2,
        q25_data_viz_interest: 3,
        q26_web_mobile_interest: 4,
        q27_sec_cloud_devops_interest: ['Not currently interested'],
        q28_favourite_subject_top: 'Art & Visual Design',
        q29_subject_cluster_pref: 'Design',
        q30_career_field_explore: ['UI/UX & Product Design', 'Web & Frontend Engineering'],
      },
    },
  },
  {
    label: '4. Limited Technical Skills',
    payload: {
      student_name: 'Divya Krishnan',
      education_qualification: 'High School / 12th Grade',
      degree_department: 'Business & Commerce',
      technical_skills: [],
      programming_knowledge: 'None',
      soft_skills: ['Communication', 'Presentation Skills', 'Leadership'],
      areas_of_interest: ['Business & Strategy'],
      favourite_subjects: ['Business & Economics', 'Psychology & Human Behavior'],
      preferred_work_type: 'Business & Client-Facing',
      responses: {
        q01_most_confident_skill: 'None / Still Exploring',
        q02_python_comfort: 1,
        q03_sql_familiarity: 1,
        q04_excel_comfort: 3,
        q05_ml_algorithms: 'No experience',
        q06_web_basics_familiarity: 1,
        q07_react_node_dev: 'Never used',
        q08_java_cpp_comfort: 1,
        q09_git_familiarity: 1,
        q10_improve_next: ['Excel', 'Business Strategy', 'Power BI / Tableau'],
        q11_enjoyed_work_type: 'Business & Client-Facing',
        q12_team_vs_independent: 'Leading cross-functional teams',
        q13_core_activity_pref: 'Managing projects & business strategy',
        q14_technical_problem_solving: 3,
        q15_practical_vs_research: 'Hands-on practical projects',
        q16_problem_solving_conf: 4,
        q17_analytical_thinking: 4,
        q18_tech_communication: 5,
        q19_creativity_rating: 4,
        q20_leadership_comfort: 5,
        q21_team_collaboration: 5,
        q22_attention_to_detail: 4,
        q23_top_tech_domain: 'Business & Strategy',
        q24_ai_ml_interest: 2,
        q25_data_viz_interest: 4,
        q26_web_mobile_interest: 2,
        q27_sec_cloud_devops_interest: ['Not currently interested'],
        q28_favourite_subject_top: 'Business & Economics',
        q29_subject_cluster_pref: 'Business-related',
        q30_career_field_explore: ['Business & Product Analysis', 'Data & Analytics'],
      },
    },
  },
  {
    label: '5. Multiple Interests',
    payload: {
      student_name: 'Karthik Subramanian',
      education_qualification: "Master's Degree",
      degree_department: 'Data Science & AI',
      technical_skills: [
        'Python',
        'Machine Learning',
        'Docker & Kubernetes',
        'Cloud Platforms (AWS/Azure/GCP)',
        'SQL',
      ],
      programming_knowledge: 'Advanced',
      soft_skills: ['Problem Solving', 'Analytical Thinking', 'Adaptability'],
      areas_of_interest: [
        'Artificial Intelligence',
        'Cloud & DevOps',
        'Data & Analytics',
        'Software Architecture',
      ],
      favourite_subjects: ['Mathematics', 'Computer Science', 'Statistics & Probability'],
      preferred_work_type: 'Coding & Building Systems',
      responses: {
        q01_most_confident_skill: 'Python',
        q02_python_comfort: 5,
        q03_sql_familiarity: 4,
        q04_excel_comfort: 3,
        q05_ml_algorithms: 'Built end-to-end ML projects',
        q06_web_basics_familiarity: 3,
        q07_react_node_dev: 'Tried tutorials',
        q08_java_cpp_comfort: 3,
        q09_git_familiarity: 5,
        q10_improve_next: ['Deep Learning', 'System Design', 'Docker & Kubernetes'],
        q11_enjoyed_work_type: 'Coding & Building Systems',
        q12_team_vs_independent: 'Balanced independent & team',
        q13_core_activity_pref: 'Coding & engineering',
        q14_technical_problem_solving: 5,
        q15_practical_vs_research: 'Balanced practical & research',
        q16_problem_solving_conf: 5,
        q17_analytical_thinking: 5,
        q18_tech_communication: 4,
        q19_creativity_rating: 4,
        q20_leadership_comfort: 3,
        q21_team_collaboration: 4,
        q22_attention_to_detail: 4,
        q23_top_tech_domain: 'Artificial Intelligence',
        q24_ai_ml_interest: 5,
        q25_data_viz_interest: 4,
        q26_web_mobile_interest: 2,
        q27_sec_cloud_devops_interest: [
          'Cloud Computing (AWS/Azure/GCP)',
          'DevOps & Containerization',
        ],
        q28_favourite_subject_top: 'Mathematics',
        q29_subject_cluster_pref: 'Programming',
        q30_career_field_explore: ['AI & Machine Learning', 'Cloud & DevOps', 'Data & Analytics'],
      },
    },
  },
  {
    label: '6. Invalid / Incomplete Test',
    payload: {
      student_name: '1',
      education_qualification: '',
      degree_department: '',
      technical_skills: [],
      programming_knowledge: 'Intermediate',
      soft_skills: [],
      areas_of_interest: [],
      favourite_subjects: [],
      preferred_work_type: '',
      responses: { ...EMPTY_QUESTION_RESPONSES },
    },
  },
];

interface MultiSelectGridProps {
  title: string;
  helper: string;
  items: string[];
  selected: string[];
  onToggle: (item: string) => void;
  columns?: 'compact' | 'standard';
}

function MultiSelectGrid({
  title,
  helper,
  items,
  selected,
  onToggle,
  columns = 'standard',
}: MultiSelectGridProps) {
  return (
    <div className="space-y-2.5">
      <div className="flex flex-wrap items-baseline justify-between gap-2">
        <div>
          <span className="block text-sm font-semibold text-[#0B132B]">{title}</span>
          <p className="text-xs text-slate-500 mt-0.5">{helper}</p>
        </div>
        <span className="text-xs font-mono tabular-nums text-slate-500">
          {selected.length} selected
        </span>
      </div>
      <div
        className={
          columns === 'compact'
            ? 'grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2'
            : 'grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-2'
        }
      >
        {items.map((item) => {
          const isSelected = selected.includes(item);
          return (
            <button
              key={item}
              type="button"
              aria-pressed={isSelected}
              onClick={() => onToggle(item)}
              className={`flex items-center justify-between gap-2 rounded-lg border px-3 py-2 text-left text-xs font-medium transition-colors min-h-[40px] focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#6D28D9] ${
                isSelected
                  ? 'border-[#6D28D9] bg-[#F5F3FF] text-[#4C1D95]'
                  : 'border-slate-200 bg-white text-slate-700 hover:border-slate-300 hover:bg-slate-50'
              }`}
            >
              <span className="truncate">{item}</span>
              {isSelected && <Check className="h-3.5 w-3.5 shrink-0 text-[#6D28D9]" />}
            </button>
          );
        })}
      </div>
    </div>
  );
}

interface RatingQuestionProps {
  number: number;
  question: string;
  value: number | null;
  scale: Array<{ value: number; label: string }>;
  onChange: (val: number) => void;
}

function RatingQuestion({ number, question, value, scale, onChange }: RatingQuestionProps) {
  return (
    <div className="py-4 first:pt-0 last:pb-0">
      <div className="flex flex-wrap items-baseline justify-between gap-2 mb-2.5">
        <p className="text-sm font-semibold text-[#0B132B]">
          <span className="font-mono text-xs text-[#6D28D9] mr-2">
            {String(number).padStart(2, '0')}.
          </span>
          {question} <span className="text-red-600">*</span>
        </p>
        <span className="text-xs font-mono tabular-nums text-slate-500">
          {value ? `Selected: ${value} / 5` : 'Rating 1–5'}
        </span>
      </div>
      <div className="grid grid-cols-5 gap-2">
        {scale.map((opt) => {
          const active = value === opt.value;
          return (
            <button
              key={opt.value}
              type="button"
              aria-pressed={active}
              onClick={() => onChange(opt.value)}
              className={`flex flex-col items-center justify-center rounded-lg border px-2 py-2 text-center transition-colors min-h-[48px] focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#6D28D9] ${
                active
                  ? 'border-[#6D28D9] bg-[#6D28D9] text-white'
                  : 'border-slate-200 bg-white text-slate-700 hover:border-slate-300 hover:bg-slate-50'
              }`}
            >
              <span className="font-mono text-sm font-bold tabular-nums">{opt.value}</span>
              <span
                className={`text-[11px] leading-tight mt-0.5 truncate max-w-full ${
                  active ? 'text-purple-100' : 'text-slate-500'
                }`}
              >
                {opt.label}
              </span>
            </button>
          );
        })}
      </div>
    </div>
  );
}

interface SingleChoiceButtonsProps {
  number: number;
  question: string;
  items: string[];
  value: string;
  onChange: (val: string) => void;
}

function SingleChoiceButtons({
  number,
  question,
  items,
  value,
  onChange,
}: SingleChoiceButtonsProps) {
  return (
    <div className="py-4 first:pt-0 last:pb-0">
      <p className="text-sm font-semibold text-[#0B132B] mb-2.5">
        <span className="font-mono text-xs text-[#6D28D9] mr-2">
          {String(number).padStart(2, '0')}.
        </span>
        {question} <span className="text-red-600">*</span>
      </p>
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-2">
        {items.map((item) => {
          const active = value === item;
          return (
            <button
              key={item}
              type="button"
              aria-pressed={active}
              onClick={() => onChange(item)}
              className={`flex items-center justify-between gap-2 rounded-lg border px-3.5 py-2.5 text-left text-xs font-medium transition-colors min-h-[42px] focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#6D28D9] ${
                active
                  ? 'border-[#6D28D9] bg-[#F5F3FF] text-[#4C1D95]'
                  : 'border-slate-200 bg-white text-slate-700 hover:border-slate-300 hover:bg-slate-50'
              }`}
            >
              <span className="leading-snug">{item}</span>
              {active && <Check className="h-3.5 w-3.5 shrink-0 text-[#6D28D9]" />}
            </button>
          );
        })}
      </div>
    </div>
  );
}

interface SingleSelectDropdownProps {
  number: number;
  id: string;
  question: string;
  placeholder: string;
  items: string[];
  value: string;
  onChange: (val: string) => void;
}

function SingleSelectDropdown({
  number,
  id,
  question,
  placeholder,
  items,
  value,
  onChange,
}: SingleSelectDropdownProps) {
  return (
    <div className="py-4 first:pt-0 last:pb-0">
      <label htmlFor={id} className="block text-sm font-semibold text-[#0B132B] mb-2">
        <span className="font-mono text-xs text-[#6D28D9] mr-2">
          {String(number).padStart(2, '0')}.
        </span>
        {question} <span className="text-red-600">*</span>
      </label>
      <select
        id={id}
        value={value}
        onChange={(e) => onChange(e.target.value)}
        className="w-full md:max-w-lg rounded-lg border border-slate-300 bg-white px-3.5 py-2.5 text-sm text-slate-900 focus:border-[#6D28D9] focus:outline-none focus:ring-2 focus:ring-[#6D28D9]/20"
      >
        <option value="">{placeholder}</option>
        {items.map((opt) => (
          <option key={opt} value={opt}>
            {opt}
          </option>
        ))}
      </select>
    </div>
  );
}

export function AssessmentPage({ options, onSubmitAssessment }: AssessmentPageProps) {
  const [form, setForm] = useState<StudentAssessmentInput>(EMPTY_FORM);
  const [errors, setErrors] = useState<string[]>([]);
  const [submitting, setSubmitting] = useState(false);

  const answeredCount = countAnsweredQuestions(form.responses, options);

  const toggleCoreArrayField = (
    field: 'technical_skills' | 'soft_skills' | 'areas_of_interest' | 'favourite_subjects',
    value: string,
  ) => {
    setForm((prev) => {
      const exists = prev[field].includes(value);
      return {
        ...prev,
        [field]: exists ? prev[field].filter((item) => item !== value) : [...prev[field], value],
      };
    });
    if (errors.length > 0) setErrors([]);
  };

  const setQuestionValue = <K extends keyof AssessmentQuestionResponses>(
    key: K,
    value: AssessmentQuestionResponses[K],
  ) => {
    setForm((prev) => ({
      ...prev,
      responses: {
        ...prev.responses,
        [key]: value,
      },
    }));
    if (errors.length > 0) setErrors([]);
  };

  const toggleQuestionMulti = (
    key: 'q10_improve_next' | 'q27_sec_cloud_devops_interest' | 'q30_career_field_explore',
    value: string,
  ) => {
    setForm((prev) => {
      const current = prev.responses[key];
      let next: string[];
      if (current.includes(value)) {
        next = current.filter((item) => item !== value);
      } else if (key === 'q27_sec_cloud_devops_interest' && value === 'Not currently interested') {
        next = ['Not currently interested'];
      } else if (key === 'q27_sec_cloud_devops_interest') {
        next = [...current.filter((item) => item !== 'Not currently interested'), value];
      } else {
        next = [...current, value];
      }
      return {
        ...prev,
        responses: {
          ...prev.responses,
          [key]: next,
        },
      };
    });
    if (errors.length > 0) setErrors([]);
  };

  const handleSubmit = async (e: FormEvent) => {
    e.preventDefault();
    const clientErrors = validateAssessmentClient(form, options);
    if (clientErrors.length > 0) {
      setErrors(clientErrors);
      window.scrollTo({ top: 0, behavior: 'smooth' });
      return;
    }

    setErrors([]);
    setSubmitting(true);
    try {
      const response = await onSubmitAssessment(form);
      if (!response.ok) {
        setErrors(
          response.errors ?? ['Unable to generate career recommendations. Please check your inputs.'],
        );
        window.scrollTo({ top: 0, behavior: 'smooth' });
      }
    } finally {
      setSubmitting(false);
    }
  };

  const handleReset = () => {
    setForm({
      ...EMPTY_FORM,
      responses: { ...EMPTY_QUESTION_RESPONSES },
    });
    setErrors([]);
  };

  const jumpToSection = (id: string) => {
    const el = document.getElementById(id);
    if (el) {
      el.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  };

  return (
    <div className="space-y-6">
      {/* Dark Navy Banner with Live 30-Question Progress */}
      <section className="rounded-xl bg-[#0B132B] px-7 py-6 text-white border border-slate-800">
        <div className="flex flex-wrap items-end justify-between gap-4">
          <div className="space-y-1.5 max-w-2xl">
            <h1 className="font-display text-2xl sm:text-3xl font-bold tracking-tight text-white">
              Student Career Assessment
            </h1>
            <p className="text-sm text-slate-300 leading-relaxed">
              Complete your student profile fields and all 30 structured career assessment
              questions. Every response is preprocessed into numerical and categorical features and
              evaluated by our trained Random Forest Classifier.
            </p>
          </div>
          <div className="text-right shrink-0">
            <p className="text-xs text-slate-400">30-Question Progress</p>
            <p className="font-mono text-2xl font-bold text-purple-300 tabular-nums">
              {answeredCount} / 30
            </p>
          </div>
        </div>

        {/* Section Quick-Jump Navigation */}
        <div className="mt-5 pt-4 border-t border-white/10 flex flex-wrap gap-2">
          {[
            { id: 'core-profile', label: 'Core Profile' },
            { id: 'section-1', label: 'Sec 1: Tech & Programming (1–10)' },
            { id: 'section-2', label: 'Sec 2: Work Type (11–15)' },
            { id: 'section-3', label: 'Sec 3: Soft Skills (16–22)' },
            { id: 'section-4', label: 'Sec 4: Interests (23–27)' },
            { id: 'section-5', label: 'Sec 5: Subjects & Direction (28–30)' },
          ].map((sec) => (
            <button
              key={sec.id}
              type="button"
              onClick={() => jumpToSection(sec.id)}
              className="rounded-md bg-white/8 px-3 py-1.5 text-xs font-medium text-slate-200 hover:bg-[#6D28D9] hover:text-white transition-colors whitespace-nowrap"
            >
              {sec.label}
            </button>
          ))}
        </div>
      </section>

      {errors.length > 0 && (
        <div role="alert" className="rounded-xl border border-red-200 bg-red-50 p-5 text-red-900">
          <div className="flex items-start gap-3">
            <AlertCircle className="h-5 w-5 text-red-600 shrink-0 mt-0.5" />
            <div className="space-y-1.5">
              <p className="text-sm font-semibold text-red-900">
                Please correct the following {errors.length === 1 ? 'issue' : `${errors.length} issues`} before submitting:
              </p>
              <ul className="list-disc pl-5 text-sm space-y-1 text-red-800">
                {errors.map((err) => (
                  <li key={err}>{err}</li>
                ))}
              </ul>
            </div>
          </div>
        </div>
      )}

      <form onSubmit={handleSubmit} noValidate className="space-y-6">
        {/* CORE EXISTING PROFILE FIELDS (PRESERVED COMPLETELY) */}
        <section
          id="core-profile"
          className="scroll-mt-20 rounded-xl bg-white border border-slate-200 p-6 sm:p-8 space-y-6"
        >
          <div className="border-b border-slate-200 pb-4">
            <h2 className="font-display text-lg font-bold text-[#0B132B]">
              Student Profile & Core Selections
            </h2>
            <p className="text-xs text-slate-500 mt-0.5">
              Existing assessment fields preserved in full—fields start empty with no placeholder student details.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-5">
            <div>
              <label htmlFor="student_name" className="block text-sm font-semibold text-[#0B132B]">
                Student Name <span className="text-red-600">*</span>
              </label>
              <input
                id="student_name"
                type="text"
                value={form.student_name}
                onChange={(e) => setForm((p) => ({ ...p, student_name: e.target.value }))}
                placeholder="Enter your full name"
                className="mt-1.5 w-full rounded-lg border border-slate-300 bg-white px-3.5 py-2.5 text-sm text-slate-900 placeholder:text-slate-400 focus:border-[#6D28D9] focus:outline-none focus:ring-2 focus:ring-[#6D28D9]/20"
              />
            </div>

            <div>
              <label
                htmlFor="education_qualification"
                className="block text-sm font-semibold text-[#0B132B]"
              >
                Education Qualification <span className="text-red-600">*</span>
              </label>
              <select
                id="education_qualification"
                value={form.education_qualification}
                onChange={(e) =>
                  setForm((p) => ({ ...p, education_qualification: e.target.value }))
                }
                className="mt-1.5 w-full rounded-lg border border-slate-300 bg-white px-3.5 py-2.5 text-sm text-slate-900 focus:border-[#6D28D9] focus:outline-none focus:ring-2 focus:ring-[#6D28D9]/20"
              >
                <option value="">Select education qualification</option>
                {options.education_levels.map((level) => (
                  <option key={level} value={level}>
                    {level}
                  </option>
                ))}
              </select>
            </div>

            <div>
              <label
                htmlFor="degree_department"
                className="block text-sm font-semibold text-[#0B132B]"
              >
                Degree / Department <span className="text-red-600">*</span>
              </label>
              <select
                id="degree_department"
                value={form.degree_department}
                onChange={(e) => setForm((p) => ({ ...p, degree_department: e.target.value }))}
                className="mt-1.5 w-full rounded-lg border border-slate-300 bg-white px-3.5 py-2.5 text-sm text-slate-900 focus:border-[#6D28D9] focus:outline-none focus:ring-2 focus:ring-[#6D28D9]/20"
              >
                <option value="">Select degree or department</option>
                {options.degree_departments.map((dept) => (
                  <option key={dept} value={dept}>
                    {dept}
                  </option>
                ))}
              </select>
            </div>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
            <div>
              <label
                htmlFor="programming_knowledge"
                className="block text-sm font-semibold text-[#0B132B]"
              >
                Programming Knowledge <span className="text-red-600">*</span>
              </label>
              <select
                id="programming_knowledge"
                value={form.programming_knowledge}
                onChange={(e) => setForm((p) => ({ ...p, programming_knowledge: e.target.value }))}
                className="mt-1.5 w-full rounded-lg border border-slate-300 bg-white px-3.5 py-2.5 text-sm text-slate-900 focus:border-[#6D28D9] focus:outline-none focus:ring-2 focus:ring-[#6D28D9]/20"
              >
                <option value="">Select programming proficiency</option>
                {options.programming_levels.map((level) => (
                  <option key={level} value={level}>
                    {level}
                  </option>
                ))}
              </select>
            </div>

            <div>
              <label
                htmlFor="preferred_work_type"
                className="block text-sm font-semibold text-[#0B132B]"
              >
                Preferred Work Type <span className="text-red-600">*</span>
              </label>
              <select
                id="preferred_work_type"
                value={form.preferred_work_type}
                onChange={(e) => setForm((p) => ({ ...p, preferred_work_type: e.target.value }))}
                className="mt-1.5 w-full rounded-lg border border-slate-300 bg-white px-3.5 py-2.5 text-sm text-slate-900 focus:border-[#6D28D9] focus:outline-none focus:ring-2 focus:ring-[#6D28D9]/20"
              >
                <option value="">Select preferred work style</option>
                {options.preferred_work_types.map((work) => (
                  <option key={work} value={work}>
                    {work}
                  </option>
                ))}
              </select>
            </div>
          </div>

          <div className="pt-4 border-t border-slate-100 space-y-6">
            <MultiSelectGrid
              title="Technical Skills"
              helper="Select all tools you have practiced (may be left empty if None or Beginner programming)."
              items={options.technical_skills}
              selected={form.technical_skills}
              onToggle={(item) => toggleCoreArrayField('technical_skills', item)}
            />
            <MultiSelectGrid
              title="Soft Skills *"
              helper="Select at least 1 interpersonal or analytical strength."
              items={options.soft_skills}
              selected={form.soft_skills}
              onToggle={(item) => toggleCoreArrayField('soft_skills', item)}
            />
            <MultiSelectGrid
              title="Areas of Interest *"
              helper="Select at least 1 technology or career domain."
              items={options.areas_of_interest}
              selected={form.areas_of_interest}
              onToggle={(item) => toggleCoreArrayField('areas_of_interest', item)}
            />
            <MultiSelectGrid
              title="Favourite Subjects *"
              helper="Select at least 1 academic subject you enjoy studying."
              items={options.favourite_subjects}
              selected={form.favourite_subjects}
              onToggle={(item) => toggleCoreArrayField('favourite_subjects', item)}
            />
          </div>
        </section>

        {/* SECTION 1: TECHNICAL SKILLS & PROGRAMMING KNOWLEDGE (Q1–Q10) */}
        <section
          id="section-1"
          className="scroll-mt-20 rounded-xl bg-white border border-slate-200 p-6 sm:p-8"
        >
          <div className="border-b border-slate-200 pb-4 mb-2">
            <p className="text-xs font-semibold text-[#6D28D9]">Questions 1 – 10</p>
            <h2 className="mt-0.5 font-display text-lg font-bold text-[#0B132B]">
              Section 1: Technical Skills & Programming Knowledge
            </h2>
          </div>

          <div className="divide-y divide-slate-100">
            <SingleSelectDropdown
              number={1}
              id="q01_most_confident_skill"
              question="Which technical skill are you most confident in?"
              placeholder="Select your strongest technical skill"
              items={options.single_select_questions.q01_most_confident_skill ?? []}
              value={form.responses.q01_most_confident_skill}
              onChange={(val) => setQuestionValue('q01_most_confident_skill', val)}
            />

            <RatingQuestion
              number={2}
              question="How comfortable are you with Python programming?"
              value={form.responses.q02_python_comfort}
              scale={PROFICIENCY_SCALE}
              onChange={(val) => setQuestionValue('q02_python_comfort', val)}
            />

            <RatingQuestion
              number={3}
              question="How familiar are you with SQL and database management?"
              value={form.responses.q03_sql_familiarity}
              scale={PROFICIENCY_SCALE}
              onChange={(val) => setQuestionValue('q03_sql_familiarity', val)}
            />

            <RatingQuestion
              number={4}
              question="How comfortable are you working with Excel and data analysis?"
              value={form.responses.q04_excel_comfort}
              scale={PROFICIENCY_SCALE}
              onChange={(val) => setQuestionValue('q04_excel_comfort', val)}
            />

            <SingleChoiceButtons
              number={5}
              question="Have you worked with Machine Learning algorithms?"
              items={options.single_select_questions.q05_ml_algorithms ?? []}
              value={form.responses.q05_ml_algorithms}
              onChange={(val) => setQuestionValue('q05_ml_algorithms', val)}
            />

            <RatingQuestion
              number={6}
              question="How familiar are you with HTML, CSS and JavaScript?"
              value={form.responses.q06_web_basics_familiarity}
              scale={PROFICIENCY_SCALE}
              onChange={(val) => setQuestionValue('q06_web_basics_familiarity', val)}
            />

            <SingleChoiceButtons
              number={7}
              question="Have you developed applications using React or Node.js?"
              items={options.single_select_questions.q07_react_node_dev ?? []}
              value={form.responses.q07_react_node_dev}
              onChange={(val) => setQuestionValue('q07_react_node_dev', val)}
            />

            <RatingQuestion
              number={8}
              question="How comfortable are you with Java or C++ programming?"
              value={form.responses.q08_java_cpp_comfort}
              scale={PROFICIENCY_SCALE}
              onChange={(val) => setQuestionValue('q08_java_cpp_comfort', val)}
            />

            <RatingQuestion
              number={9}
              question="How familiar are you with Git and Version Control?"
              value={form.responses.q09_git_familiarity}
              scale={PROFICIENCY_SCALE}
              onChange={(val) => setQuestionValue('q09_git_familiarity', val)}
            />

            <div className="pt-4">
              <MultiSelectGrid
                title="10. Which technical area would you like to improve next? *"
                helper="Select 1 or more technical skills you plan to learn or strengthen."
                items={options.multi_select_questions.q10_improve_next ?? options.technical_skills}
                selected={form.responses.q10_improve_next}
                onToggle={(item) => toggleQuestionMulti('q10_improve_next', item)}
              />
            </div>
          </div>
        </section>

        {/* SECTION 2: PREFERRED WORK TYPE (Q11–Q15) */}
        <section
          id="section-2"
          className="scroll-mt-20 rounded-xl bg-white border border-slate-200 p-6 sm:p-8"
        >
          <div className="border-b border-slate-200 pb-4 mb-2">
            <p className="text-xs font-semibold text-[#6D28D9]">Questions 11 – 15</p>
            <h2 className="mt-0.5 font-display text-lg font-bold text-[#0B132B]">
              Section 2: Preferred Work Type
            </h2>
          </div>

          <div className="divide-y divide-slate-100">
            <SingleSelectDropdown
              number={11}
              id="q11_enjoyed_work_type"
              question="What type of work do you enjoy most?"
              placeholder="Select the work style you enjoy most"
              items={options.single_select_questions.q11_enjoyed_work_type ?? options.preferred_work_types}
              value={form.responses.q11_enjoyed_work_type}
              onChange={(val) => setQuestionValue('q11_enjoyed_work_type', val)}
            />

            <SingleChoiceButtons
              number={12}
              question="Do you prefer working independently or in a team?"
              items={options.single_select_questions.q12_team_vs_independent ?? []}
              value={form.responses.q12_team_vs_independent}
              onChange={(val) => setQuestionValue('q12_team_vs_independent', val)}
            />

            <SingleChoiceButtons
              number={13}
              question="Would you prefer coding, analysing data, designing or managing projects?"
              items={options.single_select_questions.q13_core_activity_pref ?? []}
              value={form.responses.q13_core_activity_pref}
              onChange={(val) => setQuestionValue('q13_core_activity_pref', val)}
            />

            <RatingQuestion
              number={14}
              question="Do you enjoy solving technical problems?"
              value={form.responses.q14_technical_problem_solving}
              scale={INTEREST_SCALE}
              onChange={(val) => setQuestionValue('q14_technical_problem_solving', val)}
            />

            <SingleChoiceButtons
              number={15}
              question="Would you prefer working on practical projects or theoretical research?"
              items={options.single_select_questions.q15_practical_vs_research ?? []}
              value={form.responses.q15_practical_vs_research}
              onChange={(val) => setQuestionValue('q15_practical_vs_research', val)}
            />
          </div>
        </section>

        {/* SECTION 3: SOFT SKILLS (Q16–Q22) */}
        <section
          id="section-3"
          className="scroll-mt-20 rounded-xl bg-white border border-slate-200 p-6 sm:p-8"
        >
          <div className="border-b border-slate-200 pb-4 mb-2">
            <p className="text-xs font-semibold text-[#6D28D9]">Questions 16 – 22</p>
            <h2 className="mt-0.5 font-display text-lg font-bold text-[#0B132B]">
              Section 3: Soft Skills
            </h2>
          </div>

          <div className="divide-y divide-slate-100">
            <RatingQuestion
              number={16}
              question="How confident are you in problem-solving?"
              value={form.responses.q16_problem_solving_conf}
              scale={CONFIDENCE_SCALE}
              onChange={(val) => setQuestionValue('q16_problem_solving_conf', val)}
            />
            <RatingQuestion
              number={17}
              question="How strong are your analytical thinking skills?"
              value={form.responses.q17_analytical_thinking}
              scale={CONFIDENCE_SCALE}
              onChange={(val) => setQuestionValue('q17_analytical_thinking', val)}
            />
            <RatingQuestion
              number={18}
              question="How comfortable are you communicating technical ideas?"
              value={form.responses.q18_tech_communication}
              scale={CONFIDENCE_SCALE}
              onChange={(val) => setQuestionValue('q18_tech_communication', val)}
            />
            <RatingQuestion
              number={19}
              question="How would you rate your creativity?"
              value={form.responses.q19_creativity_rating}
              scale={CONFIDENCE_SCALE}
              onChange={(val) => setQuestionValue('q19_creativity_rating', val)}
            />
            <RatingQuestion
              number={20}
              question="How comfortable are you taking leadership responsibilities?"
              value={form.responses.q20_leadership_comfort}
              scale={CONFIDENCE_SCALE}
              onChange={(val) => setQuestionValue('q20_leadership_comfort', val)}
            />
            <RatingQuestion
              number={21}
              question="How effectively do you collaborate with team members?"
              value={form.responses.q21_team_collaboration}
              scale={CONFIDENCE_SCALE}
              onChange={(val) => setQuestionValue('q21_team_collaboration', val)}
            />
            <RatingQuestion
              number={22}
              question="How good are you at identifying small errors and details?"
              value={form.responses.q22_attention_to_detail}
              scale={CONFIDENCE_SCALE}
              onChange={(val) => setQuestionValue('q22_attention_to_detail', val)}
            />
          </div>
        </section>

        {/* SECTION 4: AREAS OF INTEREST (Q23–Q27) */}
        <section
          id="section-4"
          className="scroll-mt-20 rounded-xl bg-white border border-slate-200 p-6 sm:p-8"
        >
          <div className="border-b border-slate-200 pb-4 mb-2">
            <p className="text-xs font-semibold text-[#6D28D9]">Questions 23 – 27</p>
            <h2 className="mt-0.5 font-display text-lg font-bold text-[#0B132B]">
              Section 4: Areas of Interest
            </h2>
          </div>

          <div className="divide-y divide-slate-100">
            <SingleSelectDropdown
              number={23}
              id="q23_top_tech_domain"
              question="Which technology domain interests you the most?"
              placeholder="Select your primary technology domain"
              items={options.single_select_questions.q23_top_tech_domain ?? options.areas_of_interest}
              value={form.responses.q23_top_tech_domain}
              onChange={(val) => setQuestionValue('q23_top_tech_domain', val)}
            />
            <RatingQuestion
              number={24}
              question="Are you interested in Artificial Intelligence and Machine Learning?"
              value={form.responses.q24_ai_ml_interest}
              scale={INTEREST_SCALE}
              onChange={(val) => setQuestionValue('q24_ai_ml_interest', val)}
            />
            <RatingQuestion
              number={25}
              question="How interested are you in Data Analytics and Visualization?"
              value={form.responses.q25_data_viz_interest}
              scale={INTEREST_SCALE}
              onChange={(val) => setQuestionValue('q25_data_viz_interest', val)}
            />
            <RatingQuestion
              number={26}
              question="Would you enjoy developing websites or mobile applications?"
              value={form.responses.q26_web_mobile_interest}
              scale={INTEREST_SCALE}
              onChange={(val) => setQuestionValue('q26_web_mobile_interest', val)}
            />
            <div className="pt-4">
              <MultiSelectGrid
                title="27. Are you interested in Cybersecurity, Cloud Computing or DevOps? *"
                helper="Select all areas that interest you, or choose 'Not currently interested'."
                items={options.multi_select_questions.q27_sec_cloud_devops_interest ?? []}
                selected={form.responses.q27_sec_cloud_devops_interest}
                onToggle={(item) => toggleQuestionMulti('q27_sec_cloud_devops_interest', item)}
                columns="compact"
              />
            </div>
          </div>
        </section>

        {/* SECTION 5: FAVOURITE SUBJECTS & CAREER DIRECTION (Q28–Q30) */}
        <section
          id="section-5"
          className="scroll-mt-20 rounded-xl bg-white border border-slate-200 p-6 sm:p-8"
        >
          <div className="border-b border-slate-200 pb-4 mb-2">
            <p className="text-xs font-semibold text-[#6D28D9]">Questions 28 – 30</p>
            <h2 className="mt-0.5 font-display text-lg font-bold text-[#0B132B]">
              Section 5: Favourite Subjects & Career Direction
            </h2>
          </div>

          <div className="divide-y divide-slate-100">
            <SingleSelectDropdown
              number={28}
              id="q28_favourite_subject_top"
              question="Which academic subject do you enjoy studying the most?"
              placeholder="Select your favourite academic subject"
              items={
                options.single_select_questions.q28_favourite_subject_top ??
                options.favourite_subjects
              }
              value={form.responses.q28_favourite_subject_top}
              onChange={(val) => setQuestionValue('q28_favourite_subject_top', val)}
            />

            <SingleChoiceButtons
              number={29}
              question="Do you prefer Mathematics, Statistics, Programming, Design or Business-related subjects?"
              items={options.single_select_questions.q29_subject_cluster_pref ?? []}
              value={form.responses.q29_subject_cluster_pref}
              onChange={(val) => setQuestionValue('q29_subject_cluster_pref', val)}
            />

            <div className="pt-4">
              <MultiSelectGrid
                title="30. Which career field would you most like to explore in the future? *"
                helper="Select 1 or more career fields you are interested in exploring."
                items={options.multi_select_questions.q30_career_field_explore ?? []}
                selected={form.responses.q30_career_field_explore}
                onToggle={(item) => toggleQuestionMulti('q30_career_field_explore', item)}
                columns="compact"
              />
            </div>
          </div>
        </section>

        {/* Submit & Reset Bar */}
        <section className="rounded-xl bg-white border border-slate-200 p-5 flex flex-wrap items-center justify-between gap-4">
          <div className="flex items-center gap-4">
            <button
              type="button"
              onClick={handleReset}
              className="inline-flex items-center gap-2 rounded-lg border border-slate-300 bg-white px-4 py-2.5 text-sm font-medium text-slate-700 hover:bg-slate-50 transition-colors whitespace-nowrap"
            >
              <RotateCcw className="h-4 w-4" />
              <span>Reset Form</span>
            </button>
            <span className="text-xs font-mono tabular-nums text-slate-600">
              {answeredCount} of 30 questions answered
            </span>
          </div>

          <button
            type="submit"
            disabled={submitting}
            className="inline-flex items-center gap-2 rounded-lg bg-[#6D28D9] px-6 py-2.5 text-sm font-semibold text-white hover:bg-[#5B21B6] disabled:opacity-60 transition-colors whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#6D28D9]"
          >
            {submitting ? (
              <>
                <Loader2 className="h-4 w-4 animate-spin" />
                <span>Running Random Forest Model…</span>
              </>
            ) : (
              <>
                <Sparkles className="h-4 w-4" />
                <span>Predict Career Recommendations</span>
              </>
            )}
          </button>
        </section>
      </form>

      {/* Verification Scenario Loader (Populates profile + all 30 questions for QA testing) */}
      <section className="rounded-xl bg-white border border-slate-200 p-5">
        <div className="flex flex-wrap items-baseline justify-between gap-2">
          <div>
            <h3 className="font-display text-sm font-bold text-[#0B132B]">
              Quick Verification Scenarios
            </h3>
            <p className="text-xs text-slate-500 mt-0.5">
              Optional presets to populate all core fields and 30 career questions for testing the Random Forest model and input validation.
            </p>
          </div>
          <span className="text-xs text-slate-400">Populates form for manual review before submit</span>
        </div>
        <div className="mt-3 flex flex-wrap gap-2">
          {VERIFICATION_SCENARIOS.map((scenario) => (
            <button
              key={scenario.label}
              type="button"
              onClick={() => {
                setForm(scenario.payload);
                setErrors([]);
              }}
              className="rounded-lg border border-slate-200 bg-slate-50 px-3 py-1.5 text-xs font-medium text-slate-700 hover:border-[#6D28D9] hover:text-[#6D28D9] transition-colors whitespace-nowrap"
            >
              {scenario.label}
            </button>
          ))}
        </div>
      </section>
    </div>
  );
}
