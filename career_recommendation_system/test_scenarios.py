"""
Automated verification suite testing all 6 required scenarios (with all existing
fields + all 30 structured assessment questions) against model.pkl.
"""

from __future__ import annotations

import sys
from typing import Any, Dict, List

from predict_cli import predict_career

TEST_SCENARIOS: List[Dict[str, Any]] = [
    {
        "id": 1,
        "name": "Student with Python, SQL and Excel skills",
        "expect_valid": True,
        "expected_any_top3": {"Data Analyst", "Data Scientist", "Business Analyst"},
        "payload": {
            "student_name": "Aarav Patel",
            "education_qualification": "Bachelor's Degree",
            "degree_department": "Mathematics & Statistics",
            "technical_skills": ["Python", "SQL", "Excel", "Data Visualization"],
            "programming_knowledge": "Intermediate",
            "soft_skills": ["Analytical Thinking", "Attention to Detail", "Communication"],
            "areas_of_interest": ["Data & Analytics", "Business & Strategy"],
            "favourite_subjects": ["Statistics & Probability", "Database Systems"],
            "preferred_work_type": "Analytical & Research-Oriented",
            "responses": {
                "q01_most_confident_skill": "SQL",
                "q02_python_comfort": 4,
                "q03_sql_familiarity": 5,
                "q04_excel_comfort": 5,
                "q05_ml_algorithms": "Studied concepts only",
                "q06_web_basics_familiarity": 2,
                "q07_react_node_dev": "Never used",
                "q08_java_cpp_comfort": 2,
                "q09_git_familiarity": 3,
                "q10_improve_next": ["Power BI / Tableau", "Statistics"],
                "q11_enjoyed_work_type": "Analytical & Research-Oriented",
                "q12_team_vs_independent": "Balanced independent & team",
                "q13_core_activity_pref": "Analysing data & insights",
                "q14_technical_problem_solving": 4,
                "q15_practical_vs_research": "Mostly practical with some research",
                "q16_problem_solving_conf": 4,
                "q17_analytical_thinking": 5,
                "q18_tech_communication": 4,
                "q19_creativity_rating": 3,
                "q20_leadership_comfort": 3,
                "q21_team_collaboration": 4,
                "q22_attention_to_detail": 5,
                "q23_top_tech_domain": "Data & Analytics",
                "q24_ai_ml_interest": 3,
                "q25_data_viz_interest": 5,
                "q26_web_mobile_interest": 2,
                "q27_sec_cloud_devops_interest": ["Not currently interested"],
                "q28_favourite_subject_top": "Statistics & Probability",
                "q29_subject_cluster_pref": "Statistics",
                "q30_career_field_explore": ["Data & Analytics", "Business & Product Analysis"],
            },
        },
    },
    {
        "id": 2,
        "name": "Student interested in programming and software development",
        "expect_valid": True,
        "expected_any_top3": {"Software Engineer", "Python Developer", "Web Developer"},
        "payload": {
            "student_name": "Rohan Sharma",
            "education_qualification": "Undergraduate (Pursuing)",
            "degree_department": "Computer Science & Engineering",
            "technical_skills": ["Java", "C++", "Python", "System Design", "Git & Version Control"],
            "programming_knowledge": "Advanced",
            "soft_skills": ["Problem Solving", "Critical Thinking", "Team Collaboration"],
            "areas_of_interest": ["Software Architecture", "Web & App Development"],
            "favourite_subjects": ["Algorithms & Data Structures", "Computer Science"],
            "preferred_work_type": "Coding & Building Systems",
            "responses": {
                "q01_most_confident_skill": "Java",
                "q02_python_comfort": 4,
                "q03_sql_familiarity": 4,
                "q04_excel_comfort": 2,
                "q05_ml_algorithms": "Studied concepts only",
                "q06_web_basics_familiarity": 3,
                "q07_react_node_dev": "Built small web apps",
                "q08_java_cpp_comfort": 5,
                "q09_git_familiarity": 5,
                "q10_improve_next": ["System Design", "Docker & Kubernetes"],
                "q11_enjoyed_work_type": "Coding & Building Systems",
                "q12_team_vs_independent": "Balanced independent & team",
                "q13_core_activity_pref": "Coding & engineering",
                "q14_technical_problem_solving": 5,
                "q15_practical_vs_research": "Hands-on practical projects",
                "q16_problem_solving_conf": 5,
                "q17_analytical_thinking": 4,
                "q18_tech_communication": 4,
                "q19_creativity_rating": 3,
                "q20_leadership_comfort": 3,
                "q21_team_collaboration": 4,
                "q22_attention_to_detail": 4,
                "q23_top_tech_domain": "Software Architecture",
                "q24_ai_ml_interest": 3,
                "q25_data_viz_interest": 2,
                "q26_web_mobile_interest": 4,
                "q27_sec_cloud_devops_interest": ["Cloud Computing (AWS/Azure/GCP)"],
                "q28_favourite_subject_top": "Algorithms & Data Structures",
                "q29_subject_cluster_pref": "Programming",
                "q30_career_field_explore": ["Software & Backend Engineering", "Web & Frontend Engineering"],
            },
        },
    },
    {
        "id": 3,
        "name": "Student interested in design and creativity",
        "expect_valid": True,
        "expected_any_top3": {"UI/UX Designer", "Web Developer"},
        "payload": {
            "student_name": "Meera Nair",
            "education_qualification": "Bachelor's Degree",
            "degree_department": "Design & Visual Arts",
            "technical_skills": ["Figma", "UI Prototyping", "User Research", "HTML/CSS"],
            "programming_knowledge": "Beginner",
            "soft_skills": ["Creativity", "Empathy & User Focus", "Communication"],
            "areas_of_interest": ["Design & User Experience"],
            "favourite_subjects": ["Art & Visual Design", "Psychology & Human Behavior"],
            "preferred_work_type": "Creative & Design-Focused",
            "responses": {
                "q01_most_confident_skill": "Figma",
                "q02_python_comfort": 1,
                "q03_sql_familiarity": 1,
                "q04_excel_comfort": 2,
                "q05_ml_algorithms": "No experience",
                "q06_web_basics_familiarity": 4,
                "q07_react_node_dev": "Tried tutorials",
                "q08_java_cpp_comfort": 1,
                "q09_git_familiarity": 2,
                "q10_improve_next": ["UI Prototyping", "User Research", "HTML/CSS"],
                "q11_enjoyed_work_type": "Creative & Design-Focused",
                "q12_team_vs_independent": "Highly collaborative team",
                "q13_core_activity_pref": "Designing interfaces & experiences",
                "q14_technical_problem_solving": 3,
                "q15_practical_vs_research": "Hands-on practical projects",
                "q16_problem_solving_conf": 4,
                "q17_analytical_thinking": 3,
                "q18_tech_communication": 4,
                "q19_creativity_rating": 5,
                "q20_leadership_comfort": 4,
                "q21_team_collaboration": 5,
                "q22_attention_to_detail": 5,
                "q23_top_tech_domain": "Design & User Experience",
                "q24_ai_ml_interest": 2,
                "q25_data_viz_interest": 3,
                "q26_web_mobile_interest": 4,
                "q27_sec_cloud_devops_interest": ["Not currently interested"],
                "q28_favourite_subject_top": "Art & Visual Design",
                "q29_subject_cluster_pref": "Design",
                "q30_career_field_explore": ["UI/UX & Product Design", "Web & Frontend Engineering"],
            },
        },
    },
    {
        "id": 4,
        "name": "Student with limited technical skills",
        "expect_valid": True,
        "expected_any_top3": {"Business Analyst", "UI/UX Designer", "Data Analyst"},
        "payload": {
            "student_name": "Divya Krishnan",
            "education_qualification": "High School / 12th Grade",
            "degree_department": "Business & Commerce",
            "technical_skills": [],
            "programming_knowledge": "None",
            "soft_skills": ["Communication", "Presentation Skills", "Leadership"],
            "areas_of_interest": ["Business & Strategy"],
            "favourite_subjects": ["Business & Economics", "Psychology & Human Behavior"],
            "preferred_work_type": "Business & Client-Facing",
            "responses": {
                "q01_most_confident_skill": "None / Still Exploring",
                "q02_python_comfort": 1,
                "q03_sql_familiarity": 1,
                "q04_excel_comfort": 3,
                "q05_ml_algorithms": "No experience",
                "q06_web_basics_familiarity": 1,
                "q07_react_node_dev": "Never used",
                "q08_java_cpp_comfort": 1,
                "q09_git_familiarity": 1,
                "q10_improve_next": ["Excel", "Business Strategy", "Power BI / Tableau"],
                "q11_enjoyed_work_type": "Business & Client-Facing",
                "q12_team_vs_independent": "Leading cross-functional teams",
                "q13_core_activity_pref": "Managing projects & business strategy",
                "q14_technical_problem_solving": 3,
                "q15_practical_vs_research": "Hands-on practical projects",
                "q16_problem_solving_conf": 4,
                "q17_analytical_thinking": 4,
                "q18_tech_communication": 5,
                "q19_creativity_rating": 4,
                "q20_leadership_comfort": 5,
                "q21_team_collaboration": 5,
                "q22_attention_to_detail": 4,
                "q23_top_tech_domain": "Business & Strategy",
                "q24_ai_ml_interest": 2,
                "q25_data_viz_interest": 4,
                "q26_web_mobile_interest": 2,
                "q27_sec_cloud_devops_interest": ["Not currently interested"],
                "q28_favourite_subject_top": "Business & Economics",
                "q29_subject_cluster_pref": "Business-related",
                "q30_career_field_explore": ["Business & Product Analysis", "Data & Analytics"],
            },
        },
    },
    {
        "id": 5,
        "name": "Student with multiple interests",
        "expect_valid": True,
        "expected_any_top3": {
            "Machine Learning Engineer",
            "Data Scientist",
            "Cloud Engineer",
            "Python Developer",
            "Software Engineer",
        },
        "payload": {
            "student_name": "Karthik Subramanian",
            "education_qualification": "Master's Degree",
            "degree_department": "Data Science & AI",
            "technical_skills": ["Python", "Machine Learning", "Docker & Kubernetes", "Cloud Platforms (AWS/Azure/GCP)", "SQL"],
            "programming_knowledge": "Advanced",
            "soft_skills": ["Problem Solving", "Analytical Thinking", "Adaptability"],
            "areas_of_interest": ["Artificial Intelligence", "Cloud & DevOps", "Data & Analytics", "Software Architecture"],
            "favourite_subjects": ["Mathematics", "Computer Science", "Statistics & Probability"],
            "preferred_work_type": "Coding & Building Systems",
            "responses": {
                "q01_most_confident_skill": "Python",
                "q02_python_comfort": 5,
                "q03_sql_familiarity": 4,
                "q04_excel_comfort": 3,
                "q05_ml_algorithms": "Built end-to-end ML projects",
                "q06_web_basics_familiarity": 3,
                "q07_react_node_dev": "Tried tutorials",
                "q08_java_cpp_comfort": 3,
                "q09_git_familiarity": 5,
                "q10_improve_next": ["Deep Learning", "System Design", "Docker & Kubernetes"],
                "q11_enjoyed_work_type": "Coding & Building Systems",
                "q12_team_vs_independent": "Balanced independent & team",
                "q13_core_activity_pref": "Coding & engineering",
                "q14_technical_problem_solving": 5,
                "q15_practical_vs_research": "Balanced practical & research",
                "q16_problem_solving_conf": 5,
                "q17_analytical_thinking": 5,
                "q18_tech_communication": 4,
                "q19_creativity_rating": 4,
                "q20_leadership_comfort": 3,
                "q21_team_collaboration": 4,
                "q22_attention_to_detail": 4,
                "q23_top_tech_domain": "Artificial Intelligence",
                "q24_ai_ml_interest": 5,
                "q25_data_viz_interest": 4,
                "q26_web_mobile_interest": 2,
                "q27_sec_cloud_devops_interest": ["Cloud Computing (AWS/Azure/GCP)", "DevOps & Containerization"],
                "q28_favourite_subject_top": "Mathematics",
                "q29_subject_cluster_pref": "Programming",
                "q30_career_field_explore": ["AI & Machine Learning", "Cloud & DevOps", "Data & Analytics"],
            },
        },
    },
    {
        "id": 6,
        "name": "Invalid or incomplete student information",
        "expect_valid": False,
        "expected_any_top3": set(),
        "payload": {
            "student_name": "1",
            "education_qualification": "",
            "degree_department": "Unknown Dept",
            "technical_skills": ["InvalidSkillXYZ"],
            "programming_knowledge": "Intermediate",
            "soft_skills": [],
            "areas_of_interest": [],
            "favourite_subjects": [],
            "preferred_work_type": "",
            "responses": {},
        },
    },
]


def run_all_tests() -> int:
    failures = 0
    print("=" * 74)
    print("RUNNING 6 AUTOMATED ML SCENARIO TESTS (CORE FIELDS + 30 QUESTIONS)")
    print("=" * 74)

    for case in TEST_SCENARIOS:
        res = predict_career(case["payload"], include_chart=False)
        ok = bool(res.get("ok"))
        print(f"\n[Scenario {case['id']}] {case['name']}")

        if case["expect_valid"]:
            if not ok:
                print(f"  FAIL: Expected valid prediction, got errors: {res.get('errors')}")
                failures += 1
                continue
            top3 = res["top_recommendations"]
            top3_names = [r["career"] for r in top3]
            formatted = ", ".join(f"{r['career']} ({r['confidence']:.1f}%)" for r in top3)
            print(f"  Top 3 ML Predictions: {formatted}")
            if not (set(top3_names) & case["expected_any_top3"]):
                print(f"  FAIL: None of {top3_names} matched expected domain set {case['expected_any_top3']}")
                failures += 1
            else:
                print("  PASS")
        else:
            if ok:
                print("  FAIL: Expected validation rejection, but prediction succeeded.")
                failures += 1
            else:
                print(f"  Rejected cleanly with {len(res['errors'])} validation messages:")
                for err in res["errors"][:5]:
                    print(f"    - {err}")
                print("  PASS")

    print("\n" + "=" * 74)
    if failures == 0:
        print("ALL 6 SCENARIOS PASSED SUCCESSFULLY.")
        return 0
    print(f"FAILED {failures} SCENARIO(S).")
    return 1


if __name__ == "__main__":
    sys.exit(run_all_tests())
