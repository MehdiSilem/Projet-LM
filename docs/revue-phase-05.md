# Revue finale · Phase 5

Revue réalisée le 4 décembre 2026. Les sept tâches techniques de la phase 5 sont terminées. L’exploration est reproductible et peut servir à la préparation de la phase 6. Le lancement de la modélisation reste à demander par le porteur du projet.

## Livrables et conformité

| Attendu | Livrable | Résultat de la revue |
|---|---|---|
| Cadre et population | [Cadre d’exploration](cadre-exploration.md) | 3 528 salariés, 1 176 groupes, 570 départs, 2 958 maintiens. Aucun identifiant du test dans les analyses. Quatre empreintes de référence contrôlées. |
| Description | [Description du développement](description-developpement.md) | 27 champs, distributions et 85 cellules manquantes vérifiés. |
| Enquêtes | [Enquêtes et départs](enquetes-departs.md) | Cinq variables, niveaux absents et non-réponses explicites. Effectifs, groupes et taux contrôlés. |
| Caractéristiques RH | [Caractéristiques professionnelles](caracteristiques-departs.md) | 19 champs, bornes de classes et quantiles par cible contrôlés. Variables personnelles descriptives. |
| Amplitudes | [Amplitudes de présence](amplitudes-departs.md) | 833 292 paires valides, distributions par cible et enquêtes vérifiées. Couverture et sens des badgeages documentés. |
| Consolidation | [Synthèse hiérarchisée](consolidation-exploration.md) | 55 coefficients de Spearman et 48 cellules de croisements vérifiés, preuves reliées aux questions métier et hypothèses. |
| Reproduction | [Notebook exécuté](../notebooks/05_exploration.ipynb) et [vérificateur](../scripts/verifier_exploration.py) | 22 fichiers identiques octet par octet : cinq JSON locaux, cinq rapports Markdown et douze PNG. |

## Vérification réalisée

Le vérificateur recalcule les effectifs, groupes, taux, distributions, quartiles et corrélations à partir des lignes de développement de la table validée. Il utilise NumPy pour les quantiles et une construction des rangs distincte de celle du générateur des corrélations. Les classes et les croisements sont recomptés sans appeler les fonctions de synthèse des scripts de production. Les contrôles sources de phases antérieures restent nécessaires pour garantir les données en amont.

Une copie temporaire des scripts et des données de référence est créée sans sorties d’exploration préexistantes. Les sorties et compteurs du notebook sont effacés avant une exécution séquentielle dans un nouveau noyau depuis le sous-répertoire notebooks. Toutes les cellules de code aboutissent sans erreur. Les 22 fichiers produits sont comparés aux livrables existants, puis le notebook exécuté est livré dans le projet.

Une copie du manifeste des plis est ensuite altérée. Le chargeur la refuse avec une erreur d’empreinte. Cette vérification ne modifie aucun fichier source ou manifeste du projet. Les analyses de phase 5 restent limitées au développement.

Les figures utilisent les mêmes agrégats contrôlés et sont reproduites à l’identique. Leur inspection lors des tâches de production est complétée par une relecture des figures d’enquêtes et de catégories RH lors de cette revue. Les unités, dénominateurs et effectifs accompagnent les observations. Les conclusions chiffrées de la synthèse ont été rapprochées des tableaux concernés.

## Synthèse pour la suite

Les associations avec déplacements fréquents, faible satisfaction et amplitudes élevées motivent les hypothèses de modélisation. Les croisements montrent que leurs écarts varient selon l’ancienneté. Les mesures d’ancienneté et de durée avec le manager partagent une information importante (Spearman 0,8414). Les constats faibles, non monotones et les catégories absentes restent consignés dans les rapports.

La grille de phase 4, les variantes avec et sans horaires, les partitions et les critères de sélection restent les références de la phase 6. Aucun modèle n’est entraîné dans cette revue. Le test réservé reste destiné à l’évaluation finale.

## Réserves conservées

- Les associations exploratoires sur une cohorte synthétique ne démontrent aucun effet causal. Les groupes de profils réduisent l’indépendance des observations et les petits effectifs limitent l’interprétation. Aucun test de significativité ni intervalle de confiance n’est revendiqué.
- Les plis du développement ont été consultés pendant l’exploration. L’évaluation finale sur le test réservé demeure nécessaire.
- Les ambiguïtés temporelles et sémantiques du dictionnaire, les coûts RH non chiffrés et l’arbitrage éthique sur les horaires restent ouverts.
- L’exécution propre utilise le Python 3.15 et les bibliothèques déjà installées dans .venv, avec un nouveau noyau et un espace de travail temporaire. Elle ne constitue pas un essai d’installation sur une autre machine. `pip check` ne relève aucune incompatibilité. NumPy 2.5.5 est désormais déclaré comme dépendance directe. Les dépendances transitives ne sont pas toutes verrouillées.
- Les documents, scripts et notebooks sont encore majoritairement non suivis dans Git. Cette livraison locale n’est pas un commit ou une publication sur GitHub. Les données individuelles restent exclues par .gitignore.

## Reproduire la revue

Depuis la racine du projet, avec les données et manifestes locaux des phases précédentes disponibles :

```sh
.venv/bin/python -m pip check
.venv/bin/python scripts/verifier_exploration.py
```

La seconde commande contrôle les agrégats, reconstruit les livrables, vérifie leur identité, teste le rejet d’une référence altérée et actualise le notebook exécuté après réussite. Elle affiche les empreintes des fichiers vérifiés. La synthèse métier de référence est [la consolidation de tâche 6](consolidation-exploration.md).

## Analyse critique complémentaire du 4 décembre 2026

À la demande du porteur du projet, relecture du plan, des scripts de production, du vérificateur, du protocole et de la synthèse. Le contrôle numérique des cinq agrégats a été relancé avec succès. Le notebook enregistré contient 19 cellules, dont 12 cellules de code exécutées, sans sortie d’erreur. Cette analyse n’a pas relancé la reconstruction complète déjà réalisée en tâche 7.

### Appréciation du travail réalisé

Les sept tâches répondent au périmètre prévu. Le filtrage du développement, les empreintes des références, les dénominateurs explicites et le maintien des catégories absentes ou manquantes rendent les résultats vérifiables. Les croisements avec l’ancienneté nuancent utilement les associations marginales. Les conclusions distinguent les hypothèses métier, les associations observées et l’apport prédictif encore à mesurer. La grille de phase 4 reste inchangée.

Les principaux signaux exploratoires concernent satisfaction, déplacements, ancienneté et amplitude. La différence entre classes d’amplitude est particulièrement variable avec l’ancienneté. Les mesures d’expérience partagent de l’information. Les faibles écarts et les formes non monotones restent consignés, ce qui évite de ne retenir que les observations les plus spectaculaires.

### Points à améliorer

| Point | Constat et conséquence | Suite recommandée |
|---|---|---|
| Exhaustivité des contrôles | Dans une copie temporaire, les collections correlations et crosses ont été vidées. La fonction check_aggregates accepte cette copie et annonce encore 55 coefficients et 48 cellules. Les fichiers réellement livrés contiennent bien ces éléments. La comparaison complète au notebook reconstruit apporte une protection supplémentaire, mais la fonction de contrôle isolée ne garantit pas l’exhaustivité. | Vérifier explicitement les champs attendus, les 55 paires uniques, les trois croisements et leurs 48 cellules. Établir un inventaire explicite des fichiers au lieu de dépendre uniquement des glob. |
| Conclusions chiffrées écrites dans les scripts | Plusieurs paragraphes interprétatifs contiennent des chiffres littéraux. Leur exactitude actuelle a été relue, mais la reproduction à l’identique ne garantit pas leur mise à jour après changement de données. | Calculer les chiffres affichés depuis les agrégats ou ajouter des assertions sur les observations utilisées dans le texte. |
| Pertinence d’une preuve dans la synthèse | La ligne sur amplitude et insatisfaction cite aussi la corrélation amplitude/ancienneté. Ce coefficient décrit un autre lien et ne répond pas directement à la question sur les enquêtes. Les distributions d’amplitude par niveau d’enquête restent la preuve pertinente disponible. | Séparer le commentaire sur l’ancienneté de la question sur l’insatisfaction lors de la préparation de la restitution. |
| Portabilité | L’exécution propre a été démontrée dans l’environnement installé. L’identité binaire des PNG dépend notamment des versions de bibliothèques et du rendu. | Tester une installation distincte avant remise finale et distinguer égalité numérique et identité des images. |
| Traçabilité Git | Les livrables sont documentés localement, mais majoritairement non suivis dans Git. | Préparer une sauvegarde versionnée avec l’identité auteur souhaitée au moment de la publication. |

Le contrôle négatif ci-dessus porte uniquement sur une copie temporaire supprimée après l’essai. Aucun agrégat livré n’a été modifié.

### Portée scientifique et décision

L’absence d’intervalles de confiance n’empêche pas cette exploration descriptive, mais ne permet pas de qualifier les écarts de statistiquement établis. Une quantification future devra respecter les groupes. Les croisements par ancienneté constituent un ajustement partiel et ne neutralisent pas les autres facteurs de confusion. Les données synthétiques et l’exploration des plis de développement limitent la généralisation des constats.

Avis favorable à la planification de la phase 6 : aucune incohérence numérique bloquante n’a été trouvée dans la livraison actuelle. Le renforcement du vérificateur est recommandé pour sécuriser les évolutions futures. Les performances prédictives, les biais et l’intérêt des horaires restent à évaluer dans les phases prévues. Cette analyse ne vaut ni validation du jury ni lancement de la modélisation.

### Suivi de la réserve d’exhaustivité

Le 4 décembre 2026, la tâche 1 de phase 6 a ajouté un inventaire explicite et des contrôles des champs, niveaux, paires uniques et cellules. Treize essais négatifs sont rejetés et les 22 livrables se reproduisent à l’identique. Voir le [cadre de modélisation](cadre-modelisation.md). Les autres recommandations de cette analyse restent applicables.
