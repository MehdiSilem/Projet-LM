# Bibliographie annotée · HumanForYou

Consolidation du 2026-12-05, phase 9, tâche 4. Les sources web B2 à B9 ont été consultées à cette date. Les pages scikit-learn consultées affichent la version 1.9.1, également installée dans le projet ; les liens stable restent évolutifs. Les sources méthodologiques ne constituent pas une preuve des résultats chiffrés du projet, qui proviennent des registres locaux.

## Référentiel pédagogique

**B1 — CESI, « IA for HumanForYou », bloc Intelligence artificielle (Machine Learning), PGE A3 FISE INFO, 2026–2027, rubrique Projet.** Référence transcrite dans la [fiche de cadrage](fiche-cadrage.md) et les pièces reçues décrites dans l'[inventaire](inventaire-sources.md). Apport : besoin métier, temporalité pédagogique, sources, notebook à remettre la veille, oral de 20 minutes, document éthique et bibliographie annotée. Usage : introduction, préparation et checklist de remise. Le portail authentifié n'a pas été revisité en tâche 4 ; la transcription locale reste la preuve disponible. L'origine Kaggle « HR Analytics Case Study » est rapportée par l'inventaire, sans attribution d'auteur, d'URL de jeu ou de licence non vérifiée. Aucune correspondance de fichiers téléchargés ailleurs n'est supposée.

## Sources techniques déjà citées pendant la conception

**B2 — scikit-learn developers, [average_precision_score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.average_precision_score.html), documentation 1.9.1.** Déjà citée dans le [protocole](protocole-evaluation.md). Apport : préciser la métrique AP employée pour comparer les classements, distincte de la précision calculée à un seuil. Usage : notebook final, sections 5 et 7 ; comparaison des modèles. Limite : la définition de la métrique ne détermine ni un seuil RH optimal ni un bénéfice économique.

**B3 — scikit-learn developers, [LogisticRegression](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html), documentation 1.9.1.** Déjà citée dans le protocole. Apport : signification de C, pondération des classes et correspondance de L2 avec l1_ratio=0 dans la version utilisée. Usage : [cadre de modélisation](cadre-modelisation.md), paramètres de la grille, notebook section 5. Limite : les paramètres retenus relèvent du protocole du projet, pas d'une recommandation universelle de cette page.

**B4 — scikit-learn developers, [RandomForestClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html), documentation 1.9.1.** Déjà citée dans le protocole. Apport : interprétation du nombre d'arbres, de la profondeur, des feuilles minimales, des poids et de random_state. Usage : [résultats forêt](resultats-foret.md), notebook sections 5 et 6. Limite : la documentation décrit l'algorithme ; elle ne prouve pas que le réglage choisi est optimal sur une autre cohorte.

## Sources de consolidation consultées pour cette restitution

Ces références étayent les explications actuelles ; leur consultation antérieure aux expériences n'est pas revendiquée.

**B5 — scikit-learn developers, [Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html), documentation 1.9.1.** Apport : expliquer les fuites dues à un prétraitement appris sur les données d'évaluation. Usage : justification de l'apprentissage des transformations dans chaque pli, [rapport des prétraitements](pretraitements-modelisation.md), notebook section 3. Limite : le prétraitement RH est une implémentation du projet ; ses tests constituent la preuve d'application, pas la seule citation de la documentation.

**B6 — scikit-learn developers, [Cross-validation: evaluating estimator performance](https://scikit-learn.org/stable/modules/cross_validation.html), documentation 1.9.1.** Apport : expliquer la séparation entre apprentissage et évaluation et l'intérêt de tenir compte des groupes. Usage : [groupes](groupes-profils.md), [plis](plis-validation.md), notebook section 3. Limite : la clé des profils et l'allocation déterministe du projet sont des choix propres ; le projet ne prétend pas avoir directement utilisé GroupKFold pour sa partition.

**B7 — scikit-learn developers, [Permutation feature importance](https://scikit-learn.org/stable/modules/permutation_importance.html), documentation 1.9.1.** Apport : distinction entre importance interne et permutation, limites dues aux variables corrélées. Usage : [explicabilité](explicabilite-modele.md), notebook section 8. Limite : les permutations par groupes de trois et le bloc expérience sont l'adaptation documentée du projet ; elles ne sont pas présentées comme l'algorithme standard de la page. Ni l'importance ni sa dispersion ne démontrent causalité ou effet d'une intervention.

## Sources éthiques déjà mobilisées en phase 8

**B8 — Commission européenne / groupe d'experts de haut niveau sur l'IA, [Assessment List for Trustworthy Artificial Intelligence (ALTAI) for self-assessment](https://digital-strategy.ec.europa.eu/en/library/assessment-list-trustworthy-artificial-intelligence-altai-self-assessment), 17 juillet 2020.** Apport : organiser l'analyse autour de sept exigences. Usage : [document éthique](ethique-remise.md), grille et registre, notebook section 10. Limite : le projet n'a pas rempli exhaustivement le questionnaire et ne revendique aucune certification ALTAI.

**B9 — Commission européenne / groupe d'experts de haut niveau sur l'IA, [Ethics guidelines for trustworthy AI](https://digital-strategy.ec.europa.eu/en/library/ethics-guidelines-trustworthy-ai), 8 avril 2019.** Apport : articuler robustesse, considérations éthiques et contexte humain. Usage : supervision, transparence, responsabilité et propositions de gouvernance. Limite : ces lignes directrices ne démontrent pas la conformité juridique d'un déploiement en Inde ; les arbitrages du dossier sont des propositions du projet, non des citations de prescriptions sectorielles.

## Références de résultats et attribution

Les chiffres du notebook proviennent des [partitions](partition-developpement-test.md), de la [comparaison](comparaison-modeles.md), de l'[évaluation test](evaluation-test-final.md) et des diagnostics de phase 8. Ces documents internes fournissent les résultats et leurs limites ; ils ne sont pas des publications externes indépendantes.

Les outils principaux et leurs versions sont dans [requirements.txt](../requirements.txt). L'[inventaire des licences](inventaire-licences.json) relève les métadonnées installées et les empreintes des notices. Les [conditions de partage](conditions-partage.md) séparent sources, données, code et figures. Aucun article scientifique supplémentaire n'est ajouté uniquement pour étoffer la bibliographie ; seuls les documents effectivement consultés ici ou déjà cités sont mentionnés, avec leur statut.
