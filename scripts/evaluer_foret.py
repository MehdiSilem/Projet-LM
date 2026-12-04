"""Exécute la grille foret fixée ou restitue les essais enregistrés."""
import argparse
import json
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from cadre_exploration import ROOT
from pretraitements import RHPreprocessor
from evaluation_modelisation import evaluate


def grid():
    return [dict(family='forest',with_hours=hours,max_depth=depth,min_samples_leaf=leaf,class_weight=weight,
                 n_estimators=300,criterion='gini',max_features='sqrt',bootstrap=True,min_samples_split=2,random_state=42,n_jobs=1)
            for hours in (False,True) for depth in (5,None) for leaf in (5,1) for weight in (None,'balanced')]


def factory(config):
    params={k:v for k,v in config.items() if k not in ('family','with_hours')}
    return Pipeline([('preprocess',RHPreprocessor('forest',config['with_hours'])),('classifier',RandomForestClassifier(**params))])


def report(index):
    runs=[json.loads((ROOT/item['path']/'run.json').read_text()) for item in index]
    if len(runs)!=16 or [r['configuration'] for r in runs]!=grid(): raise ValueError('Grille incomplète')
    lines=['# Forêt aléatoire · Phase 6, tâche 5','',
           'Évaluation du 4 décembre 2026 sur les cinq plis groupés du développement. Seize configurations, soit 80 ajustements initiaux prévus. Chaque forêt comporte 300 arbres, avec bootstrap, critère Gini, max_features=sqrt et graine 42. Les autres paramètres suivent le protocole. Les poids équilibrés dépendent uniquement des cibles de l’entraînement de chaque pli.','',
           '| Horaires | Profondeur / feuille | Poids | État | AP pli 1 | AP pli 2 | AP pli 3 | AP pli 4 | AP pli 5 | AP moyenne | Écart-type | Gain référence | AP hors pli | Temps fit (s) |',
           '|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    for r in runs:
        c=r['configuration'];s=r['summary']
        aps=[f'{f["metrics"]["ap"]:.6f}' if 'metrics' in f else 'Échec' for f in r['folds']]
        vals=[f'{s[k]:.6f}' for k in ('ap_mean','ap_std','gain_mean')] + [f'{s["oof"]["ap"]:.6f}'] if s else ['Non classée']*4
        lines.append(f'| {"Oui" if c["with_hours"] else "Non"} | {c["max_depth"] or "illimitée"}/{c["min_samples_leaf"]} | {c["class_weight"] or "uniformes"} | {r["status"]} | '+' | '.join(aps+vals)+f' | {sum(f.get("fit_seconds",0) for f in r["folds"]):.3f} |')
    complete=[r for r in runs if r['status']=='complete']
    lines+=['','## Exécution et contrôles','',f'{len(complete)}/16 configurations complètes. {sum(len(f["warnings"]) for r in runs for f in r["folds"])} avertissement(s) enregistré(s). Les configurations incomplètes sont exclues des comparaisons.','',
            'Le registre local conserve le nombre et les profondeurs des arbres, paramètres effectifs, effectifs et poids de classes d’entraînement, diagnostics de prétraitement, colonnes, ressources et durées. Chaque configuration complète contient 3 528 prédictions hors pli. Les lignes individuelles restent dans data/modelisation, exclu de Git.','',
            '## Lecture descriptive à 0,5','',
            '| Horaires | Profondeur / feuille | Poids | Précision | Rappel | F1 | Alertes | Matrice [[TN, FP], [FN, TP]] |','|---|---:|---|---:|---:|---:|---:|---|']
    for r in complete:
        c=r['configuration'];m=r['summary']['oof']
        lines.append(f'| {"Oui" if c["with_hours"] else "Non"} | {c["max_depth"] or "illimitée"}/{c["min_samples_leaf"]} | {c["class_weight"] or "uniformes"} | {m["precision"]:.6f} | {m["recall"]:.6f} | {m["f1"]:.6f} | {m["alerts"]} | {m["confusion_matrix"]} |')
    lines+=['','## Interprétation et limites','']
    for hours in (False,True):
        candidates=[r for r in complete if r['configuration']['with_hours']==hours]
        if candidates:
            maximum=max(r['summary']['ap_mean'] for r in candidates)
            best=next(r for r in candidates if maximum-r['summary']['ap_mean']<=1e-6)
            c=best['configuration'];s=best['summary']
            lines.append(f'Pour la variante {"avec" if hours else "sans"} horaires, le meilleur réglage de forêt selon l’AP moyenne et les règles de départage est profondeur/feuille={c["max_depth"] or "illimitée"}/{c["min_samples_leaf"]}, poids {c["class_weight"] or "uniformes"}, avec AP moyenne {s["ap_mean"]:.6f} et gain sur référence {s["gain_mean"]:+.6f}.')
            lines.append('')
    lines+=['Ces résultats décrivent la validation sur le développement déjà exploré. La comparaison complète avec la régression logistique et l’analyse appariée de l’apport des horaires restent prévues en tâche 6. Les scores ne démontrent aucun effet causal. Le seuil 0,5 est descriptif, sans optimisation. Le modèle final, son seuil et l’usage admissible des horaires seront décidés avant l’évaluation du test en phase 7.','',
            '## Reproduction','',
            '```sh','.venv/bin/python scripts/evaluer_foret.py --report-only','.venv/bin/python scripts/verifier_foret.py','```','',
            'Une nouvelle série complète peut être lancée avec --purpose verification. Elle ajoute 80 ajustements de reproduction et conserve les anciens registres. Le notebook restitue les essais existants pour éviter un réentraînement implicite.']
    (ROOT/'docs/resultats-foret.md').write_text('\n'.join(lines)+'\n')
    print(f'{len(complete)}/16 configurations complètes. Rapport actualisé.')


def main():
    p=argparse.ArgumentParser();p.add_argument('--report-only',action='store_true');p.add_argument('--purpose',choices=['initial','verification','retry'],default='initial');args=p.parse_args()
    dest=ROOT/'data/modelisation/foret.json'
    if args.report_only:
        index=json.loads(dest.read_text())
    else:
        if dest.exists() and args.purpose=='initial': raise ValueError('Série initiale déjà enregistrée. Utiliser une reproduction explicite.')
        index=[]
        for c in grid():
            r,path=evaluate(c,lambda c=c:factory(c),purpose=args.purpose)
            index.append(dict(configuration_id=r['configuration_id'],run_id=r['run_id'],path=str(path.relative_to(ROOT))))
            dest.write_text(json.dumps(index,indent=2)+'\n')
            print(c['with_hours'],c['max_depth'],c['min_samples_leaf'],c['class_weight'],r['status'],r['summary']['ap_mean'] if r['summary'] else 'échec',flush=True)
    report(index)


if __name__=='__main__': main()
