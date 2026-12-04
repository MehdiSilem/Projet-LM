# Facteurs prédictifs · Phase 8, tâche 2

Actualisation après clôture : les sept tâches de phase 8 sont réalisées ; les annonces de tâches futures ci-dessous décrivent la situation lors de la rédaction initiale. Voir la [revue finale](revue-phase-08.md).

Diagnostic post-test du modèle gelé sans horaires, sur 882 salariés et 294 groupes. AP initiale : 0,428008. Les 21 variables et le bloc expérience ont chacun été permutés 30 fois selon le [cadre fixé](cadre-recommandations.md). Aucun ajustement du modèle ni changement de seuil.

## Résultats

L’importance interne (MDI) décrit la contribution aux réductions d’impureté lors de l’entraînement, regroupée par variable source. Elle n’est pas un pourcentage d’effet causal. La permutation mesure la baisse d’AP lorsque les valeurs sont transférées entre groupes de profils. Les deux mesures ne sont pas sur la même échelle.

| Rang permutation | Variable | MDI | Δ AP moyen | Écart-type | Minimum | Maximum |
|---|---|---:|---:|---:|---:|---:|
| 1 | TotalWorkingYears | 0.1518620603545454 | 0.076966 | 0.027460 | 0.013542 | 0.119962 |
| 2 | EnvironmentSatisfaction | 0.04346709604498192 | 0.040993 | 0.014196 | 0.014210 | 0.072598 |
| 3 | JobSatisfaction | 0.04476801082552644 | 0.031248 | 0.014104 | 0.003663 | 0.059974 |
| 4 | NumCompaniesWorked | 0.0446757378341419 | 0.026776 | 0.008590 | 0.004407 | 0.038741 |
| 5 | YearsAtCompany | 0.1158370626767028 | 0.017619 | 0.028643 | -0.054230 | 0.067511 |
| 6 | Department | 0.02325194812225283 | 0.013290 | 0.006150 | -0.002028 | 0.025833 |
| 7 | BusinessTravel | 0.08088674810343693 | 0.013121 | 0.033532 | -0.045002 | 0.082998 |
| 8 | JobRole | 0.04366846341063683 | 0.008532 | 0.004894 | -0.001377 | 0.016577 |
| 9 | EducationField | 0.02666609972868248 | 0.007882 | 0.005219 | -0.002246 | 0.017810 |
| 10 | DistanceFromHome | 0.03397630734622234 | 0.005198 | 0.004855 | -0.007385 | 0.011368 |
| 11 | Education | 0.026174072214866274 | 0.004353 | 0.004020 | -0.002929 | 0.010478 |
| 12 | WorkLifeBalance | 0.03604193456920049 | 0.003373 | 0.007490 | -0.011098 | 0.021466 |
| 13 | YearsWithCurrManager | 0.09399536751680024 | 0.003338 | 0.023961 | -0.048641 | 0.045580 |
| 14 | JobInvolvement | 0.024331295906803573 | 0.000638 | 0.006768 | -0.016088 | 0.010000 |
| 15 | JobLevel | 0.030692544242384285 | -0.001222 | 0.008106 | -0.016425 | 0.019902 |
| 16 | TrainingTimesLastYear | 0.02517172613473115 | -0.001246 | 0.004784 | -0.011428 | 0.014837 |
| 17 | MonthlyIncome | 0.058220064143111115 | -0.002105 | 0.007870 | -0.017170 | 0.013096 |
| 18 | PercentSalaryHike | 0.03630496163570141 | -0.002694 | 0.005392 | -0.012879 | 0.007343 |
| 19 | StockOptionLevel | 0.020322992309949547 | -0.003627 | 0.003960 | -0.011994 | 0.002860 |
| 20 | PerformanceRating | 0.013655041646313077 | -0.003798 | 0.002416 | -0.006958 | 0.002350 |
| 21 | YearsSinceLastPromotion | 0.026030465233009118 | -0.008380 | 0.005590 | -0.020105 | 0.000801 |
| Bloc séparé | Bloc expérience | Non applicable | 0.190587 | 0.034826 | 0.113483 | 0.260406 |

![Importances par permutation](figures/phase-08/importances-permutation.png)

## Interprétation et rapprochement métier

L’expérience totale est première en permutation individuelle (baisse moyenne d’AP ≈ 0,077), suivie de la satisfaction de l’environnement (0,041), de la satisfaction du poste (0,031) et du nombre d’entreprises précédentes (0,027). Ces facteurs sont utiles à ce modèle sur cette population. Leur importance ne donne pas le sens d’un effet ni une action à appliquer à une personne.

Le bloc expérience atteint une baisse moyenne d’AP ≈ 0,191. Son transfert conjoint révèle une information partagée que les permutations séparées ne résument pas. Il ne faut pas additionner son importance à celles de ses quatre composantes. La forte corrélation ancienneté/temps avec le manager (0,8414 dans l’exploration) explique pourquoi une lecture variable par variable est insuffisante.

Les deux satisfactions rejoignent les associations décrites dans l’[exploration](consolidation-exploration.md). Les déplacements fréquents restent une piste métier, même si BusinessTravel n’est pas la variable prédictive dominante. L’ancienneté pourra contextualiser des propositions d’accompagnement ; le nombre d’employeurs passés ne constitue pas un levier de fidélisation ni un motif de traitement défavorable. Les horaires ne figurent pas dans ce modèle.

Plusieurs variations moyennes sont négatives, notamment YearsSinceLastPromotion. Elles sont conservées : le mélange peut améliorer le classement sur cette partition. Cela ne démontre ni l’inutilité générale du champ ni un effet protecteur d’une absence de promotion. Aucune variable n’est supprimée après cette observation.

## Limites et vérifications

Les segments montrent minimum et maximum des 30 permutations, et l’écart-type décrit leur dispersion. Ce ne sont pas des intervalles de confiance ; une proximité de rang ou un intervalle recouvrant zéro doit être interprété prudemment. La MDI peut favoriser des variables offrant davantage de possibilités de découpage. Les corrélations peuvent masquer une contribution individuelle et la permutation créer des profils peu plausibles.

Les mêmes bijections entre groupes de trois sont utilisées pour toutes les variables, avec transfert par rang des identifiants. Le bloc conserve les relations internes entre ses variables, mais pas leurs relations avec les autres champs. Les analyses utilisent un test déjà connu et ne constituent pas une nouvelle preuve de généralisation.

Les probabilités originales sont identiques aux scores test sauvegardés. La somme des importances sources vaut 1. L’état en mémoire du pipeline et les empreintes des données, du modèle et des résultats sont contrôlés avant/après. Le registre local `data/recommandations/explicabilite.json` conserve les 660 variations d’AP, les permutations et les empreintes. Il reste exclu de Git.

```sh
.venv/bin/python scripts/expliquer_modele.py
.venv/bin/python scripts/verifier_explicabilite.py
```

La première commande reconstruit uniquement le diagnostic post-test ; la seconde vérifie les sorties conservées. Les recommandations concrètes sont réservées à la tâche 4 et l’audit des disparités à la tâche 3. La réserve historique du gel de phase 7 reste applicable.
