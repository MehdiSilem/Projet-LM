# Revue de la phase 3

Revue réalisée le 4 décembre 2026 à la demande du porteur du projet. Les six tâches satisfont les critères du plan sur les sources de référence. Aucun écart bloquant de calcul ou de population n’a été identifié dans les vérifications réalisées.

## Vérifications réalisées

Lecture du schéma, du plan et des scripts de préparation, de sensibilité et de construction finale. Nouvelle exécution de la commande complète dans un dossier temporaire, comprenant deux reconstructions depuis les sources. Comparaison octet par octet avec la table livrée, puis rapprochement de toutes les valeurs RH et enquêtes avec les CSV bruts selon les types attendus. Essai avec une source volontairement altérée dans un dossier temporaire et vérification de la préservation de la sortie précédente.

| Critère | Constat |
|---|---|
| Règles et traçabilité | D1 à D7 documentées et accord de passage consigné |
| Population et cible | 4 410 salariés uniques, 711 départs et 3 699 maintiens, cible individuelle préservée |
| Types et manquants | 32 champs, 111 valeurs manquantes réparties conformément à l’audit |
| Pointages | 1 041 930 paires valides, 249 dates observées, 12 dates vides |
| Sensibilité | Cinq salariés concernés, effet compris entre 0,261962 et 0,291033 minute, conservation conforme à D6 |
| Reproductibilité | Nouvelle sortie identique octet par octet à la livraison |
| Gestion d’échec | Source altérée rejetée, fichier de sortie précédent préservé |
| Données individuelles et Git | Sorties ignorées par Git, aucun fichier data actuellement suivi |

## Limites à conserver dans le suivi

Les empreintes et effectifs codés dans les scripts fixent la version des sources de cette étude. Une nouvelle livraison de données nécessitera un nouvel audit et une mise à jour des références. Les deux reconstructions utilisent le même code et vérifient son déterminisme. Les contrôles indépendants des valeurs sources et des agrégats consignés aux tâches précédentes complètent cette vérification.

La provenance des colonnes finales est attribuée par position. Elle concorde avec les en-têtes actuels, protégés par les empreintes des fichiers. En cas d’évolution du schéma, cette attribution devra être revue.

Les scripts et documents sont présents localement mais apparaissent encore comme fichiers non suivis dans Git lors de cette revue. La traçabilité documentaire est disponible dans le dossier, tandis que son enregistrement dans l’historique Git reste à effectuer.

Les ambiguïtés sémantiques et temporelles du dictionnaire restent ouvertes. Age, Gender et MaritalStatus attendent l’arbitrage sur leur usage prédictif. Le dénominateur de couverture est calculé sur la cohorte complète et son rôle actuel reste celui d’un contrôle de disponibilité. Les imputations et transformations apprises devront être ajustées uniquement sur l’entraînement. Les profils répétés nécessitent une séparation par groupes en phase 4.

## Avis de revue

La base préparée permet de passer à la définition du protocole d’évaluation de phase 4. La décision de passage appartient au porteur du projet. La préparation des données est vérifiée dans le périmètre prévu, et les réserves ci-dessus accompagnent la livraison.
