"""Recalcule les métriques depuis les probabilités sans réentraîner."""
import json
import numpy as np
from cadre_exploration import ROOT,load_development
from evaluer_foret import grid
from evaluation_modelisation import validate_oof


from verifier_logistique import independent_metrics


def main():
    rows,_,folds,_,checks=load_development()
    index=json.loads((ROOT/'data/modelisation/foret.json').read_text())
    assert len(index)==16 and len({r['configuration_id'] for r in index})==16
    warnings=0; depths=[];times=0.
    for item,config in zip(index,grid()):
        path=ROOT/item['path']
        r=json.loads((path/'run.json').read_text());oof=json.loads((path/'predictions.json').read_text())
        assert r['configuration']==config and r['checks']==checks
        assert r['configuration_id']==item['configuration_id'] and r['run_id']==item['run_id']
        assert r['environment']['seed']==42 and r['environment']['n_jobs']==1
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
            assert f['training_employees']==len(train) and f['validation_employees']==len(subset)
            for c,n in counts.items():
                assert f['effective_class_weights'][c]==(len(train)/(2*n) if config['class_weight']=='balanced' else 1.)
            for k,v in config.items():
                if k not in ('family','with_hours'): assert f['parameters']['classifier__'+k]==v
            assert f['parameters']['preprocess__model']=='forest'
            assert f['parameters']['preprocess__with_hours']==config['with_hours']
            assert f['tree_count']==300 and len(f['tree_depths'])==300
            if config['max_depth'] is not None:
                assert all(d<=config['max_depth'] for d in f['tree_depths'])
            warnings+=len(f['warnings']);depths+=f['tree_depths'];times+=f['fit_seconds'];aps.append(ap)
        s=r['summary'];global_ap,cm,precision,recall,f1=independent_metrics(oof)
        np.testing.assert_allclose([s['ap_mean'],s['ap_std'],s['ap_min'],s['ap_max'],s['oof']['ap']], [np.mean(aps),np.std(aps),min(aps),max(aps),global_ap],rtol=0,atol=1e-12)
        assert s['oof']['confusion_matrix']==cm
        baseline=np.mean([f['metrics']['departures']/f['metrics']['employees'] for f in r['folds']])
        np.testing.assert_allclose([s['gain_mean'],s['oof']['precision'],s['oof']['recall'],s['oof']['f1']], [np.mean(aps)-baseline,precision,recall,f1],rtol=0,atol=1e-12)
    print(f'16 configurations, 80 ajustements et {16*3528} probabilités vérifiés. {warnings} avertissement(s). Profondeurs observées : {min(depths)}–{max(depths)}. Temps fit cumulé : {times:.3f} s.')


if __name__=='__main__': main()
