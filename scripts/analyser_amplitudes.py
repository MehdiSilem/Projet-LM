"""Explore les amplitudes, les départs et les enquêtes sur le développement."""
import json
from bisect import bisect_left
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

from cadre_exploration import load_development, ROOT
from decrire_developpement import quantile
from analyser_caracteristiques import summarize

SURVEYS = {'EnvironmentSatisfaction': 'Satisfaction de l’environnement',
           'JobSatisfaction': 'Satisfaction au travail',
           'WorkLifeBalance': 'Équilibre de vie'}


def describe_subset(rows, groups):
    summary = summarize(rows, groups)
    for field in ('AmplitudeMoyenneHeures', 'JoursPointes', 'CouverturePointages'):
        values = [row[field] for row in rows if row[field] is not None]
        summary[field] = {'available': len(values), 'missing': len(rows)-len(values),
                          **{name: quantile(values, q) if values else None for name,q in
                             [('minimum',0),('q1',.25),('median',.5),('q3',.75),('maximum',1)]}}
    return summary


def analyse(rows, groups):
    boundaries = sorted(set(quantile([row['AmplitudeMoyenneHeures'] for row in rows
                                     if row['AmplitudeMoyenneHeures'] is not None],q) for q in (.25,.5,.75)))
    labels = [f'≤ {boundaries[0]:.4f}'] + [f']{low:.4f}, {high:.4f}]' for low,high in zip(boundaries,boundaries[1:])] + [f'> {boundaries[-1]:.4f}']
    levels = []
    for index,label in enumerate(labels):
        selected = [row for row in rows if row['AmplitudeMoyenneHeures'] is not None and bisect_left(boundaries,row['AmplitudeMoyenneHeures'])==index]
        levels.append(dict(label=label, **describe_subset(selected,groups)))
    levels.append(dict(label='Manquant', **describe_subset([row for row in rows if row['AmplitudeMoyenneHeures'] is None],groups)))
    surveys = {field: [dict(level=level, **describe_subset([row for row in rows if row[field]==level],groups))
                       for level in [1,2,3,4,None]] for field in SURVEYS}
    for collection in [levels,*surveys.values()]:
        if sum(item['employees'] for item in collection)!=3528 or sum(item['departures'] for item in collection)!=570:
            raise ValueError('Effectifs discordants')
    return {'overall': describe_subset(rows,groups),
            'by_target': {target:describe_subset([row for row in rows if row['Attrition']==target],groups) for target in ('No','Yes')},
            'boundaries': boundaries, 'amplitude_levels': levels, 'surveys': surveys,
            'valid_pairs': sum(row['JoursPointes'] for row in rows)}


def main():
    rows,groups,_,_,checks=load_development()
    result=analyse(rows,groups)
    destination=ROOT/'docs/figures/phase-05'
    destination.mkdir(parents=True,exist_ok=True)
    fig,axes=plt.subplots(1,3,figsize=(17,6),layout='constrained')
    for axis,field,title in zip(axes[:2],['AmplitudeMoyenneHeures','CouverturePointages'],['Amplitude moyenne (heures)','Couverture des pointages (proportion)']):
        values=[[row[field] for row in rows if row['Attrition']==target and row[field] is not None] for target in ('No','Yes')]
        axis.boxplot(values,tick_labels=['Maintien\nn = 2 958','Départ\nn = 570'],showfliers=True)
        axis.set_ylabel(title);axis.set_title(title)
    levels=[item for item in result['amplitude_levels'] if item['employees']]
    bars=axes[2].bar(range(1,len(levels)+1),[100*item['rate'] for item in levels],color='#287889')
    axes[2].bar_label(bars,labels=[f'{100*x["rate"]:.1f} %\n{x["departures"]}/{x["employees"]}' for x in levels],padding=4)
    axes[2].axhline(100*result['overall']['rate'],color='#c26037',linestyle='--')
    axes[2].set_ylim(0,100);axes[2].set_xticks(range(1,len(levels)+1),['Q'+str(i) for i in range(1,len(levels)+1)])
    axes[2].set_ylabel('Taux de départ (%)');axes[2].set_xlabel('Classes croissantes d’amplitude');axes[2].set_title('Départs par classe de quartiles')
    fig.suptitle('Amplitudes et départs · développement, n = 3 528',fontsize=16)
    fig.savefig(destination/'amplitudes-departs.png',dpi=150,bbox_inches='tight');plt.close(fig)
    fig,axes=plt.subplots(1,3,figsize=(17,6),layout='constrained')
    for axis,(field,levels) in zip(axes,result['surveys'].items()):
        present=[x for x in levels if x['employees']]
        medians=[x['AmplitudeMoyenneHeures']['median'] for x in present]
        errors=[[x['AmplitudeMoyenneHeures']['median']-x['AmplitudeMoyenneHeures']['q1'] for x in present],
                [x['AmplitudeMoyenneHeures']['q3']-x['AmplitudeMoyenneHeures']['median'] for x in present]]
        axis.errorbar(range(len(present)),medians,yerr=errors,fmt='o',capsize=5,color='#287889')
        axis.set_xticks(range(len(present)),[f'{x["level"] if x["level"] is not None else "NA"}\nn={x["employees"]}' for x in present])
        axis.set_ylim(5.5,11.5);axis.set_ylabel('Amplitude moyenne individuelle (heures)')
        axis.set_title(SURVEYS[field]);axis.set_xlabel('Niveau de réponse')
    fig.suptitle('Amplitude selon les enquêtes · médiane et intervalle Q1–Q3\nDéveloppement · NA = réponse manquante',fontsize=15)
    fig.savefig(destination/'amplitudes-enquetes.png',dpi=150,bbox_inches='tight');plt.close(fig)
    lines=['# Amplitudes de présence · Phase 5, tâche 5','',
           'Analyse du 4 décembre 2026 sur les 3 528 salariés du développement, répartis en 1 176 groupes. Les indicateurs individuels donnent le même poids à chaque salarié.','',
           '## Distributions selon la cible','',
           '| Mesure | Population | Disponibles | Manquants | Min | Q1 | Médiane | Q3 | Max |',
           '|---|---|---:|---:|---:|---:|---:|---:|---:|']
    for field in ('AmplitudeMoyenneHeures','JoursPointes','CouverturePointages'):
        for target,summary in result['by_target'].items():
            stats=summary[field]
            values=[f'{stats[key]:.4f}' for key in ('minimum','q1','median','q3','maximum')]
            label='Départ' if target=='Yes' else 'Maintien'
            lines.append(f'| {field} | {label} | {stats["available"]} | {stats["missing"]} | '+' | '.join(values)+' |')
    lines += ['',f'Le développement totalise {result["valid_pairs"]} paires valides. La couverture est JoursPointes / 249 selon la définition fixée en phase 3. Les 3 528 amplitudes individuelles sont disponibles.','',
              '## Départs par classe d’amplitude','',
              'Les bornes sont les quartiles calculés sur le développement sans utiliser la cible. Les intervalles sont ouverts à gauche et fermés à droite, avec inclusion des valeurs inférieures dans la première classe. Les bornes répétées sont fusionnées, les ex æquo restent ensemble. Les valeurs exactes sont enregistrées dans le JSON local et les libellés sont arrondis à quatre décimales.','',
              '| Classe (heures) | Salariés | Groupes | Départs | Maintiens | Taux | Écart global (points) |',
              '|---|---:|---:|---:|---:|---:|---:|']
    for item in result['amplitude_levels']:
        rate='Non calculable' if item['rate'] is None else f'{100*item["rate"]:.2f} %'
        delta='Non calculable' if item['rate'] is None else f'{100*(item["rate"]-result["overall"]["rate"]):+.2f}'
        lines.append(f'| {item["label"]} | {item["employees"]} | {item["groups"]} | {item["departures"]} | {item["stays"]} | {rate} | {delta} |')
    for field,levels in result['surveys'].items():
        lines += ['',f'## Amplitude et {SURVEYS[field].lower()}','',
                  '| Niveau | Salariés | Groupes | Amplitudes manquantes | Q1 (h) | Médiane (h) | Q3 (h) | Couverture médiane |',
                  '|---|---:|---:|---:|---:|---:|---:|---:|']
        for item in levels:
            stats=item['AmplitudeMoyenneHeures']
            values=[f'{stats[key]:.4f}' if stats[key] is not None else 'Non calculable' for key in ('q1','median','q3')]
            label='Manquant' if item['level'] is None else str(item['level'])
            coverage=item['CouverturePointages']['median']
            coverage=f'{coverage:.4f}' if coverage is not None else 'Non calculable'
            lines.append(f'| {label} | {item["employees"]} | {item["groups"]} | {stats["missing"]} | '+' | '.join(values)+f' | {coverage} |')
    lines += ['', '## Lecture des associations', '',
              'La médiane des amplitudes individuelles est de 8,1522 heures chez les salariés partis, contre 7,3190 heures chez les maintiens, soit environ 50 minutes d’écart. La classe supérieure à 8,3499 heures compte 270 départs sur 882 salariés (30,61 %). Les trois classes précédentes présentent respectivement 10,66 %, 8,73 % et 14,63 %. Ces observations motivent la comparaison des modèles avec et sans horaires prévue au protocole.', '',
              'La couverture médiane est de 237 jours sur 249 chez les départs et de 236 sur 249 chez les maintiens. Tous les salariés du développement disposent d’une amplitude moyenne. Les différences de disponibilité sont décrites avec les distributions et pourront être examinées comme facteur de contexte.', '',
              'Les médianes d’amplitude selon les niveaux renseignés de satisfaction et d’équilibre de vie sont proches visuellement et les intervalles interquartiles se recouvrent largement. Les tableaux ne montrent pas de progression régulière des médianes avec les niveaux. Une association entre amplitude et départ peut donc coexister avec ces différences descriptives limitées entre niveaux d’enquête. Les non-réponses portent sur 19, 18 ou 26 salariés et demandent une interprétation prudente.', '',
              '## Figures','', '![Amplitudes et départs](figures/phase-05/amplitudes-departs.png)','',
              '![Amplitudes et enquêtes](figures/phase-05/amplitudes-enquetes.png)','',
              '## Interprétation et limites','',
              'Les boxplots représentent médiane, quartiles et moustaches à 1,5 fois l’écart interquartile, avec les points au-delà. Les barres verticales des graphiques par niveau représentent Q1–Q3, avec la médiane au centre. Les taux décrivent les départs au sein de chaque classe. Les groupes peuvent être présents dans plusieurs classes car les amplitudes diffèrent entre leurs membres.','',
              'Une amplitude mesure la présence entre deux badgeages et peut inclure des pauses. La référence contractuelle de 8 heures conserve son rôle contextuel. Les causes des jours sans observation, le fuseau et les conventions de nuit restent inconnus. La couverture décrit la disponibilité des pointages et ne permet pas de déduire une absence injustifiée.','',
              'Les associations restent marginales, avec des facteurs possibles tels que métier, ancienneté et organisation du travail. Les petits effectifs de non-réponse et la répétition des profils limitent les conclusions. L’apport prédictif des horaires sera mesuré sur les mêmes plis que la variante sans horaires en phase 6. Leur usage final reste soumis à l’arbitrage éthique prévu au protocole.','',
              'Reproduction avec `.venv/bin/python scripts/analyser_amplitudes.py`. Les empreintes et le filtrage development sont contrôlés par le chargeur commun.']
    (ROOT/'docs/amplitudes-departs.md').write_text('\n'.join(lines)+'\n')
    (ROOT/'data/exploration/amplitudes_departs.json').write_text(json.dumps({'checks':checks,**result},ensure_ascii=False,indent=2)+'\n')
    print('Médianes par cible', {k:v['AmplitudeMoyenneHeures']['median'] for k,v in result['by_target'].items()})
    print('Classes',[(x['label'],x['employees'],x['departures'],x['rate']) for x in result['amplitude_levels']])
    print('Paires valides',result['valid_pairs'])


if __name__ == '__main__':
    main()
