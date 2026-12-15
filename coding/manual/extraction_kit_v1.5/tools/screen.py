"""Locate author wording in the 243 development PDFs. Outputs provisional binary records.
Uses paper evidence locations for retrieval. Old ratings are never used to set presence.
"""
from pathlib import Path
import re, json, sys, collections, bisect, hashlib
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
folder=Path(__file__).resolve().parent
def read(p):return Path(p).read_text(encoding='utf-8-sig')
def load(p):return json.loads(read(p))
def norm(t):return ' '.join(t.split())
def sha(t):return hashlib.sha256(t.encode()).hexdigest()
rules={k:(d,re.compile(r'(?<![a-zA-Z])(?:'+pat.strip()+')',re.I)) for k,d,pat in (l.strip().split('|',2) for l in read(folder/'patterns.txt').splitlines() if l.strip())}
small=set('A6 B1 B3 B7 B8 B9 C6 D5 E2 E3 E7 G2 G3 G4 G6 J18'.split())
basic=set('A1 A2 A7 A8 G1'.split())
critical=set('A3 A4 A5 A9 A10 B4 B5 B6 C3 C5 D1 E4 E5 E6 F2 F3 F4 J2 J3 J4 J6 J7 J9 J10 J11 J12 J13 J15 J16 J17 J20'.split())
specific=set('B2 C1 C2 C4 D3 E1 F1 G5 J1 J5 J8 J14 J19'.split())
neg=re.compile(r'\b(?:future (?:work|research|studies?)|prior (?:work|studies)|previous (?:work|research|studies)|(?:we |this (?:study|work) )?(?:did not|does not|do not|cannot|could not|never|didn.t|should|would|might|plan to|aim to|could potentially|will) (?:\w+ ){0,4}(?:include|control|account|examine|consider|assess|apply|conduct|study|explore|analy[sz]e|compare|use|evaluate|perform|investigate|address|test|measure|cover|report|collect|incorporate)|beyond the scope|remains (?:an|a|to)|related work)\b',re.I)
oper=re.compile(r'\b(?:we (?:also |further |then |first |specifically |additionally |next |therefore |independently )?(?:use|used|obtain|measur|test|select|sample|build|defin|operationali|construct|check|ensur|assess|compar|conduct|find|found|evaluat|present|prompt|report|set|vary|fix|collect|ask|focus|examin|apply|inspect|compute|design|calculate|random|limit|mitigate|perform|assign|analy|employ|adopt|take|generate|follow|include|run|implement|consid|cho|observe|show|investigat|study|quantif|filter|remove|exclude)|our (?:analysis|experiments?|study|results?|setup|dataset|method|approach|task|evaluation|test|benchmark|design|work|models?|procedure)|(?:was|were|are|is) (?:also |then |randomly )?(?:asked|used|instructed|selected|assigned|calculated|presented|set|conducted|computed|measured|given|defined|generated|performed|sampled|evaluated|trained|collected|provided)|(?:table|figure|fig\.) \d)',re.I)
def snippet(t,i,j):
    left=t.rfind('. ',max(0,i-155),i)
    a=left+2 if left>=0 else t.find(' ',max(i-95,0),i)+1 if i>95 else 0
    if a==0 and i>130:a=i-90
    b=t.find('. ',j,j+190)
    if b<0:b=t.find(' ',j+95,j+160)
    else:b+=1
    if b<0:b=min(len(t),j+130)
    if b-a<56:a=max(0,a-45);b=min(len(t),b+70)
    return a,b,t[a:b].strip()
def match(pid,root,plain):
    cov=root/'analysis/literature_component_coverage/records'
    doc=load(cov/'extractions'/f'{pid}.json')
    ass=load(cov/'assessments'/f'{pid}.json')
    text=read(plain/f'{pid}.txt')
    pages=['']+[norm(x) for x in text.split('\f')]
    hists=read(root/'coding/results'/f'{pid}_coding.md')
    links=collections.defaultdict(set)
    for d in ass['demands']:
        if d['consolidation']['analysis_scope']!='in_scope' or not set(d['roles'])&{'actual_method','actual_control'}:continue
        for m in d['coverage']['core69']['mapped_components']:
            if m.get('relation_type')=='method_relation' and m['component_id'] in rules:
                for eid in (m.get('evidence_ids') or d['evidence_ids']):links[eid].add(m['component_id'])
    intervals=collections.defaultdict(list)
    for v in doc['evidence']:
        q=norm(v.get('quote',''));pg=v.get('page')
        if not q or not isinstance(pg,int) or not 0<pg<len(pages):continue
        i=pages[pg].find(q)
        if i>=0:intervals[pg].append((i,i+len(q),v['id'],links[v['id']]))
    anchors=collections.defaultdict(set)
    spans=collections.defaultdict(list)
    # Use evidence fields from all legacy rows (including zeros). No dependence on their grades.
    for ln in hists.splitlines():
        spl=ln.split('|')
        if len(spl)<6 or spl[1].strip() not in rules:continue
        c=spl[1].strip();ev=spl[4]
        if re.search('未见|未发现|未做|没有|不存在|无证据|未测试|未进行|不适用|未明确|没有报告|未报告',ev[:35]):continue
        for j in re.findall(r'(?:pp?\.?\s*|page[_ ]?|第)(\d{1,3})',ev,re.I):
            if 0<int(j)<len(pages):anchors[c].add(int(j))
        for q in re.findall(r'[A-Za-z][A-Za-z \-\d,/:]{12,}',ev):
            q=norm(q)
            if len(q)<14:continue
            for pg in sorted(anchors[c]):
                i=pages[pg].lower().find(q.lower())
                if i>=0:spans[c,pg].append((i,i+len(q)))
    results={};fallback={}
    inrefs=False
    collection=[]
    appendix=False
    for pg,t in enumerate(pages[1:],1):
        raw=text.split('\f')[pg-1]
        head=re.search(r'(?im)^\s*(?:\d+\.?\s+)?(?:references|bibliography)\s*$',raw)
        app=re.search(r'(?im)^\s*(?:appendi(?:x|ces)(?:\s+[A-Z])?|[A-Z](?:\.\d+)?[. ]{0,2}\s*(?:supplementary|additional|experimental details|prompt templates|appendix|further|implementation|dataset details|examples of|proofs?|more details|prompts?))\s*$',raw)
        if app and pg>1:appendix=True;inrefs=False
        if inrefs and (intervals[pg] or re.search(r'(?m)^[A-Z](?:\.\d+)?\.?\s+[A-Z][a-z]+ [a-zA-Z]+',raw)): inrefs=False;appendix=True
        if inrefs:continue
        if head: t=norm(raw[:head.start()]);inrefs=True
        if len(t)<24:continue
        collection.append((pg,t,'appendix' if appendix else 'body_or_unresolved'))
    for c,(label,rx) in rules.items():
        if c in small:continue
        best=-1
        for pg,t,scope in collection:
            for m in rx.finditer(t):
                i,j=m.span()
                a,b,q=snippet(t,i,j)
                if len(q)<22 or not re.search('[a-zA-Z]{3}',q):continue
                if neg.search(q) or re.search(r'\bin proceedings\b|et al\.\s*\(\d{4}\)\s+(?:show|find|investigat|introduc|propos)|arxiv preprint|©|all rights reserved|^references\b',q,re.I):continue
                if re.search(r'\b(?:failed to|does not|do not|did not|without|no evidence of|future work|not (?:yet )?been|doesn.t|lack of|absence of)\s+(?:\w+\s+){0,4}$',t[max(0,i-56):i],re.I) and c not in ('J13','J9','E6'):continue
                evid=[(x,z) for l,h,x,z in intervals[pg] if l<=i<h]
                direct=[x for x,z in evid if c in z]
                local=any(l<j+45 and h>i-45 for l,h in spans[c,pg])
                pgcue=pg in anchors[c]
                own=bool(oper.search(q))
                table=bool(re.search(r'\b(?:Table|Fig\.?|Figure) \d+',q))
                if c in ('J9','J10','J11','J12','J13','J15','J17','J20','J3','J4','J2','J1','D1','D3','B4','B6','E4','E6','F3','G5','A5') and re.search(r'\b(?:can |could |may |should |often |potential |known to |have been |would |might |such as |challenge of |concern|in future|future |hypothesiz|prior |recent work|studies have)\b',q,re.I) and not direct and not own:continue
                if c in ('A3','C3') and re.search('temperature|greedy decoding',m[0],re.I) and not (own or pgcue or direct or re.search(r'all (?:models|experiments|runs)',q,re.I)):continue
                if c=='C3' and re.fullmatch(r'we (?:keep|hold|fix)',m[0],re.I) and not re.search('constant|same|fixed|parameter|temperature|number|length|unchanged|setting',q,re.I):continue
                if c=='J11' and not re.search('we |prevent|construct|test for|check|detect|overlap|cut.off|decontaminat|designed|newly|generated',q,re.I):continue
                if c=='J16' and re.search('human (?:participants|preferences|subjects)',m[0],re.I) and not re.search('compare|comparis|baseline|align|matching|contrast|behavior|simulate|imitat|humans and|human and|versus|alongside|human performance',q,re.I) and not direct:continue
                if c=='B5' and not ('main effect' in q.lower() or 'marginal' in q.lower() or 'B4' in results):continue
                if c in ('J3','J4','J12','J15','J17','J20','E6','F2') and not (own or direct or local or evid and pgcue):continue
                if c in ('A5','B6') and re.search('interaction(s| between) (?:human|llm|the (?:user|agent|model)|agents|people|models|individuals|players)',q,re.I) and not re.search('significant|statistical|regression|interaction (?:term|effect)',q,re.I):continue
                if c in ('A9','F4') and re.search(r'(?i)(gpt|llama|qwen|claude)',m[0]) and len(set(re.findall('llama|gpt|qwen|claude|gemini|mistral|bert',q.lower())))<2:continue
                if c=='A8' and not re.search(r'\d|two|three|four|five|six|seven|eight|nine|ten|ranging|with and without|zero.shot|llama|claude|qwen',q,re.I):continue
                score=5*bool(direct)+3.5*local+2.7*own+2.1*bool(evid)+1.7*pgcue+0.6*table+min(len(m[0]),65)/65
                if re.search(r'\bet al\.|proposed by|introduced by|\(\d{4}\)|e\.g\.,',q,re.I):score-=1.1
                if len(q.split())<7 or len(re.findall('[a-zA-Z]{3}',q))<5:score-=2
                if c in ('A3','C3') and re.search(r'we (?:fix|hold|keep)|across all|all (?:experiments|models)|same (?:set|prompt|question|hyperparameters?)|held constant|kept constant|identical',m[0],re.I):score+=1.3
                if c=='A7' and re.search(r'we (?:define|operationali|ask|instruct|prompt|measure)|task (?:consists|requires|is to|involves)|considered|marked',m[0],re.I):score+=2
                if c=='G1' and re.search(r'averag|per |percentage|proportion|fraction|number',m[0],re.I):score+=1.4
                if c=='A2' and re.search('we |measure|score|fraction|percentage|proportion',m[0],re.I):score+=2
                if score<=best:continue
                if not (direct or local or own or evid and pgcue or table and pgcue):continue
                threshold=2.7 if c in basic else 3.1 if c in specific else 4.0
                if score<threshold:continue
                if c in critical and not(own or direct or local or pgcue and evid):continue
                best=score
                results[c]=dict(page=pg,quote=q,signal=m[0],evidence_ids=direct or [x for x,z in evid][:3],scope=scope,
                            source='pdf_text',basis='method_link' if direct else 'located_quote' if local else 'study_context',
                            offset=t.index(q,max(0,a-2)),rationale=label)
    return pid,results
def task(args):return match(*args)
if __name__=='__main__':
    root,plain,out=map(lambda p:Path(p).resolve(),sys.argv[1:4])
    with ProcessPoolExecutor(max_workers=5) as ex:
        result=dict(ex.map(task,[(f'article_{i:03d}',root,plain) for i in range(1,244)]))
    out.write_text(json.dumps(result,ensure_ascii=False,indent=1))
    print('screened',len(result),sum(len(v) for v in result.values()))

