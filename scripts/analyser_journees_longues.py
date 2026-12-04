"""Mesure localement la sensibilité des moyennes aux amplitudes supérieures à 12 h."""
import argparse
import json
import math
import os
import statistics
import tempfile
from pathlib import Path
from collections import Counter
from zipfile import ZipFile

from audit_pointages import load, parse_stamp
from preparer_pointages import prepare
from assembler_rh_enquetes import ROOT


def analyse(folder):
    baseline = prepare(folder)
    reference = {row['EmployeeID']: row for row in baseline['records']}
    with ZipFile(folder / 'in_out_time.zip') as archive:
        days, entries = load(archive, 'in_time.csv')
        _, exits = load(archive, 'out_time.csv')
    affected = []
    counters = Counter()
    for key in sorted(entries):
        durations = []
        for day in days:
            start = parse_stamp(entries[key][day], day, counters, 'Entrées')
            end = parse_stamp(exits[key][day], day, counters, 'Sorties')
            if start is not None and end is not None:
                seconds = int((end - start).total_seconds())
                if 0 < seconds < 86400:
                    durations.append(seconds)
        short = [seconds for seconds in durations if seconds <= 43200]
        if len(short) == len(durations):
            continue
        full_mean = statistics.mean(durations) / 3600
        reduced_mean = statistics.mean(short) / 3600 if short else None
        if len(durations) != reference[key]['JoursPointes'] or not math.isclose(full_mean, reference[key]['AmplitudeMoyenneHeures'], abs_tol=1e-12):
            raise ValueError('Moyenne ou effectif différent du calcul principal')
        affected.append({'EmployeeID': key, 'valid_days': len(durations),
                         'long_days': len(durations) - len(short),
                         'mean_with_hours': full_mean, 'mean_without_hours': reduced_mean,
                         'difference_minutes': (full_mean - reduced_mean) * 60 if short else None})
    if sum(row['long_days'] for row in affected) != 5:
        raise ValueError('Nombre inattendu de journées longues')
    differences = [row['difference_minutes'] for row in affected]
    if any(value is None for value in differences):
        raise ValueError('Comparaison impossible pour un salarié sans journée restante')
    summary = {'long_days': 5, 'affected_employees': len(affected),
               'minimum_difference_minutes': min(differences),
               'median_difference_minutes': statistics.median(differences),
               'maximum_difference_minutes': max(differences),
               'mean_difference_minutes': statistics.mean(differences)}
    return {'summary': summary, 'records': affected}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, default=ROOT / 'data/raw')
    parser.add_argument('--output', type=Path, default=ROOT / 'data/interim/sensibilite_journees_longues.json')
    args = parser.parse_args()
    result = analyse(args.data)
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
    print(json.dumps(result['summary'], ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
