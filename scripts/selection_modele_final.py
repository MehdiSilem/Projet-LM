"""Sélectionne le modèle admissible avant le choix du seuil et le test."""
from __future__ import annotations

import json
from pathlib import Path

from cadre_evaluation_finale import ROOT, atomic_json, prepare, require
from comparer_modeles import load_runs, rank


def main() -> None:
    frame = prepare()
    require(frame["test_performance_calculated"] is False, "Une performance test existe déjà")
    require(frame["test_evaluation_opened"] is False, "Le test a déjà été ouvert")

    runs = load_runs()
    ranked = rank(runs)
    best_all = ranked[0]
    best_without = rank([r for r in runs if not r["configuration"]["with_hours"]])[0]
    best_with = rank([r for r in runs if r["configuration"]["with_hours"]])[0]

    # Le protocole exige un arbitrage éthique explicite pour utiliser les horaires.
    # Aucun arbitrage autorisant cet usage n'est présent dans les décisions livrées.
    decision = {
        "status": "selected",
        "decision_basis": "protocole_phase_4_et_arbitrage_horaires_absent",
        "hours_authorized": False,
        "hours_decision": "inadmissible_sans_arbitrage_ethique_documente",
        "selected_configuration_id": best_without["configuration_id"],
        "selected_run_id": best_without["run_id"],
        "selected_path": best_without["path"],
        "selected_configuration": best_without["configuration"],
        "selected_validation": best_without["summary"],
        "technical_best_configuration_id": best_all["configuration_id"],
        "technical_best_run_id": best_all["run_id"],
        "technical_best_validation": best_all["summary"],
        "best_without_hours": {
            "configuration_id": best_without["configuration_id"],
            "run_id": best_without["run_id"],
            "ap_mean": best_without["summary"]["ap_mean"],
            "ap_oof": best_without["summary"]["oof"]["ap"],
        },
        "best_with_hours": {
            "configuration_id": best_with["configuration_id"],
            "run_id": best_with["run_id"],
            "ap_mean": best_with["summary"]["ap_mean"],
            "ap_oof": best_with["summary"]["oof"]["ap"],
        },
        "ap_gain_with_hours_over_without": best_with["summary"]["ap_mean"] - best_without["summary"]["ap_mean"],
        "test_performance_calculated": False,
        "test_evaluation_opened": False,
        "threshold_selected": False,
        "next_task": "Choisir le seuil avec les prédictions hors pli du modèle sélectionné.",
    }
    atomic_json(ROOT / "data/modelisation/selection_modele_final.json", decision)
    print(json.dumps(decision, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
