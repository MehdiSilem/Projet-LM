"""Prépare les références de modélisation sans ajuster de modèle."""
import json
import platform
from importlib.metadata import version
from collections import Counter
from cadre_exploration import ROOT, load_development

SEED = 42
N_JOBS = 1
THREAD_LIMIT = 1
PACKAGES = ['numpy','scipy','scikit-learn','joblib','threadpoolctl','matplotlib','nbformat','nbclient','ipykernel']
NUMERIC = ['DistanceFromHome','MonthlyIncome','NumCompaniesWorked','PercentSalaryHike','TotalWorkingYears','TrainingTimesLastYear','YearsAtCompany','YearsSinceLastPromotion','YearsWithCurrManager']
CATEGORICAL = ['Department','EducationField','JobRole','BusinessTravel','Education','JobLevel','StockOptionLevel','JobInvolvement','PerformanceRating','EnvironmentSatisfaction','JobSatisfaction','WorkLifeBalance']


def prepare(root=ROOT):
    rows,groups,folds,schema,checks = load_development(root)
    candidates = NUMERIC+CATEGORICAL
    if len(candidates)!=21 or set(candidates)!=set(schema['candidate_predictors']):
        raise ValueError('Champs candidats discordants')
    if schema['optional_time_predictors']!=['AmplitudeMoyenneHeures']:
        raise ValueError('Variante horaire discordante')
    summaries=[]
    for fold in range(1,6):
        train=[r for r in rows if folds[r['EmployeeID']]!=fold]
        valid=[r for r in rows if folds[r['EmployeeID']]==fold]
        tg={groups[r['EmployeeID']] for r in train}
        vg={groups[r['EmployeeID']] for r in valid}
        if tg & vg or len(valid)!=(708 if fold==1 else 705):
            raise ValueError('Séparation ou effectif de pli incorrect')
        counts=Counter(r['Attrition'] for r in valid)
        if counts['Yes']!=114 or set(counts)!={'Yes','No'}:
            raise ValueError('Classes de validation incorrectes')
        summaries.append(dict(fold=fold,training_employees=len(train),validation_employees=len(valid),training_groups=len(tg),validation_groups=len(vg),validation_departures=counts['Yes']))
    return dict(checks=checks,python=platform.python_version(),versions={p:version(p) for p in PACKAGES},
                seed=SEED,n_jobs=N_JOBS,native_thread_limit=THREAD_LIMIT,
                variants={'sans_horaires':candidates,'avec_horaires':candidates+['AmplitudeMoyenneHeures']},
                folds=summaries,budget={'configurations':28,'initial_fits':140,'baseline_evaluations':5},
                completed_fits=0,
                logistic_api={'solver':'lbfgs','l1_ratio':0.0,'tol':0.0001,'max_iter':2000,'fit_intercept':True})


def main():
    result=prepare()
    dest=ROOT/'data/modelisation'
    dest.mkdir(parents=True,exist_ok=True)
    (dest/'cadre_modelisation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__=='__main__':
    main()
