"""Contrat exhaustif des livrables d’exploration."""
from itertools import combinations, product
from decrire_developpement import NUMERIC

AGGREGATES = ['description_developpement', 'enquetes_departs', 'caracteristiques_departs', 'amplitudes_departs', 'consolidation_exploration']
REPORTS = ['description-developpement', 'enquetes-departs', 'caracteristiques-departs', 'amplitudes-departs', 'consolidation-exploration']
FIGURES = ['population-developpement', 'distributions-numeriques', 'distributions-categorielles', 'enquetes-departs', 'rh-departs-categories-1', 'rh-departs-categories-2', 'rh-departs-numeriques-1', 'rh-departs-numeriques-2', 'amplitudes-departs', 'amplitudes-enquetes', 'correlations-developpement', 'croisements-anciennete']
SURVEYS = ['EnvironmentSatisfaction','JobSatisfaction','WorkLifeBalance','JobInvolvement','PerformanceRating']


def exact(actual, expected, label):
    actual, expected = list(actual), list(expected)
    if len(actual) != len(expected) or set(actual) != set(expected):
        raise ValueError(f'Inventaire incomplet, inattendu ou dupliqué — {label}')


def inventory(root):
    paths = [root/'data/exploration'/f'{name}.json' for name in AGGREGATES]
    paths += [root/'docs'/f'{name}.md' for name in REPORTS]
    paths += [root/'docs/figures/phase-05'/f'{name}.png' for name in FIGURES]
    for path in paths:
        if not path.is_file():
            raise ValueError(f'Livrable absent — {path.name}')
    exact((p.stem for p in (root/'data/exploration').glob('*.json')), AGGREGATES, 'fichiers JSON')
    exact((p.stem for p in (root/'docs/figures/phase-05').glob('*.png')), FIGURES, 'figures')
    return paths


def validate(results, rows, schema):
    exact(results, AGGREGATES, 'agrégats')
    fields = schema['candidate_predictors'] + schema['optional_time_predictors'] + schema['personal_pending_review'] + schema['coverage_controls']
    description = results['description_developpement']['fields']
    exact(description, fields, 'description')
    for field, summary in description.items():
        if field not in NUMERIC:
            exact((x['value'] for x in summary['categories']), {r[field] for r in rows if r[field] is not None}, field)
        elif 'median' not in summary:
            raise ValueError(f'Statistiques numériques absentes — {field}')
    surveys = results['enquetes_departs']['fields']
    exact(surveys, SURVEYS, 'enquêtes')
    for field, cells in surveys.items():
        exact((x['level'] for x in cells), [1,2,3,4,None], field)
    rh = results['caracteristiques_departs']['fields']
    exact(rh, [f for f in schema['candidate_predictors'] if f not in SURVEYS]+schema['personal_pending_review'], 'RH')
    for field, summary in rh.items():
        if summary['numeric'] != (field in NUMERIC):
            raise ValueError(f'Type discordant — {field}')
        if summary['numeric']:
            b = summary['boundaries']
            labels = [f'≤ {b[0]:g}'] + [f']{lo:g}, {hi:g}]' for lo,hi in zip(b,b[1:])] + [f'> {b[-1]:g}']
            exact(summary['by_target'], ['No','Yes'], field)
        else:
            labels = [str(v) for v in {r[field] for r in rows if r[field] is not None}]
        exact((x['label'] for x in summary['levels']), labels+['Manquant'], field)
    exact(results['caracteristiques_departs']['figures'], [f+'.png' for f in FIGURES if f.startswith('rh-')], 'figures RH')
    amp = results['amplitudes_departs']
    exact(amp['by_target'], ['No','Yes'], 'cibles amplitude')
    exact(amp['surveys'], SURVEYS[:3], 'amplitude et enquêtes')
    for field,cells in amp['surveys'].items():
        exact((x['level'] for x in cells), [1,2,3,4,None], field)
    b = amp['boundaries']
    labels = [f'≤ {b[0]:.4f}']+[f']{lo:.4f}, {hi:.4f}]' for lo,hi in zip(b,b[1:])]+[f'> {b[-1]:.4f}', 'Manquant']
    exact((x['label'] for x in amp['amplitude_levels']), labels, 'classes amplitude')
    c = results['consolidation_exploration']
    numeric = [f for f in NUMERIC if f not in ('JoursPointes','CouverturePointages')]
    exact(c['numeric_fields'], numeric, 'mesures de corrélation')
    exact((tuple(sorted((x['first'],x['second']))) for x in c['correlations']), (tuple(sorted(p)) for p in combinations(numeric,2)), '55 paires uniques')
    crosses = {'BusinessTravel':['Non-Travel','Travel_Rarely','Travel_Frequently'], 'AmplitudeMoyenneHeures':['Q1','Q2','Q3','Q4'], 'EnvironmentSatisfaction':['1','2','3','4','Manquant']}
    exact(c['crosses'], crosses, 'trois croisements')
    for field,levels in crosses.items():
        cross = c['crosses'][field]
        exact(cross['levels'], levels, field)
        exact(((x['tenure_class'],x['level']) for x in cross['cells']), product(range(1,5),levels), field)
