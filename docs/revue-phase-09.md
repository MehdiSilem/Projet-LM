# Revue de remise · Phase 9

**Actualisation du 5 décembre 2026 :** le porteur du projet a explicitement adopté les sept arbitrages par la réponse « je les retiens ». Voir le [compte rendu](compte-rendu-ethique.md). Cette décision personnelle est confirmée ; une délibération collective n'est pas établie. Les mentions antérieures de propositions en attente décrivent l'état avant cette adoption.

Assemblage du 2026-12-05, tâche 7. **Livraison technique préparée avec réserves ; conformité intégrale non déclarée.** Le porteur du projet a indiqué prendre en charge les modalités et l'envoi. Aucun destinataire, échéance précise ou accusé de réception n'est inventé.

| Attendu | Preuve livrée | État |
|---|---|---|
| Notebook de synthèse | [Notebook 09](../notebooks/09_restitution.ipynb), sorties enregistrées, contrôles et figures | Préparé et vérifié localement puis en environnement isolé sur la même machine |
| Document éthique | [Document](ethique-remise.md), [registre](registre-ethique.md) | Contenu consolidé ; échanges réels manquants, exigence partiellement satisfaite |
| Bibliographie annotée | [Neuf références](bibliographie-annotee.md), conditions de partage et inventaire des licences | Livrée ; droits de redistribution des données non établis |
| Soutenance de 20 minutes | [Notes et parcours](soutenance.md), [questions](questions-jury.md), HTML de secours | Préparée ; 20 minutes déclarées par l'utilisateur, pas une observation de l'agent |
| Reproduction de restitution | [Rapport](verification-restitution.md), versions et preuve JSON | Huit sorties identiques ; pas de nouvelle reproduction complète des entraînements |
| Dossier et intégrité | [Guide](../GUIDE_REMISE.md), manifeste par fichier et archive locale | Assemblage contrôlé ; distinct de l'envoi et de la publication |

## Contrôle du partage

Renforcement après analyse : l'inventaire exclut uniquement MANIFESTE.json à la racine. Tout fichier supplémentaire, y compris un manifeste dans un sous-dossier, est contrôlé. La commande `python3 scripts/test_verifier_livraison.py` vérifie cinq cas : dossier conforme, ajout, suppression, modification à taille identique et manifeste imbriqué. Les supports oraux et le rapport notebook décrivent désormais la vérification d'installation déjà réalisée et ses limites.

L'archive est construite par liste autorisée de fichiers : documentation, figures PNG, scripts Python, dépendances, notebook final exécuté, HTML et sources des notebooks historiques. Les sorties et métadonnées des notebooks historiques sont retirées dans la copie partagée. Les données, binaires de modèle, CSV, ZIP sources, .venv, .git, caches et fichiers .DS_Store sont exclus.

Les contrôles recherchent des chemins personnels, des motifs de secrets et des exemples de lignes individuelles dans les sorties finales. Ils examinent les textes et la structure des fichiers ; ils ne constituent pas une garantie universelle d'absence de secret ni une autorisation de réutilisation des données. Les figures proviennent des analyses agrégées du projet.

Le support HTML contient les ressources visuelles, sans dépendance de lecture à un noyau Python. Les documents conservent leurs liens relatifs dans l'archive. Les anciennes mentions de tâches futures dans les rapports historiques sont contextualisées par le présent état de remise.

## État Git et livraison

L'identité locale constatée est Mehdi Silem, avec l'adresse noreply configurée. Aucun commit ni push n'est effectué. Seul README.md était suivi au début de cette tâche ; l'existence des fichiers locaux ne prouve pas leur présence sur GitHub.

Le dossier de sortie `livraison/` et les fichiers système sont ignorés par Git. L'archive est destinée à la lecture et à la revue ; la réexécution exige les entrées locales autorisées. Le manifeste SHA-256 atteste uniquement l'état assemblé, pas l'historique manquant du gel.

## Ce qui reste à faire

1. Consigner les échanges éthiques effectivement tenus pour compléter la tâche 3 ; ne pas transformer les propositions en délibérations fictives.
2. Vérifier la lisibilité et l'équipement dans les conditions réelles de soutenance.
3. Effectuer l'envoi selon les modalités CESI, gérées par le porteur du projet, puis conserver une preuve de dépôt si nécessaire.
4. Avant une éventuelle publication publique, confirmer les conditions de partage et le choix d'une licence du code. Les données restent exclues.

Les tâches 1, 2 et 4 à 7 sont livrées dans leur périmètre. La phase 9 conserve une tâche 3 partielle et ne vaut ni validation du jury ni clôture sans réserve du projet.
