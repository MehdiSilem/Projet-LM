# Protocole d’évaluation · HumanForYou

Version complétée le 4 décembre 2026, phase 4, tâches 1 à 7. Les règles ci-dessous sont fixées avant les essais. Les manifestes de groupes, de partitions et de plis sont livrés. Les transformations et les règles de sélection sont définies. La [revue de livraison](revue-phase-04.md) et les contrôles de tâche 7 sont terminés.

## Référence et objectif

La référence est `data/processed/table_analyse.json`, livrée en phase 3. Son empreinte SHA-256 vérifiée lors de cette tâche est `90b61622f3d1a3f6b83dff4470f88fc7b53c60972a7f35481ccce3712f40b3e1`.

La table contient 4 410 salariés et 32 champs. Chaque salarié constitue une observation. La cible Attrition indique le départ en 2016, avec Yes codé 1 et No codé 0 lors de la modélisation. Les 711 départs et 3 699 maintiens correspondent à une proportion de départs de 16,12 % environ. Les partitions devront conserver chaque salarié une seule fois.

La prédiction se place au 31 décembre 2015. Les caractéristiques retenues doivent être disponibles à cette date selon le cadrage pédagogique. Les dates précises de mise à jour RH et la période évaluée par les managers restent à confirmer. Les incertitudes sur YearsSinceLastPromotion et les autres définitions restent celles du [dictionnaire](dictionnaire-variables.md).

L’objectif est d’évaluer la capacité à anticiper les départs et d’éclairer des pistes de fidélisation. Les associations observées demanderont une évaluation complémentaire pour établir l’effet causal d’une action RH.

## Rôles des champs

| Rôle | Champs ou référence | Utilisation fixée |
|---|---|---|
| Clé | EmployeeID | Rapprochements et contrôles de population |
| Cible | Attrition | Apprentissage supervisé, stratification et évaluation |
| Constantes | EmployeeCount, Over18, StandardHours | Traçabilité et contrôle, exclues des prédicteurs |
| Variables personnelles | Age, Gender, MaritalStatus | Description et examen des biais, usage prédictif réservé à un arbitrage documenté |
| Disponibilité des pointages | JoursPointes, CouverturePointages | Contrôles de couverture, exclus des prédicteurs |
| Horaires | AmplitudeMoyenneHeures | Variable supplémentaire pour la comparaison avec horaires |
| Autres caractéristiques | Les 21 champs ci-dessous | Candidats au modèle sans horaires, transformations définies en tâche 5 |
| Groupe de profil | Manifeste de tâche 2 | Séparation des partitions, exclu des prédicteurs |

Les 21 champs candidats sont BusinessTravel, Department, DistanceFromHome, Education, EducationField, JobLevel, JobRole, MonthlyIncome, NumCompaniesWorked, PercentSalaryHike, StockOptionLevel, TotalWorkingYears, TrainingTimesLastYear, YearsAtCompany, YearsSinceLastPromotion, YearsWithCurrManager, JobInvolvement, PerformanceRating, EnvironmentSatisfaction, JobSatisfaction et WorkLifeBalance.

## Stratégie de partition retenue

La proportion visée est de 80 % des salariés en développement et de 20 % en test. La graine de référence est 42. Ces paramètres reprennent les choix proposés dans le plan de phase 4 et sont fixés pour leur mise en œuvre. La partition réalisée comprend 3 528 salariés en développement et 882 en test.

La clé principale de regroupement utilise les 20 caractéristiques RH de la clé conservatrice auditée, en excluant EmployeeID, Attrition, NumCompaniesWorked et TotalWorkingYears des 24 champs RH. L’identité d’un groupe est définie sans la cible. Les variables personnelles peuvent participer à la reconnaissance des profils pour la séparation, conformément à cette clé. Leur rôle prédictif reste celui défini ci-dessus.

Un groupe entier appartient à une seule partition. La stratification cherchera à conserver la proportion de départs tout en respectant cette contrainte. Les mêmes salariés, groupes et partitions serviront à tous les modèles et aux comparaisons avec et sans horaires. La tâche 2 a comparé la clé principale à celle des 22 caractéristiques RH. Toute sensibilité prédictive à ce choix sera étudiée sur le développement.

Sur le développement, cinq plis de validation croisée sont construits avec séparation des groupes. Chaque salarié apparaîtra une fois en validation et quatre fois dans les sous-ensembles d’entraînement. Les effectifs et classes seront contrôlés dans chaque pli. La méthode et sa version sont documentées dans les rapports de partition et de plis.

La graine sera fixée avant de mesurer les performances. Toute difficulté de stratification ou adaptation de méthode sera justifiée par les contrôles structurels et consignée avant entraînement. Les groupes et partitions devront être reproductibles depuis la même table.

## Utilisation du test et prévention des fuites

Lors de sa création, le test fera l’objet de contrôles des identifiants, groupes, effectifs et classes nécessaires à la stratification. Son manifeste et son empreinte seront enregistrés. Ensuite, l’exploration, les décisions sur les variables, les essais de modèles, l’optimisation et le choix du seuil utiliseront le développement.

Les imputations, indicateurs de non-réponse appris, encodages, mises à l’échelle et sélections de variables seront ajustés dans chaque sous-ensemble d’entraînement. Le pli de validation sera transformé avec ces traitements ajustés. La préparation déterministe de phase 3 fournit la base commune. Le dénominateur de couverture calculé sur la cohorte complète reste un contrôle exclu des prédicteurs.

Le modèle, ses paramètres, ses variables et le seuil seront figés avant l’évaluation finale de phase 7. Le modèle final sera réajusté sur tout le développement et évalué sur le test réservé. Une adaptation ultérieure motivée par les résultats du test sera signalée comme telle et nécessitera une nouvelle évaluation indépendante pour soutenir une conclusion de généralisation.

## Critères de comparaison

La métrique principale reste la précision moyenne AP pour la classe départ, calculée sur les scores de prédiction. La comparaison utilisera les mêmes plis et une référence à score constant. L’AP de cette référence correspond à la proportion de départs du sous-ensemble évalué. Les effectifs et proportions effectivement observés dans chaque partition accompagneront les résultats.

Le rappel, la précision, le F1, la matrice de confusion et le nombre d’alertes préciseront les conséquences du seuil. Le coût des départs manqués, des fausses alertes et la capacité d’intervention RH restent inconnus. La section de tâche 6 fixe la grille d’essais, les règles de sélection et le traitement de la dispersion des résultats. Le choix du seuil utilisera les prédictions de validation en phase 7.

L’apport des horaires sera mesuré à modèles et plis comparables. L’arbitrage sur leur usage intégrera le gain observé et la discussion éthique prévue au cadrage. Les moyennes et dispersions des plis devront être interprétées en tenant compte de leur dépendance.

## Portée et suite

La séparation évalue la généralisation interne à une cohorte synthétique, avec les limites du regroupement par similarité. La validation sur une cohorte future réelle reste à établir. Les sept tâches de phase 4 ont fixé le protocole et vérifié ses manifestes. La prochaine phase utilisera le développement pour l’exploration.

## Groupes construits en tâche 2

Le [rapport de regroupement](groupes-profils.md) confirme 1 470 groupes principaux de trois salariés, dont 237 composés de départs et 1 233 de maintiens. Aucun groupe ne contient des cibles discordantes. La clé de comparaison produit 1 498 groupes et subdivise 28 groupes principaux. Le manifeste local et son empreinte sont documentés dans le rapport. La clé principale de 20 champs est utilisée dans les partitions livrées.

## Test réservé en tâche 3

Le [rapport de partition](partition-developpement-test.md) fixe le manifeste et son empreinte. Le développement compte 3 528 salariés dans 1 176 groupes, avec 570 départs. Le test compte 882 salariés dans 294 groupes, avec 141 départs. La méthode déterministe stratified_sha256_rank_v1 utilise la graine 42 et les quotas proportionnels de 47 groupes de départs et 247 de maintiens dans le test. Les deux clés de groupes sont disjointes entre partitions et la reproduction est identique. Les cinq plis sont construits uniquement sur le développement.

## Plis construits en tâche 4

Les [cinq plis du développement](plis-validation.md) sont figés dans un manifeste local reproductible. La méthode stratified_group_sha256_round_robin_v1 utilise la graine 42 et une affectation cyclique des groupes classés par empreinte dans chaque strate. Le pli 1 compte 708 salariés en validation, les quatre autres 705, avec 114 départs par pli. Chaque salarié est une fois en validation et quatre fois en entraînement. Les groupes et salariés sont disjoints entre entraînement et validation, et les salariés du test sont absents des plis.

## Transformations et variantes fixées en tâche 5

Les choix ci-dessous définissent le prétraitement initial de la régression logistique et de la forêt aléatoire prévues en phase 6. Leur implémentation et leur ajustement interviendront lors de la modélisation. Le même ensemble de salariés et les cinq plis enregistrés seront utilisés pour chaque comparaison.

### Liste des variables par traitement

| Famille | Champs | Traitement commun |
|---|---|---|
| Mesures et dénombrements, 9 champs | DistanceFromHome, MonthlyIncome, NumCompaniesWorked, PercentSalaryHike, TotalWorkingYears, TrainingTimesLastYear, YearsAtCompany, YearsSinceLastPromotion, YearsWithCurrManager | Conversion numérique et imputation par la médiane apprise sur l’entraînement du pli |
| Catégories nominales, 3 champs | Department, EducationField, JobRole | Imputation par la modalité la plus fréquente sur l’entraînement puis encodage one-hot |
| Catégories ordonnées, 9 champs | BusinessTravel, Education, JobLevel, StockOptionLevel, JobInvolvement, PerformanceRating, EnvironmentSatisfaction, JobSatisfaction, WorkLifeBalance | Conservation des codes sémantiques, imputation par la modalité la plus fréquente sur l’entraînement puis encodage one-hot |
| Amplitude de présence, 1 champ supplémentaire | AmplitudeMoyenneHeures | Imputation par la médiane apprise sur l’entraînement, traitement numérique dans la variante avec horaires |

Le one-hot représente chaque modalité par une colonne binaire. Ce choix initial pour les catégories ordonnées permet un effet propre à chaque niveau, sans imposer d’espacement numérique dans le modèle linéaire. Les ordres du dictionnaire restent disponibles pour interpréter les résultats. BusinessTravel conserve explicitement l’ordre sémantique Non-Travel, Travel_Rarely, Travel_Frequently. Ses trois libellés sont encodés comme modalités distinctes. Les codes numériques des autres catégories sont traités comme catégories avant encodage. StockOptionLevel conserve la réserve sur la signification détaillée de ses codes.

### Imputation et cas limites

Chaque colonne quantitative utilise la médiane calculée sur les valeurs présentes de son sous-ensemble d’entraînement. Une médiane fractionnaire est conservée pour l’entrée du modèle, même pour un dénombrement. Les valeurs de la table source restent la référence de restitution.

Chaque colonne catégorielle utilise le mode de son sous-ensemble d’entraînement. En cas d’égalité, le plus petit code numérique ou le premier libellé dans l’ordre lexicographique est retenu, selon le type de la colonne. Cette convention sera contrôlée dans l’implémentation.

Si une colonne est entièrement manquante dans un entraînement, elle conserve sa place avec une valeur de remplacement fixe, 0 pour une mesure et une modalité réservée MANQUANT pour une catégorie. Ce cas sera signalé dans le rapport d’exécution. Ces valeurs servent au fonctionnement du pipeline et ne portent aucune interprétation métier. La configuration initiale se compose des variables ci-dessus après imputation et encodage. Un essai ajoutant des indicateurs de non-réponse nécessitera son inscription dans le budget d’essais de tâche 6 avant exécution.

Le vocabulaire de l’encodeur est appris sur l’entraînement du pli. Toutes ses modalités sont conservées dans le one-hot. Une modalité présente uniquement en validation ou lors de l’évaluation finale produit un bloc de zéros pour le champ concerné. Le nombre de modalités inconnues sera signalé. La largeur encodée peut varier entre plis et restera fixe entre entraînement et validation au sein d’un pli.

### Mise à l’échelle selon le modèle

| Modèle | Variables numériques après imputation | Colonnes binaires one-hot |
|---|---|---|
| Régression logistique | Centrage par la moyenne et division par l’écart-type de population calculés sur l’entraînement. Une variance nulle utilise une échelle de 1. | Valeurs binaires conservées |
| Forêt aléatoire | Valeurs imputées dans leurs unités sources | Valeurs binaires conservées |

Le pipeline associera sélection explicite des champs, imputation, encodage, mise à l’échelle adaptée et modèle. Pour chaque pli, une nouvelle instance sera ajustée uniquement sur son entraînement. Elle transformera ensuite sa validation avec les paramètres déjà appris. Après sélection en phase 7, le pipeline final sera réajusté sur tout le développement avant l’évaluation du test réservé.

### Deux variantes comparables

| Variante | Entrées avant encodage | Question évaluée |
|---|---|---|
| Sans horaires | Les 21 champs RH et enquêtes des trois premières familles | Performance prédictive à partir des caractéristiques RH et des enquêtes |
| Avec horaires | Les mêmes 21 champs et AmplitudeMoyenneHeures, soit 22 champs | Gain associé à l’ajout de l’amplitude moyenne de présence |

Les recettes de prétraitement communes, les plis et le budget de recherche par modèle seront identiques entre ces deux variantes. Les résultats préciseront si une comparaison utilise les mêmes hyperparamètres ou des réglages sélectionnés séparément sous le même budget. La section de tâche 6 fixe les configurations comparées. Le nombre de colonnes après one-hot sera enregistré pour chaque pipeline.

EmployeeID, Attrition, les identifiants de groupe, les numéros de pli, les étiquettes de partition, EmployeeCount, Over18, StandardHours, JoursPointes et CouverturePointages sont exclus des entrées prédictives. Age, Gender et MaritalStatus restent disponibles pour la description et l’examen des biais, avec leur usage prédictif soumis à l’arbitrage documenté prévu. L’utilisation de l’amplitude dans un essai technique reste distincte de la décision métier sur l’usage des horaires, qui relève de l’analyse éthique du projet.

### Contrôles attendus à l’implémentation

- Vérifier que les listes de 21 et 22 champs correspondent au schéma et excluent tous les champs réservés.
- Contrôler que les seules lignes utilisées pour ajuster les statistiques et vocabulaires appartiennent à l’entraînement du pli.
- Vérifier l’absence de valeurs manquantes ou infinies à l’entrée du modèle et la stabilité des colonnes entre entraînement et validation du pli.
- Vérifier le traitement d’une modalité inconnue, d’une égalité entre modes, d’une colonne entièrement manquante et d’une variance nulle.
- Vérifier qu’une modification des valeurs de validation laisse identiques les paramètres du prétraitement ajusté sur l’entraînement.
- Conserver les noms des colonnes transformées et leur correspondance avec les champs sources pour l’interprétation.

Ces contrôles seront exécutés avec les pipelines implémentés en phase 6. La présente tâche fixe les transformations et les variantes dans le protocole.

## Mesures et sélection fixées en tâche 6

### Mesures et référence

La classe positive est le départ, codé 1. Les scores utilisés pour l’AP seront les probabilités produites pour cette classe. L’AP est calculée comme la somme des précisions aux seuils distincts, pondérées par les augmentations du rappel. Cette convention permet une implémentation identique pour tous les essais. [Définition officielle de l’AP](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.average_precision_score.html).

| Mesure | Calcul ou convention | Usage |
|---|---|---|
| AP par pli | Scores de départ sur la validation du pli | Comparaison principale |
| AP moyenne | Moyenne arithmétique des cinq AP | Classement des configurations |
| Dispersion | Écart-type descriptif des cinq AP, diviseur 5, avec minimum et maximum | Stabilité observée entre plis |
| Précision | Vrais positifs / alertes émises | Fiabilité des alertes |
| Rappel | Vrais positifs / départs réels | Départs détectés |
| F1 | 2 × vrais positifs / (2 × vrais positifs + faux positifs + faux négatifs) | Compromis technique au seuil choisi |
| Matrice de confusion | Lignes réel 0 puis 1, colonnes prédit 0 puis 1 | Comptage des maintiens corrects, fausses alertes, départs manqués et détectés |
| Volume d’alertes | Vrais positifs + faux positifs, en nombre et proportion | Charge d’intervention potentielle |

Une division par zéro pour la précision, le rappel ou le F1 donnera 0 avec mention du cas dans le rapport. Les deux classes doivent être présentes dans chaque validation selon les contrôles de tâche 4.

La référence attribue le score 0 à tous et prédit le maintien. Dans chaque pli, son AP est la proportion de départs de la validation, son rappel est nul et son volume d’alertes nul. Elle sera calculée une fois sur chacun des cinq plis. Le gain sera la différence entre l’AP du modèle et celle de cette référence sur les mêmes lignes.

Chaque configuration conservera également une prédiction hors pli par salarié du développement, obtenue lorsqu’il appartient à la validation. L’AP calculée sur ces 3 528 prédictions sera présentée comme mesure complémentaire avec son libellé propre. Le classement utilisera l’AP moyenne des cinq plis. Les scores de validation ayant servi au choix du modèle peuvent être optimistes après sélection. Le test réservé fournira l’évaluation finale. La dispersion des plis décrit les résultats obtenus et ne constitue pas un intervalle de confiance fondé sur cinq échantillons indépendants.

### Budget d’essais initial

| Famille | Paramètres explorés | Paramètres fixés | Configurations par variante |
|---|---|---|---:|
| Régression logistique | C dans 0,1 / 1 / 10, pondération de classes uniforme ou équilibrée | Régularisation L2, solveur lbfgs, intercept, tolérance 0,0001, maximum 2 000 itérations | 6 |
| Forêt aléatoire | Profondeur maximale 5 ou illimitée, taille minimale de feuille 1 ou 5, pondération de classes uniforme ou équilibrée | 300 arbres, critère Gini, max_features = sqrt, bootstrap activé, min_samples_split = 2, graine 42 | 8 |

Les poids équilibrés seront calculés uniquement sur les cibles de l’entraînement du pli. Les paramètres et leur correspondance avec la version installée seront consignés à l’implémentation. Les documentations officielles précisent la régularisation et les poids de classes pour la régression, ainsi que les paramètres des arbres et de la forêt. [Régression logistique](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html), [forêt aléatoire](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html).

Les deux variantes reçoivent la même grille, soit 28 configurations et 140 ajustements sur les cinq plis, auxquels s’ajoutent les cinq évaluations de référence. Un réajustement final sur le développement est prévu après sélection. L’ajout de l’amplitude constitue la tentative d’amélioration prévue. Les indicateurs de non-réponse et autres extensions éventuelles feront l’objet d’un amendement daté au budget avant leurs essais.

Chaque exécution consignera les versions logicielles, paramètres explicites, graine, empreintes des manifestes, temps d’ajustement, nombre de colonnes transformées et avertissements. Le nombre de processus sera fixé et enregistré lors de l’implémentation. Une configuration dont un pli échoue ou ne converge pas sera signalée comme incomplète et exclue du classement jusqu’à résolution. Une reprise avec un plafond d’itérations supérieur sera documentée et comptabilisée séparément.

### Comparaison et choix du modèle

Le tableau de comparaison contiendra une ligne par configuration avec modèle, variante, paramètres, AP de chacun des cinq plis, moyenne, dispersion, gain sur référence, AP hors pli et coût de calcul. Les mesures au seuil 0,5 seront descriptives. Les données individuelles de prédiction resteront locales.

Pour mesurer l’apport des horaires, les différences d’AP seront calculées pli par pli pour chaque paire de configurations aux mêmes hyperparamètres. Une seconde comparaison présentera les meilleurs réglages de chaque variante sous le même budget, en indiquant que les hyperparamètres peuvent différer.

Le classement technique retient l’AP moyenne maximale parmi les configurations complètes. Les configurations situées à moins de 0,000001 du maximum sont départagées dans cet ordre, variante sans horaires, régression logistique, puis ordre de grille. Pour la grille logistique, l’ordre est C croissant puis pondération uniforme avant équilibrée. Pour la forêt, l’ordre est profondeur 5 avant illimitée, feuille 5 avant 1, puis pondération uniforme avant équilibrée. La tolérance est une convention numérique et ne représente pas une équivalence statistique ou métier.

Le meilleur modèle sans horaires constitue le candidat de référence pour la décision finale. Le candidat avec horaires peut le remplacer si son AP moyenne est supérieure au-delà de la tolérance et si l’arbitrage éthique prévu au cadrage autorise cet usage après examen des gains et limites. En l’absence de cet arbitrage, la sélection finale retient le candidat sans horaires. L’accord et sa justification devront être consignés avant ouverture du test.

Si le meilleur candidat admissible ne dépasse pas la référence à score constant, ce résultat sera déclaré. Le projet présentera alors l’absence de gain démontré et ses limites. Le protocole ne fixe aucun score minimal attendu du jury.

### Choix du seuil en phase 7

Le modèle et ses hyperparamètres seront d’abord sélectionnés par l’AP moyenne. Le seuil sera ensuite choisi à partir de ses seules prédictions hors pli sur le développement, avec la convention départ prédit si score supérieur ou égal au seuil.

Faute de coûts métier ou de capacité d’intervention chiffrés, la règle technique initiale est de maximiser le F1 sur ces prédictions hors pli. Les seuils candidats sont les scores distincts observés, complétés par 0 et une valeur strictement supérieure au score maximal pour représenter l’absence d’alerte. À F1 égal à 0,000001 près du maximum, le seuil qui produit le moins d’alertes est retenu, puis le plus élevé si les volumes sont identiques.

Ce choix est un compromis technique entre précision et rappel. Le rapport montrera pour ce seuil la matrice de confusion, les départs manqués, la précision, le rappel et le volume d’alertes, ainsi que la courbe précision-rappel et le repère à 0,5. Si les RH fournissent une contrainte chiffrée avant l’évaluation finale, la règle sera amendée et appliquée au développement, puis figée dans le journal.

Les métriques obtenues sur les prédictions hors pli utilisées pour choisir le seuil décrivent ce réglage sur le développement. Le pipeline sera ensuite réajusté sur tout le développement, avec le seuil numérique figé, pour l’évaluation finale du test. La transférabilité du seuil et les scores non calibrés des modèles, notamment sous pondération de classes, feront partie des limites discutées.

### Critère de fin de tâche

La grille, les métriques et les règles de départage sont définies avant entraînement. Le budget et la cohérence avec les cinq plis ont été vérifiés lors de la rédaction. La tâche 7 a contrôlé le protocole complet et ses manifestes avant la phase d’exploration.
