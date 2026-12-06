# HumanForYou · Guide du dossier de remise

**Actualisation du 5 décembre 2026 :** le porteur du projet a explicitement adopté les sept arbitrages par la réponse « je les retiens ». Voir le [compte rendu](docs/compte-rendu-ethique.md). Cette décision personnelle est confirmée ; une délibération collective n'est pas établie. Les mentions antérieures de propositions en attente décrivent l'état avant cette adoption.

Actualisation des supports le 6 décembre 2026. **Dossier préparé avec réserves, non envoyé.** Le porteur du projet prend en charge la date, le destinataire et le canal de remise. L'exigence de transmettre le notebook la veille reste à respecter selon les modalités CESI.

## Lire le dossier

1. Ouvrir [notebooks/09_restitution.ipynb](notebooks/09_restitution.ipynb), notebook principal avec sorties agrégées enregistrées. Pour une lecture sans Python, ouvrir [sa copie HTML](notebooks/09_restitution-secours.html).
2. Consulter le [document éthique](docs/ethique-remise.md) et son [registre](docs/registre-ethique.md). Une discussion d’équipe a été signalée le 6 décembre. Trois réponses proposées sont rédigées ; les participants, leurs interventions et l’adoption collective restent à préciser.
3. Lire la [bibliographie annotée](docs/bibliographie-annotee.md) et les [conditions de partage](docs/conditions-partage.md).
4. Utiliser le [déroulé oral](docs/soutenance.md) et les [questions-réponses](docs/questions-jury.md). La durée de 20 minutes a été déclarée par le porteur du projet, pas chronométrée par l'agent.
5. Consulter la [checklist finale](docs/revue-phase-09.md) et la [preuve de vérification](docs/verification-restitution.md).

## Contenu et exclusions

Le dossier contient documentation, figures agrégées, scripts, dépendances et notebooks. Dans l'archive, les notebooks historiques 02 à 08 sont fournis sans sorties, pour éviter de diffuser des chemins locaux ou des sorties anciennes inutiles ; leurs sources sont conservées. Le notebook 09 reste exécuté. Les copies de travail originales ne sont pas nettoyées par l'assemblage.

Le dossier exclut data, l'environnement .venv, .git, les caches, les fichiers système et les archives sources. Les données individuelles, scores et modèles binaires ne sont pas embarqués. Les droits de redistribution des données ne sont pas établis. La lecture du notebook final est possible, mais un clone ou cette archive seuls ne suffisent pas à réexécuter les calculs.

## Réexécuter avec les entrées autorisées

Les personnes disposant légitimement des sources et registres de référence peuvent reconstituer le dossier data selon l'[inventaire](docs/inventaire-sources.md) et les rapports de phases. Les empreintes attendues doivent correspondre ; ne pas remplacer les fichiers par un jeu supposé équivalent trouvé en ligne.

Le [rapport de vérification](docs/verification-restitution.md) décrit la création d'un environnement neuf et les commandes de contrôle. Le notebook final restitue les registres et vérifie leur cohérence ; il ne réentraîne pas les modèles. La reconstruction complète des étapes historiques nécessite un espace distinct et le respect de leur ordre, sans écrasement des références.

## Vérifier l'intégrité de l'archive

Après extraction, `MANIFESTE.json` contient la taille et le SHA-256 de chaque fichier livré, sauf lui-même. Depuis le dossier extrait :

```sh
python3 scripts/verifier_livraison.py
```

Ce contrôle prouve la concordance avec le manifeste livré, pas une signature d'auteur ni la chronologie historique du gel. L'empreinte du ZIP est fournie séparément à côté de l'archive.

## Réserves à conserver dans la présentation

- Chronologie historique du gel avant test non démontrée par une preuve autonome.
- Discussion d’équipe signalée ; participants, interventions et adoption collective des trois réponses encore à préciser.
- Données synthétiques, pilotes non réalisés, absence de bénéfice de fidélisation mesuré.
- Absence de mesure énergétique complète ; installation isolée vérifiée sur la même machine seulement.
- Publication Git et envoi au jury non effectués par cet assemblage. Aucune validation collective des réserves n'est présumée.
