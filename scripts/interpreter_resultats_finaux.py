"""Produit l'interprétation agrégée du développement et du test, sans réentraîner."""
from __future__ import annotations

import json
from pathlib import Path

import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from cadre_exploration import ROOT


def main() -> None:
    threshold = json.loads((ROOT / "data/modelisation/seuil_final.json").read_text())
    results = json.loads((ROOT / "data/modelisation/final/test_results.json").read_text())
    manifest = json.loads((ROOT / "data/modelisation/final/final_manifest.json").read_text())
    table = json.loads((ROOT / "data/processed/table_analyse.json").read_text())
    partition = json.loads((ROOT / "data/partitions/partition_developpement_test.json").read_text())
    test_ids = {row["EmployeeID"] for row in partition["records"] if row["partition"] == "test"}
    test_rows = [row for row in table["records"] if row["EmployeeID"] in test_ids]
    predictions = json.loads((ROOT / results["predictions_path"]).read_text())["records"]
    scores = np.asarray([row["score"] for row in predictions], dtype=float)
    targets = np.asarray([row["target"] for row in predictions])
    pipeline = joblib.load(ROOT / manifest["artifact"]["path"])
    diagnostics = pipeline.named_steps["preprocess"].diagnostics(test_rows)

    dev_metrics = threshold["metrics"]
    test_metrics = results["metrics"]
    dev_alert_rate = dev_metrics["alert_rate"]
    test_alert_rate = test_metrics["alert_rate"]
    dev_ap = dev_metrics["ap"]
    test_ap = test_metrics["ap"]
    figures = ROOT / "docs/figures/phase-07"
    figures.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.8), layout="constrained")
    labels = ["Développement\nhors pli", "Test réservé"]
    ap_values = [dev_ap, test_ap]
    f1_values = [dev_metrics["f1"], test_metrics["f1"]]
    x = np.arange(2)
    axes[0].bar(x, ap_values, color=["#8b9094", "#287889"])
    axes[0].set_title("AP · comparaison descriptive")
    axes[0].set_xticks(x, labels); axes[0].set_ylim(0, max(ap_values) * 1.25)
    axes[0].bar_label(axes[0].containers[0], fmt="%.3f")
    axes[1].bar(x, f1_values, color=["#8b9094", "#c26037"])
    axes[1].set_title("F1 au seuil gelé")
    axes[1].set_xticks(x, labels); axes[1].set_ylim(0, max(f1_values) * 1.25)
    axes[1].bar_label(axes[1].containers[0], fmt="%.3f")
    fig.savefig(figures / "comparaison-developpement-test.png", dpi=160)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 5), layout="constrained")
    ax.hist(scores[targets == 0], bins=25, alpha=.65, label="Maintien", color="#8b9094")
    ax.hist(scores[targets == 1], bins=25, alpha=.65, label="Départ", color="#c26037")
    ax.axvline(results["threshold"], color="#287889", linestyle="--", label=f'Seuil {results["threshold"]:.3f}')
    ax.set(xlabel="Score de risque", ylabel="Salariés", title="Distribution des scores · test réservé")
    ax.legend(); ax.grid(axis="y", alpha=.2)
    fig.savefig(figures / "distribution-scores-test.png", dpi=160)
    plt.close(fig)

    lines = [
        "# Interprétation des résultats finaux · Phase 7, tâche 6", "",
        "Analyse du 4 décembre 2026 à partir des registres figés. Aucun réentraînement, changement de seuil ou ajustement motivé par le test n’a été réalisé.", "",
        "## Comparaison agrégée", "",
        "| Indicateur | Développement hors pli | Test réservé | Lecture prudente |",
        "|---|---:|---:|---|",
        f"| AP | {dev_ap:.6f} | {test_ap:.6f} | Le classement est meilleur sur cette partition test ; ce n’est pas une preuve de généralisation future. |",
        f"| Précision | {dev_metrics['precision']:.6f} | {test_metrics['precision']:.6f} | La proportion d’alertes correspondant à un départ augmente sur le test. |",
        f"| Rappel | {dev_metrics['recall']:.6f} | {test_metrics['recall']:.6f} | Le test détecte 57 départs sur 141, mais en manque 84. |",
        f"| F1 | {dev_metrics['f1']:.6f} | {test_metrics['f1']:.6f} | Comparaison descriptive au seuil choisi sur le développement. |",
        f"| Taux d’alertes | {dev_alert_rate:.6f} | {test_alert_rate:.6f} | 14,0 % du test reçoit une alerte, contre 14,9 % du développement hors pli. |",
        "",
        "![Comparaison développement/test](figures/phase-07/comparaison-developpement-test.png)", "",
        "## Lecture des erreurs sur le test", "",
        f"La matrice est `[[{test_metrics['confusion_matrix'][0][0]}, {test_metrics['confusion_matrix'][0][1]}], [{test_metrics['confusion_matrix'][1][0]}, {test_metrics['confusion_matrix'][1][1]}]]`. Le pipeline produit **{test_metrics['alerts']} alertes**, dont **{test_metrics['confusion_matrix'][1][1]} départs détectés** et **{test_metrics['confusion_matrix'][0][1]} fausses alertes**. Il manque **{test_metrics['confusion_matrix'][1][0]} départs**. La référence constante manque les 141 départs et ne déclenche aucune alerte.", "",
        "La charge d’intervention potentielle est donc de 123 dossiers à examiner dans cette cohorte, sous réserve d’une validation humaine. Le jeu de données ne fournit ni coût d’un départ manqué, ni coût d’une fausse alerte, ni capacité RH ; aucune économie ou bénéfice ne peut être chiffré.", "",
        "![Distribution des scores](figures/phase-07/distribution-scores-test.png)", "",
        "## Diagnostics de transfert", "",
        f"Le prétraitement n’a observé aucune modalité catégorielle inconnue sur le test : `{json.dumps(diagnostics['unknown_counts'], ensure_ascii=False)}`. Aucun champ appris n’était entièrement vide. Ce contrôle indique une compatibilité de vocabulaire, pas une absence de dérive statistique.", "",
        "Le modèle est une forêt aléatoire et ses scores n’ont pas été calibrés. Un score de 0,4 n’est donc pas une probabilité interprétable comme un risque individuel de 40 %. Le seuil 0,217258 a été réglé sur le développement et peut ne pas être optimal dans une nouvelle cohorte ; il reste toutefois inchangé pour préserver l’indépendance du test.", "",
        "## Limites et recommandations", "",
        "- Les salariés sont regroupés par profils répétés et la cohorte est synthétique ; la portée externe et l’incertitude ne se déduisent pas de cette seule partition.",
        "- Le test est une évaluation indépendante de la sélection, mais il n’est pas une validation prospective. Une future cohorte temporelle ou externe serait nécessaire.",
        "- Les variables et le seuil ne doivent pas être retouchés à partir de ces résultats. Une modification nécessiterait une nouvelle évaluation indépendante.",
        "- Les alertes ne doivent pas être utilisées pour sanctionner ou automatiser une décision RH. Elles peuvent seulement soutenir une revue humaine, avec transparence, droit de contestation et analyse des biais à compléter.",
        "- L’usage des horaires reste exclu de la décision actuelle faute d’arbitrage éthique documenté ; le gain technique observé précédemment ne suffit pas à autoriser cette variable.",
        "", "## Reproduction", "", "```sh", ".venv/bin/python scripts/interpreter_resultats_finaux.py", ".venv/bin/python scripts/verifier_test_final.py", "```", "",
        "La tâche 7 vérifiera la cohérence finale des artefacts, des empreintes, de la chronologie et de la restitution."
    ]
    (ROOT / "docs/interpretation-resultats-finaux.md").write_text("\n".join(lines) + "\n")
    print(json.dumps({"status": "interpreted", "diagnostics": diagnostics, "development_ap": dev_ap, "test_ap": test_ap, "test_f1": test_metrics["f1"]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
