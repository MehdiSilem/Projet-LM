# Évaluation commune et référence · Phase 6, tâche 3

Livraison du 4 décembre 2026. La référence attribue le score 0 à tous et prédit le maintien au seuil descriptif 0,5. Les cinq plis du développement sont utilisés, sans ajustement de classifieur.

| Pli | Salariés | Départs | AP | Rappel | Alertes |
|---|---:|---:|---:|---:|---:|
| 1 | 708 | 114 | 0.16101695 | 0 | 0 |
| 2 | 705 | 114 | 0.16170213 | 0 | 0 |
| 3 | 705 | 114 | 0.16170213 | 0 | 0 |
| 4 | 705 | 114 | 0.16170213 | 0 | 0 |
| 5 | 705 | 114 | 0.16170213 | 0 | 0 |

AP moyenne des cinq plis : **0.16156509**. Écart-type descriptif (diviseur 5) : 0.00027407. Minimum : 0.16101695, maximum : 0.16170213.

AP hors pli sur les 3 528 salariés : **0.16156463**. La moyenne par pli et cette AP globale sont distinctes, notamment parce que les plis ont des effectifs légèrement différents.

Matrice de confusion hors pli, lignes réelles 0/1 et colonnes prédites 0/1 : `[[2958, 0], [570, 0]]`. Les 570 départs sont manqués. Précision, rappel et F1 valent 0. La précision a un dénominateur nul, signalé dans le registre. Le gain de référence sur elle-même est nul.

## Moteur et traçabilité

Le moteur evaluation_modelisation.py charge le développement après contrôle des empreintes, vérifie les groupes et parcourt les cinq plis enregistrés. Pour les futurs modèles, une fabrique fournit un pipeline neuf par pli. Les ajustements sont limités à un processus et un thread natif. Le moteur vérifie les probabilités finies dans [0,1] et leur association à la classe départ. Le seuil 0,5 est descriptif et reste inchangé pendant cette phase.

Chaque exécution possède un identifiant de configuration dérivé de ses paramètres et un identifiant d’exécution unique. Le registre conserve environnement, empreintes, paramètres, durée, avertissements, effectifs et résultats par pli. Les futurs pipelines ajoutent noms de colonnes, champs sources et diagnostics. Un échec ou un avertissement de non-convergence rend la configuration incomplète, sans résumé de classement.

Les sorties run.json et predictions.json restent dans data/modelisation/runs. Le pointeur reference.json identifie la dernière référence livrée. Une réexécution conserve les anciens registres et doit utiliser --purpose verification pour distinguer la reproduction des essais initiaux. Le moteur écrit le registre après chaque pli afin de conserver les progrès et erreurs observés.

La couverture hors pli exige exactement une prédiction par salarié du développement, le pli correct et la cible correspondante. Le test réservé reste exclu. Les métriques de validation ne constituent pas une mesure de généralisation finale.

## Contrôles et reproduction

verifier_evaluation.py contrôle les métriques sur un exemple calculable à la main (AP = 5/6, précision/rappel/F1 = 0,5), les scores ex æquo, le seuil inclusif, les divisions nulles, les scores invalides, la couverture entraînement/validation 4/1 et le rejet des prédictions absentes, dupliquées ou affectées au mauvais pli. Une fabrique volontairement défaillante dans un dossier temporaire confirme cinq échecs enregistrés et un classement indisponible, sans ajustement.

```sh
.venv/bin/python scripts/verifier_evaluation.py
.venv/bin/python scripts/evaluer_reference.py --purpose verification
```

La tâche 4 évaluera les configurations de régression logistique. Le choix du seuil et l’évaluation du test restent prévus en phase 7.
