import type {
  AssessmentQuestionResponses,
  CareerExplanation,
  CareerProfile,
  ModelArtifactSummary,
  PredictionResponse,
  StudentAssessmentInput,
} from '../types/career';

const NAME_PATTERN = /^[A-Za-z][A-Za-z\s.'-]{1,79}$/;

const PROGRAMMING_LEVEL_MAP: Record<string, number> = {
  None: 0,
  Beginner: 1,
  Intermediate: 2,
  Advanced: 3,
};

export const EMPTY_QUESTION_RESPONSES: AssessmentQuestionResponses = {
  q01_most_confident_skill: '',
  q02_python_comfort: null,
  q03_sql_familiarity: null,
  q04_excel_comfort: null,
  q05_ml_algorithms: '',
  q06_web_basics_familiarity: null,
  q07_react_node_dev: '',
  q08_java_cpp_comfort: null,
  q09_git_familiarity: null,
  q10_improve_next: [],
  q11_enjoyed_work_type: '',
  q12_team_vs_independent: '',
  q13_core_activity_pref: '',
  q14_technical_problem_solving: null,
  q15_practical_vs_research: '',
  q16_problem_solving_conf: null,
  q17_analytical_thinking: null,
  q18_tech_communication: null,
  q19_creativity_rating: null,
  q20_leadership_comfort: null,
  q21_team_collaboration: null,
  q22_attention_to_detail: null,
  q23_top_tech_domain: '',
  q24_ai_ml_interest: null,
  q25_data_viz_interest: null,
  q26_web_mobile_interest: null,
  q27_sec_cloud_devops_interest: [],
  q28_favourite_subject_top: '',
  q29_subject_cluster_pref: '',
  q30_career_field_explore: [],
};

const QUESTION_SHORT_LABELS: Record<keyof AssessmentQuestionResponses, string> = {
  q01_most_confident_skill: 'Q1 (Most confident technical skill)',
  q02_python_comfort: 'Q2 (Python comfort)',
  q03_sql_familiarity: 'Q3 (SQL familiarity)',
  q04_excel_comfort: 'Q4 (Excel comfort)',
  q05_ml_algorithms: 'Q5 (ML algorithms experience)',
  q06_web_basics_familiarity: 'Q6 (HTML/CSS/JS familiarity)',
  q07_react_node_dev: 'Q7 (React/Node.js experience)',
  q08_java_cpp_comfort: 'Q8 (Java/C++ comfort)',
  q09_git_familiarity: 'Q9 (Git familiarity)',
  q10_improve_next: 'Q10 (Technical area to improve next)',
  q11_enjoyed_work_type: 'Q11 (Most enjoyed work type)',
  q12_team_vs_independent: 'Q12 (Independent vs. team preference)',
  q13_core_activity_pref: 'Q13 (Preferred core activity)',
  q14_technical_problem_solving: 'Q14 (Solving technical problems)',
  q15_practical_vs_research: 'Q15 (Practical vs. theoretical research)',
  q16_problem_solving_conf: 'Q16 (Problem-solving confidence)',
  q17_analytical_thinking: 'Q17 (Analytical thinking)',
  q18_tech_communication: 'Q18 (Communicating technical ideas)',
  q19_creativity_rating: 'Q19 (Creativity)',
  q20_leadership_comfort: 'Q20 (Leadership comfort)',
  q21_team_collaboration: 'Q21 (Team collaboration)',
  q22_attention_to_detail: 'Q22 (Attention to detail)',
  q23_top_tech_domain: 'Q23 (Top technology domain)',
  q24_ai_ml_interest: 'Q24 (AI & ML interest)',
  q25_data_viz_interest: 'Q25 (Data Analytics & Visualization interest)',
  q26_web_mobile_interest: 'Q26 (Web/mobile app development interest)',
  q27_sec_cloud_devops_interest: 'Q27 (Cybersecurity/Cloud/DevOps interest)',
  q28_favourite_subject_top: 'Q28 (Most enjoyed subject)',
  q29_subject_cluster_pref: 'Q29 (Preferred subject cluster)',
  q30_career_field_explore: 'Q30 (Career fields to explore)',
};

export function countAnsweredQuestions(
  responses: AssessmentQuestionResponses,
  options: ModelArtifactSummary['options'],
): number {
  let count = 0;

  for (const key of options.rating_question_keys) {
    const val = responses[key];
    if (typeof val === 'number' && val >= 1 && val <= 5) {
      count += 1;
    }
  }
  for (const [key, allowed] of Object.entries(options.single_select_questions)) {
    const val = responses[key as keyof AssessmentQuestionResponses];
    if (typeof val === 'string' && allowed.includes(val)) {
      count += 1;
    }
  }
  for (const [key, allowed] of Object.entries(options.multi_select_questions)) {
    const val = responses[key as keyof AssessmentQuestionResponses];
    if (Array.isArray(val) && val.length > 0 && val.every((v) => allowed.includes(v))) {
      count += 1;
    }
  }
  return count;
}

export function validateAssessmentClient(
  input: StudentAssessmentInput,
  options: ModelArtifactSummary['options'],
): string[] {
  const errors: string[] = [];
  const name = (input.student_name ?? '').trim();

  if (!name) {
    errors.push('Student Name is required.');
  } else if (name.length < 2) {
    errors.push('Student Name must be at least 2 characters long.');
  } else if (name.length > 80) {
    errors.push('Student Name must be 80 characters or fewer.');
  } else if (!NAME_PATTERN.test(name)) {
    errors.push(
      'Student Name should start with a letter and contain only letters, spaces, periods, hyphens, or apostrophes.',
    );
  }

  if (!options.education_levels.includes(input.education_qualification)) {
    errors.push('Please select a valid Education Qualification.');
  }
  if (!options.degree_departments.includes(input.degree_department)) {
    errors.push('Please select a valid Degree / Department.');
  }
  if (!options.programming_levels.includes(input.programming_knowledge)) {
    errors.push('Please select a valid Programming Knowledge level.');
  }
  if (!options.preferred_work_types.includes(input.preferred_work_type)) {
    errors.push('Please select a valid Preferred Work Type.');
  }

  if (!Array.isArray(input.soft_skills) || input.soft_skills.length === 0) {
    errors.push('Please select at least 1 Soft Skill.');
  }
  if (!Array.isArray(input.areas_of_interest) || input.areas_of_interest.length === 0) {
    errors.push('Please select at least 1 Area of Interest.');
  }
  if (!Array.isArray(input.favourite_subjects) || input.favourite_subjects.length === 0) {
    errors.push('Please select at least 1 Favourite Subject.');
  }
  if (
    (!Array.isArray(input.technical_skills) || input.technical_skills.length === 0) &&
    (input.programming_knowledge === 'Intermediate' || input.programming_knowledge === 'Advanced')
  ) {
    errors.push(
      'You selected Intermediate or Advanced Programming Knowledge—please also select at least 1 Technical Skill.',
    );
  }

  const responses = input.responses ?? EMPTY_QUESTION_RESPONSES;

  const missingRatings: string[] = [];
  for (const key of options.rating_question_keys) {
    const val = responses[key];
    if (typeof val !== 'number' || Number.isNaN(val) || val < 1 || val > 5) {
      missingRatings.push(QUESTION_SHORT_LABELS[key]);
    }
  }
  if (missingRatings.length > 0) {
    const preview = missingRatings.slice(0, 4).join(', ');
    const extra = missingRatings.length > 4 ? ` (+${missingRatings.length - 4} more)` : '';
    errors.push(`Please select a 1–5 rating for: ${preview}${extra}.`);
  }

  const missingSingles: string[] = [];
  for (const [key, allowed] of Object.entries(options.single_select_questions)) {
    const val = responses[key as keyof AssessmentQuestionResponses];
    if (typeof val !== 'string' || !allowed.includes(val)) {
      missingSingles.push(QUESTION_SHORT_LABELS[key as keyof AssessmentQuestionResponses]);
    }
  }
  if (missingSingles.length > 0) {
    const preview = missingSingles.slice(0, 4).join(', ');
    const extra = missingSingles.length > 4 ? ` (+${missingSingles.length - 4} more)` : '';
    errors.push(`Please select an answer for: ${preview}${extra}.`);
  }

  for (const [key, allowed] of Object.entries(options.multi_select_questions)) {
    const val = responses[key as keyof AssessmentQuestionResponses];
    if (!Array.isArray(val) || val.length === 0) {
      errors.push(
        `Please select at least 1 option for ${QUESTION_SHORT_LABELS[key as keyof AssessmentQuestionResponses]}.`,
      );
    } else if (val.some((item) => !allowed.includes(item))) {
      errors.push(
        `Unrecognized option selected for ${QUESTION_SHORT_LABELS[key as keyof AssessmentQuestionResponses]}.`,
      );
    }
  }

  return errors;
}

function buildExplanation(
  career: string,
  student: StudentAssessmentInput,
  profile: CareerProfile,
  options: ModelArtifactSummary['options'],
): CareerExplanation {
  const req = profile.verified_market_requirements;
  const studentTech = new Set(student.technical_skills);
  if (options.technical_skills.includes(student.responses.q01_most_confident_skill)) {
    studentTech.add(student.responses.q01_most_confident_skill);
  }
  const studentSoft = new Set(student.soft_skills);
  const studentInterests = new Set(student.areas_of_interest);
  if (options.areas_of_interest.includes(student.responses.q23_top_tech_domain)) {
    studentInterests.add(student.responses.q23_top_tech_domain);
  }
  const studentSubjects = new Set(student.favourite_subjects);
  if (options.favourite_subjects.includes(student.responses.q28_favourite_subject_top)) {
    studentSubjects.add(student.responses.q28_favourite_subject_top);
  }

  const matchedTech = req.required_technical_skills.filter((s) => studentTech.has(s));
  const missingTech = req.required_technical_skills.filter((s) => !studentTech.has(s));
  const matchedSoft = req.required_soft_skills.filter((s) => studentSoft.has(s));
  const matchedInterests = profile.aligned_interests.filter((i) => studentInterests.has(i));
  const matchedSubjects = profile.aligned_subjects.filter((s) => studentSubjects.has(s));
  const workAligned =
    profile.aligned_work_types.includes(student.preferred_work_type) ||
    profile.aligned_work_types.includes(student.responses.q11_enjoyed_work_type);

  const reasons: string[] = [];
  if (matchedTech.length > 0) {
    reasons.push(
      `Your technical strengths in ${matchedTech.join(', ')} align directly with core ${career} workflows.`,
    );
  } else {
    reasons.push(
      `Even with limited overlapping technical tools today, your 30-question profile aligns with entry pathways into ${career}; focusing on ${missingTech.slice(0, 3).join(', ')} will accelerate readiness.`,
    );
  }
  if (matchedInterests.length > 0) {
    reasons.push(
      `Your interest in ${matchedInterests.join(', ')} matches the day-to-day focus of ${career} roles.`,
    );
  }
  if (student.responses.q13_core_activity_pref) {
    reasons.push(
      `Your preference for ${student.responses.q13_core_activity_pref.toLowerCase()} reinforces the practical responsibilities of a ${career}.`,
    );
  }
  if (matchedSoft.length > 0) {
    reasons.push(
      `Soft skills such as ${matchedSoft.slice(0, 3).join(', ')} are strongly valued in ${career} teams.`,
    );
  }
  if (matchedSubjects.length > 0) {
    reasons.push(
      `Your preference for ${matchedSubjects.slice(0, 2).join(', ')} supports the conceptual foundation of this path.`,
    );
  }

  const suggestedLearningPath = profile.educational_suggestions.learning_roadmap.map(
    (step) => `${step.step} (${step.duration})`,
  );

  return {
    summary: reasons.join(' '),
    reasons,
    matched_technical_skills: matchedTech,
    missing_technical_skills: missingTech,
    matched_soft_skills: matchedSoft,
    matched_interests: matchedInterests,
    matched_subjects: matchedSubjects,
    work_type_aligned: workAligned,
    technical_skill_coverage: Number(
      ((matchedTech.length / Math.max(req.required_technical_skills.length, 1)) * 100).toFixed(1),
    ),
    soft_skill_coverage: Number(
      ((matchedSoft.length / Math.max(req.required_soft_skills.length, 1)) * 100).toFixed(1),
    ),
    suggested_learning_path: suggestedLearningPath,
  };
}

/**
 * Exact fallback inference over the exported Scikit-learn Random Forest decision trees
 * (identical 216-feature vector order as preprocessing.py).
 */
export function runExportedRandomForest(
  input: StudentAssessmentInput,
  artifact: ModelArtifactSummary,
): PredictionResponse {
  const errors = validateAssessmentClient(input, artifact.options);
  if (errors.length > 0) {
    return { ok: false, errors };
  }

  const trees = artifact.fallback_forest_trees ?? [];
  if (trees.length === 0) {
    return {
      ok: false,
      errors: ['Trained Random Forest trees are unavailable. Please run train_model.py.'],
    };
  }

  const opts = artifact.options;
  const responses = input.responses;
  const techSet = new Set(input.technical_skills);
  const softSet = new Set(input.soft_skills);
  const intSet = new Set(input.areas_of_interest);
  const subjSet = new Set(input.favourite_subjects);

  const vector: number[] = [
    PROGRAMMING_LEVEL_MAP[input.programming_knowledge] ?? 0,
    techSet.size,
    softSet.size,
    intSet.size,
    subjSet.size,
    ...opts.education_levels.map((v) => (input.education_qualification === v ? 1 : 0)),
    ...opts.degree_departments.map((v) => (input.degree_department === v ? 1 : 0)),
    ...opts.preferred_work_types.map((v) => (input.preferred_work_type === v ? 1 : 0)),
    ...opts.technical_skills.map((v) => (techSet.has(v) ? 1 : 0)),
    ...opts.soft_skills.map((v) => (softSet.has(v) ? 1 : 0)),
    ...opts.areas_of_interest.map((v) => (intSet.has(v) ? 1 : 0)),
    ...opts.favourite_subjects.map((v) => (subjSet.has(v) ? 1 : 0)),
  ];

  // Encode 17 rating questions
  for (const key of opts.rating_question_keys) {
    const val = responses[key];
    vector.push(typeof val === 'number' ? val : 3);
  }

  // Encode 10 single-select questions
  for (const [key, allowed] of Object.entries(opts.single_select_questions)) {
    const chosen = responses[key as keyof AssessmentQuestionResponses];
    for (const opt of allowed) {
      vector.push(chosen === opt ? 1 : 0);
    }
  }

  // Encode 3 multi-select questions
  for (const [key, allowed] of Object.entries(opts.multi_select_questions)) {
    const chosen = responses[key as keyof AssessmentQuestionResponses];
    const chosenSet = new Set(Array.isArray(chosen) ? chosen : []);
    for (const opt of allowed) {
      vector.push(chosenSet.has(opt) ? 1 : 0);
    }
  }

  const numClasses = artifact.classes.length;
  const sums = new Array<number>(numClasses).fill(0);

  for (const tree of trees) {
    let node = 0;
    while (tree.children_left[node] !== -1 && tree.children_right[node] !== -1) {
      const featIdx = tree.feature[node];
      const val = vector[featIdx] ?? 0;
      node = val <= tree.threshold[node] ? tree.children_left[node] : tree.children_right[node];
    }
    const leafProbs = tree.probs[node];
    for (let c = 0; c < numClasses; c += 1) {
      sums[c] += leafProbs[c] ?? 0;
    }
  }

  const allPredictions = artifact.classes
    .map((career, idx) => ({
      career,
      confidence: Number(((sums[idx] / trees.length) * 100).toFixed(2)),
    }))
    .sort((a, b) => b.confidence - a.confidence);

  const topRecommendations = allPredictions.slice(0, 3).map((item, idx) => {
    const profile = artifact.career_profiles[item.career];
    return {
      rank: idx + 1,
      career: item.career,
      confidence: item.confidence,
      tagline: profile.short_tagline,
      explanation: buildExplanation(item.career, input, profile, opts),
    };
  });

  return {
    ok: true,
    engine: 'Exported Scikit-learn RandomForestClassifier Ensemble (216 features)',
    student_summary: {
      student_name: input.student_name.trim(),
      education_qualification: input.education_qualification,
      degree_department: input.degree_department,
      technical_skills: input.technical_skills,
      programming_knowledge: input.programming_knowledge,
      soft_skills: input.soft_skills,
      areas_of_interest: input.areas_of_interest,
      favourite_subjects: input.favourite_subjects,
      preferred_work_type: input.preferred_work_type,
      questions_answered: 30,
    },
    top_recommendations: topRecommendations,
    all_predictions: allPredictions,
    advisory:
      input.technical_skills.length === 0
        ? 'You did not select any technical skills yet. Recommendations are weighted toward your 30-question responses, interests, subjects, soft skills, and work preferences, with beginner-friendly upskilling guidance.'
        : null,
    probability_chart_png: null,
  };
}
