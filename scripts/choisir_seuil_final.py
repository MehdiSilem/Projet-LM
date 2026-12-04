"""Choisit le seuil final sur les prédictions hors pli du modèle retenu."""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.metrics import precision_recall_curve

from cadre_evaluation_finale import ROOT, atomic_json, prepare, require
from evaluation_modelisation import metrics

TOL = 1e-6


def candidates(scores: np.ndarray) -> list[float]:
    distinct = sorted({float(score) for score in scores})
    maximum = max(distinct)
    return [0.0, *[score for score in distinct if score != 0.0], float(np.nextafter(maximum, np.inf))]


def choose(rows: list[dict]) -> tuple[float, dict, list[dict]]:
    scores = np.asarray([row["score"] for row in rows], dtype=float)
    targets = [int(row["target"]) for row in rows]
    require(len(scores) == 3528, "Le candidat retenu ne fournit pas 3 528 prédictions")
    require(np.isfinite(scores).all() and np.all((scores >= 0) & (scores <= 1)), "Scores hors domaine")

    table = []
    for threshold in candidates(scores):
        result = metrics(targets, scores, threshold=threshold)
        table.append({"threshold": threshold, **result})
    maximum_f1 = max(row["f1"] for row in table)
    tied = [row for row in table if maximum_f1 - row["f1"] <= TOL]
    selected = min(tied, key=lambda row: (row["alerts"], -row["threshold"]))
    return float(selected["threshold"]), selected, table


def main() -> None:
    frame = prepare()
    require(frame["test_performance_calculated"] is False, "Le test est déjà évalué")
    require(frame["test_evaluation_opened"] is False, "Le test est déjà ouvert")

    selection = json.loads((ROOT / "data/modelisation/selection_modele_final.json").read_text())
    require(selection["threshold_selected"] is False, "Un seuil est déjà sélectionné")
    require(selection["test_performance_calculated"] is False, "Une performance test est déjà enregistrée")
    prediction_path = ROOT / selection["selected_path"] / "predictions.json"
    predictions = json.loads(prediction_path.read_text())
    require(len({row["EmployeeID"] for row in predictions}) == 3528, "Couverture de prédictions incorrecte")

    threshold, selected, table = choose(predictions)
    at_half = {"threshold": 0.5, **metrics(
        [int(row["target"]) for row in predictions],
        [float(row["score"]) for row in predictions],
        threshold=0.5,
    )}
    precision, recall, pr_thresholds = precision_recall_curve(
        [int(row["target"]) for row in predictions],
        [float(row["score"]) for row in predictions],
    )
    figure_dir = ROOT / "docs/figures/phase-07"
    figure_dir.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(8, 6), layout="constrained")
    ax.plot(recall, precision, color="#287889", linewidth=2, label="Précision-rappel")
    ax.scatter([selected["recall"]], [selected["precision"]], color="#c26037", s=70, zorder=3,
               label=f"Seuil retenu {threshold:.6g}")
    ax.scatter([at_half["recall"]], [at_half["precision"]], color="#555555", s=45, zorder=3,
               label="Seuil 0,5")
    ax.set(xlabel="Rappel", ylabel="Précision", title="Choix du seuil · développement hors pli")
    ax.set_xlim(0, 1.02); ax.set_ylim(0, 1.02); ax.grid(alpha=0.2); ax.legend()
    fig.savefig(figure_dir / "precision-rappel-seuil.png", dpi=160)
    plt.close(fig)

    result = {
        "status": "threshold_selected",
        "configuration_id": selection["selected_configuration_id"],
        "run_id": selection["selected_run_id"],
        "prediction_path": str(prediction_path.relative_to(ROOT)),
        "employees": len(predictions),
        "departures": sum(int(row["target"]) for row in predictions),
        "selection_rule": "maximiser F1, puis moins d'alertes, puis seuil le plus élevé",
        "f1_tolerance": TOL,
        "threshold": threshold,
        "metrics": selected,
        "comparison_threshold_0_5": at_half,
        "candidate_thresholds": table,
        "test_performance_calculated": False,
        "test_evaluation_opened": False,
        "next_task": "Figer les choix et ajuster un pipeline neuf sur tout le développement.",
    }
    atomic_json(ROOT / "data/modelisation/seuil_final.json", result)
    print(json.dumps({
        "threshold": threshold,
        "metrics": selected,
        "threshold_0_5": at_half,
        "candidate_count": len(table),
        "test_performance_calculated": False,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
