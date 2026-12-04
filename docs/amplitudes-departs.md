# Amplitudes de présence · Phase 5, tâche 5

Analyse du 4 décembre 2026 sur les 3 528 salariés du développement, répartis en 1 176 groupes. Les indicateurs individuels donnent le même poids à chaque salarié.

## Distributions selon la cible

| Mesure | Population | Disponibles | Manquants | Min | Q1 | Médiane | Q3 | Max |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| AmplitudeMoyenneHeures | Maintien | 2958 | 0 | 5.9587 | 6.6125 | 7.3190 | 8.0091 | 11.0310 |
| AmplitudeMoyenneHeures | Départ | 570 | 0 | 5.9621 | 7.0916 | 8.1522 | 9.7895 | 11.0214 |
| JoursPointes | Maintien | 2958 | 0 | 225.0000 | 231.0000 | 236.0000 | 241.0000 | 248.0000 |
| JoursPointes | Départ | 570 | 0 | 227.0000 | 232.0000 | 237.0000 | 241.0000 | 248.0000 |
| CouverturePointages | Maintien | 2958 | 0 | 0.9036 | 0.9277 | 0.9478 | 0.9679 | 0.9960 |
| CouverturePointages | Départ | 570 | 0 | 0.9116 | 0.9317 | 0.9518 | 0.9679 | 0.9960 |

Le développement totalise 833292 paires valides. La couverture est JoursPointes / 249 selon la définition fixée en phase 3. Les 3 528 amplitudes individuelles sont disponibles.

## Départs par classe d’amplitude

Les bornes sont les quartiles calculés sur le développement sans utiliser la cible. Les intervalles sont ouverts à gauche et fermés à droite, avec inclusion des valeurs inférieures dans la première classe. Les bornes répétées sont fusionnées, les ex æquo restent ensemble. Les valeurs exactes sont enregistrées dans le JSON local et les libellés sont arrondis à quatre décimales.

| Classe (heures) | Salariés | Groupes | Départs | Maintiens | Taux | Écart global (points) |
|---|---:|---:|---:|---:|---:|---:|
| ≤ 6.6797 | 882 | 306 | 94 | 788 | 10.66 % | -5.50 |
| ]6.6797, 7.4135] | 882 | 312 | 77 | 805 | 8.73 % | -7.43 |
| ]7.4135, 8.3499] | 882 | 311 | 129 | 753 | 14.63 % | -1.53 |
| > 8.3499 | 882 | 295 | 270 | 612 | 30.61 % | +14.46 |
| Manquant | 0 | 0 | 0 | 0 | Non calculable | Non calculable |

## Amplitude et satisfaction de l’environnement

| Niveau | Salariés | Groupes | Amplitudes manquantes | Q1 (h) | Médiane (h) | Q3 (h) | Couverture médiane |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 670 | 225 | 0 | 6.6844 | 7.3931 | 7.9770 | 0.9478 |
| 2 | 672 | 225 | 0 | 6.7178 | 7.4330 | 8.4441 | 0.9438 |
| 3 | 1082 | 363 | 0 | 6.5934 | 7.3258 | 8.2948 | 0.9478 |
| 4 | 1085 | 363 | 0 | 6.7171 | 7.5068 | 8.7065 | 0.9518 |
| Manquant | 19 | 17 | 0 | 6.6877 | 7.5072 | 9.0351 | 0.9639 |

## Amplitude et satisfaction au travail

| Niveau | Salariés | Groupes | Amplitudes manquantes | Q1 (h) | Médiane (h) | Q3 (h) | Couverture médiane |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 678 | 228 | 0 | 6.6127 | 7.4816 | 8.4875 | 0.9478 |
| 2 | 696 | 232 | 0 | 6.7359 | 7.4060 | 8.0202 | 0.9478 |
| 3 | 1068 | 357 | 0 | 6.5923 | 7.3457 | 8.1149 | 0.9478 |
| 4 | 1068 | 359 | 0 | 6.7283 | 7.5000 | 8.6702 | 0.9518 |
| Manquant | 18 | 16 | 0 | 6.8438 | 7.2987 | 7.7100 | 0.9458 |

## Amplitude et équilibre de vie

| Niveau | Salariés | Groupes | Amplitudes manquantes | Q1 (h) | Médiane (h) | Q3 (h) | Couverture médiane |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 182 | 61 | 0 | 6.5334 | 7.3209 | 8.1008 | 0.9478 |
| 2 | 814 | 274 | 0 | 6.7162 | 7.4268 | 8.6124 | 0.9478 |
| 3 | 2151 | 721 | 0 | 6.6830 | 7.4187 | 8.3080 | 0.9478 |
| 4 | 355 | 120 | 0 | 6.6128 | 7.4006 | 8.0130 | 0.9478 |
| Manquant | 26 | 25 | 0 | 6.8119 | 7.1244 | 7.9822 | 0.9478 |

## Lecture des associations

La médiane des amplitudes individuelles est de 8,1522 heures chez les salariés partis, contre 7,3190 heures chez les maintiens, soit environ 50 minutes d’écart. La classe supérieure à 8,3499 heures compte 270 départs sur 882 salariés (30,61 %). Les trois classes précédentes présentent respectivement 10,66 %, 8,73 % et 14,63 %. Ces observations motivent la comparaison des modèles avec et sans horaires prévue au protocole.

La couverture médiane est de 237 jours sur 249 chez les départs et de 236 sur 249 chez les maintiens. Tous les salariés du développement disposent d’une amplitude moyenne. Les différences de disponibilité sont décrites avec les distributions et pourront être examinées comme facteur de contexte.

Les médianes d’amplitude selon les niveaux renseignés de satisfaction et d’équilibre de vie sont proches visuellement et les intervalles interquartiles se recouvrent largement. Les tableaux ne montrent pas de progression régulière des médianes avec les niveaux. Une association entre amplitude et départ peut donc coexister avec ces différences descriptives limitées entre niveaux d’enquête. Les non-réponses portent sur 19, 18 ou 26 salariés et demandent une interprétation prudente.

## Figures

![Amplitudes et départs](figures/phase-05/amplitudes-departs.png)

![Amplitudes et enquêtes](figures/phase-05/amplitudes-enquetes.png)

## Interprétation et limites

Les boxplots représentent médiane, quartiles et moustaches à 1,5 fois l’écart interquartile, avec les points au-delà. Les barres verticales des graphiques par niveau représentent Q1–Q3, avec la médiane au centre. Les taux décrivent les départs au sein de chaque classe. Les groupes peuvent être présents dans plusieurs classes car les amplitudes diffèrent entre leurs membres.

Une amplitude mesure la présence entre deux badgeages et peut inclure des pauses. La référence contractuelle de 8 heures conserve son rôle contextuel. Les causes des jours sans observation, le fuseau et les conventions de nuit restent inconnus. La couverture décrit la disponibilité des pointages et ne permet pas de déduire une absence injustifiée.

Les associations restent marginales, avec des facteurs possibles tels que métier, ancienneté et organisation du travail. Les petits effectifs de non-réponse et la répétition des profils limitent les conclusions. L’apport prédictif des horaires sera mesuré sur les mêmes plis que la variante sans horaires en phase 6. Leur usage final reste soumis à l’arbitrage éthique prévu au protocole.

Reproduction avec `.venv/bin/python scripts/analyser_amplitudes.py`. Les empreintes et le filtrage development sont contrôlés par le chargeur commun.
