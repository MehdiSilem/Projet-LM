"""Exécute la grille logistique fixée ou restitue les essais enregistrés."""
import argparse
import json
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from cadre_exploration import ROOT
from pretraitements import RHPreprocessor
from evaluation_modelisation import evaluate


def grid():
    return [dict(family='logistic',with_hours=hours,C=c,class_weight=weight,
                 solver='lbfgs',l1_ratio=0.,tol=.0001,max_iter=2000,fit_intercept=True,random_state=42)
            for hours in (False,True) for c in (.1,1.,10.) for weight in (None,'balanced')]


def factory(config):
    params={k:v for k,v in config.items() if k not in ('family','with_hours')}
    return Pipeline([('preprocess',RHPreprocessor('logistic',config['with_hours'])),('classifier',LogisticRegression(**params))])


def report(index):
    runs=[json.loads((ROOT/item['path']/'run.json').read_text()) for item in index]
    if len(runs)!=12 or [r['configuration'] for r in runs]!=grid(): raise ValueError('Grille incomplète')
    lines=['# Régression logistique · Phase 6, tâche 4','',
           'Évaluation du 4 décembre 2026 sur les cinq plis groupés du développement. Douze configurations, soit 60 ajustements initiaux prévus. La régularisation L2 utilise l1_ratio=0 avec scikit-learn 1.9.1. Les autres paramètres suivent le protocole. Les poids équilibrés dépendent uniquement des cibles de l’entraînement de chaque pli.','',
           '| Horaires | C | Poids | État | AP pli 1 | AP pli 2 | AP pli 3 | AP pli 4 | AP pli 5 | AP moyenne | Écart-type | Gain référence | AP hors pli | Temps fit (s) |',
           '|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    for r in runs:
        c=r['configuration'];s=r['summary']
        aps=[f'{f["metrics"]["ap"]:.6f}' if 'metrics' in f else 'Échec' for f in r['folds']]
        vals=[f'{s[k]:.6f}' for k in ('ap_mean','ap_std','gain_mean')] + [f'{s["oof"]["ap"]:.6f}'] if s else ['Non classée']*4
        lines.append(f'| {"Oui" if c["with_hours"] else "Non"} | {c["C"]:g} | {c["class_weight"] or "uniformes"} | {r["status"]} | '+' | '.join(aps+vals)+f' | {sum(f.get("fit_seconds",0) for f in r["folds"]):.3f} |')
    complete=[r for r in runs if r['status']=='complete']
    lines+=['','## Convergence et contrôles','',f'{len(complete)}/12 configurations complètes. {sum(len(f["warnings"]) for r in runs for f in r["folds"])} avertissement(s) enregistré(s). Les configurations incomplètes sont exclues des comparaisons.','',
            'Le registre local conserve les itérations, paramètres effectifs, effectifs et poids de classes d’entraînement, diagnostics de prétraitement, colonnes, ressources et durées. Chaque configuration complète contient 3 528 prédictions hors pli. Les lignes individuelles restent dans data/modelisation, exclu de Git.','',
            '## Lecture descriptive à 0,5','',
            '| Horaires | C | Poids | Précision | Rappel | F1 | Alertes | Matrice [[TN, FP], [FN, TP]] |','|---|---:|---|---:|---:|---:|---:|---|']
    for r in complete:
        c=r['configuration'];m=r['summary']['oof']
        lines.append(f'| {"Oui" if c["with_hours"] else "Non"} | {c["C"]:g} | {c["class_weight"] or "uniformes"} | {m["precision"]:.6f} | {m["recall"]:.6f} | {m["f1"]:.6f} | {m["alerts"]} | {m["confusion_matrix"]} |')
    lines+=['','## Interprétation et limites','']
    for hours in (False,True):
        candidates=[r for r in complete if r['configuration']['with_hours']==hours]
        if candidates:
            maximum=max(r['summary']['ap_mean'] for r in candidates)
            best=next(r for r in candidates if maximum-r['summary']['ap_mean']<=1e-6)
            c=best['configuration'];s=best['summary']
            lines.append(f'Pour la variante {"avec" if hours else "sans"} horaires, le meilleur réglage logistique selon l’AP moyenne et les règles de départage est C={c["C"]:g}, poids {c["class_weight"] or "uniformes"}, avec AP moyenne {s["ap_mean"]:.6f} et gain sur référence {s["gain_mean"]:+.6f}.')
            lines.append('')
    lines+=['Ces résultats décrivent la validation sur le développement déjà exploré. La comparaison complète avec la forêt et l’analyse appariée de l’apport des horaires restent prévues en tâche 6. Les scores ne démontrent aucun effet causal. Le seuil 0,5 est descriptif, sans optimisation. Le modèle final, son seuil et l’usage admissible des horaires seront décidés avant l’évaluation du test en phase 7.','',
            '## Reproduction','',
            '```sh','.venv/bin/python scripts/evaluer_logistique.py --report-only','.venv/bin/python scripts/verifier_logistique.py','```','',
            'Une nouvelle série complète peut être lancée avec --purpose verification. Elle ajoute 60 ajustements de reproduction et conserve les anciens registres. Le notebook restitue les essais existants pour éviter un réentraînement implicite.']
    (ROOT/'docs/resultats-logistique.md').write_text('\n'.join(lines)+'\n')
    print(f'{len(complete)}/12 configurations complètes. Rapport actualisé.')


def main():
    p=argparse.ArgumentParser();p.add_argument('--report-only',action='store_true');p.add_argument('--purpose',choices=['initial','verification','retry'],default='initial');args=p.parse_args()
    dest=ROOT/'data/modelisation/logistique.json'
    if args.report_only:
        index=json.loads(dest.read_text())
    else:
        if dest.exists() and args.purpose=='initial': raise ValueError('Série initiale déjà enregistrée. Utiliser une reproduction explicite.')
        index=[]
        for c in grid():
            r,path=evaluate(c,lambda c=c:factory(c),purpose=args.purpose)
            index.append(dict(configuration_id=r['configuration_id'],run_id=r['run_id'],path=str(path.relative_to(ROOT))))
            dest.write_text(json.dumps(index,indent=2)+'\n')
            print(c['with_hours'],c['C'],c['class_weight'],r['status'],r['summary']['ap_mean'] if r['summary'] else 'échec',flush=True)
    report(index)


if __name__=='__main__': main()
