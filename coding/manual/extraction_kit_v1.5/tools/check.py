"""Regression and source checks. Run python3 tools/check.py REPOSITORY PLAIN_TEXT_DIR"""
from pathlib import Path
from validate import validate,require,unique,norm,CODES
from score import metrics
import collections,csv,sys,json,copy,re,math,hashlib
def read(p):return p.read_text(encoding='utf-8-sig')
def obj(p):return json.loads(read(p),object_pairs_hook=unique)
def csvrows(p):
    with open(p,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def matrix(p,n):
    rows=csvrows(p)
    require(len(rows)==len({r['paper_id'] for r in rows})==n,'bad row identities')
    require(all(set(r)==CODES|{'paper_id'} and all(r[x] in {'0','1'} for x in CODES) for r in rows),'matrix not binary')
    return {r['paper_id']:{c for c in CODES if r[c]=='1'} for r in rows}
def must_fail(record,raw):
    try:validate(record,raw)
    except ValueError:return
    raise AssertionError('negative fixture unexpectedly passed')
def main(repo,plain,kit):
    data=kit/'data'
    mat=matrix(data/'presence_243x65.csv',243)
    require(set(mat)=={f'article_{i:03d}' for i in range(1,244)},'wrong cohort')
    cal=matrix(data/'calibration_8x65.csv',8)
    require(all(mat[p]==v for p,v in cal.items()),'calibration matrix')
    W={r['component_id']:r for r in obj(data/'component_weights_v1.5.json')['components']}
    require(set(W)==CODES,'IDs')
    src=obj(data/'demand_links.json')
    dp=collections.defaultdict(set);keys=set()
    for d in src['demands']:
        k=d['paper_id'],d['demand_id']
        require(k not in keys and k[0] in mat,'demand')
        keys.add(k)
        for c in d['components']:dp[c].add(k)
    require(len(keys)==5479,'scoped demands')
    method=csvrows(data/'methods_566_to_components.csv')
    require(len(method)==len(set(r['method_id'] for r in method))==566,'method IDs')
    look={v['method_id']:set(v['v15_components'].split(';'))-{''} for v in method}
    for g in src['gap_routes'].values():
        if g['method_id'] and g['current_component']:require(g['current_component'] in look[g['method_id']],'missing current location')
    for row in method:
        cs=look[row['method_id']]
        require(cs<=CODES and abs(sum(W[c]['w_freq_rel'] for c in cs)-float(row['component_weights_sum_freq_rel']))<1e-3,'method weights')
    all_rows=[json.loads(l) for l in read(data/'expressions_243.jsonl').splitlines()]
    expr={(v['paper_id'],v['component_id']):v for v in all_rows}
    rowcsv=csvrows(data/'expressions_243.csv')
    require(len(rowcsv)==len(expr)==len(all_rows) and set(expr)=={(p,c) for p,v in mat.items() for c in v},'evidence keys')
    require(all(expr[r['paper_id'],r['component_id']]['quote']==r['quote'] for r in rowcsv),'CSV quotes')
    hashes=obj(data/'source_hashes.json')
    for p,cs in mat.items():
        texts={'pdf_text':plain/(p+'.txt'),'layout_text':repo/'literature/selected_no_model_adjustment/texts'/(p+'.txt')}
        for key,path in texts.items():
            require(hashlib.sha256(read(path).encode()).hexdigest()==hashes[p][key],p+' changed '+key)
        for c in cs:
            x=expr[p,c]
            require(x['present']==1 and x['signal'] in x['quote'] and x['quote'] and x['rationale'],(p,c))
            require(x['basis']=='fulltext',(p,c,'review'))
            # verify_audit verifies physical page mapping, text and transcription for every span.
    routes=csvrows(kit/'02_COMPONENT_WEIGHTS_AND_ROUTING.csv')
    require(len(routes)==65 and all(str(W[r['component_id']][k])==v for r in routes for k,v in r.items()),'routes')
    for c,w in W.items():
        ps={p for p,cs in mat.items() if c in cs}
        ds={p for p,j in dp[c]}
        n,d=len(ps),len(ds)
        require(len(dp[c])==w['n_v15_demand_instances']>=w['n_v15_demand_papers']==d,c+' instances')
        require(n==w['n_present']==243-w['n_absent'] and sorted(ps)==w['present_paper_ids'],c+' counts')
        check=dict(w_freq_norm=(n+1)/(len(expr)+65),w_freq_rel=65*(n+1)/(len(expr)+65),w_demand_norm=(d+1)/(sum(len({p for p,j in dp[k]}) for k in W)+65),w_audit=(n+1+len(ps-ds))/245,prior_prob_smoothed=(n+1)/245,w_idf=1+math.log(244/(n+1)))
        require(all(abs(w[f]-v)<1e-6 for f,v in check.items()),c+' weights')
        require(w['freq_tier']==next(t for t,l in zip('SABCD',[200,90,25,10,0]) if n>=l),c+' tier')
        require(set(re.findall(r'<a id="(article_\d+)">',read(kit/w['expression_index'])))==ps,c+' expression page')
    require(len(list((kit/'expressions').glob('*.md')))==65,'65 expression files')
    require(sum(len(w['v15_submethods']) for w in W.values())==155,'module count')
    html=read(kit/'提取表达检索.html')
    payload=json.loads(re.search(r'<script id="payload" type="application/json">(.*?)</script>',html,re.S)[1])
    require(len(payload['records'])==len(expr) and {(r[0],r[1]) for r in payload['records']}==set(expr),'search index')
    tests=obj(data/'boundary_cases.json')
    require(all([v['present'] for v in x['cases']]==[1,0] for x in tests),'bad boundary cases')
    require(set.union(*cal.values())|{x['component_id'] for x in tests}==CODES,'missing test IDs')
    for p,c,v in [('013','B4',1),('126','B4',1),('120','B2',1),('120','B7',0),('120','G4',0),('120','J9',1),('020','C4',1),('020','G2',0),('008','D3',1),('008','J3',0),('024','A6',0),('154','G6',0),('154','J11',0)]:
        require(int(c in cal['article_'+p])==v,(p,c))
    raw=read(data/'example.txt');sample=obj(data/'example.json')
    validate(sample,raw)
    for bad in [None,'1',True,1/2,2,-1]:
        x=copy.deepcopy(sample);x['components']['G6']['present']=bad;must_fail(x,raw)
    x=copy.deepcopy(sample);del x['components']['B2'];must_fail(x,raw)
    x=copy.deepcopy(sample);x['components']['D2']={'present':0,'reason':'not_found'};must_fail(x,raw)
    must_fail(sample,'unrelated data')
    require(metrics(cal,cal,W)['numerical_gates_passed'],'scoring sanity')
    before=collections.Counter(c for v in cal.values() for c in v)
    singleton=next(c for c in sorted(before) if before[c]==1)
    require(not metrics(cal,{p:z-{singleton} for p,z in cal.items()},W)['numerical_gates_passed'],'missing singleton must fail')
    import verify_audit
    audit=verify_audit.check(repo,plain,kit,mat,expr)
    return dict(audit=audit,papers=len(mat),components=len(W),cells=243*65,present=len(expr),not_found=243*65-len(expr),
        literal_page_matches=len(expr),provenance=dict(collections.Counter(v['basis'] for v in all_rows)),unseen=sorted(CODES-set.union(*mat.values())),
        calibration_positives=sum(map(len,cal.values())),calibration_distinct=len(before),synthetic_pairs=len(tests),
        demand_records=len(keys),methods=len(method),module_titles=155,semantic_limit='Structural and literal checks do not establish semantic accuracy or out-of-sample performance.')
if __name__=='__main__':
    print(json.dumps(main(Path(sys.argv[1]),Path(sys.argv[2]),Path(__file__).resolve().parent.parent),ensure_ascii=False,indent=2))

