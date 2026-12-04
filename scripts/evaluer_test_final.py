"""Évalue une seule fois le pipeline gelé sur le test réservé."""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone

import joblib
import numpy as np

from cadre_evaluation_finale import ROOT, atomic_json, prepare, require
from evaluation_modelisation import metrics


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    frame = prepare(allow_frozen=True)
    require(frame["test_performance_calculated"] is False, "Une performance test existe déjà")
    require(frame["test_evaluation_opened"] is False, "Le test est déjà ouvert")

    output_dir = ROOT / "data/modelisation/final"
    manifest_path = output_dir / "final_manifest.json"
    manifest = json.loads(manifest_path.read_text())
    model_path = ROOT / manifest["artifact"]["path"]
    require(sha256(model_path) == manifest["artifact"]["sha256"], "Empreinte du modèle discordante")
    pipeline = joblib.load(model_path)

    table = json.loads((ROOT / "data/processed/table_analyse.json").read_text())
    partition_path = ROOT / "data/partitions/partition_developpement_test.json"
    partition = json.loads(partition_path.read_text())
    assignments = {row["EmployeeID"]: row for row in partition["records"]}
    test_ids = {employee_id for employee_id, row in assignments.items() if row["partition"] == "test"}
    development_ids = {employee_id for employee_id, row in assignments.items() if row["partition"] == "development"}
    require(len(test_ids) == 882 and len(development_ids) == 3528 and not test_ids & development_ids, "Partition test invalide")
    test_rows = [row for row in table["records"] if row["EmployeeID"] in test_ids]
    require(len(test_rows) == 882 and {row["EmployeeID"] for row in test_rows} == test_ids, "Population test incorrecte")

    targets = np.asarray([int(row["Attrition"] == "Yes") for row in test_rows])
    scores = np.asarray(pipeline.predict_proba(test_rows)[:, 1], dtype=float)
    threshold = float(manifest["threshold"])
    require(scores.shape == (882,), "Nombre de scores test incorrect")
    require(np.isfinite(scores).all() and np.all((scores >= 0) & (scores <= 1)), "Scores test invalides")
    final_metrics = metrics(targets, scores, threshold=threshold)
    baseline_metrics = metrics(targets, np.zeros(len(test_rows)), threshold=threshold)
    prediction_rows = [
        {"EmployeeID": row["EmployeeID"], "group_id": assignments[row["EmployeeID"]]["group_id"],
         "target": int(target), "score": float(score), "predicted": bool(score >= threshold)}
        for row, target, score in zip(test_rows, targets, scores)
    ]
    require(len({row["EmployeeID"] for row in prediction_rows}) == 882, "Prédictions test dupliquées")

    predictions_path = output_dir / "test_predictions.json"
    results_path = output_dir / "test_results.json"
    atomic_json(predictions_path, {"status": "first_test_evaluation", "records": prediction_rows})
    results = {
        "status": "first_test_evaluation",
        "evaluated_at_utc": datetime.now(timezone.utc).isoformat(),
        "evaluation_order": "after_model_and_threshold_freeze",
        "configuration_id": manifest["configuration_id"],
        "run_id": manifest["run_id"],
        "model_path": manifest["artifact"]["path"],
        "model_sha256": manifest["artifact"]["sha256"],
        "partition_path": str(partition_path.relative_to(ROOT)),
        "partition_sha256": sha256(partition_path),
        "threshold": threshold,
        "population": {"employees": 882, "groups": len({row["group_id"] for row in assignments.values() if row["partition"] == "test"}), "departures": int(targets.sum()), "stays": int(len(targets) - targets.sum())},
        "metrics": final_metrics,
        "constant_reference": baseline_metrics,
        "predictions_path": str(predictions_path.relative_to(ROOT)),
        "test_performance_calculated": True,
        "test_evaluation_opened": True,
        "adaptation_after_test": False,
        "next_task": "Interpréter les résultats finaux et leurs limites sans modifier le modèle.",
    }
    atomic_json(results_path, results)
    manifest["test_performance_calculated"] = True
    manifest["test_evaluation_opened"] = True
    manifest["test_results"] = {"path": str(results_path.relative_to(ROOT)), "sha256": sha256(results_path), "predictions_sha256": sha256(predictions_path)}
    manifest["next_task"] = "Interpréter les résultats finaux et leurs limites sans modifier le modèle."
    atomic_json(manifest_path, manifest)
    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
