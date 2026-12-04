"""Compare les essais enregistrés, sans ajustement ni optimisation de seuil."""
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from cadre_exploration import ROOT
from evaluer_logistique import grid as logistic_grid
from evaluer_foret import grid as forest_grid

TOL=1e-6


def tie_key(run):
    c=run['configuration']
    parameters=(c['C'],c['class_weight'] is not None) if c['family']=='logistic' else (c['max_depth'] is None,c['min_samples_leaf']!=5,c['class_weight'] is not None)
    return (c['with_hours'],c['family']!='logistic',*parameters)


def rank(runs):
    pending=[r for r in runs if r['status']=='complete']
    ranked=[]
    while pending:
        best=max(r['summary']['ap_mean'] for r in pending)
        chosen=min((r for r in pending if best-r['summary']['ap_mean']<=TOL),key=tie_key)
        ranked.append(chosen);pending.remove(chosen)
    return ranked


def label(run):
    c=run['configuration'];weight='équilibrés' if c['class_weight'] else 'uniformes'
    return (f'Logistique C={c["C"]:g}' if c['family']=='logistic' else f'Forêt profondeur={c["max_depth"] or "∞"}, feuille={c["min_samples_leaf"]}')+f', {weight}'


def load_runs():
    runs=[]
    for name,grid in [('logistique',logistic_grid),('foret',forest_grid)]:
        index=json.loads((ROOT/f'data/modelisation/{name}.json').read_text())
        subset=[json.loads((ROOT/x['path']/'run.json').read_text()) for x in index]
        if [r['configuration'] for r in subset]!=grid(): raise ValueError('Inventaire de grille discordant')
        for item,run in zip(index,subset):
            if run['configuration_id']!=item['configuration_id'] or run['run_id']!=item['run_id']: raise ValueError('Référence de registre discordante')
            run['path']=item['path']
        runs+=subset
    if len({r['configuration_id'] for r in runs})!=28: raise ValueError('Configurations dupliquées')
    if any(r['checks']!=runs[0]['checks'] for r in runs): raise ValueError('Références différentes')
    return runs


def consolidate(runs):
    ranked=rank(runs)
    pairs=[]
    for without in runs:
        c=without['configuration']
        if c['with_hours']: continue
        expected=dict(c,with_hours=True)
        with_hours=next(r for r in runs if r['configuration']==expected)
        if without['status']!='complete' or with_hours['status']!='complete':
            pairs.append({'label':label(without),'status':'incomplete'});continue
        deltas=[b['metrics']['ap']-a['metrics']['ap'] for a,b in zip(without['folds'],with_hours['folds'])]
        if [f['fold'] for f in without['folds']]!=[1,2,3,4,5] or [f['fold'] for f in with_hours['folds']]!=[1,2,3,4,5]: raise ValueError('Ordre des plis invalide')
        pairs.append(dict(label=label(without),status='complete',without_id=without['configuration_id'],with_id=with_hours['configuration_id'],deltas=deltas,mean=float(np.mean(deltas)),std=float(np.std(deltas)),minimum=min(deltas),maximum=max(deltas),positive_folds=sum(x>0 for x in deltas)))
    winners=[]
    for family in ('logistic','forest'):
        for hours in (False,True):
            candidates=rank([r for r in runs if r['configuration']['family']==family and r['configuration']['with_hours']==hours])
            if candidates: winners.append(candidates[0]['configuration_id'])
    return dict(ranking=[r['configuration_id'] for r in ranked],pairs=pairs,winners=winners,
                complete=len(ranked),incomplete=len(runs)-len(ranked),
                fit_seconds=sum(f.get('fit_seconds',0) for r in runs for f in r['folds']))


def main():
    runs=load_runs();result=consolidate(runs);byid={r['configuration_id']:r for r in runs}
    dest=ROOT/'docs/figures/phase-06';dest.mkdir(parents=True,exist_ok=True)
    ranked=[byid[i] for i in result['ranking']]
    fig,ax=plt.subplots(figsize=(13,11),layout='constrained')
    names=[label(r)+(' · avec horaires' if r['configuration']['with_hours'] else ' · sans horaires') for r in ranked]
    means=[r['summary']['ap_mean'] for r in ranked]
    ax.barh(range(len(ranked)),means,color=['#287889' if r['configuration']['with_hours'] else '#8b9094' for r in ranked])
    ax.errorbar(means,range(len(ranked)),xerr=[[r['summary']['ap_mean']-r['summary']['ap_min'] for r in ranked],[r['summary']['ap_max']-r['summary']['ap_mean'] for r in ranked]],fmt='none',ecolor='#222222',capsize=2)
    baseline=np.mean([f['metrics']['departures']/f['metrics']['employees'] for f in ranked[0]['folds']])
    ax.axvline(baseline,color='#c26037',linestyle='--',label=f'Référence {baseline:.3f}')
    ax.set_yticks(range(len(names)),names,fontsize=8);ax.invert_yaxis();ax.set_xlim(0,min(1.,max(r['summary']['ap_max'] for r in ranked)+.03))
    ax.set_xlabel('AP moyenne · segments = minimum–maximum des cinq plis');ax.legend()
    ax.set_title('Comparaison des 28 configurations · développement\nSegments descriptifs, sans intervalle de confiance')
    fig.savefig(dest/'comparaison-ap.png',dpi=140);plt.close(fig)
    pairs=[p for p in result['pairs'] if p['status']=='complete']
    fig,ax=plt.subplots(figsize=(12,7),layout='constrained')
    values=np.array([p['deltas'] for p in pairs])*100
    maximum=max(abs(values.min()),abs(values.max()))
    im=ax.imshow(values,cmap='RdBu',vmin=-maximum,vmax=maximum,aspect='auto')
    ax.set_yticks(range(len(pairs)),[p['label'] for p in pairs],fontsize=9);ax.set_xticks(range(5),['Pli '+str(i) for i in range(1,6)])
    for i in range(len(pairs)):
        for j in range(5): ax.text(j,i,f'{values[i,j]:+.2f}',ha='center',va='center',fontsize=8,color='white' if abs(values[i,j])>.65*maximum else 'black')
    fig.colorbar(im,ax=ax,label='Différence d’AP × 100')
    ax.set_title('Apport des horaires à hyperparamètres identiques\nAP avec horaires − AP sans horaires, par pli')
    fig.savefig(dest/'apport-horaires.png',dpi=140);plt.close(fig)
    lines=['# Comparaison des modèles · Phase 6, tâche 6','',
           'Analyse du 4 décembre 2026 à partir des essais enregistrés. Aucun nouvel ajustement et aucune optimisation de seuil. Les 3 528 salariés du développement et les cinq plis sont identiques pour les deux variantes.','',
           f'{result["complete"]}/28 configurations complètes, {result["incomplete"]} incomplète(s). Temps cumulé d’ajustement des pipelines : {result["fit_seconds"]:.3f} secondes. Ce temps inclut les prétraitements, exclut prédictions et vérifications, et dépend de la machine.','',
           '## Classement technique','',
           'Classement selon l’AP moyenne. À 0,000001 du maximum restant, départage par absence d’horaires, régression logistique, puis ordre de grille fixé. La tolérance est numérique. L’AP hors pli est complémentaire. Écart-type descriptif avec diviseur 5.','',
           '| Rang | Configuration | Horaires | AP1 | AP2 | AP3 | AP4 | AP5 | Moyenne | Écart-type | Min | Max | Gain référence | AP hors pli | Fit (s) |','|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    for i,r in enumerate(ranked,1):
        s=r['summary'];nums=[f['metrics']['ap'] for f in r['folds']]+[s[k] for k in ('ap_mean','ap_std','ap_min','ap_max','gain_mean')]+[s['oof']['ap']]
        lines.append(f'| {i} | {label(r)} | {"Oui" if r["configuration"]["with_hours"] else "Non"} | '+' | '.join(f'{x:.6f}' for x in nums)+f' | {sum(f["fit_seconds"] for f in r["folds"]):.3f} |')
    lines+=['','## Comparaisons appariées des horaires','',
            'Chaque ligne conserve modèle et hyperparamètres. Les différences portent sur les mêmes validations. La dispersion des cinq différences est descriptive, les plis dépendants ne constituent pas cinq expériences indépendantes.','',
            '| Réglage | Δ pli 1 | Δ pli 2 | Δ pli 3 | Δ pli 4 | Δ pli 5 | Δ moyenne | Écart-type | Plis positifs |','|---|---:|---:|---:|---:|---:|---:|---:|---:|']
    for p in pairs: lines.append('| '+p['label']+' | '+' | '.join(f'{v:+.6f}' for v in p['deltas']+[p['mean']])+f' | {p["std"]:.6f} | {p["positive_folds"]}/5 |')
    lines+=['','## Meilleurs réglages par famille et variante','',
            '| Configuration | Horaires | AP moyenne | Précision à 0,5 | Rappel | F1 | Alertes | Matrice [[TN, FP], [FN, TP]] |','|---|---|---:|---:|---:|---:|---:|---|']
    for identifier in result['winners']:
        r=byid[identifier];m=r['summary']['oof']
        lines.append(f'| {label(r)} | {"Oui" if r["configuration"]["with_hours"] else "Non"} | {r["summary"]["ap_mean"]:.6f} | {m["precision"]:.6f} | {m["recall"]:.6f} | {m["f1"]:.6f} | {m["alerts"]} | {m["confusion_matrix"]} |')
    lines+=['','Les conséquences à 0,5 sont descriptives. Les tableaux complets à ce seuil figurent dans les [résultats logistiques](resultats-logistique.md) et les [résultats des forêts](resultats-foret.md). Les règles de seuil restent celles de la phase 7.','', '## Constats et candidats','']
    for family in ('logistic','forest'):
        winners=[byid[i] for i in result['winners'] if byid[i]['configuration']['family']==family]
        a,b=winners
        same={k:v for k,v in a['configuration'].items() if k!='with_hours'}=={k:v for k,v in b['configuration'].items() if k!='with_hours'}
        lines += [f'Pour {family}, les meilleurs réglages sans et avec horaires ont des hyperparamètres {"identiques" if same else "différents"}. Leur différence d’AP moyenne est {b["summary"]["ap_mean"]-a["summary"]["ap_mean"]:+.6f}. Le budget est identique entre variantes de cette famille.','']
    for hours in (False,True):
        best=rank([r for r in runs if r['configuration']['with_hours']==hours])[0]
        lines += [f'Candidat technique {"avec" if hours else "sans"} horaires : **{label(best)}**, AP moyenne **{best["summary"]["ap_mean"]:.6f}**.','']
    lines += ['La variation entre plis accompagne le classement : une AP moyenne supérieure peut coexister avec une dispersion plus élevée. Les segments de la figure montrent les minimum et maximum observés. Les coûts ci-dessous sont ceux des séries initiales, à un processus, et ne constituent pas un benchmark entre machines.','']
    for family in ('logistic','forest'):
        subset=[r for r in runs if r['configuration']['family']==family]
        total=sum(f['fit_seconds'] for r in subset for f in r['folds'])
        lines += [f'Coût {family} : {len(subset)*5} ajustements, {total:.3f} s cumulées, soit {total/(len(subset)*5):.3f} s par ajustement en moyenne.','']
    lines += [f'Les {len(pairs)} comparaisons appariées présentent des gains moyens compris entre {min(p["mean"] for p in pairs):+.6f} et {max(p["mean"] for p in pairs):+.6f}. Au total, {sum(p["positive_folds"] for p in pairs)} différences sur {len(pairs)*5} sont positives. Ces différences ne constituent pas une preuve de significativité statistique.','',
              'Le candidat sans horaires reste la référence pour la décision finale. Le candidat avec horaires ne pourra le remplacer qu’après l’arbitrage éthique prévu au protocole. Aucun accord sur cet usage n’est déduit des gains observés.','',
              'Les scores ont servi à comparer plusieurs configurations sur un développement déjà exploré et peuvent donc être optimistes après sélection. Les données synthétiques, profils répétés, mesures corrélées et incertitudes de définition limitent la généralisation et l’interprétation causale. Le test réservé reste exclu.','',
              '## Figures','', '![Classement AP](figures/phase-06/comparaison-ap.png)','', '![Différences appariées](figures/phase-06/apport-horaires.png)','',
              '## Reproduction','', '```sh','.venv/bin/python scripts/comparer_modeles.py','.venv/bin/python scripts/verifier_comparaison.py','```','',
              'Les chemins des registres sources, le classement, les candidats et les différences exactes sont conservés dans data/modelisation/comparaison.json. Les prédictions individuelles restent locales. La tâche 7 réalisera la revue finale de phase.']
    (ROOT/'docs/comparaison-modeles.md').write_text('\n'.join(lines)+'\n')
    result['sources']=[dict(configuration_id=r['configuration_id'],run_id=r['run_id'],path=r['path']) for r in runs]
    (ROOT/'data/modelisation/comparaison.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
    print('28 configurations comparées, 14 paires, 4 meilleurs réglages par famille/variante.')
    print('Gains appariés :',min(p['mean'] for p in pairs),max(p['mean'] for p in pairs),' ; plis positifs :',sum(p['positive_folds'] for p in pairs))


if __name__=='__main__': main()
