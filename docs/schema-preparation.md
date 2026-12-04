# Table d’analyse · Règles de préparation validées

Règles du 4 décembre 2026, acceptées par la demande de passage à la tâche 2 en réponse à la validation proposée. Une ligne représente un salarié. Sur les sources de référence, la table attendue comprend 4 410 lignes et 32 colonnes : 24 champs RH, 5 réponses issues des enquêtes et 3 indicateurs de pointage. Les définitions, unités et échelles figurent dans le [dictionnaire](dictionnaire-variables.md).

## Décisions retenues

| Décision | Règle retenue et contrôle |
|---|---|
| D1 · Population | Partir des RH et joindre chaque enquête en un-à-un sur EmployeeID. Après chaque jointure, retrouver exactement les mêmes identifiants et la même cible pour chacun, soit 711 départs et 3 699 maintiens. Réserver l’identifiant aux contrôles et la cible à l’évaluation ou à l’apprentissage supervisé. |
| D2 · Données manquantes | Représenter les NA comme manquants et vérifier leurs effectifs colonne par colonne. Conserver les sources brutes. Les imputations et l’éventuel ajout d’indicateurs de non-réponse relèvent du pipeline ajusté sur l’entraînement. |
| D3 · Constantes | Conserver les trois constantes dans la table pour la traçabilité et les exclure des prédicteurs. StandardHours documente les 8 heures contractuelles par jour. |
| D4 · Variables à interpréter | Conserver Age et les notes PerformanceRating observées (3 ou 4). Réserver l’usage prédictif des variables personnelles à un arbitrage éthique. Reporter les incertitudes du dictionnaire, notamment sur la dernière promotion ou augmentation. |
| D5 · Horaires | Apparier par identifiant et date. Retenir deux horodatages valides à la date attendue avec une amplitude strictement comprise entre 0 et 24 h. Calculer les trois indicateurs ci-dessous. Vérifier 1 041 930 paires au total et 225 à 248 par salarié. |
| D6 · Journées longues | Inclure les cinq amplitudes supérieures à 12 h dans le calcul principal. En tâche 5, mesurer en minutes, pour chaque salarié concerné, la différence de moyenne avec et sans ces journées. Documenter les écarts avant toute révision du traitement. |
| D7 · Profils répétés | Conserver chaque identifiant distinct. En phase 4, définir la clé de groupe sans la cible et l’utiliser exclusivement pour maintenir un profil dans une même partition. |

## Colonnes attendues

| Source | Champs | Type et usage prévus |
|---|---|---|
| RH | `EmployeeID` | Entier unique, clé de jointure |
| RH | `Attrition` | Cible Yes/No, départ en 2016 |
| RH | `Age`, `Gender`, `MaritalStatus` | Âge entier et catégories personnelles, descriptives et disponibles pour l’audit d’équité |
| RH | `EmployeeCount`, `Over18`, `StandardHours` | Constantes de contrôle |
| RH | `BusinessTravel`, `Department`, `EducationField`, `JobRole` | Catégories candidates |
| RH | `Education`, `JobLevel`, `StockOptionLevel` | Codes entiers, interprétation selon le dictionnaire |
| RH | `DistanceFromHome`, `MonthlyIncome`, `PercentSalaryHike`, `TrainingTimesLastYear`, `YearsAtCompany`, `YearsSinceLastPromotion`, `YearsWithCurrManager` | Mesures et dénombrements entiers candidats |
| RH | `NumCompaniesWorked`, `TotalWorkingYears` | Entiers avec respectivement 19 et 9 valeurs manquantes attendues |
| Enquête manager | `JobInvolvement`, `PerformanceRating` | Notes ordinales candidates |
| Enquête salariés | `EnvironmentSatisfaction`, `JobSatisfaction`, `WorkLifeBalance` | Notes ordinales avec respectivement 25, 20 et 38 non-réponses attendues |
| Entrées et sorties 2015 | `AmplitudeMoyenneHeures` | Moyenne des durées sortie moins entrée, en heures, sur les paires valides du salarié. Valeur manquante si aucune paire valide. Candidate à l’essai avec horaires. |
| Entrées et sorties 2015 | `JoursPointes` | Nombre entier de paires valides pour ce salarié. Contrôle de disponibilité. |
| Entrées et sorties 2015 | `CouverturePointages` | Proportion de journées renseignées, calculée comme JoursPointes divisé par le nombre de dates avec au moins une observation dans la cohorte (249 sur les 261 dates sources). Indicateur de couverture. |

Les contrôles et les dénominateurs proviennent de la [synthèse de phase 2](synthese-audit.md). La première jointure correspond à la tâche 2, après inscription de la décision du porteur du projet dans le [journal](journal.md).
