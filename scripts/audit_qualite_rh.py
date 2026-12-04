"""Audit descriptif de qualité des trois tables RH, sans transformation."""
import argparse
import csv
import sys
from collections import Counter
from pathlib import Path


FILES = ["general_data.csv", "manager_survey_data.csv", "employee_survey_data.csv"]
CATEGORY_RULES = {
    "Attrition": {"Yes", "No"},
    "BusinessTravel": {"Non-Travel", "Travel_Rarely", "Travel_Frequently"},
    "MaritalStatus": {"Single", "Married", "Divorced"},
}
SCALE_RULES = {
    "Education": set(range(1, 6)), "JobLevel": set(range(1, 6)),
    "JobInvolvement": set(range(1, 5)), "PerformanceRating": set(range(1, 5)),
    "EnvironmentSatisfaction": set(range(1, 5)), "JobSatisfaction": set(range(1, 5)),
    "WorkLifeBalance": set(range(1, 5)), "EmployeeCount": {0, 1},
}
NUMERIC = set(SCALE_RULES) | {
    "Age", "DistanceFromHome", "MonthlyIncome", "NumCompaniesWorked",
    "PercentSalaryHike", "StandardHours", "StockOptionLevel", "TotalWorkingYears",
    "TrainingTimesLastYear", "YearsAtCompany", "YearsSinceLastPromotion",
    "YearsWithCurrManager", "EmployeeID",
}


def load(path):
    with path.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames or len(reader.fieldnames) != len(set(reader.fieldnames)):
            raise ValueError(f"{path.name} : en-têtes invalides")
        rows = list(reader)
    if not rows or any(None in row or None in row.values() for row in rows):
        raise ValueError(f"{path.name} : structure invalide ou table vide")
    return rows


def number(row, col):
    value = row[col]
    return int(value) if value not in ("NA", "") else None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", nargs="?", type=Path,
                        default=Path(__file__).resolve().parents[1] / "data/raw")
    args = parser.parse_args()
    tables = {name: load(args.data / name) for name in FILES}
    out = ["# Qualité RH et enquêtes · Phase 2, tâche 5", "",
           "Audit reproductible avec Python standard depuis la racine du dépôt.",
           "", "`python3 scripts/audit_qualite_rh.py`", "",
           "Un autre dossier de sources peut être passé en argument. Les règles suivent le dictionnaire CESI ; les catégories sans nomenclature fournie sont décrites par leurs valeurs observées. Les contrôles portent sur les données brutes.", "",
           "## Valeurs manquantes", "",
           "| Table et colonne | NA | Vides | Total | Pourcentage des lignes |",
           "|---|---:|---:|---:|---:|"]
    for name, rows in tables.items():
        for col in rows[0]:
            counts = Counter(row[col] for row in rows)
            n = counts["NA"] + counts[""]
            if n:
                out.append(f"| {name} · {col} | {counts['NA']} | {counts['']} | {n} | {100*n/len(rows):.2f} % |")
        affected = sum(any(value in ("NA", "") for value in row.values()) for row in rows)
        out.append(f"| {name} · lignes avec au moins une valeur manquante | — | — | {affected} | {100*affected/len(rows):.2f} % |")
    out += ["", "## Types et domaines", "",
            "Les colonnes quantitatives et les codes d’échelle attendus sont contrôlés comme entiers. Les mesures d’âge, de distance, de salaire et d’heures contractuelles doivent être positives ; les autres dénombrements sont contrôlés comme non négatifs. Ces règles constituent des contrôles de plausibilité. Les échelles bornées de 1 à 4 ou de 1 à 5 proviennent du sujet.",
            "", "| Table et colonne | Erreurs de type entier | Valeurs hors domaine ou négatives | Min observé | Max observé |",
            "|---|---:|---:|---:|---:|"]
    errors = 0
    for name, rows in tables.items():
        for col in rows[0]:
            if col not in NUMERIC:
                continue
            bad_type = bad_domain = 0
            values = []
            for row in rows:
                if row[col] in ("NA", ""):
                    continue
                try:
                    value = int(row[col])
                except ValueError:
                    bad_type += 1
                    continue
                values.append(value)
                if col in SCALE_RULES:
                    bad_domain += value not in SCALE_RULES[col]
                else:
                    minimum = 1 if col in {"Age", "DistanceFromHome", "MonthlyIncome", "StandardHours", "EmployeeID"} else 0
                    bad_domain += value < minimum
            errors += bad_type + bad_domain
            out.append(f"| {name} · {col} | {bad_type} | {bad_domain} | {min(values) if values else '—'} | {max(values) if values else '—'} |")
    out += ["", f"Total des écarts aux règles numériques ci-dessus : {errors}.",
            "", "## Modalités et colonnes constantes", "",
            "Effectifs bruts, hors NA et valeurs vides. Les modalités de StockOptionLevel et d’Over18 sont observées ; leur signification détaillée reste à confirmer.",
            "", "| Colonne | Valeurs et effectifs | Contrôle |", "|---|---|---|"]
    for rows in tables.values():
        for col in rows[0]:
            counts = Counter(row[col] for row in rows if row[col] not in ("NA", ""))
            if col in NUMERIC and col not in SCALE_RULES and col != "StockOptionLevel" and len(counts) != 1:
                continue
            if col in CATEGORY_RULES:
                invalid = sum(n for v, n in counts.items() if v not in CATEGORY_RULES[col])
                note = f"{invalid} valeur hors nomenclature"
            elif col in SCALE_RULES:
                note = "Échelle contrôlée ci-dessus"
            elif col == "StandardHours":
                note = "Heures par jour ; domaine numérique contrôlé ci-dessus"
            else:
                note = "Nomenclature détaillée à confirmer"
            if len(counts) == 1:
                note += " ; constante observée"
            details = ", ".join(f"{v} ({n})" for v, n in sorted(counts.items()))
            out.append(f"| {col} | {details} | {note} |")
    out += ["", "## Cohérences croisées", "",
            "Les contrôles suivants signalent les cas à examiner. La comparaison ancienneté/expérience dépend de la définition CESI de l’expérience sur le même type de poste. La borne âge − 18 est une hypothèse descriptive de début de carrière à l’âge adulte.",
            "", "| Règle de signalement | Lignes évaluables | Lignes signalées |",
            "|---|---:|---:|"]
    hr = tables["general_data.csv"]
    rules = [
        ("Ancienneté supérieure à l’âge", ["YearsAtCompany", "Age"], lambda a,b: a>b),
        ("Expérience supérieure à l’âge", ["TotalWorkingYears", "Age"], lambda a,b: a>b),
        ("Ancienneté supérieure à l’expérience déclarée", ["YearsAtCompany", "TotalWorkingYears"], lambda a,b: a>b),
        ("Années avec le manager supérieures à l’ancienneté", ["YearsWithCurrManager", "YearsAtCompany"], lambda a,b: a>b),
        ("Années depuis l’augmentation/promotion supérieures à l’ancienneté", ["YearsSinceLastPromotion", "YearsAtCompany"], lambda a,b: a>b),
        ("Expérience supérieure à âge − 18", ["TotalWorkingYears", "Age"], lambda a,b: a>b-18),
    ]
    for label, cols, predicate in rules:
        values = [[number(row, c) for c in cols] for row in hr]
        complete = [v for v in values if None not in v]
        out.append(f"| {label} | {len(complete)} | {sum(predicate(*v) for v in complete)} |")
    strict_adult = sum(row["Over18"] == "Y" and number(row, "Age") <= 18 for row in hr if number(row, "Age") is not None)
    out += [f"| Over18 = Y avec Age ≤ 18, selon le libellé strict « plus de 18 ans » | {len(hr)} | {strict_adult} |",
            "", "## Cible", ""]
    counts = Counter(row["Attrition"] for row in hr)
    out += [f"Valeurs manquantes : {counts['NA'] + counts['']}. Valeurs hors Yes/No, hors manquants : {sum(n for v,n in counts.items() if v not in {'NA', '', 'Yes', 'No'})}.", ""]
    for value, n in sorted(counts.items()):
        out.append(f"- {value} : {n} salariés, soit {100*n/len(hr):.2f} %.")
    out += ["", "L’unité est un départ en 2016, dont le motif reste inconnu. Les effectifs décrivent les lignes reçues et incluent les profils RH répétés identifiés en tâche 4. Ces comptages servent à l’audit ; les comparaisons entre caractéristiques et cible sont prévues après séparation des données."]
    out += ["", "## Conséquences et traitements proposés", "",
            "| Constat | Conséquence possible | Proposition à valider |",
            "|---|---|---|",
            "| NA dans deux variables RH et trois questions de l’enquête | Perte de lignes en cas de suppression systématique ; effacement du sens de la non-réponse | Conserver les lignes et représenter NA comme donnée manquante. Prévoir une imputation adaptée au type et, si pertinent, un indicateur de non-réponse. Apprendre les paramètres sur l’entraînement dans chaque pli, après séparation. |",
            "| EmployeeCount, Over18 et StandardHours constants | Aucune variation pour expliquer les départs dans cette cohorte | Proposer leur retrait des prédicteurs. Conserver la référence contractuelle de 8 heures pour interpréter les horaires. |",
            f"| {strict_adult} lignes Over18 = Y avec Age = 18 dans les données reçues | Ambiguïté entre le libellé strict et une possible convention « 18 ans ou plus » | Conserver Age ; signaler l’ambiguïté au référent et conserver la source brute. Le retrait proposé de la constante Over18 évite de répercuter cette ambiguïté dans le modèle. |",
            "| PerformanceRating ne présente que les codes 3 et 4 | Faible diversité de l’évaluation ; portée limitée aux modalités observées | Conserver les valeurs observées et discuter cette limite lors de l’interprétation du modèle. |",
            "| Des définitions de codes restent incomplètes ; les champs promotion, formation et employeurs présentent des ambiguïtés de vocabulaire | Une interprétation métier peut varier avec la définition retenue | Maintenir les questions ouvertes du dictionnaire et vérifier auprès de l’encadrement avant de formuler des recommandations fondées sur ces champs. |",
            "| Les départs représentent une classe minoritaire | Une prédiction systématique de maintien donne une exactitude élevée mais un rappel nul des départs | Suivre les métriques prévues au cadrage et fixer le protocole en phase 4. |",
            "", "Les valeurs extrêmes numériques du tableau restent des observations à contextualiser. Les bornes contrôlées ne permettent pas à elles seules de certifier la validité métier de chaque montant ou ancienneté. Les décisions de traitement seront consolidées en tâche 7, puis appliquées lors de la préparation."]
    print("\n".join(out))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, csv.Error, KeyError) as error:
        sys.exit(f"Échec de l’audit de qualité RH — {error}")
