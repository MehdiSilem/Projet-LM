# Lecture et structures · Phase 2, tâche 2

Rapport issu de scripts/audit_structures.py sur les versions de référence inventoriées. Les types décrivent la forme des valeurs ; la signification des codes sera documentée en tâche 3.

Pour reproduire le contrôle depuis la racine du dépôt, exécuter `python3 scripts/audit_structures.py`. Un autre dossier de sources peut être passé en argument. Python standard suffit.

| Table | Lignes | Colonnes | Clé candidate |
|---|---:|---:|---|
| general_data.csv | 4 410 | 24 | EmployeeID |
| manager_survey_data.csv | 4 410 | 3 | EmployeeID |
| employee_survey_data.csv | 4 410 | 4 | EmployeeID |
| in_time.csv | 4 410 | 262 | Première colonne sans nom |
| out_time.csv | 4 410 | 262 | Première colonne sans nom |

## general_data.csv

4 410 lignes de données ; 24 colonnes. Octets ASCII compatibles UTF-8, séparateur virgule.

| Colonne | Types observés hors valeurs manquantes | NA | Vides |
|---|---|---:|---:|
| Age | entier | 0 | 0 |
| Attrition | texte | 0 | 0 |
| BusinessTravel | texte | 0 | 0 |
| Department | texte | 0 | 0 |
| DistanceFromHome | entier | 0 | 0 |
| Education | entier | 0 | 0 |
| EducationField | texte | 0 | 0 |
| EmployeeCount | entier | 0 | 0 |
| EmployeeID | entier | 0 | 0 |
| Gender | texte | 0 | 0 |
| JobLevel | entier | 0 | 0 |
| JobRole | texte | 0 | 0 |
| MaritalStatus | texte | 0 | 0 |
| MonthlyIncome | entier | 0 | 0 |
| NumCompaniesWorked | entier | 19 | 0 |
| Over18 | texte | 0 | 0 |
| PercentSalaryHike | entier | 0 | 0 |
| StandardHours | entier | 0 | 0 |
| StockOptionLevel | entier | 0 | 0 |
| TotalWorkingYears | entier | 9 | 0 |
| TrainingTimesLastYear | entier | 0 | 0 |
| YearsAtCompany | entier | 0 | 0 |
| YearsSinceLastPromotion | entier | 0 | 0 |
| YearsWithCurrManager | entier | 0 | 0 |

## manager_survey_data.csv

4 410 lignes de données ; 3 colonnes. Octets ASCII compatibles UTF-8, séparateur virgule.

| Colonne | Types observés hors valeurs manquantes | NA | Vides |
|---|---|---:|---:|
| EmployeeID | entier | 0 | 0 |
| JobInvolvement | entier | 0 | 0 |
| PerformanceRating | entier | 0 | 0 |

## employee_survey_data.csv

4 410 lignes de données ; 4 colonnes. Octets ASCII compatibles UTF-8, séparateur virgule.

| Colonne | Types observés hors valeurs manquantes | NA | Vides |
|---|---|---:|---:|
| EmployeeID | entier | 0 | 0 |
| EnvironmentSatisfaction | entier | 25 | 0 |
| JobSatisfaction | entier | 20 | 0 |
| WorkLifeBalance | entier | 38 | 0 |

## in_time.csv

4 410 lignes de données ; 262 colonnes. Octets ASCII compatibles UTF-8, séparateur virgule.

| Colonne | Types observés hors valeurs manquantes | NA | Vides |
|---|---|---:|---:|
| (en-tête vide, première colonne) | entier | 0 | 0 |
| 261 colonnes datées, de 2015-01-01 à 2015-12-31 | horodatage | 109080 | 0 |

La première colonne contient les identifiants sous forme entière ; elle sera nommée EmployeeID lors de la lecture préparatoire.

## out_time.csv

4 410 lignes de données ; 262 colonnes. Octets ASCII compatibles UTF-8, séparateur virgule.

| Colonne | Types observés hors valeurs manquantes | NA | Vides |
|---|---|---:|---:|
| (en-tête vide, première colonne) | entier | 0 | 0 |
| 261 colonnes datées, de 2015-01-01 à 2015-12-31 | horodatage | 109080 | 0 |

La première colonne contient les identifiants sous forme entière ; elle sera nommée EmployeeID lors de la lecture préparatoire.

## Bilan de lecture

Les cinq tables se lisent sans erreur de largeur de ligne ni doublon d’en-tête. Les marqueurs observés sont indiqués ci-dessus. La clé candidate est identifiée dans chaque table ; son unicité et la correspondance des salariés seront contrôlées en tâche 4. Les contrôles métier et la cohérence des paires horaires relèvent des tâches 5 et 6.
