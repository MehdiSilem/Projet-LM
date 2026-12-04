# Phase 6 · Modèles et amélioration

**État — sept tâches terminées le 4 décembre 2026.** La [revue finale](revue-phase-06.md) confirme la reproduction des 140 ajustements, la cohérence des résultats et l’exécution du notebook. La [comparaison complète](comparaison-modeles.md) présente les candidats et leurs limites. La phase 7 reste à lancer sur demande, selon le [protocole](protocole-evaluation.md).

## Objectif et périmètre

Construire et comparer des modèles capables d’anticiper les départs, mesurer leur gain sur une référence simple et évaluer l’apport de l’amplitude de présence. La phase doit produire des résultats vérifiables, y compris si aucun gain n’est observé.

Les essais portent exclusivement sur les 3 528 salariés du développement, soit 1 176 groupes, 570 départs et 2 958 maintiens. Les cinq plis groupés de phase 4 sont réutilisés tels quels. Le test réservé reste destiné à la phase 7.

Les deux variantes comportent 21 champs RH/enquêtes et, pour la seconde, AmplitudeMoyenneHeures en plus. Les variables personnelles, identifiants, constantes et contrôles de couverture conservent leurs exclusions prévues au protocole. Les croisements exploratoires de phase 5 ne deviennent pas des variables supplémentaires.

## Tâches successives

| Tâche | Travail prévu | Livrable et critère de fin |
|---|---|---|
| 1 · Préparer et sécuriser le cadre de modélisation | Renforcer les contrôles d’exhaustivité identifiés en phase 5 : inventaire des fichiers, champs attendus, 55 paires de corrélations uniques et 48 cellules des trois croisements. Ajouter des essais de rejet des collections incomplètes. Vérifier les références de données et les plis. Fixer les versions compatibles, la graine et le nombre de processus. Décrire les sorties et créer le notebook initial de modélisation. | Cadre de modélisation documenté, notebook initial, environnement vérifié et contrôles structurels réussis. Une sortie absente, tronquée ou dupliquée doit être rejetée. Aucun entraînement de modèle à ce stade. |
| 2 · Implémenter les prétraitements sans fuite | Construire les pipelines des variantes à 21 et 22 champs : imputation médiane/mode, one-hot et standardisation numérique pour la régression logistique. Respecter les cas limites du protocole et conserver les noms de colonnes transformées. | Pipelines et contrôles ciblés : modalité inconnue, égalité de modes, colonne entièrement manquante, variance nulle, entrées finies et exclusion des champs réservés. Modifier la validation ne doit pas changer les statistiques apprises sur l’entraînement. |
| 3 · Construire l’évaluation commune et la référence | Implémenter le parcours des cinq plis, les métriques et le registre des essais. Calculer la référence à score 0 sur chaque validation. Préparer l’enregistrement des prédictions hors pli et le suivi des erreurs. | Cinq évaluations de référence. AP égale à la proportion de départs de chaque validation, rappel et alertes nuls. Contrôles de couverture des salariés, de séparation des groupes et de calcul des métriques sur des exemples indépendants. |
| 4 · Évaluer la régression logistique | Exécuter les six configurations prévues pour chacune des deux variantes, sur les mêmes cinq plis. Consigner convergence, scores, paramètres, durée et prétraitements. | Douze configurations, soit 60 ajustements prévus. Pour chaque configuration complète : cinq résultats de validation et une probabilité hors pli par salarié. Tout échec ou défaut de convergence est identifié et exclu du classement jusqu’à résolution. |
| 5 · Évaluer la forêt aléatoire | Exécuter les huit configurations prévues pour chacune des deux variantes avec le même moteur d’évaluation. Vérifier la graine, les paramètres explicites et le calcul des poids équilibrés sur l’entraînement seulement. | Seize configurations, soit 80 ajustements prévus. Même structure de résultats et mêmes contrôles de couverture que pour la régression. Aucun élargissement de grille sans amendement préalable documenté. |
| 6 · Comparer les modèles et l’apport des horaires | Rassembler les 28 configurations. Présenter AP par pli, moyenne, dispersion, gain sur référence, AP hors pli et coût de calcul. Comparer les variantes à hyperparamètres identiques puis leurs meilleurs réglages sous budget égal. Présenter les conséquences descriptives du seuil 0,5. | Rapport comparatif et figures issus des résultats enregistrés, avec classement technique conforme aux règles de départage. Candidats avec et sans horaires identifiés, limites et échecs visibles, conclusion sur le gain réellement observé. Aucun seuil optimisé à cette étape. |
| 7 · Vérifier, documenter et livrer la phase | Contrôler l’exhaustivité des configurations et prédictions, recalculer les métriques depuis les probabilités enregistrées, vérifier les fuites et la traçabilité. Réexécuter le notebook depuis un noyau vide et reproduire les résultats numériques avec tolérance annoncée. Mettre à jour journal, README et revue finale. | Notebook exécuté, scripts, registre local des essais, tableau comparatif et revue de phase. Les 140 ajustements prévus et cinq références sont rapprochés des exécutions effectives, reprises et échecs. Les données individuelles restent locales. Présenter la fin de phase avant la sélection finale de phase 7. |

## Budget fixé avant essais

| Modèle | Grille du protocole | Par variante | Deux variantes × cinq plis |
|---|---|---:|---:|
| Régression logistique | C = 0,1 / 1 / 10, poids uniformes ou équilibrés | 6 configurations | 60 ajustements |
| Forêt aléatoire | Profondeur 5 ou illimitée, feuille minimale 1 ou 5, poids uniformes ou équilibrés | 8 configurations | 80 ajustements |
| Référence constante | Score 0 pour tous, prédiction maintien | Une référence commune | 5 évaluations |

Total : 28 configurations, 140 ajustements et cinq évaluations de référence. La forêt utilise 300 arbres. La régression utilise L2, lbfgs et un plafond initial de 2 000 itérations. Les autres paramètres restent ceux du protocole. Les versions et leur correspondance avec ces paramètres seront contrôlées avant exécution.

Le registre distinguera les ajustements de recherche initiaux, les reprises pour échec ou convergence et les réexécutions de vérification. La reproduction de tâche 7 représente du calcul supplémentaire sans ajouter de nouvelles configurations à la recherche. Les durées seront enregistrées, sans exigence d’égalité entre exécutions. Une incompatibilité de dépendances, un changement de méthode ou une extension de grille devra être documenté avant les essais concernés.

## Règles de comparaison et traçabilité

L’AP moyenne des cinq plis détermine le classement technique. L’AP calculée sur l’ensemble des prédictions hors pli est un résultat complémentaire distinct. L’écart-type descriptif utilise le diviseur 5 et sera accompagné des minimum et maximum. La dispersion entre plis ne constitue pas un intervalle de confiance.

Pour chaque configuration complète, les prédictions doivent couvrir exactement une fois les 3 528 salariés, avec une validation conforme au manifeste. Les probabilités de la classe départ doivent être finies et comprises entre 0 et 1. Les paramètres du prétraitement et les poids de classes sont appris uniquement dans l’entraînement du pli. Le registre conserve notamment les versions, empreintes, paramètres, graine, processus, durées, avertissements, noms et nombres de colonnes transformées.

Les métriques au seuil 0,5 servent à décrire rappel, précision, F1, matrice de confusion et volume d’alertes. Elles ne servent pas à optimiser le seuil pendant cette phase. Le classement respecte la tolérance de 0,000001 et l’ordre de départage prévus au protocole.

Les chiffres des nouveaux commentaires et tableaux seront calculés depuis les résultats ou couverts par des assertions. Les contrôles de reproduction porteront d’abord sur les effectifs, configurations, probabilités et métriques. Les différences de rendu des figures entre environnements seront distinguées des différences numériques.

Les sorties individuelles, identifiants, probabilités et objets de modèles restent dans data, exclu de Git. Les rapports et figures partagés présentent des résultats agrégés. Le journal reste actualisé après chaque tâche. La publication Git éventuelle devra respecter l’identité auteur souhaitée par le porteur du projet.

## Limites à conserver dans les conclusions

Les associations exploratoires ne garantissent pas la prédiction et ne prouvent aucun effet causal. Les modèles sont évalués sur une cohorte synthétique avec profils répétés. Le développement a déjà servi à l’exploration et servira à la comparaison des configurations : les scores après sélection peuvent être optimistes. Les incertitudes du dictionnaire et les limites des badgeages restent applicables.

Un gain lié à l’amplitude devra être décrit avec son ampleur, sa variation entre plis et son coût de calcul. L’admissibilité métier des horaires reste conditionnée à l’arbitrage éthique du protocole. L’absence de gain sera présentée explicitement. Aucun objectif chiffré de performance n’est ajouté au nom du jury.

## Passage à la phase 7

La phase 6 fournit un classement technique et des candidats comparables. La phase 7 fixera le modèle admissible et son seuil à partir du développement, consignera la décision sur les horaires, réajustera le pipeline sur tout le développement et évaluera le test réservé. L’analyse détaillée des biais, les recommandations RH et leur validation terrain garderont leur place dans les phases prévues.

À la fin de chaque tâche, présenter le résultat, les contrôles et les réserves, puis attendre la demande de la tâche suivante.
