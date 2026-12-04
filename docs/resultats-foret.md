# Forêt aléatoire · Phase 6, tâche 5

Évaluation du 4 décembre 2026 sur les cinq plis groupés du développement. Seize configurations, soit 80 ajustements initiaux prévus. Chaque forêt comporte 300 arbres, avec bootstrap, critère Gini, max_features=sqrt et graine 42. Les autres paramètres suivent le protocole. Les poids équilibrés dépendent uniquement des cibles de l’entraînement de chaque pli.

| Horaires | Profondeur / feuille | Poids | État | AP pli 1 | AP pli 2 | AP pli 3 | AP pli 4 | AP pli 5 | AP moyenne | Écart-type | Gain référence | AP hors pli | Temps fit (s) |
|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Non | 5/5 | uniformes | complete | 0.301761 | 0.346885 | 0.340195 | 0.492280 | 0.309163 | 0.358057 | 0.069310 | 0.196492 | 0.331861 | 3.417 |
| Non | 5/5 | balanced | complete | 0.289711 | 0.326460 | 0.343015 | 0.417281 | 0.301269 | 0.335547 | 0.044933 | 0.173982 | 0.322890 | 3.635 |
| Non | 5/1 | uniformes | complete | 0.309771 | 0.361121 | 0.354548 | 0.491845 | 0.303862 | 0.364229 | 0.067822 | 0.202664 | 0.339057 | 3.303 |
| Non | 5/1 | balanced | complete | 0.272447 | 0.322903 | 0.347973 | 0.429898 | 0.298828 | 0.334410 | 0.053925 | 0.172845 | 0.318820 | 3.655 |
| Non | illimitée/5 | uniformes | complete | 0.275859 | 0.339562 | 0.331423 | 0.466971 | 0.320403 | 0.346843 | 0.063968 | 0.185278 | 0.321947 | 4.532 |
| Non | illimitée/5 | balanced | complete | 0.258033 | 0.361650 | 0.333338 | 0.417523 | 0.324522 | 0.339013 | 0.051916 | 0.177448 | 0.320114 | 4.599 |
| Non | illimitée/1 | uniformes | complete | 0.253832 | 0.361238 | 0.323841 | 0.390371 | 0.310223 | 0.327901 | 0.046538 | 0.166336 | 0.303932 | 4.997 |
| Non | illimitée/1 | balanced | complete | 0.239474 | 0.340909 | 0.327626 | 0.385506 | 0.301153 | 0.318934 | 0.048208 | 0.157368 | 0.305084 | 4.857 |
| Oui | 5/5 | uniformes | complete | 0.366923 | 0.445365 | 0.339886 | 0.573177 | 0.397447 | 0.424560 | 0.082154 | 0.262995 | 0.407965 | 3.493 |
| Oui | 5/5 | balanced | complete | 0.375078 | 0.454537 | 0.359447 | 0.526229 | 0.353384 | 0.413735 | 0.066938 | 0.252170 | 0.403551 | 3.795 |
| Oui | 5/1 | uniformes | complete | 0.373707 | 0.441453 | 0.335863 | 0.565575 | 0.410292 | 0.425378 | 0.078516 | 0.263813 | 0.408592 | 3.475 |
| Oui | 5/1 | balanced | complete | 0.368679 | 0.444990 | 0.369006 | 0.538996 | 0.360756 | 0.416485 | 0.068508 | 0.254920 | 0.405778 | 3.811 |
| Oui | illimitée/5 | uniformes | complete | 0.344407 | 0.421857 | 0.347767 | 0.527043 | 0.415251 | 0.411265 | 0.066385 | 0.249700 | 0.394770 | 4.670 |
| Oui | illimitée/5 | balanced | complete | 0.352447 | 0.421389 | 0.332597 | 0.497465 | 0.372869 | 0.395353 | 0.058974 | 0.233788 | 0.381057 | 4.952 |
| Oui | illimitée/1 | uniformes | complete | 0.335210 | 0.419751 | 0.305146 | 0.479475 | 0.354488 | 0.378814 | 0.062815 | 0.217249 | 0.361051 | 4.868 |
| Oui | illimitée/1 | balanced | complete | 0.325729 | 0.436831 | 0.333401 | 0.498467 | 0.383446 | 0.395575 | 0.065085 | 0.234010 | 0.376805 | 4.976 |

## Exécution et contrôles

16/16 configurations complètes. 0 avertissement(s) enregistré(s). Les configurations incomplètes sont exclues des comparaisons.

Le registre local conserve le nombre et les profondeurs des arbres, paramètres effectifs, effectifs et poids de classes d’entraînement, diagnostics de prétraitement, colonnes, ressources et durées. Chaque configuration complète contient 3 528 prédictions hors pli. Les lignes individuelles restent dans data/modelisation, exclu de Git.

## Lecture descriptive à 0,5

| Horaires | Profondeur / feuille | Poids | Précision | Rappel | F1 | Alertes | Matrice [[TN, FP], [FN, TP]] |
|---|---:|---|---:|---:|---:|---:|---|
| Non | 5/5 | uniformes | 0.000000 | 0.000000 | 0.000000 | 0 | [[2958, 0], [570, 0]] |
| Non | 5/5 | balanced | 0.315789 | 0.421053 | 0.360902 | 760 | [[2438, 520], [330, 240]] |
| Non | 5/1 | uniformes | 0.000000 | 0.000000 | 0.000000 | 0 | [[2958, 0], [570, 0]] |
| Non | 5/1 | balanced | 0.323651 | 0.410526 | 0.361949 | 723 | [[2469, 489], [336, 234]] |
| Non | illimitée/5 | uniformes | 0.666667 | 0.042105 | 0.079208 | 36 | [[2946, 12], [546, 24]] |
| Non | illimitée/5 | balanced | 0.473498 | 0.235088 | 0.314185 | 283 | [[2809, 149], [436, 134]] |
| Non | illimitée/1 | uniformes | 0.490909 | 0.047368 | 0.086400 | 55 | [[2930, 28], [543, 27]] |
| Non | illimitée/1 | balanced | 0.523810 | 0.057895 | 0.104265 | 63 | [[2928, 30], [537, 33]] |
| Oui | 5/5 | uniformes | 1.000000 | 0.010526 | 0.020833 | 6 | [[2958, 0], [564, 6]] |
| Oui | 5/5 | balanced | 0.367647 | 0.482456 | 0.417299 | 748 | [[2485, 473], [295, 275]] |
| Oui | 5/1 | uniformes | 1.000000 | 0.005263 | 0.010471 | 3 | [[2958, 0], [567, 3]] |
| Oui | 5/1 | balanced | 0.383427 | 0.478947 | 0.425897 | 712 | [[2519, 439], [297, 273]] |
| Oui | illimitée/5 | uniformes | 0.731707 | 0.052632 | 0.098200 | 41 | [[2947, 11], [540, 30]] |
| Oui | illimitée/5 | balanced | 0.530686 | 0.257895 | 0.347107 | 277 | [[2828, 130], [423, 147]] |
| Oui | illimitée/1 | uniformes | 0.609195 | 0.092982 | 0.161339 | 87 | [[2924, 34], [517, 53]] |
| Oui | illimitée/1 | balanced | 0.578947 | 0.077193 | 0.136223 | 76 | [[2926, 32], [526, 44]] |

## Interprétation et limites

Pour la variante sans horaires, le meilleur réglage de forêt selon l’AP moyenne et les règles de départage est profondeur/feuille=5/1, poids uniformes, avec AP moyenne 0.364229 et gain sur référence +0.202664.

Pour la variante avec horaires, le meilleur réglage de forêt selon l’AP moyenne et les règles de départage est profondeur/feuille=5/1, poids uniformes, avec AP moyenne 0.425378 et gain sur référence +0.263813.

Ces résultats décrivent la validation sur le développement déjà exploré. La comparaison complète avec la régression logistique et l’analyse appariée de l’apport des horaires restent prévues en tâche 6. Les scores ne démontrent aucun effet causal. Le seuil 0,5 est descriptif, sans optimisation. Le modèle final, son seuil et l’usage admissible des horaires seront décidés avant l’évaluation du test en phase 7.

## Reproduction

```sh
.venv/bin/python scripts/evaluer_foret.py --report-only
.venv/bin/python scripts/verifier_foret.py
```

Une nouvelle série complète peut être lancée avec --purpose verification. Elle ajoute 80 ajustements de reproduction et conserve les anciens registres. Le notebook restitue les essais existants pour éviter un réentraînement implicite.
