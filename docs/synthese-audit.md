# Synthèse d’audit · Phase 2, tâche 7

**État — Travaux d’audit réalisés ; traitements proposés en attente de validation.**

## Résultats et conséquences

| Constat vérifié | Conséquence pour la préparation | Preuve |
|---|---|---|
| Quatre fichiers de référence, ZIP intègre et cinq tables lisibles | Reproduire les analyses à partir de ces versions dans data/raw. | [Inventaire](inventaire-sources.md), [structures](audit-structures.md) |
| Les cinq tables partagent 4 410 identifiants uniques ; aucune ligne entière dupliquée | Les sources permettent des jointures un-à-un sans perte attendue de salariés. | [Identifiants](audit-identifiants.md) |
| 1 498 profils sur les 22 caractéristiques RH ; 1 470 groupes de trois sur une clé à 20 caractéristiques | Conserver la notion de profils répétés pour la séparation en phase 4. Les deux variables écartées de la seconde clé sont celles ayant des valeurs manquantes. | [Répétitions](audit-identifiants.md) |
| 28 valeurs RH manquantes et 83 non-réponses aux enquêtes | Préserver le sens de la non-réponse et différer l’apprentissage d’une imputation jusqu’à la séparation des données. | [Qualité RH](audit-qualite-rh.md) |
| Trois constantes et 24 cas Age = 18 avec Over18 = Y | Examiner l’utilité des constantes et clarifier le vocabulaire d’Over18. | [Qualité RH](audit-qualite-rh.md) |
| Cible complète, 711 départs et 3 699 maintiens | Comparer les classements et les erreurs avec les métriques prévues au cadrage. | [Qualité RH](audit-qualite-rh.md) |
| 1 041 930 paires valides sur 1 151 010 couples salarié-date ; aucun pointage isolé ni discordance de date | Calculer les amplitudes sur les paires renseignées et garder leur effectif par salarié. | [Pointages](audit-pointages.md) |
| 109 080 couples sans aucun pointage, dont 52 920 sur 12 dates communes sans observation | Distinguer dates communes et couverture individuelle. Les 56 160 autres couples manquants ont une cause inconnue. | [Pointages](audit-pointages.md), 12 × 4 410 = 52 920 |
| Cinq amplitudes au-delà de 12 h ; maximum de 12,089 h | Examiner ces observations avant de décider d’une exclusion ; elles satisfont les contrôles de format et de cohérence temporelle. | [Pointages](audit-pointages.md) |

## Décisions proposées pour la phase 3

Toutes les lignes ci-dessous sont soumises au porteur du projet. Les paramètres appris pour la modélisation relèvent du protocole de phase 4.

| Repère | Traitement proposé | Contrôle associé |
|---|---|---|
| D1 | Conserver les 4 410 salariés et joindre les enquêtes par EmployeeID ; conserver la cible séparément des prédicteurs. | Vérifier unicité, effectif et nombre de départs avant/après jointure. |
| D2 | Convertir NA en valeur manquante, conserver les indicateurs de disponibilité utiles et les valeurs brutes. Prévoir une imputation ultérieure apprise dans chaque pli d’entraînement. | Conserver les comptes de valeurs manquantes et l’origine de chaque colonne. |
| D3 | Écarter EmployeeCount, Over18 et StandardHours de la liste des prédicteurs. Garder la référence de 8 heures dans la documentation des horaires. | Vérifier leur caractère constant sur la version de référence. |
| D4 | Conserver Age et les variables RH documentées, avec leurs réserves de définition. Conserver les modalités 3 et 4 observées pour PerformanceRating. | Documenter les questions ouvertes ; fixer le rôle des variables personnelles dans le protocole et la réflexion éthique. |
| D5 | Apparier les horaires par salarié et date ; calculer des agrégats sur les paires valides et conserver le nombre de paires. Pour la couverture, documenter 261 dates totales et 249 dates avec au moins une observation. | Rapprocher les 1 041 930 paires et expliquer le dénominateur de chaque indicateur. |
| D6 | Garder les cinq amplitudes dépassant 12 h dans une première version documentée et signaler leur fréquence. Prévoir une analyse de sensibilité si leur influence le justifie. | Relier la règle d’inclusion à l’audit ; expliquer l’impact d’une éventuelle modification. |
| D7 | Garder tous les identifiants malgré la ressemblance des profils ; réserver le choix de la clé de groupes et la création des partitions à la phase 4. | Tracer explicitement les colonnes utilisées pour les groupes et contrôler leur séparation. |

## Questions ouvertes et portée de l’audit

Les données sont générées et couvrent une seule cohorte. Les répétitions ne permettent pas d’établir le nombre de salariés indépendants représentés par le générateur. L’audit de structure et de plausibilité ne démontre ni causalité ni capacité de généralisation à une entreprise réelle.

Le [dictionnaire](dictionnaire-variables.md#clarifications-à-suivre) conserve les demandes de clarification sur promotion/augmentation, formation, employeurs antérieurs, codes d’actions, indicateur d’âge et périodes de référence. Les demandes à l’encadrement restent à effectuer par l’équipe. Le fuseau des pointages et la convention de travail de nuit restent également à confirmer.

L’absence de réponse à l’enquête peut refléter un mécanisme de participation particulier. Une imputation devra être interprétée avec cette incertitude. Les badgeages mesurent une amplitude incluant des pauses et peuvent exposer les salariés à une surveillance individuelle. L’équipe devra discuter du bénéfice attendu, de l’accès aux informations et de leur usage, puis consigner ses décisions réelles dans le journal.

## Reproductibilité et validation de sortie

Le [notebook d’audit](../notebooks/02_audit.ipynb) exécute les quatre scripts de contrôle à partir des sources locales. Le dictionnaire et l’inventaire complètent ses résultats. Il s’exécute dans un noyau Python 3 standard, depuis la racine du dépôt ou le dossier notebooks.

- [x] Sources inventoriées, empreintes et intégrité vérifiées.
- [x] Structures et dictionnaire documentés.
- [x] Identifiants, profils répétés, qualité RH et pointages contrôlés.
- [x] Constats et traitements proposés rassemblés.
- [ ] Décisions D1 à D7 acceptées ou corrigées par le porteur du projet.
- [ ] Arbitrages d’équipe et réponses pédagogiques consignés lorsqu’ils auront eu lieu.

La validation des traitements permettra de préparer la phase 3. Les questions de définition pourront rester explicitement ouvertes avec les hypothèses retenues ; leur état devra accompagner les interprétations futures.
