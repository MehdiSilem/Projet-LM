# Dictionnaire des variables · Phase 2, tâche 3

## Sources et conventions

Les définitions proviennent du sujet CESI « IA for HumanForYou », rubrique Projet, consulté dans ce chat. Les noms exacts et les formes de valeurs proviennent du [rapport de lecture](audit-structures.md). Les définitions absentes ou ambiguës sont recensées en fin de document.

La référence de prédiction est fin 2015. Les colonnes RH sont rattachées à 2015 selon le cadrage pédagogique ; leur date précise de mise à jour reste à confirmer. La cible décrit l’issue de 2016. Un code entier peut représenter une catégorie ordonnée. Les rôles indiqués sont proposés pour les phases suivantes et restent à confirmer après audit.

## Données RH · general_data.csv

| Colonne exacte | Définition et unité ou modalités | Nature et rôle envisagé |
|---|---|---|
| `Age` | Âge en 2015, en années. | Quantitative ; description et examen des biais. |
| `Attrition` | Départ de l’entreprise pendant 2016 ; Yes = départ, No = maintien. Le motif du départ est inconnu. | Cible binaire. |
| `BusinessTravel` | Fréquence des déplacements professionnels en 2015 ; Non-Travel = jamais, Travel_Rarely = rarement, Travel_Frequently = fréquemment. | Catégorie ordonnée ; prédicteur potentiel. |
| `Department` | Département d’affectation ; sens déduit du nom de colonne, absent de la liste de définitions CESI consultée. | Catégorie nominale ; prédicteur potentiel à documenter. |
| `DistanceFromHome` | Distance domicile-entreprise en kilomètres. | Quantitative ; prédicteur potentiel. |
| `Education` | Niveau d’études ; 1 = avant College (équivalent bac), 2 = College (bac+2), 3 = Bachelor (bac+3), 4 = Master (bac+5), 5 = PhD (doctorat), selon les équivalences du sujet. | Catégorie ordonnée ; prédicteur potentiel. |
| `EducationField` | Domaine principal d’études. | Catégorie nominale ; prédicteur potentiel. |
| `EmployeeCount` | Indicateur valant 1 lorsque le salarié est compté dans l’effectif de 2015. | Indicateur de population ; utilité à examiner si constant. |
| `EmployeeID` | Identifiant anonymisé commun aux sources. | Clé de rapprochement ; unicité à vérifier en tâche 4. |
| `Gender` | Sexe du salarié selon le sujet. | Catégorie nominale ; description et examen des biais. |
| `JobLevel` | Niveau hiérarchique de 1 à 5. | Catégorie ordonnée ; prédicteur potentiel. |
| `JobRole` | Métier exercé dans l’entreprise. | Catégorie nominale ; prédicteur potentiel. |
| `MaritalStatus` | Situation familiale ; célibataire, marié ou divorcé selon le sujet. | Catégorie nominale ; description et examen des biais. |
| `MonthlyIncome` | Salaire brut mensuel en roupies indiennes. | Quantitative ; prédicteur potentiel. |
| `NumCompaniesWorked` | Nombre d’entreprises pour lesquelles le salarié a travaillé avant HumanForYou, selon le sujet. | Dénombrement ; prédicteur potentiel. |
| `Over18` | Indicateur « plus de 18 ans » selon le sujet ; correspondance des codes à confirmer. | Catégorie binaire attendue ; utilité à examiner si constante. |
| `PercentSalaryHike` | Pourcentage d’augmentation du salaire en 2015. | Quantitative ; prédicteur potentiel. |
| `StandardHours` | Nombre d’heures contractuelles par jour. | Quantitative ; référence pour interpréter les amplitudes, utilité prédictive à examiner. |
| `StockOptionLevel` | Niveau d’investissement en actions de l’entreprise par le salarié selon le sujet ; échelle non détaillée. | Code ordinal supposé ; prédicteur potentiel après clarification. |
| `TotalWorkingYears` | Années d’expérience en entreprise sur le même type de poste selon le sujet. | Quantitative ; prédicteur potentiel. |
| `TrainingTimesLastYear` | Nombre de jours de formation en 2015 selon le sujet. | Quantitative ; prédicteur potentiel. |
| `YearsAtCompany` | Ancienneté dans l’entreprise, en années. | Quantitative ; prédicteur potentiel. |
| `YearsSinceLastPromotion` | Années depuis la dernière augmentation individuelle selon le sujet, dont la définition doit être rapprochée du nom de colonne. | Quantitative ; prédicteur potentiel après clarification. |
| `YearsWithCurrManager` | Années de collaboration avec le manager actuel. | Quantitative ; prédicteur potentiel. |

## Évaluation manager · manager_survey_data.csv

Évaluation réalisée en février 2015. La présence d’un code dans l’échelle décrite ne garantit pas qu’il soit représenté dans les fichiers.

| Colonne exacte | Définition et modalités | Nature et rôle envisagé |
|---|---|---|
| `EmployeeID` | Identifiant anonymisé du salarié. | Clé de rapprochement. |
| `JobInvolvement` | Implication évaluée par le manager ; 1 = faible, 2 = moyenne, 3 = importante, 4 = très importante. | Catégorie ordonnée ; prédicteur potentiel. |
| `PerformanceRating` | Performance annuelle évaluée par le manager ; 1 = faible, 2 = bonne, 3 = excellente, 4 = au-delà des attentes. La période annuelle exacte évaluée en février 2015 reste à préciser. | Catégorie ordonnée ; prédicteur potentiel. |

## Enquête employés · employee_survey_data.csv

Enquête facultative menée en juin 2015. Le sujet indique que NA correspond à une question restée sans réponse.

| Colonne exacte | Définition et modalités | Nature et rôle envisagé |
|---|---|---|
| `EmployeeID` | Identifiant anonymisé du salarié. | Clé de rapprochement. |
| `EnvironmentSatisfaction` | Satisfaction vis-à-vis de l’environnement de travail ; 1 = faible, 2 = moyenne, 3 = élevée, 4 = très élevée. | Catégorie ordonnée ; prédicteur potentiel. |
| `JobSatisfaction` | Satisfaction vis-à-vis du travail ; même échelle de 1 à 4 que l’environnement de travail. | Catégorie ordonnée ; prédicteur potentiel. |
| `WorkLifeBalance` | Équilibre vie professionnelle-vie privée ; 1 = mauvais, 2 = satisfaisant, 3 = très satisfaisant, 4 = excellent. | Catégorie ordonnée ; prédicteur potentiel. |

## Pointages · in_time.csv et out_time.csv

Les deux tables sont contenues dans in_out_time.zip. Les 261 colonnes datées de chaque table suivent la même définition ci-dessous, à raison d’une colonne par date. Le format observé des horodatages est YYYY-MM-DD HH:MM:SS.

| Champ dans la source | Définition | Nature et rôle envisagé |
|---|---|---|
| Première colonne sans nom, dans chaque table | Identifiant du salarié ; nom de travail prévu EmployeeID. | Clé de rapprochement à contrôler. |
| Chaque colonne datée de in_time.csv, du 2015-01-01 au 2015-12-31 | Heure et date d’arrivée au poste pour la journée indiquée par l’en-tête. | Horodatage ; source d’agrégats de présence à définir en phase 3. |
| Chaque colonne datée de out_time.csv, du 2015-01-01 au 2015-12-31 | Heure et date de départ du poste pour la journée indiquée par l’en-tête. | Horodatage ; source d’agrégats de présence à définir en phase 3. |

NA indique ici un pointage indisponible. Sa cause est inconnue. Le fuseau horaire et le traitement d’éventuels horaires de nuit ne sont pas précisés dans le sujet. L’écart entre deux pointages mesure une amplitude de présence incluant d’éventuelles pauses.

## Clarifications à suivre

| Point | État actuel | Vérification prévue |
|---|---|---|
| Noms des clés et du manager | Le sujet emploie EmployeeId et YearsWithCurrentManager ; le fichier contient EmployeeID et YearsWithCurrManager. | Utiliser les noms exacts des fichiers dans le code ; le dictionnaire conserve la correspondance. |
| Department et catégories textuelles | Définition de Department déduite du nom ; liste détaillée des modalités de métier et de domaine d’études absente du sujet consulté. | Relever les modalités et vérifier leur cohérence en tâche 5. |
| YearsSinceLastPromotion | Le nom évoque une promotion, le texte CESI une augmentation individuelle. | Demander confirmation pédagogique ; conserver cette ambiguïté dans les interprétations jusqu’à clarification. |
| TrainingTimesLastYear et NumCompaniesWorked | Les noms peuvent suggérer un nombre de formations et un total d’employeurs ; le CESI définit des jours de formation et des employeurs antérieurs. | Retenir explicitement la définition CESI pour le projet et solliciter confirmation si l’audit révèle une incohérence. |
| StockOptionLevel et Over18 | Détail des codes non fourni. | Relever les valeurs en tâche 5 et demander leur signification si nécessaire. |
| Dates de mise à jour RH et année évaluée par le manager | Référence pédagogique 2015 ; dates précises ou période de performance incomplètes. | Vérifier les informations disponibles dans le sujet auprès de l’encadrement et conserver l’hypothèse temporelle dans le protocole. |
| Fuseau et absence de pointage | Cause des absences, fuseau et convention pour les horaires de nuit inconnus. | Auditer les paires en tâche 6 ; documenter les hypothèses avant de calculer les agrégats. |

Le marqueur NA est présent dans les données RH et les horaires ainsi que dans les enquêtes. Son interprétation dépend de la source. Les quantités observées sont consignées dans le [rapport des structures](audit-structures.md).

La tâche 5 complète ces définitions par les [modalités observées et les contrôles de cohérence](audit-qualite-rh.md). StockOptionLevel prend les codes 0 à 3 ; Over18 vaut Y sur toutes les lignes, y compris pour 24 salariés âgés de 18 ans. Le sens détaillé de ces codes reste à confirmer.
