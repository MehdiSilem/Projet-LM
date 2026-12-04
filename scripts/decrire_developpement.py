"""Décrit les distributions du développement et produit les figures agrégées."""
import json
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

from cadre_exploration import load_development, ROOT

NUMERIC = {
    'Age': 'années', 'DistanceFromHome': 'km', 'MonthlyIncome': 'roupies/mois',
    'NumCompaniesWorked': 'entreprises', 'PercentSalaryHike': '%',
    'TotalWorkingYears': 'années', 'TrainingTimesLastYear': 'jours selon CESI',
    'YearsAtCompany': 'années', 'YearsSinceLastPromotion': 'années, définition à confirmer',
    'YearsWithCurrManager': 'années', 'AmplitudeMoyenneHeures': 'heures',
    'JoursPointes': 'jours', 'CouverturePointages': 'proportion',
}


def quantile(values, q):
    ordered = sorted(values)
    position = (len(ordered) - 1) * q
    lower = int(position)
    upper = min(lower + 1, len(ordered) - 1)
    return ordered[lower] + (ordered[upper] - ordered[lower]) * (position - lower)


def describe(records, schema):
    fields = schema['candidate_predictors'] + schema['optional_time_predictors'] + schema['personal_pending_review'] + schema['coverage_controls']
    summaries = {}
    for field in fields:
        values = [row[field] for row in records if row[field] is not None]
        summary = {'available': len(values), 'missing': len(records) - len(values)}
        if field in NUMERIC:
            summary.update({name: quantile(values, q) if values else None
                            for name, q in [('minimum', 0), ('q1', .25), ('median', .5), ('q3', .75), ('maximum', 1)]})
            summary['unit'] = NUMERIC[field]
        else:
            counts = Counter(values)
            order = sorted(counts)
            if field == 'BusinessTravel':
                order = [label for label in ('Non-Travel', 'Travel_Rarely', 'Travel_Frequently') if label in counts]
            summary['categories'] = [{'value': value, 'count': counts[value]} for value in order]
        summaries[field] = summary
    return summaries


def figures(records, summaries, destination):
    destination.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({'font.size': 10, 'axes.spines.top': False, 'axes.spines.right': False})
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5), layout='constrained')
    counts = Counter(row['Attrition'] for row in records)
    bars = axes[0].bar(['Maintien', 'Départ'], [counts['No'], counts['Yes']], color=['#287889', '#c26037'])
    axes[0].bar_label(bars, padding=3)
    axes[0].set_ylim(0, 3400)
    axes[0].set_ylabel('Salariés')
    axes[0].set_title('Issue observée en 2016')
    missing = {key: value['missing'] for key, value in summaries.items() if value['missing']}
    bars = axes[1].barh(list(missing), list(missing.values()), color='#287889')
    axes[1].bar_label(bars, padding=3)
    axes[1].set_xlim(0, max(missing.values()) * 1.2)
    axes[1].set_xlabel('Valeurs manquantes')
    axes[1].set_title('Disponibilité des champs étudiés')
    fig.suptitle('Développement · 3 528 salariés, 1 176 groupes')
    fig.savefig(destination / 'population-developpement.png', dpi=150)
    plt.close(fig)
    numeric = [key for key in summaries if key in NUMERIC]
    fig, axes = plt.subplots(5, 3, figsize=(16, 18), layout='constrained')
    for axis, field in zip(axes.flat, numeric):
        values = [row[field] for row in records if row[field] is not None]
        axis.hist(values, bins=20, color='#287889', edgecolor='white')
        axis.set_title(f'{field}\nn = {len(values)}, manquantes = {summaries[field]["missing"]}')
        axis.set_xlabel(NUMERIC[field]); axis.set_ylabel('Salariés')
    for axis in list(axes.flat)[len(numeric):]:
        axis.set_visible(False)
    fig.suptitle('Distributions numériques · développement', fontsize=17)
    fig.savefig(destination / 'distributions-numeriques.png', dpi=130)
    plt.close(fig)
    categorical = [key for key in summaries if key not in NUMERIC]
    fig, axes = plt.subplots(5, 3, figsize=(19, 20), layout='constrained')
    for axis, field in zip(axes.flat, categorical):
        categories = summaries[field]['categories']
        labels = [str(item['value']) for item in categories]
        counts = [item['count'] for item in categories]
        if summaries[field]['missing']:
            labels.append('Manquant'); counts.append(summaries[field]['missing'])
        bars = axis.barh(labels, counts, color='#287889')
        axis.bar_label(bars, padding=3, fontsize=8)
        axis.set_xlim(0, max(counts)*1.25)
        axis.invert_yaxis()
        axis.set_title(field); axis.set_xlabel('Salariés')
    for axis in list(axes.flat)[len(categorical):]:
        axis.set_visible(False)
    fig.suptitle('Distributions catégorielles · développement, n = 3 528', fontsize=17)
    fig.savefig(destination / 'distributions-categorielles.png', dpi=130)
    plt.close(fig)


def main():
    records, _, _, schema, checks = load_development()
    summaries = describe(records, schema)
    for field, summary in summaries.items():
        if summary['available'] + summary['missing'] != checks['employees']:
            raise ValueError(f'Effectifs discordants — {field}')
        if 'categories' in summary and sum(item['count'] for item in summary['categories']) != summary['available']:
            raise ValueError(f'Modalités discordantes — {field}')
    figures(records, summaries, ROOT / 'docs/figures/phase-05')
    lines = ['# Description du développement · Phase 5, tâche 2', '',
             'Description réalisée le 4 décembre 2026 sur les seuls salariés du développement.', '',
             '3 528 salariés, 1 176 groupes, 570 départs (16,1565 %) et 2 958 maintiens. Aucun salarié du test dans les calculs.', '',
             '## Lecture d’ensemble', '',
             'Les départs représentent environ un salarié sur six. Les cinq champs incomplets totalisent 85 valeurs manquantes, dont 26 pour WorkLifeBalance. Ces comptes portent sur des cellules et peuvent concerner plusieurs fois un même salarié.', '',
             'La moitié des salariés ont au plus 36 ans et au plus 5 ans d’ancienneté dans l’entreprise. Research & Development rassemble 2 301 salariés sur 3 528. Les notes de performance observées sont uniquement 3 et 4. La composition des sous-groupes devra accompagner les comparaisons des tâches suivantes.', '',
             '## Mesures et dénombrements', '',
             '| Champ | Unité | Disponibles | Manquants | Min | Q1 | Médiane | Q3 | Max |',
             '|---|---|---:|---:|---:|---:|---:|---:|---:|']
    for field, summary in summaries.items():
        if field in NUMERIC:
            values = [f'{summary[key]:,.3f}'.rstrip('0').rstrip('.').replace(',', ' ') for key in ('minimum','q1','median','q3','maximum')]
            lines.append(f'| {field} | {NUMERIC[field]} | {summary["available"]} | {summary["missing"]} | ' + ' | '.join(values) + ' |')
    lines += ['', '## Catégories et notes ordinales', '', '| Champ | Modalité | Effectif | Part des 3 528 salariés |', '|---|---|---:|---:|']
    for field, summary in summaries.items():
        if 'categories' in summary:
            for item in summary['categories'] + [{'value': 'Manquant', 'count': summary['missing']}]:
                lines.append(f'| {field} | {item["value"]} | {item["count"]} | {100*item["count"]/len(records):.2f} % |')
    lines += ['', '## Figures', '', '![Population et disponibilité](figures/phase-05/population-developpement.png)', '',
              '![Distributions numériques](figures/phase-05/distributions-numeriques.png)', '',
              '![Distributions catégorielles](figures/phase-05/distributions-categorielles.png)', '',
              '## Méthode et limites', '',
              'Les quartiles utilisent une interpolation linéaire à la position (n − 1) × q. Les mesures sont résumées sur leurs valeurs observées. Les histogrammes emploient 20 intervalles de largeur égale sur le développement. Les comptes catégoriels incluent une rubrique Manquant. Les pourcentages sont calculés sur la population complète du développement.', '',
              'Les 27 champs étudiés comprennent les 21 candidats RH/enquêtes, l’amplitude, trois variables personnelles et deux contrôles de couverture. Les trois constantes restent des contrôles de phase 3. EmployeeID sert à la sélection et Attrition au résumé de population.', '',
              'Les définitions et unités gardent les réserves du dictionnaire. Age, Gender et MaritalStatus ont ici un rôle descriptif. Les lignes sont regroupées en profils similaires, ce qui limite leur indépendance. Les comparaisons des caractéristiques selon la cible seront étudiées dans les tâches suivantes.', '',
              'Reproduction avec `.venv/bin/python scripts/decrire_developpement.py` après installation des dépendances du projet. Les sorties agrégées sont reprises dans le notebook 05_exploration.ipynb.']
    (ROOT / 'docs/description-developpement.md').write_text('\n'.join(lines)+'\n')
    output = ROOT / 'data/exploration/description_developpement.json'
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps({'checks':checks,'fields':summaries},ensure_ascii=False,indent=2)+'\n')
    print(f'{len(summaries)} champs décrits, contrôles des effectifs conformes.')
    print('Valeurs manquantes — '+str({key: value['missing'] for key,value in summaries.items() if value['missing']}))


if __name__ == '__main__':
    main()
