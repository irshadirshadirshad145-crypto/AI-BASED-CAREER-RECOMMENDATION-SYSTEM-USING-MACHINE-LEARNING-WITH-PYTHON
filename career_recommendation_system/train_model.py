"""
Machine Learning Training Pipeline for the AI-Based Career Recommendation System.

Trains a Scikit-learn RandomForestClassifier on all existing student profile fields
PLUS all 30 structured career assessment questions, evaluates Accuracy/Precision/
Recall/F1/5-Fold CV, saves model.pkl via Joblib, renders Matplotlib/Seaborn charts,
and exports the web runtime summary artifact.
"""

from __future__ import annotations

import json
import os
from typing import Any, Dict, List

os.environ.setdefault("MPLBACKEND", "Agg")
_mpl_dir = "/tmp/mpl_career_ml"
os.makedirs(_mpl_dir, exist_ok=True)
_rc_path = os.path.join(_mpl_dir, "matplotlibrc")
if not os.path.exists(_rc_path):
    with open(_rc_path, "w", encoding="utf-8") as _f:
        _f.write("backend: Agg\n")
os.environ.setdefault("MATPLOTLIBRC", _mpl_dir)
os.environ.setdefault("MPLCONFIGDIR", _mpl_dir)

import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split

from build_dataset import generate_career_dataset
from career_data import CAREER_PROFILES
from preprocessing import (
    AREAS_OF_INTEREST,
    DEGREE_DEPARTMENTS,
    EDUCATION_LEVELS,
    FAVOURITE_SUBJECTS,
    MULTI_SELECT_QUESTIONS,
    PREFERRED_WORK_TYPES,
    PROGRAMMING_LEVELS,
    QUESTION_LABELS,
    RATING_QUESTION_KEYS,
    REQUIRED_DATASET_COLUMNS,
    SINGLE_SELECT_QUESTIONS,
    SOFT_SKILLS,
    TECHNICAL_SKILLS,
    CareerFeaturePreprocessor,
    clean_dataset,
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_PATH = os.path.join(BASE_DIR, "dataset.csv")
MODEL_PATH = os.path.join(BASE_DIR, "model.pkl")
CHARTS_DIR = os.path.join(BASE_DIR, "charts")
WEB_ARTIFACT_PATH = os.path.abspath(
    os.path.join(BASE_DIR, "..", "src", "data", "trainedModelArtifact.json")
)


def serialize_decision_tree(tree_estimator) -> Dict[str, Any]:
    t = tree_estimator.tree_
    values = t.value[:, 0, :]
    row_sums = values.sum(axis=1, keepdims=True)
    row_sums[row_sums == 0] = 1.0
    probs = np.round(values / row_sums, 4).tolist()
    return {
        "feature": t.feature.tolist(),
        "threshold": [round(float(x), 4) for x in t.threshold.tolist()],
        "children_left": t.children_left.tolist(),
        "children_right": t.children_right.tolist(),
        "probs": probs,
    }


def generate_training_charts(
    cleaned_df: pd.DataFrame,
    cm: np.ndarray,
    classes: List[str],
    feature_importances: List[Dict[str, Any]],
    metrics: Dict[str, Any],
) -> None:
    os.makedirs(CHARTS_DIR, exist_ok=True)
    sns.set_theme(style="whitegrid", font_scale=0.95)
    navy = "#0F172A"
    purple = "#6D28D9"
    muted = "#475569"

    # 1. Career Distribution Chart
    fig, ax = plt.subplots(figsize=(9.5, 5.0), dpi=150)
    counts = cleaned_df["career"].value_counts().reindex(classes)
    colors = [purple if i % 2 == 0 else "#1E293B" for i in range(len(counts))]
    bars = ax.barh(counts.index[::-1], counts.values[::-1], color=colors[::-1], height=0.65)
    ax.set_title("Training Dataset Distribution Across Career Categories", fontsize=13, fontweight="bold", color=navy, pad=12)
    ax.set_xlabel("Number of Cleaned Student Profiles", fontsize=10, color=muted)
    ax.set_ylabel("")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    for bar in bars:
        width = bar.get_width()
        ax.text(width + 2.5, bar.get_y() + bar.get_height() / 2, f"{int(width)}", va="center", fontsize=9, color=navy, fontweight="semibold")
    plt.tight_layout()
    fig.savefig(os.path.join(CHARTS_DIR, "career_distribution.png"), bbox_inches="tight", facecolor="white")
    plt.close(fig)

    # 2. Confusion Matrix Heatmap
    fig, ax = plt.subplots(figsize=(9.5, 7.5), dpi=150)
    short_labels = [c.replace("Machine Learning Engineer", "ML Engineer").replace("Cybersecurity Analyst", "Cybersecurity") for c in classes]
    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Purples",
        xticklabels=short_labels,
        yticklabels=short_labels,
        linewidths=0.5,
        linecolor="#E2E8F0",
        cbar_kws={"label": "Test Samples"},
        ax=ax,
    )
    ax.set_title("Random Forest Confusion Matrix (Held-Out Test Set)", fontsize=13, fontweight="bold", color=navy, pad=14)
    ax.set_xlabel("Predicted Career", fontsize=10, color=navy, labelpad=8)
    ax.set_ylabel("Actual Career", fontsize=10, color=navy, labelpad=8)
    plt.xticks(rotation=35, ha="right")
    plt.yticks(rotation=0)
    plt.tight_layout()
    fig.savefig(os.path.join(CHARTS_DIR, "confusion_matrix.png"), bbox_inches="tight", facecolor="white")
    plt.close(fig)

    # 3. Top 15 Feature Importances
    top_feats = feature_importances[:15]
    fig, ax = plt.subplots(figsize=(9.8, 5.8), dpi=150)
    feat_names = [f["label"] for f in top_feats][::-1]
    feat_vals = [f["importance"] * 100 for f in top_feats][::-1]
    bars = ax.barh(feat_names, feat_vals, color=purple, height=0.65)
    ax.set_title("Top 15 Most Influential Features (Profile + 30-Question Assessment)", fontsize=12.5, fontweight="bold", color=navy, pad=12)
    ax.set_xlabel("Relative Feature Importance (%)", fontsize=10, color=muted)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    for bar in bars:
        width = bar.get_width()
        ax.text(width + 0.06, bar.get_y() + bar.get_height() / 2, f"{width:.2f}%", va="center", fontsize=8.5, color=navy)
    plt.tight_layout()
    fig.savefig(os.path.join(CHARTS_DIR, "feature_importance.png"), bbox_inches="tight", facecolor="white")
    plt.close(fig)

    # 4. Evaluation Metrics Overview
    fig, ax = plt.subplots(figsize=(7.5, 4.2), dpi=150)
    metric_names = ["Accuracy", "Precision\n(Weighted)", "Recall\n(Weighted)", "F1-Score\n(Weighted)", "5-Fold CV\nAccuracy"]
    metric_vals = [
        metrics["accuracy"] * 100,
        metrics["precision_weighted"] * 100,
        metrics["recall_weighted"] * 100,
        metrics["f1_weighted"] * 100,
        metrics["cv_accuracy_mean"] * 100,
    ]
    bars = ax.bar(metric_names, metric_vals, color=[navy, purple, "#4F46E5", "#7C3AED", "#334155"], width=0.55)
    ax.set_ylim(0, 108)
    ax.set_ylabel("Score (%)", fontsize=10, color=muted)
    ax.set_title("Random Forest Model Evaluation Metrics", fontsize=13, fontweight="bold", color=navy, pad=12)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    for bar in bars:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2, h + 1.8, f"{h:.1f}%", ha="center", fontsize=9.5, fontweight="bold", color=navy)
    plt.tight_layout()
    fig.savefig(os.path.join(CHARTS_DIR, "model_metrics.png"), bbox_inches="tight", facecolor="white")
    plt.close(fig)


def humanize_feature_name(raw_name: str) -> str:
    if raw_name.startswith("q_rating::"):
        key = raw_name[len("q_rating::"):]
        return QUESTION_LABELS.get(key, key)
    if raw_name.startswith("q_single::"):
        parts = raw_name.split("::", 2)
        if len(parts) == 3:
            q_label = QUESTION_LABELS.get(parts[1], parts[1]).split(".")[0]
            return f"{q_label}: {parts[2]}"
    if raw_name.startswith("q_multi::"):
        parts = raw_name.split("::", 2)
        if len(parts) == 3:
            q_label = QUESTION_LABELS.get(parts[1], parts[1]).split(".")[0]
            return f"{q_label}: {parts[2]}"

    prefix_map = {
        "tech::": "Tech Skill: ",
        "soft::": "Soft Skill: ",
        "interest::": "Interest: ",
        "subject::": "Subject: ",
        "work::": "Work Style: ",
        "dept::": "Department: ",
        "edu::": "Education: ",
    }
    for prefix, label in prefix_map.items():
        if raw_name.startswith(prefix):
            return label + raw_name[len(prefix):]
    pretty_map = {
        "programming_level_num": "Programming Knowledge Level",
        "num_technical_skills": "Total Technical Skills Count",
        "num_soft_skills": "Total Soft Skills Count",
        "num_interests": "Total Areas of Interest Count",
        "num_subjects": "Total Favourite Subjects Count",
    }
    return pretty_map.get(raw_name, raw_name)


def train_and_save_model(force_regenerate_dataset: bool = False) -> Dict[str, Any]:
    need_generate = force_regenerate_dataset or not os.path.exists(DATASET_PATH)
    if not need_generate:
        existing_cols = set(pd.read_csv(DATASET_PATH, nrows=1).columns)
        if not set(REQUIRED_DATASET_COLUMNS).issubset(existing_cols):
            need_generate = True

    if need_generate:
        print("Generating 30-question + core profile dataset.csv...")
        raw_df = generate_career_dataset()
        raw_df.to_csv(DATASET_PATH, index=False)
    else:
        raw_df = pd.read_csv(DATASET_PATH)

    print(f"Loaded raw dataset: {len(raw_df)} rows, {len(raw_df.columns)} columns.")

    cleaned_df, cleaning_report = clean_dataset(raw_df)
    print(
        f"Cleaned dataset: {cleaning_report['final_rows']} valid unique rows "
        f"(handled {cleaning_report['total_missing_cells_handled']} missing cells, "
        f"removed {cleaning_report['duplicates_removed']} duplicates)."
    )

    preprocessor = CareerFeaturePreprocessor()
    X = preprocessor.transform_dataframe(cleaned_df)
    y = cleaned_df["career"].values

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )

    rf_model = RandomForestClassifier(
        n_estimators=180,
        max_depth=16,
        min_samples_split=4,
        min_samples_leaf=2,
        max_features="sqrt",
        class_weight="balanced",
        random_state=42,
        n_jobs=-1,
    )
    rf_model.fit(X_train, y_train)

    y_pred = rf_model.predict(X_test)
    classes = list(rf_model.classes_)

    accuracy = float(accuracy_score(y_test, y_pred))
    precision_w = float(precision_score(y_test, y_pred, average="weighted", zero_division=0))
    recall_w = float(recall_score(y_test, y_pred, average="weighted", zero_division=0))
    f1_w = float(f1_score(y_test, y_pred, average="weighted", zero_division=0))
    precision_m = float(precision_score(y_test, y_pred, average="macro", zero_division=0))
    recall_m = float(recall_score(y_test, y_pred, average="macro", zero_division=0))
    f1_m = float(f1_score(y_test, y_pred, average="macro", zero_division=0))

    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    cv_scores = cross_val_score(rf_model, X, y, cv=cv, scoring="accuracy", n_jobs=-1)

    report_dict = classification_report(y_test, y_pred, output_dict=True, zero_division=0)
    per_class_metrics = []
    for cls in classes:
        cls_stats = report_dict.get(cls, {})
        per_class_metrics.append(
            {
                "career": cls,
                "precision": round(float(cls_stats.get("precision", 0.0)), 4),
                "recall": round(float(cls_stats.get("recall", 0.0)), 4),
                "f1_score": round(float(cls_stats.get("f1-score", 0.0)), 4),
                "support": int(cls_stats.get("support", 0)),
            }
        )

    cm = confusion_matrix(y_test, y_pred, labels=classes)

    importances_raw = rf_model.feature_importances_
    feature_importances = sorted(
        [
            {
                "feature": fname,
                "label": humanize_feature_name(fname),
                "importance": round(float(imp), 5),
            }
            for fname, imp in zip(preprocessor.feature_names_, importances_raw)
        ],
        key=lambda item: item["importance"],
        reverse=True,
    )

    metrics = {
        "algorithm": "RandomForestClassifier (Scikit-learn)",
        "n_estimators": rf_model.n_estimators,
        "max_depth": rf_model.max_depth,
        "feature_count": int(X.shape[1]),
        "question_count": 30,
        "train_samples": int(len(X_train)),
        "test_samples": int(len(X_test)),
        "accuracy": round(accuracy, 4),
        "precision_weighted": round(precision_w, 4),
        "recall_weighted": round(recall_w, 4),
        "f1_weighted": round(f1_w, 4),
        "precision_macro": round(precision_m, 4),
        "recall_macro": round(recall_m, 4),
        "f1_macro": round(f1_m, 4),
        "cv_accuracy_mean": round(float(cv_scores.mean()), 4),
        "cv_accuracy_std": round(float(cv_scores.std()), 4),
        "per_class": per_class_metrics,
    }

    career_counts = {cls: int((cleaned_df["career"] == cls).sum()) for cls in classes}
    dataset_summary = {
        "total_career_categories": len(classes),
        "career_distribution": career_counts,
        "cleaning_report": cleaning_report,
    }

    artifact_bundle = {
        "model": rf_model,
        "preprocessor": preprocessor,
        "classes": classes,
        "feature_names": preprocessor.feature_names_,
        "metrics": metrics,
        "dataset_summary": dataset_summary,
        "feature_importances": feature_importances[:25],
        "confusion_matrix": cm.tolist(),
    }
    joblib.dump(artifact_bundle, MODEL_PATH, compress=3)
    print(f"Saved trained Joblib model bundle to {MODEL_PATH}")

    generate_training_charts(cleaned_df, cm, classes, feature_importances, metrics)
    print(f"Saved Matplotlib/Seaborn evaluation charts to {CHARTS_DIR}")

    os.makedirs(os.path.dirname(WEB_ARTIFACT_PATH), exist_ok=True)
    serialized_trees = [serialize_decision_tree(est) for est in rf_model.estimators_[:60]]
    web_artifact = {
        "classes": classes,
        "feature_names": preprocessor.feature_names_,
        "metrics": metrics,
        "dataset_summary": dataset_summary,
        "feature_importances": feature_importances[:20],
        "confusion_matrix": cm.tolist(),
        "options": {
            "education_levels": EDUCATION_LEVELS,
            "degree_departments": DEGREE_DEPARTMENTS,
            "technical_skills": TECHNICAL_SKILLS,
            "programming_levels": PROGRAMMING_LEVELS,
            "soft_skills": SOFT_SKILLS,
            "areas_of_interest": AREAS_OF_INTEREST,
            "favourite_subjects": FAVOURITE_SUBJECTS,
            "preferred_work_types": PREFERRED_WORK_TYPES,
            "rating_question_keys": RATING_QUESTION_KEYS,
            "single_select_questions": SINGLE_SELECT_QUESTIONS,
            "multi_select_questions": MULTI_SELECT_QUESTIONS,
        },
        "career_profiles": CAREER_PROFILES,
        "fallback_forest_trees": serialized_trees,
    }
    with open(WEB_ARTIFACT_PATH, "w", encoding="utf-8") as f:
        json.dump(web_artifact, f)
    print(f"Exported web runtime artifact to {WEB_ARTIFACT_PATH}")

    print("\n--- MODEL EVALUATION SUMMARY (CORE FIELDS + 30 QUESTIONS) ---")
    print(f"Encoded Feature Count : {metrics['feature_count']}")
    print(f"Test Accuracy         : {metrics['accuracy'] * 100:.2f}%")
    print(f"Precision (Weighted)  : {metrics['precision_weighted'] * 100:.2f}%")
    print(f"Recall (Weighted)     : {metrics['recall_weighted'] * 100:.2f}%")
    print(f"F1-Score (Weighted)   : {metrics['f1_weighted'] * 100:.2f}%")
    print(f"5-Fold CV Accuracy    : {metrics['cv_accuracy_mean'] * 100:.2f}% (+/- {metrics['cv_accuracy_std'] * 100:.2f}%)")

    return metrics


if __name__ == "__main__":
    train_and_save_model()
