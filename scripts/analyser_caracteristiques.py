"""Compare les caractéristiques RH par cible sur le développement."""
import json
from bisect import bisect_left
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

from cadre_exploration import load_development, ROOT
from decrire_developpement import NUMERIC, quantile
from analyser_enquetes import FIELDS as SURVEY_FIELDS


def summarize(selected, groups):
    departures = sum(row['Attrition'] == 'Yes' for row in selected)
    return {'employees': len(selected), 'groups': len({groups[row['EmployeeID']] for row in selected}),
            'departures': departures, 'stays': len(selected) - departures,
            'rate': departures / len(selected) if selected else None}


def analyse(records, groups, schema):
    fields = [name for name in schema['candidate_predictors'] if name not in SURVEY_FIELDS] + schema['personal_pending_review']
    result = {}
    for field in fields:
        values = [row[field] for row in records if row[field] is not None]
        summary = {'numeric': field in NUMERIC}
        if field in NUMERIC:
            boundaries = sorted(set(quantile(values, q) for q in (.25, .5, .75)))
            labels = [f'≤ {boundaries[0]:g}']
            labels += [f']{low:g}, {high:g}]' for low, high in zip(boundaries, boundaries[1:])]
            labels.append(f'> {boundaries[-1]:g}')
            buckets = [[] for _ in labels]
            for row in records:
                if row[field] is not None:
                    buckets[bisect_left(boundaries, row[field])].append(row)
            summary['boundaries'] = boundaries
            summary['unit'] = NUMERIC[field]
            summary['by_target'] = {}
            for target in ('No', 'Yes'):
                subset = [row for row in records if row['Attrition'] == target]
                observed = [row[field] for row in subset if row[field] is not None]
                summary['by_target'][target] = {
                    'available': len(observed), 'missing': len(subset) - len(observed),
                    **{name: quantile(observed, q) if observed else None
                       for name, q in [('minimum',0),('q1',.25),('median',.5),('q3',.75),('maximum',1)]}}
        else:
            labels = sorted(set(values))
            if field == 'BusinessTravel':
                labels = [value for value in ('Non-Travel','Travel_Rarely','Travel_Frequently') if value in labels]
            buckets = [[row for row in records if row[field] == value] for value in labels]
        summary['levels'] = [dict(label=str(label), **summarize(bucket, groups)) for label,bucket in zip(labels,buckets)]
        summary['levels'].append(dict(label='Manquant', **summarize([row for row in records if row[field] is None],groups)))
        if sum(item['employees'] for item in summary['levels']) != 3528 or sum(item['departures'] for item in summary['levels']) != 570:
            raise ValueError(f'Effectifs discordants — {field}')
        result[field] = summary
    return result


def plot_rates(result, baseline, destination):
    files = []
    for kind in (False, True):
        fields = [name for name, summary in result.items() if summary['numeric'] == kind]
        for start in range(0,len(fields),5):
            fig, axes = plt.subplots(3,2,figsize=(17,15),layout='constrained')
            selected_fields = fields[start:start+5]
            for axis, field in zip(axes.flat,selected_fields):
                levels = [item for item in result[field]['levels'] if item['employees']]
                labels = [item['label'] for item in levels]
                bars = axis.barh(labels,[100*item['rate'] for item in levels],color='#287889')
                axis.bar_label(bars,labels=[f'{100*item["rate"]:.1f} % ({item["departures"]}/{item["employees"]})' for item in levels],padding=4,fontsize=9)
                axis.invert_yaxis()
                axis.axvline(baseline*100,color='#c26037',linestyle='--')
                axis.set_xlim(0,60)
                axis.set_xlabel('Taux de départ (%)')
                axis.set_title(field + (f' · {result[field]["unit"]}' if kind else ''))
                axis.spines[['top','right']].set_visible(False)
            for axis in list(axes.flat)[len(selected_fields):]:
                axis.set_visible(False)
            fig.suptitle(f'Caractéristiques RH et départs · développement, n = 3 528\nPointillés = taux global {100*baseline:.2f} % · étiquettes = départs/effectif',fontsize=15)
            filename=f'rh-departs-{"numeriques" if kind else "categories"}-{start//5+1}.png'
            fig.savefig(destination/filename,dpi=130,bbox_inches='tight')
            plt.close(fig)
            files.append(filename)
    return files


def main():
    records,groups,_,schema,checks=load_development()
    result=analyse(records,groups,schema)
    destination=ROOT/'docs/figures/phase-05'
    destination.mkdir(parents=True,exist_ok=True)
    baseline=checks['departures']/checks['employees']
    files=plot_rates(result,baseline,destination)
    lines=['# Caractéristiques professionnelles et départs · Phase 5, tâche 4','',
           'Analyse du 4 décembre 2026 sur les 3 528 salariés du développement, dont 570 départs (16,1565 %), répartis en 1 176 groupes. Les 16 caractéristiques RH candidates et les trois variables personnelles descriptives sont examinées.','',
           '## Méthode de regroupement','',
           'Les mesures numériques sont regroupées aux quartiles du développement calculés sur les valeurs observées, indépendamment de la cible. Les bornes répétées sont fusionnées. Chaque intervalle est ouvert à gauche et fermé à droite, avec une première classe incluant toutes les valeurs jusqu’à la première borne et une dernière au-delà de la dernière borne. Les ex æquo restent ensemble. Les classes vides ont un taux non calculable. Les bornes exactes figurent dans le résultat JSON local. Les non-réponses sont présentées séparément.','',
           'Les quartiles des distributions par cible utilisent la même interpolation linéaire que la tâche 2. Les groupes représentés peuvent apparaître dans plusieurs catégories. Les écarts de taux sont exprimés en points par rapport au taux global du développement.','']
    for field, summary in result.items():
        lines += [f'## {field}', '']
        if summary['numeric']:
            lines += [f'Unité — {summary["unit"]}.', '',
                      '| Issue | Disponibles | Manquants | Min | Q1 | Médiane | Q3 | Max |',
                      '|---|---:|---:|---:|---:|---:|---:|---:|']
            for target,stats in summary['by_target'].items():
                numbers=[f'{stats[key]:.3f}'.rstrip('0').rstrip('.') for key in ('minimum','q1','median','q3','maximum')]
                label='Départ' if target=='Yes' else 'Maintien'
                lines.append(f'| {label} | {stats["available"]} | {stats["missing"]} | '+' | '.join(numbers)+' |')
            lines.append('')
        lines += ['| Modalité ou intervalle | Salariés | Groupes | Départs | Maintiens | Taux | Écart global (points) |','|---|---:|---:|---:|---:|---:|---:|']
        for item in summary['levels']:
            rate=f'{100*item["rate"]:.2f} %' if item['rate'] is not None else 'Non calculable'
            delta=f'{100*(item["rate"]-baseline):+.2f}' if item['rate'] is not None else 'Non calculable'
            lines.append(f'| {item["label"]} | {item["employees"]} | {item["groups"]} | {item["departures"]} | {item["stays"]} | {rate} | {delta} |')
        observed=[item for item in summary['levels'] if item['employees'] and item['label']!='Manquant']
        low=min(observed,key=lambda item:item['rate'])
        high=max(observed,key=lambda item:item['rate'])
        lines += ['',f'Le taux observé va de {100*low["rate"]:.2f} % pour « {low["label"]} » ({low["departures"]}/{low["employees"]}) à {100*high["rate"]:.2f} % pour « {high["label"]} » ({high["departures"]}/{high["employees"]}), soit un écart descriptif de {100*(high["rate"]-low["rate"]):.2f} points.','']
    lines += ['## Lecture des résultats et hypothèses', '',
              'Les déplacements fréquents présentent 168 départs sur 642 salariés (26,17 %), contre 24 sur 369 sans déplacement (6,50 %). Cette association motive l’examen de l’organisation des déplacements en tenant compte des métiers et de l’ancienneté.', '',
              'Les salariés ayant au plus trois ans d’ancienneté comptent 288 départs sur 1 113 (25,88 %), contre 42 sur 582 au-delà de dix ans (7,22 %). Une hypothèse à examiner concerne l’intégration et les premières années dans l’entreprise, avec l’âge et l’expérience comme facteurs de contexte.', '',
              'Le salaire médian est de 49 430 roupies parmi les départs et de 48 640 parmi les maintiens. Les taux par tranche salariale ne suivent pas une progression régulière. Les niveaux hiérarchiques présentent aussi des écarts sans progression régulière. Ces observations invitent à examiner les relations conjointes avant de proposer une interprétation sur la rémunération ou la hiérarchie.', '',
              'Le domaine d’études Human Resources présente 21 départs sur 66 salariés, soit 22 groupes. Le département Human Resources compte 42 départs sur 156 salariés, soit 52 groupes. Ces variables décrivent des réalités différentes et leurs effectifs doivent accompagner toute comparaison. Les cinq valeurs manquantes de TotalWorkingYears correspondent à un seul départ, ce qui limite leur interprétation.', '',
              'Les taux sont de 15,24 % pour Female et 16,76 % pour Male. Les célibataires présentent 26,58 % (291/1 095), contre 12,38 % pour Married et 9,71 % pour Divorced. L’âge médian est de 32 ans chez les départs et de 36 ans chez les maintiens. Ces écarts descriptifs peuvent refléter l’ancienneté, le métier ou d’autres facteurs, et servent à préparer l’examen des biais.', '',
              '## Figures','']
    for filename in files:
        lines += [f'![Caractéristiques RH et départs](figures/phase-05/{filename})','']
    lines += ['## Interprétation et limites','',
              'Les écarts présentés sont des associations marginales, sensibles à la composition des catégories et aux regroupements retenus. Les extrêmes de chaque tableau sont choisis descriptivement après observation et ne prouvent pas une différence statistiquement établie. Les croisements de tâche 6 pourront préciser certains facteurs de confusion.','',
              'Age, Gender et MaritalStatus ont ici un rôle descriptif pour préparer l’examen des biais. Leur usage prédictif reste soumis à l’arbitrage du protocole. Les profils répétés limitent l’indépendance des observations. Les catégories à faibles effectifs ou peu de groupes demandent de la prudence. Les comparaisons sont exploratoires et ne permettent pas d’établir l’effet causal d’une action RH.','',
              'Les réserves du dictionnaire restent applicables, notamment YearsSinceLastPromotion (promotion ou augmentation individuelle), TrainingTimesLastYear (jours selon le sujet), NumCompaniesWorked et StockOptionLevel.','',
              'Reproduction avec `.venv/bin/python scripts/analyser_caracteristiques.py`. Les distributions et taux utilisent exclusivement le développement.']
    (ROOT/'docs/caracteristiques-departs.md').write_text('\n'.join(lines)+'\n')
    (ROOT/'data/exploration/caracteristiques_departs.json').write_text(json.dumps({'checks':checks,'fields':result,'figures':files},ensure_ascii=False,indent=2)+'\n')
    print(f'{len(result)} champs analysés, {len(files)} figures, effectifs réconciliés.')
    for field in ('BusinessTravel','YearsAtCompany','Gender','MaritalStatus'):
        print(field,[(item['label'],item['employees'],round(100*item['rate'],2) if item['rate'] is not None else None) for item in result[field]['levels']])


if __name__ == '__main__':
    main()
