"""Assemble les trois sources de référence et contrôle chaque jointure."""
import argparse
import csv
import hashlib
import os
import sys
import tempfile
from collections import Counter
from pathlib import Path

from audit_identifiants import read_table

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {
    'general_data.csv': '24cda1ad8364b860744bc87674bcd052fe3349a21aa2926a7232792f6688ea6e',
    'manager_survey_data.csv': 'bcc7f475987560a3a2a756fc6460ee7e1f933467f74819267baf40bf44d5be38',
    'employee_survey_data.csv': '977dd83c8c96d116d5e330015dd15f01e41659bf6f64ea4beb9e340bad303ccb',
}


def load_source(folder, name, expected_hash):
    content = (folder / name).read_bytes()
    if hashlib.sha256(content).hexdigest() != expected_hash:
        raise ValueError(f'{name} — version différente de l’inventaire')
    table = read_table(content.decode('utf-8-sig'), name)
    if table['invalid'] or table['repeated']:
        raise ValueError(f'{name} — identifiants invalides ou répétés')
    records = [dict(zip(table['header'], row)) for row in table['rows']]
    return table['header'], {int(row['EmployeeID']): row for row in records}


def check_population(records, reference):
    if records.keys() != reference.keys() or len(records) != 4410:
        raise ValueError('Population différente de la référence RH')
    if any(row['Attrition'] != reference[key]['Attrition'] for key, row in records.items()):
        raise ValueError('Cible individuelle modifiée')
    if Counter(row['Attrition'] for row in records.values()) != {'Yes': 711, 'No': 3699}:
        raise ValueError('Effectifs de cible inattendus')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, default=ROOT / 'data/raw')
    parser.add_argument('--output', type=Path, default=ROOT / 'data/interim/rh_enquetes.csv')
    args = parser.parse_args()
    header, reference = load_source(args.data, 'general_data.csv', SOURCES['general_data.csv'])
    records = {key: dict(row) for key, row in reference.items()}
    check_population(records, reference)
    for name in ('manager_survey_data.csv', 'employee_survey_data.csv'):
        columns, survey = load_source(args.data, name, SOURCES[name])
        if survey.keys() != reference.keys():
            raise ValueError(f'{name} — identifiants absents ou supplémentaires')
        added = [column for column in columns if column != 'EmployeeID']
        if set(added) & set(header):
            raise ValueError(f'{name} — colonnes en collision')
        for key, row in records.items():
            row.update({column: survey[key][column] for column in added})
        header.extend(added)
        check_population(records, reference)
        print(f'{name} — SHA-256 conforme, jointure un-à-un, 4410 lignes, {len(header)} colonnes, 711 Yes et 3699 No, identifiants et cibles conservés')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', newline='', dir=args.output.parent, delete=False) as handle:
            temporary = Path(handle.name)
            writer = csv.DictWriter(handle, fieldnames=header)
            writer.writeheader()
            writer.writerows(records[key] for key in sorted(records))
        os.replace(temporary, args.output)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    print(f'Table enregistrée dans {args.output}')
    print(f'SHA-256 sortie — {hashlib.sha256(args.output.read_bytes()).hexdigest()}')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, csv.Error, KeyError) as error:
        sys.exit(f'Échec de l’assemblage — {error}')
