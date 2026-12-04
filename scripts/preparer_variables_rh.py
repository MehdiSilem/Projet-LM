"""Convertit la table RH et enquêtes en enregistrements typés avec valeurs nulles."""
import argparse
import csv
import hashlib
import io
import json
import os
import sys
import tempfile
from decimal import Decimal
from pathlib import Path

from assembler_rh_enquetes import ROOT, SOURCES, check_population, load_source

TEXT_COLUMNS = {
    'Attrition', 'BusinessTravel', 'Department', 'EducationField',
    'Gender', 'JobRole', 'MaritalStatus', 'Over18',
}
EXPECTED_MISSING = {
    'NumCompaniesWorked': 19, 'TotalWorkingYears': 9,
    'EnvironmentSatisfaction': 25, 'JobSatisfaction': 20, 'WorkLifeBalance': 38,
}
CONSTANTS = {'EmployeeCount': 1, 'Over18': 'Y', 'StandardHours': 8}
PERSONAL = ['Age', 'Gender', 'MaritalStatus']
ORDINAL = ['BusinessTravel', 'Education', 'JobLevel', 'StockOptionLevel',
           'JobInvolvement', 'PerformanceRating', 'EnvironmentSatisfaction',
           'JobSatisfaction', 'WorkLifeBalance']
INPUT_HASH = '079ab4feef61b6290e73adb05b54208c94d02e397315da5562257e229985da21'


def convert(value, column):
    if value == 'NA':
        return None
    if column in TEXT_COLUMNS:
        return value
    number = Decimal(value)
    if not number.is_finite() or number != number.to_integral_value():
        raise ValueError(f'{column} — entier attendu')
    return int(number)


def prepare(source, raw):
    content = source.read_bytes()
    if hashlib.sha256(content).hexdigest() != INPUT_HASH:
        raise ValueError('Table intermédiaire différente de la sortie vérifiée en tâche 2')
    reader = csv.DictReader(io.StringIO(content.decode('utf-8')))
    columns = reader.fieldnames
    records = [{column: convert(row[column], column) for column in columns} for row in reader]
    _, reference = load_source(raw, 'general_data.csv', SOURCES['general_data.csv'])
    indexed = {row['EmployeeID']: row for row in records}
    if len(indexed) != len(records):
        raise ValueError('Identifiants répétés')
    check_population(indexed, reference)
    missing = {column: sum(row[column] is None for row in records) for column in columns}
    if {column: count for column, count in missing.items() if count} != EXPECTED_MISSING:
        raise ValueError('Effectifs de valeurs manquantes inattendus')
    for column, expected in CONSTANTS.items():
        if any(row[column] != expected for row in records):
            raise ValueError(f'{column} — constante inattendue')
    excluded = set(CONSTANTS) | set(PERSONAL) | {'EmployeeID', 'Attrition'}
    return {
        'schema': {
            'types': {column: 'string' if column in TEXT_COLUMNS else 'integer' for column in columns},
            'nullable': list(EXPECTED_MISSING),
            'ordinal_columns': ORDINAL,
            'key': 'EmployeeID', 'target': 'Attrition',
            'control_constants': CONSTANTS,
            'personal_pending_review': PERSONAL,
            'candidate_predictors': [column for column in columns if column not in excluded],
        },
        'checks': {'rows': len(records), 'columns': len(columns), 'missing': missing,
                   'input_sha256': INPUT_HASH},
        'records': records,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, default=ROOT / 'data/interim/rh_enquetes.csv')
    parser.add_argument('--raw', type=Path, default=ROOT / 'data/raw')
    parser.add_argument('--output', type=Path, default=ROOT / 'data/interim/rh_enquetes_types.json')
    args = parser.parse_args()
    result = prepare(args.input, args.raw)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=args.output.parent, delete=False) as handle:
            temporary = Path(handle.name)
            json.dump(result, handle, ensure_ascii=False, indent=2, allow_nan=False)
            handle.write('\n')
        os.replace(temporary, args.output)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    print(json.dumps(result['checks'], ensure_ascii=False, indent=2))
    print(f'Sortie — {args.output}')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, ArithmeticError, csv.Error, KeyError) as error:
        sys.exit(f'Échec de la préparation — {error}')
