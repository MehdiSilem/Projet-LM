# Audit descriptif des disparités · Phase 8, tâche 3

Actualisation après clôture : les sept tâches de phase 8 sont réalisées ; les annonces de tâches futures ci-dessous décrivent la situation lors de la rédaction initiale. Voir la [revue finale](revue-phase-08.md).

Analyse des 882 prédictions test enregistrées au seuil 0,2172581130267488. Les classes et conventions ont été fixées dans le [cadre](cadre-recommandations.md). Aucun modèle ajusté, aucune nouvelle prédiction. Genre et situation matrimoniale reprennent les modalités du fichier source.

Référence globale : 141 départs, 741 maintiens, 57 TP, 66 FP, 84 FN, 675 TN ; 123 alertes. Rappel 40,43 %, précision 46,34 %, taux de faux positifs 8,91 %, taux d’alertes 13,95 %.

Chaque taux indique numérateur/dénominateur. † signale un dénominateur inférieur à 30 ; ND signifie non défini. Un sous-groupe de moins de 30 salariés ou 10 groupes est marqué non interprétable. Ces conventions ne garantissent pas la précision statistique. Un effectif total suffisant ne garantit pas assez de départs ou d’alertes pour interpréter chaque taux ; les avertissements † restent déterminants. Les écarts sont exprimés en points par rapport au global, uniquement pour les sous-groupes interprétables.

## Age

| Modalité | N | Groupes | Départs | Maintiens | TP | FP | FN | TN | Alertes | Effectif total suffisant selon la convention |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| < 30 | 207 | 69 | 69 | 138 | 45 | 24 | 24 | 114 | 69 | Oui |
| 30–39 | 390 | 130 | 48 | 342 | 9 | 30 | 39 | 312 | 39 | Oui |
| 40–49 | 198 | 66 | 18 | 180 | 3 | 12 | 15 | 168 | 15 | Oui |
| ≥ 50 | 87 | 29 | 6 | 81 | 0 | 0 | 6 | 81 | 0 | Oui |
| Non renseigné | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Non |

| Modalité | Rappel | Précision | Faux positifs | Alertes | Écarts global : rappel / précision / FP / alertes (points) |
|---|---|---|---|---|---|
| < 30 | 65.22 % (45/69) | 65.22 % (45/69) | 17.39 % (24/138) | 33.33 % (69/207) | +24.79 / +18.88 / +8.48 / +19.39 |
| 30–39 | 18.75 % (9/48) | 23.08 % (9/39) | 8.77 % (30/342) | 10.00 % (39/390) | -21.68 / -23.26 / -0.13 / -3.95 |
| 40–49 | 16.67 % (3/18) † | 20.00 % (3/15) † | 6.67 % (12/180) | 7.58 % (15/198) | -23.76 / -26.34 / -2.24 / -6.37 |
| ≥ 50 | 0.00 % (0/6) † | ND (0/0) † | 0.00 % (0/81) | 0.00 % (0/87) | -40.43 / ND / -8.91 / -13.95 |
| Non renseigné | ND (0/0) † | ND (0/0) † | ND (0/0) † | ND (0/0) † | ND / ND / ND / ND |

## Gender

| Modalité | N | Groupes | Départs | Maintiens | TP | FP | FN | TN | Alertes | Effectif total suffisant selon la convention |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Female | 366 | 122 | 57 | 309 | 18 | 30 | 39 | 279 | 48 | Oui |
| Male | 516 | 172 | 84 | 432 | 39 | 36 | 45 | 396 | 75 | Oui |
| Non renseigné | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Non |

| Modalité | Rappel | Précision | Faux positifs | Alertes | Écarts global : rappel / précision / FP / alertes (points) |
|---|---|---|---|---|---|
| Female | 31.58 % (18/57) | 37.50 % (18/48) | 9.71 % (30/309) | 13.11 % (48/366) | -8.85 / -8.84 / +0.80 / -0.83 |
| Male | 46.43 % (39/84) | 52.00 % (39/75) | 8.33 % (36/432) | 14.53 % (75/516) | +6.00 / +5.66 / -0.57 / +0.59 |
| Non renseigné | ND (0/0) † | ND (0/0) † | ND (0/0) † | ND (0/0) † | ND / ND / ND / ND |

## MaritalStatus

| Modalité | N | Groupes | Départs | Maintiens | TP | FP | FN | TN | Alertes | Effectif total suffisant selon la convention |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Divorced | 147 | 49 | 18 | 129 | 9 | 15 | 9 | 114 | 24 | Oui |
| Married | 420 | 140 | 54 | 366 | 15 | 27 | 39 | 339 | 42 | Oui |
| Non renseigné | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Non |
| Single | 315 | 105 | 69 | 246 | 33 | 24 | 36 | 222 | 57 | Oui |

| Modalité | Rappel | Précision | Faux positifs | Alertes | Écarts global : rappel / précision / FP / alertes (points) |
|---|---|---|---|---|---|
| Divorced | 50.00 % (9/18) † | 37.50 % (9/24) † | 11.63 % (15/129) | 16.33 % (24/147) | +9.57 / -8.84 / +2.72 / +2.38 |
| Married | 27.78 % (15/54) | 35.71 % (15/42) | 7.38 % (27/366) | 10.00 % (42/420) | -12.65 / -10.63 / -1.53 / -3.95 |
| Non renseigné | ND (0/0) † | ND (0/0) † | ND (0/0) † | ND (0/0) † | ND / ND / ND / ND |
| Single | 47.83 % (33/69) | 57.89 % (33/57) | 9.76 % (24/246) | 18.10 % (57/315) | +7.40 / +11.55 / +0.85 / +4.15 |

## Lecture et limites

Les moins de 30 ans ont un rappel de 45/69 (65,22 %) contre 9/48 (18,75 %) pour les 30–39 ans. Leur taux de faux positifs est aussi plus élevé (24/138 contre 30/342). La détection et la charge d’erreurs se répartissent donc différemment selon l’âge. Chez les 40–49 ans, rappel et précision reposent respectivement sur 18 départs et 15 alertes. Chez les 50 ans et plus, les six départs sont manqués et la précision est non définie ; ces faibles dénominateurs interdisent une conclusion robuste.

Pour les modalités Female et Male, les rappels sont respectivement 18/57 (31,58 %) et 39/84 (46,43 %). Les faux positifs représentent 30/309 (9,71 %) et 36/432 (8,33 %) des maintiens. La différence de rappel mérite un suivi ; elle ne permet pas à elle seule d’attribuer une cause au genre.

Le rappel est de 33/69 (47,83 %) pour Single contre 15/54 (27,78 %) pour Married. Pour Divorced, les dénominateurs du rappel (18) et de la précision (24) sont faibles. Ces constats ne justifient pas de cibler une action RH selon la situation matrimoniale.

Les trois champs sont exclus des prédicteurs, mais d’autres variables peuvent leur être associées. Cet audit marginal ne mesure ni les interactions entre groupes ni une discrimination causale. Les prévalences diffèrent, les profils sont répétés et les effectifs salariés ne sont pas indépendants. Aucun test de significativité ni verdict d’équité globale n’est produit.

Pour la suite : documenter ces écarts dans le dossier éthique, examiner les facteurs associés et prévoir un suivi sur une cohorte indépendante avec effectifs suffisants. Aucune correction de seuil par groupe n’est appliquée sur ce test. Les actions de fidélisation seront motivées par les conditions de travail et évaluées prospectivement.

## Vérification et reproduction

Les trois découpages se réconcilient chacun avec la matrice globale. Le vérificateur indépendant utilise les matrices de confusion de scikit-learn, retrouve les populations depuis les sources, contrôle dénominateurs et divisions nulles. Les empreintes des données et des artefacts de phase 7 sont conservées. Les résultats détaillés restent dans `data/recommandations/disparites.json`, exclu de Git. La réserve historique du gel reste applicable.

```sh
.venv/bin/python scripts/auditer_disparites.py
.venv/bin/python scripts/verifier_disparites.py
```

La tâche 4 formulera les propositions RH ; elle n’est pas commencée.
