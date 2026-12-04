# Livraison de la table d’analyse · Phase 3, tâche 6

Table livrée et vérifiée le 4 décembre 2026. Les six tâches techniques de la phase 3 sont terminées. Le passage à la phase 4 reste à décider par le porteur du projet.

## Livrable et reproduction

La table locale `data/processed/table_analyse.json` contient 4 410 lignes et 32 colonnes dans sa section `records`, triées par EmployeeID. Elle est accompagnée des sections `schema` et `checks`. Le JSON conserve les types et les valeurs nulles selon la convention de tâche 3. Le dossier data est exclu du suivi Git.

Depuis la racine du dépôt, exécuter avec Python standard

```bash
python3 scripts/construire_table_analyse.py
```

Le [script](../scripts/construire_table_analyse.py) reconstruit deux fois la table depuis les trois CSV et l’archive de data/raw, en réutilisant les traitements vérifiés. Il compare intégralement les deux résultats avant l’écriture atomique de la sortie. Les empreintes des sources sont vérifiées à chaque reconstruction. Une erreur de contrôle interrompt la livraison.

Empreinte SHA-256 de la sortie vérifiée `90b61622f3d1a3f6b83dff4470f88fc7b53c60972a7f35481ccce3712f40b3e1`.

## Contrôles de livraison

| Contrôle | Résultat |
|---|---|
| Jointure RH et pointages | Un-à-un, mêmes identifiants |
| Population | 4 410 identifiants uniques |
| Cible | 711 départs et 3 699 maintiens, identique pour chaque salarié à la source |
| Schéma | 24 champs RH, 5 réponses aux enquêtes, 3 indicateurs horaires |
| Valeurs nulles | NumCompaniesWorked 19, TotalWorkingYears 9, EnvironmentSatisfaction 25, JobSatisfaction 20, WorkLifeBalance 38 |
| Autres valeurs nulles | 0 |
| Pointages | 1 041 930 paires valides, de 225 à 248 par salarié |
| Calendrier | 249 dates observées, 12 dates entièrement vides sur 261 |
| Journées supérieures à 12 h | Cinq conservées selon l’analyse de sensibilité |
| Deux reconstructions depuis les sources | Résultats intégralement identiques |
| Relecture du fichier final | Identique au résultat calculé |

Un contrôle indépendant supplémentaire compare toutes les cellules RH et enquêtes aux CSV bruts, selon les types attendus, et tous les agrégats à la sortie vérifiée de tâche 4. Il vérifie également la provenance de chaque colonne et la formule de couverture. Tous ces contrôles sont conformes.

## Colonnes, formules et rôles

Le [schéma de préparation](schema-preparation.md) détaille les 32 champs et leur source. Le [dictionnaire](dictionnaire-variables.md) donne les définitions et unités. Le fichier livré contient aussi le type et la source de chaque champ, ainsi que les formules des trois indicateurs.

EmployeeID sert aux jointures et contrôles, Attrition est la cible. Les trois constantes sont des contrôles. Age, Gender et MaritalStatus restent réservés à l’arbitrage éthique. Les 21 autres champs RH et enquêtes sont candidats à la modélisation. AmplitudeMoyenneHeures est disponible pour l’essai avec horaires. JoursPointes et CouverturePointages documentent la disponibilité des pointages.

Les règles et résultats détaillés sont consignés dans les rapports de [préparation RH](preparation-variables-rh.md), de [pointages](preparation-pointages.md) et de [sensibilité aux journées longues](sensibilite-journees-longues.md).

## Réserves pour la suite

Les incertitudes du dictionnaire demeurent, notamment sur la dernière promotion ou augmentation, les dates de mise à jour RH et la période d’évaluation du manager. Les amplitudes peuvent inclure des pauses. Les valeurs manquantes seront imputées dans les plis d’entraînement. Les profils répétés conservent leurs identifiants distincts et devront rester dans une même partition selon le protocole de phase 4. La table constitue la base préparée pour définir ce protocole.
