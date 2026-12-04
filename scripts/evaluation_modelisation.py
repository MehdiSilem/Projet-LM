"""Métriques et évaluation groupée commune, sans sélection de seuil."""
import hashlib
import json
import time
import warnings
from datetime import datetime, timezone
from uuid import uuid4
import numpy as np
from sklearn.metrics import average_precision_score
from sklearn.exceptions import ConvergenceWarning
from threadpoolctl import threadpool_limits, threadpool_info
from cadre_exploration import ROOT, load_development
from cadre_modelisation import prepare, THREAD_LIMIT


def metrics(targets, scores, threshold=.5):
    y=np.asarray(targets)
    p=np.asarray(scores,dtype=float)
    if y.ndim!=1 or p.shape!=y.shape or not len(y) or not np.isin(y,[0,1]).all():
        raise ValueError('Cibles ou dimensions invalides')
    if not np.isfinite(p).all() or np.any((p<0)|(p>1)) or not np.isfinite(threshold):
        raise ValueError('Scores ou seuil invalides')
    predicted=p>=threshold
    tp=int(np.sum((y==1)&predicted)); fp=int(np.sum((y==0)&predicted))
    fn=int(np.sum((y==1)&~predicted)); tn=int(np.sum((y==0)&~predicted))
    zeros=[]
    def divide(a,b,name):
        if b==0:
            zeros.append(name)
            return 0.
        return a/b
    precision=divide(tp,tp+fp,'precision'); recall=divide(tp,tp+fn,'recall')
    f1=divide(2*tp,2*tp+fp+fn,'f1')
    return dict(ap=float(average_precision_score(y,p)) if np.any(y==1) else 0.,
                precision=precision,recall=recall,f1=f1,confusion_matrix=[[tn,fp],[fn,tp]],
                alerts=tp+fp,alert_rate=(tp+fp)/len(y),employees=len(y),departures=int(y.sum()),
                threshold=threshold,zero_divisions=zeros)


def split_folds(rows, groups, folds):
    ids=[r['EmployeeID'] for r in rows]
    if len(set(ids))!=len(ids) or set(ids)!=set(groups) or set(ids)!=set(folds) or set(folds.values())!={1,2,3,4,5}:
        raise ValueError('Population ou manifeste invalide')
    for fold in range(1,6):
        train=[r for r in rows if folds[r['EmployeeID']]!=fold]
        valid=[r for r in rows if folds[r['EmployeeID']]==fold]
        if {groups[r['EmployeeID']] for r in train}&{groups[r['EmployeeID']] for r in valid}:
            raise ValueError('Groupe partagé')
        if any({r['Attrition'] for r in subset}!={'Yes','No'} for subset in (train,valid)):
            raise ValueError('Classe absente')
        yield fold,train,valid


def validate_oof(records, rows, folds):
    expected={r['EmployeeID']:int(r['Attrition']=='Yes') for r in rows}
    ids=[r['EmployeeID'] for r in records]
    if len(ids)!=len(expected) or set(ids)!=set(expected):
        raise ValueError('Couverture hors pli incomplète ou dupliquée')
    for r in records:
        if r['fold']!=folds[r['EmployeeID']] or r['target']!=expected[r['EmployeeID']]:
            raise ValueError('Affectation hors pli incorrecte')
    metrics([r['target'] for r in records],[r['score'] for r in records])


def evaluate(config, factory=None, purpose='initial', root=ROOT):
    """factory fournit un Pipeline neuf avec preprocess et classifier.

    factory=None est réservé à la référence constante. Chaque appel crée un
    registre distinct, y compris les reprises et reproductions.
    """
    if purpose not in ('initial','retry','verification'):
        raise ValueError('Objet d’exécution invalide')
    if factory is None and config!={'family':'constant','score':0.0}:
        raise ValueError('Référence non conforme')
    rows,groups,folds,_,checks=load_development(root)
    splits=list(split_folds(rows,groups,folds))
    configuration_id=hashlib.sha256(json.dumps(config,sort_keys=True,allow_nan=False).encode()).hexdigest()[:16]
    run_id=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'-'+uuid4().hex[:8]
    destination=root/'data/modelisation/runs'/configuration_id/run_id
    destination.mkdir(parents=True,exist_ok=False)
    result=dict(configuration_id=configuration_id,run_id=run_id,purpose=purpose,configuration=config,
                environment=prepare(root),checks=checks,status='running',folds=[],summary=None)
    predictions=[]
    def save():
        (destination/'run.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
        (destination/'predictions.json').write_text(json.dumps(predictions,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
    save()
    for fold,train,valid in splits:
        entry=dict(fold=fold,training_employees=len(train),validation_employees=len(valid),status='running',warnings=[])
        captured=[]
        started=time.perf_counter()
        try:
            with warnings.catch_warnings(record=True) as captured, threadpool_limits(limits=THREAD_LIMIT):
                warnings.simplefilter('always')
                entry['threadpools']=[{'internal_api':x['internal_api'],'num_threads':x['num_threads']} for x in threadpool_info()]
                y=[int(r['Attrition']=='Yes') for r in valid]
                if factory is None:
                    scores=np.zeros(len(valid))
                    entry['fit_seconds']=0.
                else:
                    pipeline=factory()
                    if hasattr(pipeline.named_steps['preprocess'],'encoder_'):
                        raise ValueError('Pipeline déjà ajusté')
                    params=pipeline.get_params(deep=True)
                    for key,value in params.items():
                        if key.endswith('n_jobs') and value not in (None,1):
                            raise ValueError('Parallélisme non conforme')
                    entry['parameters']={k:v for k,v in params.items() if isinstance(v,(str,int,float,bool,type(None)))}
                    t=time.perf_counter()
                    pipeline.fit(train,[int(r['Attrition']=='Yes') for r in train])
                    entry['fit_seconds']=time.perf_counter()-t
                    classifier=pipeline.named_steps['classifier']
                    if hasattr(classifier,'estimators_'):
                        entry['tree_count']=len(classifier.estimators_)
                        entry['tree_depths']=[tree.get_depth() for tree in classifier.estimators_]
                    if hasattr(classifier,'n_iter_'):
                        entry['iterations']=np.asarray(classifier.n_iter_).tolist()
                    training_counts={str(c):sum(int(r['Attrition']=='Yes')==c for r in train) for c in (0,1)}
                    entry['training_class_counts']=training_counts
                    if classifier.get_params().get('class_weight')=='balanced':
                        entry['effective_class_weights']={c:len(train)/(2*n) for c,n in training_counts.items()}
                    else:
                        entry['effective_class_weights']={'0':1.0,'1':1.0}
                    classes=list(pipeline.classes_)
                    if set(classes)!={0,1}: raise ValueError('Classes du modèle invalides')
                    scores=pipeline.predict_proba(valid)[:,classes.index(1)]
                    pre=pipeline.named_steps['preprocess']
                    entry['feature_names']=list(pre.get_feature_names_out())
                    entry['feature_sources']=pre.feature_sources_
                    entry['encoded_columns']=len(pre.feature_names_)
                    entry['diagnostics']=pre.diagnostics(valid)
                entry['metrics']=metrics(y,scores)
                if any(issubclass(w.category,ConvergenceWarning) for w in captured):
                    entry['status']='nonconverged'
                else:
                    entry['status']='complete'
                predictions.extend(dict(EmployeeID=r['EmployeeID'],fold=fold,target=target,score=float(score)) for r,target,score in zip(valid,y,scores))
        except Exception as error:
            entry['status']='failed'
            entry['error']=f'{type(error).__name__}: {error}'
        entry['warnings']=[{'category':w.category.__name__,'message':str(w.message)} for w in captured]
        entry['elapsed_seconds']=time.perf_counter()-started
        result['folds'].append(entry)
        save()
    if all(f['status']=='complete' for f in result['folds']):
        validate_oof(predictions,rows,folds)
        aps=np.array([f['metrics']['ap'] for f in result['folds']])
        baseline=np.array([f['metrics']['departures']/f['metrics']['employees'] for f in result['folds']])
        result['summary']=dict(ap_mean=float(aps.mean()),ap_std=float(aps.std(ddof=0)),ap_min=float(aps.min()),ap_max=float(aps.max()),gain_mean=float((aps-baseline).mean()),oof=metrics([r['target'] for r in predictions],[r['score'] for r in predictions]))
        result['status']='complete'
    else:
        result['status']='incomplete'
    save()
    return result,destination
