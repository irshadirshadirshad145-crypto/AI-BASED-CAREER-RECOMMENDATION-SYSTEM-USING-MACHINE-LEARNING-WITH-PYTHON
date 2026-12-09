"""
Structured career profiles for the AI-Based Career Recommendation System.

Clearly separates verified job-market competencies (typical employer expectations)
from educational suggestions (beginner projects, study roadmaps, and courses).
"""

from typing import Dict, Any

CAREER_PROFILES: Dict[str, Dict[str, Any]] = {
    "Data Analyst": {
        "short_tagline": "Turn structured datasets into clear operational insights and business reports.",
        "description": (
            "Data Analysts collect, clean, transform, and interpret structured datasets to help "
            "organizations answer operational questions, monitor KPIs, and make evidence-based decisions. "
            "The role bridges technical querying and statistical reasoning with clear visual storytelling."
        ),
        "verified_market_requirements": {
            "required_technical_skills": [
                "SQL",
                "Excel",
                "Data Visualization",
                "Power BI / Tableau",
                "Statistics",
                "Python",
            ],
            "required_soft_skills": [
                "Analytical Thinking",
                "Attention to Detail",
                "Communication",
                "Problem Solving",
                "Presentation Skills",
            ],
            "recommended_programming_languages": [
                "SQL (PostgreSQL / MySQL / BigQuery)",
                "Python (Pandas, Matplotlib, Seaborn)",
                "R (optional for statistical reporting)",
            ],
            "entry_level_job_roles": [
                "Junior Data Analyst",
                "Reporting & BI Analyst",
                "Operations Data Analyst",
                "Marketing Analytics Associate",
            ],
            "market_note": (
                "Employer job descriptions typically emphasize SQL fluency, spreadsheet modeling, "
                "and BI dashboarding as baseline entry requirements, with Python increasingly preferred."
            ),
        },
        "educational_suggestions": {
            "beginner_projects": [
                "Retail Sales & Cohort Dashboard using SQL, Pandas, and Seaborn",
                "Customer Churn Exploratory Data Analysis with Cleaned CSV Pipelines",
                "Public Transit Delay & KPI Performance Report in Power BI or Tableau",
            ],
            "learning_roadmap": [
                {"step": "1. Master Spreadsheet Modeling & Descriptive Statistics", "duration": "3–4 weeks", "focus": "Pivot tables, lookup formulas, distributions, and hypothesis testing basics"},
                {"step": "2. Build Relational SQL Fluency", "duration": "4–5 weeks", "focus": "JOINs, CTEs, window functions, aggregations, and query optimization"},
                {"step": "3. Learn Python Data Analysis Stack", "duration": "4–6 weeks", "focus": "Pandas data cleaning, NumPy vectorization, Matplotlib & Seaborn charts"},
                {"step": "4. Design Executive BI Dashboards & Portfolio", "duration": "4 weeks", "focus": "Power BI / Tableau storytelling and 3 end-to-end documented case studies"},
            ],
            "recommended_courses_topics": [
                "Relational Databases & Intermediate SQL Querying",
                "Exploratory Data Analysis with Python & Pandas",
                "Applied Descriptive & Inferential Statistics",
                "Data Storytelling and Visual Design Best Practices",
            ],
        },
        "aligned_interests": ["Data & Analytics", "Business & Strategy", "Research & Mathematics"],
        "aligned_subjects": ["Statistics & Probability", "Mathematics", "Database Systems", "Business & Economics"],
        "aligned_work_types": ["Analytical & Research-Oriented", "Business & Client-Facing"],
    },
    "Data Scientist": {
        "short_tagline": "Combine statistical modeling, experimentation, and machine learning to forecast outcomes.",
        "description": (
            "Data Scientists frame ambiguous quantitative problems, design statistical experiments, "
            "engineer predictive features, and train machine learning models that uncover patterns "
            "and forecast future behavior across complex datasets."
        ),
        "verified_market_requirements": {
            "required_technical_skills": [
                "Python",
                "Statistics",
                "Machine Learning",
                "SQL",
                "Data Visualization",
                "Deep Learning",
            ],
            "required_soft_skills": [
                "Analytical Thinking",
                "Critical Thinking",
                "Problem Solving",
                "Communication",
                "Presentation Skills",
            ],
            "recommended_programming_languages": [
                "Python (Scikit-learn, Pandas, NumPy, SciPy)",
                "SQL",
                "R (for statistical inference & experimentation)",
            ],
            "entry_level_job_roles": [
                "Junior Data Scientist",
                "Associate Decision Scientist",
                "Quantitative Analytics Specialist",
                "Applied Research Analyst",
            ],
            "market_note": (
                "Hiring teams generally expect demonstrable statistics knowledge, supervised/unsupervised "
                "ML evaluation discipline, and the ability to communicate model trade-offs to non-technical peers."
            ),
        },
        "educational_suggestions": {
            "beginner_projects": [
                "Housing Price Regression Pipeline with Cross-Validation & Feature Importance",
                "A/B Test Statistical Significance Simulator & Conversion Analyzer",
                "Customer Segmentation Using K-Means Clustering & PCA Visualization",
            ],
            "learning_roadmap": [
                {"step": "1. Probability, Linear Algebra & Inferential Statistics", "duration": "4–6 weeks", "focus": "Distributions, confidence intervals, p-values, Bayesian intuition"},
                {"step": "2. Python Scientific Stack & Feature Engineering", "duration": "4–5 weeks", "focus": "NumPy, Pandas, handling missingness, encoding, and leakage prevention"},
                {"step": "3. Supervised & Unsupervised Machine Learning", "duration": "6–8 weeks", "focus": "Scikit-learn pipelines, tree ensembles, regularization, ROC-AUC/F1 metrics"},
                {"step": "4. Experiment Design & End-to-End Portfolio", "duration": "4–6 weeks", "focus": "A/B testing frameworks, reproducible notebooks, and clear business framing"},
            ],
            "recommended_courses_topics": [
                "Probability Theory & Applied Statistics for Data Science",
                "Supervised & Unsupervised Learning with Scikit-learn",
                "Causal Inference & A/B Experimentation Foundations",
                "Model Interpretability and Error Analysis",
            ],
        },
        "aligned_interests": ["Data & Analytics", "Artificial Intelligence", "Research & Mathematics"],
        "aligned_subjects": ["Statistics & Probability", "Mathematics", "Computer Science", "Database Systems"],
        "aligned_work_types": ["Analytical & Research-Oriented"],
    },
    "Machine Learning Engineer": {
        "short_tagline": "Design, train, optimize, and deploy reliable machine learning systems into production.",
        "description": (
            "Machine Learning Engineers sit at the intersection of applied machine learning and "
            "software engineering. They build reproducible training pipelines, optimize inference "
            "latency, monitor model drift, and deploy scalable ML services."
        ),
        "verified_market_requirements": {
            "required_technical_skills": [
                "Python",
                "Machine Learning",
                "Deep Learning",
                "Statistics",
                "System Design",
                "Docker & Kubernetes",
                "Git & Version Control",
            ],
            "required_soft_skills": [
                "Problem Solving",
                "Analytical Thinking",
                "Critical Thinking",
                "Team Collaboration",
                "Adaptability",
            ],
            "recommended_programming_languages": [
                "Python (Scikit-learn, PyTorch, TensorFlow)",
                "SQL",
                "C++ or Go (for high-throughput inference systems)",
            ],
            "entry_level_job_roles": [
                "Junior Machine Learning Engineer",
                "MLOps Associate Engineer",
                "Applied AI / ML Software Engineer",
                "Computer Vision / NLP Junior Engineer",
            ],
            "market_note": (
                "Job openings typically require strong software engineering hygiene (testing, Git, APIs, "
                "containerization) alongside hands-on ML model training and evaluation."
            ),
        },
        "educational_suggestions": {
            "beginner_projects": [
                "End-to-End Tabular Classifier Packaged as a Containerized REST API",
                "Image Classification Pipeline with Data Augmentation & Evaluation Report",
                "Automated Model Retraining & Drift Monitoring Workflow using Joblib & Scikit-learn",
            ],
            "learning_roadmap": [
                {"step": "1. Software Engineering & Data Structures in Python", "duration": "5–6 weeks", "focus": "Clean modular Python, OOP, unit testing, Git workflows, algorithms"},
                {"step": "2. Core ML Algorithms & Evaluation Rigor", "duration": "6–8 weeks", "focus": "Tree ensembles, gradient boosting, hyperparameter tuning, cross-validation"},
                {"step": "3. Deep Learning Foundations", "duration": "6–8 weeks", "focus": "Neural networks, PyTorch training loops, transfer learning, embeddings"},
                {"step": "4. Model Packaging, Serving & MLOps", "duration": "5–6 weeks", "focus": "FastAPI/Flask model serving, Docker containers, CI/CD, experiment tracking"},
            ],
            "recommended_courses_topics": [
                "Machine Learning Engineering & Production Pipelines",
                "Deep Learning & Neural Network Architectures",
                "Algorithms, Data Structures & Software Testing in Python",
                "Containerization & MLOps Fundamentals (Docker, CI/CD)",
            ],
        },
        "aligned_interests": ["Artificial Intelligence", "Software Architecture", "Research & Mathematics", "Automation & Scripting"],
        "aligned_subjects": ["Mathematics", "Algorithms & Data Structures", "Computer Science", "Statistics & Probability"],
        "aligned_work_types": ["Coding & Building Systems", "Analytical & Research-Oriented"],
    },
    "Python Developer": {
        "short_tagline": "Build backend services, automation pipelines, CLI tools, and data-driven Python applications.",
        "description": (
            "Python Developers write clean, maintainable server-side applications, REST APIs, "
            "automation scripts, and internal developer tooling across web backends, data "
            "engineering, and enterprise workflows."
        ),
        "verified_market_requirements": {
            "required_technical_skills": [
                "Python",
                "SQL",
                "Git & Version Control",
                "Linux",
                "System Design",
                "Docker & Kubernetes",
            ],
            "required_soft_skills": [
                "Problem Solving",
                "Attention to Detail",
                "Team Collaboration",
                "Time Management",
                "Adaptability",
            ],
            "recommended_programming_languages": [
                "Python (FastAPI, Django, Flask, Pytest)",
                "SQL",
                "Bash / Shell Scripting",
            ],
            "entry_level_job_roles": [
                "Junior Python Developer",
                "Python Backend Engineer",
                "Automation & Scripting Engineer",
                "Junior API Developer",
            ],
            "market_note": (
                "Employers look for solid Python fundamentals, relational database modeling, "
                "automated testing with Pytest, and experience building HTTP APIs."
            ),
        },
        "educational_suggestions": {
            "beginner_projects": [
                "Task & Inventory REST API with FastAPI, SQLite/PostgreSQL, and Pytest Suite",
                "Automated Log Parser & CSV Report Generator CLI Tool",
                "Scheduled Web Scraper & Price Change Notification Service",
            ],
            "learning_roadmap": [
                {"step": "1. Idiomatic Python & Object-Oriented Design", "duration": "4–5 weeks", "focus": "Type hints, decorators, virtual environments, packaging, unit testing"},
                {"step": "2. Databases, ORMs & SQL Integration", "duration": "4 weeks", "focus": "PostgreSQL/SQLite, schema design, parameterized queries, SQLAlchemy"},
                {"step": "3. Backend Frameworks & API Security", "duration": "5–6 weeks", "focus": "FastAPI or Django REST Framework, authentication, validation, error handling"},
                {"step": "4. Automation, Async I/O & Deployment", "duration": "4 weeks", "focus": "Asyncio, background workers, Docker, Linux basics, Git CI pipelines"},
            ],
            "recommended_courses_topics": [
                "Intermediate & Idiomatic Python Programming",
                "REST API Development with FastAPI / Django",
                "Automated Software Testing with Pytest",
                "Database Design & SQL for Backend Developers",
            ],
        },
        "aligned_interests": ["Automation & Scripting", "Software Architecture", "Web & App Development", "Data & Analytics"],
        "aligned_subjects": ["Computer Science", "Algorithms & Data Structures", "Database Systems"],
        "aligned_work_types": ["Coding & Building Systems"],
    },
    "Web Developer": {
        "short_tagline": "Craft fast, accessible web applications spanning modern frontends and full-stack APIs.",
        "description": (
            "Web Developers build interactive browser experiences and full-stack web platforms. "
            "They translate visual designs into responsive, accessible interfaces connected to "
            "reliable APIs and databases."
        ),
        "verified_market_requirements": {
            "required_technical_skills": [
                "HTML/CSS",
                "JavaScript",
                "React",
                "Node.js",
                "Git & Version Control",
                "SQL",
            ],
            "required_soft_skills": [
                "Problem Solving",
                "Creativity",
                "Team Collaboration",
                "Attention to Detail",
                "Communication",
            ],
            "recommended_programming_languages": [
                "JavaScript / TypeScript",
                "HTML5 & Modern CSS",
                "SQL (or Python/Node.js for full-stack APIs)",
            ],
            "entry_level_job_roles": [
                "Junior Front-End Developer",
                "Junior Full-Stack Web Developer",
                "React / JavaScript Developer",
                "Web Application Developer",
            ],
            "market_note": (
                "Hiring teams prioritize semantic HTML, responsive CSS, TypeScript/JavaScript mastery, "
                "React component architecture, and working deployed portfolio projects."
            ),
        },
        "educational_suggestions": {
            "beginner_projects": [
                "Responsive Portfolio & Interactive Expense Tracker in React + TypeScript",
                "Full-Stack Event Booking App with Node.js/Express API and Authentication",
                "Accessible E-Commerce Product Filter & Shopping Cart Interface",
            ],
            "learning_roadmap": [
                {"step": "1. Semantic HTML, Modern CSS & Responsive Layout", "duration": "3–4 weeks", "focus": "Flexbox, CSS Grid, accessibility (ARIA), responsive breakpoints"},
                {"step": "2. JavaScript & TypeScript Foundations", "duration": "5–6 weeks", "focus": "DOM, Fetch API, async/await, ES modules, strict TypeScript"},
                {"step": "3. React Component Architecture & State Management", "duration": "5–6 weeks", "focus": "Hooks, routing, form validation, API integration, performance"},
                {"step": "4. Full-Stack APIs, Databases & Deployment", "duration": "5–6 weeks", "focus": "Node.js/Express, REST APIs, relational DBs, GitHub & cloud hosting"},
            ],
            "recommended_courses_topics": [
                "Modern HTML, CSS Grid/Flexbox & Web Accessibility (WCAG)",
                "JavaScript & TypeScript Deep Dive",
                "Component-Driven Frontend Engineering with React",
                "Full-Stack Web APIs with Node.js and Databases",
            ],
        },
        "aligned_interests": ["Web & App Development", "Design & User Experience", "Software Architecture"],
        "aligned_subjects": ["Computer Science", "Art & Visual Design", "Database Systems"],
        "aligned_work_types": ["Coding & Building Systems", "Creative & Design-Focused"],
    },
    "Software Engineer": {
        "short_tagline": "Architect, test, and scale reliable software systems across languages and platforms.",
        "description": (
            "Software Engineers apply computer science fundamentals, system architecture, and "
            "engineering rigor to build durable applications, distributed services, and core "
            "product infrastructure."
        ),
        "verified_market_requirements": {
            "required_technical_skills": [
                "Java",
                "C++",
                "Python",
                "System Design",
                "Git & Version Control",
                "SQL",
                "Linux",
            ],
            "required_soft_skills": [
                "Problem Solving",
                "Critical Thinking",
                "Team Collaboration",
                "Communication",
                "Time Management",
            ],
            "recommended_programming_languages": [
                "Java or C# (Enterprise & Backend Systems)",
                "Python or TypeScript",
                "C++ or Go (Performance-Critical Systems)",
            ],
            "entry_level_job_roles": [
                "Junior Software Engineer (SDE I)",
                "Associate Systems Developer",
                "Backend Software Engineer",
                "Graduate Software Engineering Trainee",
            ],
            "market_note": (
                "Technical interviews commonly assess data structures, algorithms, object-oriented design, "
                "debugging discipline, and collaborative Git workflows."
            ),
        },
        "educational_suggestions": {
            "beginner_projects": [
                "Multi-User Issue Tracker with Role-Based Access & Automated Test Suite",
                "In-Memory Caching Engine & Rate Limiter Service in Java or Python",
                "CLI Compiler / Expression Evaluator Demonstrating Core Data Structures",
            ],
            "learning_roadmap": [
                {"step": "1. Core Programming & Object-Oriented Principles", "duration": "4–6 weeks", "focus": "Clean code, SOLID principles, debugging, version control with Git"},
                {"step": "2. Data Structures & Algorithms Practice", "duration": "6–8 weeks", "focus": "Trees, graphs, hashing, dynamic programming, complexity analysis"},
                {"step": "3. Databases, Networking & Concurrency", "duration": "5–6 weeks", "focus": "ACID transactions, indexing, HTTP/TCP basics, multi-threading"},
                {"step": "4. System Design Basics & Production Engineering", "duration": "5–6 weeks", "focus": "API contracts, caching, observability, CI/CD, automated testing"},
            ],
            "recommended_courses_topics": [
                "Data Structures, Algorithms & Complexity Analysis",
                "Object-Oriented Architecture & Design Patterns",
                "Operating Systems, Concurrency & Computer Networks",
                "Introductory Distributed System Design & Testing",
            ],
        },
        "aligned_interests": ["Software Architecture", "Web & App Development", "Automation & Scripting", "Cloud & DevOps"],
        "aligned_subjects": ["Algorithms & Data Structures", "Computer Science", "Mathematics", "Physics & Logic"],
        "aligned_work_types": ["Coding & Building Systems"],
    },
    "Cybersecurity Analyst": {
        "short_tagline": "Defend networks, monitor threats, investigate incidents, and harden application security.",
        "description": (
            "Cybersecurity Analysts protect organizational infrastructure, applications, and data "
            "by monitoring security alerts, assessing vulnerabilities, investigating incidents, "
            "and enforcing security controls and compliance standards."
        ),
        "verified_market_requirements": {
            "required_technical_skills": [
                "Cybersecurity Basics",
                "Networking",
                "Linux",
                "Python",
                "Cloud Platforms (AWS/Azure/GCP)",
                "System Design",
            ],
            "required_soft_skills": [
                "Attention to Detail",
                "Critical Thinking",
                "Analytical Thinking",
                "Problem Solving",
                "Communication",
            ],
            "recommended_programming_languages": [
                "Python (Security automation & log parsing)",
                "Bash / PowerShell (System administration & triage)",
                "SQL (SIEM & security log querying)",
            ],
            "entry_level_job_roles": [
                "Junior Security Operations Center (SOC) Analyst",
                "Information Security Analyst",
                "Vulnerability Management Associate",
                "Junior Incident Response Analyst",
            ],
            "market_note": (
                "Entry-level roles prioritize TCP/IP networking, Linux administration, log analysis "
                "(SIEM), OWASP Top 10 awareness, and clear incident documentation."
            ),
        },
        "educational_suggestions": {
            "beginner_projects": [
                "Home Lab Network Traffic Analyzer with Wireshark & Anomaly Report",
                "Python Log Triage Script Detecting Brute-Force SSH Attempts",
                "Web Application OWASP Top 10 Security Audit Checklist & Remediation Lab",
            ],
            "learning_roadmap": [
                {"step": "1. Networking & Operating Systems Fundamentals", "duration": "5–6 weeks", "focus": "OSI model, TCP/IP, DNS, HTTP/TLS, Linux command line & permissions"},
                {"step": "2. Security Core Concepts & Threat Landscape", "duration": "4–6 weeks", "focus": "CIA triad, IAM, encryption basics, OWASP Top 10 vulnerabilities"},
                {"step": "3. Defensive Operations, SIEM & Log Triage", "duration": "5–6 weeks", "focus": "Packet inspection, alert triage, incident response playbooks"},
                {"step": "4. Hands-On Labs & Security Automation", "duration": "5–6 weeks", "focus": "Python scripting for security, sandboxed capture-the-flag labs"},
            ],
            "recommended_courses_topics": [
                "Computer Networking (TCP/IP, Firewalls & DNS Security)",
                "Linux Administration & System Hardening",
                "SOC Operations, Log Analysis & Incident Response",
                "Application Security & OWASP Vulnerability Remediation",
            ],
        },
        "aligned_interests": ["Security & Ethical Hacking", "Cloud & DevOps", "Automation & Scripting"],
        "aligned_subjects": ["Computer Networks", "Computer Science", "Physics & Logic"],
        "aligned_work_types": ["Security & Risk Investigation", "Infrastructure & Operations"],
    },
    "Business Analyst": {
        "short_tagline": "Bridge business stakeholders and technical teams with requirements, KPIs, and process clarity.",
        "description": (
            "Business Analysts evaluate organizational processes, gather stakeholder requirements, "
            "quantify operational bottlenecks, and translate business objectives into clear, "
            "measurable specifications for product and engineering teams."
        ),
        "verified_market_requirements": {
            "required_technical_skills": [
                "Excel",
                "Business Strategy",
                "Power BI / Tableau",
                "SQL",
                "Data Visualization",
            ],
            "required_soft_skills": [
                "Communication",
                "Presentation Skills",
                "Analytical Thinking",
                "Leadership",
                "Critical Thinking",
                "Team Collaboration",
            ],
            "recommended_programming_languages": [
                "SQL (for independent data validation)",
                "Excel Formulas / Power Query",
                "Python (helpful bonus for automating reports)",
            ],
            "entry_level_job_roles": [
                "Junior Business Analyst",
                "Business Systems Analyst",
                "Product Operations Analyst",
                "Strategy & Operations Associate",
            ],
            "market_note": (
                "Employers emphasize structured problem framing, requirements documentation (BRDs/user stories), "
                "spreadsheet modeling, stakeholder facilitation, and basic SQL/BI literacy."
            ),
        },
        "educational_suggestions": {
            "beginner_projects": [
                "E-Commerce Checkout Funnel Diagnosis & Process Improvement Proposal",
                "Requirements Specification & User Story Backlog for a Campus Portal",
                "Executive Financial KPI Model & Scenario Forecast Workbook in Excel",
            ],
            "learning_roadmap": [
                {"step": "1. Business Fundamentals & Structured Problem Solving", "duration": "3–4 weeks", "focus": "KPI trees, SWOT/root-cause analysis, process mapping (BPMN)"},
                {"step": "2. Requirements Elicitation & Agile Documentation", "duration": "4 weeks", "focus": "Stakeholder interviews, user stories, acceptance criteria, wireframing"},
                {"step": "3. Spreadsheet Modeling & BI Reporting", "duration": "4–5 weeks", "focus": "Advanced Excel, Power BI / Tableau dashboards, financial metrics"},
                {"step": "4. SQL Querying & Executive Case Presentations", "duration": "4 weeks", "focus": "Core SQL queries and concise executive deck storytelling"},
            ],
            "recommended_courses_topics": [
                "Business Analysis Fundamentals & Requirements Engineering",
                "Financial & Operational Modeling in Excel",
                "SQL & Business Intelligence Dashboarding",
                "Stakeholder Communication & Agile Product Delivery",
            ],
        },
        "aligned_interests": ["Business & Strategy", "Data & Analytics", "Design & User Experience"],
        "aligned_subjects": ["Business & Economics", "Statistics & Probability", "Mathematics", "Psychology & Human Behavior"],
        "aligned_work_types": ["Business & Client-Facing", "Analytical & Research-Oriented"],
    },
    "UI/UX Designer": {
        "short_tagline": "Research human behavior and design intuitive, accessible, visually coherent digital products.",
        "description": (
            "UI/UX Designers investigate user needs, architect intuitive information flows, "
            "build interactive wireframes and design systems, and validate usability through "
            "structured user testing in close partnership with engineers and product managers."
        ),
        "verified_market_requirements": {
            "required_technical_skills": [
                "Figma",
                "UI Prototyping",
                "User Research",
                "HTML/CSS",
                "Data Visualization",
            ],
            "required_soft_skills": [
                "Creativity",
                "Empathy & User Focus",
                "Communication",
                "Attention to Detail",
                "Presentation Skills",
                "Team Collaboration",
            ],
            "recommended_programming_languages": [
                "HTML & CSS (strongly valued for design-to-engineering handoff)",
                "Basic JavaScript (optional bonus for interactive prototypes)",
            ],
            "entry_level_job_roles": [
                "Junior UI/UX Designer",
                "Associate Product Designer",
                "Interaction Designer",
                "Junior UX Researcher",
            ],
            "market_note": (
                "Design hiring relies heavily on a case-study portfolio showing problem discovery, "
                "user research synthesis, iteration rationale, accessibility awareness, and Figma mastery."
            ),
        },
        "educational_suggestions": {
            "beginner_projects": [
                "Usability Redesign Case Study of a Public Utility or Transit App in Figma",
                "Accessible Component Design System (Typography, Tokens, Forms, States)",
                "Moderated 5-User Usability Study with Journey Map & Prototype Revisions",
            ],
            "learning_roadmap": [
                {"step": "1. Visual Design Principles & Accessibility", "duration": "3–4 weeks", "focus": "Hierarchy, typography, color contrast (WCAG), layout grids"},
                {"step": "2. UX Research & Information Architecture", "duration": "4–5 weeks", "focus": "User interviews, personas, user flows, wireframing, usability testing"},
                {"step": "3. Figma Prototyping & Design Systems", "duration": "4–5 weeks", "focus": "Auto-layout, component variants, interactive prototypes, dev handoff"},
                {"step": "4. Case Study Portfolio & Basic HTML/CSS", "duration": "4–6 weeks", "focus": "Publish 3 end-to-end process case studies with measurable outcomes"},
            ],
            "recommended_courses_topics": [
                "Human-Centered Design & UX Research Methods",
                "UI Systems, Typography & Visual Hierarchy in Figma",
                "Web Accessibility (WCAG AA/AAA) for Product Designers",
                "Foundational HTML & CSS for Designer-Developer Collaboration",
            ],
        },
        "aligned_interests": ["Design & User Experience", "Web & App Development", "Business & Strategy"],
        "aligned_subjects": ["Art & Visual Design", "Psychology & Human Behavior", "Computer Science"],
        "aligned_work_types": ["Creative & Design-Focused", "Business & Client-Facing"],
    },
    "Cloud Engineer": {
        "short_tagline": "Architect resilient cloud infrastructure, automated deployments, and scalable DevOps platforms.",
        "description": (
            "Cloud Engineers design, provision, automate, and monitor cloud infrastructure across "
            "platforms like AWS, Azure, and Google Cloud. They ensure high availability, cost "
            "efficiency, container orchestration, and secure CI/CD delivery pipelines."
        ),
        "verified_market_requirements": {
            "required_technical_skills": [
                "Cloud Platforms (AWS/Azure/GCP)",
                "Docker & Kubernetes",
                "Linux",
                "Networking",
                "Git & Version Control",
                "Python",
                "System Design",
            ],
            "required_soft_skills": [
                "Problem Solving",
                "Attention to Detail",
                "Adaptability",
                "Team Collaboration",
                "Time Management",
            ],
            "recommended_programming_languages": [
                "Python (Infrastructure automation & SDK scripting)",
                "Bash / Shell Scripting",
                "YAML / HCL (Terraform, Kubernetes manifests, CI pipelines)",
            ],
            "entry_level_job_roles": [
                "Junior Cloud Engineer",
                "Cloud Support Associate",
                "Junior DevOps / Infrastructure Engineer",
                "Associate Site Reliability Engineer (SRE)",
            ],
            "market_note": (
                "Employers look for strong Linux and networking fundamentals, Infrastructure-as-Code "
                "(Terraform), Docker container workflows, and hands-on deployment experience on a major cloud."
            ),
        },
        "educational_suggestions": {
            "beginner_projects": [
                "Multi-Container Web App Deployed with Docker Compose & Automated GitHub Actions CI",
                "Infrastructure-as-Code Cloud Network & Static Hosting Setup using Terraform",
                "Server Health & Uptime Monitoring Stack with Alerting Dashboards",
            ],
            "learning_roadmap": [
                {"step": "1. Linux Systems & Cloud Networking Core", "duration": "4–5 weeks", "focus": "Linux CLI, systemd, VPCs, subnets, DNS, load balancing, IAM"},
                {"step": "2. Core Cloud Services (AWS / GCP / Azure)", "duration": "5–6 weeks", "focus": "Compute, object storage, managed databases, serverless, billing"},
                {"step": "3. Containers, CI/CD & Automation", "duration": "5–6 weeks", "focus": "Docker images, Kubernetes basics, GitHub Actions, Python/Bash scripts"},
                {"step": "4. Infrastructure as Code & Observability", "duration": "4–5 weeks", "focus": "Terraform modules, structured logging, metrics, backup & recovery"},
            ],
            "recommended_courses_topics": [
                "Linux Administration & Cloud Networking Essentials",
                "Cloud Architecture Foundations (AWS / Google Cloud / Azure)",
                "Containers & Orchestration with Docker and Kubernetes",
                "Infrastructure as Code (Terraform) & CI/CD Pipelines",
            ],
        },
        "aligned_interests": ["Cloud & DevOps", "Automation & Scripting", "Software Architecture", "Security & Ethical Hacking"],
        "aligned_subjects": ["Computer Networks", "Computer Science", "Physics & Logic"],
        "aligned_work_types": ["Infrastructure & Operations", "Coding & Building Systems"],
    },
}
