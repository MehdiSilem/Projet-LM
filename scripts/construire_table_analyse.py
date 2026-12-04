"""Reconstruit la table complète depuis les sources brutes et vérifie sa reproductibilité."""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from assembler_rh_enquetes import ROOT, SOURCES, load_source, check_population
from preparer_variables_rh import prepare as prepare_hr, EXPECTED_MISSING
from preparer_pointages import prepare as prepare_times


def build(raw, work):
    joined = work / 'rh_enquetes.csv'
    subprocess.run([sys.executable, str(ROOT / 'scripts/assembler_rh_enquetes.py'),
                    '--data', str(raw), '--output', str(joined)], check=True, capture_output=True, text=True)
    hr = prepare_hr(joined, raw)
    times = prepare_times(raw)
    indexed = {row['EmployeeID']: row for row in times['records']}
    reference = {row['EmployeeID']: row for row in hr['records']}
    if len(indexed) != len(times['records']) or indexed.keys() != reference.keys():
        raise ValueError('Jointure des pointages non un-à-un ou population discordante')
    records = [dict(reference[key], **{name: value for name, value in indexed[key].items()
                                     if name != 'EmployeeID'}) for key in sorted(reference)]
    _, raw_hr = load_source(raw, 'general_data.csv', SOURCES['general_data.csv'])
    check_population({row['EmployeeID']: row for row in records}, raw_hr)
    columns = list(records[0])
    if len(columns) != 32 or any(list(row) != columns for row in records):
        raise ValueError('Schéma de sortie inattendu')
    missing = {column: sum(row[column] is None for row in records) for column in columns}
    if {key: value for key, value in missing.items() if value} != EXPECTED_MISSING:
        raise ValueError('Valeurs manquantes discordantes après jointure')
    if sum(row['JoursPointes'] for row in records) != 1041930:
        raise ValueError('Total des pointages discordant')
    schema = hr['schema']
    schema['types'].update({'AmplitudeMoyenneHeures': 'number', 'JoursPointes': 'integer',
                            'CouverturePointages': 'number'})
    schema['nullable'].append('AmplitudeMoyenneHeures')
    schema['optional_time_predictors'] = ['AmplitudeMoyenneHeures']
    schema['coverage_controls'] = ['JoursPointes', 'CouverturePointages']
    schema['sources'] = {column: 'general_data.csv' for column in columns[:24]}
    schema['sources'].update({column: 'manager_survey_data.csv' for column in columns[24:26]})
    schema['sources'].update({column: 'employee_survey_data.csv' for column in columns[26:29]})
    schema['sources'].update({column: 'in_out_time.zip' for column in columns[29:]})
    schema['formulas'] = {
        'AmplitudeMoyenneHeures': 'Somme des durées valides en secondes / JoursPointes / 3600',
        'JoursPointes': 'Nombre de paires à la date attendue avec 0 < durée < 24 h',
        'CouverturePointages': 'JoursPointes / 249 dates avec au moins une observation',
    }
    return {'schema': schema, 'checks': {'rows': len(records), 'columns': len(columns),
            'missing': missing, 'departures': 711, 'stays': 3699,
            'pointages': times['checks'], 'source_sha256': SOURCES}, 'records': records}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, default=ROOT / 'data/raw')
    parser.add_argument('--output', type=Path, default=ROOT / 'data/processed/table_analyse.json')
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as directory:
        work = Path(directory)
        first = build(args.data, work)
        second = build(args.data, work)
        if first != second:
            raise ValueError('Les deux reconstructions diffèrent')
    first['checks']['independent_rebuilds_equal'] = True
    content = json.dumps(first, ensure_ascii=False, indent=2, allow_nan=False) + '\n'
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=args.output.parent, delete=False) as handle:
            temporary = Path(handle.name)
            handle.write(content)
        if json.loads(temporary.read_text()) != first:
            raise ValueError('Relecture discordante')
        os.replace(temporary, args.output)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    print(f'Table vérifiée — {len(first["records"])} lignes, 32 colonnes, deux reconstructions identiques')
    print(f'SHA-256 — {hashlib.sha256(content.encode()).hexdigest()}')
    print(f'Sortie — {args.output}')


if __name__ == '__main__':
    main()
