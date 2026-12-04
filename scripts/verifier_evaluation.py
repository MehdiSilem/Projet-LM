"""Vérifications indépendantes des métriques, de la couverture et des échecs."""
import copy
import shutil
import tempfile
from pathlib import Path
import numpy as np
from cadre_exploration import ROOT, load_development
from evaluation_modelisation import metrics,split_folds,validate_oof,evaluate


def reject(action):
    try: action()
    except ValueError: return
    raise AssertionError('Entrée invalide acceptée')


def main():
    m=metrics([0,1,1,0],[.1,.9,.4,.8])
    assert np.isclose(m['ap'],5/6)
    assert m['confusion_matrix']==[[1,1],[1,1]]
    assert m['precision']==m['recall']==m['f1']==.5 and m['alerts']==2
    assert metrics([0,1],[.5,.5])['ap']==.5
    assert metrics([0,1],[.5,.5])['alerts']==2
    assert metrics([0,1],[0,0])['zero_divisions']==['precision']
    assert metrics([0,0],[0,0])['zero_divisions']==['precision','recall','f1']
    for y,p in [([0,1],[0]),([0,2],[0,1]),([0,1],[0,float('nan')]),([0,1],[-.1,1.1]),([],[])]:
        reject(lambda: metrics(y,p))
    rows,groups,folds,_,_=load_development()
    validation=[];training=[]
    for _,train,valid in split_folds(rows,groups,folds):
        validation.extend(r['EmployeeID'] for r in valid)
        training.extend(r['EmployeeID'] for r in train)
    from collections import Counter
    assert set(Counter(validation).values())=={1} and set(Counter(training).values())=={4}
    oof=[dict(EmployeeID=r['EmployeeID'],fold=folds[r['EmployeeID']],target=int(r['Attrition']=='Yes'),score=0.) for r in rows]
    validate_oof(oof,rows,folds)
    reject(lambda:validate_oof(oof[:-1],rows,folds))
    reject(lambda:validate_oof(oof+[oof[0]],rows,folds))
    bad=copy.deepcopy(oof);bad[0]['fold']=99
    reject(lambda:validate_oof(bad,rows,folds))
    badgroups=groups.copy()
    a=next(i for i in folds if folds[i]==1);b=next(i for i in folds if folds[i]==2)
    badgroups[b]=badgroups[a]
    reject(lambda:list(split_folds(rows,badgroups,folds)))
    with tempfile.TemporaryDirectory() as d:
        root=Path(d)
        for folder in ('data/processed','data/partitions'): shutil.copytree(ROOT/folder,root/folder)
        def failing_factory(): raise RuntimeError('Échec simulé sans entraînement')
        result,path=evaluate({'family':'test_failure'},failing_factory,purpose='verification',root=root)
        assert result['status']=='incomplete' and result['summary'] is None
        assert len(result['folds'])==5 and all(f['status']=='failed' for f in result['folds'])
        assert (path/'run.json').is_file()
    print('Métriques manuelles, égalités, seuil inclusif, divisions nulles, entrées invalides, couverture 1/4, rejets hors pli et registre d’échec : conformes.')


if __name__=='__main__': main()
