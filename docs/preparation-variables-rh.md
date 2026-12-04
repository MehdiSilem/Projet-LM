# Préparation des variables RH · Phase 3, tâche 3

Travail vérifié le 4 décembre 2026 à partir de la table assemblée en tâche 2 et du [dictionnaire](dictionnaire-variables.md).

## Reproduction et format

Exécuter `python3 scripts/preparer_variables_rh.py` depuis la racine du dépôt. Le [script](../scripts/preparer_variables_rh.py) produit `data/interim/rh_enquetes_types.json`, dans le dossier local exclu de Git. Le format JSON a été retenu pour conserver les entiers, les chaînes et les valeurs nulles avec un schéma explicite, en utilisant Python standard.

La section `records` contient les 4 410 lignes et 29 champs. La section `schema` décrit les types de stockage, les champs autorisant une valeur nulle, les catégories ordinales et les rôles. La section `checks` conserve les effectifs et l’empreinte de l’entrée. Les variables quantitatives et les codes numériques sont des entiers. Les catégories textuelles et la cible Yes/No sont des chaînes. Les codes ordinaux gardent leur sens décrit dans le dictionnaire, notamment les notes PerformanceRating observées à 3 et 4.

## Valeurs manquantes

Les marqueurs NA sont convertis en `null`. Les valeurs présentes sont conservées exactement en valeur. L’imputation sera ajustée dans les plis d’entraînement lors de la modélisation.

| Champ | Valeurs nulles vérifiées |
|---|---:|
| NumCompaniesWorked | 19 |
| TotalWorkingYears | 9 |
| EnvironmentSatisfaction | 25 |
| JobSatisfaction | 20 |
| WorkLifeBalance | 38 |
| Chacun des 24 autres champs | 0 |

## Rôles et réserves

EmployeeID sert de clé et Attrition de cible. EmployeeCount, Over18 et StandardHours restent disponibles pour les contrôles et sont exclus de la liste des prédicteurs candidats. StandardHours conserve la référence contractuelle de 8 heures par jour.

Age, Gender et MaritalStatus sont conservés pour la description et l’audit d’équité. Leur inclusion prédictive reste soumise à l’arbitrage éthique prévu en D4. La liste de candidats courante les réserve donc à cet examen. Les 21 autres champs figurent comme candidats, avec les réserves du dictionnaire.

L’ambiguïté entre promotion et augmentation individuelle pour YearsSinceLastPromotion demeure. Les définitions CESI de TrainingTimesLastYear et NumCompaniesWorked, le sens détaillé de StockOptionLevel, les dates de mise à jour RH et la période évaluée par le manager restent à confirmer. Les 24 salariés âgés de 18 ans gardent Age = 18 et Over18 = Y conformément aux sources.

## Vérification

L’empreinte de la table d’entrée concorde avec la sortie de tâche 2. La population et la cible individuelle sont rapprochées des RH de référence. Les effectifs restent de 711 départs et 3 699 maintiens. Un contrôle indépendant après relecture du JSON vérifie chaque type et chaque valeur par comparaison à la table CSV, ainsi que l’exclusion des constantes de la liste des candidats.
