"""Cross-check all final cells and spans, including corrected PDF pagination."""
from pathlib import Path
from collections import Counter,defaultdict
import csv,hashlib,json,re
from screen import read,load,sha
from validate import norm,require,unique,CODES
def rows(f):
    with open(f,encoding='utf-8-sig',newline='') as stream:return list(csv.DictReader(stream))
def jsonlines(f):
    with open(f,encoding='utf-8-sig') as stream:
        for l in stream:yield json.loads(l,object_pairs_hook=unique)
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def spans(items):return '\n'.join('p. '+str(t['page'])+' '+t['quote'] for t in items)
def pages(raw,mp):
    segments=raw.split('\f')
    if segments and not segments[-1].strip():segments.pop()
    require(len(segments)==len(mp),'text segments')
    result=defaultdict(list)
    for key,txt in enumerate(segments,1):
        result[mp[key]].append(txt)
    return {n:norm(' '.join(parts)) for n,parts in result.items()}
def check(repo,plain,kit,mat,expr):
    from fulltext import mapping,load_context,CHANGES
    data=kit/'data';archive=kit/'fulltext';lit=repo/'literature/selected_no_model_adjustment'
    count=load(data/'audit_counts.json');src=load(data/'paper_sources.json')
    require(src['coding_sha256']==sha(read(repo/'coding/results/coding_long.csv')),'archive drift')
    for line in read(archive/'SHA256SUMS').splitlines():
        checksum,file=line.split('  ',1)
        require(digest(archive/file)==checksum,'review file drift '+file)
    manifest={v['id']:v for v in rows(archive/'01_训练集全清单.csv')}
    pgrows={(v['id'],int(v['physical_page'])):v for v in rows(archive/'03_逐页记录.csv')}
    maps=mapping(archive);images=load(archive/'image_pages.json')
    led=read(kit/'逐篇核验证据.html')
    app=json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>',led,re.S)[1])
    search=json.loads(re.search(r'<script id="payload" type="application/json">(.*?)</script>',read(kit/'提取表达检索.html'),re.S)[1])
    entries={(r[0],r[1]):r for r in search['records']}
    logs={r['paper_id']:r for r in jsonlines(data/'reading_log_243.jsonl')}
    docs={r['id']:r for r in jsonlines(archive/'核验档案.jsonl')}
    require(set(logs)==set(docs)==set(mat)==set(app['papers'])==set(src['papers'])==set(app['logs']) and set(app['rules'])==CODES,'index')
    base={(r['paper_id'],r['component_id']):r for r in load_context()}
    seen={};tally=Counter();sources=Counter();checked=0;negative=0
    tab=rows(data/'evidence_audit_243x65.csv');last=''
    for v,row,ui in zip(jsonlines(data/'evidence_audit_243x65.jsonl'),tab,app['rows'],strict=True):
        p=v['paper_id'];c=v['component_id'];key=p,c;doc=docs[p];w=doc['votes'][c]
        require(key not in seen and p in mat and c in CODES,key)
        seen[key]=v
        if last!=p:
            m=manifest[p];meta=src['papers'][p];x=app['logs'][p];n=len(doc['pages'])
            require(meta['pages']==int(m['pdf_pages'])==n==app['papers'][p][1],p+' page count')
            require(meta['title']==m['pdf_title']==doc['title']==app['papers'][p][0],p+' title')
            require(all(x[a]==doc[a] for a in ('pages','operations','legacy','catalog_title')),p+' ledger')
            require(logs[p]['pages']==doc['pages'] and set(logs[p]['accept'])==mat[p] and set(logs[p]['insufficient'])==CODES-mat[p],p+' log')
            for s,h in meta['hashes'].items():
                require(h==sha(read(repo/'analysis/literature_component_coverage/records'/s/(p+'.json'))),'historical record changed '+p)
            paths={'pdf':lit/f'papers/{p}.pdf','plain':plain/(p+'.txt'),'layout':lit/f'texts/{p}.txt','md':repo/f'coding/results/{p}_coding.md'}
            for a,f in paths.items():require(digest(f)==m[a+'_sha256'],(p,a,'source bytes'))
            raw=pages(read(paths['plain']),maps[p])
            layout=read(paths['layout']).split('\f')
            if layout and not layout[-1].strip():layout.pop()
            require(len(raw)==n and set(raw)==set(range(1,n+1)),p+' physical page mapping')
            texts={'pdf_text':raw,'layout_text':{j:norm(s) for j,s in enumerate(layout,1)} if len(layout)==n else {}}
            texts['image_transcription']={int(j):s.split('Verbatim:',1)[1] for j,s in images.get(str(int(p[-3:])),{}).items() if 'Verbatim:' in s}
            for j,s in raw.items():
                r=pgrows[p,j]
                require(sha(s)==r['sha256'] and doc['pages'][str(j)]==r['note'] and r['note'].strip(),(p,j,'page'))
                checked+=1
            last=p
        require(ui==[v[k] for k in app['cols']],(key,'ledger UI'))
        b=v['present'];old=base[key];main=old['round4']
        require(type(b)==int and b in (0,1) and b==w['present']==int(c in mat[p])==int(bool(v['evidence'])),(key,'label'))
        require(v['previous']==w['previous']==old['present'] and v['reason']==w['reason'] and v['reason'].strip(),(key,'baseline'))
        require(v['change']==CHANGES[w['action']] and v['checked_pages']==w['checked_pages'] and all(1<=j<=n for j in v['checked_pages']),(key,'scope'))
        require(v['round4']==main and v['outside']==1-main and v['early_zero']==int(main and not old['previous']),key)
        require(v['review']=='逐篇全文核验' and not v['flag'] and not v['lead_only'],key)
        require(all(row[t]==str(v[t]) for t in ('paper_id','component_id','previous','present','change','review','reason','evidence_type','early_zero')),(key,'CSV'))
        require(row['evidence']==spans(v['evidence']) and row['rejection_context']==spans(v['counter_evidence']),(key,'CSV evidence'))
        if b!=v['previous']:require(v['change']==('新增' if b else '撤回') and (v['evidence'] or v['counter_evidence']),key)
        if b:
            e=expr[key];items=[e]+e['support'];ui=entries[key]
            require(e['rationale']==v['reason'] and e['basis']=='fulltext' and e['signal'] in e['quote'],key)
            require(all(all(y[k]==val for k,val in r.items()) for y,r in zip(items,v['evidence'],strict=True)),(key,'support'))
            require(ui[3:]==[e['page'],e['scope'],e['signal'],e['quote'],e['rationale'],[[t['page'],t['quote']]for t in e['support']]],(key,'search UI'))
        for field,afield in [('evidence','evidence'),('counter_evidence','boundary')]:
            for t,r in zip(v[field],w[afield],strict=True):
                require(all(t.get(k)==u for k,u in r.items()),(key,'span'))
                q=t['quote'];s=t['source'];j=t['page']
                require(1<=j<=n and q and q in texts[s].get(j,''),(key,s,j,q[:75]))
                if b:sources[s]+=1
                else:negative+=1
        tally[v['change']]+=1
    require(len(seen)==15795 and len(pgrows)==checked==6697,'all rows and pages')
    require(sum(sources.values())==count['positive_spans']==10792 and negative==count['counter_spans'] and len(expr)==8176,'spans')
    require(all(count[k]==n for k,n in tally.items()) and count['prior_positive']==6367==sum(v['previous'] for v in seen.values()),'baseline totals')
    def subset(filename,predicate,expected):
        vals=rows(data/(filename+'.csv'));ks={(r['paper_id'],r['component_id'])for r in vals}
        require(len(vals)==len(ks)==expected and ks=={k for k,v in seen.items() if predicate(v)},filename+' coverage')
        for t in vals:
            v=seen[t['paper_id'],t['component_id']]
            require(all(t[k]==str(v[k]) for k in ('previous','present','change','reason') if k in t),filename+' content')
            if 'positive_evidence' in t:require(t['positive_evidence']==spans(v['evidence']) and t['individual_note']==v['reason'],filename)
    subset('reviewed_12098',lambda v:v['round4'],12098)
    subset('recheck_9914_zeros',lambda v:v['early_zero'],9914)
    subset('recheck_9428_zeros',lambda v:not v['previous'],9428)
    subset('reviewed_288',lambda v:v['rechecked'],288)
    subset('changes',lambda v:v['change']!='不变',15795-tally['不变'])
    short=list(jsonlines(data/'reading_log_235.jsonl'))
    require(len(short)==235 and sum(x['reviewed']for x in short)==12098,'historical scope')
    for x in short:
        p=x['paper_id']
        require(set(x['accept'])=={c for c in mat[p] if seen[p,c]['round4']} and set(x['insufficient'])=={c for c in CODES-mat[p] if seen[p,c]['round4']},p)
    ctrl=rows(data/'controls_243.csv')
    require(len(ctrl)==243 and {r['paper_id'] for r in ctrl}==set(mat),'control rows')
    for x in ctrl:
        for c in ('A3','C3','C5'):
            y=seen[x['paper_id'],c]
            require(int(x[c])==y['present'] and x[c+'_reason']==y['reason'] and x[c+'_quotes']==spans(y['evidence']),c+' control')
    for p,cs in mat.items():
        require('C3' not in cs or 'A3' in cs,(p,'constant'))
        require('B3' not in cs or {'B1','B2'}<=cs,(p,'mixed'))
        require('B5' not in cs or 'B4' in cs,(p,'main'))
    require({p for p,cs in mat.items() if 'B6'in cs and 'B4'not in cs}=={'article_104'},'descriptive cross-metric reversal')
    for p,c,k in [(87,'A3',1),(89,'C3',1),(206,'A3',1),(103,'A1',1),(176,'A10',1),(197,'J9',1),(129,'J8',0),(13,'A10',0),(126,'A10',0),(229,'C2',0),(175,'B6',1),(52,'B3',0),(81,'F1',0),(185,'C5',1),(194,'C5',0),(203,'A6',1)]:
        require(int(c in mat[f'article_{p:03d}'])==k,(p,c,'regression'))
    require(not rows(data/'review_queue.csv'),'open items')
    return dict(physical_pages=checked,readback=len(seen),original_12098=12098,original_zeros=9914,previous_zeros=9428,
                rejection_spans=negative,cells=len(seen),labels=[0,1],literal_positive_spans=sum(sources.values()),
                additional_spans=sum(sources.values())-len(expr),positive_sources=dict(sources),changes=dict(tally))
