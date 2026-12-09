# AI-Based Career Recommendation System

A complete Machine Learning-powered career recommendation platform built with **Python, Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn, Streamlit, and Joblib**. The system analyses a student's educational qualification, technical skills, programming knowledge, soft skills, areas of interest, favourite subjects, and preferred work type using a trained **Random Forest Classifier** — without relying on any external LLM or paid AI API.

---

## Project Structure

```text
career_recommendation_system/
├── app.py              # Complete 5-page Streamlit web application
├── train_model.py      # End-to-end ML training, evaluation, plotting, and Joblib export
├── preprocessing.py    # Data cleaning, missing-value handling, validation, feature encoding
├── career_data.py      # Career descriptions, job-market requirements, educational roadmaps
├── build_dataset.py    # Realistic student profile dataset generator (with missing values)
├── predict_cli.py      # JSON stdin/stdout inference wrapper over model.pkl
├── test_scenarios.py   # Automated test suite covering all 6 verification scenarios
├── dataset.csv         # Sample student career recommendation dataset (1,662 rows)
├── model.pkl           # Trained Joblib Random Forest Classifier bundle
├── charts/             # Generated Matplotlib & Seaborn evaluation plots
├── requirements.txt    # Python dependencies
└── README.md           # Documentation & setup instructions
```

---

## Machine Learning Pipeline

1. **Data Cleaning (`preprocessing.py`)**:
   - Validates all 39 schema columns (8 core student profile fields + 30 structured assessment questions + target career label).
   - Tracks missing cells before imputation (335 missing cells across profile and question columns).
   - Imputes categorical fields with column mode, numeric 1–5 ratings with column median, and normalizes multi-label entries cleanly.
   - Removes exact duplicate records (12 duplicates removed from raw dataset).
2. **Feature Engineering & Encoding (`CareerFeaturePreprocessor`)**:
   - Preserves all core fields (Technical Skills, Programming Knowledge, Preferred Work Type, Soft Skills, Areas of Interest, Favourite Subjects, Education, Department).
   - Encodes all **30 structured career assessment questions** across 5 sections (17 rating questions, 10 single-select questions, and 3 multi-select questions) into **216 deterministic numeric features**.
3. **Model Training & Evaluation (`train_model.py`)**:
   - Stratified 80% / 20% train-test split.
   - `RandomForestClassifier(n_estimators=180, max_depth=16, min_samples_leaf=2, class_weight="balanced", random_state=42)`.
   - Evaluated using **Accuracy**, **Precision**, **Recall**, **F1-Score**, **5-Fold Stratified Cross-Validation**, and a full **Confusion Matrix**.
   - Saved via `joblib.dump()` to `model.pkl`.

---

## Installation & Running Locally

### 1. Create a Python Virtual Environment (Recommended)

```bash
cd career_recommendation_system
python3 -m venv .venv
source .venv/bin/activate      # On Windows: .venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Train & Evaluate the Machine Learning Model

```bash
python train_model.py
```

This cleans `dataset.csv`, trains the `RandomForestClassifier`, prints evaluation metrics, generates Matplotlib/Seaborn charts in `charts/`, and saves `model.pkl`.

### 4. Run Automated Scenario Verification Tests

```bash
python test_scenarios.py
```

### 5. Launch the Streamlit Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal (typically `http://localhost:8501`).

---

## Supported Career Categories (10)

- Data Analyst
- Data Scientist
- Machine Learning Engineer
- Python Developer
- Web Developer
- Software Engineer
- Cybersecurity Analyst
- Business Analyst
- UI/UX Designer
- Cloud Engineer

> **Note:** Predictions come directly from the trained `RandomForestClassifier` probability distribution (`predict_proba`). Career Details pages clearly separate **Verified Job-Market Requirements** from **Educational Suggestions** (beginner projects, study roadmaps, and courses).
