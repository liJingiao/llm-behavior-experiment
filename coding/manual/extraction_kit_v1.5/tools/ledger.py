"""Offline per-paper evidence explorer. No network, no imported code."""
import json
from anchors import T,tracing
from screen import read

def build(kit,W,rows,cat):
    cols=['paper_id','component_id','present','review','flag','change','reason','evidence_type','evidence','lead_only','hit_pages','archive_hint','archive_note','rechecked','facts','method_links','round4','outside','previous','counter_evidence','checked_pages','early_zero']
    x={'papers':{p:[r['title'],r['pages']] for p,r in cat.items()},'rules':{c:[w['name_zh'],w['name_en'],tracing[c][1]] for c,w in W.items()},'cols':cols,'rows':[[v[k] for k in cols] for v in rows]}
    logs={}
    with (kit/'fulltext/核验档案.jsonl').open(encoding='utf-8-sig') as f:
        for z in map(json.loads,f):
            p=z['id']
            if p in logs or p not in cat or len(z['pages'])!=int(cat[p]['pages']):
                raise ValueError(f'Unexpected paper or physical page count: {p}')
            logs[p]={k:z[k] for k in ['pages','operations','legacy','catalog_title']}
    if set(logs)!=set(cat):
        raise ValueError('Missing full text review logs')
    x['logs']=logs
    val=json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')
    (kit/'逐篇核验证据.html').write_text(read(T/'ledger.html').replace('__ROWS__',val),encoding='utf-8')
