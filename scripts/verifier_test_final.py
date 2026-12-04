"""Vérifie les résultats de la première évaluation du test réservé."""
from __future__ import annotations

import hashlib
import json

import numpy as np

from cadre_exploration import ROOT, load_development
from evaluation_modelisation import metrics


def main() -> None:
    output = ROOT / "data/modelisation/final"
    manifest = json.loads((output / "final_manifest.json").read_text())
    results = json.loads((output / "test_results.json").read_text())
    predictions_payload = json.loads((output / "test_predictions.json").read_text())
    records = predictions_payload["records"]
    load_development()  # Vérifie les empreintes des données et des partitions.
    partition_path = ROOT / results['partition_path']
    assert hashlib.sha256(partition_path.read_bytes()).hexdigest() == results['partition_sha256']
    assignments = {r['EmployeeID']: r for r in json.loads(partition_path.read_text())['records'] if r['partition'] == 'test'}
    sources = {r['EmployeeID']: r for r in json.loads((ROOT / 'data/processed/table_analyse.json').read_text())['records']}
    assert {r['EmployeeID'] for r in records} == set(assignments)
    assert len({r['group_id'] for r in records}) == 294
    assert results['threshold'] == manifest['threshold']
    for row in records:
        identifier = row['EmployeeID']
        assert row['group_id'] == assignments[identifier]['group_id']
        assert row['target'] == int(sources[identifier]['Attrition'] == 'Yes')
        assert row['predicted'] == (row['score'] >= results['threshold'])
    assert manifest["test_performance_calculated"] is True
    assert manifest["test_evaluation_opened"] is True
    assert results["status"] == "first_test_evaluation"
    assert results["adaptation_after_test"] is False
    assert results["population"] == {"employees": 882, "groups": 294, "departures": 141, "stays": 741}
    assert len(records) == len({row["EmployeeID"] for row in records}) == 882
    targets = np.asarray([row["target"] for row in records])
    scores = np.asarray([row["score"] for row in records], dtype=float)
    recalculated = metrics(targets, scores, threshold=results["threshold"])
    assert recalculated == results["metrics"]
    baseline = metrics(targets, np.zeros(len(records)), threshold=results["threshold"])
    assert baseline == results["constant_reference"]
    assert hashlib.sha256((output / "test_results.json").read_bytes()).hexdigest() == manifest["test_results"]["sha256"]
    assert hashlib.sha256((output / "test_predictions.json").read_bytes()).hexdigest() == manifest["test_results"]["predictions_sha256"]
    assert not results["adaptation_after_test"]
    print("Test final conforme : 882 prédictions, métriques recalculées, référence comparée et résultat figé.")


if __name__ == "__main__":
    main()
