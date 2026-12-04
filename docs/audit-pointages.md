# Audit des pointages · Phase 2, tâche 6

Reproduction depuis la racine du dépôt avec Python standard.

`python3 scripts/audit_pointages.py`

Un autre dossier de sources peut être passé en argument. L’appariement est effectué par identifiant et date, indépendamment de l’ordre des lignes et colonnes.

## Structure et calendrier

- Identifiants dans chaque table et dans les données RH : 4410 ; ensembles identiques.
- Dates distinctes dans chaque table : 261 ; ensembles identiques.
- Ordre des dates identique entre entrée et sortie : True.
- Période : 2015-01-01 au 2015-12-31.
- Dates hors 2015 : 0.
- Dates de week-end présentes : 0.
- Couples salarié-date attendus : 1151010.

- Jours du lundi au vendredi de 2015 absents des en-têtes : 0.

## Paires et qualité des horodatages

| Contrôle | Nombre |
|---|---:|
| Deux pointages présents | 1041930 |
| Deux pointages manquants | 109080 |
| Pointage isolé | 0 |
| Entrées manquants | 109080 |
| Sorties manquants | 109080 |
| Entrées invalides | 0 |
| Sorties invalides | 0 |
| Entrées hors date de colonne | 0 |
| Sorties hors date de colonne | 0 |
| Amplitude nulle ou négative | 0 |
| Amplitude de 24 heures ou plus | 0 |
| Paires à horodatages valides, sur la date attendue, et amplitude entre 0 et 24 h strictement | 1041930 |

## Répartition des amplitudes exploitables

Les seuils de 4 et 12 heures servent au repérage descriptif des cas inhabituels. Les 8 heures correspondent à la référence contractuelle observée dans StandardHours. Les temps de pause et les motifs de présence sont inconnus.

- Minimum : 4.727 h.
- Médiane : 7.420 h.
- Moyenne : 7.709 h.
- Maximum : 12.089 h.
- Amplitude inférieure à 4 heures : 0 paires.
- Amplitude supérieure à 12 heures : 5 paires.
- Amplitude supérieure à 8 heures : 335835 paires.

## Couverture par salarié et par date

- Paires exploitables par salarié, minimum / médiane / maximum : 225 / 236 / 248.
- Salariés sans aucune paire exploitable : 0.
- Couples sans aucun pointage : 9.48 %.

Dates sans pointage pour l’ensemble des salariés :

2015-01-01, 2015-01-14, 2015-01-26, 2015-03-05, 2015-05-01, 2015-07-17, 2015-09-17, 2015-10-02, 2015-11-09, 2015-11-10, 2015-11-11, 2015-12-25

Le statut de jour férié, de congé ou d’absence individuelle n’est pas fourni. Les dates sans pointage restent documentées avec cette incertitude.

## Traitements proposés à valider en tâche 7

| Situation | Proposition pour la phase 3 |
|---|---|
| NA ou pointage isolé | Conserver une valeur manquante pour l’amplitude ; documenter le nombre de journées renseignées. |
| Format invalide, date discordante ou amplitude hors de ]0, 24[ heures | Signaler et isoler la paire pour examen avant calcul des agrégats. |
| Amplitude inhabituelle mais cohérente | Conserver la valeur brute et analyser sa plausibilité avant toute suppression ou limitation. |
| Date sans pointage pour tous | La signaler comme date sans observation ; distinguer ces dates des absences individuelles dans les indicateurs de couverture. |
| Agrégats individuels | Calculer à partir des paires valides et conserver leur effectif. Examiner l’apport prédictif et le risque de surveillance lors de l’arbitrage éthique. |

Le fuseau horaire et la gestion du travail de nuit restent à préciser auprès du référent. Les amplitudes décrivent la présence entre deux badgeages. Leur comparaison à 8 heures ne démontre ni heures supplémentaires rémunérables ni travail effectif pendant toute la plage.
