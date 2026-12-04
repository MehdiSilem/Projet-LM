# Qualité RH et enquêtes · Phase 2, tâche 5

Audit reproductible avec Python standard depuis la racine du dépôt.

`python3 scripts/audit_qualite_rh.py`

Un autre dossier de sources peut être passé en argument. Les règles suivent le dictionnaire CESI ; les catégories sans nomenclature fournie sont décrites par leurs valeurs observées. Les contrôles portent sur les données brutes.

## Valeurs manquantes

| Table et colonne | NA | Vides | Total | Pourcentage des lignes |
|---|---:|---:|---:|---:|
| general_data.csv · NumCompaniesWorked | 19 | 0 | 19 | 0.43 % |
| general_data.csv · TotalWorkingYears | 9 | 0 | 9 | 0.20 % |
| general_data.csv · lignes avec au moins une valeur manquante | — | — | 28 | 0.63 % |
| manager_survey_data.csv · lignes avec au moins une valeur manquante | — | — | 0 | 0.00 % |
| employee_survey_data.csv · EnvironmentSatisfaction | 25 | 0 | 25 | 0.57 % |
| employee_survey_data.csv · JobSatisfaction | 20 | 0 | 20 | 0.45 % |
| employee_survey_data.csv · WorkLifeBalance | 38 | 0 | 38 | 0.86 % |
| employee_survey_data.csv · lignes avec au moins une valeur manquante | — | — | 83 | 1.88 % |

## Types et domaines

Les colonnes quantitatives et les codes d’échelle attendus sont contrôlés comme entiers. Les mesures d’âge, de distance, de salaire et d’heures contractuelles doivent être positives ; les autres dénombrements sont contrôlés comme non négatifs. Ces règles constituent des contrôles de plausibilité. Les échelles bornées de 1 à 4 ou de 1 à 5 proviennent du sujet.

| Table et colonne | Erreurs de type entier | Valeurs hors domaine ou négatives | Min observé | Max observé |
|---|---:|---:|---:|---:|
| general_data.csv · Age | 0 | 0 | 18 | 60 |
| general_data.csv · DistanceFromHome | 0 | 0 | 1 | 29 |
| general_data.csv · Education | 0 | 0 | 1 | 5 |
| general_data.csv · EmployeeCount | 0 | 0 | 1 | 1 |
| general_data.csv · EmployeeID | 0 | 0 | 1 | 4410 |
| general_data.csv · JobLevel | 0 | 0 | 1 | 5 |
| general_data.csv · MonthlyIncome | 0 | 0 | 10090 | 199990 |
| general_data.csv · NumCompaniesWorked | 0 | 0 | 0 | 9 |
| general_data.csv · PercentSalaryHike | 0 | 0 | 11 | 25 |
| general_data.csv · StandardHours | 0 | 0 | 8 | 8 |
| general_data.csv · StockOptionLevel | 0 | 0 | 0 | 3 |
| general_data.csv · TotalWorkingYears | 0 | 0 | 0 | 40 |
| general_data.csv · TrainingTimesLastYear | 0 | 0 | 0 | 6 |
| general_data.csv · YearsAtCompany | 0 | 0 | 0 | 40 |
| general_data.csv · YearsSinceLastPromotion | 0 | 0 | 0 | 15 |
| general_data.csv · YearsWithCurrManager | 0 | 0 | 0 | 17 |
| manager_survey_data.csv · EmployeeID | 0 | 0 | 1 | 4410 |
| manager_survey_data.csv · JobInvolvement | 0 | 0 | 1 | 4 |
| manager_survey_data.csv · PerformanceRating | 0 | 0 | 3 | 4 |
| employee_survey_data.csv · EmployeeID | 0 | 0 | 1 | 4410 |
| employee_survey_data.csv · EnvironmentSatisfaction | 0 | 0 | 1 | 4 |
| employee_survey_data.csv · JobSatisfaction | 0 | 0 | 1 | 4 |
| employee_survey_data.csv · WorkLifeBalance | 0 | 0 | 1 | 4 |

Total des écarts aux règles numériques ci-dessus : 0.

## Modalités et colonnes constantes

Effectifs bruts, hors NA et valeurs vides. Les modalités de StockOptionLevel et d’Over18 sont observées ; leur signification détaillée reste à confirmer.

| Colonne | Valeurs et effectifs | Contrôle |
|---|---|---|
| Attrition | No (3699), Yes (711) | 0 valeur hors nomenclature |
| BusinessTravel | Non-Travel (450), Travel_Frequently (831), Travel_Rarely (3129) | 0 valeur hors nomenclature |
| Department | Human Resources (189), Research & Development (2883), Sales (1338) | Nomenclature détaillée à confirmer |
| Education | 1 (510), 2 (846), 3 (1716), 4 (1194), 5 (144) | Échelle contrôlée ci-dessus |
| EducationField | Human Resources (81), Life Sciences (1818), Marketing (477), Medical (1392), Other (246), Technical Degree (396) | Nomenclature détaillée à confirmer |
| EmployeeCount | 1 (4410) | Échelle contrôlée ci-dessus ; constante observée |
| Gender | Female (1764), Male (2646) | Nomenclature détaillée à confirmer |
| JobLevel | 1 (1629), 2 (1602), 3 (654), 4 (318), 5 (207) | Échelle contrôlée ci-dessus |
| JobRole | Healthcare Representative (393), Human Resources (156), Laboratory Technician (777), Manager (306), Manufacturing Director (435), Research Director (240), Research Scientist (876), Sales Executive (978), Sales Representative (249) | Nomenclature détaillée à confirmer |
| MaritalStatus | Divorced (981), Married (2019), Single (1410) | 0 valeur hors nomenclature |
| Over18 | Y (4410) | Nomenclature détaillée à confirmer ; constante observée |
| StandardHours | 8 (4410) | Heures par jour ; domaine numérique contrôlé ci-dessus ; constante observée |
| StockOptionLevel | 0 (1893), 1 (1788), 2 (474), 3 (255) | Nomenclature détaillée à confirmer |
| JobInvolvement | 1 (249), 2 (1125), 3 (2604), 4 (432) | Échelle contrôlée ci-dessus |
| PerformanceRating | 3 (3732), 4 (678) | Échelle contrôlée ci-dessus |
| EnvironmentSatisfaction | 1 (845), 2 (856), 3 (1350), 4 (1334) | Échelle contrôlée ci-dessus |
| JobSatisfaction | 1 (860), 2 (840), 3 (1323), 4 (1367) | Échelle contrôlée ci-dessus |
| WorkLifeBalance | 1 (239), 2 (1019), 3 (2660), 4 (454) | Échelle contrôlée ci-dessus |

## Cohérences croisées

Les contrôles suivants signalent les cas à examiner. La comparaison ancienneté/expérience dépend de la définition CESI de l’expérience sur le même type de poste. La borne âge − 18 est une hypothèse descriptive de début de carrière à l’âge adulte.

| Règle de signalement | Lignes évaluables | Lignes signalées |
|---|---:|---:|
| Ancienneté supérieure à l’âge | 4410 | 0 |
| Expérience supérieure à l’âge | 4401 | 0 |
| Ancienneté supérieure à l’expérience déclarée | 4401 | 0 |
| Années avec le manager supérieures à l’ancienneté | 4410 | 0 |
| Années depuis l’augmentation/promotion supérieures à l’ancienneté | 4410 | 0 |
| Expérience supérieure à âge − 18 | 4401 | 0 |
| Over18 = Y avec Age ≤ 18, selon le libellé strict « plus de 18 ans » | 4410 | 24 |

## Cible

Valeurs manquantes : 0. Valeurs hors Yes/No, hors manquants : 0.

- No : 3699 salariés, soit 83.88 %.
- Yes : 711 salariés, soit 16.12 %.

L’unité est un départ en 2016, dont le motif reste inconnu. Les effectifs décrivent les lignes reçues et incluent les profils RH répétés identifiés en tâche 4. Ces comptages servent à l’audit ; les comparaisons entre caractéristiques et cible sont prévues après séparation des données.

## Conséquences et traitements proposés

| Constat | Conséquence possible | Proposition à valider |
|---|---|---|
| NA dans deux variables RH et trois questions de l’enquête | Perte de lignes en cas de suppression systématique ; effacement du sens de la non-réponse | Conserver les lignes et représenter NA comme donnée manquante. Prévoir une imputation adaptée au type et, si pertinent, un indicateur de non-réponse. Apprendre les paramètres sur l’entraînement dans chaque pli, après séparation. |
| EmployeeCount, Over18 et StandardHours constants | Aucune variation pour expliquer les départs dans cette cohorte | Proposer leur retrait des prédicteurs. Conserver la référence contractuelle de 8 heures pour interpréter les horaires. |
| 24 lignes Over18 = Y avec Age = 18 dans les données reçues | Ambiguïté entre le libellé strict et une possible convention « 18 ans ou plus » | Conserver Age ; signaler l’ambiguïté au référent et conserver la source brute. Le retrait proposé de la constante Over18 évite de répercuter cette ambiguïté dans le modèle. |
| PerformanceRating ne présente que les codes 3 et 4 | Faible diversité de l’évaluation ; portée limitée aux modalités observées | Conserver les valeurs observées et discuter cette limite lors de l’interprétation du modèle. |
| Des définitions de codes restent incomplètes ; les champs promotion, formation et employeurs présentent des ambiguïtés de vocabulaire | Une interprétation métier peut varier avec la définition retenue | Maintenir les questions ouvertes du dictionnaire et vérifier auprès de l’encadrement avant de formuler des recommandations fondées sur ces champs. |
| Les départs représentent une classe minoritaire | Une prédiction systématique de maintien donne une exactitude élevée mais un rappel nul des départs | Suivre les métriques prévues au cadrage et fixer le protocole en phase 4. |

Les valeurs extrêmes numériques du tableau restent des observations à contextualiser. Les bornes contrôlées ne permettent pas à elles seules de certifier la validité métier de chaque montant ou ancienneté. Les décisions de traitement seront consolidées en tâche 7, puis appliquées lors de la préparation.
