# Phase 5 · Explorer les facteurs associés aux départs

**État — sept tâches terminées le 4 décembre 2026.** La [revue finale](revue-phase-05.md) confirme les contrôles numériques et la reproduction des livrables. Le [notebook exécuté](../notebooks/05_exploration.ipynb) et la [synthèse des associations](consolidation-exploration.md) sont livrés. La phase 6 reste à lancer sur demande, selon le [protocole de phase 4](protocole-evaluation.md).

## Objectif et périmètre

Décrire le développement, examiner les associations entre conditions de travail et départs, puis formuler des hypothèses métier étayées pour la modélisation et les futures recommandations. Chaque observation retenue sera accompagnée de ses effectifs, de son mode de calcul et de ses limites.

La population d’exploration est constituée des 3 528 salariés marqués development dans le manifeste, soit 1 176 groupes, 570 départs et 2 958 maintiens. Tous les calculs, graphiques et commentaires de cette phase porteront sur cette population. Les manifestes et la table seront contrôlés par empreinte avant sélection des lignes.

## Tâches successives

| Tâche | Travail prévu | Livrable et critère de fin |
|---|---|---|
| 1 · Préparer le cadre d’exploration | Charger les références, filtrer explicitement development et créer le notebook d’exploration. Définir les conventions de graphiques, les dénominateurs et le traitement descriptif des valeurs manquantes. | Notebook `notebooks/05_exploration.ipynb` initial et cadre écrit. Contrôles de 3 528 identifiants uniques, 1 176 groupes, 570 départs et absence de salarié du test dans l’objet analysé. |
| 2 · Décrire la population de développement | Présenter les effectifs, la cible, la distribution de chaque champ candidat et la disponibilité des réponses. Résumer les mesures par quantiles et les catégories par effectifs. Examiner les variables personnelles à titre descriptif selon leur rôle au protocole. | Tableaux de description et figures d’ensemble avec unités et comptes de valeurs manquantes, raccordés à la population de tâche 1. |
| 3 · Explorer satisfaction, implication et équilibre de vie | Étudier EnvironmentSatisfaction, JobSatisfaction, WorkLifeBalance, JobInvolvement et PerformanceRating selon la cible. Comparer les taux de départ par niveau et documenter les non-réponses. | Pour chaque variable, effectifs totaux, départs, taux et valeurs manquantes par niveau, accompagnés de graphiques et commentaires prudents. |
| 4 · Explorer les caractéristiques professionnelles | Étudier déplacements, département, métier, niveau hiérarchique, salaire, distance, ancienneté, expérience, formation et autres caractéristiques RH candidates. Examiner les variables personnelles pour les écarts descriptifs utiles au futur audit des biais. | Tableaux et graphiques par cible, comparaison de distributions et écarts de taux avec dénominateurs. Les regroupements éventuels sont documentés et reproductibles. |
| 5 · Explorer les amplitudes de présence | Décrire AmplitudeMoyenneHeures par cible et examiner sa relation descriptive avec la satisfaction et l’équilibre de vie. Utiliser les indicateurs de couverture pour contextualiser la disponibilité. | Figures et tableaux sur le développement avec unités, effectifs, données manquantes et limites des badgeages. Hypothèses sur l’apport possible des horaires à vérifier par les modèles. |
| 6 · Consolider les associations et leurs limites | Examiner les dépendances entre mesures, puis quelques croisements motivés par les observations précédentes. Relever les profils répétés, petits effectifs, facteurs de confusion et incertitudes de définition. Hiérarchiser les constats selon leurs preuves et limites. | Synthèse reliant question métier, observation chiffrée, figure, limite et hypothèse à vérifier. Les constats faibles ou absents sont consignés. Toute proposition de changement du protocole est identifiée avant les essais. |
| 7 · Vérifier et livrer l’exploration | Réexécuter le notebook depuis un environnement propre, rapprocher les chiffres des tableaux et figures, vérifier la population analysée et relire les conclusions. Mettre à jour le journal et présenter la fin de phase. | Notebook exécuté, figures et rapport de synthèse reproductibles. Chaque conclusion retenue renvoie à une preuve et respecte le périmètre du développement. |

## Conventions proposées pour l’exécution

Le notebook réutilisera des fonctions ou scripts de calcul lorsque cela permet la reproduction des tableaux et figures. Les sorties agrégées destinées au rapport pourront être versionnées. Les détails individuels et identifiants resteront dans data, exclu de Git. Les figures destinées au jury seront lisibles en français, avec unités, titres informatifs, effectifs et légendes explicites.

Pour une catégorie donnée, le taux de départ sera le nombre de départs divisé par son effectif total. Les groupes de valeurs manquantes seront indiqués explicitement. Les résumés numériques utiliseront les valeurs observées avec leur effectif disponible et leur nombre de valeurs manquantes. L’imputation des modèles reste régie par le protocole.

Les distributions continues seront présentées avec des résumés robustes, tels que médiane et quartiles, ainsi que des graphiques par cible. Si des classes sont nécessaires pour une figure, leurs bornes seront déterminées par une règle documentée à partir du développement, indépendamment de la cible. Les ex æquo et les intervalles vides seront traités explicitement. Les graphiques des notes ordinales suivront l’ordre sémantique du dictionnaire.

Chaque comparaison affichera le nombre de salariés et, lorsque pertinent, le nombre de groupes représentés. L’analyse tient compte du regroupement des 3 528 salariés en 1 176 profils. Si une quantification de l’incertitude est ajoutée, son rééchantillonnage devra respecter ces groupes. La phase privilégie les tailles d’écarts et les effectifs. Toute analyse statistique supplémentaire sera justifiée et documentera ses hypothèses et la multiplicité des comparaisons.

Les croisements de tâche 6 seront choisis pour répondre à une question concrète issue des observations précédentes. La matrice de corrélation éventuelle sera limitée à des mesures dont le codage permet une interprétation, avec méthode et effectifs disponibles précisés. Les petits sous-groupes seront signalés dans chaque commentaire concerné.

## Lien avec la modélisation et les recommandations

L’exploration sur l’ensemble du développement implique que les plis de validation font partie des données consultées pour cette phase. Les variantes et la grille de phase 4 sont déjà définies. Tout ajustement motivé par l’exploration sera consigné, et l’interprétation des scores de validation prendra en compte cette adaptation. Le test réservé reste la référence d’évaluation finale.

Les associations observées alimenteront les hypothèses pour la phase 6 et les actions à expérimenter en phase 8. Elles devront être interprétées avec les réserves du dictionnaire, les limites des données synthétiques et l’absence de preuve causale. L’usage prédictif des variables personnelles et la décision sur les horaires suivent les arbitrages du protocole.

## Passage à la phase 6

Présenter au porteur du projet le notebook exécuté, les principaux constats et leurs limites. Vérifier la traçabilité des conclusions et consigner la validation de fin de phase avant l’implémentation des modèles.
