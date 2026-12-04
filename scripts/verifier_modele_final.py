"""Vérifie le manifeste et le rechargement du pipeline final."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import joblib
import numpy as np

from cadre_exploration import ROOT, load_development


def digest_scores(scores: np.ndarray) -> str:
    return hashlib.sha256(np.asarray(scores, dtype="<f8").tobytes()).hexdigest()


def main() -> None:
    output = ROOT / "data/modelisation/final"
    manifest = json.loads((output / "final_manifest.json").read_text())
    evaluated = (output / "test_results.json").exists()
    model_path = output / "final_model.joblib"
    rows, groups, folds, schema, checks = load_development(ROOT)
    assert manifest["status"] == "frozen_and_fitted"
    assert manifest["adjustment_count"] == 1
    assert manifest["training"]["test_used"] is False
    assert manifest["test_performance_calculated"] is evaluated
    assert manifest["test_evaluation_opened"] is evaluated
    assert manifest["data"]["employees"] == len(rows) == 3528
    assert manifest["data"]["groups"] == len(set(groups.values())) == 1176
    assert manifest["data"]["departures"] == 570
    assert hashlib.sha256(model_path.read_bytes()).hexdigest() == manifest["artifact"]["sha256"]
    pipeline = joblib.load(model_path)
    targets = np.asarray([int(row["Attrition"] == "Yes") for row in rows])
    scores = np.asarray(pipeline.predict_proba(rows)[:, 1], dtype=float)
    assert scores.shape == (3528,)
    assert np.isfinite(scores).all() and np.all((scores >= 0) & (scores <= 1))
    assert digest_scores(scores) == manifest["development_control"]["scores_sha256"]
    assert (output / "test_results.json").exists() is evaluated
    print(f"Pipeline final conforme : manifeste, artefact et scores rechargés identiques ; test évalué={evaluated}.")


if __name__ == "__main__":
    main()
