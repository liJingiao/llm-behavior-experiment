"""Score binary predictions on the eight development cases. Optional boundary JSON.
The third input is a folder with one source .txt per calibration paper.
"""
from pathlib import Path
import sys, json, csv, statistics as st
from validate import CODES,validate,unique,require
def metrics(gold,pred,weights):
    total=0; rows=[];tally={c:[0,0] for c in CODES};by_tier={}
    absent=[];miss=[];extra=[];denoms={}
    for p,g in gold.items():
        h=pred[p]; tp=h&g
        for c in g:tally[c][1]+=1;tally[c][0]+=int(c in tp)
        miss.extend(p+'/'+c for c in sorted(g-h));extra.extend(p+'/'+c for c in sorted(h-g))
        def w(cs):return sum(weights[c]['w_freq_norm'] for c in sorted(cs))
        rows.append({'paper':p,'weighted':w(tp)/w(g),'recall':len(tp)/len(g),'precision':len(tp)/len(h) if h else 0})
    recalls={c:x/y for c,(x,y) in sorted(tally.items()) if y}
    for tier in 'SABCD':
        vals=[x for c,x in recalls.items() if weights[c]['freq_tier']==tier]
        by_tier[tier]=st.mean(vals) if vals else None
    mean={k:st.mean(r[k] for r in rows) for k in ['weighted','recall','precision']}
    absent=sorted(c for c,v in recalls.items() if not v)
    ok=mean['weighted']>=.9 and mean['recall']>=.85 and mean['precision']>=.85 and st.mean(recalls.values())>=.85 and all(x is None or x>=.80 for t,x in by_tier.items() if t in 'BCD') and not absent
    return dict(paper_metrics=rows,macro_by_paper=mean,macro_by_component=st.mean(recalls.values()),by_tier_macro=by_tier,untested=sorted(CODES-set(recalls)),missed_ids=absent,missed=miss,extra=extra,numerical_gates_passed=ok)
def load_csv(f):
    with open(f,encoding='utf-8-sig') as stream:return {x['paper_id']:{c for c in CODES if x[c]=='1'} for x in csv.DictReader(stream)}
if __name__=='__main__':
    data=Path(__file__).resolve().parent.parent/'data'
    gold=load_csv(data/'calibration_8x65.csv')
    weights={x['component_id']:x for x in json.loads((data/'component_weights_v1.5.json').read_text())['components']}
    pred={}
    for p in gold:
        obj=json.loads((Path(sys.argv[1])/(p+'.json')).read_text(),object_pairs_hook=unique)
        require(obj['paper_id']==p,'mismatched paper')
        validate(obj,(Path(sys.argv[2])/(p+'.txt')).read_text())
        pred[p]={c for c in CODES if obj['components'][c]['present']}
    result=metrics(gold,pred,weights)
    result['boundary_passed']=False
    if len(sys.argv)>3:
        expected={x['component_id']:[r['present'] for r in x['cases']] for x in json.loads((data/'boundary_cases.json').read_text())}
        tests=json.loads(Path(sys.argv[3]).read_text(),object_pairs_hook=unique)
        result['boundary_passed']=tests==expected and all(type(v)==int for pair in tests.values() for v in pair)
    result['screen_passed']=result['boundary_passed'] and result['numerical_gates_passed']
    print(json.dumps(result,ensure_ascii=False,indent=2))
    sys.exit(0 if result['screen_passed'] else 1)

