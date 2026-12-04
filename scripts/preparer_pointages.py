"""Calcule les trois indicateurs individuels de pointage sur les sources auditées."""
import argparse
import csv
import hashlib
import json
import os
import sys
import tempfile
from collections import Counter
from zipfile import ZipFile
from pathlib import Path

from audit_pointages import load, parse_stamp
from assembler_rh_enquetes import ROOT, SOURCES, load_source

ARCHIVE_HASH = '0b43d8aa964b75a24794e51ef47dd6ba3eba443b11f1ae930471adb5287a76da'


def prepare(folder):
    archive_path = folder / 'in_out_time.zip'
    if hashlib.sha256(archive_path.read_bytes()).hexdigest() != ARCHIVE_HASH:
        raise ValueError('Archive différente de l’inventaire')
    with ZipFile(archive_path) as archive:
        days, entries = load(archive, 'in_time.csv')
        exit_days, exits = load(archive, 'out_time.csv')
    _, reference = load_source(folder, 'general_data.csv', SOURCES['general_data.csv'])
    if entries.keys() != exits.keys() or entries.keys() != reference.keys() or set(days) != set(exit_days):
        raise ValueError('Ensembles de clés ou de dates discordants')
    observed_days = set()
    counters = Counter()
    records = []
    for key in sorted(entries):
        seconds = 0
        valid = 0
        for day in sorted(days):
            first, last = entries[key][day], exits[key][day]
            present_in, present_out = first not in ('NA', ''), last not in ('NA', '')
            if present_in or present_out:
                observed_days.add(day)
            if present_in != present_out:
                counters['isolated'] += 1
            start = parse_stamp(first, day, counters, 'Entrées')
            end = parse_stamp(last, day, counters, 'Sorties')
            if start is None or end is None:
                counters['missing_or_invalid_pairs'] += 1
                continue
            duration = int((end - start).total_seconds())
            if not 0 < duration < 86400:
                counters['invalid_duration'] += 1
                continue
            seconds += duration
            valid += 1
            counters['over_12_hours'] += duration > 43200
        records.append({'EmployeeID': key,
                        'AmplitudeMoyenneHeures': seconds / valid / 3600 if valid else None,
                        'JoursPointes': valid})
    for row in records:
        row['CouverturePointages'] = row['JoursPointes'] / len(observed_days) if observed_days else None
    counts = [row['JoursPointes'] for row in records]
    errors = ['isolated', 'invalid_duration', 'Entrées invalides', 'Sorties invalides',
              'Entrées hors date de colonne', 'Sorties hors date de colonne']
    if any(counters[name] for name in errors):
        raise ValueError(f'Anomalies à examiner — {dict(counters)}')
    if (len(days), len(observed_days), len(records), sum(counts), min(counts), max(counts)) != (261, 249, 4410, 1041930, 225, 248):
        raise ValueError('Effectifs différents de l’audit de référence')
    if counters['over_12_hours'] != 5:
        raise ValueError('Nombre inattendu d’amplitudes supérieures à 12 h')
    return {'checks': {'archive_sha256': ARCHIVE_HASH, 'employees': len(records),
                       'source_dates': len(days), 'observed_dates': len(observed_days),
                       'empty_dates': sorted(set(days) - observed_days),
                       'valid_pairs': sum(counts), 'minimum_days': min(counts),
                       'maximum_days': max(counts), 'counters': dict(counters)},
            'records': records}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, default=ROOT / 'data/raw')
    parser.add_argument('--output', type=Path, default=ROOT / 'data/interim/pointages_agreges.json')
    args = parser.parse_args()
    result = prepare(args.data)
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


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError, csv.Error) as error:
        sys.exit(f'Échec de la préparation des pointages — {error}')
