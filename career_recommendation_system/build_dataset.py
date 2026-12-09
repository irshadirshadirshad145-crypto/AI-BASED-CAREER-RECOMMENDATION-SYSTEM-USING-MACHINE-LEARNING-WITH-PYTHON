"""
Generates a realistic, balanced student career recommendation dataset (dataset.csv)
covering all 10 career categories, all existing student profile fields, AND all 30
structured career assessment questions, including cross-disciplinary multi-interest
students, beginners with limited technical skills, and ~2.5% missing entries.
"""

from __future__ import annotations

import os
from typing import Dict, List

import numpy as np
import pandas as pd

from preprocessing import (
    AREAS_OF_INTEREST,
    CAREER_CATEGORIES,
    EDUCATION_LEVELS,
    FAVOURITE_SUBJECTS,
    PROGRAMMING_LEVELS,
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
)

CAREER_GENERATORS: Dict[str, Dict] = {
    "Data Analyst": {
        "edu_weights": [0.05, 0.08, 0.34, 0.38, 0.14, 0.01],
        "dept_choices": ["Mathematics & Statistics", "Business & Commerce", "Data Science & AI", "Information Technology", "Computer Science & Engineering", "Other / General Studies"],
        "dept_weights": [0.24, 0.24, 0.18, 0.15, 0.12, 0.07],
        "prog_weights": [0.10, 0.38, 0.42, 0.10],
        "core_tech": ["SQL", "Excel", "Data Visualization", "Power BI / Tableau", "Statistics", "Python"],
        "secondary_tech": ["Business Strategy", "Git & Version Control", "Machine Learning"],
        "core_soft": ["Analytical Thinking", "Attention to Detail", "Communication", "Problem Solving", "Presentation Skills"],
        "core_interests": ["Data & Analytics", "Business & Strategy", "Research & Mathematics"],
        "core_subjects": ["Statistics & Probability", "Database Systems", "Mathematics", "Business & Economics"],
        "work_choices": ["Analytical & Research-Oriented", "Business & Client-Facing", "Coding & Building Systems"],
        "work_weights": [0.62, 0.30, 0.08],
        "tech_count_range": (2, 5),
        "ratings": {
            "q02_python_comfort": (3.2, 1.0),
            "q03_sql_familiarity": (4.3, 0.8),
            "q04_excel_comfort": (4.5, 0.7),
            "q06_web_basics_familiarity": (2.0, 0.9),
            "q08_java_cpp_comfort": (1.8, 0.9),
            "q09_git_familiarity": (2.9, 1.0),
            "q14_technical_problem_solving": (3.9, 0.8),
            "q16_problem_solving_conf": (4.0, 0.7),
            "q17_analytical_thinking": (4.5, 0.6),
            "q18_tech_communication": (4.1, 0.8),
            "q19_creativity_rating": (3.2, 0.9),
            "q20_leadership_comfort": (3.3, 0.9),
            "q21_team_collaboration": (4.0, 0.7),
            "q22_attention_to_detail": (4.5, 0.6),
            "q24_ai_ml_interest": (3.2, 1.0),
            "q25_data_viz_interest": (4.7, 0.5),
            "q26_web_mobile_interest": (2.0, 0.9),
        },
        "q05_weights": [0.38, 0.40, 0.18, 0.04],
        "q07_weights": [0.75, 0.18, 0.06, 0.01],
        "q12_weights": [0.22, 0.48, 0.25, 0.05],
        "q13_weights": [0.10, 0.72, 0.03, 0.13, 0.02],
        "q15_weights": [0.35, 0.38, 0.22, 0.05],
        "q27_primary": ["Not currently interested", "Cloud Computing (AWS/Azure/GCP)"],
        "q29_weights": [0.22, 0.54, 0.10, 0.02, 0.12],
        "q30_primary": ["Data & Analytics", "Business & Product Analysis", "AI & Machine Learning"],
    },
    "Data Scientist": {
        "edu_weights": [0.01, 0.02, 0.22, 0.36, 0.31, 0.08],
        "dept_choices": ["Data Science & AI", "Mathematics & Statistics", "Computer Science & Engineering", "Information Technology", "Electronics & Communication"],
        "dept_weights": [0.34, 0.28, 0.22, 0.10, 0.06],
        "prog_weights": [0.00, 0.12, 0.48, 0.40],
        "core_tech": ["Python", "Statistics", "Machine Learning", "SQL", "Data Visualization", "Deep Learning"],
        "secondary_tech": ["Excel", "Power BI / Tableau", "Git & Version Control", "Cloud Platforms (AWS/Azure/GCP)"],
        "core_soft": ["Analytical Thinking", "Critical Thinking", "Problem Solving", "Communication", "Presentation Skills"],
        "core_interests": ["Data & Analytics", "Artificial Intelligence", "Research & Mathematics"],
        "core_subjects": ["Statistics & Probability", "Mathematics", "Computer Science", "Database Systems", "Physics & Logic"],
        "work_choices": ["Analytical & Research-Oriented", "Coding & Building Systems", "Business & Client-Facing"],
        "work_weights": [0.74, 0.20, 0.06],
        "tech_count_range": (3, 6),
        "ratings": {
            "q02_python_comfort": (4.4, 0.7),
            "q03_sql_familiarity": (4.0, 0.8),
            "q04_excel_comfort": (3.7, 0.9),
            "q06_web_basics_familiarity": (2.1, 0.9),
            "q08_java_cpp_comfort": (2.4, 1.0),
            "q09_git_familiarity": (3.7, 0.9),
            "q14_technical_problem_solving": (4.4, 0.7),
            "q16_problem_solving_conf": (4.4, 0.6),
            "q17_analytical_thinking": (4.7, 0.5),
            "q18_tech_communication": (4.1, 0.8),
            "q19_creativity_rating": (3.4, 0.9),
            "q20_leadership_comfort": (3.4, 0.9),
            "q21_team_collaboration": (3.9, 0.8),
            "q22_attention_to_detail": (4.2, 0.7),
            "q24_ai_ml_interest": (4.6, 0.6),
            "q25_data_viz_interest": (4.4, 0.7),
            "q26_web_mobile_interest": (2.0, 0.9),
        },
        "q05_weights": [0.04, 0.16, 0.42, 0.38],
        "q07_weights": [0.68, 0.22, 0.08, 0.02],
        "q12_weights": [0.28, 0.46, 0.20, 0.06],
        "q13_weights": [0.24, 0.66, 0.02, 0.06, 0.02],
        "q15_weights": [0.12, 0.22, 0.38, 0.28],
        "q27_primary": ["Not currently interested", "Cloud Computing (AWS/Azure/GCP)"],
        "q29_weights": [0.36, 0.44, 0.16, 0.01, 0.03],
        "q30_primary": ["AI & Machine Learning", "Data & Analytics"],
    },
    "Machine Learning Engineer": {
        "edu_weights": [0.01, 0.02, 0.24, 0.38, 0.29, 0.06],
        "dept_choices": ["Data Science & AI", "Computer Science & Engineering", "Mathematics & Statistics", "Electronics & Communication", "Information Technology"],
        "dept_weights": [0.36, 0.36, 0.12, 0.08, 0.08],
        "prog_weights": [0.00, 0.05, 0.40, 0.55],
        "core_tech": ["Python", "Machine Learning", "Deep Learning", "Statistics", "System Design", "Docker & Kubernetes", "Git & Version Control"],
        "secondary_tech": ["C++", "Linux", "Cloud Platforms (AWS/Azure/GCP)", "SQL"],
        "core_soft": ["Problem Solving", "Analytical Thinking", "Critical Thinking", "Team Collaboration", "Adaptability"],
        "core_interests": ["Artificial Intelligence", "Software Architecture", "Research & Mathematics", "Automation & Scripting"],
        "core_subjects": ["Mathematics", "Algorithms & Data Structures", "Computer Science", "Statistics & Probability"],
        "work_choices": ["Coding & Building Systems", "Analytical & Research-Oriented", "Infrastructure & Operations"],
        "work_weights": [0.56, 0.36, 0.08],
        "tech_count_range": (4, 7),
        "ratings": {
            "q02_python_comfort": (4.7, 0.5),
            "q03_sql_familiarity": (3.4, 0.9),
            "q04_excel_comfort": (2.8, 0.9),
            "q06_web_basics_familiarity": (2.4, 1.0),
            "q08_java_cpp_comfort": (3.6, 1.0),
            "q09_git_familiarity": (4.4, 0.7),
            "q14_technical_problem_solving": (4.7, 0.5),
            "q16_problem_solving_conf": (4.6, 0.6),
            "q17_analytical_thinking": (4.5, 0.6),
            "q18_tech_communication": (3.7, 0.8),
            "q19_creativity_rating": (3.5, 0.9),
            "q20_leadership_comfort": (3.3, 0.9),
            "q21_team_collaboration": (4.0, 0.8),
            "q22_attention_to_detail": (4.1, 0.8),
            "q24_ai_ml_interest": (4.8, 0.4),
            "q25_data_viz_interest": (3.4, 0.9),
            "q26_web_mobile_interest": (2.5, 1.0),
        },
        "q05_weights": [0.01, 0.08, 0.33, 0.58],
        "q07_weights": [0.55, 0.25, 0.14, 0.06],
        "q12_weights": [0.24, 0.46, 0.26, 0.04],
        "q13_weights": [0.56, 0.32, 0.02, 0.03, 0.07],
        "q15_weights": [0.24, 0.34, 0.28, 0.14],
        "q27_primary": ["Cloud Computing (AWS/Azure/GCP)", "DevOps & Containerization", "Not currently interested"],
        "q29_weights": [0.34, 0.22, 0.42, 0.01, 0.01],
        "q30_primary": ["AI & Machine Learning", "Software & Backend Engineering"],
    },
    "Python Developer": {
        "edu_weights": [0.04, 0.09, 0.34, 0.40, 0.12, 0.01],
        "dept_choices": ["Computer Science & Engineering", "Information Technology", "Data Science & AI", "Electronics & Communication", "Mathematics & Statistics"],
        "dept_weights": [0.38, 0.30, 0.14, 0.10, 0.08],
        "prog_weights": [0.00, 0.14, 0.52, 0.34],
        "core_tech": ["Python", "SQL", "Git & Version Control", "Linux", "System Design", "Docker & Kubernetes"],
        "secondary_tech": ["JavaScript", "Cloud Platforms (AWS/Azure/GCP)", "Data Visualization", "HTML/CSS"],
        "core_soft": ["Problem Solving", "Attention to Detail", "Team Collaboration", "Time Management", "Adaptability"],
        "core_interests": ["Automation & Scripting", "Software Architecture", "Web & App Development", "Data & Analytics"],
        "core_subjects": ["Computer Science", "Algorithms & Data Structures", "Database Systems", "Mathematics"],
        "work_choices": ["Coding & Building Systems", "Infrastructure & Operations", "Analytical & Research-Oriented"],
        "work_weights": [0.78, 0.12, 0.10],
        "tech_count_range": (3, 6),
        "ratings": {
            "q02_python_comfort": (4.7, 0.5),
            "q03_sql_familiarity": (3.9, 0.8),
            "q04_excel_comfort": (2.9, 0.9),
            "q06_web_basics_familiarity": (3.0, 1.0),
            "q08_java_cpp_comfort": (2.7, 1.0),
            "q09_git_familiarity": (4.3, 0.7),
            "q14_technical_problem_solving": (4.5, 0.6),
            "q16_problem_solving_conf": (4.3, 0.7),
            "q17_analytical_thinking": (4.0, 0.8),
            "q18_tech_communication": (3.7, 0.8),
            "q19_creativity_rating": (3.3, 0.9),
            "q20_leadership_comfort": (3.2, 0.9),
            "q21_team_collaboration": (4.0, 0.8),
            "q22_attention_to_detail": (4.2, 0.7),
            "q24_ai_ml_interest": (3.2, 1.0),
            "q25_data_viz_interest": (3.1, 1.0),
            "q26_web_mobile_interest": (3.4, 1.0),
        },
        "q05_weights": [0.35, 0.38, 0.22, 0.05],
        "q07_weights": [0.46, 0.30, 0.18, 0.06],
        "q12_weights": [0.30, 0.44, 0.22, 0.04],
        "q13_weights": [0.76, 0.12, 0.02, 0.04, 0.06],
        "q15_weights": [0.54, 0.32, 0.12, 0.02],
        "q27_primary": ["DevOps & Containerization", "Cloud Computing (AWS/Azure/GCP)", "Not currently interested"],
        "q29_weights": [0.16, 0.10, 0.68, 0.02, 0.04],
        "q30_primary": ["Software & Backend Engineering", "Data & Analytics", "Cloud & DevOps"],
    },
    "Web Developer": {
        "edu_weights": [0.07, 0.12, 0.36, 0.36, 0.08, 0.01],
        "dept_choices": ["Computer Science & Engineering", "Information Technology", "Design & Visual Arts", "Other / General Studies", "Electronics & Communication"],
        "dept_weights": [0.34, 0.34, 0.14, 0.10, 0.08],
        "prog_weights": [0.00, 0.22, 0.50, 0.28],
        "core_tech": ["HTML/CSS", "JavaScript", "React", "Node.js", "Git & Version Control", "SQL"],
        "secondary_tech": ["Figma", "UI Prototyping", "Python", "Docker & Kubernetes"],
        "core_soft": ["Problem Solving", "Creativity", "Team Collaboration", "Attention to Detail", "Communication"],
        "core_interests": ["Web & App Development", "Design & User Experience", "Software Architecture"],
        "core_subjects": ["Computer Science", "Art & Visual Design", "Database Systems", "Algorithms & Data Structures"],
        "work_choices": ["Coding & Building Systems", "Creative & Design-Focused", "Business & Client-Facing"],
        "work_weights": [0.68, 0.26, 0.06],
        "tech_count_range": (3, 6),
        "ratings": {
            "q02_python_comfort": (2.6, 1.0),
            "q03_sql_familiarity": (3.3, 0.9),
            "q04_excel_comfort": (2.4, 0.9),
            "q06_web_basics_familiarity": (4.7, 0.5),
            "q08_java_cpp_comfort": (2.3, 1.0),
            "q09_git_familiarity": (4.2, 0.8),
            "q14_technical_problem_solving": (4.2, 0.7),
            "q16_problem_solving_conf": (4.1, 0.7),
            "q17_analytical_thinking": (3.7, 0.8),
            "q18_tech_communication": (3.9, 0.8),
            "q19_creativity_rating": (4.2, 0.7),
            "q20_leadership_comfort": (3.3, 0.9),
            "q21_team_collaboration": (4.2, 0.7),
            "q22_attention_to_detail": (4.1, 0.7),
            "q24_ai_ml_interest": (2.4, 1.0),
            "q25_data_viz_interest": (2.6, 1.0),
            "q26_web_mobile_interest": (4.8, 0.4),
        },
        "q05_weights": [0.64, 0.26, 0.08, 0.02],
        "q07_weights": [0.04, 0.14, 0.42, 0.40],
        "q12_weights": [0.20, 0.46, 0.30, 0.04],
        "q13_weights": [0.64, 0.04, 0.26, 0.04, 0.02],
        "q15_weights": [0.62, 0.28, 0.08, 0.02],
        "q27_primary": ["Not currently interested", "Cloud Computing (AWS/Azure/GCP)"],
        "q29_weights": [0.08, 0.04, 0.62, 0.22, 0.04],
        "q30_primary": ["Web & Frontend Engineering", "Software & Backend Engineering", "UI/UX & Product Design"],
    },
    "Software Engineer": {
        "edu_weights": [0.02, 0.05, 0.32, 0.45, 0.15, 0.01],
        "dept_choices": ["Computer Science & Engineering", "Information Technology", "Electronics & Communication", "Mathematics & Statistics", "Mechanical / Civil Engineering"],
        "dept_weights": [0.50, 0.26, 0.12, 0.07, 0.05],
        "prog_weights": [0.00, 0.08, 0.46, 0.46],
        "core_tech": ["Java", "C++", "Python", "System Design", "Git & Version Control", "SQL", "Linux"],
        "secondary_tech": ["JavaScript", "Node.js", "Docker & Kubernetes", "Cloud Platforms (AWS/Azure/GCP)"],
        "core_soft": ["Problem Solving", "Critical Thinking", "Team Collaboration", "Communication", "Time Management"],
        "core_interests": ["Software Architecture", "Web & App Development", "Automation & Scripting", "Cloud & DevOps"],
        "core_subjects": ["Algorithms & Data Structures", "Computer Science", "Mathematics", "Physics & Logic"],
        "work_choices": ["Coding & Building Systems", "Infrastructure & Operations", "Analytical & Research-Oriented"],
        "work_weights": [0.82, 0.10, 0.08],
        "tech_count_range": (4, 7),
        "ratings": {
            "q02_python_comfort": (3.8, 0.9),
            "q03_sql_familiarity": (3.8, 0.8),
            "q04_excel_comfort": (2.6, 0.9),
            "q06_web_basics_familiarity": (3.3, 1.0),
            "q08_java_cpp_comfort": (4.6, 0.6),
            "q09_git_familiarity": (4.5, 0.6),
            "q14_technical_problem_solving": (4.7, 0.5),
            "q16_problem_solving_conf": (4.6, 0.6),
            "q17_analytical_thinking": (4.3, 0.7),
            "q18_tech_communication": (3.9, 0.8),
            "q19_creativity_rating": (3.4, 0.9),
            "q20_leadership_comfort": (3.5, 0.9),
            "q21_team_collaboration": (4.2, 0.7),
            "q22_attention_to_detail": (4.1, 0.7),
            "q24_ai_ml_interest": (2.9, 1.0),
            "q25_data_viz_interest": (2.5, 0.9),
            "q26_web_mobile_interest": (3.7, 0.9),
        },
        "q05_weights": [0.42, 0.36, 0.17, 0.05],
        "q07_weights": [0.28, 0.28, 0.28, 0.16],
        "q12_weights": [0.22, 0.44, 0.28, 0.06],
        "q13_weights": [0.82, 0.06, 0.03, 0.04, 0.05],
        "q15_weights": [0.48, 0.34, 0.15, 0.03],
        "q27_primary": ["Cloud Computing (AWS/Azure/GCP)", "DevOps & Containerization", "Not currently interested"],
        "q29_weights": [0.20, 0.06, 0.70, 0.02, 0.02],
        "q30_primary": ["Software & Backend Engineering", "Web & Frontend Engineering", "Cloud & DevOps"],
    },
    "Cybersecurity Analyst": {
        "edu_weights": [0.04, 0.10, 0.30, 0.42, 0.13, 0.01],
        "dept_choices": ["Information Technology", "Computer Science & Engineering", "Electronics & Communication", "Other / General Studies"],
        "dept_weights": [0.38, 0.36, 0.18, 0.08],
        "prog_weights": [0.05, 0.28, 0.47, 0.20],
        "core_tech": ["Cybersecurity Basics", "Networking", "Linux", "Python", "System Design", "Cloud Platforms (AWS/Azure/GCP)"],
        "secondary_tech": ["SQL", "Docker & Kubernetes", "Git & Version Control"],
        "core_soft": ["Attention to Detail", "Critical Thinking", "Analytical Thinking", "Problem Solving", "Communication"],
        "core_interests": ["Security & Ethical Hacking", "Cloud & DevOps", "Automation & Scripting"],
        "core_subjects": ["Computer Networks", "Computer Science", "Physics & Logic", "Database Systems"],
        "work_choices": ["Security & Risk Investigation", "Infrastructure & Operations", "Analytical & Research-Oriented"],
        "work_weights": [0.76, 0.16, 0.08],
        "tech_count_range": (3, 6),
        "ratings": {
            "q02_python_comfort": (3.5, 0.9),
            "q03_sql_familiarity": (3.2, 0.9),
            "q04_excel_comfort": (2.7, 0.9),
            "q06_web_basics_familiarity": (2.8, 1.0),
            "q08_java_cpp_comfort": (2.6, 1.0),
            "q09_git_familiarity": (3.6, 0.9),
            "q14_technical_problem_solving": (4.5, 0.6),
            "q16_problem_solving_conf": (4.4, 0.7),
            "q17_analytical_thinking": (4.4, 0.6),
            "q18_tech_communication": (3.9, 0.8),
            "q19_creativity_rating": (3.2, 0.9),
            "q20_leadership_comfort": (3.4, 0.9),
            "q21_team_collaboration": (3.9, 0.8),
            "q22_attention_to_detail": (4.7, 0.5),
            "q24_ai_ml_interest": (2.5, 1.0),
            "q25_data_viz_interest": (2.6, 0.9),
            "q26_web_mobile_interest": (2.2, 0.9),
        },
        "q05_weights": [0.64, 0.28, 0.06, 0.02],
        "q07_weights": [0.72, 0.20, 0.06, 0.02],
        "q12_weights": [0.28, 0.46, 0.22, 0.04],
        "q13_weights": [0.16, 0.14, 0.01, 0.04, 0.65],
        "q15_weights": [0.46, 0.34, 0.16, 0.04],
        "q27_primary": ["Cybersecurity & Ethical Hacking", "Network & System Hardening", "Cloud Computing (AWS/Azure/GCP)"],
        "q29_weights": [0.14, 0.08, 0.66, 0.02, 0.10],
        "q30_primary": ["Cybersecurity", "Cloud & DevOps"],
    },
    "Business Analyst": {
        "edu_weights": [0.08, 0.10, 0.28, 0.36, 0.17, 0.01],
        "dept_choices": ["Business & Commerce", "Other / General Studies", "Mathematics & Statistics", "Information Technology", "Mechanical / Civil Engineering"],
        "dept_weights": [0.46, 0.20, 0.14, 0.12, 0.08],
        "prog_weights": [0.34, 0.44, 0.19, 0.03],
        "core_tech": ["Excel", "Business Strategy", "Power BI / Tableau", "SQL", "Data Visualization"],
        "secondary_tech": ["Statistics", "Python", "User Research"],
        "core_soft": ["Communication", "Presentation Skills", "Analytical Thinking", "Leadership", "Critical Thinking", "Team Collaboration"],
        "core_interests": ["Business & Strategy", "Data & Analytics", "Design & User Experience"],
        "core_subjects": ["Business & Economics", "Statistics & Probability", "Mathematics", "Psychology & Human Behavior"],
        "work_choices": ["Business & Client-Facing", "Analytical & Research-Oriented", "Creative & Design-Focused"],
        "work_weights": [0.74, 0.22, 0.04],
        "tech_count_range": (0, 4),
        "ratings": {
            "q02_python_comfort": (1.8, 0.9),
            "q03_sql_familiarity": (3.1, 1.0),
            "q04_excel_comfort": (4.3, 0.8),
            "q06_web_basics_familiarity": (1.6, 0.8),
            "q08_java_cpp_comfort": (1.3, 0.6),
            "q09_git_familiarity": (1.8, 0.9),
            "q14_technical_problem_solving": (3.2, 0.9),
            "q16_problem_solving_conf": (4.1, 0.7),
            "q17_analytical_thinking": (4.3, 0.7),
            "q18_tech_communication": (4.6, 0.6),
            "q19_creativity_rating": (3.6, 0.9),
            "q20_leadership_comfort": (4.4, 0.7),
            "q21_team_collaboration": (4.5, 0.6),
            "q22_attention_to_detail": (4.0, 0.8),
            "q24_ai_ml_interest": (2.2, 0.9),
            "q25_data_viz_interest": (4.0, 0.8),
            "q26_web_mobile_interest": (1.9, 0.9),
        },
        "q05_weights": [0.78, 0.18, 0.04, 0.00],
        "q07_weights": [0.88, 0.10, 0.02, 0.00],
        "q12_weights": [0.08, 0.28, 0.34, 0.30],
        "q13_weights": [0.03, 0.25, 0.04, 0.66, 0.02],
        "q15_weights": [0.40, 0.36, 0.20, 0.04],
        "q27_primary": ["Not currently interested"],
        "q29_weights": [0.10, 0.22, 0.04, 0.04, 0.60],
        "q30_primary": ["Business & Product Analysis", "Data & Analytics"],
    },
    "UI/UX Designer": {
        "edu_weights": [0.09, 0.14, 0.34, 0.34, 0.08, 0.01],
        "dept_choices": ["Design & Visual Arts", "Other / General Studies", "Information Technology", "Computer Science & Engineering", "Business & Commerce"],
        "dept_weights": [0.48, 0.20, 0.14, 0.10, 0.08],
        "prog_weights": [0.36, 0.44, 0.17, 0.03],
        "core_tech": ["Figma", "UI Prototyping", "User Research", "HTML/CSS"],
        "secondary_tech": ["JavaScript", "Data Visualization", "React"],
        "core_soft": ["Creativity", "Empathy & User Focus", "Communication", "Attention to Detail", "Presentation Skills", "Team Collaboration"],
        "core_interests": ["Design & User Experience", "Web & App Development", "Business & Strategy"],
        "core_subjects": ["Art & Visual Design", "Psychology & Human Behavior", "Computer Science", "Business & Economics"],
        "work_choices": ["Creative & Design-Focused", "Business & Client-Facing", "Coding & Building Systems"],
        "work_weights": [0.80, 0.12, 0.08],
        "tech_count_range": (0, 4),
        "ratings": {
            "q02_python_comfort": (1.6, 0.8),
            "q03_sql_familiarity": (1.6, 0.8),
            "q04_excel_comfort": (2.3, 0.9),
            "q06_web_basics_familiarity": (3.4, 1.0),
            "q08_java_cpp_comfort": (1.3, 0.6),
            "q09_git_familiarity": (2.3, 1.0),
            "q14_technical_problem_solving": (3.2, 0.9),
            "q16_problem_solving_conf": (4.0, 0.7),
            "q17_analytical_thinking": (3.6, 0.8),
            "q18_tech_communication": (4.3, 0.7),
            "q19_creativity_rating": (4.8, 0.4),
            "q20_leadership_comfort": (3.6, 0.9),
            "q21_team_collaboration": (4.4, 0.6),
            "q22_attention_to_detail": (4.4, 0.6),
            "q24_ai_ml_interest": (2.0, 0.9),
            "q25_data_viz_interest": (3.1, 1.0),
            "q26_web_mobile_interest": (3.9, 0.9),
        },
        "q05_weights": [0.82, 0.15, 0.03, 0.00],
        "q07_weights": [0.64, 0.24, 0.10, 0.02],
        "q12_weights": [0.16, 0.42, 0.36, 0.06],
        "q13_weights": [0.06, 0.04, 0.82, 0.07, 0.01],
        "q15_weights": [0.54, 0.30, 0.14, 0.02],
        "q27_primary": ["Not currently interested"],
        "q29_weights": [0.04, 0.04, 0.10, 0.74, 0.08],
        "q30_primary": ["UI/UX & Product Design", "Web & Frontend Engineering"],
    },
    "Cloud Engineer": {
        "edu_weights": [0.02, 0.08, 0.28, 0.46, 0.15, 0.01],
        "dept_choices": ["Computer Science & Engineering", "Information Technology", "Electronics & Communication", "Mechanical / Civil Engineering"],
        "dept_weights": [0.40, 0.36, 0.18, 0.06],
        "prog_weights": [0.02, 0.18, 0.52, 0.28],
        "core_tech": ["Cloud Platforms (AWS/Azure/GCP)", "Docker & Kubernetes", "Linux", "Networking", "Git & Version Control", "Python", "System Design"],
        "secondary_tech": ["Cybersecurity Basics", "SQL", "Node.js"],
        "core_soft": ["Problem Solving", "Attention to Detail", "Adaptability", "Team Collaboration", "Time Management"],
        "core_interests": ["Cloud & DevOps", "Automation & Scripting", "Software Architecture", "Security & Ethical Hacking"],
        "core_subjects": ["Computer Networks", "Computer Science", "Physics & Logic", "Database Systems"],
        "work_choices": ["Infrastructure & Operations", "Coding & Building Systems", "Security & Risk Investigation"],
        "work_weights": [0.72, 0.20, 0.08],
        "tech_count_range": (3, 6),
        "ratings": {
            "q02_python_comfort": (3.7, 0.9),
            "q03_sql_familiarity": (3.3, 0.9),
            "q04_excel_comfort": (2.5, 0.9),
            "q06_web_basics_familiarity": (2.7, 1.0),
            "q08_java_cpp_comfort": (2.8, 1.0),
            "q09_git_familiarity": (4.5, 0.6),
            "q14_technical_problem_solving": (4.5, 0.6),
            "q16_problem_solving_conf": (4.4, 0.6),
            "q17_analytical_thinking": (4.1, 0.7),
            "q18_tech_communication": (3.8, 0.8),
            "q19_creativity_rating": (3.2, 0.9),
            "q20_leadership_comfort": (3.5, 0.9),
            "q21_team_collaboration": (4.2, 0.7),
            "q22_attention_to_detail": (4.3, 0.7),
            "q24_ai_ml_interest": (2.6, 1.0),
            "q25_data_viz_interest": (2.5, 0.9),
            "q26_web_mobile_interest": (2.6, 1.0),
        },
        "q05_weights": [0.58, 0.30, 0.10, 0.02],
        "q07_weights": [0.54, 0.26, 0.14, 0.06],
        "q12_weights": [0.22, 0.46, 0.26, 0.06],
        "q13_weights": [0.24, 0.06, 0.02, 0.06, 0.62],
        "q15_weights": [0.58, 0.30, 0.10, 0.02],
        "q27_primary": ["Cloud Computing (AWS/Azure/GCP)", "DevOps & Containerization", "Network & System Hardening"],
        "q29_weights": [0.14, 0.06, 0.68, 0.02, 0.10],
        "q30_primary": ["Cloud & DevOps", "Software & Backend Engineering", "Cybersecurity"],
    },
}


def sample_subset(
    rng: np.random.Generator,
    primary: List[str],
    secondary: List[str],
    full_pool: List[str],
    k_min: int,
    k_max: int,
    noise_prob: float = 0.18,
) -> List[str]:
    k = int(rng.integers(k_min, k_max + 1))
    if k == 0:
        return []
    selected: List[str] = []
    n_primary = min(len(primary), max(1 if k > 0 else 0, int(round(k * rng.uniform(0.55, 0.90)))))
    if n_primary > 0:
        selected.extend(rng.choice(primary, size=n_primary, replace=False).tolist())
    remaining = k - len(selected)
    if remaining > 0 and secondary:
        avail_sec = [item for item in secondary if item not in selected]
        if avail_sec:
            n_sec = min(len(avail_sec), remaining)
            selected.extend(rng.choice(avail_sec, size=n_sec, replace=False).tolist())
    if rng.random() < noise_prob:
        avail_other = [item for item in full_pool if item not in selected]
        if avail_other:
            selected.append(str(rng.choice(avail_other)))
    return sorted(set(selected))


def sample_rating(rng: np.random.Generator, mean: float, std: float) -> int:
    val = int(round(rng.normal(mean, std)))
    return max(1, min(5, val))


def generate_career_dataset(
    samples_per_career: int = 165,
    missing_rate: float = 0.02,
    seed: int = 42,
) -> pd.DataFrame:
    """Create a 1,662-row student dataset spanning all existing fields + all 30 questions."""
    rng = np.random.default_rng(seed)
    rows: List[Dict[str, object]] = []

    for career in CAREER_CATEGORIES:
        spec = CAREER_GENERATORS[career]
        for _ in range(samples_per_career):
            edu = str(rng.choice(EDUCATION_LEVELS, p=spec["edu_weights"]))
            dept = str(rng.choice(spec["dept_choices"], p=spec["dept_weights"]))
            prog = str(rng.choice(PROGRAMMING_LEVELS, p=spec["prog_weights"]))
            work = str(rng.choice(spec["work_choices"], p=spec["work_weights"]))

            t_min, t_max = spec["tech_count_range"]
            if prog == "None":
                t_min, t_max = 0, min(2, t_max)
            elif prog == "Beginner":
                t_min, t_max = max(0, t_min - 1), min(3, t_max)

            tech_skills = sample_subset(
                rng, spec["core_tech"], spec["secondary_tech"], TECHNICAL_SKILLS, t_min, t_max, noise_prob=0.20
            )
            soft_skills = sample_subset(
                rng, spec["core_soft"], [], SOFT_SKILLS, 2, 4, noise_prob=0.30
            )
            interests = sample_subset(
                rng, spec["core_interests"], [], AREAS_OF_INTEREST, 1, 3, noise_prob=0.28
            )
            subjects = sample_subset(
                rng, spec["core_subjects"], [], FAVOURITE_SUBJECTS, 1, 3, noise_prob=0.25
            )

            # Generate coherent 30-question responses with organic real-world variance
            q01 = str(rng.choice(tech_skills)) if tech_skills else "None / Still Exploring"
            q05 = str(rng.choice(Q05_ML_EXPERIENCE_OPTIONS, p=spec["q05_weights"]))
            q07 = str(rng.choice(Q07_REACT_NODE_OPTIONS, p=spec["q07_weights"]))

            # Q10: technical area to improve next (often missing core skills or adjacent skills)
            improve_pool = [s for s in spec["core_tech"] + spec["secondary_tech"] if s not in tech_skills]
            if not improve_pool:
                improve_pool = spec["core_tech"]
            q10 = sample_subset(rng, improve_pool, spec["secondary_tech"], TECHNICAL_SKILLS, 1, 3, noise_prob=0.25)

            q11 = work if rng.random() < 0.78 else str(rng.choice(spec["work_choices"], p=spec["work_weights"]))
            q12 = str(rng.choice(Q12_TEAM_PREF_OPTIONS, p=spec["q12_weights"]))
            q13 = str(rng.choice(Q13_CORE_ACTIVITY_OPTIONS, p=spec["q13_weights"]))
            q15 = str(rng.choice(Q15_PRACTICAL_RESEARCH_OPTIONS, p=spec["q15_weights"]))
            q23 = str(rng.choice(interests)) if rng.random() < 0.80 else str(rng.choice(spec["core_interests"]))

            q27_primary = spec["q27_primary"]
            if q27_primary == ["Not currently interested"] and rng.random() < 0.82:
                q27 = ["Not currently interested"]
            else:
                q27 = sample_subset(rng, q27_primary, [], Q27_SEC_CLOUD_DEVOPS_OPTIONS, 1, 2, noise_prob=0.14)
                if "Not currently interested" in q27 and len(q27) > 1:
                    q27 = [x for x in q27 if x != "Not currently interested"]

            q28 = str(rng.choice(subjects)) if rng.random() < 0.80 else str(rng.choice(spec["core_subjects"]))
            q29 = str(rng.choice(Q29_SUBJECT_CLUSTER_OPTIONS, p=spec["q29_weights"]))
            q30 = sample_subset(rng, spec["q30_primary"], [], Q30_CAREER_DIRECTION_OPTIONS, 1, 2, noise_prob=0.22)

            record: Dict[str, object] = {
                "education_qualification": edu,
                "degree_department": dept,
                "technical_skills": ";".join(tech_skills) if tech_skills else "None",
                "programming_knowledge": prog,
                "soft_skills": ";".join(soft_skills),
                "areas_of_interest": ";".join(interests),
                "favourite_subjects": ";".join(subjects),
                "preferred_work_type": work,
                "q01_most_confident_skill": q01,
                "q05_ml_algorithms": q05,
                "q07_react_node_dev": q07,
                "q10_improve_next": ";".join(q10),
                "q11_enjoyed_work_type": q11,
                "q12_team_vs_independent": q12,
                "q13_core_activity_pref": q13,
                "q15_practical_vs_research": q15,
                "q23_top_tech_domain": q23,
                "q27_sec_cloud_devops_interest": ";".join(q27),
                "q28_favourite_subject_top": q28,
                "q29_subject_cluster_pref": q29,
                "q30_career_field_explore": ";".join(q30),
                "career": career,
            }

            # 17 rating questions (1-5) with slight noise so tree splits stay calibrated
            for rkey, (mean, std) in spec["ratings"].items():
                # Adjust technical ratings slightly downward when programming_knowledge is None
                adj_mean = mean
                if prog == "None" and rkey in {"q02_python_comfort", "q06_web_basics_familiarity", "q08_java_cpp_comfort", "q09_git_familiarity"}:
                    adj_mean = min(adj_mean, 1.5)
                record[rkey] = sample_rating(rng, adj_mean, std)

            rows.append(record)

    df = pd.DataFrame(rows)
    df = df.sample(frac=1.0, random_state=seed).reset_index(drop=True)

    # Inject controlled ~2% missing values across representative feature & question columns
    imputable_cols = [
        "education_qualification",
        "degree_department",
        "programming_knowledge",
        "preferred_work_type",
        "technical_skills",
        "q02_python_comfort",
        "q03_sql_familiarity",
        "q13_core_activity_pref",
        "q19_creativity_rating",
        "q29_subject_cluster_pref",
    ]
    for col in imputable_cols:
        mask = rng.random(len(df)) < missing_rate
        df.loc[mask, col] = np.nan

    duplicates = df.iloc[:12].copy()
    df = pd.concat([df, duplicates], ignore_index=True)

    return df


if __name__ == "__main__":
    out_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(out_dir, "dataset.csv")
    dataset = generate_career_dataset()
    dataset.to_csv(csv_path, index=False)
    print(f"Generated dataset with {len(dataset)} rows and {len(dataset.columns)} columns at {csv_path}")
