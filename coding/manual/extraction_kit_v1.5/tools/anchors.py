"""Find paired source spans from reported methods/results. The shortlist is adjudicated separately."""
from pathlib import Path
import sys,re,json,collections
from screen import load,read,neg,snippet,oper
from validate import norm
T=Path(__file__).resolve().parent
def spec(name):
    for l in read(T/name).strip().splitlines():
        c,s=l.split('|',1); z,en=s.split('#',1)
        yield c,re.compile(z,re.I),en
actions={c:(z,re.compile(r'(?<![a-z])(?:'+en+')',re.I)) for c,z,en in spec('actions.txt')}
tracing={c:(z,s) for c,z,s in spec('tracing.txt')}
def sources(root,pl,p,raw=None):
    if raw is None:raw={'pdf_text':read(pl/(p+'.txt')),'layout_text':read(root/'literature/selected_no_model_adjustment/texts'/(p+'.txt'))}
    pages={s:['']+[norm(t) for t in x.split('\f')] for s,x in raw.items()}
    base=root/'analysis/literature_component_coverage/records'
    a=load(base/'extractions'/(p+'.json'))
    spans={}
    for x in a['evidence']:
        q=norm(x['quote']);n=x['page']
        if not q:continue
        for s,pg in pages.items():
            if type(n)==int and 0<n<len(pg) and q in pg[n]:
                spans[x['id']]=(s,n,q);break
    facts={f['id']:f for f in a['facts'] if f['epistemic_status'] in ('reported_method','reported_result')}
    return a,spans,facts,pages
def shortlist(root,pl,p):
    a,spans,facts,pages=sources(root,pl,p)
    out={}
    for c,(z,en) in actions.items():
        candidates=[]
        for f in facts.values():
            st=f['statement'];zm=z.search(st)
            if not zm or re.search(r'未(?:做|报告|检验|使用|进行|提供|见|能|给出|实施|说明|披露|设置|评估|验证|涉及|测量|分析|检查|列出)|不(?:代表|能认定|等于|涉及)|没有(?:报告|进行|给|做)',st[max(0,zm.start()-10):zm.end()]):continue
            for eid in f['evidence_ids']:
                if eid not in spans:continue
                s,n,q=spans[eid]
                hits=list(en.finditer(q))
                if not hits:continue
                for m in hits:
                    a,b,frag=snippet(q,*m.span())
                    if m.group() not in frag or len(frag)<38 or neg.search(frag):continue
                    if c=='F4':
                        fa=set(re.findall(r'(?i)\b(gpt|llama|claude|gemini|mistral|qwen|palm|bert|roberta|bloom|deepseek|vicuna|flan|gemma)',frag.lower()))
                        if len(fa)<2 and not re.search(r'(?i)(?:across|on|in|use|using|cover|from|include|spanning|to|for) (?:the |a )?(?:two|three|four|five|six|seven|eight|multiple|several|diverse|different|various|\d+) (?:\w+ ){0,2}(?:datasets|languages|domains|benchmarks|model families)|(?:not|may|limited|further|cannot).{0,20}generali[sz]',frag):continue
                    score=(bool(oper.search(frag))*3+int('we 'in frag.lower())+int('. 'in frag)+int(len(hits)>1)+min(len(m.group()),25)/25+int(len(q)<550)+int(f['category'] in ['controls_validation','analysis_findings'])-2*int('et al.' in frag)-len(f['evidence_ids'])/10)
                    candidates.append((score,dict(fact=f['id'],eid=eid,source=s,page=n,quote=frag,signal=m.group(),statement=st,match=zm.group(),score=score)))
        if candidates:out[c]=max(candidates,key=lambda x:x[0])[1]
    return out
if __name__=='__main__':
    root,pl,out=map(Path,sys.argv[1:4])
    arr={p:shortlist(root,pl,p)for p in [f'article_{i:03d}'for i in range(1,244)]}
    out.write_text(json.dumps(arr,ensure_ascii=False))
    print(collections.Counter(c for v in arr.values()for c in v))
