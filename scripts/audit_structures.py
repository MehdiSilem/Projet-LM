"""Vérifie les structures CSV et imprime un rapport Markdown reproductible."""
import argparse
import csv
import io
import re
import sys
from collections import Counter
from datetime import date, datetime
from pathlib import Path
from zipfile import ZipFile


def observed_type(value):
    if re.fullmatch(r"[+-]?[0-9]+", value):
        return "entier"
    if re.fullmatch(r"[+-]?[0-9]+\.[0-9]+", value):
        return "décimal"
    if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}:[0-9]{2}", value):
        datetime.fromisoformat(value)
        return "horodatage"
    return "texte"


def inspect_table(name, content, clocks=False):
    # Une lecture ASCII stricte démontre aussi la compatibilité UTF-8.
    # L'encodage d'origine ne peut pas être distingué sur ces octets.
    text = content.decode("ascii")
    delimiter = csv.Sniffer().sniff(text[:20000], delimiters=",;\t|").delimiter
    reader = csv.reader(io.StringIO(text, newline=""), delimiter=delimiter, strict=True)
    header = next(reader)
    if not header or len(header) != len(set(header)):
        raise ValueError(f"{name} : en-têtes absents ou répétés")
    if delimiter != ",":
        raise ValueError(f"{name} : séparateur inattendu {delimiter!r}")
    expected_key = "" if clocks else "EmployeeID"
    if header.count(expected_key) != 1 or (clocks and header[0] != ""):
        raise ValueError(f"{name} : colonne de clé inattendue")
    named_columns = header[1:] if clocks else header
    if "" in named_columns:
        raise ValueError(f"{name} : nom de colonne manquant")
    if clocks:
        for col in header[1:]:
            date.fromisoformat(col)
    types = [Counter() for _ in header]
    missing = [Counter() for _ in header]
    count = 0
    for line, row in enumerate(reader, 2):
        if len(row) != len(header):
            raise ValueError(f"{name}, ligne {line} : {len(row)} champs, {len(header)} attendus")
        count += 1
        for i, value in enumerate(row):
            if value in ("", "NA"):
                missing[i][value or "vide"] += 1
            else:
                try:
                    types[i][observed_type(value)] += 1
                except ValueError as exc:
                    raise ValueError(f"{name}, ligne {line}, colonne {header[i]} : {exc}") from exc
    if not count:
        raise ValueError(f"{name} : aucune ligne de données")
    lines = [
        f"## {name}", "",
        f"{count:,} lignes de données ; {len(header)} colonnes. Octets ASCII compatibles UTF-8, séparateur virgule.",
        "", "| Colonne | Types observés hors valeurs manquantes | NA | Vides |",
        "|---|---|---:|---:|",
    ]
    for i, col in enumerate(header):
        if clocks and i > 0:
            continue
        lines.append(f"| {col or '(en-tête vide, première colonne)'} | {', '.join(sorted(types[i]))} | {missing[i]['NA']} | {missing[i]['vide']} |")
    if clocks:
        stamp_types = sorted({t for item in types[1:] for t in item})
        lines.append(f"| {len(header)-1} colonnes datées, de {min(header[1:])} à {max(header[1:])} | {', '.join(stamp_types)} | {sum(item['NA'] for item in missing[1:])} | {sum(item['vide'] for item in missing[1:])} |")
        lines += ["", "La première colonne contient les identifiants sous forme entière ; elle sera nommée EmployeeID lors de la lecture préparatoire."]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", nargs="?", type=Path, default=Path(__file__).resolve().parents[1] / "data/raw")
    args = parser.parse_args()
    reports = []
    for name in ["general_data.csv", "manager_survey_data.csv", "employee_survey_data.csv"]:
        reports.append(inspect_table(name, (args.data / name).read_bytes()))
    with ZipFile(args.data / "in_out_time.zip") as archive:
        for name in ["in_time.csv", "out_time.csv"]:
            reports.append(inspect_table(name, archive.read(name), clocks=True))
    print("# Lecture et structures · Phase 2, tâche 2\n")
    print("Rapport issu de scripts/audit_structures.py sur les versions de référence inventoriées. Les types décrivent la forme des valeurs ; la signification des codes sera documentée en tâche 3.\n")
    print("\n\n".join(reports))
    print("\n## Bilan de lecture\n\nLes cinq tables se lisent sans erreur de largeur de ligne ni doublon d’en-tête. Les marqueurs observés sont indiqués ci-dessus. La clé candidate est identifiée dans chaque table ; son unicité et la correspondance des salariés seront contrôlées en tâche 4. Les contrôles métier et la cohérence des paires horaires relèvent des tâches 5 et 6.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, csv.Error, KeyError) as error:
        sys.exit(f"Échec de l’audit des structures — {error}")
