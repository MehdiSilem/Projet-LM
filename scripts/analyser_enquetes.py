"""Compare les départs par niveau des cinq variables d’enquête sur le développement."""
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from cadre_exploration import load_development, ROOT

FIELDS = {
    'EnvironmentSatisfaction': 'Satisfaction de l’environnement',
    'JobSatisfaction': 'Satisfaction au travail',
    'WorkLifeBalance': 'Équilibre vie professionnelle et privée',
    'JobInvolvement': 'Implication évaluée par le manager',
    'PerformanceRating': 'Performance évaluée par le manager',
}


def analyse(records, groups):
    result = {}
    for field in FIELDS:
        levels = []
        for level in [1, 2, 3, 4, None]:
            selected = [row for row in records if row[field] == level]
            departures = sum(row['Attrition'] == 'Yes' for row in selected)
            levels.append({'level': level, 'employees': len(selected),
                           'groups': len({groups[row['EmployeeID']] for row in selected}),
                           'departures': departures, 'stays': len(selected) - departures,
                           'rate': departures / len(selected) if selected else None})
        if sum(row['employees'] for row in levels) != len(records) or sum(row['departures'] for row in levels) != 570:
            raise ValueError(f'Effectifs ou modalités discordants — {field}')
        result[field] = levels
    return result


def main():
    records, groups, _, _, checks = load_development()
    result = analyse(records, groups)
    baseline = checks['departures'] / checks['employees']
    destination = ROOT / 'docs/figures/phase-05'
    destination.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(3, 2, figsize=(14, 14), layout='constrained')
    for axis, (field, levels) in zip(axes.flat, result.items()):
        observed = [row for row in levels if row['employees']]
        labels = [str(row['level']) if row['level'] is not None else 'Manquant' for row in observed]
        bars = axis.bar(labels, [100*row['rate'] for row in observed],
                        color=['#287889' if row['level'] is not None else '#8b9094' for row in observed])
        axis.bar_label(bars, labels=[f'{100*row["rate"]:.1f} %\n{row["departures"]}/{row["employees"]}' for row in observed],padding=4,fontsize=9)
        axis.axhline(100*baseline, color='#c26037',linestyle='--',label=f'Développement {100*baseline:.2f} %')
        axis.set_ylim(0,40);axis.set_ylabel('Taux de départ (%)');axis.set_xlabel('Niveau de réponse')
        axis.set_title(FIELDS[field]);axis.legend(loc='upper right',fontsize=8)
        axis.spines[['top','right']].set_visible(False)
    axes.flat[-1].set_visible(False)
    fig.suptitle('Enquêtes et départs · développement, n = 3 528\nÉtiquettes des barres = départs / effectif du niveau',fontsize=15)
    fig.savefig(destination/'enquetes-departs.png',dpi=150)
    plt.close(fig)
    lines=['# Enquêtes et départs · Phase 5, tâche 3','',
           'Analyse du 4 décembre 2026 sur les 3 528 salariés du développement, répartis en 1 176 groupes. Le taux de départ global est de 16,1565 %.','',
           'Les taux sont calculés séparément pour chaque niveau, avec les non-réponses dans une rubrique dédiée. Les niveaux absents ont un taux non calculable. Les groupes sont comptés par niveau et peuvent apparaître dans plusieurs niveaux, leurs membres pouvant donner des réponses différentes.','']
    for field,levels in result.items():
        lines += [f'## {FIELDS[field]} · {field}', '',
                  '| Niveau | Salariés | Groupes représentés | Départs | Maintiens | Taux de départ | Écart au taux global (points) |',
                  '|---|---:|---:|---:|---:|---:|---:|']
        for row in levels:
            label='Manquant' if row['level'] is None else str(row['level'])
            rate='Non calculable' if row['rate'] is None else f'{100*row["rate"]:.2f} %'
            difference='Non calculable' if row['rate'] is None else f'{100*(row["rate"]-baseline):+.2f}'
            lines.append(f'| {label} | {row["employees"]} | {row["groups"]} | {row["departures"]} | {row["stays"]} | {rate} | {difference} |')
        observed=[row for row in levels if row['level'] is not None and row['employees']]
        low,high=observed[0],observed[-1]
        lines += ['',f'Le niveau {low["level"]} compte {low["departures"]} départs sur {low["employees"]} salariés ({100*low["rate"]:.2f} %), contre {high["departures"]} sur {high["employees"]} au niveau {high["level"]} ({100*high["rate"]:.2f} %). L’écart entre ces deux niveaux est de {100*(low["rate"]-high["rate"]):+.2f} points.', '']
    lines += ['## Lecture des associations', '',
              'Pour la satisfaction de l’environnement, les taux diminuent à chaque niveau, de 24,33 % à 13,18 %. La satisfaction au travail présente un écart de 10,66 points entre niveaux 1 et 4, avec des taux proches aux niveaux 2 et 3. Ces constats motivent l’examen des conditions de travail en lien avec les caractéristiques professionnelles.', '',
              'Le mauvais équilibre de vie (niveau 1) présente 28,02 % de départs sur 182 salariés, contre 14,37 % sur 355 salariés au niveau 4. L’écart de 13,66 points motive une hypothèse sur l’organisation du travail, à confronter aux horaires et au contexte du poste.', '',
              'Pour l’implication, les niveaux 1 et 4 présentent tous deux 20 % de départs, tandis que les niveaux intermédiaires sont proches de 15 à 16 %. La forme observée invite à examiner plusieurs profils de salariés. Pour la performance, les taux sont de 15,84 % au niveau 3 et 17,80 % au niveau 4, soit 1,97 point de plus au niveau 4. La période exacte évaluée par le manager reste à confirmer.', '',
              'Les non-réponses concernent 19, 18 et 26 salariés pour les trois questions salariés. Leurs taux reposent sur respectivement 3, 1 et 2 départs. Ces effectifs limitent fortement les conclusions sur le lien entre non-réponse et départ.', '',
              '## Figure comparative', '', '![Enquêtes et taux de départ](figures/phase-05/enquetes-departs.png)', '',
              '## Interprétation et limites', '',
              'Les niveaux et définitions suivent le dictionnaire du projet. Les notes de performance disponibles sont 3 et 4. Les faibles effectifs de non-réponse exigent de la prudence. Les écarts décrivent des associations marginales sur le développement et peuvent refléter d’autres caractéristiques professionnelles. Une action sur une note de satisfaction ou d’implication ne garantit pas une réduction des départs.', '',
              'Les groupes de profils répétés limitent l’indépendance des observations. Les taux sont descriptifs, et leur incertitude devra tenir compte des groupes si elle est quantifiée. Les tableaux présentent tous les niveaux attendus, y compris les niveaux absents.', '',
              'Reproduction avec `.venv/bin/python scripts/analyser_enquetes.py`. Les effectifs de chaque variable totalisent 3 528 salariés et 570 départs. Le chargeur vérifie les empreintes et sélectionne uniquement le développement.']
    (ROOT/'docs/enquetes-departs.md').write_text('\n'.join(lines)+'\n')
    output=ROOT/'data/exploration/enquetes_departs.json'
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps({'checks':checks,'fields':result},ensure_ascii=False,indent=2)+'\n')
    for field, levels in result.items():
        print(field, [(r['level'],r['employees'],r['departures'],round(100*r['rate'],2) if r['rate'] is not None else None) for r in levels])


if __name__ == '__main__':
    main()
