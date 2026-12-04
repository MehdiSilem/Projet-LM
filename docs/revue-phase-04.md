# Livraison et revue de phase 4

Revue effectuée le 4 décembre 2026 à la demande du porteur du projet pour la tâche 7. Les sept tâches techniques sont terminées. Aucun écart bloquant n’a été identifié dans les contrôles exécutés.

## Livrables et reproduction

Le [protocole d’évaluation](protocole-evaluation.md) fixe la population, la cible, les rôles, les partitions, les transformations, les variantes, les métriques et les règles de sélection. Les rapports de [groupes](groupes-profils.md), de [partition](partition-developpement-test.md) et de [plis](plis-validation.md) décrivent les manifestes locaux et leurs empreintes.

Depuis la racine du dépôt, exécuter `python3 scripts/verifier_protocole.py`. Le [script de contrôle](../scripts/verifier_protocole.py) reconstruit successivement les groupes, la partition et les plis dans un dossier temporaire, depuis la table de référence. Il compare chaque fichier à sa livraison puis contrôle les ensembles de salariés et de groupes. Une divergence interrompt la vérification.

## Résultats de la vérification

| Critère | Résultat constaté |
|---|---|
| Reconstruction des trois manifestes | Identique octet par octet aux livraisons |
| Population | 4 410 salariés couverts une fois par la partition |
| Groupes principaux | 1 470 groupes de trois |
| Développement | 3 528 salariés dans 1 176 groupes |
| Test | 882 salariés dans 294 groupes |
| Séparation développement/test | Salariés disjoints et groupes disjoints sous les clés de 20 et 22 champs |
| Validation croisée | Cinq plis, deux classes dans chaque entraînement et chaque validation |
| Séparation dans les plis | Salariés et deux clés de groupes disjoints entre entraînement et validation |
| Couverture du développement | Une validation et quatre entraînements par salarié |
| Test dans les plis | Aucun salarié |
| Rôles des champs | Variantes à 21 et 22 champs, rôles des 32 champs complets et champs réservés exclus |

La revue documentaire rapproche le protocole du cadrage et du plan. L’AP moyenne des cinq plis guide la sélection. La référence constante et les erreurs métier sont décrites. Le budget est de 28 configurations, soit 140 ajustements et cinq évaluations de référence. Le choix du seuil utilise les prédictions hors pli, avec maximisation du F1 comme compromis technique initial. Le modèle et le seuil doivent être figés avant le test final.

Les formulations qui annonçaient encore des tâches désormais réalisées ont été actualisées dans le protocole.

## Limites et éléments à suivre

Les prétraitements et modèles sont spécifiés. Leurs contrôles d’exécution, notamment l’ajustement des statistiques exclusivement sur l’entraînement, seront vérifiés lors de leur implémentation en phase 6. La présente revue vérifie les partitions, les rôles et les règles écrites.

Les coûts des erreurs et la capacité d’intervention RH restent inconnus. La règle F1 est une convention technique documentée. L’usage final des horaires attend l’arbitrage éthique prévu, et les variables personnelles restent réservées à la description et à l’examen des biais.

Les limites sémantiques et temporelles du dictionnaire demeurent. La séparation porte sur une cohorte synthétique et sur des groupes de profils similaires. Les scores de validation utilisés pour sélectionner une configuration pourront être optimistes, et le test réservé servira à l’évaluation finale.

Les scripts sont liés aux empreintes et à la structure des sources auditées. Une nouvelle livraison nécessitera une révision du protocole et des contrôles. Les fichiers de code et documentation sont encore localement non suivis dans Git lors de cette revue, ce qui laisse leur enregistrement dans l’historique à effectuer.

## Décision de fin de phase

La revue technique conclut que le protocole est prêt pour l’exploration prévue en phase 5. La validation de passage du porteur du projet reste à consigner. L’exploration devra sélectionner explicitement les 3 528 identifiants marqués development dans le manifeste de partition.

## Analyse complémentaire demandée après livraison

La nouvelle exécution du contrôle complet confirme l’identité des trois manifestes et toutes les disjonctions. Un essai avec une copie temporaire de la partition modifiée a confirmé son rejet par l’empreinte et la préservation du fichier de sortie précédent.

La séparation par groupes traite le risque identifié dans l’audit des profils répétés. Elle s’appuie toutefois sur une définition de similarité choisie pour cette cohorte. Les 4 410 lignes correspondent à 1 470 groupes de profils, ce qui doit être expliqué dans la restitution et pris en compte pour toute future quantification de l’incertitude.

Les deux variantes ont la même grille au sein de chaque famille de modèles. Le budget attribue six configurations à la régression et huit à la forêt par variante. Il assure une comparaison documentée dans ce périmètre et ne permet pas de revendiquer une recherche exhaustive du meilleur modèle possible.

Le classement SHA-256 et la répartition cyclique sont des choix déterministes propres au projet, adaptés aux groupes homogènes de trois et vérifiés sur cette cohorte. Leur interprétation et leurs conditions d’application sont documentées. Les contrôles par empreintes fixent les entrées de référence.

L’AP moyenne, les départages et le F1 utilisé pour choisir le seuil ont été définis avant les essais. L’utilisation des mêmes prédictions de validation pour choisir une configuration puis son seuil peut rendre les performances de développement optimistes. Cette limite est inscrite dans le protocole et le test réservé conserve son rôle d’évaluation finale.

L’écart numérique de 0,000001 pour les départages relève d’une convention de calcul. Il ne constitue pas un seuil de gain utile pour les RH. L’examen des erreurs, du volume d’alertes et de l’usage des horaires sera nécessaire pour défendre la décision finale.

L’absence de chevauchement des partitions est vérifiée. La prévention complète des fuites demandera également les contrôles des pipelines en phase 6. Le test demeure accessible sur disque et sa réserve repose sur l’utilisation explicite des manifestes dans les étapes suivantes.

L’avis technique reste favorable au passage à la planification de phase 5. Les principales suites sont l’exploration limitée au développement, l’implémentation contrôlée des transformations et l’enregistrement du travail dans l’historique Git.
