"""Audit final de phase 7 depuis les artefacts enregistrés, sans nouvel ajustement."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import nbformat
import numpy as np
import joblib

from cadre_evaluation_finale import ROOT, prepare, atomic_json
from evaluation_modelisation import metrics
from verifier_test_final import main as verify_test
import argparse


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--during-notebook', action='store_true')
    args = parser.parse_args()
    verify_test()
    output = ROOT / "data/modelisation/final"
    frame = prepare(allow_frozen=True, allow_evaluated=True)
    manifest = json.loads((output / "final_manifest.json").read_text())
    selection = json.loads((ROOT / "data/modelisation/selection_modele_final.json").read_text())
    threshold = json.loads((ROOT / "data/modelisation/seuil_final.json").read_text())
    results = json.loads((output / "test_results.json").read_text())
    predictions = json.loads((output / "test_predictions.json").read_text())["records"]
    assert frame["test_performance_calculated"] is True
    assert manifest["status"] == "frozen_and_fitted"
    assert manifest["adjustment_count"] == 1
    assert manifest["configuration_id"] == selection["selected_configuration_id"]
    assert manifest["run_id"] == selection["selected_run_id"]
    assert manifest["threshold"] == threshold["threshold"] == results["threshold"]
    assert manifest["test_performance_calculated"] is True
    assert manifest["test_evaluation_opened"] is True
    assert results["adaptation_after_test"] is False
    assert sha256(ROOT / manifest["artifact"]["path"]) == manifest["artifact"]["sha256"] == results["model_sha256"]
    assert len(predictions) == len({row["EmployeeID"] for row in predictions}) == 882
    assert np.isfinite(np.asarray([row["score"] for row in predictions], dtype=float)).all()
    recalculated = metrics(
        [row["target"] for row in predictions],
        [row["score"] for row in predictions],
        threshold=results["threshold"],
    )
    assert recalculated == results["metrics"]
    assert results["population"] == {"employees": 882, "groups": 294, "departures": 141, "stays": 741}
    assert (ROOT / "docs/interpretation-resultats-finaux.md").is_file()
    for figure in ("comparaison-developpement-test.png", "distribution-scores-test.png"):
        assert (ROOT / "docs/figures/phase-07" / figure).is_file()
    notebook = nbformat.read(ROOT / "notebooks/07_evaluation_finale.ipynb", as_version=4)
    assert len(notebook.cells) == 21
    code_cells = [cell for cell in notebook.cells if cell.cell_type == 'code']
    if not args.during_notebook:
        assert [cell.execution_count for cell in code_cells] == list(range(1, 8))
        assert all(cell.get('outputs') for cell in code_cells)
    assert all(
        not any(output.get("output_type") == "error" for output in cell.get("outputs", []))
        for cell in notebook.cells if cell.cell_type == "code"
    )
    audit = {
        "status": "phase_07_delivered",
        "tasks_completed": 7,
        "configuration_id": manifest["configuration_id"],
        "run_id": manifest["run_id"],
        "threshold": results["threshold"],
        "test_metrics": results["metrics"],
        "test_population": results["population"],
        "adjustment_count": manifest["adjustment_count"],
        "adaptation_after_test": results["adaptation_after_test"],
        "historical_freeze_proof": "incomplete: no immutable pre-test timestamp or code/environment snapshot",
        "checks": {"manifest": True, "artifact_hash": True, "coverage": True, "metric_recalculation": True, "notebook": not args.during_notebook, "figures": True},
    }
    atomic_json(ROOT / "data/modelisation/revue_phase07.json", audit)
    print(json.dumps(audit, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
