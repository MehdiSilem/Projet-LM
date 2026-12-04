# Comparaison des modèles · Phase 6, tâche 6

Analyse du 4 décembre 2026 à partir des essais enregistrés. Aucun nouvel ajustement et aucune optimisation de seuil. Les 3 528 salariés du développement et les cinq plis sont identiques pour les deux variantes.

28/28 configurations complètes, 0 incomplète(s). Temps cumulé d’ajustement des pipelines : 81.373 secondes. Ce temps inclut les prétraitements, exclut prédictions et vérifications, et dépend de la machine.

## Classement technique

Classement selon l’AP moyenne. À 0,000001 du maximum restant, départage par absence d’horaires, régression logistique, puis ordre de grille fixé. La tolérance est numérique. L’AP hors pli est complémentaire. Écart-type descriptif avec diviseur 5.

| Rang | Configuration | Horaires | AP1 | AP2 | AP3 | AP4 | AP5 | Moyenne | Écart-type | Min | Max | Gain référence | AP hors pli | Fit (s) |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Forêt profondeur=5, feuille=1, uniformes | Oui | 0.373707 | 0.441453 | 0.335863 | 0.565575 | 0.410292 | 0.425378 | 0.078516 | 0.335863 | 0.565575 | 0.263813 | 0.408592 | 3.475 |
| 2 | Forêt profondeur=5, feuille=5, uniformes | Oui | 0.366923 | 0.445365 | 0.339886 | 0.573177 | 0.397447 | 0.424560 | 0.082154 | 0.339886 | 0.573177 | 0.262995 | 0.407965 | 3.493 |
| 3 | Forêt profondeur=5, feuille=1, équilibrés | Oui | 0.368679 | 0.444990 | 0.369006 | 0.538996 | 0.360756 | 0.416485 | 0.068508 | 0.360756 | 0.538996 | 0.254920 | 0.405778 | 3.811 |
| 4 | Forêt profondeur=5, feuille=5, équilibrés | Oui | 0.375078 | 0.454537 | 0.359447 | 0.526229 | 0.353384 | 0.413735 | 0.066938 | 0.353384 | 0.526229 | 0.252170 | 0.403551 | 3.795 |
| 5 | Forêt profondeur=∞, feuille=5, uniformes | Oui | 0.344407 | 0.421857 | 0.347767 | 0.527043 | 0.415251 | 0.411265 | 0.066385 | 0.344407 | 0.527043 | 0.249700 | 0.394770 | 4.670 |
| 6 | Forêt profondeur=∞, feuille=1, équilibrés | Oui | 0.325729 | 0.436831 | 0.333401 | 0.498467 | 0.383446 | 0.395575 | 0.065085 | 0.325729 | 0.498467 | 0.234010 | 0.376805 | 4.976 |
| 7 | Forêt profondeur=∞, feuille=5, équilibrés | Oui | 0.352447 | 0.421389 | 0.332597 | 0.497465 | 0.372869 | 0.395353 | 0.058974 | 0.332597 | 0.497465 | 0.233788 | 0.381057 | 4.952 |
| 8 | Logistique C=0.1, uniformes | Oui | 0.398262 | 0.386586 | 0.350084 | 0.418203 | 0.401973 | 0.391022 | 0.022833 | 0.350084 | 0.418203 | 0.229457 | 0.377774 | 1.205 |
| 9 | Forêt profondeur=∞, feuille=1, uniformes | Oui | 0.335210 | 0.419751 | 0.305146 | 0.479475 | 0.354488 | 0.378814 | 0.062815 | 0.305146 | 0.479475 | 0.217249 | 0.361051 | 4.868 |
| 10 | Logistique C=1, uniformes | Oui | 0.393692 | 0.371048 | 0.326039 | 0.385631 | 0.409284 | 0.377139 | 0.028382 | 0.326039 | 0.409284 | 0.215574 | 0.367419 | 1.231 |
| 11 | Logistique C=10, uniformes | Oui | 0.392071 | 0.367981 | 0.325598 | 0.382012 | 0.412510 | 0.376034 | 0.029093 | 0.325598 | 0.412510 | 0.214469 | 0.364254 | 1.196 |
| 12 | Logistique C=0.1, équilibrés | Oui | 0.404504 | 0.360527 | 0.315511 | 0.395660 | 0.397229 | 0.374686 | 0.033285 | 0.315511 | 0.404504 | 0.213121 | 0.361599 | 1.201 |
| 13 | Forêt profondeur=5, feuille=1, uniformes | Non | 0.309771 | 0.361121 | 0.354548 | 0.491845 | 0.303862 | 0.364229 | 0.067822 | 0.303862 | 0.491845 | 0.202664 | 0.339057 | 3.303 |
| 14 | Forêt profondeur=5, feuille=5, uniformes | Non | 0.301761 | 0.346885 | 0.340195 | 0.492280 | 0.309163 | 0.358057 | 0.069310 | 0.301761 | 0.492280 | 0.196492 | 0.331861 | 3.417 |
| 15 | Logistique C=1, équilibrés | Oui | 0.349353 | 0.349551 | 0.287048 | 0.375743 | 0.394901 | 0.351319 | 0.036424 | 0.287048 | 0.394901 | 0.189754 | 0.344515 | 1.214 |
| 16 | Logistique C=10, équilibrés | Oui | 0.340489 | 0.347746 | 0.287216 | 0.372558 | 0.391718 | 0.347945 | 0.035399 | 0.287216 | 0.391718 | 0.186380 | 0.341159 | 1.223 |
| 17 | Forêt profondeur=∞, feuille=5, uniformes | Non | 0.275859 | 0.339562 | 0.331423 | 0.466971 | 0.320403 | 0.346843 | 0.063968 | 0.275859 | 0.466971 | 0.185278 | 0.321947 | 4.532 |
| 18 | Forêt profondeur=∞, feuille=5, équilibrés | Non | 0.258033 | 0.361650 | 0.333338 | 0.417523 | 0.324522 | 0.339013 | 0.051916 | 0.258033 | 0.417523 | 0.177448 | 0.320114 | 4.599 |
| 19 | Forêt profondeur=5, feuille=5, équilibrés | Non | 0.289711 | 0.326460 | 0.343015 | 0.417281 | 0.301269 | 0.335547 | 0.044933 | 0.289711 | 0.417281 | 0.173982 | 0.322890 | 3.635 |
| 20 | Forêt profondeur=5, feuille=1, équilibrés | Non | 0.272447 | 0.322903 | 0.347973 | 0.429898 | 0.298828 | 0.334410 | 0.053925 | 0.272447 | 0.429898 | 0.172845 | 0.318820 | 3.655 |
| 21 | Forêt profondeur=∞, feuille=1, uniformes | Non | 0.253832 | 0.361238 | 0.323841 | 0.390371 | 0.310223 | 0.327901 | 0.046538 | 0.253832 | 0.390371 | 0.166336 | 0.303932 | 4.997 |
| 22 | Forêt profondeur=∞, feuille=1, équilibrés | Non | 0.239474 | 0.340909 | 0.327626 | 0.385506 | 0.301153 | 0.318934 | 0.048208 | 0.239474 | 0.385506 | 0.157368 | 0.305084 | 4.857 |
| 23 | Logistique C=0.1, uniformes | Non | 0.283738 | 0.331878 | 0.288427 | 0.329053 | 0.340045 | 0.314628 | 0.023632 | 0.283738 | 0.340045 | 0.153063 | 0.296138 | 1.172 |
| 24 | Logistique C=1, uniformes | Non | 0.273627 | 0.329995 | 0.283114 | 0.304043 | 0.344943 | 0.307144 | 0.027061 | 0.273627 | 0.344943 | 0.145579 | 0.286469 | 1.185 |
| 25 | Logistique C=0.1, équilibrés | Non | 0.272808 | 0.332479 | 0.279203 | 0.298221 | 0.342237 | 0.304990 | 0.027891 | 0.272808 | 0.342237 | 0.143425 | 0.284806 | 1.165 |
| 26 | Logistique C=10, uniformes | Non | 0.270370 | 0.328980 | 0.281967 | 0.298618 | 0.344629 | 0.304913 | 0.027985 | 0.270370 | 0.344629 | 0.143348 | 0.284716 | 1.200 |
| 27 | Logistique C=1, équilibrés | Non | 0.267241 | 0.335053 | 0.274317 | 0.287040 | 0.344380 | 0.301606 | 0.031894 | 0.267241 | 0.344380 | 0.140041 | 0.279554 | 1.173 |
| 28 | Logistique C=10, équilibrés | Non | 0.263161 | 0.335953 | 0.275623 | 0.283053 | 0.342139 | 0.299986 | 0.032579 | 0.263161 | 0.342139 | 0.138421 | 0.277826 | 1.177 |

## Comparaisons appariées des horaires

Chaque ligne conserve modèle et hyperparamètres. Les différences portent sur les mêmes validations. La dispersion des cinq différences est descriptive, les plis dépendants ne constituent pas cinq expériences indépendantes.

| Réglage | Δ pli 1 | Δ pli 2 | Δ pli 3 | Δ pli 4 | Δ pli 5 | Δ moyenne | Écart-type | Plis positifs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Logistique C=0.1, uniformes | +0.114524 | +0.054708 | +0.061657 | +0.089150 | +0.061929 | +0.076394 | 0.022420 | 5/5 |
| Logistique C=0.1, équilibrés | +0.131696 | +0.028048 | +0.036308 | +0.097439 | +0.054992 | +0.069697 | 0.039190 | 5/5 |
| Logistique C=1, uniformes | +0.120065 | +0.041053 | +0.042925 | +0.081588 | +0.064342 | +0.069995 | 0.029134 | 5/5 |
| Logistique C=1, équilibrés | +0.082112 | +0.014498 | +0.012731 | +0.088703 | +0.050520 | +0.049713 | 0.032182 | 5/5 |
| Logistique C=10, uniformes | +0.121701 | +0.039001 | +0.043631 | +0.083394 | +0.067881 | +0.071122 | 0.030023 | 5/5 |
| Logistique C=10, équilibrés | +0.077327 | +0.011793 | +0.011593 | +0.089505 | +0.049578 | +0.047959 | 0.032316 | 5/5 |
| Forêt profondeur=5, feuille=5, uniformes | +0.065162 | +0.098480 | -0.000309 | +0.080897 | +0.088284 | +0.066503 | 0.035128 | 4/5 |
| Forêt profondeur=5, feuille=5, équilibrés | +0.085368 | +0.128077 | +0.016432 | +0.108948 | +0.052115 | +0.078188 | 0.039951 | 5/5 |
| Forêt profondeur=5, feuille=1, uniformes | +0.063936 | +0.080332 | -0.018685 | +0.073730 | +0.106430 | +0.061149 | 0.042327 | 4/5 |
| Forêt profondeur=5, feuille=1, équilibrés | +0.096232 | +0.122087 | +0.021034 | +0.109098 | +0.061928 | +0.082076 | 0.036507 | 5/5 |
| Forêt profondeur=∞, feuille=5, uniformes | +0.068548 | +0.082295 | +0.016345 | +0.060072 | +0.094848 | +0.064422 | 0.026805 | 5/5 |
| Forêt profondeur=∞, feuille=5, équilibrés | +0.094414 | +0.059738 | -0.000742 | +0.079942 | +0.048347 | +0.056340 | 0.032682 | 4/5 |
| Forêt profondeur=∞, feuille=1, uniformes | +0.081378 | +0.058513 | -0.018696 | +0.089104 | +0.044265 | +0.050913 | 0.038299 | 4/5 |
| Forêt profondeur=∞, feuille=1, équilibrés | +0.086255 | +0.095922 | +0.005775 | +0.112961 | +0.082293 | +0.076641 | 0.036979 | 5/5 |

## Meilleurs réglages par famille et variante

| Configuration | Horaires | AP moyenne | Précision à 0,5 | Rappel | F1 | Alertes | Matrice [[TN, FP], [FN, TP]] |
|---|---|---:|---:|---:|---:|---:|---|
| Logistique C=0.1, uniformes | Non | 0.314628 | 0.415584 | 0.056140 | 0.098918 | 77 | [[2913, 45], [538, 32]] |
| Logistique C=0.1, uniformes | Oui | 0.391022 | 0.588957 | 0.168421 | 0.261937 | 163 | [[2891, 67], [474, 96]] |
| Forêt profondeur=5, feuille=1, uniformes | Non | 0.364229 | 0.000000 | 0.000000 | 0.000000 | 0 | [[2958, 0], [570, 0]] |
| Forêt profondeur=5, feuille=1, uniformes | Oui | 0.425378 | 1.000000 | 0.005263 | 0.010471 | 3 | [[2958, 0], [567, 3]] |

Les conséquences à 0,5 sont descriptives. Les tableaux complets à ce seuil figurent dans les [résultats logistiques](resultats-logistique.md) et les [résultats des forêts](resultats-foret.md). Les règles de seuil restent celles de la phase 7.

## Constats et candidats

Pour logistic, les meilleurs réglages sans et avec horaires ont des hyperparamètres identiques. Leur différence d’AP moyenne est +0.076394. Le budget est identique entre variantes de cette famille.

Pour forest, les meilleurs réglages sans et avec horaires ont des hyperparamètres identiques. Leur différence d’AP moyenne est +0.061149. Le budget est identique entre variantes de cette famille.

Candidat technique sans horaires : **Forêt profondeur=5, feuille=1, uniformes**, AP moyenne **0.364229**.

Candidat technique avec horaires : **Forêt profondeur=5, feuille=1, uniformes**, AP moyenne **0.425378**.

La variation entre plis accompagne le classement : une AP moyenne supérieure peut coexister avec une dispersion plus élevée. Les segments de la figure montrent les minimum et maximum observés. Les coûts ci-dessous sont ceux des séries initiales, à un processus, et ne constituent pas un benchmark entre machines.

Coût logistic : 60 ajustements, 14.342 s cumulées, soit 0.239 s par ajustement en moyenne.

Coût forest : 80 ajustements, 67.031 s cumulées, soit 0.838 s par ajustement en moyenne.

Les 14 comparaisons appariées présentent des gains moyens compris entre +0.047959 et +0.082076. Au total, 66 différences sur 70 sont positives. Ces différences ne constituent pas une preuve de significativité statistique.

Le candidat sans horaires reste la référence pour la décision finale. Le candidat avec horaires ne pourra le remplacer qu’après l’arbitrage éthique prévu au protocole. Aucun accord sur cet usage n’est déduit des gains observés.

Les scores ont servi à comparer plusieurs configurations sur un développement déjà exploré et peuvent donc être optimistes après sélection. Les données synthétiques, profils répétés, mesures corrélées et incertitudes de définition limitent la généralisation et l’interprétation causale. Le test réservé reste exclu.

## Figures

![Classement AP](figures/phase-06/comparaison-ap.png)

![Différences appariées](figures/phase-06/apport-horaires.png)

## Reproduction

```sh
.venv/bin/python scripts/comparer_modeles.py
.venv/bin/python scripts/verifier_comparaison.py
```

Les chemins des registres sources, le classement, les candidats et les différences exactes sont conservés dans data/modelisation/comparaison.json. Les prédictions individuelles restent locales. La tâche 7 réalisera la revue finale de phase.
