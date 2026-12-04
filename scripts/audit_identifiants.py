"""Contrôle les clés et quantifie les répétitions sans modifier les sources."""
import argparse
import csv
import io
import sys
from collections import Counter, defaultdict
from pathlib import Path
from zipfile import ZipFile


def read_table(text, name):
    reader = csv.reader(io.StringIO(text, newline=""), strict=True)
    header = next(reader)
    if not header or len(header) != len(set(header)):
        raise ValueError(f"{name} : en-têtes absents ou répétés")
    key = header.index("EmployeeID") if "EmployeeID" in header else 0
    if header[key] not in ("EmployeeID", ""):
        raise ValueError(f"{name} : clé inconnue")
    rows = list(reader)
    if not rows or any(len(row) != len(header) for row in rows):
        raise ValueError(f"{name} : table vide ou largeur de ligne incorrecte")
    ids = [row[key] for row in rows]
    invalid = sum(not value.isascii() or not value.isdecimal() for value in ids)
    valid = [int(value) for value in ids if value.isascii() and value.isdecimal()]
    counts = Counter(valid)
    return dict(header=header, rows=rows, key=key, ids=set(valid),
                invalid=invalid, repeated=sum(n-1 for n in counts.values()),
                duplicate_keys=sum(n>1 for n in counts.values()),
                duplicate_rows=len(rows)-len(set(map(tuple, rows))))


def profile_summary(rows, columns):
    groups = defaultdict(list)
    for row in rows:
        groups[tuple(row[col] for col in columns)].append(row)
    sizes = Counter(len(group) for group in groups.values())
    return groups, sizes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", nargs="?", type=Path,
                        default=Path(__file__).resolve().parents[1] / "data/raw")
    args = parser.parse_args()
    tables = {}
    for name in ["general_data.csv", "manager_survey_data.csv", "employee_survey_data.csv"]:
        tables[name] = read_table((args.data/name).read_text(encoding="utf-8-sig"), name)
    with ZipFile(args.data/"in_out_time.zip") as archive:
        for name in ["in_time.csv", "out_time.csv"]:
            tables[name] = read_table(archive.read(name).decode("utf-8-sig"), name)
    reference = tables["general_data.csv"]["ids"]
    lines = ["# Identifiants et répétitions · Phase 2, tâche 4", "",
             "Contrôle reproductible avec Python standard depuis la racine du dépôt.",
             "", "`python3 scripts/audit_identifiants.py`", "",
             "Un autre dossier de sources peut être passé en argument. Les comparaisons de clés utilisent leur valeur entière. Les profils comparent les valeurs brutes, avec NA conservé comme modalité manquante.", "",
             "## Clés et lignes complètes", "",
             "| Table | Lignes | Clés distinctes valides | Clés invalides ou absentes | Clés répétées | Lignes supplémentaires pour ces clés | Lignes entièrement dupliquées |",
             "|---|---:|---:|---:|---:|---:|---:|"]
    for name, table in tables.items():
        lines.append(f"| {name} | {len(table['rows'])} | {len(table['ids'])} | {table['invalid']} | {table['duplicate_keys']} | {table['repeated']} | {table['duplicate_rows']} |")
    lines += ["", "## Correspondance avec la table RH", "",
              "| Table | Clés RH absentes | Clés supplémentaires |",
              "|---|---:|---:|"]
    for name, table in tables.items():
        lines.append(f"| {name} | {len(reference-table['ids'])} | {len(table['ids']-reference)} |")
    safe = all(not t["invalid"] and not t["repeated"] and t["ids"] == reference
               for t in tables.values())
    lines += ["", f"Conditions pour des jointures complètes un-à-un sur les cinq tables : {'satisfaites' if safe else 'à résoudre avant jointure'}.",
              "", "## Profils RH répétés", "",
              "Un profil est défini par une liste explicite de colonnes. Son nombre dépend de cette liste. La cible et EmployeeID sont exclus des clés de profils.", "",
              "| Clé de profil | Profils distincts | Groupes de plusieurs lignes | Lignes dans ces groupes | Copies au-delà de la première | Répartition taille de groupe → nombre de groupes |",
              "|---|---:|---:|---:|---:|---|"]
    hr = tables["general_data.csv"]
    records = [dict(zip(hr["header"], row)) for row in hr["rows"]]
    full_cols = [col for col in hr["header"] if col not in ("Attrition", "EmployeeID")]
    stable_cols = [col for col in full_cols if col not in ("NumCompaniesWorked", "TotalWorkingYears")]
    for label, cols in [("Toutes les 22 caractéristiques RH", full_cols),
                        ("20 caractéristiques RH, hors NumCompaniesWorked et TotalWorkingYears", stable_cols)]:
        groups, sizes = profile_summary(records, cols)
        multi = [v for v in groups.values() if len(v)>1]
        lines.append(f"| {label} | {len(groups)} | {len(multi)} | {sum(map(len,multi))} | {len(records)-len(groups)} | {dict(sorted(sizes.items()))} |")
    lines += ["", "La seconde clé ignore deux variables RH comportant des NA, pour mesurer si des différences de disponibilité masquent des profils autrement identiques. Ce regroupement conservateur peut réunir des salariés distincts partageant les mêmes caractéristiques.",
              "", "## Implications proposées", "",
              "- En phase 3, contrôler les clés à chaque jointure et vérifier que les effectifs restent identiques.",
              "- Conserver les lignes par EmployeeID jusqu’à une décision documentée. La ressemblance des caractéristiques seule ne permet pas de conclure à une erreur de duplication.",
              "- En phase 4, définir une règle de groupes à partir des caractéristiques avant de créer les partitions. Maintenir les copies potentielles dans une même partition limite le risque de surestimation des performances.",
              "- Vérifier alors la sensibilité de l’évaluation au choix de la clé de profil. La clé conservatrice présentée ici constitue une proposition à examiner.",
              "", "Les tableaux sont des résultats d’audit structurel. Les différences de satisfaction et d’horaires entre salariés feront l’objet des analyses prévues dans les phases suivantes."]
    print("\n".join(lines))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, csv.Error, KeyError) as error:
        sys.exit(f"Échec de l’audit des identifiants — {error}")
