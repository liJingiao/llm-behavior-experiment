"""Second pass over every paper and every component. Only the development corpus is read."""
import json,csv,re,collections,hashlib,sys,copy
from pathlib import Path
from screen import rules,read,load,sha,oper,neg,snippet
from anchors import sources,tracing,shortlist,T
from validate import norm
from build import csvfile,dump,text,md
P=[f'article_{i:03d}' for i in range(1,244)]
def num(i):return f'article_{int(i):03d}'
def clean(s):
    s=norm(s)
    s=re.sub(r'[,，。；;\s]*(?:(?:因此|故|从而|所以|据此)(?:为|评|给|按|判|记|取|定|赋)?|评为|给分|取值|编码为|判为|记为|该项为|按标准为|评分|只能给|按规则|分值为)\s*(?:0\.5|0|1|NA)(?:分|档)?[。,.，；; ]*$', '',s)
    s=re.sub(r'([。；;]|^)\s*(?:0\.5|NA|0|1)(?:分)?[。；;,. ]*$',r'\1',s)
    if s in ['','—','-','/','NA','N/A','同上','同上。','无','无。']:return ''
    s=re.sub(r'(?:故|因此|所以|因而|据此|本项|这里|保守)?(?:判为?|给|补记|定为?|记为?|记作|编码为?|计为?|评为?|编码值为?|打分为?)\s*(?:0\.5|0|1|NA|N/A)(?:分)?(?:[。.,，； ]|$).*','',s,flags=re.I)
    if re.search(r'0\.5\s*分|(?:给分|得分为|赋分|评分为|原编码文件漏列|评分标准为|补记|建议记|只给半分|记半分|评分档|按量表记)',s):return ''
    return s.strip(' ;；，')
def ref(obj):
    return {k:obj[k] for k in ['page','source','quote','line_start','line_end','scope','evidence_ids'] if k in obj}
def scope(pid,txt,n):
    pref='\f'.join(txt.split('\f')[:n])
    if re.search(r'(?im)^(?:appendix(?: [a-zA-Z])?|appendices|supplementary (?:material|information))[ \t]*$',pref):return 'appendix'
    return 'body_or_unresolved'
def lineparts(p,raw,idx):
    l,h,why,*opts=idx
    s='layout_text' if opts and opts[0]=='layout' else 'pdf_text'
    t=raw[s];ls=t.split('\n')
    assert 0<l<=h<=len(ls),(p,idx)
    pg=1+'\n'.join(ls[:l-1]).count('\f')
    arr=[]
    for n,q in enumerate('\n'.join(ls[l-1:h]).split('\f'),pg):
        q=norm(q)
        if not q:continue
        r=dict(page=n,source=s,quote=q,scope=scope(p,t,n),evidence_ids=[])
        if '\f' not in '\n'.join(ls[l-1:h]).strip():r.update(line_start=l,line_end=h)
        arr.append(r)
    assert arr,(p,idx)
    return arr
def token(c,q):
    m=max(rules[c][1].finditer(q),key=lambda m:len(m[0]),default=None)
    if m:
        l=q.rfind(' ',0,max(0,m.start()-9))+1
        h=q.find(' ',max(m.end(),m.start()+35))
        return q[l:h if h>=0 else len(q)].strip()
    return q[:105].strip()
def picklinks(root,p):
    x=load(root/'analysis/literature_component_coverage/records/assessments'/(p+'.json'))
    all_links=collections.defaultdict(list)
    for d in x['demands']:
        if d['consolidation']['analysis_scope']!='in_scope' or not set(d['roles'])&{'actual_method','actual_control'}:continue
        for m in d['coverage']['core69']['mapped_components']:
            if m['relation_type']!='method_relation':continue
            c=m['component_id']
            all_links[c].append({'id':d['id'],'method':d['label'],'evidence':m['evidence_ids'] or d['evidence_ids'],'facts':d['fact_ids']})
    return all_links
def edits():
    all_edits={p:{} for p in P}
    for f in ('technical','controls','design','order','versions','effects','measures','safeguards','validity','threats','behavior','final_ae','final_fg','final_j'):
        for p,r in load(T/(f+'.json')).items():
            for c,v in r.items():
                assert c in rules and v and (isinstance(v[0],list) or len(v)>=3),(p,c,v)
                all_edits[p][c]=v
    for l in read(T/'target.txt').splitlines():
        if not l.strip():continue
        i,cs,ranges,why=l.split(maxsplit=3)
        vals=[[*map(int,t.split('-')),why] for t in ranges.split(',')]
        for c in cs.split(','):all_edits[num(i)][c]=vals[0] if len(vals)==1 else vals
    return all_edits
def approved():
    d=collections.defaultdict(dict)
    for g in read(T/'decisions.txt').splitlines():
        if not g.strip():continue
        c,cs,*ids=g.split()
        for i in ids:
            for key in cs.split(','):d[num(i)][key]=c
    return d
def set_citations(p,c,ed,base,raw,cal):
    if not isinstance(ed[0],list):ed=[ed]
    if ed[0][:2]==[0,0]:return None,ed[0][2]
    reason=' '.join(dict.fromkeys(x[2] for x in ed))
    if ed[0][:2]==[0,1]:
        assert base,(p,c,ed)
        obj=copy.deepcopy(base)
    else:
        ls=[q for ix in ed for q in lineparts(p,raw,ix)]
        lead=next((x for x in ls if len(x['quote'])>=24 and re.search('[a-zA-Z]',x['quote'])),ls[0])
        obj={**lead,'support':[x for x in ls if x!=lead],'signal':token(c,lead['quote'])}
    obj.update(rationale=reason,basis='calibration' if p in cal else 'curated')
    return obj,''
def verifyspan(x,spans):
    q=x['quote'];n=x['page']
    return [i for i,(s,j,t) in spans.items() if n==j and (q in t or t in q or len(q)>70 and any(q[l:l+60] in t for l in range(0,len(q)-59,35)))]
def align(c,obj,facts,spans,pages,direct):
    # Match a passage to an independent factual description. The description is never used as a quotation.
    ids=set()
    for x in [obj]+obj.get('support',[]):
        x['evidence_ids']=verifyspan(x,spans)
        ids.update(x['evidence_ids'])
    good=[]
    for f in facts.values():
        overlap=ids.intersection(f['evidence_ids'])
        if not overlap:continue
        if tracing[c][0].search(f['statement']) or any(f['id'] in d['facts'] for d in direct):
            good.append(f['id'])
    return good
def fact_support(p,c,fs,spans,raw,links,lead):
    # A complementary anchor is selected only for the same design dimension. Raw passages stay available.
    groups={'A1':['units_comparison','conditions_procedure'],'A2':['outputs_scoring'],'A7':['question_construct','outputs_scoring'],'A8':['units_comparison','conditions_procedure'],'G1':['outputs_scoring','units_comparison']}
    if c not in groups:return
    search={'A1':r'\b(?:compar\w+|across|vary\w*|variants|conditions|different|versus|vs\.|both|two (?:models|groups|types)|interventions)\b',
        'A2':r'\b(?:accurac\w*|metric\w*|ratio|scores?|probabilit\w*|proportion|percentage|frequency|measure\w*|calculated?|correctness)\b',
        'A7':r'\b(?:defined?|measur\w*|evaluat\w*|assess\w*|quantif\w*|ask\w*|operationa\w*|instruct\w*|participants?|task|scor\w+|classif\w+)\b',
        'A8':r'\b(?:two|three|four|five|six|seven|eight|conditions|GPT[- .]?\d|llama|claude|levels|ranging|with and without)\b',
        'G1':r'\b(?:per|each|across|averag\w*|proportion|ratio|fraction|percentage|mean)\b'}
    candidates=[]
    for fid,f in fs.items():
        if f['category'] not in groups[c] or not tracing[c][0].search(f['statement']):continue
        for i in f['evidence_ids']:
            if i not in spans or i in lead['evidence_ids']:continue
            s,n,q=spans[i]
            for m in re.finditer(search[c],q,re.I):
                a,b,t=snippet(q,*m.span())
                if neg.search(t) or len(t)<65 or t in lead['quote'] or lead['quote'] in t:continue
                score=3*int(any(i in d['evidence'] for d in links))+int(oper.search(t)!=None)+int(len(q)<550)+int(f['category']==groups[c][0])+int('we ' in t.lower())-2*int('et al.' in t)
                if score>=4:candidates.append((score,fid,i,dict(page=n,quote=t,source=s,evidence_ids=[i],scope=scope(p,raw[s],n))))
    if candidates:return max(candidates,key=lambda v:v[0])
def page_clue(hits,pages):
    if not hits:return None
    k=max(hits,key=lambda k:(hits[k][1],hits[k][0]))
    cnt,score,l,h=hits[k]
    _,_,q=snippet(pages['pdf_text'][int(k)],l,h)
    return dict(page=int(k),source='pdf_text',quote=q)
def archival(hist,p,c):
    v=hist[p,c];q=clean(v['证据位置/引文']);m=clean(v['备注'])
    if re.search(r'(?<![0-9])0[.]5(?![0-9])',m):m=''
    if re.search(r'(记|评|赋|给|故|编码|判|标为|分值).{0,3}0[.]5',q):q=''
    # Keep context distinct from occurrence labels. Legacy grades are not read.
    return q,m
def collect(root,plain,kit,records,cal,locations):
    data=kit/'data';H=collections.Counter();changes=[];all_rows=[];flags=[];summary={};labels=load(T/'definitions.json')
    hist={(d['文章编号'],d['组件ID']):d for d in csv.DictReader(read(root/'coding/results/coding_long.csv').splitlines(keepends=True))}
    assert len(hist)==243*69 and set(tracing)==set(rules)
    last=set(tuple(t) for t in load(T/'final_candidates.json'))
    assert len(last)==288 and last=={(p,c) for k in ['final_ae','final_fg','final_j'] for p,ds in load(T/(k+'.json')).items() for c in ds}
    before=copy.deepcopy(records);patch=edits();appr=approved();cat={};side={}
    for p in P:
        raw={'pdf_text':read(plain/(p+'.txt')),'layout_text':read(root/'literature/selected_no_model_adjustment/texts'/(p+'.txt'))}
        z=records[p];loc=locations[p]
        assert loc['sha256']==sha(raw['pdf_text']) and set(loc['hits'])==set(rules)
        a,spans,fs,pages=sources(root,plain,p,raw)
        direct=picklinks(root,p)
        candidates=shortlist(root,plain,p)
        cat[p]=dict(title=hist[p,'A1']['题名'],pages=loc['pages'],units=len(a['units']),facts=len(a['facts']),reported=len(fs),evidence=len(a['evidence']),located=len(spans),hashes={k:sha(read(root/'analysis/literature_component_coverage/records'/k/(p+'.json'))) for k in ('extractions','assessments')})
        for c in rules:
            original=before[p].get(c);obj=copy.deepcopy(original);hit=loc['hits'][c];manual=c in patch[p];why=''
            guide=tracing[c][1]; q,m=archival(hist,p,c)
            ln=direct[c]; legacy=[(x,archival(hist,p,x)[0]) for x in {'B2':['B10'],'C2':['C7'],'D3':['D4','D2'],'J7':['D2'],'J9':['D2'],'J20':['D2'],'C5':['D2'],'G5':['D2']}.get(c,[]) if archival(hist,p,x)[0]]
            statement='';support_fids=[]
            if manual:
                obj,why=set_citations(p,c,patch[p][c],original,raw,cal)
            elif c in appr[p] and not obj:
                ac=appr[p][c];selected=candidates[ac]
                statement=selected['statement']
                obj={k:selected[k] for k in ('page','source','quote','signal')}
                obj.update(scope=scope(p,raw[obj['source']],obj['page']),basis='calibration' if p in cal else 'curated',rationale=statement,evidence_ids=[selected['eid']])
                manual=True
            changed=int(bool(obj))-int(bool(original))
            auto=bool(obj and obj['basis'] not in ('calibration','curated'))
            reviewed=manual or p in cal or bool(original and original['basis']=='curated')
            fids=[i for i,f in fs.items() if tracing[c][0].search(f['statement'])]
            d_fids=list(dict.fromkeys(i for d in ln for i in d['facts'] if i in fs))
            if obj:
                support_fids=align(c,obj,fs,spans,pages,ln)
                if auto and (not support_fids or c=='A7'):
                    supplement=fact_support(p,c,fs,spans,raw,ln,obj)
                    if supplement:
                        score,fid,eid,anchor=supplement
                        if (not support_fids and score>=5) or re.search(r'(?i)prior work|previous work|have exploited|introduced by|related work',obj['quote']):
                            obj={**anchor,'signal':token(c,anchor['quote']),'basis':'method_link','rationale':rules[c][0]}
                            support_fids=[fid]
                        else:
                            obj.setdefault('support',[]).append(anchor);support_fids.append(fid)
                obj['fact_ids']=list(dict.fromkeys(support_fids))
                if auto and support_fids:obj['rationale']=rules[c][0]+' 对照本篇记录　'+fs[support_fids[0]]['statement']
                if auto and not support_fids:obj['rationale']=rules[c][0]+' '+guide
                if c in ('A3','C3') and manual:
                    prefix='受控因素及比较范围' if c=='A3' else '跨条件恒定的做法'
                    obj['rationale']=prefix+'　'+obj['rationale']
                is_struct=c in ('A3','C3','B2','B4','C2','B3','A5','B6','A9','A10','J14') or bool(re.search('表格|行列|矩阵|表中|列出|交叉|一一对应',obj['rationale']))
                kind='多处合证' if obj.get('support') and not auto else '操作或结构' if is_struct else '原文叙述'
                obj.update(evidence_type=kind)
                z[c]=obj
                why=obj['rationale']
                H['support']+=len(obj.get('support',[]))
                H['aligned']+=int(bool(support_fids))
                H[kind]+=1
            else:
                z.pop(c,None)
                kind='未定位'
                if not why:why=('有候选，尚未确认。' if (ln or fids or hit or q) else '未发现符合判据的实施证据。')+guide
            lead_ids=list(dict.fromkeys(support_fids+d_fids+fids))
            clues=[];cand=None
            for i in lead_ids[:3]:
                f=fs[i]
                refs=[dict(id=e,page=spans[e][1]) for e in f['evidence_ids'] if e in spans]
                clues.append(dict(id=i,statement=f['statement'],units=f['unit_ids'],refs=refs))
            if not obj:
                if c in candidates:
                    cand=ref(candidates[c])
                elif original:cand=ref(original)
                elif hit:cand=page_clue(hit,pages)
                elif clues:
                    ix=next((v['id'] for f in clues for v in f['refs']),None)
                    if ix:
                        s,n,t=spans[ix];cand=dict(page=n,source=s,quote=t[:290])
            ch='新增' if changed==1 else '撤回' if changed==-1 else '改引' if obj and obj['quote']!=original['quote'] else '不变'
            urgent=not reviewed and not obj and bool(ln or c in candidates or (q and hit and fids))
            stage='逐项回查' if reviewed else '自动对照'
            flag=('有待排查的漏项' if urgent else '正例语义待核' if auto else '')
            row=dict(paper_id=p,component_id=c,present=int(bool(obj)),previous=int(bool(original)),change=ch,review=stage,flag=flag,reason=why,rechecked=int((p,c) in last),
                    evidence_type=kind,evidence=[ref(x) for x in [obj]+obj.get('support',[])] if obj else [],
                    lead_only=cand,hit_pages=sorted(map(int,hit)),hits=sum(x[0] for x in hit.values()),facts=clues,method_links=ln,archive_hint=q,archive_note=m,related_archive=legacy)
            all_rows.append(row);H[stage]+=1;H[ch]+=1
            H['hits']+=row['hits'];H['flagged']+=int(bool(flag))
            if ch in ('新增','撤回','改引'):changes.append(dict(paper_id=p,component_id=c,previous=row['previous'],present=row['present'],change=ch,reason=why,old_page=original['page'] if original else '',old_quote=original['quote'] if original else '',new_page=obj['page'] if obj else '',new_quote=obj['quote'] if obj else ''))
            if flag:flags.append(dict(paper_id=p,component_id=c,present=row['present'],check=flag,source_pages=','.join(str(x['page']) for x in row['evidence']) or ','.join(map(str,row['hit_pages'])),evidence_or_candidate=(obj or cand or {}).get('quote',''),check_rule=guide))
        records[p]={c:z[c] for c in rules if c in z}
    cat_stat={k:sum(x[k] for x in cat.values()) for k in ['pages','units','facts','reported','evidence','located']}
    dump(data/'paper_sources.json',{'papers':cat,'n':cat_stat,'coding_sha256':sha(read(root/'coding/results/coding_long.csv'))})
    csvfile(data/'changes.csv',changes);csvfile(data/'review_queue.csv',flags)
    with open(data/'evidence_audit_243x65.jsonl','w',encoding='utf-8') as g:
        for d in all_rows:g.write(json.dumps(d,ensure_ascii=False,separators=(',',':'))+'\n')
    csvfile(data/'evidence_audit_243x65.csv',[{**{k:d[k] for k in ('paper_id','component_id','present','previous','change','review','flag','rechecked','reason','evidence_type')},
            'evidence':'\n'.join('p. '+str(x['page'])+' '+x['quote'] for x in d['evidence']),'candidate_only':('p. '+str(d['lead_only']['page'])+' '+d['lead_only']['quote']) if d['lead_only'] else '',
            'hit_pages':','.join(map(str,d['hit_pages'])),'linked_facts':' '.join(x['id'] for x in d['facts']),'method_links':' '.join(x['id'] for x in d['method_links']),'archive_hint':d['archive_hint'],'archive_note':d['archive_note']} for d in all_rows])
    final=[x for x in all_rows if x['rechecked']]
    csvfile(data/'reviewed_288.csv',[dict(paper_id=v['paper_id'],component_id=v['component_id'],present=v['present'],reason=v['reason'],quotes=' '.join('p. '+str(e['page'])+' '+e['quote'] for e in v['evidence']))for v in final])
    stats=dict(H,**cat_stat,rechecked_positives=sum(v['present'] for v in final))
    dump(data/'audit_counts.json',stats)
    print(stats)
    return all_rows,cat,stats
