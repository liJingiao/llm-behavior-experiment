"""Reproduce the released 243-paper review from the signed-off document records.
The historical inputs are only for navigation and computing changes.
"""
from pathlib import Path
import collections,csv,gzip,json,re,shutil,sys
from build import csvfile,dump,stats,put_records,manuals
from screen import read,load,rules,sha
from validate import require,unique
from anchors import tracing
import view,ledger,report
T=Path(__file__).resolve().parent
SOURCE=T.parent/'fulltext'
CHANGES={'保留':'不变','更新引文':'改引','新增':'新增','撤回':'撤回'}
def table(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def save(p,items):
    with p.open('w',encoding='utf-8') as f:
        for x in items:f.write(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n')
def quotes(items):return '\n'.join('p. '+str(t['page'])+' '+t['quote'] for t in items)
def load_context():
    with gzip.open(T/'r4_context.jsonl.gz','rt',encoding='utf-8') as f:
        for l in f:yield json.loads(l,object_pairs_hook=unique)
def signal(c,q):
    # Snippets serve navigation only. Keep full evidence intact.
    if len(q)<=145:return q
    match=max(rules[c][1].finditer(q),key=lambda m:len(m[0]),default=None)
    start=0 if match is None else max(0,match.start()-45)
    if start:start=q.rfind(' ',0,start)+1
    end=q.find(' ',start+118)
    return q[start:end if end!=-1 else None].strip()
def labels(v):
    if not v['present']:return '未定位'
    if len(v['evidence'])>1:return '多处合证'
    return '图像页转写' if v['evidence'][0]['source']=='image_transcription' else '原文或图表'
def mapping(d):
    mp=collections.defaultdict(dict)
    for r in table(d/'10_分页映射.csv'):mp[r['id']][int(r['legacy_page'])]=int(r['physical_page'])
    return mp
def write_all(repo,kit,plain):
    kit=Path(kit);repo=Path(repo);plain=Path(plain)
    here=kit/'fulltext'
    if here.resolve()!=SOURCE.resolve():
        shutil.copytree(SOURCE,here,dirs_exist_ok=True,ignore=shutil.ignore_patterns('__pycache__','.DS_Store'))
    data=kit/'data';data.mkdir(exist_ok=True,parents=True)
    with (here/'核验档案.jsonl').open(encoding='utf-8') as f:docs=[json.loads(l,object_pairs_hook=unique) for l in f]
    require([d['id'] for d in docs]==[f'article_{i:03d}' for i in range(1,244)],'article coverage')
    old={(z['paper_id'],z['component_id']):z for z in load_context()}
    require(len(old)==15795,'historical context')
    keys=set(rules);mp=mapping(here)
    src=load(T/'paper_sources_r4.json');cat=src['papers']
    records={};rows=[];frozen=[];review=[];controls=[];logs=[];short=[];changes=[];sample=[]
    tally=collections.Counter()
    for doc in docs:
        p=doc['id'];vs=doc['votes'];n=len(doc['pages']);z=records[p]={}
        require(set(vs)==keys,p)
        cat[p].update(title=doc['title'],catalog_title=doc['catalog_title'],pages=n)
        notes=' '.join(doc['operations'])
        log=dict(paper_id=p,title=doc['title'],reviewed=65,accept=[c for c in rules if vs[c]['present']],
            insufficient=[c for c in rules if not vs[c]['present']],note=notes,legacy=doc['legacy'],pages=doc['pages'])
        logs.append(log)
        subset=[c for c in rules if old[p,c]['round4']]
        if subset:short.append(dict(log,reviewed=len(subset),accept=[c for c in subset if vs[c]['present']],insufficient=[c for c in subset if not vs[c]['present']]))
        ctrl={'paper_id':p}
        for c in rules:
            w=vs[c];base=old[p,c];b=w['present'];prev=w['previous'];page_map=mp[p]
            require(type(b)==int and b in (0,1) and prev==base['present'] and bool(w['evidence'])==bool(b),(p,c))
            ev=[dict(t,scope='body_or_unresolved',evidence_ids=[]) for t in w['evidence']]
            reject=w['boundary'];ch=CHANGES[w['action']];reason=w['reason'];places=w['checked_pages']
            original=[dict(t,page=page_map[t['page']]) for t in base['evidence']]
            for t in ev:
                for before in original:
                    if t['quote']==before['quote'] and t['page']==before['page']:
                        t['evidence_ids']=before.get('evidence_ids',[])
            main=base['round4'];early=int(main and not base['previous'])
            for f in base['facts']:
                for item in f['refs']:
                    if item['page'] in page_map:item['page']=page_map[item['page']]
            r=dict(paper_id=p,component_id=c,present=b,previous=prev,change=ch,review='逐篇全文核验',flag='',reason=reason,
                   rechecked=base['rechecked'],evidence_type=labels(w),evidence=ev,lead_only=None,
                   hit_pages=sorted({page_map[j] for j in base['hit_pages']}),hits=base['hits'],facts=base['facts'],
                   method_links=base['method_links'],archive_hint=base['archive_hint'],archive_note=base['archive_note'],
                   related_archive=base['related_archive'],prior_stage=base['review'],round4=main,outside=1-main,
                   early_zero=early,specific_note=reason,context_pages=places,checked_pages=places,counter_evidence=reject)
            rows.append(r)
            if b:
                z[c]=dict(ev[0],support=ev[1:],signal=signal(c,ev[0]['quote']),basis='fulltext',rationale=reason,evidence_type=r['evidence_type'])
            rec={k:r[k] for k in ('paper_id','component_id','present','previous','change','review','flag','round4','outside','rechecked','reason','evidence_type','early_zero')}
            rec.update(evidence=quotes(ev),paper_context_pages=','.join(map(str,places)),rejection_context=quotes(reject),candidate_only='',
                       hit_pages=','.join(map(str,r['hit_pages'])),linked_facts=' '.join(f['id']for f in r['facts']),
                       method_links=' '.join(x['id']for x in r['method_links']),archive_hint=r['archive_hint'],archive_note=r['archive_note'])
            frozen.append(rec)
            t=dict(paper_id=p,title=doc['title'],component_id=c,previous=prev,present=b,change=ch,criterion=rules[c][0],
                note=notes,individual_note=reason,boundary=tracing[c][1],positive_evidence=quotes(ev),paper_context_pages=rec['paper_context_pages'],
                rejection_context=quotes(reject),original_quote=quotes(original),candidate_only='',link='../逐篇核验证据.html#'+p+'/'+c,
                round4=main,early_zero=early)
            review.append(t)
            if ch!='不变':
                changes.append(dict(paper_id=p,component_id=c,previous=prev,present=b,change=ch,review=r['review'],reason=reason,
                                    old_quotes=quotes(original),new_quotes=quotes(ev),checked_excerpts=quotes(reject)))
            if r['rechecked']:sample.append(dict(paper_id=p,component_id=c,present=b,reason=reason,quotes=quotes(ev)))
            if c in ('A3','C3','C5'):ctrl.update({c:b,c+'_reason':reason,c+'_quotes':quotes(ev)})
            tally[ch]+=1;tally[r['review']]+=1;tally[r['evidence_type']]+=1;tally['hits']+=r['hits']
            tally['support']+=max(0,len(ev)-1);tally['counter_spans']+=len(reject)
        controls.append(ctrl)
    src['n']['pages']=sum(s['pages'] for s in cat.values())
    dump(data/'paper_sources.json',src)
    dump(data/'source_hashes.json',{p:dict(pdf_text=sha(read(plain/(p+'.txt'))),layout_text=sha(read(repo/'literature/selected_no_model_adjustment/texts'/(p+'.txt')))) for p in records})
    require(len(short)==235 and len(logs)==243 and len(sample)==288,'reading log coverage')
    for label,docs1 in [('235',short),('243',logs)]:
        save(data/f'reading_log_{label}.jsonl',docs1)
        csvfile(data/f'reading_log_{label}.csv',[dict(paper_id=l['paper_id'],title=l['title'],reviewed=l['reviewed'],accepted=' '.join(l['accept']),
               insufficient=' '.join(l['insufficient']),notes=l['note'],context_only='\n'.join('p. '+j+' '+s for j,s in l['pages'].items()),legacy=l['legacy']) for l in docs1])
    save(data/'evidence_audit_243x65.jsonl',rows)
    for name,items in [('evidence_audit_243x65',frozen),('reviewed_12098',[t for t in review if t['round4']]),
                       ('recheck_9914_zeros',[t for t in review if t['early_zero']]),('recheck_9428_zeros',[t for t in review if not t['previous']]),
                       ('reviewed_288',sample),('changes',changes),('controls_243',controls)]:
        csvfile(data/(name+'.csv'),items)
    (data/'review_queue.csv').write_text('paper_id,component_id,present,check\n',encoding='utf-8-sig')
    tally.update(dict(prior_positive=sum(r['previous']for r in rows),prior_zero=sum(1-r['previous']for r in rows),reviewed=len(rows),
        original_12098=sum(r['round4']for r in rows),early_zero=sum(r['early_zero']for r in rows),outside=sum(r['outside']for r in rows),
        pages=src['n']['pages'],rechecked_positives=sum(t['present'] for t in sample)))
    summary=dict(tally,accepted_zero=tally['新增'],removed_one=tally['撤回'],amended_one=tally['改引'],flagged=0,
                 positive_spans=sum(len(r['evidence'])for r in rows),positive=sum(len(z)for z in records.values()))
    dump(data/'audit_counts.json',summary)
    cal={p:records[p]for p in load(T/'calibration.json')}
    W=stats(repo,kit,records)
    named=put_records(kit,records,W,cal)
    manuals(kit,W,records,cal,named)
    report.build(kit,W,rows,summary,records)
    view.build(kit,W,records)
    ledger.build(kit,W,rows,cat)
    import check
    result=check.main(repo,plain,kit)
    dump(data/'verification.json',result)
    print(json.dumps(result,ensure_ascii=False,indent=2))
