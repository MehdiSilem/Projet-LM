# Réservation du test · Phase 4, tâche 3

Partition créée et vérifiée le 4 décembre 2026 à partir de la table et des groupes de référence du protocole.

## Méthode retenue

Les 1 470 groupes ont tous trois salariés et une cible homogène. La répartition s’effectue séparément dans les strates départ et maintien. Le test contient 294 groupes, soit exactement 20 % de la population.

L’allocation proportionnelle donne 47,4 groupes de départs et 246,6 groupes de maintiens. L’arrondi par plus fort reste donne 47 et 247 groupes. Cette allocation rapproche au mieux la proportion de départs de la cohorte pour un test de 294 groupes entiers.

Pour choisir les groupes au sein de chaque strate, la méthode `stratified_sha256_rank_v1` trie les SHA-256 du texte `42|group_id`, puis prend les premiers groupes jusqu’au quota. Le group_id départage une éventuelle égalité. Cette sélection déterministe utilise la graine 42 fixée au protocole et Python standard. Elle est définie avant tout essai de modèle. Elle exploite la cible uniquement pour la stratification.

## Effectifs vérifiés

| Partition | Salariés | Groupes | Départs | Maintiens | Proportion de départs |
|---|---:|---:|---:|---:|---:|
| Développement | 3 528 | 1 176 | 570 | 2 958 | 16,1565 % |
| Test | 882 | 294 | 141 | 741 | 15,9864 % |
| Total | 4 410 | 1 470 | 711 | 3 699 | 16,1224 % |

## Reproduction et contrôles

Exécuter `python3 scripts/reserver_test.py`. Le [script](../scripts/reserver_test.py) contrôle les empreintes des deux entrées et écrit atomiquement `data/partitions/partition_developpement_test.json`. Ce manifeste local associe chaque EmployeeID à son groupe et à sa partition. Il contient également la méthode, les paramètres, les empreintes sources et les effectifs agrégés.

Empreinte SHA-256 du manifeste `d3871cf3f66e98430826b48c469a52dc5b44871368adb1f764ee022977aef05c`.

Les contrôles ont confirmé la couverture exhaustive des 4 410 salariés et l’absence de salarié commun aux deux partitions. Les groupes sont disjoints sous les clés de 20 et de 22 champs. Les deux classes sont présentes dans les deux partitions. Inverser l’ordre des entrées conserve la partition. Une nouvelle exécution dans un dossier temporaire produit un fichier identique octet par octet.

## Utilisation à partir de cette étape

Le manifeste fixe le test réservé pour l’évaluation finale en phase 7. La création des plis, l’exploration, les choix de modèles, de variables et de seuils utilisent le développement selon le protocole. Les accès au test à cette étape ont servi aux contrôles structurels et à la stratification. Le fichier local reste accessible techniquement, et le respect de la réserve sera assuré dans les commandes des étapes suivantes par la sélection explicite du développement.

La méthode actuelle est adaptée aux groupes homogènes de taille trois vérifiés dans cette étude. Toute nouvelle source ou structure de groupes nécessitera une révision documentée. La prochaine tâche construit les cinq plis sur les 1 176 groupes du développement.
