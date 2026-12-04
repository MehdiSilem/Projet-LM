"""Évalue la référence une fois par pli et publie le rapport agrégé."""
import argparse
import json
from cadre_exploration import ROOT
from evaluation_modelisation import evaluate


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--purpose',choices=['initial','verification','retry'],default='initial')
    args=parser.parse_args()
    result,path=evaluate({'family':'constant','score':0.0},purpose=args.purpose)
    if result['status']!='complete': raise RuntimeError('Référence incomplète')
    s=result['summary']
    for f in result['folds']:
        m=f['metrics']
        assert abs(m['ap']-m['departures']/m['employees'])<1e-12
        assert m['alerts']==m['recall']==m['f1']==0
    pointer={'configuration_id':result['configuration_id'],'run_id':result['run_id'],'path':str(path.relative_to(ROOT))}
    (ROOT/'data/modelisation/reference.json').write_text(json.dumps(pointer,indent=2)+'\n')
    lines=['# Évaluation commune et référence · Phase 6, tâche 3','',
           'Livraison du 4 décembre 2026. La référence attribue le score 0 à tous et prédit le maintien au seuil descriptif 0,5. Les cinq plis du développement sont utilisés, sans ajustement de classifieur.','',
           '| Pli | Salariés | Départs | AP | Rappel | Alertes |','|---|---:|---:|---:|---:|---:|']
    for f in result['folds']:
        m=f['metrics'];lines.append(f'| {f["fold"]} | {m["employees"]} | {m["departures"]} | {m["ap"]:.8f} | {m["recall"]:.0f} | {m["alerts"]} |')
    lines+=['',f'AP moyenne des cinq plis : **{s["ap_mean"]:.8f}**. Écart-type descriptif (diviseur 5) : {s["ap_std"]:.8f}. Minimum : {s["ap_min"]:.8f}, maximum : {s["ap_max"]:.8f}.', '',
            f'AP hors pli sur les 3 528 salariés : **{s["oof"]["ap"]:.8f}**. La moyenne par pli et cette AP globale sont distinctes, notamment parce que les plis ont des effectifs légèrement différents.', '',
            f'Matrice de confusion hors pli, lignes réelles 0/1 et colonnes prédites 0/1 : `{s["oof"]["confusion_matrix"]}`. Les 570 départs sont manqués. Précision, rappel et F1 valent 0. La précision a un dénominateur nul, signalé dans le registre. Le gain de référence sur elle-même est nul.', '',
            '## Moteur et traçabilité','',
            'Le moteur evaluation_modelisation.py charge le développement après contrôle des empreintes, vérifie les groupes et parcourt les cinq plis enregistrés. Pour les futurs modèles, une fabrique fournit un pipeline neuf par pli. Les ajustements sont limités à un processus et un thread natif. Le moteur vérifie les probabilités finies dans [0,1] et leur association à la classe départ. Le seuil 0,5 est descriptif et reste inchangé pendant cette phase.', '',
            'Chaque exécution possède un identifiant de configuration dérivé de ses paramètres et un identifiant d’exécution unique. Le registre conserve environnement, empreintes, paramètres, durée, avertissements, effectifs et résultats par pli. Les futurs pipelines ajoutent noms de colonnes, champs sources et diagnostics. Un échec ou un avertissement de non-convergence rend la configuration incomplète, sans résumé de classement.', '',
            'Les sorties run.json et predictions.json restent dans data/modelisation/runs. Le pointeur reference.json identifie la dernière référence livrée. Une réexécution conserve les anciens registres et doit utiliser --purpose verification pour distinguer la reproduction des essais initiaux. Le moteur écrit le registre après chaque pli afin de conserver les progrès et erreurs observés.', '',
            'La couverture hors pli exige exactement une prédiction par salarié du développement, le pli correct et la cible correspondante. Le test réservé reste exclu. Les métriques de validation ne constituent pas une mesure de généralisation finale.', '',
            '## Contrôles et reproduction','',
            'verifier_evaluation.py contrôle les métriques sur un exemple calculable à la main (AP = 5/6, précision/rappel/F1 = 0,5), les scores ex æquo, le seuil inclusif, les divisions nulles, les scores invalides, la couverture entraînement/validation 4/1 et le rejet des prédictions absentes, dupliquées ou affectées au mauvais pli. Une fabrique volontairement défaillante dans un dossier temporaire confirme cinq échecs enregistrés et un classement indisponible, sans ajustement.', '',
            '```sh','.venv/bin/python scripts/verifier_evaluation.py','.venv/bin/python scripts/evaluer_reference.py --purpose verification','```','',
            'La tâche 4 évaluera les configurations de régression logistique. Le choix du seuil et l’évaluation du test restent prévus en phase 7.']
    (ROOT/'docs/evaluation-reference.md').write_text('\n'.join(lines)+'\n')
    print(json.dumps(s,ensure_ascii=False,indent=2))


if __name__=='__main__': main()
