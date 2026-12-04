# Indicateurs de pointage · Phase 3, tâche 4

Calcul vérifié le 4 décembre 2026 selon les décisions D5 et D6 du [schéma](schema-preparation.md).

## Reproduction

Exécuter `python3 scripts/preparer_pointages.py` depuis la racine du dépôt. Le [script](../scripts/preparer_pointages.py) utilise les fonctions de lecture et de validation de l’audit. Il vérifie l’empreinte de l’archive et la population RH avant le calcul. La sortie locale `data/interim/pointages_agreges.json` contient les contrôles agrégés et les indicateurs des 4 410 salariés. Son écriture est atomique après validation.

## Formules

Les entrées et sorties sont appariées par EmployeeID et date. Une paire valide contient deux horodatages à la date attendue avec une durée strictement comprise entre 0 et 24 heures. Les paires manquantes gardent une amplitude inconnue et sont exclues de la moyenne.

| Indicateur | Définition |
|---|---|
| AmplitudeMoyenneHeures | Somme des durées valides en secondes divisée par le nombre de paires valides puis par 3 600. Valeur nulle en l’absence de paire valide. |
| JoursPointes | Nombre de paires valides du salarié. |
| CouverturePointages | JoursPointes divisé par les 249 dates avec au moins un pointage dans la cohorte. |

## Résultats et vérification

- 4 410 identifiants uniques, identiques à la population RH.
- 261 dates sources, dont 249 avec observation et 12 entièrement vides.
- 1 041 930 paires valides et 109 080 couples salarié-date sans pointage.
- Entre 225 et 248 paires valides par salarié, soit une couverture entre 90,36 % et 99,60 %.
- Aucun pointage isolé, horodatage invalide, décalage de date ou amplitude hors domaine.
- Les cinq amplitudes supérieures à 12 heures sont incluses selon D6. Leur analyse de sensibilité est prévue en tâche 5.

Un recalcul indépendant depuis les CSV de l’archive, utilisant une autre lecture et un autre parseur de dates, confirme les trois indicateurs pour chacun des 4 410 salariés après relecture du JSON.

Dates entièrement vides dans la cohorte

2015-01-01, 2015-01-14, 2015-01-26, 2015-03-05, 2015-05-01, 2015-07-17, 2015-09-17, 2015-10-02, 2015-11-09, 2015-11-10, 2015-11-11, 2015-12-25.

La cause de ces journées vides demeure inconnue. Les amplitudes mesurent la présence entre deux pointages et peuvent inclure des pauses. Le fuseau horaire et les conventions de travail de nuit restent à préciser selon le dictionnaire. La jointure avec la table RH préparée est prévue en tâche 6.
