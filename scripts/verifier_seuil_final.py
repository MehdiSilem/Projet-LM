"""Vérifie le choix du seuil sans consulter le test réservé."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from cadre_evaluation_finale import ROOT, prepare
from evaluation_modelisation import metrics

TOL = 1e-6


def independently_choose(rows):
    scores = np.asarray([row["score"] for row in rows], dtype=float)
    targets = [int(row["target"]) for row in rows]
    values = sorted({float(score) for score in scores})
    threshold_values = [0.0, *[value for value in values if value != 0.0], float(np.nextafter(max(values), np.inf))]
    table = [{"threshold": value, **metrics(targets, scores, threshold=value)} for value in threshold_values]
    best_f1 = max(row["f1"] for row in table)
    tied = [row for row in table if best_f1 - row["f1"] <= TOL]
    selected = min(tied, key=lambda row: (row["alerts"], -row["threshold"]))
    return selected, table


def main() -> None:
    result = json.loads((ROOT / "data/modelisation/seuil_final.json").read_text())
    selection = json.loads((ROOT / "data/modelisation/selection_modele_final.json").read_text())
    frozen = (ROOT / "data/modelisation/final/final_model.joblib").exists()
    evaluated = (ROOT / "data/modelisation/final/test_results.json").exists()
    frame = prepare(allow_frozen=frozen, allow_evaluated=evaluated)
    predictions = json.loads((ROOT / result["prediction_path"]).read_text())
    selected, table = independently_choose(predictions)
    at_half = {"threshold": 0.5, **metrics(
        [int(row["target"]) for row in predictions],
        [float(row["score"]) for row in predictions],
        threshold=0.5,
    )}
    assert result["status"] == "threshold_selected"
    assert result["configuration_id"] == selection["selected_configuration_id"]
    assert result["run_id"] == selection["selected_run_id"]
    assert result["threshold"] == selected["threshold"]
    assert result["metrics"] == selected
    assert result["comparison_threshold_0_5"] == at_half
    assert result["test_performance_calculated"] is False
    assert result["test_evaluation_opened"] is False
    assert frame["test_performance_calculated"] is evaluated
    assert (ROOT / "data/modelisation/final/test_results.json").exists() is evaluated
    if not frozen:
        assert not (ROOT / "data/modelisation/final/final_model.joblib").exists()
    print(f"Seuil conforme : choix hors pli vérifié, test évalué={evaluated}.")


if __name__ == "__main__":
    main()
