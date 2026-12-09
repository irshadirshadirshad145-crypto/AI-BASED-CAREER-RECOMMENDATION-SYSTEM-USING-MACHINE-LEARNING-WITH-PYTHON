"""
Inference CLI bridge for invoking the trained Joblib Random Forest model (model.pkl)
safely via JSON on stdin/stdout, plus rendering live Matplotlib/Seaborn prediction charts.
"""

from __future__ import annotations

import base64
import io
import json
import os
import sys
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

from career_data import CAREER_PROFILES
from preprocessing import (
    build_career_explanation,
    parse_multilabel_field,
    validate_student_input,
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model.pkl")


def render_probability_chart_base64(all_predictions: List[Dict[str, Any]]) -> str:
    """Render a crisp Matplotlib horizontal bar chart of Random Forest probabilities as PNG base64."""
    careers = [p["career"] for p in all_predictions][::-1]
    probs = [p["confidence"] for p in all_predictions][::-1]
    top_3 = {p["career"] for p in all_predictions[:3]}
    colors = ["#6D28D9" if c == all_predictions[0]["career"] else ("#8B5CF6" if c in top_3 else "#CBD5E1") for c in careers]

    fig, ax = plt.subplots(figsize=(7.6, 4.4), dpi=140)
    bars = ax.barh(careers, probs, color=colors, height=0.62)
    ax.set_xlim(0, max(probs) + 14)
    ax.set_xlabel("Random Forest Prediction Confidence (%)", fontsize=9.5, color="#475569")
    ax.set_title("Career Suitability Probabilities (Trained Random Forest)", fontsize=11.5, fontweight="bold", color="#0F172A", pad=10)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#CBD5E1")
    ax.spines["bottom"].set_color("#CBD5E1")
    ax.tick_params(colors="#1E293B", labelsize=9)
    ax.grid(axis="x", linestyle="--", alpha=0.45, color="#CBD5E1")
    ax.set_axisbelow(True)

    for bar in bars:
        w = bar.get_width()
        ax.text(w + 0.9, bar.get_y() + bar.get_height() / 2, f"{w:.1f}%", va="center", fontsize=8.5, fontweight="semibold", color="#0F172A")

    plt.tight_layout()
    buf = io.BytesIO()
    fig.savefig(buf, format="png", bbox_inches="tight", facecolor="white")
    plt.close(fig)
    buf.seek(0)
    return base64.b64encode(buf.read()).decode("ascii")


def predict_career(student_data: Dict[str, Any], include_chart: bool = True) -> Dict[str, Any]:
    """Validate input, load Joblib model.pkl, compute real Random Forest predictions, and explain top 3."""
    is_valid, errors = validate_student_input(student_data)
    if not is_valid:
        return {"ok": False, "errors": errors}

    if not os.path.exists(MODEL_PATH):
        return {
            "ok": False,
            "errors": [
                "Trained model file (model.pkl) was not found. Please run `python train_model.py` first."
            ],
        }

    bundle = joblib.load(MODEL_PATH)
    model = bundle["model"]
    preprocessor = bundle["preprocessor"]
    classes = list(bundle["classes"])

    vector = preprocessor.transform_record(student_data)
    feature_df = pd.DataFrame([vector], columns=preprocessor.feature_names_)

    probabilities = model.predict_proba(feature_df)[0]
    ranked_indices = np.argsort(probabilities)[::-1]

    all_predictions = []
    for idx in ranked_indices:
        career_name = str(classes[int(idx)])
        prob_pct = round(float(probabilities[int(idx)]) * 100.0, 2)
        all_predictions.append({"career": career_name, "confidence": prob_pct})

    top_recommendations = []
    for rank, item in enumerate(all_predictions[:3], start=1):
        career_name = item["career"]
        explanation = build_career_explanation(career_name, student_data, CAREER_PROFILES)
        profile = CAREER_PROFILES.get(career_name, {})
        top_recommendations.append(
            {
                "rank": rank,
                "career": career_name,
                "confidence": item["confidence"],
                "tagline": profile.get("short_tagline", ""),
                "explanation": explanation,
            }
        )

    tech_list = parse_multilabel_field(student_data.get("technical_skills", []))
    soft_list = parse_multilabel_field(student_data.get("soft_skills", []))
    interest_list = parse_multilabel_field(student_data.get("areas_of_interest", []))
    subject_list = parse_multilabel_field(student_data.get("favourite_subjects", []))

    advisory = None
    if len(tech_list) == 0:
        advisory = (
            "You did not select any technical skills yet. Recommendations are weighted toward your "
            "interests, subjects, soft skills, and work preferences, with beginner-friendly upskilling guidance."
        )

    result: Dict[str, Any] = {
        "ok": True,
        "engine": "Python Scikit-learn RandomForestClassifier (model.pkl · 216 features)",
        "student_summary": {
            "student_name": str(student_data.get("student_name", "")).strip(),
            "education_qualification": str(student_data.get("education_qualification", "")).strip(),
            "degree_department": str(student_data.get("degree_department", "")).strip(),
            "programming_knowledge": str(student_data.get("programming_knowledge", "")).strip(),
            "preferred_work_type": str(student_data.get("preferred_work_type", "")).strip(),
            "technical_skills": tech_list,
            "soft_skills": soft_list,
            "areas_of_interest": interest_list,
            "favourite_subjects": subject_list,
            "questions_answered": 30,
        },
        "top_recommendations": top_recommendations,
        "all_predictions": all_predictions,
        "advisory": advisory,
    }

    if include_chart:
        try:
            result["probability_chart_png"] = render_probability_chart_base64(all_predictions)
        except Exception:
            result["probability_chart_png"] = None

    return result


def main() -> None:
    try:
        raw = sys.stdin.read()
        payload = json.loads(raw) if raw.strip() else {}
    except json.JSONDecodeError:
        print(json.dumps({"ok": False, "errors": ["Malformed JSON input payload."]}))
        return

    include_chart = bool(payload.pop("_include_chart", True)) if isinstance(payload, dict) else True
    output = predict_career(payload, include_chart=include_chart)
    print(json.dumps(output))


if __name__ == "__main__":
    main()
