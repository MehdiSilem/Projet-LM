"""Fige les choix et ajuste le pipeline final sur tout le développement."""
from __future__ import annotations

import hashlib
import json
import os
import tempfile
from pathlib import Path

import joblib
import numpy as np

from cadre_evaluation_finale import ROOT, atomic_json, prepare, require
from cadre_exploration import load_development
from evaluer_foret import factory


def atomic_joblib(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, suffix=".joblib", delete=False) as handle:
            temporary = Path(handle.name)
        joblib.dump(value, temporary)
        os.replace(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def digest_scores(scores: np.ndarray) -> str:
    return hashlib.sha256(np.asarray(scores, dtype="<f8").tobytes()).hexdigest()


def main() -> None:
    frame = prepare()
    require(frame["test_performance_calculated"] is False, "Le test est déjà évalué")
    require(frame["test_evaluation_opened"] is False, "Le test est déjà ouvert")
    selection = json.loads((ROOT / "data/modelisation/selection_modele_final.json").read_text())
    threshold = json.loads((ROOT / "data/modelisation/seuil_final.json").read_text())
    require(threshold["status"] == "threshold_selected", "Le seuil n'est pas figé")
    require(threshold["configuration_id"] == selection["selected_configuration_id"], "Configuration discordante")
    require(threshold["threshold"] == 0.2172581130267488, "Seuil inattendu")

    rows, groups, folds, schema, checks = load_development(ROOT)
    config = selection["selected_configuration"]
    pipeline = factory(config)
    targets = np.asarray([int(row["Attrition"] == "Yes") for row in rows])
    pipeline.fit(rows, targets)
    scores = np.asarray(pipeline.predict_proba(rows)[:, 1], dtype=float)
    require(scores.shape == (3528,), "Nombre de scores final incorrect")
    require(np.isfinite(scores).all() and np.all((scores >= 0) & (scores <= 1)), "Scores finaux invalides")

    output_dir = ROOT / "data/modelisation/final"
    model_path = output_dir / "final_model.joblib"
    manifest_path = output_dir / "final_manifest.json"
    atomic_joblib(model_path, pipeline)
    manifest = {
        "status": "frozen_and_fitted",
        "adjustment_count": 1,
        "configuration_id": selection["selected_configuration_id"],
        "run_id": selection["selected_run_id"],
        "configuration": config,
        "features": {
            "variant": "sans_horaires",
            "numeric": ["DistanceFromHome", "MonthlyIncome", "NumCompaniesWorked", "PercentSalaryHike", "TotalWorkingYears", "TrainingTimesLastYear", "YearsAtCompany", "YearsSinceLastPromotion", "YearsWithCurrManager"],
            "categorical": ["Department", "EducationField", "JobRole", "BusinessTravel", "Education", "JobLevel", "StockOptionLevel", "JobInvolvement", "PerformanceRating", "EnvironmentSatisfaction", "JobSatisfaction", "WorkLifeBalance"],
            "excluded": ["EmployeeID", "Attrition", "Age", "Gender", "MaritalStatus", "EmployeeCount", "Over18", "StandardHours", "AmplitudeMoyenneHeures"],
        },
        "threshold": threshold["threshold"],
        "data": {"employees": len(rows), "groups": len(set(groups.values())), "departures": int(targets.sum()), "checks": checks},
        "training": {"source": "development_only", "test_used": False, "seed": config["random_state"], "n_jobs": config["n_jobs"]},
        "artifact": {"path": str(model_path.relative_to(ROOT)), "sha256": hashlib.sha256(model_path.read_bytes()).hexdigest()},
        "development_control": {"scores_sha256": digest_scores(scores), "scores_count": len(scores), "positive_predictions": int(np.sum(scores >= threshold["threshold"]))},
        "test_performance_calculated": False,
        "test_evaluation_opened": False,
        "next_task": "Évaluer le pipeline figé sur le test réservé.",
    }
    atomic_json(manifest_path, manifest)
    print(json.dumps(manifest, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
