"""Contrôles des cas limites et des vingt prétraitements sur les cinq plis."""
import copy
import json
import pickle
from collections import Counter
import numpy as np
from sklearn.base import clone
from cadre_exploration import ROOT, load_development
from cadre_modelisation import NUMERIC, CATEGORICAL
from pretraitements import RHPreprocessor, make_preprocessing_pipeline


def require(value,message):
    if not value: raise AssertionError(message)


def edge_cases():
    base={f:1 for f in NUMERIC+CATEGORICAL}
    base.update(Department='B',EducationField='Field',JobRole='Role',BusinessTravel='Travel_Rarely',AmplitudeMoyenneHeures=8)
    rows=[dict(base) for _ in range(4)]
    for i,r in enumerate(rows):
        r.update(DistanceFromHome=[1,None,4,None][i],Department=['B','A','B','A'][i],Education=[10,2,10,2][i],MonthlyIncome=None,JobRole=None)
    original=copy.deepcopy(rows)
    p=make_preprocessing_pipeline().fit(rows)
    t=p.named_steps['preprocess']
    require(t.medians_[0]==2.5,'Médiane fractionnaire')
    require(t.modes_[CATEGORICAL.index('Department')]=='A','Égalité lexicographique')
    require(t.modes_[CATEGORICAL.index('Education')]==2,'Égalité numérique')
    require(set(t.empty_fields_)=={'MonthlyIncome','JobRole'},'Colonnes vides signalées')
    require(t.modes_[CATEGORICAL.index('JobRole')]=='MANQUANT','Repli catégoriel')
    require(t.medians_[NUMERIC.index('MonthlyIncome')]==0,'Repli numérique')
    require(t.scaler_.scale_[NUMERIC.index('MonthlyIncome')]==1,'Variance nulle')
    expected=np.array([1,2.5,4,2.5])
    np.testing.assert_allclose(p.transform(rows)[:,0],(expected-expected.mean())/expected.std(ddof=0))
    altered=copy.deepcopy(rows)
    for r in altered: r.update(Department='INCONNU',DistanceFromHome=999999,Age=999,Attrition='Yes',EmployeeID=999)
    before=pickle.dumps(t)
    transformed=p.transform(altered)
    require(pickle.dumps(t)==before,'Transformation modifie les paramètres')
    indices=[i for i,f in enumerate(t.feature_sources_) if f=='Department']
    require(np.all(transformed[:,indices]==0),'Modalité inconnue non nulle')
    require(t.diagnostics(altered)['unknown_counts']['Department']==4,'Décompte inconnus')
    require(pickle.dumps(t)==before,'Diagnostic modifie les paramètres')
    require(rows==original,'Source modifiée')
    contaminated=copy.deepcopy(rows)
    for r in contaminated: r.update(Age=-999,Attrition='Yes',EmployeeID=999,Gender='other',MaritalStatus='other',JoursPointes=0)
    np.testing.assert_array_equal(p.transform(rows),p.transform(contaminated))
    forest=make_preprocessing_pipeline('forest',True).fit(rows)
    np.testing.assert_array_equal(forest.transform(rows)[:,0],expected)
    require(forest.named_steps['preprocess'].scaler_ is None,'Échelle forêt')
    require(not hasattr(clone(p).named_steps['preprocess'],'encoder_'),'Clone conserve état appris')
    for bad in [[],[{}],[dict(rows[0],DistanceFromHome=float('inf'))]]:
        try: p.transform(bad)
        except ValueError: pass
        else: raise AssertionError('Entrée invalide acceptée')
    return 'Cas limites conformes : médiane, modes, colonnes vides, variance nulle, inconnus, exclusions, clonage, immutabilité et entrées invalides.'


def main():
    message=edge_cases()
    rows,groups,folds,_,checks=load_development()
    reports=[]
    for fold in range(1,6):
        train=[r for r in rows if folds[r['EmployeeID']]!=fold]
        valid=[r for r in rows if folds[r['EmployeeID']]==fold]
        require(not {groups[r['EmployeeID']] for r in train}&{groups[r['EmployeeID']] for r in valid},'Groupes partagés')
        for model in ('logistic','forest'):
            for hours in (False,True):
                pipeline=make_preprocessing_pipeline(model,hours).fit(train)
                t=pipeline.named_steps['preprocess']
                a,b=pipeline.transform(train),pipeline.transform(valid)
                require(a.shape[1]==b.shape[1]==len(t.get_feature_names_out()),'Largeur instable')
                require(len(set(t.feature_names_))==len(t.feature_names_),'Noms dupliqués')
                require(set(t.feature_sources_)==set(t.fields_),'Correspondance sources')
                require(len(t.fields_)==(22 if hours else 21),'Variante')
                # Statistiques attendues calculées directement sur l’entraînement.
                imputed=[]
                for j,field in enumerate(t.numeric_):
                    values=[r[field] for r in train if r[field] is not None]
                    median=float(np.quantile(values,.5)) if values else 0.
                    require(t.medians_[j]==median,'Médiane du pli')
                    imputed.append([median if r[field] is None else r[field] for r in train])
                numeric=np.array(imputed).T
                if model=='logistic':
                    np.testing.assert_allclose(t.scaler_.mean_,numeric.mean(axis=0))
                    np.testing.assert_allclose(t.scaler_.var_,numeric.var(axis=0))
                else: np.testing.assert_array_equal(a[:,:len(t.numeric_)],numeric)
                for j,field in enumerate(CATEGORICAL):
                    counts=Counter(r[field] for r in train if r[field] is not None)
                    mode=min(v for v,n in counts.items() if n==max(counts.values()))
                    require(t.modes_[j]==mode,'Mode du pli')
                    expected={t._token(r[field] if r[field] is not None else mode) for r in train}
                    require(set(t.encoder_.categories_[j])==expected,'Vocabulaire hors entraînement')
                require(np.isin(a[:,len(t.numeric_):],[0,1]).all(),'One-hot mis à l’échelle')
                altered=copy.deepcopy(valid)
                for r in altered: r.update(DistanceFromHome=1e9,Department='VALIDATION_UNIQUEMENT')
                snapshot=pickle.dumps(t)
                pipeline.transform(altered)
                require(snapshot==pickle.dumps(t),'Fuite via transformation')
                again=make_preprocessing_pipeline(model,hours).fit(train)
                np.testing.assert_array_equal(again.transform(valid),b)
                reports.append(dict(fold=fold,model=model,with_hours=hours,training_rows=len(train),validation_rows=len(valid),encoded_columns=a.shape[1],feature_names=t.feature_names_,feature_sources=t.feature_sources_,diagnostics=t.diagnostics(valid)))
    result={'checks':checks,'edge_cases':message,'preprocessing_fits':len(reports),'model_fits':0,'runs':reports}
    dest=ROOT/'data/modelisation'
    dest.mkdir(parents=True,exist_ok=True)
    (dest/'verification_pretraitements.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(message)
    print('20 combinaisons pli/modèle/variante vérifiées, avec réajustements de contrôle. Aucun classifieur entraîné.')
    print('Largeurs encodées :',sorted({r['encoded_columns'] for r in reports}))


if __name__=='__main__':
    main()
