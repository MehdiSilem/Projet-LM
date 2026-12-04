# Inventaire des sources · Phase 2, tâche 1

Inventaire établi le 4 décembre 2026 à partir des quatre fichiers joints par le porteur du projet et disponibles dans son dossier Téléchargements. Ils sont présentés comme les pièces jointes du sujet CESI « IA for HumanForYou ». Le sujet décrit des données générées issues du cas Kaggle HR Analytics Case Study.

## Versions locales de référence

Les quatre fichiers ont été copiés dans `data/raw/` à la racine du projet. Les empreintes des copies concordent avec celles des fichiers reçus. Le dossier est exclu du suivi Git par le fichier `.gitignore`.

| Fichier dans data/raw | Taille exacte en octets | SHA-256 |
|---|---:|---|
| employee_survey_data.csv | 51 964 | `977dd83c8c96d116d5e330015dd15f01e41659bf6f64ea4beb9e340bad303ccb` |
| general_data.csv | 549 994 | `24cda1ad8364b860744bc87674bcd052fe3349a21aa2926a7232792f6688ea6e` |
| in_out_time.zip | 9 393 990 | `0b43d8aa964b75a24794e51ef47dd6ba3eba443b11f1ae930471adb5287a76da` |
| manager_survey_data.csv | 43 038 | `bcc7f475987560a3a2a756fc6460ee7e1f933467f74819267baf40bf44d5be38` |

## Contenu et intégrité de l’archive

La lecture complète de l’archive avec `zipfile.ZipFile.testzip()` a réussi. Le contrôle CRC des deux membres est valide.

| Membre | Taille décompressée en octets | SHA-256 du contenu |
|---|---:|---|
| in_time.csv | 23 287 270 | `d14c8b33188a42aabb0355469df0a23b081a7043e7d4cec8b2d7d2157648c9d8` |
| out_time.csv | 23 287 270 | `7170702fa1583f93b476d975f3c22de0c87e79a928218eade14b984d0e134948` |

Les cinq tables à auditer sont ainsi identifiées. Les deux tables horaires restent dans leur archive pour la suite.

## Refaire les vérifications

Depuis la racine du dépôt, ces commandes utilisent les outils système et Python standard.

```bash
shasum -a 256 data/raw/employee_survey_data.csv data/raw/general_data.csv data/raw/in_out_time.zip data/raw/manager_survey_data.csv
python3 -m zipfile -t data/raw/in_out_time.zip
```

Les empreintes constituent la référence pour détecter une modification ultérieure des fichiers. La comparaison avec les fichiers reçus établit la fidélité des copies locales. La vérification des structures et du sens des colonnes est prévue dans les tâches suivantes.
