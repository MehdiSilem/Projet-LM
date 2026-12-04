# Sensibilité aux journées longues · Phase 3, tâche 5

Analyse réalisée le 4 décembre 2026 selon D6. Les cinq amplitudes strictement supérieures à 12 heures concernent cinq salariés, avec une journée longue chacun.

## Méthode et reproduction

Exécuter `python3 scripts/analyser_journees_longues.py` depuis la racine du dépôt. Le [script](../scripts/analyser_journees_longues.py) vérifie les sources par le calcul principal de la tâche 4, puis recalcule les moyennes individuelles à partir des paires valides.

Pour chaque salarié concerné, la moyenne principale utilise toutes les paires valides. La moyenne de sensibilité utilise les paires dont l’amplitude est inférieure ou égale à 12 heures. Son dénominateur est réduit du nombre de journées retirées. L’écart en minutes vaut 60 fois la différence entre ces deux moyennes en heures.

Le détail avec identifiants, effectifs, deux moyennes et écarts est conservé dans `data/interim/sensibilite_journees_longues.json`, exclu du suivi Git. Les moyennes principales et les effectifs sont rapprochés du calcul de tâche 4. La relecture du fichier vérifie les cinq identifiants uniques, les écarts et la réconciliation des durées retirées à partir des moyennes et effectifs.

## Résultats agrégés

| Mesure parmi les cinq salariés concernés | Écart en minutes |
|---|---:|
| Minimum | 0,261962 |
| Médiane | 0,276239 |
| Moyenne | 0,275974 |
| Maximum | 0,291033 |

Le retrait réduit la moyenne de présence quotidienne d’environ 15,72 à 17,46 secondes chez les salariés concernés. Les 4 405 autres salariés gardent exactement les mêmes observations pour les deux calculs.

## Décision de traitement

La conservation des cinq observations dans le calcul principal est maintenue conformément à D6. Elles satisfont les règles de validité des pointages et leur retrait modifie la moyenne de chacun des salariés concernés de moins de 0,30 minute. Aucun élément des sources ne permet de les qualifier d’erreurs de saisie.

Le seuil de 12 heures est un repère descriptif. Cette comparaison mesure la sensibilité de la variable moyenne. Son effet éventuel sur les prédictions pourra être évalué pendant la modélisation. L’amplitude inclut d’éventuelles pauses et son interprétation conserve les réserves du dictionnaire.
