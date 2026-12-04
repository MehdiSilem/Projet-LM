# HumanForYou · Document éthique de restitution

**Actualisation du 5 décembre 2026 :** le porteur du projet a explicitement adopté les sept arbitrages par la réponse « je les retiens ». Voir le [compte rendu](compte-rendu-ethique.md). Cette décision personnelle est confirmée ; une délibération collective n'est pas établie. Les mentions antérieures de propositions en attente décrivent l'état avant cette adoption.

Version du 2026-12-05 — phase 9, tâche 3.

**Statut : contenu consolidé et arbitrages proposés ; exigence de restitution des échanges réels encore incomplète.** À la demande du porteur du projet (« propose toi, tout »), les arguments et décisions ci-dessous sont proposés pour discussion. Ils ne constituent ni un compte rendu de réunion ni des décisions collectives déjà approuvées. Participants et dates de délibération ne sont pas inventés.

## 1. Finalité, périmètre et personnes concernées

L'étude cherche à comprendre les facteurs associés aux départs et à proposer des actions de fidélisation évaluables. Elle utilise des données synthétiques : 4 410 lignes, dont 3 528 pour le développement et 882 pour le test. Aucune intervention sur des salariés réels n'a été menée. Les résultats ne démontrent ni une capacité de généralisation en entreprise ni l'efficacité des actions proposées.

Dans un usage réel, les personnes concernées seraient les salariés, leurs managers, les RH, les équipes recevant une charge transférée, les représentants des salariés et les responsables des données. Leurs intérêts peuvent diverger : faciliter l'organisation et l'accompagnement ne doit pas devenir une surveillance des intentions de départ ou un outil de sanction.

**Position proposée :** privilégier les actions collectives et volontaires sur les conditions de travail. Ne pas déployer le score individuel avec les preuves actuellement disponibles. Cette position est une recommandation pour la suite, distincte du constat vérifiable qu'aucun déploiement n'a eu lieu.

## 2. Sept axes de réflexion et contrôles associés

La structure reprend les sept exigences utilisées dans le [dossier préparatoire](ethique-responsabilite.md). Elle n'est ni une certification ni une auto-évaluation exhaustive d'ALTAI. Les rôles indiqués sont proposés, sans personne réputée les avoir acceptés.

| Axe | Risque concret | État observé dans le projet | Décision proposée et contrôle avant usage réel | Rôle proposé |
|---|---|---|---|---|
| Action et supervision humaines | Assimiler une alerte à une intention certaine, exclure une personne du soutien | 123 alertes test : 57 vrais départs et 66 fausses alertes ; 84 départs manqués | Aucun automatisme de sanction, recrutement, promotion ou rupture. Accès au soutien indépendant du score ; revue humaine documentée et possibilité de contestation avant tout usage individuel | RH et responsables opérationnels |
| Robustesse technique et sécurité | Erreurs, dérive, résultats altérés, confiance excessive dans une partition synthétique | Groupes séparés, contrôles et empreintes ; preuve historique du gel incomplète | Validation prospective indépendante, contrôle des versions et gel enregistré prospectivement. Suspension de l'usage des scores en cas d'incident ; maintien de l'accompagnement habituel | Équipe technique et responsable des données |
| Vie privée et gouvernance | Réutilisation des enquêtes, surveillance par pointages, accès trop large | Données locales, dossier data ignoré par Git, horaires exclus du modèle final | Minimiser les données, définir accès nominatifs, finalité et durée motivée avant collecte. Vérifier les exports et éviter les résultats individuels dans la remise publique | Responsable des données, RH |
| Transparence | Confondre score et probabilité fiable, importance et causalité | AP test 0,428008 ; scores non démontrés calibrés ; diagnostics post-test explicités | Fournir une notice compréhensible précisant sources, erreurs, usages interdits et recours. Tester sa compréhension auprès des personnes concernées avant déploiement | RH avec équipe technique |
| Diversité, non-discrimination et équité | Variables indirectes, disparités d'accès à l'aide | Âge, genre et situation matrimoniale exclus des prédicteurs, mais écarts de détection observés | Audit sur une cohorte adaptée, suivi des conséquences et de l'accès au soutien ; pas de seuil par groupe ajusté sur ce test. Ne pas conclure à l'équité par simple exclusion des variables | RH, analystes, représentants des salariés |
| Bien-être sociétal et environnemental | Pression sur les salariés, report de charge, calculs inutiles | Fiches RH avec risques ; ressources de calcul partiellement comptées | Surveiller charge des collègues et mentors, service rendu et retours des équipes. Réutiliser les résultats ; borner les nouveaux calculs et mesurer leur coût avec un périmètre annoncé si nécessaire | Responsables opérationnels et équipe technique |
| Responsabilité | Décisions non attribuées, absence de recours, histoire reconstruite | Journal et preuves techniques disponibles ; délibérations non fournies | Tenir un registre daté de décisions réelles, attribuer responsables et conditions de réexamen ; exposer la réserve historique sans antidater de preuves | Porteur du projet et responsables désignés |

## 3. Arbitrages proposés à l'équipe

Les options et contre-arguments sont proposés pour nourrir une discussion. Ils ne sont attribués à aucun membre. Le [registre de discussion](registre-ethique.md) permet de consigner ensuite les positions réellement exprimées.

| Sujet | Argument favorable à l'utilisation | Objection ou risque | Proposition motivée |
|---|---|---|---|
| A · Pointages | L'AP moyenne CV de la meilleure forêt augmente de 0,364229 à 0,425378 avec les horaires | L'amplitude inclut les pauses, ne mesure pas directement la charge ; risque de surveillance et gain sans preuve d'utilité terrain | Maintenir le scénario sans horaires. Pour une nouvelle étude, examiner d'abord nécessité, alternative moins intrusive, information et garanties ; le gain de 0,061149 ne suffit pas à autoriser l'usage |
| B · Variables personnelles | Elles permettent de repérer des disparités que la seule métrique globale masque | Risque de stigmatisation et proxies dans d'autres champs ; petits dénominateurs | Garder leur rôle d'audit séparé. Aucun ciblage d'une action selon le genre ou la situation matrimoniale ; ne pas présenter cette séparation comme preuve d'équité |
| C · Alertes individuelles | Elles pourraient orienter un examen humain limité par les ressources RH | Plus de la moitié des 123 alertes sont fausses ; 84/141 départs sont manqués ; scores non calibrés | Ne pas déployer le score actuellement. Tester d'abord les actions collectives sans liste de salariés « à risque ». Une éventuelle expérimentation future nécessiterait validation indépendante, moyens et voies de contestation |
| D · Enquêtes et confidentialité | Elles donnent accès au ressenti sur les conditions de travail | Participation sélective, peur de représailles, détournement des réponses | Participation volontaire, finalité expliquée, absence de conséquence individuelle défavorable, restitution collective. Ne pas assimiler non-réponse à satisfaction ou désengagement |
| E · Actions RH | Environnement, déplacements et accompagnement sont des leviers possibles | Associations non causales, coûts inconnus, transfert de charge | Choisir un pilote faisable avec comparaison préétablie, indicateurs, budget et règles d'arrêt convenus. Ne pas lancer toutes les actions ensemble si cela empêche d'en distinguer les effets |
| F · Transparence des résultats | Une synthèse simple aide à comprendre les performances | Une AP isolée pourrait masquer les erreurs et la réserve de gel | Présenter les matrices, dénominateurs, limites de calibration et données synthétiques. Dire explicitement que la chronologie historique n'est pas prouvée par les fichiers actuels |
| G · Sobriété | Répéter certains calculs apporte une preuve de reproduction | Coût cumulé des contrôles et outils d'assistance non mesuré | Justifier chaque nouvelle exécution, limiter les grilles, conserver les résultats. Ne pas convertir arbitrairement des secondes en kWh ou CO₂ |

## 4. Données, accès et recours : dispositif proposé

Avant toute collecte réelle, établir une fiche précisant finalité, champs nécessaires, source, information des personnes, acteurs habilités, lieu de stockage, destinataires et durée motivée. Le cas situe l'entreprise en Inde ; l'étude ne détermine pas les obligations juridiques d'un déploiement. Un examen du contexte réel par les personnes compétentes reste nécessaire, sans présumer une conformité.

- **Accès :** limiter les données identifiantes aux personnes habilitées selon le besoin, séparer lorsque possible les réponses d'enquête et les identifiants opérationnels ; tracer les accès et exports. Ces mécanismes ne sont pas implémentés par le présent dépôt.
- **Restitution :** publier des agrégats ; examiner les faibles effectifs avant diffusion. Aucun seuil universel d'anonymat n'est déduit du repère descriptif de 30 personnes utilisé dans l'audit.
- **Conservation :** convenir d'une durée liée au suivi et d'une procédure d'effacement avant collecte, avec responsable désigné. Aucune durée légale ou opérationnelle n'est inventée ici.
- **Information et contestation :** expliquer les usages envisagés et exclus, offrir un interlocuteur identifié, permettre de signaler une donnée erronée et d'obtenir un examen humain sans représailles. Coordonnées et délais doivent être définis avant usage réel.
- **Incident :** suspendre la collecte ou l'utilisation concernée, sécuriser les accès, documenter l'incident et ses conséquences, puis faire décider les conditions de reprise par les responsables compétents. La procédure effective reste à mettre en place.

Le fichier `.gitignore` évite des ajouts ordinaires au dépôt ; il n'est pas une barrière d'accès ni du chiffrement. L'audit de publication doit porter sur les fichiers effectivement partagés, les sorties des notebooks et les pièces jointes.

## 5. Disparités et limites à défendre devant le jury

Le rappel est de 45/69 (65,22 %) pour les moins de 30 ans et 9/48 (18,75 %) pour les 30–39 ans. Pour Female et Male, il est respectivement 18/57 (31,58 %) et 39/84 (46,43 %). Ces différences méritent investigation ; elles ne suffisent pas à attribuer un mécanisme causal au genre ou à l'âge.

Chez les 50 ans et plus, les six départs sont manqués ; un effectif total de 87 ne rend pas robuste un taux fondé sur six événements. Les profils répétés réduisent l'indépendance des observations. L'audit est marginal, sans interactions entre groupes et sans verdict de conformité. Voir l'[audit complet](audit-disparites.md).

L'explicabilité mesure l'utilité de variables pour ce modèle sur le test déjà évalué. Elle ne démontre ni les causes des départs ni l'effet d'un changement de politique RH. Les diagnostics ne doivent pas servir à retoucher le modèle puis annoncer les mêmes performances test comme indépendantes.

## 6. Durabilité : bilan disponible et limites

| Périmètre | Élément disponible | Ce que cela ne démontre pas |
|---|---|---|
| Recherche initiale | 28 configurations × 5 plis = 140 ajustements : 60 logistiques et 80 forêts | Un coût total du projet |
| Temps d'ajustement initial | 14,342 + 67,031 = 81,373 secondes cumulées sur cette machine | Une mesure d'énergie ou une durée de bout en bout |
| Reproduction de phase 6 | 140 ajustements supplémentaires | Un coût déjà inclus dans les 140 initiaux |
| Pipeline final | Un ajustement déclaré par le manifeste | Une preuve historique indépendante de son unicité |
| Explicabilité | 660 inférences perturbées, plus référence et contrôles | 660 entraînements ; une consommation énergétique mesurée |
| Restitution | Lecture de registres, vérifications et affichage des figures | Un coût nul : calculs, stockage et assistance restent consommateurs de ressources |

Aucun bilan complet en kWh ou CO₂ n'est disponible. Le coût des outils d'assistance et des infrastructures n'est pas inclus dans les temps d'ajustement. Une future mesure doit annoncer matériel, durée, périmètre et hypothèses, puis séparer mesures et estimations. Les limites de parallélisme et la grille bornée sont des choix de maîtrise des calculs, pas une preuve d'optimalité environnementale.

## 7. Registre, sources et condition de finalisation

Le [compte rendu de préparation](compte-rendu-ethique.md) rassemble les échanges effectivement disponibles et les sept arbitrages soumis à confirmation. Son statut reste distinct d'une délibération collective réalisée.

Actualisation tâche 4 : les références B8 et B9 sont consolidées dans la [bibliographie annotée](bibliographie-annotee.md), avec leur apport et leurs limites. Les [conditions de partage](conditions-partage.md) explicitent les droits non établis. La mention de bibliographie à venir ci-dessous conserve l'état initial de tâche 3.

Le [registre éthique](registre-ethique.md) sépare constats documentés, arbitrages proposés et échanges à recueillir. Le [journal](journal.md) atteste la progression technique locale, sans remplacer une délibération réelle de l'équipe.

Sources de travail déjà référencées dans le [dossier préparatoire](ethique-responsabilite.md) : Commission européenne, ALTAI (17 juillet 2020) et lignes directrices éthiques (8 avril 2019). Leur apport est la structuration des sept axes ; les décisions proposées ici sont une application au cas HumanForYou. La bibliographie consolidée et la vérification des références restent prévues en tâche 4.

**Pour finaliser l'exigence CESI :** consigner les échanges effectivement tenus, leurs participants, leur date, les arguments et désaccords réels, la décision et son responsable. Si aucune discussion n'a lieu, conserver cette absence visible. L'approbation d'un texte proposé ne prouve pas qu'une délibération collective antérieure a eu lieu. Le dossier ne doit pas être présenté comme entièrement conforme sur ce point tant que cette preuve manque.
