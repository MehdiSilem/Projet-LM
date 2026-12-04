# Consolidation de l’exploration · Phase 5, tâche 6

Analyse du 4 décembre 2026 sur les 3 528 salariés et 1 176 groupes du développement. Les trois croisements ont été choisis avant leur calcul pour examiner le contexte d’ancienneté des associations observées sur déplacements, amplitude et satisfaction de l’environnement.

## Synthèse hiérarchisée des constats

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


## Dépendances entre mesures

Les corrélations de Spearman sont calculées sur les rangs, avec rang moyen pour les ex æquo et exclusion des valeurs manquantes paire par paire. La cible, les identifiants, les codes catégoriels et les contrôles de couverture sont exclus de la matrice. Age conserve un rôle descriptif. Une corrélation élevée peut signaler une information commune entre mesures. Les coefficients sont descriptifs et leur incertitude dépend notamment des groupes de profils.

| Mesure 1 | Mesure 2 | Salariés disponibles | Groupes | Spearman |
|---|---|---:|---:|---:|
| Age | DistanceFromHome | 3528 | 1176 | 0.0132 |
| Age | MonthlyIncome | 3528 | 1176 | -0.0488 |
| Age | NumCompaniesWorked | 3511 | 1176 | 0.3676 |
| Age | PercentSalaryHike | 3528 | 1176 | -0.0473 |
| Age | TotalWorkingYears | 3523 | 1176 | 0.6498 |
| Age | TrainingTimesLastYear | 3528 | 1176 | -0.0275 |
| Age | YearsAtCompany | 3528 | 1176 | 0.2517 |
| Age | YearsSinceLastPromotion | 3528 | 1176 | 0.1771 |
| Age | YearsWithCurrManager | 3528 | 1176 | 0.1960 |
| Age | AmplitudeMoyenneHeures | 3528 | 1176 | -0.0111 |
| DistanceFromHome | MonthlyIncome | 3528 | 1176 | -0.0184 |
| DistanceFromHome | NumCompaniesWorked | 3511 | 1176 | -0.0315 |
| DistanceFromHome | PercentSalaryHike | 3528 | 1176 | 0.0464 |
| DistanceFromHome | TotalWorkingYears | 3523 | 1176 | 0.0146 |
| DistanceFromHome | TrainingTimesLastYear | 3528 | 1176 | 0.0077 |
| DistanceFromHome | YearsAtCompany | 3528 | 1176 | 0.0291 |
| DistanceFromHome | YearsSinceLastPromotion | 3528 | 1176 | 0.0180 |
| DistanceFromHome | YearsWithCurrManager | 3528 | 1176 | 0.0394 |
| DistanceFromHome | AmplitudeMoyenneHeures | 3528 | 1176 | 0.0289 |
| MonthlyIncome | NumCompaniesWorked | 3511 | 1176 | -0.0425 |
| MonthlyIncome | PercentSalaryHike | 3528 | 1176 | 0.0275 |
| MonthlyIncome | TotalWorkingYears | 3523 | 1176 | -0.0465 |
| MonthlyIncome | TrainingTimesLastYear | 3528 | 1176 | 0.0243 |
| MonthlyIncome | YearsAtCompany | 3528 | 1176 | 0.0157 |
| MonthlyIncome | YearsSinceLastPromotion | 3528 | 1176 | 0.0319 |
| MonthlyIncome | YearsWithCurrManager | 3528 | 1176 | -0.0045 |
| MonthlyIncome | AmplitudeMoyenneHeures | 3528 | 1176 | -0.0376 |
| NumCompaniesWorked | PercentSalaryHike | 3511 | 1176 | 0.0115 |
| NumCompaniesWorked | TotalWorkingYears | 3506 | 1176 | 0.3331 |
| NumCompaniesWorked | TrainingTimesLastYear | 3511 | 1176 | -0.0105 |
| NumCompaniesWorked | YearsAtCompany | 3511 | 1176 | -0.1440 |
| NumCompaniesWorked | YearsSinceLastPromotion | 3511 | 1176 | -0.0363 |
| NumCompaniesWorked | YearsWithCurrManager | 3511 | 1176 | -0.1113 |
| NumCompaniesWorked | AmplitudeMoyenneHeures | 3511 | 1176 | -0.0021 |
| PercentSalaryHike | TotalWorkingYears | 3523 | 1176 | -0.0510 |
| PercentSalaryHike | TrainingTimesLastYear | 3528 | 1176 | -0.0320 |
| PercentSalaryHike | YearsAtCompany | 3528 | 1176 | -0.0531 |
| PercentSalaryHike | YearsSinceLastPromotion | 3528 | 1176 | -0.0475 |
| PercentSalaryHike | YearsWithCurrManager | 3528 | 1176 | -0.0702 |
| PercentSalaryHike | AmplitudeMoyenneHeures | 3528 | 1176 | 0.0071 |
| TotalWorkingYears | TrainingTimesLastYear | 3523 | 1176 | -0.0479 |
| TotalWorkingYears | YearsAtCompany | 3523 | 1176 | 0.6063 |
| TotalWorkingYears | YearsSinceLastPromotion | 3523 | 1176 | 0.3316 |
| TotalWorkingYears | YearsWithCurrManager | 3523 | 1176 | 0.5113 |
| TotalWorkingYears | AmplitudeMoyenneHeures | 3523 | 1176 | -0.0221 |
| TrainingTimesLastYear | YearsAtCompany | 3528 | 1176 | -0.0260 |
| TrainingTimesLastYear | YearsSinceLastPromotion | 3528 | 1176 | -0.0069 |
| TrainingTimesLastYear | YearsWithCurrManager | 3528 | 1176 | -0.0269 |
| TrainingTimesLastYear | AmplitudeMoyenneHeures | 3528 | 1176 | -0.0229 |
| YearsAtCompany | YearsSinceLastPromotion | 3528 | 1176 | 0.4975 |
| YearsAtCompany | YearsWithCurrManager | 3528 | 1176 | 0.8414 |
| YearsAtCompany | AmplitudeMoyenneHeures | 3528 | 1176 | -0.0393 |
| YearsSinceLastPromotion | YearsWithCurrManager | 3528 | 1176 | 0.4412 |
| YearsSinceLastPromotion | AmplitudeMoyenneHeures | 3528 | 1176 | -0.0270 |
| YearsWithCurrManager | AmplitudeMoyenneHeures | 3528 | 1176 | -0.0562 |

## Croisements avec l’ancienneté

Les classes d’ancienneté utilisent les bornes 3, 5 et 10 ans, déjà fixées à la tâche 4. Les quartiles d’amplitude utilisent les bornes de tâche 5, conservées exactement dans le JSON. Les intervalles sont ouverts à gauche et fermés à droite avec inclusion des valeurs inférieures dans la première classe. Les ex æquo restent ensemble.

Le repère de moins de 30 salariés est choisi pour signaler visuellement des petits effectifs. Il ne garantit aucune précision au-dessus de ce seuil. Les nombres de groupes sont aussi indiqués. Des membres d’un groupe peuvent appartenir à des niveaux différents de satisfaction ou d’amplitude.

### BusinessTravel

| Classe ancienneté | Niveau | Salariés | Groupes | Départs | Maintiens | Taux |
|---|---|---:|---:|---:|---:|---:|
| 1 | Non-Travel | 129 | 43 | 15 | 114 | 11.63 % |
| 1 | Travel_Rarely | 780 | 260 | 174 | 606 | 22.31 % |
| 1 | Travel_Frequently | 204 | 68 | 99 | 105 | 48.53 % |
| 2 | Non-Travel | 72 | 24 | 9 | 63 | 12.50 % |
| 2 | Travel_Rarely | 567 | 189 | 75 | 492 | 13.23 % |
| 2 | Travel_Frequently | 99 | 33 | 24 | 75 | 24.24 % |
| 3 | Non-Travel | 96 | 32 | 0 | 96 | 0.00 % |
| 3 | Travel_Rarely | 765 | 255 | 96 | 669 | 12.55 % |
| 3 | Travel_Frequently | 234 | 78 | 36 | 198 | 15.38 % |
| 4 | Non-Travel | 72 | 24 | 0 | 72 | 0.00 % |
| 4 | Travel_Rarely | 405 | 135 | 33 | 372 | 8.15 % |
| 4 | Travel_Frequently | 105 | 35 | 9 | 96 | 8.57 % |

### AmplitudeMoyenneHeures

| Classe ancienneté | Niveau | Salariés | Groupes | Départs | Maintiens | Taux |
|---|---|---:|---:|---:|---:|---:|
| 1 | Q1 | 271 | 93 | 42 | 229 | 15.50 % |
| 1 | Q2 | 275 | 96 | 34 | 241 | 12.36 % |
| 1 | Q3 | 252 | 88 | 62 | 190 | 24.60 % |
| 1 | Q4 | 315 | 105 | 150 | 165 | 47.62 % |
| 2 | Q1 | 188 | 65 | 12 | 176 | 6.38 % |
| 2 | Q2 | 160 | 56 | 15 | 145 | 9.38 % |
| 2 | Q3 | 214 | 73 | 30 | 184 | 14.02 % |
| 2 | Q4 | 176 | 59 | 51 | 125 | 28.98 % |
| 3 | Q1 | 240 | 84 | 25 | 215 | 10.42 % |
| 3 | Q2 | 321 | 114 | 22 | 299 | 6.85 % |
| 3 | Q3 | 281 | 103 | 28 | 253 | 9.96 % |
| 3 | Q4 | 253 | 85 | 57 | 196 | 22.53 % |
| 4 | Q1 | 183 | 64 | 15 | 168 | 8.20 % |
| 4 | Q2 | 126 | 46 | 6 | 120 | 4.76 % |
| 4 | Q3 | 135 | 47 | 9 | 126 | 6.67 % |
| 4 | Q4 | 138 | 46 | 12 | 126 | 8.70 % |

### EnvironmentSatisfaction

| Classe ancienneté | Niveau | Salariés | Groupes | Départs | Maintiens | Taux |
|---|---|---:|---:|---:|---:|---:|
| 1 | 1 | 250 | 84 | 85 | 165 | 34.00 % |
| 1 | 2 | 205 | 69 | 60 | 145 | 29.27 % |
| 1 | 3 | 312 | 105 | 69 | 243 | 22.12 % |
| 1 | 4 | 337 | 113 | 71 | 266 | 21.07 % |
| 1 | Manquant | 9 | 7 | 3 | 6 | 33.33 % |
| 2 | 1 | 153 | 51 | 39 | 114 | 25.49 % |
| 2 | 2 | 117 | 39 | 12 | 105 | 10.26 % |
| 2 | 3 | 235 | 79 | 30 | 205 | 12.77 % |
| 2 | 4 | 231 | 77 | 27 | 204 | 11.69 % |
| 2 | Manquant | 2 | 2 | 0 | 2 | 0.00 % |
| 3 | 1 | 162 | 55 | 24 | 138 | 14.81 % |
| 3 | 2 | 245 | 82 | 27 | 218 | 11.02 % |
| 3 | 3 | 337 | 113 | 45 | 292 | 13.35 % |
| 3 | 4 | 344 | 115 | 36 | 308 | 10.47 % |
| 3 | Manquant | 7 | 7 | 0 | 7 | 0.00 % |
| 4 | 1 | 105 | 35 | 15 | 90 | 14.29 % |
| 4 | 2 | 105 | 35 | 6 | 99 | 5.71 % |
| 4 | 3 | 198 | 66 | 12 | 186 | 6.06 % |
| 4 | 4 | 173 | 58 | 9 | 164 | 5.20 % |
| 4 | Manquant | 1 | 1 | 0 | 1 | 0.00 % |

## Figures

![Corrélations](figures/phase-05/correlations-developpement.png)

![Croisements](figures/phase-05/croisements-anciennete.png)

## Limites communes

Ces analyses sont exploratoires sur une cohorte synthétique. Les tableaux conditionnent une association sur des classes d’ancienneté, avec un ajustement partiel du contexte. Les facteurs possibles tels que métier, âge et expérience restent à considérer. Les comparaisons multiples et leur sélection après exploration limitent toute conclusion confirmatoire. Les profils répétés réduisent l’indépendance des observations.

Les hypothèses métier demanderont une évaluation terrain pour établir des effets causaux. Les définitions ambiguës du dictionnaire restent applicables. Les coûts RH et l’arbitrage éthique sur les horaires restent ouverts. La grille de modèles, les variantes et les partitions de phase 4 constituent le protocole de référence pour la suite.

Reproduction avec `.venv/bin/python scripts/consolider_exploration.py`. Les effectifs de chaque croisement totalisent 3 528 salariés et 570 départs.
