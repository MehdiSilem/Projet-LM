"""Recalcule les métriques depuis les probabilités sans réentraîner."""
import json
from collections import Counter
import numpy as np
from cadre_exploration import ROOT,load_development
from evaluer_logistique import grid
from evaluation_modelisation import validate_oof


def independent_metrics(records):
    ordered=sorted(records,key=lambda r:r['score'],reverse=True)
    total=sum(r['target'] for r in ordered)
    tp=fp=0;ap=0.;i=0
    while i<len(ordered):
        j=i
        positive=0
        while j<len(ordered) and ordered[j]['score']==ordered[i]['score']:
            positive+=ordered[j]['target'];j+=1
        tp+=positive;fp+=j-i-positive
        ap+=positive/total*tp/(tp+fp)
        i=j
    counts=Counter((r['target'],int(r['score']>=.5)) for r in records)
    tn,fp,fn,tp=[counts[k] for k in [(0,0),(0,1),(1,0),(1,1)]]
    return ap,[[tn,fp],[fn,tp]],tp/(tp+fp) if tp+fp else 0.,tp/(tp+fn),2*tp/(2*tp+fp+fn)


def main():
    rows,_,folds,_,checks=load_development()
    index=json.loads((ROOT/'data/modelisation/logistique.json').read_text())
    assert len(index)==12 and len({r['configuration_id'] for r in index})==12
    warnings=0; iterations=[];times=0.
    for item,config in zip(index,grid()):
        path=ROOT/item['path']
        r=json.loads((path/'run.json').read_text());oof=json.loads((path/'predictions.json').read_text())
        assert r['configuration']==config and r['checks']==checks
        assert r['configuration_id']==item['configuration_id'] and r['run_id']==item['run_id']
        assert r['status']=='complete' and [f['fold'] for f in r['folds']]==[1,2,3,4,5]
        validate_oof(oof,rows,folds)
        aps=[]
        for f in r['folds']:
            subset=[x for x in oof if x['fold']==f['fold']]
            ap,cm,precision,recall,f1=independent_metrics(subset)
            m=f['metrics']
            np.testing.assert_allclose([m['ap'],m['precision'],m['recall'],m['f1']],[ap,precision,recall,f1],rtol=0,atol=1e-12)
            assert m['confusion_matrix']==cm and m['alerts']==cm[0][1]+cm[1][1]
            assert f['status']=='complete' and all(x['num_threads']==1 for x in f['threadpools'])
            assert f['encoded_columns']==(63 if config['with_hours'] else 62)
            train=[x for x in rows if folds[x['EmployeeID']]!=f['fold']]
            counts={str(c):sum(int(x['Attrition']=='Yes')==c for x in train) for c in (0,1)}
            assert f['training_class_counts']==counts
            for c,n in counts.items():
                assert f['effective_class_weights'][c]==(len(train)/(2*n) if config['class_weight']=='balanced' else 1.)
            for k,v in config.items():
                if k not in ('family','with_hours'): assert f['parameters']['classifier__'+k]==v
            assert f['parameters']['preprocess__model']=='logistic'
            assert f['parameters']['preprocess__with_hours']==config['with_hours']
            assert max(f['iterations'])<config['max_iter']
            warnings+=len(f['warnings']);iterations+=f['iterations'];times+=f['fit_seconds'];aps.append(ap)
        s=r['summary'];global_ap,cm,*_=independent_metrics(oof)
        np.testing.assert_allclose([s['ap_mean'],s['ap_std'],s['ap_min'],s['ap_max'],s['oof']['ap']], [np.mean(aps),np.std(aps),min(aps),max(aps),global_ap],rtol=0,atol=1e-12)
        assert s['oof']['confusion_matrix']==cm
    print(f'12 configurations, 60 ajustements et {12*3528} probabilités vérifiés. {warnings} avertissement(s). Itérations : {min(iterations)}–{max(iterations)}. Temps fit cumulé : {times:.3f} s.')


if __name__=='__main__': main()
