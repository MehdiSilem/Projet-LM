"""Diagnostic post-test par permutation de groupes, sans ajustement."""
import json
import hashlib
from collections import defaultdict
import joblib
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.metrics import average_precision_score
from cadre_exploration import ROOT, load_development
from cadre_evaluation_finale import atomic_json
from verifier_test_final import main as verify_test

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    verify_test()
    load_development()
    final = ROOT/'data/modelisation/final'
    protected = list(final.iterdir()) + [ROOT/'data/modelisation/seuil_final.json', ROOT/'data/modelisation/selection_modele_final.json', ROOT/'data/processed/table_analyse.json', ROOT/'data/partitions/partition_developpement_test.json']
    before = {str(p.relative_to(ROOT)): digest(p) for p in protected if p.is_file()}
    manifest = json.loads((final/'final_manifest.json').read_text())
    model_path = ROOT/manifest['artifact']['path']
    assert digest(model_path) == manifest['artifact']['sha256']
    pipeline = joblib.load(model_path)
    state = joblib.hash(pipeline)
    assignments = json.loads((ROOT/'data/partitions/partition_developpement_test.json').read_text())['records']
    groups = {r['EmployeeID']: r['group_id'] for r in assignments if r['partition']=='test'}
    rows = sorted([r for r in json.loads((ROOT/'data/processed/table_analyse.json').read_text())['records'] if r['EmployeeID'] in groups], key=lambda r:r['EmployeeID'])
    members = defaultdict(list)
    for i,r in enumerate(rows): members[groups[r['EmployeeID']]].append(i)
    ordered = np.array([members[g] for g in sorted(members)])
    assert ordered.shape == (294,3)
    y = [int(r['Attrition']=='Yes') for r in rows]
    scores = pipeline.predict_proba(rows)[:,1]
    saved = {r['EmployeeID']:r['score'] for r in json.loads((final/'test_predictions.json').read_text())['records']}
    np.testing.assert_array_equal(scores, [saved[r['EmployeeID']] for r in rows])
    baseline = float(average_precision_score(y,scores))
    rng = np.random.default_rng(42)
    maps = []
    for _ in range(30):
        donor = np.empty(882,dtype=int)
        donor[ordered.ravel()] = ordered[rng.permutation(294)].ravel()
        assert sorted(donor.tolist()) == list(range(882))
        for indices in ordered:
            assert len({groups[rows[i]['EmployeeID']] for i in donor[indices]}) == 1
        maps.append(donor)
    pre = pipeline.named_steps['preprocess']
    fields = list(pre.fields_)
    assert len(fields)==21 and not pre.with_hours
    weights = pipeline.named_steps['classifier'].feature_importances_
    assert len(weights)==len(pre.feature_sources_)==len(pre.feature_names_)
    mdi = {f:float(sum(w for w,s in zip(weights,pre.feature_sources_) if s==f)) for f in fields}
    assert abs(sum(mdi.values())-1)<1e-12
    block = ['TotalWorkingYears','YearsAtCompany','YearsWithCurrManager','YearsSinceLastPromotion']
    results=[]
    for name,subset in [(f,[f]) for f in fields]+[('Bloc expérience',block)]:
        deltas=[]
        for donor in maps:
            changed=[dict(row, **{f:rows[int(donor[i])][f] for f in subset}) for i,row in enumerate(rows)]
            score=pipeline.predict_proba(changed)[:,1]
            deltas.append(baseline-float(average_precision_score(y,score)))
        results.append(dict(variable=name,fields=subset,mdi=mdi.get(name),deltas=deltas,mean=float(np.mean(deltas)),std=float(np.std(deltas)),minimum=min(deltas),maximum=max(deltas)))
        print(name, results[-1]['mean'],flush=True)
    ranked=sorted(results[:-1], key=lambda r:(-r['mean'],r['variable']))
    for rank,r in enumerate(ranked,1): r['rank']=rank
    assert joblib.hash(pipeline)==state
    assert before=={p:digest(ROOT/p) for p in before}
    payload=dict(baseline_ap=baseline,seed=42,repetitions=30,employees=882,groups=294,results=results,permutations=[m.tolist() for m in maps],input_sha256=before,code_sha256=digest(ROOT/'scripts/expliquer_modele.py'),model_unchanged=True)
    atomic_json(ROOT/'data/recommandations/explicabilite.json',payload)
    dest=ROOT/'docs/figures/phase-08';dest.mkdir(parents=True,exist_ok=True)
    fig,ax=plt.subplots(figsize=(10,9),layout='constrained')
    display=ranked+[results[-1]]
    ax.barh([r['variable'] for r in display],[r['mean'] for r in display],color=['#287889']*21+['#c26037'])
    ax.errorbar([r['mean'] for r in display],range(22),xerr=[[r['mean']-r['minimum'] for r in display],[r['maximum']-r['mean'] for r in display]],fmt='none',ecolor='#333333',capsize=2)
    ax.invert_yaxis();ax.axvline(0,color='black',linewidth=.7)
    ax.set(title='Permutation par groupes · diagnostic post-test\nSegments : minimum–maximum, pas un intervalle de confiance',xlabel='AP originale − AP après permutation (30 répétitions)')
    fig.savefig(dest/'importances-permutation.png',dpi=140);plt.close(fig)

if __name__=='__main__': main()
