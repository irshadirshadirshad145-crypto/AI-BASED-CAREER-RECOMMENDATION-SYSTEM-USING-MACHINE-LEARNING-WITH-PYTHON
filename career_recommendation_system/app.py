"""
AI-Based Career Recommendation System — Streamlit Web Application.

Theme: Dark navy blue sidebar & headers, purple accents, white structured cards,
clean typography, Matplotlib & Seaborn visualizations, and genuine Joblib-loaded
Scikit-learn Random Forest predictions.
"""

from __future__ import annotations

import os
from typing import Any, Dict, List

import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import streamlit as st

from career_data import CAREER_PROFILES
from preprocessing import (
    AREAS_OF_INTEREST,
    CAREER_CATEGORIES,
    DEGREE_DEPARTMENTS,
    EDUCATION_LEVELS,
    FAVOURITE_SUBJECTS,
    PREFERRED_WORK_TYPES,
    PROGRAMMING_LEVELS,
    Q01_CONFIDENT_SKILL_OPTIONS,
    Q05_ML_EXPERIENCE_OPTIONS,
    Q07_REACT_NODE_OPTIONS,
    Q12_TEAM_PREF_OPTIONS,
    Q13_CORE_ACTIVITY_OPTIONS,
    Q15_PRACTICAL_RESEARCH_OPTIONS,
    Q27_SEC_CLOUD_DEVOPS_OPTIONS,
    Q29_SUBJECT_CLUSTER_OPTIONS,
    Q30_CAREER_DIRECTION_OPTIONS,
    SOFT_SKILLS,
    TECHNICAL_SKILLS,
    build_career_explanation,
    parse_multilabel_field,
    validate_student_input,
)
from train_model import MODEL_PATH, train_and_save_model

st.set_page_config(
    page_title="AI-Based Career Recommendation System",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Custom Theme Styling (Dark Navy Blue + Purple Accents + White Cards)
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
        color: #0F172A;
    }
    h1, h2, h3, h4 {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        color: #0B132B;
        letter-spacing: -0.02em;
    }
    .stApp {
        background-color: #F4F6FA;
    }
    section[data-testid="stSidebar"] {
        background-color: #0B132B;
        color: #F8FAFC;
    }
    section[data-testid="stSidebar"] * {
        color: #E2E8F0 !important;
    }
    section[data-testid="stSidebar"] .stRadio label {
        padding: 0.45rem 0.6rem;
        border-radius: 8px;
        transition: background-color 0.15s ease;
    }
    section[data-testid="stSidebar"] .stRadio label:hover {
        background-color: rgba(124, 58, 237, 0.22);
    }
    .navy-banner {
        background: #0B132B;
        color: #FFFFFF;
        padding: 2rem 2.25rem;
        border-radius: 14px;
        margin-bottom: 1.5rem;
        border: 1px solid #1E293B;
    }
    .navy-banner h1, .navy-banner h2 {
        color: #FFFFFF !important;
        margin: 0 0 0.5rem 0;
    }
    .navy-banner p {
        color: #CBD5E1;
        margin: 0;
        font-size: 1rem;
        line-height: 1.6;
    }
    .white-card {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 1.4rem 1.6rem;
        margin-bottom: 1.1rem;
    }
    .kpi-card {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 1.15rem 1.3rem;
        height: 100%;
    }
    .kpi-label {
        font-size: 0.8rem;
        color: #64748B;
        font-weight: 500;
        margin-bottom: 0.3rem;
    }
    .kpi-value {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 1.65rem;
        font-weight: 700;
        color: #0B132B;
    }
    .kpi-sub {
        font-size: 0.78rem;
        color: #6D28D9;
        margin-top: 0.2rem;
        font-weight: 600;
    }
    .stButton > button[kind="primary"] {
        background-color: #6D28D9 !important;
        border: none !important;
        color: #FFFFFF !important;
        font-weight: 600 !important;
        border-radius: 8px !important;
        padding: 0.55rem 1.25rem !important;
    }
    .stButton > button[kind="primary"]:hover {
        background-color: #5B21B6 !important;
    }
    .section-divider {
        border-top: 1px solid #E2E8F0;
        margin: 1.25rem 0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource
def load_trained_bundle() -> Dict[str, Any]:
    """Ensure model.pkl exists (training if needed) and load it via Joblib."""
    if not os.path.exists(MODEL_PATH):
        train_and_save_model()
    return joblib.load(MODEL_PATH)


def init_session_state() -> None:
    defaults = {
        "page": "Home",
        "assessment_result": None,
        "selected_career_detail": CAREER_CATEGORIES[0],
        "learning_progress": {},
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val


def run_ml_prediction(bundle: Dict[str, Any], student_data: Dict[str, Any]) -> Dict[str, Any]:
    """Run real inference through the Joblib-loaded Random Forest Classifier."""
    model = bundle["model"]
    preprocessor = bundle["preprocessor"]
    classes = list(bundle["classes"])

    vector = preprocessor.transform_record(student_data)
    feature_df = pd.DataFrame([vector], columns=preprocessor.feature_names_)
    probabilities = model.predict_proba(feature_df)[0]
    ranked_indices = np.argsort(probabilities)[::-1]

    all_predictions = [
        {"career": str(classes[int(idx)]), "confidence": round(float(probabilities[int(idx)]) * 100.0, 2)}
        for idx in ranked_indices
    ]

    top_3 = []
    for rank, item in enumerate(all_predictions[:3], start=1):
        career = item["career"]
        explanation = build_career_explanation(career, student_data, CAREER_PROFILES)
        top_3.append(
            {
                "rank": rank,
                "career": career,
                "confidence": item["confidence"],
                "explanation": explanation,
                "tagline": CAREER_PROFILES[career]["short_tagline"],
            }
        )

    return {
        "student_data": student_data,
        "top_recommendations": top_3,
        "all_predictions": all_predictions,
    }


def plot_career_probabilities(all_predictions: List[Dict[str, Any]]):
    """Matplotlib bar chart of predicted career probabilities."""
    careers = [p["career"] for p in all_predictions][::-1]
    probs = [p["confidence"] for p in all_predictions][::-1]
    top_3_names = {p["career"] for p in all_predictions[:3]}
    colors = [
        "#6D28D9" if c == all_predictions[0]["career"] else ("#8B5CF6" if c in top_3_names else "#CBD5E1")
        for c in careers
    ]

    fig, ax = plt.subplots(figsize=(8.2, 4.6), dpi=130)
    bars = ax.barh(careers, probs, color=colors, height=0.62)
    ax.set_xlim(0, max(probs) + 15)
    ax.set_xlabel("Model Prediction Confidence (%)", color="#475569")
    ax.set_title("Random Forest Career Suitability Probabilities", fontweight="bold", color="#0B132B", pad=10)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="x", linestyle="--", alpha=0.45)
    ax.set_axisbelow(True)
    for bar in bars:
        w = bar.get_width()
        ax.text(w + 0.8, bar.get_y() + bar.get_height() / 2, f"{w:.1f}%", va="center", fontsize=9, fontweight="semibold", color="#0B132B")
    plt.tight_layout()
    return fig


def plot_skills_and_interests(student_data: Dict[str, Any], top_career: str):
    """Seaborn / Matplotlib comparison of matched vs. missing skills and interest alignment."""
    explanation = build_career_explanation(top_career, student_data, CAREER_PROFILES)
    profile = CAREER_PROFILES[top_career]
    req = profile["verified_market_requirements"]

    tech_matched = len(explanation["matched_technical_skills"])
    tech_total = max(len(req["required_technical_skills"]), 1)
    soft_matched = len(explanation["matched_soft_skills"])
    soft_total = max(len(req["required_soft_skills"]), 1)
    int_matched = len(explanation["matched_interests"])
    int_total = max(len(profile["aligned_interests"]), 1)
    subj_matched = len(explanation["matched_subjects"])
    subj_total = max(len(profile["aligned_subjects"]), 1)

    categories = ["Technical Skills", "Soft Skills", "Areas of Interest", "Favourite Subjects"]
    pcts = [
        (tech_matched / tech_total) * 100,
        (soft_matched / soft_total) * 100,
        (int_matched / int_total) * 100,
        (subj_matched / subj_total) * 100,
    ]

    fig, ax = plt.subplots(figsize=(7.2, 3.8), dpi=130)
    palette = ["#6D28D9", "#1E293B", "#7C3AED", "#334155"]
    sns.barplot(x=pcts, y=categories, palette=palette, ax=ax, orient="h")
    ax.set_xlim(0, 115)
    ax.set_xlabel("Alignment Coverage (%)", color="#475569")
    ax.set_title(f"Profile Alignment with {top_career}", fontweight="bold", color="#0B132B", pad=10)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    for i, v in enumerate(pcts):
        ax.text(v + 2, i, f"{v:.0f}%", va="center", fontsize=9, fontweight="bold", color="#0B132B")
    plt.tight_layout()
    return fig


def render_home_page(bundle: Dict[str, Any]) -> None:
    metrics = bundle["metrics"]
    summary = bundle["dataset_summary"]
    cleaning = summary["cleaning_report"]

    st.markdown(
        """
        <div class="navy-banner">
            <h1>AI-Based Career Recommendation System</h1>
            <p>
                A genuine Machine Learning career guidance platform powered by a trained Scikit-learn
                Random Forest Classifier. Analyse your education, technical skills, soft skills,
                interests, and favourite subjects to discover data-driven career paths and structured learning roadmaps.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(
            f"""<div class="kpi-card">
                <div class="kpi-label">Career Categories</div>
                <div class="kpi-value">{summary['total_career_categories']}</div>
                <div class="kpi-sub">Multi-class ML targets</div>
            </div>""",
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            f"""<div class="kpi-card">
                <div class="kpi-label">Cleaned Student Records</div>
                <div class="kpi-value">{cleaning['final_rows']:,}</div>
                <div class="kpi-sub">{cleaning['total_missing_cells_handled']} missing cells imputed</div>
            </div>""",
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            f"""<div class="kpi-card">
                <div class="kpi-label">Random Forest Accuracy</div>
                <div class="kpi-value">{metrics['accuracy'] * 100:.1f}%</div>
                <div class="kpi-sub">Held-out test set ({metrics['test_samples']} rows)</div>
            </div>""",
            unsafe_allow_html=True,
        )
    with c4:
        st.markdown(
            f"""<div class="kpi-card">
                <div class="kpi-label">Weighted F1-Score</div>
                <div class="kpi-value">{metrics['f1_weighted'] * 100:.1f}%</div>
                <div class="kpi-sub">5-Fold CV: {metrics['cv_accuracy_mean'] * 100:.1f}%</div>
            </div>""",
            unsafe_allow_html=True,
        )

    st.write("")
    col_left, col_right = st.columns([1.15, 1])

    with col_left:
        st.markdown('<div class="white-card">', unsafe_allow_html=True)
        st.subheader("How the Machine Learning Pipeline Works")
        st.markdown(
            """
            1. **Student Profile & 30-Question Assessment**: Complete your academic profile, skill selections, and 30 structured career questions across 5 domains.
            2. **Deterministic Feature Encoding**: Multi-label skills, interests, subjects, and all 30 assessment responses are encoded into a 216-feature numeric matrix matching the training pipeline.
            3. **Random Forest Inference**: The Joblib-persisted Scikit-learn `RandomForestClassifier` computes class probabilities across all 10 career categories and surfaces the top 3 matches.
            4. **Explainable Career Roadmap**: Compare matching vs. missing skills and follow your step-by-step suggested learning path.
            """
        )
        if st.button("Start Student Assessment", type="primary", use_container_width=False):
            st.session_state["page"] = "Student Assessment"
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    with col_right:
        st.markdown('<div class="white-card">', unsafe_allow_html=True)
        st.subheader("Dataset Distribution Across Careers")
        dist = summary["career_distribution"]
        fig, ax = plt.subplots(figsize=(6.4, 3.8), dpi=130)
        labels = list(dist.keys())[::-1]
        vals = list(dist.values())[::-1]
        ax.barh(labels, vals, color="#6D28D9", height=0.62)
        ax.set_xlabel("Cleaned Profiles", color="#475569")
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.tick_params(labelsize=8.5)
        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)
        st.markdown("</div>", unsafe_allow_html=True)


def render_assessment_page(bundle: Dict[str, Any]) -> None:
    st.markdown(
        """
        <div class="navy-banner">
            <h2>Student Career Assessment Form (Profile + 30 Career Questions)</h2>
            <p>Complete your academic profile, skill selections, and all 30 structured questions across 5 sections. Every response is encoded and evaluated by the trained Random Forest model.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    rating_opts = ["-- Select Rating (1–5) --", 1, 2, 3, 4, 5]

    with st.form("student_assessment_form", clear_on_submit=False):
        st.subheader("Student Profile & Core Selections")
        col1, col2, col3 = st.columns(3)
        with col1:
            student_name = st.text_input("Student Name *", placeholder="Enter your full name")
        with col2:
            education_qualification = st.selectbox(
                "Education Qualification *",
                options=["-- Select Education Level --"] + EDUCATION_LEVELS,
            )
        with col3:
            degree_department = st.selectbox(
                "Degree / Department *",
                options=["-- Select Degree / Department --"] + DEGREE_DEPARTMENTS,
            )

        col4, col5 = st.columns([2, 1])
        with col4:
            technical_skills = st.multiselect(
                "Technical Skills (existing options; may be left empty if beginner)",
                options=TECHNICAL_SKILLS,
            )
        with col5:
            programming_knowledge = st.selectbox(
                "Programming Knowledge *",
                options=["-- Select Level --"] + PROGRAMMING_LEVELS,
            )

        col6, col7 = st.columns(2)
        with col6:
            soft_skills = st.multiselect("Soft Skills * (select at least 1)", options=SOFT_SKILLS)
            favourite_subjects = st.multiselect(
                "Favourite Subjects * (select at least 1)", options=FAVOURITE_SUBJECTS
            )
        with col7:
            areas_of_interest = st.multiselect(
                "Areas of Interest * (select at least 1)", options=AREAS_OF_INTEREST
            )
            preferred_work_type = st.selectbox(
                "Preferred Work Type *",
                options=["-- Select Preferred Work Style --"] + PREFERRED_WORK_TYPES,
            )

        st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
        st.subheader("Section 1: Technical Skills & Programming Knowledge (Questions 1–10)")
        s1_a, s1_b = st.columns(2)
        with s1_a:
            q01 = st.selectbox("1. Which technical skill are you most confident in? *", ["-- Select --"] + Q01_CONFIDENT_SKILL_OPTIONS)
            q02 = st.selectbox("2. How comfortable are you with Python programming? (1=None, 5=Advanced) *", rating_opts)
            q03 = st.selectbox("3. How familiar are you with SQL and database management? (1–5) *", rating_opts)
            q04 = st.selectbox("4. How comfortable are you working with Excel and data analysis? (1–5) *", rating_opts)
            q05 = st.selectbox("5. Have you worked with Machine Learning algorithms? *", ["-- Select --"] + Q05_ML_EXPERIENCE_OPTIONS)
        with s1_b:
            q06 = st.selectbox("6. How familiar are you with HTML, CSS and JavaScript? (1–5) *", rating_opts)
            q07 = st.selectbox("7. Have you developed applications using React or Node.js? *", ["-- Select --"] + Q07_REACT_NODE_OPTIONS)
            q08 = st.selectbox("8. How comfortable are you with Java or C++ programming? (1–5) *", rating_opts)
            q09 = st.selectbox("9. How familiar are you with Git and Version Control? (1–5) *", rating_opts)
            q10 = st.multiselect("10. Which technical area would you like to improve next? *", options=TECHNICAL_SKILLS)

        st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
        st.subheader("Section 2: Preferred Work Type (Questions 11–15)")
        s2_a, s2_b = st.columns(2)
        with s2_a:
            q11 = st.selectbox("11. What type of work do you enjoy most? *", ["-- Select --"] + PREFERRED_WORK_TYPES)
            q12 = st.selectbox("12. Do you prefer working independently or in a team? *", ["-- Select --"] + Q12_TEAM_PREF_OPTIONS)
            q13 = st.selectbox("13. Would you prefer coding, analysing data, designing or managing projects? *", ["-- Select --"] + Q13_CORE_ACTIVITY_OPTIONS)
        with s2_b:
            q14 = st.selectbox("14. Do you enjoy solving technical problems? (1=Rarely, 5=Very strongly) *", rating_opts)
            q15 = st.selectbox("15. Would you prefer working on practical projects or theoretical research? *", ["-- Select --"] + Q15_PRACTICAL_RESEARCH_OPTIONS)

        st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
        st.subheader("Section 3: Soft Skills (Questions 16–22)")
        s3_a, s3_b = st.columns(2)
        with s3_a:
            q16 = st.selectbox("16. How confident are you in problem-solving? (1–5) *", rating_opts)
            q17 = st.selectbox("17. How strong are your analytical thinking skills? (1–5) *", rating_opts)
            q18 = st.selectbox("18. How comfortable are you communicating technical ideas? (1–5) *", rating_opts)
            q19 = st.selectbox("19. How would you rate your creativity? (1–5) *", rating_opts)
        with s3_b:
            q20 = st.selectbox("20. How comfortable are you taking leadership responsibilities? (1–5) *", rating_opts)
            q21 = st.selectbox("21. How effectively do you collaborate with team members? (1–5) *", rating_opts)
            q22 = st.selectbox("22. How good are you at identifying small errors and details? (1–5) *", rating_opts)

        st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
        st.subheader("Section 4: Areas of Interest (Questions 23–27)")
        s4_a, s4_b = st.columns(2)
        with s4_a:
            q23 = st.selectbox("23. Which technology domain interests you the most? *", ["-- Select --"] + AREAS_OF_INTEREST)
            q24 = st.selectbox("24. Are you interested in Artificial Intelligence and Machine Learning? (1–5) *", rating_opts)
            q25 = st.selectbox("25. How interested are you in Data Analytics and Visualization? (1–5) *", rating_opts)
        with s4_b:
            q26 = st.selectbox("26. Would you enjoy developing websites or mobile applications? (1–5) *", rating_opts)
            q27 = st.multiselect("27. Are you interested in Cybersecurity, Cloud Computing or DevOps? *", options=Q27_SEC_CLOUD_DEVOPS_OPTIONS)

        st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
        st.subheader("Section 5: Favourite Subjects & Career Direction (Questions 28–30)")
        s5_a, s5_b = st.columns(2)
        with s5_a:
            q28 = st.selectbox("28. Which academic subject do you enjoy studying the most? *", ["-- Select --"] + FAVOURITE_SUBJECTS)
            q29 = st.selectbox("29. Do you prefer Mathematics, Statistics, Programming, Design or Business-related subjects? *", ["-- Select --"] + Q29_SUBJECT_CLUSTER_OPTIONS)
        with s5_b:
            q30 = st.multiselect("30. Which career field would you most like to explore in the future? *", options=Q30_CAREER_DIRECTION_OPTIONS)

        submitted = st.form_submit_button("Generate ML Career Recommendations", type="primary")

    if submitted:
        payload = {
            "student_name": student_name.strip(),
            "education_qualification": education_qualification,
            "degree_department": degree_department,
            "technical_skills": technical_skills,
            "programming_knowledge": programming_knowledge,
            "soft_skills": soft_skills,
            "areas_of_interest": areas_of_interest,
            "favourite_subjects": favourite_subjects,
            "preferred_work_type": preferred_work_type,
            "responses": {
                "q01_most_confident_skill": q01,
                "q02_python_comfort": q02 if isinstance(q02, int) else None,
                "q03_sql_familiarity": q03 if isinstance(q03, int) else None,
                "q04_excel_comfort": q04 if isinstance(q04, int) else None,
                "q05_ml_algorithms": q05,
                "q06_web_basics_familiarity": q06 if isinstance(q06, int) else None,
                "q07_react_node_dev": q07,
                "q08_java_cpp_comfort": q08 if isinstance(q08, int) else None,
                "q09_git_familiarity": q09 if isinstance(q09, int) else None,
                "q10_improve_next": q10,
                "q11_enjoyed_work_type": q11,
                "q12_team_vs_independent": q12,
                "q13_core_activity_pref": q13,
                "q14_technical_problem_solving": q14 if isinstance(q14, int) else None,
                "q15_practical_vs_research": q15,
                "q16_problem_solving_conf": q16 if isinstance(q16, int) else None,
                "q17_analytical_thinking": q17 if isinstance(q17, int) else None,
                "q18_tech_communication": q18 if isinstance(q18, int) else None,
                "q19_creativity_rating": q19 if isinstance(q19, int) else None,
                "q20_leadership_comfort": q20 if isinstance(q20, int) else None,
                "q21_team_collaboration": q21 if isinstance(q21, int) else None,
                "q22_attention_to_detail": q22 if isinstance(q22, int) else None,
                "q23_top_tech_domain": q23,
                "q24_ai_ml_interest": q24 if isinstance(q24, int) else None,
                "q25_data_viz_interest": q25 if isinstance(q25, int) else None,
                "q26_web_mobile_interest": q26 if isinstance(q26, int) else None,
                "q27_sec_cloud_devops_interest": q27,
                "q28_favourite_subject_top": q28,
                "q29_subject_cluster_pref": q29,
                "q30_career_field_explore": q30,
            },
        }

        is_valid, errors = validate_student_input(payload)
        if not is_valid:
            st.error("Please fix the following issues before running the recommendation model:")
            for err in errors:
                st.markdown(f"- {err}")
        else:
            result = run_ml_prediction(bundle, payload)
            st.session_state["assessment_result"] = result
            st.session_state["selected_career_detail"] = result["top_recommendations"][0]["career"]
            st.session_state["page"] = "Career Recommendations"
            st.rerun()


def render_recommendations_dashboard(bundle: Dict[str, Any]) -> None:
    result = st.session_state.get("assessment_result")
    if not result:
        st.markdown(
            """
            <div class="white-card">
                <h3>No Student Assessment Submitted Yet</h3>
                <p>Complete the Student Assessment form so the trained Random Forest model can analyse your skills and interests.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Go to Student Assessment", type="primary"):
            st.session_state["page"] = "Student Assessment"
            st.rerun()
        return

    student = result["student_data"]
    top_3 = result["top_recommendations"]
    top_career = top_3[0]
    all_preds = result["all_predictions"]

    st.markdown(
        f"""
        <div class="navy-banner">
            <h2>Career Recommendation Dashboard — {student['student_name']}</h2>
            <p>
                {student['education_qualification']} · {student['degree_department']} ·
                Programming: {student['programming_knowledge']} · Work Style: {student['preferred_work_type']}
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if len(student["technical_skills"]) == 0:
        st.info(
            "You submitted with no technical skills selected. The model relied on your soft skills, "
            "areas of interest, favourite subjects, and work preference to highlight beginner-accessible career paths."
        )

    # Top KPI Dashboard Row
    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.markdown(
            f"""<div class="kpi-card">
                <div class="kpi-label">Total Career Categories</div>
                <div class="kpi-value">{len(CAREER_CATEGORIES)}</div>
                <div class="kpi-sub">Evaluated by Random Forest</div>
            </div>""",
            unsafe_allow_html=True,
        )
    with k2:
        st.markdown(
            f"""<div class="kpi-card">
                <div class="kpi-label">Top Recommended Career</div>
                <div class="kpi-value" style="font-size:1.25rem;">{top_career['career']}</div>
                <div class="kpi-sub">Confidence: {top_career['confidence']:.1f}%</div>
            </div>""",
            unsafe_allow_html=True,
        )
    with k3:
        st.markdown(
            f"""<div class="kpi-card">
                <div class="kpi-label">Skills Reported</div>
                <div class="kpi-value">{len(student['technical_skills'])} / {len(student['soft_skills'])}</div>
                <div class="kpi-sub">Technical / Soft skills</div>
            </div>""",
            unsafe_allow_html=True,
        )
    with k4:
        roadmap = CAREER_PROFILES[top_career["career"]]["educational_suggestions"]["learning_roadmap"]
        prog_map = st.session_state["learning_progress"].get(top_career["career"], {})
        done_steps = sum(1 for idx in range(len(roadmap)) if prog_map.get(idx, False))
        pct_done = int(round((done_steps / max(len(roadmap), 1)) * 100))
        st.markdown(
            f"""<div class="kpi-card">
                <div class="kpi-label">Learning Progress</div>
                <div class="kpi-value">{pct_done}%</div>
                <div class="kpi-sub">{done_steps} of {len(roadmap)} roadmap steps</div>
            </div>""",
            unsafe_allow_html=True,
        )

    st.write("")
    st.subheader("Top 3 Career Recommendations")
    cols = st.columns(3)
    for idx, rec in enumerate(top_3):
        with cols[idx]:
            st.markdown('<div class="white-card">', unsafe_allow_html=True)
            st.markdown(f"**Rank #{rec['rank']} · {rec['confidence']:.1f}% Confidence**")
            st.markdown(f"### {rec['career']}")
            st.caption(rec["tagline"])
            st.progress(min(int(round(rec["confidence"])), 100))
            st.write(rec["explanation"]["summary"])
            st.markdown(
                f"**Matching Skills:** {', '.join(rec['explanation']['matched_technical_skills']) if rec['explanation']['matched_technical_skills'] else 'Entry-level starting point'}"
            )
            st.markdown(
                f"**Missing Skills to Build:** {', '.join(rec['explanation']['missing_technical_skills'][:4]) if rec['explanation']['missing_technical_skills'] else 'Strong core coverage'}"
            )
            if rec["explanation"].get("suggested_learning_path"):
                st.markdown(
                    f"**Suggested Learning Path:** {' → '.join(rec['explanation']['suggested_learning_path'][:2])}"
                )
            if st.button(f"Explore {rec['career']}", key=f"explore_{rec['career']}", type="primary" if idx == 0 else "secondary"):
                st.session_state["selected_career_detail"] = rec["career"]
                st.session_state["page"] = "Career Details"
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

    # Charts Row (Matplotlib & Seaborn)
    st.write("")
    ch_left, ch_right = st.columns([1.2, 1])
    with ch_left:
        st.markdown('<div class="white-card">', unsafe_allow_html=True)
        st.subheader("Career Recommendation Chart")
        fig_prob = plot_career_probabilities(all_preds)
        st.pyplot(fig_prob)
        plt.close(fig_prob)
        st.markdown("</div>", unsafe_allow_html=True)

    with ch_right:
        st.markdown('<div class="white-card">', unsafe_allow_html=True)
        st.subheader("Skills & Interest Analysis")
        fig_align = plot_skills_and_interests(student, top_career["career"])
        st.pyplot(fig_align)
        plt.close(fig_align)
        st.markdown("</div>", unsafe_allow_html=True)

    # Interactive Learning Progress Section
    st.markdown('<div class="white-card">', unsafe_allow_html=True)
    st.subheader(f"Learning Progress Tracker — {top_career['career']}")
    st.caption("Educational suggestion roadmap — check off milestones as you complete them.")
    roadmap_steps = CAREER_PROFILES[top_career["career"]]["educational_suggestions"]["learning_roadmap"]
    career_progress = st.session_state["learning_progress"].setdefault(top_career["career"], {})
    for idx, step in enumerate(roadmap_steps):
        checked = st.checkbox(
            f"{step['step']} ({step['duration']}) — {step['focus']}",
            value=bool(career_progress.get(idx, False)),
            key=f"dash_prog_{top_career['career']}_{idx}",
        )
        career_progress[idx] = checked
    st.markdown("</div>", unsafe_allow_html=True)


def render_career_details_page() -> None:
    selected = st.selectbox(
        "Select a Career Category to Inspect",
        options=CAREER_CATEGORIES,
        index=CAREER_CATEGORIES.index(st.session_state.get("selected_career_detail", CAREER_CATEGORIES[0])),
    )
    st.session_state["selected_career_detail"] = selected
    profile = CAREER_PROFILES[selected]
    market = profile["verified_market_requirements"]
    edu = profile["educational_suggestions"]

    st.markdown(
        f"""
        <div class="navy-banner">
            <h2>{selected}</h2>
            <p>{profile['description']}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_mkt, col_edu = st.columns(2)

    with col_mkt:
        st.markdown('<div class="white-card">', unsafe_allow_html=True)
        st.subheader("Verified Job-Market Requirements")
        st.caption(market["market_note"])

        st.markdown("**Required Technical Skills**")
        st.write(" · ".join(market["required_technical_skills"]))

        st.markdown("**Required Soft Skills**")
        st.write(" · ".join(market["required_soft_skills"]))

        st.markdown("**Recommended Programming Languages & Tools**")
        for lang in market["recommended_programming_languages"]:
            st.markdown(f"- {lang}")

        st.markdown("**Possible Entry-Level Job Roles**")
        for role in market["entry_level_job_roles"]:
            st.markdown(f"- {role}")
        st.markdown("</div>", unsafe_allow_html=True)

    with col_edu:
        st.markdown('<div class="white-card">', unsafe_allow_html=True)
        st.subheader("Educational Suggestions & Study Roadmap")
        st.caption(
            "Curated learning recommendations for students building portfolio readiness—distinct from strict hiring requirements."
        )

        st.markdown("**Suggested Beginner Projects**")
        for proj in edu["beginner_projects"]:
            st.markdown(f"- {proj}")

        st.markdown("**Recommended Courses & Study Topics**")
        for topic in edu["recommended_courses_topics"]:
            st.markdown(f"- {topic}")

        st.markdown("**Step-by-Step Learning Roadmap**")
        career_progress = st.session_state["learning_progress"].setdefault(selected, {})
        for idx, step in enumerate(edu["learning_roadmap"]):
            checked = st.checkbox(
                f"{step['step']} ({step['duration']}) — {step['focus']}",
                value=bool(career_progress.get(idx, False)),
                key=f"detail_prog_{selected}_{idx}",
            )
            career_progress[idx] = checked
        st.markdown("</div>", unsafe_allow_html=True)


def render_about_page(bundle: Dict[str, Any]) -> None:
    metrics = bundle["metrics"]
    summary = bundle["dataset_summary"]
    cm = np.array(bundle["confusion_matrix"])
    classes = list(bundle["classes"])
    feat_imps = bundle["feature_importances"][:12]

    st.markdown(
        """
        <div class="navy-banner">
            <h2>About Project & Model Evaluation</h2>
            <p>
                Built strictly with Python, Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn, Streamlit, and Joblib—no external LLM or paid AI API is used in the recommendation engine.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Test Accuracy", f"{metrics['accuracy'] * 100:.2f}%")
    m2.metric("Precision (Weighted)", f"{metrics['precision_weighted'] * 100:.2f}%")
    m3.metric("Recall (Weighted)", f"{metrics['recall_weighted'] * 100:.2f}%")
    m4.metric("F1-Score (Weighted)", f"{metrics['f1_weighted'] * 100:.2f}%")

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown('<div class="white-card">', unsafe_allow_html=True)
        st.subheader("Confusion Matrix (Test Set)")
        fig_cm, ax = plt.subplots(figsize=(6.8, 5.4), dpi=130)
        short = [c.replace("Machine Learning Engineer", "ML Eng").replace("Cybersecurity Analyst", "Cybersec") for c in classes]
        sns.heatmap(cm, annot=True, fmt="d", cmap="Purples", xticklabels=short, yticklabels=short, ax=ax)
        ax.set_xlabel("Predicted")
        ax.set_ylabel("Actual")
        plt.xticks(rotation=35, ha="right", fontsize=8)
        plt.yticks(rotation=0, fontsize=8)
        plt.tight_layout()
        st.pyplot(fig_cm)
        plt.close(fig_cm)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_b:
        st.markdown('<div class="white-card">', unsafe_allow_html=True)
        st.subheader("Top Influential Model Features")
        fig_fi, ax = plt.subplots(figsize=(6.8, 5.4), dpi=130)
        names = [f["label"] for f in feat_imps][::-1]
        vals = [f["importance"] * 100 for f in feat_imps][::-1]
        ax.barh(names, vals, color="#6D28D9", height=0.62)
        ax.set_xlabel("Relative Importance (%)")
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.tick_params(labelsize=8.5)
        plt.tight_layout()
        st.pyplot(fig_fi)
        plt.close(fig_fi)
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="white-card">', unsafe_allow_html=True)
    st.subheader("Per-Class Classification Report")
    per_class_df = pd.DataFrame(metrics["per_class"])
    per_class_df["precision"] = (per_class_df["precision"] * 100).round(1).astype(str) + "%"
    per_class_df["recall"] = (per_class_df["recall"] * 100).round(1).astype(str) + "%"
    per_class_df["f1_score"] = (per_class_df["f1_score"] * 100).round(1).astype(str) + "%"
    per_class_df.columns = ["Career Category", "Precision", "Recall", "F1-Score", "Test Support"]
    st.dataframe(per_class_df, use_container_width=True, hide_index=True)

    cleaning = summary["cleaning_report"]
    st.caption(
        f"Data cleaning summary: {cleaning['initial_rows']} raw rows → {cleaning['final_rows']} clean unique rows · "
        f"{cleaning['total_missing_cells_handled']} missing cells imputed · {cleaning['duplicates_removed']} duplicates removed."
    )
    st.markdown("</div>", unsafe_allow_html=True)


def main() -> None:
    init_session_state()
    bundle = load_trained_bundle()

    with st.sidebar:
        st.markdown("### CareerML Advisor")
        st.caption("Scikit-learn Random Forest Engine")
        st.markdown("---")
        pages = [
            "Home",
            "Student Assessment",
            "Career Recommendations",
            "Career Details",
            "About Project",
        ]
        selected_page = st.radio(
            "Navigation",
            options=pages,
            index=pages.index(st.session_state["page"]),
            label_visibility="collapsed",
        )
        if selected_page != st.session_state["page"]:
            st.session_state["page"] = selected_page
            st.rerun()

        st.markdown("---")
        st.caption(
            f"Model: RandomForestClassifier\n"
            f"Trees: {bundle['metrics']['n_estimators']}\n"
            f"Test Accuracy: {bundle['metrics']['accuracy'] * 100:.1f}%"
        )

    page = st.session_state["page"]
    if page == "Home":
        render_home_page(bundle)
    elif page == "Student Assessment":
        render_assessment_page(bundle)
    elif page == "Career Recommendations":
        render_recommendations_dashboard(bundle)
    elif page == "Career Details":
        render_career_details_page()
    elif page == "About Project":
        render_about_page(bundle)


if __name__ == "__main__":
    main()
