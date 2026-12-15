"""Apply explicit paper-by-paper votes and verify coverage, never infer a vote from a search."""
import json,collections,csv,copy,sys
from pathlib import Path
import build,audit
from build import text,csvfile,dump
from screen import read,load,rules
from anchors import tracing,T
from parse_notes import parse
def save(path,objs):
 with open(path,'w',encoding='utf-8') as g:
  for v in objs:g.write(json.dumps(v,ensure_ascii=False,separators=(',',':'))+'\n')
def quotes(es):
 return '\n'.join('p. '+str(z['page'])+' '+z['quote'] for z in es)
def revise(root,plain,kit,records,base,cat):
 data=kit/'data'; old=collections.defaultdict(dict)
 for v in base:old[int(v['paper_id'][-3:])][v['component_id']]=v
 notes,ed,extra=parse(sorted(T.glob('votes_?.txt'))+sorted(T.glob('extra_*.txt')),old)
 assert len(notes)==235 and len(base)==15795
 out=[];logs=[];changes=[];stat=collections.Counter();controls=[];review=[];neg=[];frozen=[]
 for i,votes in old.items():
  p=audit.num(i)
  raw={'pdf_text':read(plain/(p+'.txt')),'layout_text':read(root/'literature/selected_no_model_adjustment/texts'/(p+'.txt'))}
  def refs(q):
   return [e for a in q for e in audit.lineparts(p,raw,a)]
  z=records[p];log=None
  if i in notes:
   Y,N,q,r=notes[i]
   assert Y|N=={c for c,v in votes.items()if v['review']=='自动对照'},p
   context=refs(q)
   assert len(context)>=2 and r,(p,r)
   log=dict(paper_id=p,title=cat[p]['title'],reviewed=len(Y|N),accept=[c for c in rules if c in Y],insufficient=[c for c in rules if c in N],note=r,context=context)
   logs.append(log)
  for c,old_v in votes.items():
   v=copy.deepcopy(old_v);op=v['present'];oldquotes=quotes(v['evidence'])
   current=v['review']=='自动对照';addendum=(i,c)in extra;delta=(extra if addendum else ed).get((i,c))
   assert not(current and addendum)
   v.update(previous=op,prior_stage=v['review'],round4=int(current),outside=int(addendum),flag='',change='不变',specific_note='',context_pages=[],counter_evidence=[])
   if current or addendum:
    k=int(c in Y) if current else delta[0]
    v.update(review='原文复核' if current else '范围外补核',present=k,context_pages=sorted({e['page']for e in context}))
    if op!=k:
     assert delta,(i,c)
     v['change']='新增' if k else '撤回'
    elif k and delta:v['change']='改引'
    if delta:
     assert k==delta[0],(p,c)
     v['specific_note']=delta[2]
    if k:
     if delta:
      idx=[x[:2]+[delta[2]]+x[3:] for x in delta[1]]
      item,_=audit.set_citations(p,c,idx,z.get(c),raw,{})
      item['evidence_type']='多处合证' if item['support'] else '操作或结构'
      z[c]=item
     else:
      assert op and c in z
      item=z[c]
      item['rationale']=rules[c][0]+' 本篇核查　'+r
     item['basis']='readback' if current else 'curated'
     v.update(lead_only=None,reason=item['rationale'],evidence_type=item['evidence_type'],evidence=[audit.ref(a) for a in [item]+item.get('support',[])])
    else:
     if op:v['lead_only']=v['evidence'][0]
     z.pop(c,None)
     v.update(evidence=[],evidence_type='未定位')
     if delta:
      v['counter_evidence']=refs(delta[1])
      v['reason']=delta[2]+' 复核边界　'+tracing[c][1]
     else:
      v['reason']='本篇核查　'+r+' 该项未找到足够实施证据。核对条件　'+tracing[c][1]
   if v['change']!='不变':
    changes.append(dict(paper_id=p,component_id=c,previous=op,present=v['present'],change=v['change'],review=v['review'],reason=v['reason'],old_quotes=oldquotes,new_quotes=quotes(v['evidence']),checked_excerpts=quotes(v['counter_evidence'])))
   if v['present']:stat['support']+=len(v['evidence'])-1
   for f in ('review','change','evidence_type'):stat[v[f]]+=1
   stat['hits']+=v['hits']
   s={**{t:v[t] for t in ('paper_id','component_id','present','previous','change','review','flag','round4','outside','rechecked','reason','evidence_type')},
     'evidence':quotes(v['evidence']),'paper_context_pages':','.join(map(str,v['context_pages'])),'rejection_context':quotes(v['counter_evidence']),
     'candidate_only':quotes([v['lead_only']]) if v['lead_only'] else '','hit_pages':','.join(map(str,v['hit_pages'])),
     'linked_facts':' '.join(x['id'] for x in v['facts']),'method_links':' '.join(x['id'] for x in v['method_links']),'archive_hint':v['archive_hint'],'archive_note':v['archive_note']}
   frozen.append(s)
   if current:
    t=dict(paper_id=p,title=cat[p]['title'],component_id=c,previous=op,present=v['present'],change=v['change'],criterion=rules[c][0],note=r,individual_note=v['specific_note'],boundary=tracing[c][1],positive_evidence=s['evidence'],paper_context_pages=s['paper_context_pages'],rejection_context=s['rejection_context'],original_quote=oldquotes,candidate_only=s['candidate_only'],link='../逐篇核验证据.html#'+p+'/'+c)
    review.append(t)
    if not op:neg.append(t)
   out.append(v)
  records[p]={c:z[c] for c in rules if c in z}
  control={'paper_id':p}
  for c in ('A3','C3','C5'):
   rec=next(v for v in out[-65:] if v['component_id']==c)
   control.update({c:rec['present'],c+'_reason':rec['reason'],c+'_quotes':quotes(rec['evidence'])})
  controls.append(control)
 assert len(review)==12098 and len(neg)==9914 and len(logs)==235
 assert sum(x['previous']for x in out)==5217 and all(v['review']!='自动对照'for v in out)
 stat.update({'prior_positive':5217,'flagged':0,'reviewed':len(review),'prior_zero':len(neg),'prior_one':len(review)-len(neg),'accepted_zero':sum(x['present']for x in neg),'removed_one':sum(1 for x in review if x['change']=='撤回'),'amended_one':sum(1 for x in review if x['change']=='改引'),'outside':len(extra),'rechecked_positives':sum(v['present'] for v in out if v['rechecked']),'contexts':sum(len(l['context'])for l in logs)})
 save(data/'reading_log_235.jsonl',logs)
 csvfile(data/'reading_log_235.csv',[dict(paper_id=l['paper_id'],title=l['title'],reviewed=l['reviewed'],accepted=' '.join(l['accept']),insufficient=' '.join(l['insufficient']),notes=l['note'],context_only=quotes(l['context'])) for l in logs])
 save(data/'evidence_audit_243x65.jsonl',out)
 csvfile(data/'evidence_audit_243x65.csv',frozen)
 csvfile(data/'reviewed_12098.csv',review)
 csvfile(data/'recheck_9914_zeros.csv',neg)
 csvfile(data/'changes.csv',changes)
 csvfile(data/'controls_243.csv',controls)
 csvfile(data/'reviewed_288.csv',[dict(paper_id=v['paper_id'],component_id=v['component_id'],present=v['present'],reason=v['reason'],quotes=quotes(v['evidence']))for v in out if v['rechecked']])
 with (data/'review_queue.csv').open('w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerow(['paper_id','component_id','present','check'])
 dump(data/'audit_counts.json',dict(stat))
 print('R4',stat)
 return out,stat
def finish(root,plain,kit,records,cal,base,cat):
 import ledger,view,report
 data=kit/'data'
 rows,s=revise(root,plain,kit,records,base,cat)
 cal={p:records[p] for p in cal}
 W=build.stats(root,kit,records)
 named=build.put_records(kit,records,W,cal)
 build.manuals(kit,W,records,cal,named)
 view.build(kit,W,records)
 ledger.build(kit,W,rows,cat)
 report.build(kit,W,rows,s,records)
 import check
 dump(data/'verification.json',check.main(root,plain,kit))
if __name__=='__main__':
 root,plain,prev,kit=map(Path,sys.argv[1:])
 data=prev/'data';records={p:{} for p in audit.P}
 for x in map(json.loads,open(data/'expressions_243.jsonl')):
  p=x.pop('paper_id');c=x.pop('component_id');assert x.pop('present')==1;records[p][c]=x
 finish(root,plain,kit,records,load(T/'calibration.json'),list(map(json.loads,open(data/'evidence_audit_243x65.jsonl'))),load(data/'paper_sources.json')['papers'])
