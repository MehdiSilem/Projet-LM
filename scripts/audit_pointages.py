"""Vérifie les pointages et imprime un rapport Markdown avec Python standard."""
import argparse
import csv
import io
import re
import statistics
import sys
from collections import Counter
from datetime import date, datetime, timedelta
from pathlib import Path
from zipfile import ZipFile


def load(archive, name):
    reader = csv.reader(io.StringIO(archive.read(name).decode("utf-8-sig"), newline=""), strict=True)
    header = next(reader)
    if not header or header[0] != "" or len(header) != len(set(header)):
        raise ValueError(f"{name} : en-têtes invalides")
    days = header[1:]
    for day in days:
        date.fromisoformat(day)
    rows = {}
    for row in reader:
        if len(row) != len(header) or not row[0].isascii() or not row[0].isdecimal():
            raise ValueError(f"{name} : ligne ou identifiant invalide")
        key = int(row[0])
        if key in rows:
            raise ValueError(f"{name} : identifiant répété")
        rows[key] = dict(zip(days, row[1:]))
    if not rows:
        raise ValueError(f"{name} : table vide")
    return days, rows


def parse_stamp(value, expected_day, counters, prefix):
    if value in ("NA", ""):
        counters[prefix + " manquants"] += 1
        return None
    try:
        if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}:[0-9]{2}", value):
            raise ValueError("Format inattendu")
        stamp = datetime.fromisoformat(value)
    except ValueError:
        counters[prefix + " invalides"] += 1
        return None
    if stamp.date().isoformat() != expected_day:
        counters[prefix + " hors date de colonne"] += 1
        return None
    return stamp


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", nargs="?", type=Path,
                        default=Path(__file__).resolve().parents[1] / "data/raw")
    args = parser.parse_args()
    with ZipFile(args.data / "in_out_time.zip") as archive:
        di, entries = load(archive, "in_time.csv")
        do, exits = load(archive, "out_time.csv")
    with (args.data / "general_data.csv").open(newline="", encoding="utf-8-sig") as stream:
        hr_ids = {int(row["EmployeeID"]) for row in csv.DictReader(stream)}
    same = set(entries) == set(exits) == hr_ids and set(di) == set(do)
    if not same:
        raise ValueError("Les ensembles d’identifiants ou de dates diffèrent ; appariement à résoudre.")
    counts = Counter()
    valid_hours = []
    per_employee = []
    missing_days = Counter()
    for key in sorted(entries):
        complete = 0
        for day in sorted(di):
            first, last = entries[key][day], exits[key][day]
            mi, mo = first in ("NA", ""), last in ("NA", "")
            if mi and mo:
                counts["Deux pointages manquants"] += 1
                missing_days[day] += 1
            elif mi or mo:
                counts["Pointage isolé"] += 1
            else:
                counts["Deux pointages présents"] += 1
            start = parse_stamp(first, day, counts, "Entrées")
            end = parse_stamp(last, day, counts, "Sorties")
            if start is None or end is None:
                continue
            hours = (end - start).total_seconds() / 3600
            if hours <= 0:
                counts["Amplitude nulle ou négative"] += 1
            elif hours >= 24:
                counts["Amplitude de 24 heures ou plus"] += 1
            else:
                valid_hours.append(hours)
                complete += 1
                counts["Amplitude inférieure à 4 heures"] += hours < 4
                counts["Amplitude supérieure à 12 heures"] += hours > 12
                counts["Amplitude supérieure à 8 heures"] += hours > 8
        per_employee.append(complete)
    total = len(entries)*len(di)
    if sum(counts[label] for label in ["Deux pointages manquants", "Pointage isolé", "Deux pointages présents"]) != total:
        raise ValueError("Les comptes de paires ne se réconcilient pas")
    out = ["# Audit des pointages · Phase 2, tâche 6", "",
           "Reproduction depuis la racine du dépôt avec Python standard.",
           "", "`python3 scripts/audit_pointages.py`", "",
           "Un autre dossier de sources peut être passé en argument. L’appariement est effectué par identifiant et date, indépendamment de l’ordre des lignes et colonnes.", "",
           "## Structure et calendrier", "",
           f"- Identifiants dans chaque table et dans les données RH : {len(entries)} ; ensembles identiques.",
           f"- Dates distinctes dans chaque table : {len(di)} ; ensembles identiques.",
           f"- Ordre des dates identique entre entrée et sortie : {di == do}.",
           f"- Période : {min(di)} au {max(di)}.",
           f"- Dates hors 2015 : {sum(date.fromisoformat(d).year != 2015 for d in di)}.",
           f"- Dates de week-end présentes : {sum(date.fromisoformat(d).weekday() >= 5 for d in di)}.",
           f"- Couples salarié-date attendus : {total}.", ""]
    weekdays = set()
    current = date(2015,1,1)
    while current.year == 2015:
        if current.weekday() < 5:
            weekdays.add(current.isoformat())
        current += timedelta(days=1)
    out += [f"- Jours du lundi au vendredi de 2015 absents des en-têtes : {len(weekdays-set(di))}.",
            "", "## Paires et qualité des horodatages", "",
            "| Contrôle | Nombre |", "|---|---:|"]
    labels = ["Deux pointages présents", "Deux pointages manquants", "Pointage isolé",
              "Entrées manquants", "Sorties manquants", "Entrées invalides", "Sorties invalides",
              "Entrées hors date de colonne", "Sorties hors date de colonne",
              "Amplitude nulle ou négative", "Amplitude de 24 heures ou plus"]
    for label in labels:
        out.append(f"| {label} | {counts[label]} |")
    out += [f"| Paires à horodatages valides, sur la date attendue, et amplitude entre 0 et 24 h strictement | {len(valid_hours)} |",
            "", "## Répartition des amplitudes exploitables", "",
            "Les seuils de 4 et 12 heures servent au repérage descriptif des cas inhabituels. Les 8 heures correspondent à la référence contractuelle observée dans StandardHours. Les temps de pause et les motifs de présence sont inconnus.", ""]
    if valid_hours:
        out += [f"- Minimum : {min(valid_hours):.3f} h.",
                f"- Médiane : {statistics.median(valid_hours):.3f} h.",
                f"- Moyenne : {statistics.mean(valid_hours):.3f} h.",
                f"- Maximum : {max(valid_hours):.3f} h."]
    for label in ["Amplitude inférieure à 4 heures", "Amplitude supérieure à 12 heures", "Amplitude supérieure à 8 heures"]:
        out.append(f"- {label} : {counts[label]} paires.")
    out += ["", "## Couverture par salarié et par date", "",
            f"- Paires exploitables par salarié, minimum / médiane / maximum : {min(per_employee)} / {statistics.median(per_employee):g} / {max(per_employee)}.",
            f"- Salariés sans aucune paire exploitable : {per_employee.count(0)}.",
            f"- Couples sans aucun pointage : {100*counts['Deux pointages manquants']/total:.2f} %.",
            "", "Dates sans pointage pour l’ensemble des salariés :"]
    empty_days = [day for day,n in sorted(missing_days.items()) if n == len(entries)]
    out += ["", ", ".join(empty_days) if empty_days else "Aucune."]
    out += ["", "Le statut de jour férié, de congé ou d’absence individuelle n’est pas fourni. Les dates sans pointage restent documentées avec cette incertitude.",
            "", "## Traitements proposés à valider en tâche 7", "",
            "| Situation | Proposition pour la phase 3 |",
            "|---|---|",
            "| NA ou pointage isolé | Conserver une valeur manquante pour l’amplitude ; documenter le nombre de journées renseignées. |",
            "| Format invalide, date discordante ou amplitude hors de ]0, 24[ heures | Signaler et isoler la paire pour examen avant calcul des agrégats. |",
            "| Amplitude inhabituelle mais cohérente | Conserver la valeur brute et analyser sa plausibilité avant toute suppression ou limitation. |",
            "| Date sans pointage pour tous | La signaler comme date sans observation ; distinguer ces dates des absences individuelles dans les indicateurs de couverture. |",
            "| Agrégats individuels | Calculer à partir des paires valides et conserver leur effectif. Examiner l’apport prédictif et le risque de surveillance lors de l’arbitrage éthique. |",
            "", "Le fuseau horaire et la gestion du travail de nuit restent à préciser auprès du référent. Les amplitudes décrivent la présence entre deux badgeages. Leur comparaison à 8 heures ne démontre ni heures supplémentaires rémunérables ni travail effectif pendant toute la plage."]
    print("\n".join(out))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, csv.Error) as error:
        sys.exit(f"Échec de l’audit des pointages — {error}")
