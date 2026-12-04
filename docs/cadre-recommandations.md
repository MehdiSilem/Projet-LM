# Cadre des recommandations · Phase 8, tâche 1

Actualisation après clôture : les sept tâches de phase 8 sont réalisées ; les annonces de tâches futures ci-dessous décrivent la situation lors de la rédaction initiale. Voir la [revue finale](revue-phase-08.md).

Statut : méthode définie avant les analyses des tâches 2 et 3. Ce cadre consolide les résultats existants ; aucune importance de variable ni métrique par groupe n'est calculée à cette étape.

## Matrice des preuves

| Exigence / question | Preuve disponible | Limite | Suite prévue |
|---|---|---|---|
| Relier les actions au besoin de fidélisation | [Cadrage](fiche-cadrage.md), décision métier et critères de réussite | Coûts et capacité RH inconnus | Fiches d'action puis protocoles de pilote, tâches 4 et 5 |
| Examiner les déplacements des salariés récents | [Exploration consolidée](consolidation-exploration.md) : à ≤ 3 ans, 99/204 départs pour déplacements fréquents contre 174/780 pour rares | Association descriptive, métiers et profils différents | Rapprocher de l'explicabilité ; proposer une hypothèse d'organisation à tester |
| Examiner la satisfaction | Même synthèse : satisfaction du poste, niveau 1 = 158/678 départs ; niveau 4 = 135/1 068 | Non-réponses et facteurs de confusion | Examiner environnement et poste sans confondre les deux enquêtes |
| Expliquer l'ancienneté | Même synthèse : corrélation ancienneté/temps avec manager = 0,8414 | Variables corrélées, importance potentiellement répartie | Interprétation individuelle et permutation du bloc expérience |
| Justifier les horaires exclus | [Sélection](selection-modele-final.md) : gain d'AP moyenne avec horaires = 0,061149 | Gain technique sans autorisation éthique d'usage | Conserver le modèle sans horaires ; question à discuter en tâche 6 |
| Expliquer l'utilité et les erreurs | [Test final](evaluation-test-final.md) : AP 0,428008 contre 0,159864 ; 57 départs détectés, 84 manqués, 66 fausses alertes | Une partition synthétique, scores non calibrés | Audit descriptif des erreurs et charge RH, sans gain financier supposé |
| Examiner les disparités | Prédictions test enregistrées ; âge, genre et situation matrimoniale disponibles dans la table | Audit non encore réalisé ; exclusion de ces champs ne prouve pas l'équité | Tâche 3 selon les conventions ci-dessous |
| Justifier responsabilité et sobriété | [Revue phase 6](revue-phase-06.md), budgets et durées ; [revue phase 7](revue-phase-07.md), réserves | Pas de mesure énergétique, pas de preuve autonome complète du gel historique | Distinguer ressources mesurées, estimations éventuelles et inconnues ; document éthique en tâche 6 |

## Références et conservation

Référence : forêt sans horaires `c31f57e968b93ab2`, essai `20261204T215552Z-17cb016d`, seuil exact `0.2172581130267488`. Utiliser le manifeste final, l'artefact, les prédictions test et le registre de seuil de `data/modelisation`. Avant chaque diagnostic : vérifier les empreintes des données et de l'artefact, rapprocher les identifiants des partitions et enregistrer les empreintes d'entrée. Après le diagnostic : vérifier leur conservation. Les nouveaux résultats restent dans un dossier de phase 8 distinct des preuves de phase 7.

Les sources métier sont les observations du développement (3 528 salariés, 1 176 groupes). Les diagnostics post-test portent sur les 882 salariés et 294 groupes du test déjà évalué, identifiés comme tels. Ils ne constituent pas une nouvelle validation indépendante ni une recherche de modèle. La réserve historique du gel reste inchangée.

## Méthode d'explicabilité fixée pour la tâche 2

1. Relever les 21 variables sources du pipeline et les colonnes encodées. Sommer les importances internes des arbres par variable source ; vérifier la correspondance des colonnes et la somme totale. Ces importances décrivent l'entraînement et peuvent favoriser certaines variables : elles ne suffisent pas à une prescription RH.
2. Compléter systématiquement par une permutation descriptive sur le test déjà évalué. Mesure : AP originale moins AP après permutation ; conserver les valeurs négatives. Permuter une variable source avant transformation, afin de garder ses indicatrices catégorielles cohérentes. Aucun fit ni changement de seuil.
3. Utiliser 30 répétitions, générateur NumPy `default_rng(42)`, identifiants salariés triés, variables dans l'ordre numérique puis catégoriel du pipeline. Permuter les groupes de profils entiers : groupes triés par identifiant, membres triés par EmployeeID, bijection entre groupes de taille trois et transfert par rang. Vérifier cette taille avant calcul. Employer les mêmes permutations pour toutes les variables afin de rendre les comparaisons appariées.
4. Ajouter une analyse de bloc prédéfinie : TotalWorkingYears, YearsAtCompany, YearsWithCurrManager et YearsSinceLastPromotion transférés ensemble selon la même permutation. Cette analyse examine l'information partagée ; elle ne s'additionne pas aux importances individuelles.
5. Présenter moyenne, écart-type descriptif, minimum et maximum des 30 variations d'AP, ainsi que les rangs. Cette dispersion mesure la sensibilité aux permutations, pas l'incertitude d'échantillonnage. Pas de test de significativité ni d'intervalle de confiance. Les permutations peuvent créer des profils peu plausibles et les variables corrélées masquer leur contribution individuelle : discuter ces deux limites.

Aucune explication individuelle de carrière n'est prévue. Les analyses de modèles éclairent les hypothèses, sans prouver l'effet causal d'une action.

## Méthode d'audit des disparités fixée pour la tâche 3

Utiliser exclusivement les scores et décisions test enregistrés au seuil gelé, joints par EmployeeID aux variables d'audit. Vérifier chaque cible et la couverture exacte. Aucune nouvelle prédiction n'est nécessaire.

- Genre et situation matrimoniale : toutes les modalités sources, sans fusion selon les performances. Valeurs manquantes regroupées explicitement dans « Non renseigné ».
- Âge : classes prédéfinies `< 30`, `30 ≤ âge < 40`, `40 ≤ âge < 50`, `≥ 50`, plus « Non renseigné ». Ces bornes descriptives ne sont pas choisies à partir des erreurs.
- Pas de croisements intersectionnels ni de recherche de découpages dans cette première analyse. Les limites de cet audit marginal seront explicites.
- Pour chaque groupe : salariés, groupes de profils distincts, départs, maintiens, TP, FP, TN, FN et alertes. Rappel = TP/(TP+FN), précision = TP/(TP+FP), faux positifs = FP/(FP+TN), taux d'alertes = (TP+FP)/N. Afficher les dénominateurs. Une division par zéro est « non définie », pas zéro.
- Convention de prudence fixée avant calcul : si N < 30 ou moins de 10 groupes de profils, ne pas classer le sous-groupe ni interpréter son écart ; signaler un effectif insuffisant. Pour chaque taux, signaler aussi tout dénominateur < 30. Ces seuils sont des repères descriptifs du projet, pas une garantie statistique ou d'anonymat.
- Sur les groupes interprétables seulement, montrer les écarts en points de pourcentage par rapport au taux global test, sans seuil de discrimination automatique. Une disparité descriptive n'établit ni cause ni conformité juridique.

Les tableaux publics restent agrégés ; aucune ligne salarié n'est publiée. Les groupes peuvent traverser certaines modalités : leurs comptes ne sont pas nécessairement additifs. L'audit ne permettra pas de conclure à l'absence de biais.

## Livrables et contrôles attendus

Tâche 2 : tableau des 21 importances sources et du bloc, figures agrégées, méthode et limites, contrôle des permutations et empreintes. Tâche 3 : tableaux de confusion et taux par groupe, vérification des totaux contre le test, dénominateurs et cas non définis, avertissements de petits effectifs.

Ces preuves alimenteront les fiches RH, puis leurs pilotes. Les responsabilités, budgets et accords d'équipe encore inconnus seront marqués « proposés » ou « à définir ». Les sources officielles nécessaires au dossier éthique seront consultées et annotées en tâche 6. Aucun échange d'équipe ni accord d'usage n'est supposé.
