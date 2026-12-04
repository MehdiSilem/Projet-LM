# Revue finale · Phase 6

Revue du 4 décembre 2026. La phase couvre les prétraitements, la référence, les deux familles de modèles et la comparaison de leurs variantes. La décision finale sur le modèle admissible, le choix du seuil et l’évaluation du test appartiennent à la phase 7.

**État — sept tâches terminées.** La revue technique est favorable à la préparation de la phase 7, dont le lancement reste à demander par le porteur du projet.

## Résultats de la revue

Les 140 ajustements de reproduction et les cinq références ont réussi. L’écart maximal entre les probabilités initiales et reproduites est **0**, avec une tolérance de contrôle de 10⁻¹². Les métriques, le classement, les appariements et les candidats sont identiques. Les 28 configurations initiales sont complètes, sans avertissement enregistré.

Le notebook a été exécuté depuis un noyau vide et un dossier temporaire. Ses quatre rapports et deux figures ont été reproduits **à l’identique octet par octet**. Les contrôles des prétraitements, métriques, résultats logistiques, résultats des forêts et comparaisons ont tous réussi lors de cette exécution.

## Livrables contrôlés

| Tâche | Preuve | Résultat |
|---|---|---|
| 1 · Cadre | [Cadre de modélisation](cadre-modelisation.md) | Population, versions et ressources fixées. Contrôles d’exhaustivité renforcés et 13 essais négatifs rejetés. |
| 2 · Prétraitements | [Rapport](pretraitements-modelisation.md) | 20 combinaisons pli/modèle/variante contrôlées, cas limites et absence de modification des paramètres par la validation vérifiés. |
| 3 · Évaluation | [Référence](evaluation-reference.md) | Métriques, couverture hors pli, registre des erreurs et référence constante vérifiés. |
| 4 · Régression | [Résultats logistiques](resultats-logistique.md) | 12 configurations, 60 ajustements initiaux complets et 42 336 probabilités hors pli. |
| 5 · Forêt | [Résultats des forêts](resultats-foret.md) | 16 configurations, 80 ajustements initiaux complets et 56 448 probabilités hors pli. |
| 6 · Comparaison | [Synthèse](comparaison-modeles.md) | 28 configurations, 14 appariements, 70 différences par pli, règles de départage et candidats contrôlés. |
| 7 · Reproduction | [Contrôle des entraînements](../scripts/verifier_phase06.py), [contrôle du notebook](../scripts/verifier_notebook06.py) | Résultats de l’exécution finale consignés ci-dessous. |

## Méthode de revue et budget

Les trois manifestes de phase 4 ont été reconstruits à l’identique. Les quatre empreintes de données de référence sont vérifiées avant les essais. Les groupes des deux clés sont disjoints entre entraînement, validation et test selon leurs partitions. Les analyses de modélisation portent sur les 3 528 salariés du développement et leurs 1 176 groupes.

La revue répète les 28 configurations sur cinq plis dans un dossier temporaire, soit **140 ajustements supplémentaires de vérification**. Ils s’ajoutent aux **140 ajustements initiaux**, sans nouvelle configuration de recherche. Les cinq évaluations de référence sont également reproduites. Les exécutions du notebook reproduisent la référence et les contrôles de prétraitement, mais ne réentraînent pas les classifieurs.

La tolérance annoncée pour les probabilités et métriques est de 10⁻¹² en valeur absolue, sans tolérance relative. Les effectifs, configurations, colonnes, diagnostics, avertissements, itérations ou arbres sont aussi comparés. Les durées et identifiants d’exécution sont exclus de l’exigence d’identité. Le classement, les 14 paires et les quatre meilleurs réglages par famille/variante doivent rester identiques.

Le relevé local data/modelisation/verification_phase06.json conserve l’inventaire des registres, les empreintes des scripts, les identifiants des exécutions reproduites et les résultats comparés. Les dossiers temporaires de reproduction sont supprimés après contrôle. Les registres initiaux et leurs prédictions restent conservés.

Le notebook est exécuté dans un nouveau noyau depuis le sous-répertoire notebooks d’une copie temporaire. Ses sorties sont effacées et les quatre rapports et deux figures de résultats sont retirés de la copie avant exécution. Le contrôle compare leur reconstruction avec la livraison et sauvegarde le notebook exécuté. Il conserve son bilan dans data/modelisation/verification_notebook06.json.

## Lecture métier et réserves

Les meilleurs candidats techniques sont les forêts de profondeur 5, feuille minimale 1 et poids uniformes : AP moyenne de 0,364229 sans horaires et 0,425378 avec horaires. L’apport des horaires est positif en moyenne dans les 14 comparaisons appariées, mais quatre différences par pli sont négatives. Ces observations ne démontrent ni significativité statistique ni effet causal.

**Le seuil 0,5 ne fournit pas encore une détection exploitable des départs pour ces candidats.** Sur les prédictions hors pli, la forêt sans horaires émet zéro alerte et manque les 570 départs. La forêt avec horaires émet trois alertes correctes et manque 567 départs. L’AP évalue le classement des risques indépendamment de ce seuil. La phase 7 devra appliquer la règle de choix du seuil sur le développement, puis figer le pipeline avant toute évaluation finale.

Le candidat sans horaires reste la référence pour la décision finale. Le passage au candidat avec horaires requiert l’arbitrage éthique prévu au protocole. Aucun accord n’est déduit du gain de performance. Les coûts RH et la capacité d’intervention restent inconnus.

Les scores de validation ont servi à comparer les configurations sur un développement déjà exploré. Ils peuvent être optimistes après sélection. La cohorte synthétique, les profils répétés et les incertitudes du dictionnaire limitent leur portée. L’écart-type des plis est descriptif. L’évaluation du test réservé et une validation sur une cohorte future restent distinctes de cette revue.

L’exécution est reproduite sur la même machine et avec les mêmes bibliothèques. Elle ne démontre pas une installation portable sur une autre machine. Les dépendances directes sont fixées, les dépendances transitives ne sont pas toutes verrouillées. Les livrables sont encore majoritairement non suivis dans Git : la traçabilité documentaire locale ne vaut pas publication ou sauvegarde distante.

Une correction mineure de la revue transmet désormais explicitement la racine temporaire au relevé d’environnement du moteur. Elle assure que le cadre enregistré décrit bien les références utilisées par cette exécution. Le protocole, les grilles et les transformations restent identiques.

## Reproduire les vérifications

```sh
.venv/bin/python -m pip check
.venv/bin/python scripts/verifier_structure_exploration.py
.venv/bin/python scripts/verifier_protocole.py
.venv/bin/python scripts/verifier_phase06.py
.venv/bin/python scripts/verifier_notebook06.py
```

La reproduction des modèles ajoute du temps de calcul. Le notebook seul vérifie et restitue les essais existants. Les données individuelles et bilans locaux restent dans data, exclu de Git.

## Analyse critique complémentaire du 4 décembre 2026

Analyse réalisée à la demande du porteur du projet après livraison. Les vérifications des résultats logistiques, des forêts et de la comparaison ont été relancées avec succès, sans réentraînement. Les 98 784 probabilités hors pli des 28 configurations sont cohérentes avec les métriques publiées. Le notebook enregistré comprend neuf cellules de code, sans sortie d’erreur. La preuve de reproduction des 140 ajustements reste celle de la tâche 7, sans nouvelle répétition pendant cette analyse.

### Conformité et points solides

Les sept tâches prévues sont couvertes. La grille de 28 configurations et les cinq plis ont été conservés. Les ajustements des imputations, vocabulaires et échelles sont réalisés dans les entraînements de chaque pli. Les variables réservées sont exclues par sélection explicite. Les classes, groupes, probabilités et prédictions hors pli sont contrôlés. Les deux familles dépassent la référence à score constant selon l’AP moyenne.

Les poids uniformes et équilibrés ont été comparés selon le budget prévu. Les forêts restent à 300 arbres et à graine fixée. Les 60 ajustements logistiques et les 80 ajustements de forêt sont complets sans avertissement enregistré. Le coût initial cumulé est de 14,342 secondes pour les pipelines logistiques et 67,031 secondes pour les forêts sur cette machine. Les budgets par famille sont différents, mais chaque famille reçoit la même grille dans les deux variantes horaires.

L’usage d’une référence, la distinction entre AP moyenne et AP hors pli, l’enregistrement des paramètres, les contrôles indépendants des métriques et la reproduction complète rendent les conclusions vérifiables. La reproductibilité démontre la stabilité de l’exécution dans cet environnement, sans prouver à elle seule une généralisation future.

### Interprétation des résultats

| Candidat forêt | AP moyenne | Écart-type descriptif | Minimum–maximum des plis | Départs détectés à 0,5 |
|---|---:|---:|---|---:|
| Sans horaires | 0,364229 | 0,067822 | 0,303862–0,491845 | 0/570 |
| Avec horaires | 0,425378 | 0,078516 | 0,335863–0,565575 | 3/570 |

Le gain moyen entre ces deux candidats est de 0,061149 d’AP. Leurs hyperparamètres sont identiques, ce qui facilite la comparaison. L’apport des horaires est positif en moyenne pour les 14 paires, mais quatre différences individuelles par pli sont négatives. Ces observations soutiennent une amélioration sur cette validation, avec une variabilité à conserver dans la restitution.

L’écart entre les deux meilleures forêts avec horaires est seulement de 0,000818 d’AP moyenne. Le protocole permet de les départager techniquement, mais cet écart ne prouve pas une supériorité statistiquement établie. La dispersion des plis n’est pas un intervalle de confiance et ne suffit pas à conclure à leur équivalence.

L’AP de 0,425378 ne représente pas un taux de bonnes prédictions de 42,54 %. Elle résume la qualité du classement des scores pour les départs. Le rappel très faible à 0,5 confirme la nécessité de choisir le seuil sur le développement selon la règle déjà fixée. Aucun seuil alternatif n’a été recherché pendant cette analyse.

### Limites et améliorations à prévoir

- **Décision métier** : l’arbitrage sur les horaires et le choix du seuil restent ouverts. La valeur de F1 choisie ultérieurement sur les mêmes prédictions hors pli sera une performance de réglage, à distinguer du résultat final sur le test. Les coûts RH et la capacité d’intervention restent inconnus.
- **Robustesse scientifique** : cohorte synthétique, profils répétés, développement déjà exploré et choix parmi plusieurs configurations limitent la portée des scores. L’audit détaillé des biais et l’explication des facteurs ne sont pas livrés par cette comparaison de performance et restent à traiter dans les suites du projet.
- **Reprise après interruption** : les scripts de séries écrivent un index au fil des configurations. Une série interrompue laisse un index partiel et le lancement initial suivant est refusé. Le mode retry recommence actuellement la grille plutôt que les seuls essais manquants. Les séries livrées sont complètes, mais une reprise ciblée serait utile pour des calculs plus longs.
- **Persistance des résultats** : les JSON sont écrits directement, sans remplacement atomique. Une interruption pendant l’écriture pourrait laisser un fichier incomplet. Les fichiers actuels sont lisibles et contrôlés. Sécuriser ces écritures avant d’étendre le workflow serait une amélioration de fiabilité.
- **Clarté des métadonnées** : l’environnement des essais contient le cadre initial, dont completed_fits=0. Cette valeur décrit le cadre de tâche 1, pas le compteur réel des essais. Le nombre réel est établi par les registres et la revue. Renommer ou retirer cet indicateur dans les futurs enregistrements éviterait une lecture ambiguë.
- **Livraison** : la portabilité vers une autre machine reste à démontrer. Les fichiers demeurent majoritairement non suivis dans Git. Avant publication, les données individuelles doivent conserver leur exclusion et l’identité auteur souhaitée doit être respectée.

### Avis de passage

Avis favorable à la planification de la phase 7. Aucune incohérence numérique bloquante n’a été identifiée dans les résultats livrés. La phase 6 remplit son objectif de comparaison reproductible. Elle ne constitue pas encore une validation métier ou une évaluation finale. La prochaine phase devra figer le candidat admissible et son seuil sur le développement avant l’utilisation du test réservé.
