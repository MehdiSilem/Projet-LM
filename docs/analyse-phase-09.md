# Analyse critique · Phase 9

Analyse du 2026-12-05, après assemblage. Les fichiers de l'archive sont examinés tels que livrés ; cette analyse ne modifie ni l'archive ni les résultats du modèle.

Actualisation après demande de correction : les deux défauts ci-dessous ont été corrigés. Seul le manifeste racine est exclu de l'inventaire ; cinq tests couvrent un dossier valide, ajout, suppression, modification à taille identique et manifeste imbriqué. Les statuts du rapport notebook et des supports oraux sont actualisés. L'archive est régénérée après corrections ; le diagnostic initial reste conservé pour la traçabilité.

## Avis général

La phase transforme les analyses précédentes en un dossier de restitution structuré : matrice des consignes, notebook unique, document éthique, bibliographie, oral, vérification d'installation et archive. Les tâches 1, 2 et 4 à 7 ont leurs livrables. La tâche 3 reste partielle : les arguments éthiques proposés ne remplacent pas les échanges réels demandés par le cadrage CESI.

La formulation juste est « dossier techniquement préparé, avec réserves ». La phase ne démontre ni une conformité intégrale aux consignes, ni une validation du jury, ni un déploiement opérationnel.

## Évaluation par tâche

| Tâche | Acquis | Limite |
|---|---|---|
| 1 · Couverture | Exigences reliées à des preuves, écarts et chiffres de référence | Référentiel pédagogique local ; pas de nouvelle consultation des éventuelles consignes de jury |
| 2 · Notebook | Douze sections, huit cellules exécutées, figures et résultats agrégés | Restitution et contrôle des registres, pas reconstruction intégrale depuis les sources |
| 3 · Éthique | Sept axes, arguments, objections, propositions et registre honnêtement identifiés | Compte rendu réel toujours absent ; exigence incomplète |
| 4 · Bibliographie | Neuf références annotées, sources historiques distinguées des consultations de consolidation, droits inconnus signalés | Pas de licence de redistribution établie pour les données ; aucune autorisation générale de partage déduite |
| 5 · Oral | Sept séquences de 20 minutes cibles, notes, transitions, vingt réponses et HTML de secours | Durée de 20 minutes déclarée par l'utilisateur, pas observée ; quelques formulations de statut dépassées |
| 6 · Vérification | Installation neuve sur la même machine, sorties identiques et dépendances contrôlées | Données locales copiées, pas test sur un autre système ; export HTML dépend d'un outil hors requirements.txt |
| 7 · Dossier | 160 fichiers et manifeste, données exclues, sorties historiques retirées dans la copie | Contrôle d'inventaire à renforcer ; dossier volumineux mais guidé ; aucun envoi ni push |

## Vérifications réalisées pour cette analyse

- SHA-256 du ZIP concordant avec le fichier d'empreinte fourni ; contrôle CRC réussi et extraction temporaire.
- 160 fichiers de l'archive conformes au manifeste, en taille et empreinte.
- Notebook final relu depuis le dossier extrait : huit cellules exécutées, sorties sans erreur, liens locaux et ancres valides.
- Dossier data absent de la remise ; artefacts finaux de travail identiques aux empreintes relevées en tâche 6.
- Tests de phase 8 relancés : quatorze altérations en mémoire rejetées.
- Essai négatif de l'inventaire dans la copie extraite : un fichier ordinaire ajouté est rejeté ; un fichier extra/MANIFESTE.json est accepté à tort.

Cette analyse ne répète pas l'installation ni les entraînements déjà contrôlés. L'exécution du notebook n'a pas été refaite : ses sorties et sa structure livrées ont été contrôlées. L'inspection n'est pas une projection en conditions réelles de soutenance.

## Points à corriger

### 1. Renforcer le contrôle d'inventaire

Dans `scripts/verifier_livraison.py`, le filtre exclut tout fichier dont le nom est MANIFESTE.json, au lieu d'exclure uniquement le manifeste racine. Un manifeste supplémentaire dans un sous-dossier échappe donc au contrôle d'exhaustivité. Le cas a été confirmé dans une copie temporaire, sans modifier l'archive.

Correction attendue : exclure seulement le chemin racine du manifeste, puis tester ajout, suppression, modification et ajout d'un manifeste imbriqué. Cela ne remet pas en cause les empreintes des 160 fichiers actuels ; cela limite la garantie portant sur l'absence de fichiers supplémentaires.

### 2. Harmoniser les documents utilisés à l'oral

La réponse sur la reproductibilité dans `docs/questions-jury.md` indique encore que la vérification d'installation reste prévue en tâche 6. Elle a été réalisée dans le périmètre documenté. Le rapport `docs/notebook-remise.md` annonce également des tâches désormais réalisées sans actualisation immédiate. Les documents historiques peuvent conserver leur chronologie, mais les supports directement utilisés au jury doivent décrire l'état présent, avec les limites exactes.

Correction attendue : actualiser ces passages et distinguer installation vérifiée sur la même machine, reproduction complète non réalisée et export HTML non couvert par les dépendances de restitution. Régénérer ensuite le dossier et ses empreintes ; ne pas modifier silencieusement le ZIP sans refaire les contrôles.

### 3. Compléter l'exigence éthique réelle

Les propositions sont détaillées et correctement qualifiées. En revanche, la demande de « proposer tout » ne prouve ni la tenue d'une discussion ni l'acceptation collective de ses décisions. Ce manque ne peut pas être corrigé par davantage de texte inventé : il faut consigner les échanges effectivement tenus, ou conserver la réserve devant le jury.

## Limites déjà correctement assumées

La réserve historique du gel reste explicite dans le notebook. Les métriques ne sont pas assimilées à un bénéfice RH, les pilotes ne sont pas annoncés comme réalisés, la consommation énergétique n'est pas inventée et la synthèse distingue les données synthétiques du terrain. Les droits inconnus justifient le maintien des entrées hors archive publique. L'utilisateur garde la responsabilité de l'envoi selon les modalités pédagogiques.

## Conclusion

Le fond de la restitution est cohérent et les preuves techniques actuelles sont vérifiables. Avant de qualifier la remise de finalisée, corriger les deux défauts techniques/documentaires ci-dessus et traiter explicitement l'exigence éthique restante. La projection et la compréhension réelle des intervenants ne peuvent pas être garanties par les tests automatisés.

Ce rapport est postérieur au ZIP examiné : il est enregistré dans le projet de travail, pas ajouté rétroactivement à cette archive. Aucun changement de code fonctionnel, réentraînement, envoi ou publication n'est inclus dans l'analyse.
