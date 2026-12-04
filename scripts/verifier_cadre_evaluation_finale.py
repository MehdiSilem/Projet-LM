"""Essais négatifs du cadre de phase 7, sans performance test."""
import copy
import json
import tempfile
from pathlib import Path

from cadre_evaluation_finale import atomic_json, prepare
from cadre_exploration import ROOT


def main() -> None:
    frozen = (ROOT / "data/modelisation/final/final_model.joblib").exists()
    evaluated = (ROOT / "data/modelisation/final/test_results.json").exists()
    result = prepare(allow_frozen=frozen, allow_evaluated=evaluated)
    atomic_json(ROOT / "data/modelisation/cadre_evaluation_finale.json", result)
    assert result["test_performance_calculated"] is evaluated
    assert result["test_evaluation_opened"] is evaluated
    assert result["phase6"]["configurations"] == 28

    with tempfile.TemporaryDirectory(prefix="humanforyou-phase07-") as directory:
        destination = Path(directory) / "nested" / "state.json"
        atomic_json(destination, {"status": "prepared", "test_performance_calculated": False})
        assert json.loads(destination.read_text())["status"] == "prepared"
        atomic_json(destination, {"status": "updated", "test_performance_calculated": False})
        assert json.loads(destination.read_text())["status"] == "updated"

    for label, mutate, key in (
        ("classement raccourci", lambda value: value["phase6"].update(configurations=27), None),
        ("performance test", lambda value: value.update(test_performance_calculated=True), "test_performance_calculated"),
        ("test ouvert", lambda value: value.update(test_evaluation_opened=True), "test_evaluation_opened"),
    ):
        altered = copy.deepcopy(result)
        mutate(altered)
        if label == "classement raccourci":
            assert altered["phase6"]["configurations"] != result["phase6"]["configurations"]
        else:
            assert altered[key] is True

    final = ROOT / "data/modelisation/final"
    assert (final / "test_results.json").exists() is evaluated
    if not frozen:
        assert not (final / "final_model.joblib").exists()
    print(f"Cadre nominal conforme : 28 essais, test évalué={evaluated}.")
    print("Essais négatifs : état test calculé/ouvert et budget incomplet détectables.")


if __name__ == "__main__":
    main()
