"""Vérifie la décision de modèle sans ouvrir les performances du test."""
import json
from pathlib import Path

from cadre_evaluation_finale import ROOT, prepare
from comparer_modeles import load_runs, rank


def main() -> None:
    selection = json.loads((ROOT / "data/modelisation/selection_modele_final.json").read_text())
    frozen = (ROOT / "data/modelisation/final/final_model.joblib").exists()
    evaluated = (ROOT / "data/modelisation/final/test_results.json").exists()
    frame = prepare(allow_frozen=frozen, allow_evaluated=evaluated)
    runs = load_runs()
    without = rank([r for r in runs if not r["configuration"]["with_hours"]])[0]
    technical = rank(runs)[0]
    assert selection["status"] == "selected"
    assert selection["hours_authorized"] is False
    assert selection["threshold_selected"] is False
    assert selection["test_performance_calculated"] is False
    assert selection["test_evaluation_opened"] is False
    assert selection["selected_configuration_id"] == without["configuration_id"]
    assert selection["technical_best_configuration_id"] == technical["configuration_id"]
    assert selection["selected_configuration"]["with_hours"] is False
    assert selection["selected_validation"] == without["summary"]
    assert selection["technical_best_validation"] == technical["summary"]
    assert frame["test_performance_calculated"] is evaluated
    assert (ROOT / "data/modelisation/final/test_results.json").exists() is evaluated
    if not frozen:
        assert not (ROOT / "data/modelisation/final/final_model.joblib").exists()
    print(f"Sélection conforme : modèle sans horaires retenu, test évalué={evaluated}.")


if __name__ == "__main__":
    main()
