# Phase 7 · Évaluation finale

**État — tâches 1 à 7 terminées avec réserve de traçabilité historique le 4 décembre 2026.** Le [cadre sécurisé](cadre-evaluation-finale.md), la [sélection du modèle](selection-modele-final.md), le [choix du seuil](choix-seuil-final.md), le [pipeline final gelé](pipeline-final-gele.md), l’[évaluation du test](evaluation-test-final.md), l’[interprétation finale](interpretation-resultats-finaux.md) et le [notebook initial](../notebooks/07_evaluation_finale.ipynb) sont livrés. Les 28 essais de phase 6, les prédictions de développement et les sorties finales sont contrôlés. Le modèle sans horaires est retenu en l’absence d’un arbitrage éthique documenté autorisant leur usage ; le seuil 0,217258 est figé, un seul ajustement final a été réalisé sur le développement, la première évaluation test est enregistrée et ses limites sont documentées sans adaptation post-test. Les tâches suivantes seront réalisées une par une sur demande. Ce plan reprend le [protocole fixé en phase 4](protocole-evaluation.md), la [comparaison des modèles](comparaison-modeles.md) et la [revue de phase 6](revue-phase-06.md).

## Objectif et périmètre

Choisir le modèle admissible et son seuil à partir du développement, figer ces choix, réajuster le pipeline sur les 3 528 salariés du développement, puis mesurer sa performance sur les 882 salariés du test réservé. L’évaluation doit exposer les départs détectés et manqués, les fausses alertes et le volume d’intervention potentiel.

La phase 6 fournit deux candidats techniques : des forêts de profondeur 5, feuille minimale 1 et poids uniformes, sans ou avec horaires. Leurs AP moyennes sont respectivement 0,364229 et 0,425378. Ces valeurs concernent la validation. Le seuil 0,5 détecte respectivement 0 et 3 départs sur les 570 du développement : le choix du seuil est une étape centrale.

Les données du test ne doivent pas guider la sélection du modèle, des variables, des hyperparamètres, des transformations ou du seuil. Les contrôles d’intégrité et d’appartenance déjà prévus restent applicables. Aucune nouvelle grille de modèles n’est prévue dans cette phase.

## Tâches successives

| Tâche | Travail prévu | Livrable et critère de fin |
|---|---|---|
| 1 · Préparer et sécuriser l’évaluation finale | Vérifier les références de données, registres, classement et prédictions hors pli. Préparer le notebook de phase 7, les états d’exécution et les emplacements de sortie. Sécuriser les écritures par remplacement atomique et distinguer préparation, modèle figé et évaluation réalisée. Clarifier les compteurs d’ajustements. | Cadre d’évaluation documenté et contrôles ciblés : référence altérée, résultat incomplet et ouverture prématurée du test refusés. Les anciens résultats restent préservés en cas d’échec. Aucune performance test calculée. |
| 2 · Sélectionner le modèle admissible | Appliquer les règles de classement de phase 4 aux configurations complètes. Examiner l’admissibilité de la variante avec horaires et consigner la décision et sa justification. Vérifier le gain du candidat sur la référence. | Décision documentée avec modèle, variante, paramètres, identifiants des essais et preuves de validation. Sans arbitrage autorisant les horaires, retenir le meilleur modèle sans horaires conformément au protocole. Aucun accord ne sera supposé. |
| 3 · Choisir le seuil sur le développement | Utiliser exclusivement les 3 528 probabilités hors pli du candidat retenu. Appliquer la maximisation du F1 et les règles de départage fixées. Comparer les conséquences du seuil retenu à celles de 0,5 et produire la courbe précision-rappel. | Seuil numérique, tableau des seuils candidats local, AP hors pli, précision, rappel, F1, matrice de confusion et alertes. Vérification indépendante des calculs et des cas d’égalité. Les résultats sont présentés comme performances de réglage sur le développement. |
| 4 · Figer les choix et ajuster le pipeline final | Enregistrer modèle, variables, transformations, hyperparamètres, seuil, versions, graine et décisions dans un manifeste. Ajuster un pipeline neuf sur tout le développement, puis sauvegarder l’objet et son empreinte. Vérifier le chargement de l’objet et l’identité des prédictions de contrôle sur le développement. | Manifeste figé, pipeline sérialisé local et contrôle de rechargement réussi. Un ajustement final prévu, compteurs explicites. Le seuil reste celui de tâche 3. Aucune consultation des performances test. |
| 5 · Évaluer le modèle figé sur le test réservé | Vérifier le manifeste et l’objet, sélectionner les 882 salariés du test, appliquer les transformations déjà apprises et calculer leurs scores. Évaluer l’AP et les métriques au seuil figé. Calculer la référence constante sur les mêmes lignes. | Résultats finaux enregistrés : AP, précision, rappel, F1, matrice de confusion, départs détectés/manqués, fausses alertes et volume d’alertes. Exactement une prédiction par salarié du test, probabilités finies, paramètres du pipeline inchangés par la transformation. Première évaluation identifiée et tracée. |
| 6 · Interpréter les résultats finaux et leurs limites | Comparer les résultats test à ceux du développement en distinguant AP moyenne des plis et AP hors pli. Expliquer les erreurs et la charge d’intervention. Examiner les diagnostics de catégories inconnues et discuter généralisation, scores non calibrés et transférabilité du seuil. | Rapport final et figures agrégées compréhensibles pour le jury. Résultats défavorables et écarts de généralisation explicités. Aucune modification du modèle ou du seuil motivée par le test. Pistes métier à transmettre à la phase 8. |
| 7 · Vérifier, documenter et livrer la phase | Recalculer les métriques depuis les prédictions enregistrées, vérifier les empreintes, la chronologie des décisions, la couverture et l’intégrité du pipeline. Réexécuter le notebook en mode restitution depuis un noyau vide. Mettre à jour revue finale, README et journal. | Notebook exécuté, manifeste final, artefact local, résultats test et revue traçable. La réexécution restitue les résultats figés sans nouvel ajustement ni nouvelle sélection. Présenter la fin de phase avant les recommandations de phase 8. |

## Règles de sélection déjà fixées

Le classement utilise l’AP moyenne des cinq plis. La tolérance de 0,000001 et l’ordre de départage du protocole restent applicables. La référence de décision est le meilleur modèle sans horaires. Le candidat avec horaires peut le remplacer seulement si son gain dépasse la tolérance et si l’arbitrage éthique autorise cet usage avant l’évaluation finale. La décision sur les horaires précède le réglage du seuil du modèle retenu.

Le lancement d’une tâche ne constitue pas à lui seul un accord métier sur l’usage des horaires. En l’absence d’accord documenté, le scénario sans horaires prévu au protocole permet de poursuivre. L’examen détaillé de l’éthique et des recommandations reste à approfondir en phase 8.

## Règle de seuil et contrôles attendus

Le départ est prédit si le score est supérieur ou égal au seuil. Les candidats sont tous les scores hors pli distincts, complétés par 0 et une valeur strictement supérieure au score maximal, permettant de représenter l’absence d’alerte. Cette dernière valeur peut être supérieure à 1 si le score maximal vaut 1.

Le F1 maximal détermine les seuils admissibles à 0,000001 près. Le choix retient ensuite le moins d’alertes, puis le seuil le plus élevé si les volumes sont identiques. Les divisions par zéro suivent les conventions du protocole et sont signalées.

Les contrôles couvriront notamment scores ex æquo, inclusion au seuil, prédiction de tous ou d’aucun des salariés, égalités de F1, dénominateurs nuls et couverture exacte des prédictions hors pli. Une seconde méthode de calcul vérifiera le seuil et ses métriques. La courbe précision-rappel et le repère à 0,5 restent descriptifs.

Faute de coûts RH ou de capacité d’intervention chiffrés, la règle F1 demeure le compromis technique convenu. Une contrainte métier effectivement fournie avant l’évaluation finale devra être consignée comme amendement puis appliquée au développement. Aucun coût ni objectif de performance ne sera inventé.

## Gel, exécution et conservation des preuves

Le manifeste final reliera les empreintes de données et de partitions, le code utilisé, l’essai de validation sélectionné, la liste des variables, les paramètres, les versions, le seuil exact et l’arbitrage horaires. Après ajustement sur le développement, il référencera également l’empreinte de l’objet sérialisé. Ces éléments devront être enregistrés avant le calcul des performances test.

Le budget prévoit un ajustement final du candidat retenu et une première évaluation finale de ce pipeline. Les ajustements de prétraitement inclus dans le pipeline font partie de cet ajustement. Toute reprise technique nécessaire sera tracée séparément avec motif et statut, sans effacer l’historique.

Les fichiers individuels, probabilités, objets de modèles et tables détaillées restent dans data, exclu de Git. Les rapports partagés présentent des résultats agrégés. Le chargement de l’artefact utilise uniquement l’objet produit localement dont l’empreinte est vérifiée.

Une évaluation test déjà terminée doit être relue depuis ses sorties pour reconstruire les rapports. Les réexécutions du notebook ne doivent pas entraîner silencieusement le modèle ni réouvrir une recherche. Si une panne survient avant livraison des résultats, une reprise technique du même modèle figé sera identifiée comme telle. Toute adaptation motivée par les résultats test invaliderait leur rôle d’évaluation indépendante pour cette adaptation et demanderait une nouvelle évaluation indépendante.

## Interprétation et fin de phase

Les métriques obtenues après choix du seuil sur les prédictions hors pli décrivent son réglage. Elles ne constituent pas une estimation indépendante de cette sélection. Les performances test seront présentées avec leurs effectifs et dénominateurs. Une AP n’est pas un taux de bonnes prédictions, et une précision élevée sur très peu d’alertes peut coexister avec un rappel insuffisant.

Les rapports distingueront les départs manqués, les fausses alertes et les implications pour les RH sans chiffrer de bénéfices non établis. Les données synthétiques, groupes de profils, définitions incertaines et absence de calibration devront rester visibles. Aucun intervalle de confiance naïf fondé sur l’indépendance des salariés ou des cinq plis ne sera ajouté. Toute quantification supplémentaire de l’incertitude nécessitera une méthode adaptée aux groupes et documentée avant son calcul.

L’audit détaillé des biais, l’interprétation des facteurs et les recommandations RH seront traités dans la suite prévue du projet. Les résultats finaux ne seront pas utilisés pour retoucher le modèle au cours de ces analyses.

À la fin de chaque tâche, présenter le résultat, les contrôles et les réserves, puis attendre la demande de la tâche suivante.
