"""Vérifie appariement, calculs et règles de départage, sans réentraîner."""
import copy
import json
import numpy as np
from cadre_exploration import ROOT
from comparer_modeles import load_runs,rank


def main():
    runs=load_runs();byid={r['configuration_id']:r for r in runs}
    result=json.loads((ROOT/'data/modelisation/comparaison.json').read_text())
    assert result['complete']==28 and result['incomplete']==0
    assert len(result['ranking'])==len(set(result['ranking']))==28
    assert set(result['ranking'])==set(byid)
    scores=[byid[i]['summary']['ap_mean'] for i in result['ranking']]
    assert all(a>=b-1e-6 for a,b in zip(scores,scores[1:]))
    assert len(result['pairs'])==14
    seen=set()
    for p in result['pairs']:
        a,b=byid[p['without_id']],byid[p['with_id']]
        assert p['without_id'] not in seen;seen.add(p['without_id'])
        assert b['configuration']==dict(a['configuration'],with_hours=True)
        pa=json.loads((ROOT/a['path']/'predictions.json').read_text());pb=json.loads((ROOT/b['path']/'predictions.json').read_text())
        assert {(r['EmployeeID'],r['fold'],r['target']) for r in pa}=={(r['EmployeeID'],r['fold'],r['target']) for r in pb}
        delta=np.array([b['folds'][i]['metrics']['ap']-a['folds'][i]['metrics']['ap'] for i in range(5)])
        np.testing.assert_allclose(p['deltas'],delta,rtol=0,atol=1e-12)
        np.testing.assert_allclose([p['mean'],p['std'],p['minimum'],p['maximum']],[delta.mean(),delta.std(ddof=0),delta.min(),delta.max()],rtol=0,atol=1e-12)
        assert p['positive_folds']==int(sum(delta>0))
    assert len(result['winners'])==4
    for identifier in result['winners']:
        r=byid[identifier];c=r['configuration']
        subset=[x for x in runs if x['configuration']['family']==c['family'] and x['configuration']['with_hours']==c['with_hours']]
        assert r['summary']['ap_mean']>=max(x['summary']['ap_mean'] for x in subset)-1e-6
    np.testing.assert_allclose(result['fit_seconds'],sum(f['fit_seconds'] for r in runs for f in r['folds']))
    # Cas artificiels : le départage doit être indépendant de l’ordre d’entrée.
    fake=copy.deepcopy(runs)
    for r in fake: r['summary']['ap_mean']=.4
    ordered=rank(list(reversed(fake)))
    expected=sorted(fake,key=lambda r:(r['configuration']['with_hours'],r['configuration']['family']=='forest',
        r['configuration'].get('C',0),r['configuration'].get('max_depth',5) is None,
        r['configuration'].get('min_samples_leaf',5)==1,r['configuration']['class_weight'] is not None))
    assert [r['configuration_id'] for r in ordered]==[r['configuration_id'] for r in expected]
    a,b=copy.deepcopy(ordered[:2]);a['summary']['ap_mean']=.4;b['summary']['ap_mean']=.4000005
    assert rank([b,a])[0]['configuration_id']==a['configuration_id']
    b['summary']['ap_mean']=.400002
    assert rank([a,b])[0]['configuration_id']==b['configuration_id']
    b['status']='incomplete';assert len(rank([a,b]))==1
    print('28 classements, 14 appariements, 70 différences, 4 candidats et règles de départage vérifiés.')


if __name__=='__main__': main()
