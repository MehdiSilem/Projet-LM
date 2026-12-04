"""Prépare la phase 7 sans calculer de performance sur le test réservé."""
from __future__ import annotations

import hashlib
import json
import os
import tempfile
from pathlib import Path

from cadre_exploration import ROOT, load_development
from comparer_modeles import load_runs, consolidate


def atomic_json(path: Path, payload: dict) -> None:
    """Écrit un JSON dans le même dossier puis remplace la destination."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=path.parent, delete=False
        ) as handle:
            temporary = Path(handle.name)
            json.dump(payload, handle, ensure_ascii=False, indent=2, allow_nan=False)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def prepare(root: Path = ROOT, allow_frozen: bool = False, allow_evaluated: bool = False) -> dict:
    rows, groups, folds, schema, checks = load_development(root)
    runs = load_runs()
    require(len(runs) == 28, "Les 28 configurations de phase 6 ne sont pas présentes")
    require(all(run["status"] == "complete" for run in runs), "Un essai de phase 6 est incomplet")
    require(all(run["purpose"] == "initial" for run in runs), "Un registre non initial est utilisé pour la sélection")
    require(all(len(run["folds"]) == 5 for run in runs), "Un registre ne contient pas cinq plis")

    development_ids = {row["EmployeeID"] for row in rows}
    prediction_ids = set()
    for run in runs:
        prediction_path = root / run["path"] / "predictions.json"
        require(prediction_path.is_file(), f"Prédictions absentes — {prediction_path}")
        predictions = json.loads(prediction_path.read_text())
        ids = [row["EmployeeID"] for row in predictions]
        require(len(ids) == len(set(ids)) == len(development_ids), "Couverture hors pli incorrecte")
        require(set(ids) == development_ids, "Une prédiction ne correspond pas au développement")
        prediction_ids.update(ids)
    require(prediction_ids == development_ids, "Population de prédiction incohérente")

    comparison = json.loads((root / "data/modelisation/comparaison.json").read_text())
    require(comparison["complete"] == 28 and comparison["incomplete"] == 0, "Comparaison incomplète")
    require(len(comparison["ranking"]) == len(set(comparison["ranking"])) == 28, "Classement incomplet")
    require(set(comparison["ranking"]) == {run["configuration_id"] for run in runs}, "Classement discordant")
    consolidated = consolidate(runs)
    require(consolidated["ranking"] == comparison["ranking"], "Classement non reproductible")
    require(consolidated["winners"] == comparison["winners"], "Candidats non reproductibles")

    # La sélection technique sans horaires est la référence prévue par le protocole.
    no_hours = [
        run for run in runs
        if run["configuration"]["family"] == "forest"
        and not run["configuration"]["with_hours"]
    ]
    no_hours = sorted(no_hours, key=lambda run: comparison["ranking"].index(run["configuration_id"]))
    require(no_hours, "Candidat sans horaires absent")
    candidate = no_hours[0]
    require(candidate["summary"]["ap_mean"] > 0.16156509195816807, "Candidat sous la référence constante")

    reserved_manifest = root / "data/partitions/partition_developpement_test.json"
    partition = json.loads(reserved_manifest.read_text())
    test_ids = {row["EmployeeID"] for row in partition["records"] if row["partition"] == "test"}
    require(len(test_ids) == 882 and not test_ids & development_ids, "Réserve test ou développement incohérente")

    output_dir = root / "data/modelisation/final"
    test_evaluated = (output_dir / "test_results.json").exists()
    if allow_evaluated:
        require(test_evaluated, "Les résultats test attendus sont absents")
        require((output_dir / "final_manifest.json").exists(), "Le manifeste final est absent")
    else:
        require(not test_evaluated, "Une performance test existe déjà avant le lancement")
    if allow_frozen:
        require((output_dir / "final_model.joblib").exists(), "L'artefact final attendu est absent")
        require((output_dir / "final_manifest.json").exists(), "Le manifeste final attendu est absent")
    else:
        require(not (output_dir / "final_model.joblib").exists(), "Un artefact final existe déjà avant le gel")

    return {
        "status": "prepared",
        "test_performance_calculated": test_evaluated,
        "test_evaluation_opened": test_evaluated,
        "development": checks,
        "reserved_test": {"employees": len(test_ids), "performance_read": test_evaluated},
        "phase6": {
            "configurations": len(runs),
            "complete": comparison["complete"],
            "ranking_sha256": hashlib.sha256(json.dumps(comparison["ranking"]).encode()).hexdigest(),
            "candidate_configuration_id": candidate["configuration_id"],
            "candidate_run_id": candidate["run_id"],
            "candidate_path": candidate["path"],
            "candidate_ap_mean": candidate["summary"]["ap_mean"],
        },
        "references": {
            "table": sha256(root / "data/processed/table_analyse.json"),
            "groups": sha256(root / "data/partitions/groupes_profils.json"),
            "partition": sha256(reserved_manifest),
            "folds": sha256(root / "data/partitions/plis_validation.json"),
            "comparison": sha256(root / "data/modelisation/comparaison.json"),
        },
        "security": {
            "atomic_json_writer": True,
            "final_output_directory": str(output_dir.relative_to(root)),
            "test_ids_loaded_only_for_membership_check": True,
            "development_predictions_checked": True,
        },
        "next_task": "Sélectionner le modèle admissible et documenter la décision sur les horaires.",
    }


def main() -> None:
    result = prepare()
    atomic_json(ROOT / "data/modelisation/cadre_evaluation_finale.json", result)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
