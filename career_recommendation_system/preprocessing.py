"""
Shared preprocessing, input validation, feature encoding, and explanation utilities
for the AI-Based Career Recommendation System.

Covers all core student profile fields PLUS all 30 structured career assessment
questions across 5 sections, used identically during training and inference.
"""

from __future__ import annotations

import re
from typing import Any, Dict, List, Tuple

import numpy as np
import pandas as pd

CAREER_CATEGORIES: List[str] = [
    "Data Analyst",
    "Data Scientist",
    "Machine Learning Engineer",
    "Python Developer",
    "Web Developer",
    "Software Engineer",
    "Cybersecurity Analyst",
    "Business Analyst",
    "UI/UX Designer",
    "Cloud Engineer",
]

EDUCATION_LEVELS: List[str] = [
    "High School / 12th Grade",
    "Diploma",
    "Undergraduate (Pursuing)",
    "Bachelor's Degree",
    "Master's Degree",
    "PhD / Research",
]

DEGREE_DEPARTMENTS: List[str] = [
    "Computer Science & Engineering",
    "Information Technology",
    "Data Science & AI",
    "Electronics & Communication",
    "Mathematics & Statistics",
    "Business & Commerce",
    "Design & Visual Arts",
    "Mechanical / Civil Engineering",
    "Other / General Studies",
]

TECHNICAL_SKILLS: List[str] = [
    "Python",
    "SQL",
    "Excel",
    "Statistics",
    "Machine Learning",
    "Deep Learning",
    "Data Visualization",
    "HTML/CSS",
    "JavaScript",
    "React",
    "Node.js",
    "Java",
    "C++",
    "System Design",
    "Networking",
    "Linux",
    "Cybersecurity Basics",
    "Cloud Platforms (AWS/Azure/GCP)",
    "Docker & Kubernetes",
    "Figma",
    "UI Prototyping",
    "User Research",
    "Business Strategy",
    "Power BI / Tableau",
    "Git & Version Control",
]

PROGRAMMING_LEVELS: List[str] = [
    "None",
    "Beginner",
    "Intermediate",
    "Advanced",
]

PROGRAMMING_LEVEL_MAP: Dict[str, int] = {
    "None": 0,
    "Beginner": 1,
    "Intermediate": 2,
    "Advanced": 3,
}

SOFT_SKILLS: List[str] = [
    "Problem Solving",
    "Analytical Thinking",
    "Communication",
    "Creativity",
    "Leadership",
    "Team Collaboration",
    "Attention to Detail",
    "Critical Thinking",
    "Time Management",
    "Empathy & User Focus",
    "Presentation Skills",
    "Adaptability",
]

AREAS_OF_INTEREST: List[str] = [
    "Data & Analytics",
    "Artificial Intelligence",
    "Web & App Development",
    "Software Architecture",
    "Security & Ethical Hacking",
    "Design & User Experience",
    "Business & Strategy",
    "Cloud & DevOps",
    "Automation & Scripting",
    "Research & Mathematics",
]

FAVOURITE_SUBJECTS: List[str] = [
    "Mathematics",
    "Statistics & Probability",
    "Computer Science",
    "Database Systems",
    "Algorithms & Data Structures",
    "Art & Visual Design",
    "Business & Economics",
    "Computer Networks",
    "Psychology & Human Behavior",
    "Physics & Logic",
]

PREFERRED_WORK_TYPES: List[str] = [
    "Analytical & Research-Oriented",
    "Coding & Building Systems",
    "Creative & Design-Focused",
    "Business & Client-Facing",
    "Infrastructure & Operations",
    "Security & Risk Investigation",
]

# ---------------------------------------------------------------------------
# 30 Career Assessment Questions — Answer Options & Types
# ---------------------------------------------------------------------------
Q01_CONFIDENT_SKILL_OPTIONS: List[str] = ["None / Still Exploring"] + TECHNICAL_SKILLS

Q05_ML_EXPERIENCE_OPTIONS: List[str] = [
    "No experience",
    "Studied concepts only",
    "Built small practice models",
    "Built end-to-end ML projects",
]

Q07_REACT_NODE_OPTIONS: List[str] = [
    "Never used",
    "Tried tutorials",
    "Built small web apps",
    "Built full-stack projects",
]

Q12_TEAM_PREF_OPTIONS: List[str] = [
    "Mostly independently",
    "Balanced independent & team",
    "Highly collaborative team",
    "Leading cross-functional teams",
]

Q13_CORE_ACTIVITY_OPTIONS: List[str] = [
    "Coding & engineering",
    "Analysing data & insights",
    "Designing interfaces & experiences",
    "Managing projects & business strategy",
    "Securing & operating infrastructure",
]

Q15_PRACTICAL_RESEARCH_OPTIONS: List[str] = [
    "Hands-on practical projects",
    "Mostly practical with some research",
    "Balanced practical & research",
    "Mostly theoretical & experimental research",
]

Q27_SEC_CLOUD_DEVOPS_OPTIONS: List[str] = [
    "Cybersecurity & Ethical Hacking",
    "Cloud Computing (AWS/Azure/GCP)",
    "DevOps & Containerization",
    "Network & System Hardening",
    "Not currently interested",
]

Q29_SUBJECT_CLUSTER_OPTIONS: List[str] = [
    "Mathematics",
    "Statistics",
    "Programming",
    "Design",
    "Business-related",
]

Q30_CAREER_DIRECTION_OPTIONS: List[str] = [
    "Data & Analytics",
    "AI & Machine Learning",
    "Software & Backend Engineering",
    "Web & Frontend Engineering",
    "Cybersecurity",
    "Cloud & DevOps",
    "Business & Product Analysis",
    "UI/UX & Product Design",
]

RATING_QUESTION_KEYS: List[str] = [
    "q02_python_comfort",
    "q03_sql_familiarity",
    "q04_excel_comfort",
    "q06_web_basics_familiarity",
    "q08_java_cpp_comfort",
    "q09_git_familiarity",
    "q14_technical_problem_solving",
    "q16_problem_solving_conf",
    "q17_analytical_thinking",
    "q18_tech_communication",
    "q19_creativity_rating",
    "q20_leadership_comfort",
    "q21_team_collaboration",
    "q22_attention_to_detail",
    "q24_ai_ml_interest",
    "q25_data_viz_interest",
    "q26_web_mobile_interest",
]

SINGLE_SELECT_QUESTIONS: Dict[str, List[str]] = {
    "q01_most_confident_skill": Q01_CONFIDENT_SKILL_OPTIONS,
    "q05_ml_algorithms": Q05_ML_EXPERIENCE_OPTIONS,
    "q07_react_node_dev": Q07_REACT_NODE_OPTIONS,
    "q11_enjoyed_work_type": PREFERRED_WORK_TYPES,
    "q12_team_vs_independent": Q12_TEAM_PREF_OPTIONS,
    "q13_core_activity_pref": Q13_CORE_ACTIVITY_OPTIONS,
    "q15_practical_vs_research": Q15_PRACTICAL_RESEARCH_OPTIONS,
    "q23_top_tech_domain": AREAS_OF_INTEREST,
    "q28_favourite_subject_top": FAVOURITE_SUBJECTS,
    "q29_subject_cluster_pref": Q29_SUBJECT_CLUSTER_OPTIONS,
}

MULTI_SELECT_QUESTIONS: Dict[str, List[str]] = {
    "q10_improve_next": TECHNICAL_SKILLS,
    "q27_sec_cloud_devops_interest": Q27_SEC_CLOUD_DEVOPS_OPTIONS,
    "q30_career_field_explore": Q30_CAREER_DIRECTION_OPTIONS,
}

ALL_30_QUESTION_KEYS: List[str] = [
    "q01_most_confident_skill",
    "q02_python_comfort",
    "q03_sql_familiarity",
    "q04_excel_comfort",
    "q05_ml_algorithms",
    "q06_web_basics_familiarity",
    "q07_react_node_dev",
    "q08_java_cpp_comfort",
    "q09_git_familiarity",
    "q10_improve_next",
    "q11_enjoyed_work_type",
    "q12_team_vs_independent",
    "q13_core_activity_pref",
    "q14_technical_problem_solving",
    "q15_practical_vs_research",
    "q16_problem_solving_conf",
    "q17_analytical_thinking",
    "q18_tech_communication",
    "q19_creativity_rating",
    "q20_leadership_comfort",
    "q21_team_collaboration",
    "q22_attention_to_detail",
    "q23_top_tech_domain",
    "q24_ai_ml_interest",
    "q25_data_viz_interest",
    "q26_web_mobile_interest",
    "q27_sec_cloud_devops_interest",
    "q28_favourite_subject_top",
    "q29_subject_cluster_pref",
    "q30_career_field_explore",
]

QUESTION_LABELS: Dict[str, str] = {
    "q01_most_confident_skill": "Q1. Most confident technical skill",
    "q02_python_comfort": "Q2. Python programming comfort",
    "q03_sql_familiarity": "Q3. SQL & database familiarity",
    "q04_excel_comfort": "Q4. Excel & data analysis comfort",
    "q05_ml_algorithms": "Q5. Machine Learning algorithm experience",
    "q06_web_basics_familiarity": "Q6. HTML, CSS & JavaScript familiarity",
    "q07_react_node_dev": "Q7. React / Node.js development experience",
    "q08_java_cpp_comfort": "Q8. Java or C++ programming comfort",
    "q09_git_familiarity": "Q9. Git & Version Control familiarity",
    "q10_improve_next": "Q10. Technical areas to improve next",
    "q11_enjoyed_work_type": "Q11. Most enjoyed work type",
    "q12_team_vs_independent": "Q12. Independent vs. team preference",
    "q13_core_activity_pref": "Q13. Preferred core activity",
    "q14_technical_problem_solving": "Q14. Enjoyment of solving technical problems",
    "q15_practical_vs_research": "Q15. Practical projects vs. theoretical research",
    "q16_problem_solving_conf": "Q16. Problem-solving confidence",
    "q17_analytical_thinking": "Q17. Analytical thinking strength",
    "q18_tech_communication": "Q18. Communicating technical ideas",
    "q19_creativity_rating": "Q19. Creativity rating",
    "q20_leadership_comfort": "Q20. Leadership responsibility comfort",
    "q21_team_collaboration": "Q21. Team collaboration effectiveness",
    "q22_attention_to_detail": "Q22. Identifying small errors and details",
    "q23_top_tech_domain": "Q23. Top technology domain of interest",
    "q24_ai_ml_interest": "Q24. AI & Machine Learning interest",
    "q25_data_viz_interest": "Q25. Data Analytics & Visualization interest",
    "q26_web_mobile_interest": "Q26. Website & mobile app development interest",
    "q27_sec_cloud_devops_interest": "Q27. Cybersecurity, Cloud & DevOps interest",
    "q28_favourite_subject_top": "Q28. Most enjoyed academic subject",
    "q29_subject_cluster_pref": "Q29. Preferred subject category",
    "q30_career_field_explore": "Q30. Career fields to explore in the future",
}

CORE_DATASET_COLUMNS: List[str] = [
    "education_qualification",
    "degree_department",
    "technical_skills",
    "programming_knowledge",
    "soft_skills",
    "areas_of_interest",
    "favourite_subjects",
    "preferred_work_type",
]

REQUIRED_DATASET_COLUMNS: List[str] = CORE_DATASET_COLUMNS + ALL_30_QUESTION_KEYS + ["career"]

NAME_PATTERN = re.compile(r"^[A-Za-z][A-Za-z\s.'-]{1,79}$")


def parse_multilabel_field(value: Any) -> List[str]:
    """Parse a semicolon-separated string or Python list into clean unique tokens."""
    if value is None or (isinstance(value, float) and np.isnan(value)):
        return []
    if isinstance(value, (list, tuple, set)):
        raw_items = [str(item).strip() for item in value]
    else:
        text = str(value).strip()
        if not text or text.lower() in {"none", "nan", "n/a", "null"}:
            return []
        raw_items = [part.strip() for part in text.split(";")]
    seen = set()
    cleaned = []
    for item in raw_items:
        if item and item.lower() not in {"none", "nan", "n/a"} and item not in seen:
            seen.add(item)
            cleaned.append(item)
    return cleaned


def parse_rating_value(value: Any) -> float:
    """Safely parse a 1-5 rating into float (or NaN if invalid/missing)."""
    if value is None or value == "":
        return float("nan")
    try:
        num = float(value)
        if np.isnan(num) or num < 1.0 or num > 5.0:
            return float("nan")
        return float(round(num))
    except (TypeError, ValueError):
        return float("nan")


def clean_dataset(df: pd.DataFrame) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """
    Clean raw dataset covering all existing fields + all 30 assessment questions:
      1. Validate required schema columns.
      2. Normalize blank strings to NaN and numeric ratings to 1-5.
      3. Record missing value counts before imputation.
      4. Drop rows missing a valid career target label.
      5. Impute categorical columns with mode, numeric ratings with median, multi-label fields with 'None'.
      6. Remove exact duplicate rows.
    """
    missing_cols = [c for c in REQUIRED_DATASET_COLUMNS if c not in df.columns]
    if missing_cols:
        raise ValueError(f"Dataset is missing required columns: {', '.join(missing_cols)}")

    cleaned = df[REQUIRED_DATASET_COLUMNS].copy()
    initial_rows = int(len(cleaned))

    for col in REQUIRED_DATASET_COLUMNS:
        if col in RATING_QUESTION_KEYS:
            cleaned[col] = cleaned[col].apply(parse_rating_value)
        else:
            cleaned[col] = cleaned[col].apply(
                lambda x: np.nan if pd.isna(x) or str(x).strip() == "" else str(x).strip()
            )

    missing_before = {col: int(cleaned[col].isna().sum()) for col in REQUIRED_DATASET_COLUMNS}
    total_missing_cells = int(sum(missing_before.values()))

    valid_target_mask = cleaned["career"].isin(CAREER_CATEGORIES)
    dropped_invalid_targets = int((~valid_target_mask).sum())
    cleaned = cleaned[valid_target_mask].copy()

    categorical_cols = [
        "education_qualification",
        "degree_department",
        "programming_knowledge",
        "preferred_work_type",
    ] + list(SINGLE_SELECT_QUESTIONS.keys())

    imputed_modes: Dict[str, str] = {}
    for col in categorical_cols:
        mode_series = cleaned[col].dropna().mode()
        fill_val = str(mode_series.iloc[0]) if not mode_series.empty else "Unknown"
        imputed_modes[col] = fill_val
        cleaned[col] = cleaned[col].fillna(fill_val)

    imputed_medians: Dict[str, float] = {}
    for col in RATING_QUESTION_KEYS:
        med = float(cleaned[col].dropna().median()) if not cleaned[col].dropna().empty else 3.0
        imputed_medians[col] = med
        cleaned[col] = cleaned[col].fillna(med).clip(1.0, 5.0)

    multilabel_cols = [
        "technical_skills",
        "soft_skills",
        "areas_of_interest",
        "favourite_subjects",
    ] + list(MULTI_SELECT_QUESTIONS.keys())

    for col in multilabel_cols:
        cleaned[col] = cleaned[col].fillna("None").apply(
            lambda v: ";".join(parse_multilabel_field(v)) if parse_multilabel_field(v) else "None"
        )

    before_dedup = len(cleaned)
    cleaned = cleaned.drop_duplicates().reset_index(drop=True)
    duplicates_removed = int(before_dedup - len(cleaned))

    report = {
        "initial_rows": initial_rows,
        "final_rows": int(len(cleaned)),
        "dropped_invalid_targets": dropped_invalid_targets,
        "duplicates_removed": duplicates_removed,
        "missing_before_imputation": {k: v for k, v in missing_before.items() if v > 0},
        "total_missing_cells_handled": total_missing_cells,
        "imputed_modes": imputed_modes,
        "imputed_medians": imputed_medians,
    }
    return cleaned, report


def _extract_questions_dict(student_data: Dict[str, Any]) -> Dict[str, Any]:
    """Support both nested `responses` dict and flat keys for the 30 questions."""
    nested = student_data.get("responses")
    if isinstance(nested, dict):
        merged = dict(student_data)
        merged.update(nested)
        return merged
    return student_data


def validate_student_input(student_data: Dict[str, Any]) -> Tuple[bool, List[str]]:
    """
    Validate all existing assessment fields plus all 30 structured career questions.
    Returns clear, human-readable error messages for missing or invalid entries.
    """
    errors: List[str] = []

    if not isinstance(student_data, dict):
        return False, ["Invalid submission payload. Please complete the student assessment form."]

    data = _extract_questions_dict(student_data)

    # Core student fields
    name = str(data.get("student_name", "")).strip()
    if not name:
        errors.append("Student Name is required.")
    elif len(name) < 2:
        errors.append("Student Name must be at least 2 characters long.")
    elif len(name) > 80:
        errors.append("Student Name must be 80 characters or fewer.")
    elif not NAME_PATTERN.match(name):
        errors.append(
            "Student Name should start with a letter and contain only letters, spaces, periods, hyphens, or apostrophes."
        )

    edu = str(data.get("education_qualification", "")).strip()
    if edu not in EDUCATION_LEVELS:
        errors.append("Please select a valid Education Qualification.")

    dept = str(data.get("degree_department", "")).strip()
    if dept not in DEGREE_DEPARTMENTS:
        errors.append("Please select a valid Degree / Department.")

    prog = str(data.get("programming_knowledge", "")).strip()
    if prog not in PROGRAMMING_LEVELS:
        errors.append("Please select a valid Programming Knowledge level.")

    work_type = str(data.get("preferred_work_type", "")).strip()
    if work_type not in PREFERRED_WORK_TYPES:
        errors.append("Please select a valid Preferred Work Type.")

    tech_skills = parse_multilabel_field(data.get("technical_skills", []))
    soft_skills = parse_multilabel_field(data.get("soft_skills", []))
    interests = parse_multilabel_field(data.get("areas_of_interest", []))
    subjects = parse_multilabel_field(data.get("favourite_subjects", []))

    invalid_tech = [s for s in tech_skills if s not in TECHNICAL_SKILLS]
    if invalid_tech:
        errors.append(f"Unrecognized technical skill(s): {', '.join(invalid_tech)}.")

    invalid_soft = [s for s in soft_skills if s not in SOFT_SKILLS]
    if invalid_soft:
        errors.append(f"Unrecognized soft skill(s): {', '.join(invalid_soft)}.")

    invalid_interests = [s for s in interests if s not in AREAS_OF_INTEREST]
    if invalid_interests:
        errors.append(f"Unrecognized area(s) of interest: {', '.join(invalid_interests)}.")

    invalid_subjects = [s for s in subjects if s not in FAVOURITE_SUBJECTS]
    if invalid_subjects:
        errors.append(f"Unrecognized favourite subject(s): {', '.join(invalid_subjects)}.")

    if len(soft_skills) == 0:
        errors.append("Please select at least 1 Soft Skill.")
    if len(interests) == 0:
        errors.append("Please select at least 1 Area of Interest.")
    if len(subjects) == 0:
        errors.append("Please select at least 1 Favourite Subject.")
    if len(tech_skills) == 0 and prog in {"Intermediate", "Advanced"}:
        errors.append(
            "You selected Intermediate or Advanced Programming Knowledge—please also select at least 1 Technical Skill."
        )

    # Validate all 30 structured assessment questions
    missing_ratings: List[str] = []
    for key in RATING_QUESTION_KEYS:
        val = parse_rating_value(data.get(key))
        if np.isnan(val):
            missing_ratings.append(QUESTION_LABELS[key])
    if missing_ratings:
        preview = ", ".join(missing_ratings[:4])
        extra = f" (+{len(missing_ratings) - 4} more)" if len(missing_ratings) > 4 else ""
        errors.append(f"Please rate (1–5) all rating questions: {preview}{extra}.")

    missing_singles: List[str] = []
    for key, allowed in SINGLE_SELECT_QUESTIONS.items():
        val = str(data.get(key, "")).strip()
        if val not in allowed:
            missing_singles.append(QUESTION_LABELS[key])
    if missing_singles:
        preview = ", ".join(missing_singles[:4])
        extra = f" (+{len(missing_singles) - 4} more)" if len(missing_singles) > 4 else ""
        errors.append(f"Please choose a valid option for: {preview}{extra}.")

    for key, allowed in MULTI_SELECT_QUESTIONS.items():
        selected = parse_multilabel_field(data.get(key, []))
        invalid = [item for item in selected if item not in allowed]
        if invalid:
            errors.append(f"Unrecognized option(s) in {QUESTION_LABELS[key]}: {', '.join(invalid)}.")
        elif len(selected) == 0:
            errors.append(f"Please select at least 1 option for {QUESTION_LABELS[key]}.")

    return len(errors) == 0, errors


class CareerFeaturePreprocessor:
    """
    Deterministic feature encoder that converts all existing student fields PLUS
    all 30 career assessment responses into a fixed-width numeric matrix for
    Scikit-learn tree ensembles.
    """

    def __init__(self) -> None:
        self.education_levels = list(EDUCATION_LEVELS)
        self.degree_departments = list(DEGREE_DEPARTMENTS)
        self.preferred_work_types = list(PREFERRED_WORK_TYPES)
        self.technical_skills = list(TECHNICAL_SKILLS)
        self.soft_skills = list(SOFT_SKILLS)
        self.areas_of_interest = list(AREAS_OF_INTEREST)
        self.favourite_subjects = list(FAVOURITE_SUBJECTS)
        self.rating_keys = list(RATING_QUESTION_KEYS)
        self.single_select_questions = {k: list(v) for k, v in SINGLE_SELECT_QUESTIONS.items()}
        self.multi_select_questions = {k: list(v) for k, v in MULTI_SELECT_QUESTIONS.items()}
        self.feature_names_: List[str] = self._build_feature_names()

    def _build_feature_names(self) -> List[str]:
        names: List[str] = [
            "programming_level_num",
            "num_technical_skills",
            "num_soft_skills",
            "num_interests",
            "num_subjects",
        ]
        names.extend([f"edu::{v}" for v in self.education_levels])
        names.extend([f"dept::{v}" for v in self.degree_departments])
        names.extend([f"work::{v}" for v in self.preferred_work_types])
        names.extend([f"tech::{v}" for v in self.technical_skills])
        names.extend([f"soft::{v}" for v in self.soft_skills])
        names.extend([f"interest::{v}" for v in self.areas_of_interest])
        names.extend([f"subject::{v}" for v in self.favourite_subjects])

        # 30 Assessment Questions Features
        for key in self.rating_keys:
            names.append(f"q_rating::{key}")
        for key, allowed in self.single_select_questions.items():
            for opt in allowed:
                names.append(f"q_single::{key}::{opt}")
        for key, allowed in self.multi_select_questions.items():
            for opt in allowed:
                names.append(f"q_multi::{key}::{opt}")

        return names

    def transform_record(self, record: Dict[str, Any]) -> np.ndarray:
        """Transform a single student profile + 30 question responses into a 1D float32 vector."""
        data = _extract_questions_dict(record)

        prog_level = PROGRAMMING_LEVEL_MAP.get(
            str(data.get("programming_knowledge", "None")).strip(), 0
        )
        edu = str(data.get("education_qualification", "")).strip()
        dept = str(data.get("degree_department", "")).strip()
        work = str(data.get("preferred_work_type", "")).strip()

        tech_set = set(parse_multilabel_field(data.get("technical_skills", [])))
        soft_set = set(parse_multilabel_field(data.get("soft_skills", [])))
        interest_set = set(parse_multilabel_field(data.get("areas_of_interest", [])))
        subject_set = set(parse_multilabel_field(data.get("favourite_subjects", [])))

        row: List[float] = [
            float(prog_level),
            float(len(tech_set)),
            float(len(soft_set)),
            float(len(interest_set)),
            float(len(subject_set)),
        ]
        row.extend([1.0 if edu == v else 0.0 for v in self.education_levels])
        row.extend([1.0 if dept == v else 0.0 for v in self.degree_departments])
        row.extend([1.0 if work == v else 0.0 for v in self.preferred_work_types])
        row.extend([1.0 if v in tech_set else 0.0 for v in self.technical_skills])
        row.extend([1.0 if v in soft_set else 0.0 for v in self.soft_skills])
        row.extend([1.0 if v in interest_set else 0.0 for v in self.areas_of_interest])
        row.extend([1.0 if v in subject_set else 0.0 for v in self.favourite_subjects])

        # Encode 17 rating questions (1.0 to 5.0, fallback 3.0 if missing)
        for key in self.rating_keys:
            val = parse_rating_value(data.get(key))
            row.append(3.0 if np.isnan(val) else float(val))

        # Encode 10 single-select questions (one-hot)
        for key, allowed in self.single_select_questions.items():
            chosen = str(data.get(key, "")).strip()
            row.extend([1.0 if chosen == opt else 0.0 for opt in allowed])

        # Encode 3 multi-select questions (multi-hot)
        for key, allowed in self.multi_select_questions.items():
            chosen_set = set(parse_multilabel_field(data.get(key, [])))
            row.extend([1.0 if opt in chosen_set else 0.0 for opt in allowed])

        return np.asarray(row, dtype=np.float32)

    def transform_dataframe(self, df: pd.DataFrame) -> pd.DataFrame:
        """Transform an entire cleaned DataFrame into a numeric feature DataFrame."""
        records = df.to_dict(orient="records")
        matrix = np.vstack([self.transform_record(r) for r in records])
        return pd.DataFrame(matrix, columns=self.feature_names_)


def build_career_explanation(
    career: str,
    student_data: Dict[str, Any],
    career_profiles: Dict[str, Dict[str, Any]],
) -> Dict[str, Any]:
    """
    Explain why a predicted career may be suitable based strictly on the student's
    selected skills, 30-question responses, interests, subjects, and work preference.
    """
    data = _extract_questions_dict(student_data)
    profile = career_profiles.get(career, {})
    req = profile.get("verified_market_requirements", {})
    edu = profile.get("educational_suggestions", {})

    student_tech = set(parse_multilabel_field(data.get("technical_skills", [])))
    top_skill = str(data.get("q01_most_confident_skill", "")).strip()
    if top_skill in TECHNICAL_SKILLS:
        student_tech.add(top_skill)

    student_soft = set(parse_multilabel_field(data.get("soft_skills", [])))
    student_interests = set(parse_multilabel_field(data.get("areas_of_interest", [])))
    top_domain = str(data.get("q23_top_tech_domain", "")).strip()
    if top_domain in AREAS_OF_INTEREST:
        student_interests.add(top_domain)

    student_subjects = set(parse_multilabel_field(data.get("favourite_subjects", [])))
    top_subj = str(data.get("q28_favourite_subject_top", "")).strip()
    if top_subj in FAVOURITE_SUBJECTS:
        student_subjects.add(top_subj)

    work_type = str(data.get("preferred_work_type", "")).strip()
    q11_work = str(data.get("q11_enjoyed_work_type", "")).strip()
    q13_activity = str(data.get("q13_core_activity_pref", "")).strip()
    q10_improve = parse_multilabel_field(data.get("q10_improve_next", []))
    prog_level = str(data.get("programming_knowledge", "None")).strip()

    core_tech = req.get("required_technical_skills", [])
    core_soft = req.get("required_soft_skills", [])
    aligned_interests = profile.get("aligned_interests", [])
    aligned_subjects = profile.get("aligned_subjects", [])
    aligned_work = profile.get("aligned_work_types", [])

    matched_tech = [s for s in core_tech if s in student_tech]
    missing_tech = [s for s in core_tech if s not in student_tech]
    matched_soft = [s for s in core_soft if s in student_soft]
    matched_interests = [i for i in aligned_interests if i in student_interests]
    matched_subjects = [s for s in aligned_subjects if s in student_subjects]
    work_match = (work_type in aligned_work) or (q11_work in aligned_work)

    reasons: List[str] = []
    if matched_tech:
        reasons.append(
            f"Your technical strengths in {', '.join(matched_tech)} align directly with core {career} workflows."
        )
    else:
        reasons.append(
            f"Even with limited overlapping technical tools today, your 30-question profile aligns with entry pathways into {career}; building {', '.join(missing_tech[:3])} will accelerate readiness."
        )

    if matched_interests:
        reasons.append(
            f"Your interest in {', '.join(matched_interests)} matches the day-to-day focus of {career} roles."
        )

    if q13_activity:
        reasons.append(
            f"Your preference for {q13_activity.lower()} reinforces the practical responsibilities of a {career}."
        )

    if matched_soft:
        reasons.append(
            f"Soft skills such as {', '.join(matched_soft[:3])} are strongly valued in {career} teams."
        )

    if matched_subjects:
        reasons.append(
            f"Your preference for {', '.join(matched_subjects[:2])} supports the conceptual foundation of this path."
        )

    overlap_improve = [s for s in q10_improve if s in missing_tech]
    if overlap_improve:
        reasons.append(
            f"You already plan to improve {', '.join(overlap_improve[:2])}, which directly closes a key gap for this role."
        )

    if prog_level in {"None", "Beginner"} and career in {
        "Software Engineer",
        "Machine Learning Engineer",
        "Python Developer",
    }:
        reasons.append(
            f"Note: Because your current programming level is {prog_level}, plan for structured coding practice before applying to technical roles."
        )

    tech_coverage = round((len(matched_tech) / max(len(core_tech), 1)) * 100, 1)
    soft_coverage = round((len(matched_soft) / max(len(core_soft), 1)) * 100, 1)

    suggested_learning_path = [
        f"{step['step']} ({step['duration']})" for step in edu.get("learning_roadmap", [])
    ]

    return {
        "summary": " ".join(reasons),
        "reasons": reasons,
        "matched_technical_skills": matched_tech,
        "missing_technical_skills": missing_tech,
        "matched_soft_skills": matched_soft,
        "matched_interests": matched_interests,
        "matched_subjects": matched_subjects,
        "work_type_aligned": work_match,
        "technical_skill_coverage": tech_coverage,
        "soft_skill_coverage": soft_coverage,
        "suggested_learning_path": suggested_learning_path,
    }
