# Phase 4 · Définir le protocole d’évaluation

**État — sept tâches techniques terminées le 4 décembre 2026.** Les [groupes de profils](groupes-profils.md) sont construits et vérifiés. Le [test est réservé](partition-developpement-test.md) et les contrôles de partition sont conformes. Les [cinq plis de validation](plis-validation.md) sont construits et vérifiés. Les transformations, les deux variantes, les métriques et le budget de 28 configurations sont définis. Les règles sont consignées dans le [protocole d’évaluation](protocole-evaluation.md). La [revue de phase 3](revue-phase-03.md) conclut que la table permet de définir le protocole. La [revue finale](revue-phase-04.md) confirme la reproductibilité et les contrôles de séparation. Le passage à la phase 5 attend la décision du porteur du projet.

## Objectif

Fixer les règles de comparaison avant l’exploration et les essais de modèles. Le protocole doit permettre de mesurer la généralisation sur des groupes de profils distincts et de comparer équitablement les modèles avec et sans horaires.

La référence est la [table livrée](livraison-table-analyse.md), avec 4 410 salariés et 32 champs. La cible sera codée Yes = 1 et No = 0. La précision moyenne (AP) de la classe départ reste la métrique principale prévue au [cadrage](fiche-cadrage.md).

## Tâches successives

| Tâche | Contenu | Livrable et critère de fin |
|---|---|---|
| 1 · Fixer les règles d’évaluation | Consigner l’empreinte de la table, la cible, la date de prédiction, les rôles des champs et les réserves temporelles. Fixer la stratégie de partition et les règles d’accès au test. | Première version de `protocole-evaluation.md` avec décisions explicites et critères de comparaison. |
| 2 · Définir les groupes de profils | Construire une clé déterministe à partir des 20 caractéristiques RH de la clé conservatrice auditée, hors EmployeeID, Attrition, NumCompaniesWorked et TotalWorkingYears. Comparer les résultats à la clé de 22 caractéristiques. Examiner tailles et éventuelles cibles discordantes au sein des groupes sans utiliser la cible pour définir leur identité. | Manifeste local EmployeeID → groupe et rapport agrégé. Retrouver les 1 470 groupes de trois de l’audit ou expliquer tout écart avant partition. Aucun groupe ne sert de prédicteur. |
| 3 · Réserver le jeu de test | Répartir des groupes entiers entre développement et test, avec environ 20 % des salariés en test et une proportion de départs aussi proche que possible de celle de la cohorte. Enregistrer méthode, graine et partitions. | Manifeste local de partition, empreintes et contrôles de disjonction des salariés et des groupes, couverture exhaustive et présence des deux classes. Les effectifs exacts seront rapportés après exécution. |
| 4 · Organiser la validation croisée | Sur le développement uniquement, créer cinq plis de validation avec groupes disjoints et équilibre des classes aussi proche que possible. Réutiliser les mêmes plis pour chaque modèle et chaque variante de variables. | Manifeste local des plis et tableau des effectifs, groupes et classes par pli. Chaque salarié du développement apparaît exactement une fois en validation. Aucun salarié du test n’apparaît dans les plis. |
| 5 · Définir les transformations et les variantes | Décrire imputation, encodage et mise à l’échelle selon les variables et modèles. Définir le pipeline à ajuster dans chaque sous-ensemble d’entraînement. Fixer les jeux de variables sans horaires et avec AmplitudeMoyenneHeures. | Tableau des transformations, rôles et variantes dans le protocole. EmployeeID, cible, groupe, constantes et contrôles de couverture sont exclus des prédicteurs. Age, Gender et MaritalStatus restent réservés à l’audit et à un arbitrage ultérieur documenté. |
| 6 · Fixer les mesures et la sélection | Définir AP, référence à score constant, précision, rappel, F1, matrice de confusion et volume d’alertes. Fixer le budget d’essais et la façon de comparer les scores de validation et leur dispersion. Prévoir le choix du seuil en phase 7 sur les prédictions de validation. | Grille de comparaison et règle de sélection écrites avant entraînement. Le coût métier inconnu reste explicite. Modèle et seuil sont figés avant l’unique évaluation finale du test. |
| 7 · Contrôler et livrer le protocole | Réexécuter la construction des groupes et partitions. Vérifier la stabilité des manifestes, toutes les disjonctions, les rôles de variables et la correspondance avec le cadrage. Consigner les limites et la décision de fin de phase. | Protocole complet, commande reproductible, contrôles et journal à jour. La phase 5 utilisera uniquement le développement pour l’exploration. |

## Choix retenus pour cette phase

La répartition visée est de 80 % pour le développement et 20 % pour le test, avec cinq plis groupés sur le développement. La graine retenue est 42. Ces choix méthodologiques ont été appliqués et vérifiés. Les manifestes et les méthodes déterministes sont documentés dans les rapports des tâches 2 à 4.

La clé conservatrice réunit 1 470 groupes de trois dans l’audit. Elle évite que les différences de disponibilité de deux variables RH séparent des profils autrement identiques. Elle peut aussi réunir des salariés distincts partageant les mêmes caractéristiques. La comparaison à la clé de 22 variables est documentée dans le rapport de regroupement. Toute analyse de sensibilité prédictive à ce choix se fera sur le développement, avec le test principal conservé.

L’imputation et les éventuels indicateurs de non-réponse, l’encodage des catégories, la standardisation et toute sélection de variables seront appris dans les plis d’entraînement. Les transformations déterministes de la phase 3 restent la base commune. Le codage des modalités ordinales sera explicite, notamment pour BusinessTravel.

Le test sera utilisé à sa création pour les contrôles structurels et les effectifs de classes nécessaires à la stratification. Ensuite, les analyses exploratoires, choix de variables, hyperparamètres et seuils utiliseront le développement. L’évaluation finale est prévue en phase 7. La validation croisée fournit des observations dépendantes entre plis, ce qui doit être pris en compte dans l’interprétation de leur dispersion.

Le protocole représente une séparation interne d’une cohorte synthétique. La chronologie du sujet est conservée, et la validation sur une cohorte future réelle reste hors des données disponibles.

## Passage à la phase 5

Présenter le protocole et les contrôles au porteur du projet. Le jeu de développement doit être identifié et les partitions reproductibles avant de commencer l’exploration. Les échanges d’équipe et arbitrages éthiques réellement tenus seront consignés dans le journal.
