export interface RoadmapStep {
  step: string;
  duration: string;
  focus: string;
}

export interface CareerProfile {
  short_tagline: string;
  description: string;
  verified_market_requirements: {
    required_technical_skills: string[];
    required_soft_skills: string[];
    recommended_programming_languages: string[];
    entry_level_job_roles: string[];
    market_note: string;
  };
  educational_suggestions: {
    beginner_projects: string[];
    learning_roadmap: RoadmapStep[];
    recommended_courses_topics: string[];
  };
  aligned_interests: string[];
  aligned_subjects: string[];
  aligned_work_types: string[];
}

export interface AssessmentQuestionResponses {
  q01_most_confident_skill: string;
  q02_python_comfort: number | null;
  q03_sql_familiarity: number | null;
  q04_excel_comfort: number | null;
  q05_ml_algorithms: string;
  q06_web_basics_familiarity: number | null;
  q07_react_node_dev: string;
  q08_java_cpp_comfort: number | null;
  q09_git_familiarity: number | null;
  q10_improve_next: string[];
  q11_enjoyed_work_type: string;
  q12_team_vs_independent: string;
  q13_core_activity_pref: string;
  q14_technical_problem_solving: number | null;
  q15_practical_vs_research: string;
  q16_problem_solving_conf: number | null;
  q17_analytical_thinking: number | null;
  q18_tech_communication: number | null;
  q19_creativity_rating: number | null;
  q20_leadership_comfort: number | null;
  q21_team_collaboration: number | null;
  q22_attention_to_detail: number | null;
  q23_top_tech_domain: string;
  q24_ai_ml_interest: number | null;
  q25_data_viz_interest: number | null;
  q26_web_mobile_interest: number | null;
  q27_sec_cloud_devops_interest: string[];
  q28_favourite_subject_top: string;
  q29_subject_cluster_pref: string;
  q30_career_field_explore: string[];
}

export interface StudentAssessmentInput {
  student_name: string;
  education_qualification: string;
  degree_department: string;
  technical_skills: string[];
  programming_knowledge: string;
  soft_skills: string[];
  areas_of_interest: string[];
  favourite_subjects: string[];
  preferred_work_type: string;
  responses: AssessmentQuestionResponses;
  questions_answered?: number;
}

export interface CareerExplanation {
  summary: string;
  reasons: string[];
  matched_technical_skills: string[];
  missing_technical_skills: string[];
  matched_soft_skills: string[];
  matched_interests: string[];
  matched_subjects: string[];
  work_type_aligned: boolean;
  technical_skill_coverage: number;
  soft_skill_coverage: number;
  suggested_learning_path?: string[];
}

export interface RankedCareerRecommendation {
  rank: number;
  career: string;
  confidence: number;
  tagline: string;
  explanation: CareerExplanation;
}

export interface PredictionResponse {
  ok: boolean;
  errors?: string[];
  engine?: string;
  student_summary?: Omit<StudentAssessmentInput, 'responses'> & {
    questions_answered?: number;
  };
  top_recommendations?: RankedCareerRecommendation[];
  all_predictions?: Array<{ career: string; confidence: number }>;
  advisory?: string | null;
  probability_chart_png?: string | null;
}

export interface PerClassMetric {
  career: string;
  precision: number;
  recall: number;
  f1_score: number;
  support: number;
}

export interface ModelMetrics {
  algorithm: string;
  n_estimators: number;
  max_depth: number;
  feature_count: number;
  question_count?: number;
  train_samples: number;
  test_samples: number;
  accuracy: number;
  precision_weighted: number;
  recall_weighted: number;
  f1_weighted: number;
  precision_macro: number;
  recall_macro: number;
  f1_macro: number;
  cv_accuracy_mean: number;
  cv_accuracy_std: number;
  per_class: PerClassMetric[];
}

export interface CleaningReport {
  initial_rows: number;
  final_rows: number;
  dropped_invalid_targets: number;
  duplicates_removed: number;
  missing_before_imputation: Record<string, number>;
  total_missing_cells_handled: number;
  imputed_modes: Record<string, string>;
  imputed_medians?: Record<string, number>;
}

export interface SerializedDecisionTree {
  feature: number[];
  threshold: number[];
  children_left: number[];
  children_right: number[];
  probs: number[][];
}

export interface ModelArtifactSummary {
  classes: string[];
  feature_names: string[];
  metrics: ModelMetrics;
  dataset_summary: {
    total_career_categories: number;
    career_distribution: Record<string, number>;
    cleaning_report: CleaningReport;
  };
  feature_importances: Array<{
    feature: string;
    label: string;
    importance: number;
  }>;
  confusion_matrix: number[][];
  options: {
    education_levels: string[];
    degree_departments: string[];
    technical_skills: string[];
    programming_levels: string[];
    soft_skills: string[];
    areas_of_interest: string[];
    favourite_subjects: string[];
    preferred_work_types: string[];
    rating_question_keys: Array<keyof AssessmentQuestionResponses>;
    single_select_questions: Record<string, string[]>;
    multi_select_questions: Record<string, string[]>;
  };
  career_profiles: Record<string, CareerProfile>;
  fallback_forest_trees?: SerializedDecisionTree[];
}

export interface ProjectFileDescriptor {
  name: string;
  description: string;
  sizeBytes: number;
  binary: boolean;
}

export type PageRoute =
  | 'home'
  | 'assessment'
  | 'recommendations'
  | 'details'
  | 'about';
