"""Consolide les dépendances numériques et trois croisements avec l’ancienneté."""
import json
from bisect import bisect_left
from collections import defaultdict
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

from cadre_exploration import load_development, ROOT
from decrire_developpement import NUMERIC, quantile
from analyser_caracteristiques import summarize


def ranks(values):
    positions = defaultdict(list)
    for position, index in enumerate(sorted(range(len(values)), key=lambda index: values[index]), start=1):
        positions[values[index]].append(position)
    means = {value: sum(items)/len(items) for value, items in positions.items()}
    return np.array([means[value] for value in values])


def analyse(rows, groups):
    fields = [name for name in NUMERIC if name not in ('JoursPointes','CouverturePointages')]
    correlations = []
    for i, first in enumerate(fields):
        for second in fields[i+1:]:
            selected = [row for row in rows if row[first] is not None and row[second] is not None]
            x, y = ranks([row[first] for row in selected]), ranks([row[second] for row in selected])
            rho = float(np.corrcoef(x,y)[0,1]) if len(selected)>1 and np.std(x)>0 and np.std(y)>0 else None
            correlations.append({'first':first,'second':second,'employees':len(selected),
                                 'groups':len({groups[row['EmployeeID']] for row in selected}),'rho':rho})
    tenure_bounds=sorted(set(quantile([row['YearsAtCompany'] for row in rows],q) for q in (.25,.5,.75)))
    amplitude_bounds=sorted(set(quantile([row['AmplitudeMoyenneHeures'] for row in rows],q) for q in (.25,.5,.75)))
    specifications={
        'BusinessTravel':['Non-Travel','Travel_Rarely','Travel_Frequently'],
        'AmplitudeMoyenneHeures':['Q1','Q2','Q3','Q4'],
        'EnvironmentSatisfaction':['1','2','3','4','Manquant'],
    }
    crosses={}
    for field,levels in specifications.items():
        cells=[]
        for tenure in range(4):
            for level in levels:
                selected=[]
                for row in rows:
                    if bisect_left(tenure_bounds,row['YearsAtCompany'])!=tenure:
                        continue
                    value=row[field]
                    if field=='AmplitudeMoyenneHeures':
                        label='Q'+str(bisect_left(amplitude_bounds,value)+1)
                    else:
                        label='Manquant' if value is None else str(value)
                    if label==level:
                        selected.append(row)
                cells.append(dict(tenure_class=tenure+1,level=level,**summarize(selected,groups)))
        if sum(item['employees'] for item in cells)!=3528 or sum(item['departures'] for item in cells)!=570:
            raise ValueError(f'Croisement incohérent — {field}')
        crosses[field]={'levels':levels,'cells':cells}
    return {'numeric_fields':fields,'correlations':correlations,'tenure_boundaries':tenure_bounds,
            'amplitude_boundaries':amplitude_bounds,'crosses':crosses}


def main():
    rows,groups,_,_,checks=load_development()
    result=analyse(rows,groups)
    dest=ROOT/'docs/figures/phase-05'
    fields=result['numeric_fields']
    matrix=np.eye(len(fields))
    for item in result['correlations']:
        i,j=fields.index(item['first']),fields.index(item['second'])
        matrix[i,j]=matrix[j,i]=item['rho'] if item['rho'] is not None else np.nan
    fig,ax=plt.subplots(figsize=(13,11),layout='constrained')
    im=ax.imshow(matrix,vmin=-1,vmax=1,cmap='RdBu_r')
    ax.set_xticks(range(len(fields)),fields,rotation=55,ha='right')
    ax.set_yticks(range(len(fields)),fields)
    for i in range(len(fields)):
        for j in range(len(fields)):
            ax.text(j,i,f'{matrix[i,j]:.2f}',ha='center',va='center',fontsize=8,color='white' if abs(matrix[i,j])>.6 else 'black')
    fig.colorbar(im,ax=ax,label='Corrélation de Spearman')
    ax.set_title('Dépendances entre mesures · développement\nEffectifs disponibles par paire dans le rapport')
    fig.savefig(dest/'correlations-developpement.png',dpi=140,bbox_inches='tight');plt.close(fig)
    fig,axes=plt.subplots(1,3,figsize=(19,7),layout='constrained')
    titles=['Déplacements','Amplitude moyenne','Satisfaction de l’environnement']
    for ax,(field,cross),title in zip(axes,result['crosses'].items(),titles):
        values=np.array([item['rate'] if item['rate'] is not None else np.nan for item in cross['cells']]).reshape(4,len(cross['levels']))
        im=ax.imshow(values*100,vmin=0,vmax=70,cmap='YlOrRd',aspect='auto')
        ax.set_xticks(range(len(cross['levels'])),cross['levels'],rotation=35,ha='right')
        ax.set_yticks(range(4),['≤ 3 ans',']3, 5] ans',']5, 10] ans','> 10 ans'])
        ax.set_ylabel('Ancienneté');ax.set_title(title)
        for item in cross['cells']:
            rate=item['rate'];text='Vide' if rate is None else f'{100*rate:.1f} %\n{item["departures"]}/{item["employees"]}'
            if 0<item['employees']<30: text+=' *'
            ax.text(cross['levels'].index(item['level']),item['tenure_class']-1,text,ha='center',va='center',fontsize=9,color='white' if rate is not None and rate>.45 else 'black')
    fig.colorbar(im,ax=axes,label='Taux de départ (%)')
    fig.suptitle('Croisements sur le développement · étiquettes = départs/effectif\n* Moins de 30 salariés · classes d’amplitude définies dans le rapport',fontsize=14)
    fig.savefig(dest/'croisements-anciennete.png',dpi=140,bbox_inches='tight');plt.close(fig)
    lines=['# Consolidation de l’exploration · Phase 5, tâche 6','',
           'Analyse du 4 décembre 2026 sur les 3 528 salariés et 1 176 groupes du développement. Les trois croisements ont été choisis avant leur calcul pour examiner le contexte d’ancienneté des associations observées sur déplacements, amplitude et satisfaction de l’environnement.','',
           '## Dépendances entre mesures','',
           'Les corrélations de Spearman sont calculées sur les rangs, avec rang moyen pour les ex æquo et exclusion des valeurs manquantes paire par paire. La cible, les identifiants, les codes catégoriels et les contrôles de couverture sont exclus de la matrice. Age conserve un rôle descriptif. Une corrélation élevée peut signaler une information commune entre mesures. Les coefficients sont descriptifs et leur incertitude dépend notamment des groupes de profils.','',
           '| Mesure 1 | Mesure 2 | Salariés disponibles | Groupes | Spearman |','|---|---|---:|---:|---:|']
    for item in result['correlations']:
        lines.append(f'| {item["first"]} | {item["second"]} | {item["employees"]} | {item["groups"]} | {item["rho"]:.4f} |')
    lines += ['', '## Croisements avec l’ancienneté','',
              'Les classes d’ancienneté utilisent les bornes 3, 5 et 10 ans, déjà fixées à la tâche 4. Les quartiles d’amplitude utilisent les bornes de tâche 5, conservées exactement dans le JSON. Les intervalles sont ouverts à gauche et fermés à droite avec inclusion des valeurs inférieures dans la première classe. Les ex æquo restent ensemble.','',
              'Le repère de moins de 30 salariés est choisi pour signaler visuellement des petits effectifs. Il ne garantit aucune précision au-dessus de ce seuil. Les nombres de groupes sont aussi indiqués. Des membres d’un groupe peuvent appartenir à des niveaux différents de satisfaction ou d’amplitude.']
    for field,cross in result['crosses'].items():
        lines += ['',f'### {field}','', '| Classe ancienneté | Niveau | Salariés | Groupes | Départs | Maintiens | Taux |','|---|---|---:|---:|---:|---:|---:|']
        for item in cross['cells']:
            rate='Non calculable' if item['rate'] is None else f'{100*item["rate"]:.2f} %'
            lines.append(f'| {item["tenure_class"]} | {item["level"]} | {item["employees"]} | {item["groups"]} | {item["departures"]} | {item["stays"]} | {rate} |')
    lines += ['', '## Figures','', '![Corrélations](figures/phase-05/correlations-developpement.png)','',
              '![Croisements](figures/phase-05/croisements-anciennete.png)','',
              '## Limites communes','',
              'Ces analyses sont exploratoires sur une cohorte synthétique. Les tableaux conditionnent une association sur des classes d’ancienneté, avec un ajustement partiel du contexte. Les facteurs possibles tels que métier, âge et expérience restent à considérer. Les comparaisons multiples et leur sélection après exploration limitent toute conclusion confirmatoire. Les profils répétés réduisent l’indépendance des observations.','',
              'Les hypothèses métier demanderont une évaluation terrain pour établir des effets causaux. Les définitions ambiguës du dictionnaire restent applicables. Les coûts RH et l’arbitrage éthique sur les horaires restent ouverts. La grille de modèles, les variantes et les partitions de phase 4 constituent le protocole de référence pour la suite.','',
              'Reproduction avec `.venv/bin/python scripts/consolider_exploration.py`. Les effectifs de chaque croisement totalisent 3 528 salariés et 570 départs.']
    synthesis = """## Synthèse hiérarchisée des constats

La priorité exprime l’intérêt d’une vérification future au regard des écarts et des effectifs. Elle ne constitue ni un classement causal ni une importance prédictive mesurée.

| Priorité et question métier | Observation chiffrée | Preuve et figure | Limite | Hypothèse à vérifier |
|---|---|---|---|---|
| 1 · Les déplacements fréquents sont-ils associés aux départs selon l’ancienneté ? | À ≤ 3 ans : 99/204 départs (48,53 %) pour les déplacements fréquents contre 174/780 (22,31 %) pour les rares. À > 10 ans : 9/105 (8,57 %) contre 33/405 (8,15 %). | Tableau BusinessTravel et [croisements](figures/phase-05/croisements-anciennete.png). | Groupes de profils et métiers différents. Les taux nuls chez certains non-voyageurs ne prouvent pas un risque nul. | Examiner si le contexte d’ancienneté contribue à l’association avec les déplacements. Toute action RH demande une validation terrain. |
| 1 · L’amplitude apporte-t-elle une information complémentaire ? | À ≤ 3 ans : Q4 150/315 (47,62 %) contre Q1 42/271 (15,50 %). À > 10 ans : Q4 12/138 (8,70 %) contre Q1 15/183 (8,20 %). | Tableau AmplitudeMoyenneHeures et [croisements](figures/phase-05/croisements-anciennete.png). | Association variable selon l’ancienneté. Les badgeages mesurent une amplitude de présence et leur usage reste soumis à l’arbitrage éthique. | Évaluer les variantes avec et sans horaires déjà prévues au protocole. |
| 1 · Une faible satisfaction de l’environnement accompagne-t-elle davantage de départs ? | Niveau 1 supérieur au niveau 4 dans les quatre classes. À ≤ 3 ans : 85/250 (34,00 %) contre 71/337 (21,07 %). À > 10 ans : 15/105 (14,29 %) contre 9/173 (5,20 %). | Tableau EnvironmentSatisfaction et [croisements](figures/phase-05/croisements-anciennete.png). | Les niveaux intermédiaires ne suivent pas toujours un gradient. Les non-réponses par classe ne concernent que 1 à 9 salariés. | Examiner l’apport conjoint des enquêtes et du contexte professionnel. |
| 2 · Les mesures d’expérience apportent-elles des informations communes ? | Spearman ancienneté/temps avec le manager = 0,8414 sur 3 528 salariés. Expérience totale/ancienneté = 0,6063 sur 3 523. | Table des coefficients et [matrice](figures/phase-05/correlations-developpement.png). | Information partagée possible, sans équivalence des mesures. Les importances individuelles pourront se répartir entre variables. | Interpréter conjointement les mesures corrélées lors de l’explication des modèles. |
| 2 · Quelles autres enquêtes méritent une vérification ? | Satisfaction du poste : 158/678 départs (23,30 %) au niveau 1 contre 135/1 068 (12,64 %) au niveau 4. Équilibre de vie : 51/182 (28,02 %) au niveau 1 contre 51/355 (14,37 %) au niveau 4. | [Rapport enquêtes](enquetes-departs.md) et [figure](figures/phase-05/enquetes-departs.png). | Comparaisons marginales, non ajustées sur les autres facteurs. | Vérifier leur apport prédictif conjoint dans les modèles prévus. |
| 3 · Quels constats restent faibles ou sans tendance simple ? | Performance : 468/2 955 (15,84 %) au niveau 3 contre 102/573 (17,80 %) au niveau 4. Implication : 20 % aux niveaux 1 et 4, contre 15,28 % au niveau 3. | [Rapport enquêtes](enquetes-departs.md) et [figure](figures/phase-05/enquetes-departs.png). | Niveaux 1 et 2 de performance absents. Aucune preuve d’absence d’effet. | Conserver ces variables selon le protocole et vérifier leur apport conjoint. |
| 3 · L’amplitude est-elle un substitut évident de l’insatisfaction ? | Les médianes par niveau d’enquête restent proches et les intervalles interquartiles se recouvrent. Spearman amplitude/ancienneté = −0,0393 sur 3 528 salariés. | [Analyse des amplitudes](amplitudes-departs.md), [figure des enquêtes](figures/phase-05/amplitudes-enquetes.png) et matrice. | Un faible coefficient monotone ou des distributions proches peuvent masquer des relations complexes. | Évaluer un éventuel apport complémentaire sans assimiler amplitude et insatisfaction. |

## Décisions pour la suite

Aucune modification de la grille, des variables candidates, des partitions ou du critère de sélection de phase 4 n’est proposée à cette étape. Les croisements restent descriptifs et ne deviennent pas de nouvelles variables du pipeline. Les variables personnelles restent réservées à la description et à l’audit des biais selon le protocole. Les constats faibles restent consignés pour éviter une sélection fondée uniquement sur les écarts les plus visibles.

Les 3 528 salariés correspondent à 1 176 groupes de profils répétés. Les effectifs salariés ne représentent donc pas autant d’observations indépendantes. Les groupes peuvent traverser plusieurs catégories d’amplitude ou d’enquête : leurs nombres par cellule ne s’additionnent pas nécessairement. Aucun intervalle de confiance ni test de significativité n’est calculé ici. Une telle extension devrait respecter les groupes et la multiplicité des comparaisons.

"""
    lines[4:4] = synthesis.splitlines() + ['']
    (ROOT/'docs/consolidation-exploration.md').write_text('\n'.join(lines)+'\n')
    (ROOT/'data/exploration/consolidation_exploration.json').write_text(json.dumps({'checks':checks,**result},ensure_ascii=False,indent=2,allow_nan=False)+'\n')
    print('Corrélations les plus élevées',sorted(result['correlations'],key=lambda x:abs(x['rho']),reverse=True)[:4])
    for field,cross in result['crosses'].items():
        print(field,[(x['tenure_class'],x['level'],x['employees'],round(100*x['rate'],1) if x['rate'] is not None else None) for x in cross['cells']])


if __name__ == '__main__':
    main()
