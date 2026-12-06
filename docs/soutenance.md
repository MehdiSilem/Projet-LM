# Soutenance HumanForYou · Déroulé de 20 minutes

Préparé le 2026-12-05, phase 9, tâche 5. Durées cibles, non chronométrées par une répétition réelle. Le notebook est le support principal ; aucun diaporama supplémentaire n'est nécessaire pour ce parcours. Les notes utilisent « nous » pour présenter le travail, sans attribuer de délibération à une équipe. Adapter la personne et la répartition des intervenants à la situation réelle.

## Parcours et repères

Ouvrir le [notebook exécuté](../notebooks/09_restitution.ipynb) avant la présentation. Les numéros ci-dessous correspondent à ses titres de section ; naviguer avec son sommaire. Les temps comprennent parole, navigation et lecture des figures. Les questions du jury sont préparées séparément dans [questions-jury.md](questions-jury.md) ; leur durée n'est pas ajoutée arbitrairement aux 20 minutes.

| Chronomètre | Durée | Passage du notebook | Ce que le jury doit retenir |
|---|---:|---|---|
| 00:00–02:00 | 2 min | §1 Besoin et périmètre | Anticiper et proposer des actions, sans confondre prédiction et efficacité |
| 02:00–05:00 | 3 min | §2 Sources, audit et préparation | Jointures contrôlées, non-réponses conservées, limites des horaires |
| 05:00–08:00 | 3 min | §3 Protocole, tableau des partitions | Groupes séparés, transformations apprises dans chaque pli |
| 08:00–12:00 | 4 min | §4 rapidement, puis §5–6 | Comparaison, tentative d'amélioration, arbitrage sans horaires et seuil |
| 12:00–15:00 | 3 min | §7 Tableau de métriques et matrice | 57 détectés, 84 manqués, 66 fausses alertes ; limites d'usage |
| 15:00–19:00 | 4 min | §8 brièvement, puis §9–10 | Actions évaluables, disparités, supervision et sobriété |
| 19:00–20:00 | 1 min | §12 Conclusion | Résultat, limites et prochaine étape métier |

## 00:00–02:00 · Besoin, question et périmètre

**À dire :**

« Bonjour. Notre projet porte sur HumanForYou, une entreprise pharmaceutique confrontée aux départs de ses salariés. Le problème est concret : lorsqu'une personne quitte une équipe, il faut la remplacer, former son successeur et maintenir l'avancement des projets. L'objectif est donc de comprendre quelles conditions de travail sont associées aux départs et quelles actions de fidélisation seraient pertinentes à expérimenter.

Nous avons formulé deux questions. Premièrement, peut-on classer les salariés selon un risque de départ à partir des informations disponibles ? Deuxièmement, quelles propositions peut-on construire à partir des observations, sans prétendre avoir démontré leurs effets ? Un modèle qui anticipe des départs ne prouve pas qu'une action permettra de les éviter.

Le cas évoque environ quatre mille salariés. Le fichier contient précisément quatre mille quatre cent dix lignes. Les données sont synthétiques : nous évaluons une démarche sur un cas pédagogique, pas un système déjà validé dans une entreprise. Le cadrage situe les informations en 2015 et la cible en 2016.

Je vais vous montrer la préparation, le protocole de comparaison, les résultats et les propositions RH. Les limites seront présentées avec les résultats, notamment une réserve de traçabilité historique sur le gel avant test. »

**À montrer :** question du §1 et mention « données synthétiques ». Ne pas lire toutes les consignes. **Transition :** « Avant de choisir un algorithme, nous avons vérifié ce que les données permettent réellement de mesurer. »

## 02:00–05:00 · Données et préparation

**À dire :**

« Les sources couvrent quatre types d'informations : les données générales RH, une enquête auprès des managers, une enquête auprès des salariés et les pointages d'entrée et de sortie. Nous avons vérifié les identifiants avant de réunir ces sources. Les cinq tables partagent les mêmes quatre mille quatre cent dix identifiants uniques. Les jointures peuvent donc être réalisées un-à-un, sans multiplier artificiellement les lignes.

La cible Attrition indique le départ. Elle est conservée pour l'évaluation mais exclue des entrées du modèle, tout comme l'identifiant salarié. Les colonnes constantes sont écartées des prédicteurs parce qu'elles n'aident pas à différencier les situations.

Les non-réponses ne sont pas remplacées arbitrairement par zéro. Par exemple, une absence de réponse à une enquête ne signifie pas que le salarié est satisfait ou insatisfait. Nous conservons les valeurs manquantes dans la table préparée, puis leur remplacement est appris uniquement sur les données d'entraînement, à l'intérieur de chaque pli. Cela évite de donner indirectement au modèle des informations provenant des données qui servent à l'évaluer.

Les pointages nécessitent une autre précaution : la différence entre une heure d'entrée et une heure de sortie mesure une amplitude de présence, pas nécessairement du travail effectif. Elle peut comprendre des pauses. Une date sans pointage ne prouve pas une absence au travail. Nous avons vérifié les paires et leur cohérence ; cinq amplitudes dépassent douze heures et ont été conservées après examen de sensibilité.

Enfin, des profils RH se répètent. Cette observation a une conséquence importante : quatre mille quatre cent dix lignes ne représentent pas forcément autant de profils indépendants. Nous avons donc adapté le protocole de séparation. »

**À montrer :** tableau des sources, puis le passage sur les non-réponses. Consacrer environ 30 secondes au parcours visuel et aux limites des pointages. **Transition :** « Le principal risque serait d'obtenir de bons résultats parce que le modèle reconnaît des profils déjà vus. »

## 05:00–08:00 · Protocole et prévention des fuites

**À dire :**

« La clé documentée dans le projet forme mille quatre cent soixante-dix groupes de trois profils. Nous séparons ces groupes, plutôt que de répartir chaque ligne indépendamment. Cela réduit le risque de retrouver des profils très proches à la fois dans l'entraînement et dans le test. Ces groupes sont techniques : ce ne sont pas des équipes opérationnelles de l'entreprise.

Le tableau montre trois mille cinq cent vingt-huit salariés pour le développement et huit cent quatre-vingt-deux pour le test, soit vingt pour cent des groupes dans le test. La répartition tient compte de la cible. Dans le développement, nous utilisons cinq plis pour comparer les configurations sur les mêmes données.

À chaque pli, les transformations sont apprises sur la partie entraînement. Cela concerne notamment l'imputation, le vocabulaire des catégories et la mise à l'échelle pour la régression logistique. La partie validation sert ensuite à mesurer le résultat sans recalculer ces paramètres sur elle. Les groupes d'entraînement et de validation sont disjoints.

L'exploration métier est menée sur le développement. Le test doit rester distinct du réglage. Le projet déclare avoir choisi le modèle et le seuil avant cette évaluation. Toutefois, nous n'avons pas de preuve historique immuable suffisante pour démontrer indépendamment cet ordre. C'est une limite de traçabilité que nous conservons explicitement. Les contrôles actuels prouvent la cohérence des fichiers et des calculs ; ils ne recréent pas la chronologie passée.

Cette distinction est essentielle : décrire un protocole correct et disposer de toutes les preuves historiques de son exécution ne sont pas exactement la même chose. »

**À montrer :** tableau des partitions, puis réserve historique du §6 si nécessaire. Prévoir une pause pour lire effectifs et groupes. **Transition :** « Sur ce cadre commun, nous avons comparé une référence simple et deux familles de modèles. »

## 08:00–12:00 · Exploration, modèles et amélioration

**À dire :**

« L'exploration suggère plusieurs pistes. Chez les salariés ayant au plus trois ans d'ancienneté, les départs sont plus fréquents parmi ceux qui se déplacent souvent. La satisfaction du poste et de l'environnement est également associée aux départs. Ces observations orientent nos hypothèses, mais elles ne prouvent pas qu'un changement de politique provoquerait une baisse des départs. Le métier ou d'autres facteurs peuvent intervenir.

Nous comparons ensuite une référence à score constant, une régression logistique et une forêt aléatoire. La logistique donne une comparaison relativement simple ; la forêt permet d'étudier des relations non linéaires. Au total, vingt-huit configurations ont été évaluées sur cinq plis, soit cent quarante ajustements initiaux.

La métrique principale est l'AP, ou précision moyenne. Elle évalue le classement des départs sur plusieurs seuils. Elle ne doit pas être confondue avec la précision d'une liste d'alertes à un seuil donné. Pour un score constant, l'AP correspond à la proportion de départs. Cela nous fournit une référence utile, alors qu'une proportion globale de bonnes classifications peut sembler élevée en prédisant toujours le maintien.

Notre tentative d'amélioration consiste à ajouter l'amplitude moyenne de présence. Pour la meilleure forêt, l'AP moyenne de validation passe d'environ 0,364 sans horaires à 0,425 avec horaires. Le gain est d'environ 0,061. La figure montre aussi les différences entre plis ; ce gain ne constitue pas à lui seul une démonstration de bénéfice opérationnel.

Le modèle retenu reste la forêt sans horaires. Le gain prédictif ne suffit pas à autoriser l'utilisation d'une information pouvant servir à surveiller individuellement les salariés. Au moment de la sélection, aucun arbitrage documenté n'autorisait cet usage. L'arbitrage adopté ensuite confirme le choix sans horaires.

La forêt retenue comporte trois cents arbres, avec une profondeur maximale de cinq. Nous devons ensuite convertir ses scores en alertes. Au seuil de 0,5, aucun départ n'est détecté sur les prédictions hors pli. Le seuil retenu, environ 0,217, maximise le F1 sur ces prédictions de développement, avec une règle de départage prévue. Le F1 combine précision et rappel. Ce n'est pas un seuil économique optimal : les coûts des erreurs et les moyens RH disponibles ne sont pas connus. »

**À montrer :** 20 secondes sur les croisements du §4 ; environ 40 secondes sur la comparaison et l'apport des horaires ; 20 secondes sur les deux lignes du tableau des seuils. Ne pas commenter les 28 configurations une par une. **Transition :** « Voyons maintenant ce que ce choix donne sur les résultats test enregistrés. »

## 12:00–15:00 · Résultats et erreurs

**À dire :**

« Le test comprend huit cent quatre-vingt-deux salariés, dont cent quarante et un départs. La forêt obtient une AP d'environ 0,428, contre 0,160 pour la référence constante. Elle apporte donc une information de classement sur cette population.

La matrice permet de traduire ce résultat en conséquences concrètes. Les lignes représentent la situation réelle et les colonnes la prédiction. Nous avons cinquante-sept départs détectés, soixante-six fausses alertes et quatre-vingt-quatre départs manqués. Les six cent soixante-quinze autres salariés sont correctement classés comme maintenus.

Le modèle produit donc cent vingt-trois alertes. Parmi elles, cinquante-sept correspondent à un départ, soit une précision d'environ quarante-six pour cent. Il détecte cinquante-sept des cent quarante et un départs, soit un rappel d'environ quarante pour cent. Le F1 est d'environ 0,432.

Ces chiffres montrent pourquoi nous ne proposons pas de déclencher automatiquement une décision RH. Plus de la moitié des alertes sont fausses, et beaucoup de départs sont manqués. Une personne non signalée peut avoir besoin d'aide ; une personne signalée ne doit pas être considérée comme certaine de partir.

Les scores ne sont pas démontrés calibrés. Un score de 0,30 ne peut donc pas être présenté comme une probabilité individuelle fiable de trente pour cent. Les données synthétiques et la cohorte unique limitent aussi la portée de l'évaluation. Il faudrait une validation indépendante adaptée au terrain avant d'envisager un usage réel. »

**À montrer :** désigner les quatre cases ; laisser le jury lire les dénominateurs. Garder environ 35 secondes pour cette lecture guidée. **Transition :** « La valeur métier du projet repose donc aussi sur des propositions qui peuvent être évaluées sans déployer ce classement individuel. »

## 15:00–19:00 · Actions, éthique et durabilité

**À dire :**

« Pour comprendre le modèle, nous avons étudié les importances et réalisé des permutations par groupes. L'expérience totale et les satisfactions apportent de l'information. Mais une importance ne dit pas ce qui causerait un départ, ni quelle action le préviendrait. Les diagnostics sont post-test et n'ont pas servi à retoucher le modèle.

Nous proposons quatre actions : traiter les irritants de l'environnement, réexaminer l'organisation des déplacements des salariés récents, renforcer l'accompagnement des premières années et clarifier les missions ainsi que les perspectives. Les deux premières sont prioritaires dans les fiches, sous réserve d'un diagnostic local et des moyens disponibles.

Pour rendre notre proposition concrète, nous détaillons un pilote sur les déplacements des salariés récemment arrivés. Des équipes volontaires publieraient leur calendrier quatorze jours à l'avance lorsque les obligations clients le permettent. Nous comparerions leur évolution à celle d'équipes de métier et ancienneté proches dont le démarrage serait différé. Le délai proposé doit être validé avec les équipes et les clients. La satisfaction, le préavis réel, les départs, la charge des collègues et la qualité client seraient suivis. La participation resterait possible sans sélection par un score de risque.

Un pilote comparerait des équipes selon un déploiement défini à l'avance, idéalement avec ordre aléatoire si cela est accepté. Sinon, une comparaison entre équipes proches reste possible, en explicitant les facteurs de confusion. Nous proposons un suivi de mise en œuvre à six mois et des départs jusqu'à douze mois après démarrage. Ce calendrier reste indicatif ; taille, budget et effet minimal utile doivent être définis avant lancement. Une amélioration de satisfaction ne prouve pas à elle seule une amélioration de fidélisation.

L'éthique est intégrée à ces choix. Nous avons examiné les sept axes : supervision humaine, robustesse, vie privée, transparence, équité, bien-être et responsabilité. Le porteur du projet a adopté les sept arbitrages dans un échange écrit avec l'assistant. Cette décision est consignée. Une discussion d'équipe a été signalée le 6 décembre ; trois réponses proposées sont rédigées, et leur adoption collective ainsi que les interventions restent à préciser.

L'audit observe notamment des différences de rappel selon l'âge et le genre, avec des dénominateurs parfois faibles. Exclure ces variables des prédicteurs ne prouve pas l'absence de biais, car d'autres variables peuvent leur être liées. Aucun verdict d'équité générale n'est formulé.

Enfin, nous avons borné les essais et compté les calculs disponibles : cent quarante ajustements initiaux, cent quarante supplémentaires de reproduction et six cent soixante évaluations perturbées pour l'explicabilité. Ces dernières sont des inférences, pas des entraînements. Aucune énergie ni émission carbone n'a été mesurée. Les temps disponibles ne couvrent pas les outils d'assistance ni l'ensemble du projet ; nous ne les transformons donc pas en bilan carbone. »

**À montrer :** bref repère sur la figure d'importance, tableau des quatre actions puis réserves du §10. Ne pas lire les sept axes détaillés. **Transition :** « Notre conclusion est donc une proposition de démarche, avec des résultats et des limites vérifiables. »

## 19:00–20:00 · Conclusion

**À dire :**

« Pour conclure, nous avons construit une chaîne allant de l'audit des sources jusqu'à la comparaison des modèles, l'évaluation des erreurs et la proposition d'actions RH. La forêt sans horaires apporte une information de classement sur le test enregistré, mais ses erreurs ne permettent pas d'en faire un outil de décision automatique.

La suite métier proposée est de discuter les quatre actions, choisir un pilote faisable et mesurer ses effets avec une comparaison adaptée. Nous conservons trois limites essentielles : les données sont synthétiques, les actions n'ont pas été testées sur le terrain et la preuve historique du gel reste incomplète.

Le notebook, les documents et les contrôles rendent les calculs et les choix consultables. La prochaine étape est de valider les conditions réelles d'usage et d'expérimentation, plutôt que de promettre une baisse des départs que nous n'avons pas mesurée. Merci. »

## Conduite de la démonstration et secours

Utiliser les sorties déjà enregistrées ; ne pas relancer un entraînement devant le jury. Le [support HTML autonome](../notebooks/09_restitution-secours.html) contient le texte, les tableaux et les figures intégrées pour la lecture sans noyau Python. Ses liens vers les rapports nécessitent le dossier du projet ; le corps de la démonstration ne dépend pas de leur ouverture. Si la navigation du notebook échoue, ouvrir ce fichier et reprendre le même sommaire.

Avant la séance : vérifier lisibilité à l'écran, désactiver les notifications, fermer les vues contenant des lignes individuelles, garder ouverts le tableau du test et le sommaire. L'HTML est une copie de lecture datée ; le régénérer après modification du notebook. La vérification technique de restitution a été réalisée en tâche 6 sur la même machine. Le porteur a déclaré une répétition de 20 minutes ; la projection dans la salle réelle reste à vérifier.

Si le temps dépasse les repères, raccourcir la lecture des graphiques et les détails de grille ; préserver la matrice d'erreurs, la réserve historique, la distinction causalité/prédiction et la conclusion. Aucun participant ni partage de parole n'est inventé : répartir les séquences lorsque les intervenants sont connus.

## Répétition déclarée en tâche 6

| Date / intervenants | Durée réelle | Passage trop long ou peu clair | Correction retenue |
|---|---|---|---|
| Durée rapportée le 2026-12-05 ; date effective et intervenants non précisés | 20 min, déclarées par le porteur du projet ; non chronométrées par l'agent | Non précisé | Aucun ajustement déduit sans retour détaillé |

Les notes servent de base parlée et de repères de démonstration. La somme du planning vaut 20 minutes ; la durée déclarée en tâche 6 correspond à cette cible. Le [rapport de vérification](verification-restitution.md) distingue cette déclaration du contrôle technique.
