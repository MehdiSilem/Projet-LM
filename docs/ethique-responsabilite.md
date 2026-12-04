# Éthique, confidentialité et durabilité · Phase 8, tâche 6

Actualisation après clôture : les sept tâches de phase 8 sont réalisées ; les annonces de tâches futures ci-dessous décrivent la situation lors de la rédaction initiale. Voir la [revue finale](revue-phase-08.md).

Statut : dossier préparatoire pour la restitution CESI. L'étude est réalisée sur une cohorte synthétique ; aucun usage RH opérationnel ni pilote n'est lancé. Ce dossier distingue les réalisations vérifiables des propositions de gouvernance. Il ne constitue pas une certification de conformité.

## Cadre de référence et sources annotées

Le cadre ALTAI est une liste d'auto-évaluation organisée autour de sept exigences d'IA digne de confiance. Il sert ici à structurer les questions et les preuves, pas à attribuer un label au projet.

- Commission européenne / groupe d'experts de haut niveau, [ALTAI, 17 juillet 2020](https://digital-strategy.ec.europa.eu/en/library/assessment-list-trustworthy-artificial-intelligence-altai-self-assessment). Source officielle consultée pour identifier les sept axes de la grille ci-dessous. Apport : organiser l'auto-évaluation et les questions ouvertes. Nous n'avons pas rempli ni revendiqué la validation exhaustive du questionnaire ALTAI.
- Commission européenne / groupe d'experts de haut niveau, [Lignes directrices éthiques, 8 avril 2019](https://digital-strategy.ec.europa.eu/en/library/ethics-guidelines-trustworthy-ai). Apport : relier supervision humaine, robustesse et gouvernance aux choix du projet. Les mesures proposées ci-dessous sont notre application au cas HumanForYou, non une citation de prescriptions sectorielles.

Le cas situe l'entreprise en Inde. L'applicabilité d'un droit national ou européen dépendrait du déploiement réel et doit être examinée par les personnes compétentes ; aucune conclusion juridique n'est tirée de cette grille. Les sources sont à intégrer à la bibliographie annotée de phase 9. Aucun contenu graphique externe n'a été repris dans ce dossier.

## Grille des sept exigences

| Exigence | Risque concret | Éléments réellement disponibles | Mesures proposées et questions ouvertes |
|---|---|---|---|
| Action et supervision humaines | Une alerte interprétée comme intention certaine de partir | [Recommandations](recommandations-rh.md) et [pilotes](pilotes-rh.md) prévoient un accompagnement sans dépendre d'un score ; aucun déploiement | Désigner un responsable humain, prévoir explication et contestation ; aucune sanction ou décision de carrière automatisée. Processus non encore mis en place. |
| Robustesse technique et sécurité | Erreurs, dérive, artefact altéré, généralisation excessive | [Évaluation](evaluation-test-final.md), empreintes, contrôles et réserve de [traçabilité](revue-phase-07.md) | Valider sur une cohorte prospective ; documenter versions, gel immuable et incidents. Repli proposé : suspendre l'usage des scores et maintenir les dispositifs d'accompagnement. |
| Vie privée et gouvernance des données | Surveillance par pointages ou réutilisation d'enquêtes à d'autres fins | Données individuelles locales et dossier data ignoré par Git ; horaires exclus du modèle final | Définir finalité, accès, information, durée de conservation et suppression pour toute collecte réelle. Gitignore n'est ni chiffrement ni contrôle d'accès. |
| Transparence | Confusion entre score, probabilité fiable et causalité | [Explicabilité](explicabilite-modele.md) et limites des scores non calibrés | Expliquer données utilisées, erreurs et limites aux personnes concernées ; faire tester la compréhension. Aucun score n'est présenté comme une certitude individuelle. |
| Diversité, non-discrimination et équité | Accès inégal au soutien, variables indirectement liées aux caractéristiques personnelles | [Audit](audit-disparites.md) par âge, genre et situation matrimoniale, avec dénominateurs et petits effectifs | Examiner les écarts sur des données adaptées, suivre l'accès aux actions ; les variables personnelles exclues du modèle restent des variables d'audit. L'équité n'est pas démontrée. |
| Bien-être sociétal et environnemental | Pression sur les salariés, report de charge, calculs inutiles | Fiches RH avec risques ; budget d'essais et bilan de ressources ci-dessous | Suivre charge des collègues et mentors, service client et ressources ; recueillir les retours des équipes. Mesurer l'énergie seulement avec un protocole explicite. |
| Responsabilité | Décisions non attribuées, absence de recours ou d'historique | Journal local et preuves techniques ; lacune historique du gel explicitée | Attribuer rôles, décisions et suivi des incidents ; consigner les accords réels. Aucun accord client ni débat d'équipe n'est inventé. |

## Confidentialité : état actuel et dispositif proposé

Le projet conserve CSV, pointages, tables individuelles, scores et artefacts dans data, exclu de Git. Les rapports présentent des agrégats. Les identifiants techniques ne constituent pas une preuve d'anonymisation et les faibles effectifs peuvent faciliter une identification dans un contexte réel. Avant publication, vérifier les fichiers effectivement suivis, les sorties des notebooks et les pièces jointes ; l'exclusion d'un dossier ne protège pas contre une copie ailleurs ou un ajout forcé.

Pour un pilote réel, établir une fiche de collecte avant tout recueil : finalité précise, champs nécessaires, source, information des personnes, acteurs habilités, lieu de stockage, destinataires des restitutions, durée et procédure d'effacement. La durée doit être motivée par les besoins du pilote et le contexte applicable, pas choisie arbitrairement ici. Séparer si possible les réponses d'enquête et les identifiants opérationnels ; limiter les exports et tracer les accès. Prévoir un canal de question et de contestation ainsi qu'une procédure d'incident.

Les rôles suivants sont proposés : RH pour la finalité et la décision sur les actions ; responsable opérationnel pour la faisabilité ; responsable des données pour accès, conservation et qualité ; équipe technique pour reproductibilité et limites ; personnes compétentes pour l'examen juridique ; représentants des salariés pour les effets sur le travail. Aucune personne n'est nommée ou réputée avoir accepté ce rôle.

## Arbitrages et registre des décisions

| Sujet | État vérifiable / décision actuelle | Ce qui reste à discuter |
|---|---|---|
| Horaires | Variante étudiée pour comparaison ; modèle final sans horaires selon le protocole, faute d'arbitrage autorisant leur usage | Nécessité, proportionnalité, finalité et garanties avant tout usage réel ; le gain d'AP de 0,061149 n'autorise rien à lui seul |
| Variables personnelles | Âge, genre et situation matrimoniale réservés à l'audit, exclus des prédicteurs | Disparités, données indirectes et conséquences des actions ; aucune conclusion d'absence de biais |
| Seuil | 0,2172581130267488 choisi sur le développement ; résultats test conservés | Coûts et capacité RH inconnus ; toute future adaptation nécessite une évaluation indépendante |
| Actions proposées | Quatre fiches et protocoles de pilote documentés | Validation par les équipes, moyens, objectifs et calendrier réels |
| Traçabilité | Empreintes actuelles contrôlées ; preuve autonome du gel avant test incomplète | Enregistrer prospectivement le gel et les événements lors d'une nouvelle étude, sans antidater les éléments manquants |

Le journal retrace la progression dans ce projet et les choix documentés. Il ne remplace pas un compte rendu de délibération d'équipe. Aucun compte rendu réel réunissant des participants identifiés n'est disponible ici. Pour la remise finale, recueillir les échanges effectivement tenus avec : date, participants, question, arguments, désaccords, décision, responsable et preuve associée. En attendant, ces rubriques restent explicitement à compléter ; ne pas les présenter au jury comme réalisées.

## Bilan de ressources et durabilité

| Périmètre | Preuve / ordre de grandeur disponible | Limite |
|---|---|---|
| Recherche initiale | 28 configurations × 5 plis = 140 ajustements : 60 logistiques et 80 forêts | N'inclut pas les contrôles ni l'exploration |
| Durée initiale des ajustements | 14,342 s logistique + 67,031 s forêt = 81,373 s cumulées selon la [revue phase 6](revue-phase-06.md) | Mesures sur cette machine, pas un temps total du projet ni une mesure énergétique |
| Reproduction de phase 6 | 140 ajustements supplémentaires de vérification | Coût à compter séparément de la recherche |
| Pipeline final | Un ajustement final déclaré dans le manifeste | Compteur déclaratif ; réserve historique conservée |
| Explicabilité | 22 analyses × 30 permutations = 660 évaluations perturbées, plus contrôles et prédiction de référence | Aucun ajustement ; durée totale et consommation non mesurées |
| Audit des disparités | Réutilisation des prédictions enregistrées | Pas de nouvel entraînement |

Les implémentations de recherche limitent le parallélisme et la grille ; le pipeline final est une forêt de 300 arbres de profondeur maximale 5. Ces choix rendent le calcul borné, sans prouver une optimalité environnementale. Les répétitions de vérification ont une utilité de contrôle, mais consomment des ressources : privilégier la restitution des résultats conservés et ne relancer les calculs qu'avec un motif documenté.

Aucune énergie en kWh ni émission en CO₂ n'a été mesurée. Il manque puissance, durée totale, environnement matériel et facteur d'émission : aucune conversion depuis les seules durées d'ajustement n'est revendiquée. Le coût de stockage, des outils d'assistance et de l'ensemble des essais n'est pas couvert par les chiffres ci-dessus. Pour une future mesure, annoncer le périmètre, l'outil et les hypothèses, puis distinguer mesures et estimations.

## État de livraison

Les sept axes sont examinés, avec preuves, limites et propositions attribuées à des rôles. Restent ouverts : délibération réelle de l'équipe, responsabilités acceptées, conditions d'un pilote réel et mesure environnementale éventuelle. La tâche 7 vérifiera la cohérence du dossier avec les autres livrables ; la phase 9 finalisera la présentation, les échanges réels et la bibliographie.
