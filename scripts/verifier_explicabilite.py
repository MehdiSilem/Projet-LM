"""Contrôle les permutations, agrégats et références du diagnostic enregistré."""
import json
import hashlib
import numpy as np
import joblib
from sklearn.metrics import average_precision_score
from cadre_exploration import ROOT

def main():
    result=json.loads((ROOT/'data/recommandations/explicabilite.json').read_text())
    for path,expected in result['input_sha256'].items():
        assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==expected
    entries=result['results']
    manifest=json.loads((ROOT/'data/modelisation/final/final_manifest.json').read_text())
    artifact=ROOT/manifest['artifact']['path']
    assert hashlib.sha256(artifact.read_bytes()).hexdigest()==manifest['artifact']['sha256']
    pipeline=joblib.load(artifact)
    pre=pipeline.named_steps['preprocess']
    fields=list(pre.fields_)
    assert fields==manifest['features']['numeric']+manifest['features']['categorical'] and not pre.with_hours
    assert [r['variable'] for r in entries]==fields+['Bloc expérience'], 'Variables incorrectes'
    block=['TotalWorkingYears','YearsAtCompany','YearsWithCurrManager','YearsSinceLastPromotion']
    for entry,subset in zip(entries,[[f] for f in fields]+[block]):
        assert entry['fields']==subset, 'Composition du bloc ou des variables incorrecte'
    weights=pipeline.named_steps['classifier'].feature_importances_
    for entry in entries[:-1]:
        expected=sum(w for w,s in zip(weights,pre.feature_sources_) if s==entry['variable'])
        assert abs(entry['mdi']-expected)<1e-12
    assert entries[-1]['mdi'] is None
    for rank,entry in enumerate(sorted(entries[:-1],key=lambda r:(-r['mean'],r['variable'])),1):
        assert entry['rank']==rank, 'Classement incohérent'
    records=json.loads((ROOT/'data/modelisation/final/test_predictions.json').read_text())['records']
    assert abs(result['baseline_ap']-average_precision_score([r['target'] for r in records],[r['score'] for r in records]))<1e-12
    assert result['seed']==42 and result['employees']==882 and result['groups']==294
    assert result['code_sha256']==hashlib.sha256((ROOT/'scripts/expliquer_modele.py').read_bytes()).hexdigest()
    assert len(entries)==22 and len({r['variable'] for r in entries})==22
    assert sorted(r['rank'] for r in entries[:-1])==list(range(1,22))
    assert abs(sum(r['mdi'] for r in entries[:-1])-1)<1e-12
    assert result['repetitions']==len(result['permutations'])==30
    assignments=json.loads((ROOT/'data/partitions/partition_developpement_test.json').read_text())['records']
    by_id={r['EmployeeID']:r['group_id'] for r in assignments if r['partition']=='test'}
    ids=sorted(by_id)
    groups={g:[i for i,k in enumerate(ids) if by_id[k]==g] for g in set(by_id.values())}
    ordered=np.array([groups[g] for g in sorted(groups)])
    assert ordered.shape==(294,3)
    rng=np.random.default_rng(42)
    for mapping in result['permutations']:
        expected=np.empty(len(ids),dtype=int)
        expected[ordered.ravel()]=ordered[rng.permutation(len(ordered))].ravel()
        assert mapping==expected.tolist(), 'Permutation différente de la méthode prévue'
        assert sorted(mapping)==list(range(882))
        for indices in groups.values():
            donors=[mapping[i] for i in indices]
            assert donors==sorted(donors)
            assert len({by_id[ids[d]] for d in donors})==1
    for entry in entries:
        values=entry['deltas']; assert len(values)==30 and np.isfinite(values).all()
        mean=sum(values)/30
        assert abs(entry['mean']-mean)<1e-12
        assert abs(entry['std']-(sum((v-mean)**2 for v in values)/30)**.5)<1e-12
        assert entry['minimum']==min(values) and entry['maximum']==max(values)
    print('22 analyses, 30 permutations par groupes, agrégats et empreintes conformes.')

if __name__=='__main__': main()
