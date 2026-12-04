# Régression logistique · Phase 6, tâche 4

Évaluation du 4 décembre 2026 sur les cinq plis groupés du développement. Douze configurations, soit 60 ajustements initiaux prévus. La régularisation L2 utilise l1_ratio=0 avec scikit-learn 1.9.1. Les autres paramètres suivent le protocole. Les poids équilibrés dépendent uniquement des cibles de l’entraînement de chaque pli.

| Horaires | C | Poids | État | AP pli 1 | AP pli 2 | AP pli 3 | AP pli 4 | AP pli 5 | AP moyenne | Écart-type | Gain référence | AP hors pli | Temps fit (s) |
|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Non | 0.1 | uniformes | complete | 0.283738 | 0.331878 | 0.288427 | 0.329053 | 0.340045 | 0.314628 | 0.023632 | 0.153063 | 0.296138 | 1.172 |
| Non | 0.1 | balanced | complete | 0.272808 | 0.332479 | 0.279203 | 0.298221 | 0.342237 | 0.304990 | 0.027891 | 0.143425 | 0.284806 | 1.165 |
| Non | 1 | uniformes | complete | 0.273627 | 0.329995 | 0.283114 | 0.304043 | 0.344943 | 0.307144 | 0.027061 | 0.145579 | 0.286469 | 1.185 |
| Non | 1 | balanced | complete | 0.267241 | 0.335053 | 0.274317 | 0.287040 | 0.344380 | 0.301606 | 0.031894 | 0.140041 | 0.279554 | 1.173 |
| Non | 10 | uniformes | complete | 0.270370 | 0.328980 | 0.281967 | 0.298618 | 0.344629 | 0.304913 | 0.027985 | 0.143348 | 0.284716 | 1.200 |
| Non | 10 | balanced | complete | 0.263161 | 0.335953 | 0.275623 | 0.283053 | 0.342139 | 0.299986 | 0.032579 | 0.138421 | 0.277826 | 1.177 |
| Oui | 0.1 | uniformes | complete | 0.398262 | 0.386586 | 0.350084 | 0.418203 | 0.401973 | 0.391022 | 0.022833 | 0.229457 | 0.377774 | 1.205 |
| Oui | 0.1 | balanced | complete | 0.404504 | 0.360527 | 0.315511 | 0.395660 | 0.397229 | 0.374686 | 0.033285 | 0.213121 | 0.361599 | 1.201 |
| Oui | 1 | uniformes | complete | 0.393692 | 0.371048 | 0.326039 | 0.385631 | 0.409284 | 0.377139 | 0.028382 | 0.215574 | 0.367419 | 1.231 |
| Oui | 1 | balanced | complete | 0.349353 | 0.349551 | 0.287048 | 0.375743 | 0.394901 | 0.351319 | 0.036424 | 0.189754 | 0.344515 | 1.214 |
| Oui | 10 | uniformes | complete | 0.392071 | 0.367981 | 0.325598 | 0.382012 | 0.412510 | 0.376034 | 0.029093 | 0.214469 | 0.364254 | 1.196 |
| Oui | 10 | balanced | complete | 0.340489 | 0.347746 | 0.287216 | 0.372558 | 0.391718 | 0.347945 | 0.035399 | 0.186380 | 0.341159 | 1.223 |

## Convergence et contrôles

12/12 configurations complètes. 0 avertissement(s) enregistré(s). Les configurations incomplètes sont exclues des comparaisons.

Le registre local conserve les itérations, paramètres effectifs, effectifs et poids de classes d’entraînement, diagnostics de prétraitement, colonnes, ressources et durées. Chaque configuration complète contient 3 528 prédictions hors pli. Les lignes individuelles restent dans data/modelisation, exclu de Git.

## Lecture descriptive à 0,5

| Horaires | C | Poids | Précision | Rappel | F1 | Alertes | Matrice [[TN, FP], [FN, TP]] |
|---|---:|---|---:|---:|---:|---:|---|
| Non | 0.1 | uniformes | 0.415584 | 0.056140 | 0.098918 | 77 | [[2913, 45], [538, 32]] |
| Non | 0.1 | balanced | 0.265474 | 0.624561 | 0.372580 | 1341 | [[1973, 985], [214, 356]] |
| Non | 1 | uniformes | 0.328671 | 0.082456 | 0.131837 | 143 | [[2862, 96], [523, 47]] |
| Non | 1 | balanced | 0.261887 | 0.608772 | 0.366227 | 1325 | [[1980, 978], [223, 347]] |
| Non | 10 | uniformes | 0.313725 | 0.084211 | 0.132780 | 153 | [[2853, 105], [522, 48]] |
| Non | 10 | balanced | 0.261887 | 0.608772 | 0.366227 | 1325 | [[1980, 978], [223, 347]] |
| Oui | 0.1 | uniformes | 0.588957 | 0.168421 | 0.261937 | 163 | [[2891, 67], [474, 96]] |
| Oui | 0.1 | balanced | 0.307125 | 0.657895 | 0.418760 | 1221 | [[2112, 846], [195, 375]] |
| Oui | 1 | uniformes | 0.486957 | 0.196491 | 0.280000 | 230 | [[2840, 118], [458, 112]] |
| Oui | 1 | balanced | 0.308388 | 0.657895 | 0.419933 | 1216 | [[2117, 841], [195, 375]] |
| Oui | 10 | uniformes | 0.485944 | 0.212281 | 0.295482 | 249 | [[2830, 128], [449, 121]] |
| Oui | 10 | balanced | 0.307944 | 0.659649 | 0.419877 | 1221 | [[2113, 845], [194, 376]] |

## Interprétation et limites

Pour la variante sans horaires, le meilleur réglage logistique selon l’AP moyenne et les règles de départage est C=0.1, poids uniformes, avec AP moyenne 0.314628 et gain sur référence +0.153063.

Pour la variante avec horaires, le meilleur réglage logistique selon l’AP moyenne et les règles de départage est C=0.1, poids uniformes, avec AP moyenne 0.391022 et gain sur référence +0.229457.

Ces résultats décrivent la validation sur le développement déjà exploré. La comparaison complète avec la forêt et l’analyse appariée de l’apport des horaires restent prévues en tâche 6. Les scores ne démontrent aucun effet causal. Le seuil 0,5 est descriptif, sans optimisation. Le modèle final, son seuil et l’usage admissible des horaires seront décidés avant l’évaluation du test en phase 7.

## Reproduction

```sh
.venv/bin/python scripts/evaluer_logistique.py --report-only
.venv/bin/python scripts/verifier_logistique.py
```

Une nouvelle série complète peut être lancée avec --purpose verification. Elle ajoute 60 ajustements de reproduction et conserve les anciens registres. Le notebook restitue les essais existants pour éviter un réentraînement implicite.
