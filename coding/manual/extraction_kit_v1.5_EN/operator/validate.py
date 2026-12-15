"""Validate one paper's binary extraction against exact source text.
python3 validate.py record.json paper.txt  (run from the directory of this script)
Text pages are separated by form feeds, as in pdftotext. Page numbers start at 1.
"""
import json, re, sys
from pathlib import Path
CODES={f'{s}{i}' for s,n in zip('ABCDEFGJ',[10,9,6,5,7,4,6,20]) for i in range(1,n+1)}-{'D2','D4'}
def norm(s):return ' '.join(re.sub(r'[\x00-\x08\x0e-\x1f\x7f]','',s).split())
def require(ok,msg):
    if not ok:raise ValueError(msg)
def unique(kvs):
    d={}
    for k,v in kvs:
        require(k not in d,'duplicate field '+k);d[k]=v
    return d
def schema():
    string={'type':'string','minLength':1,'pattern':r'\S'}
    def obj(fields):
        return dict(type='object',properties=fields,required=list(fields),additionalProperties=False)
    hit=obj({'page':{'type':'integer','minimum':1},'scope':{'enum':['main','appendix','local_check','followup_preparation','body_or_unresolved']},'kind':{'enum':['text','table','figure']},'location':string,'quote':string,'rationale':string})
    yes=obj({'present':{'const':1},'evidence':{'type':'array','minItems':1,'items':{'$ref':'#/$defs/evidence'}}})
    no=obj({'present':{'const':0},'reason':{'enum':['not_found','discussion_only','insufficient_evidence','out_of_scope']}})
    s=obj({'paper_id':string,'components':obj({c:{'$ref':'#/$defs/record'} for c in sorted(CODES)}),'outside_vocabulary_methods':{'type':'array','items':string}})
    s.update({'$schema':'https://json-schema.org/draft/2020-12/schema','$defs':{'record':{'oneOf':[yes,no]},'evidence':hit}})
    return s
def validate(d,raw):
    s=schema(); defs=s['$defs']
    require(type(d)==dict and set(d)==set(s['required']),'wrong top-level fields')
    def string(v):return type(v)==str and bool(v.strip())
    require(string(d['paper_id']),'missing paper ID')
    require(isinstance(d['outside_vocabulary_methods'],list) and all(map(string,d['outside_vocabulary_methods'])),'outside method list')
    require(type(d['components'])==dict and set(d['components'])==CODES,'need exactly the 65 current IDs')
    pages=[norm(s) for s in raw.split('\f')]
    n=0
    for c,r in d['components'].items():
        require(type(r)==dict and type(r.get('present'))==int and r['present'] in (0,1),c+' requires integer 0 or 1')
        if not r['present']:
            require(set(r)=={'present','reason'} and r['reason'] in defs['record']['oneOf'][1]['properties']['reason']['enum'],c+' invalid zero')
            continue
        require(set(r)=={'present','evidence'} and type(r['evidence'])==list and r['evidence'],c+' missing evidence')
        n+=1
        for e in r['evidence']:
            require(type(e)==dict and set(e)==set(defs['evidence']['required']),c+' invalid evidence fields')
            require(all(string(e[k]) for k in ('location','quote','rationale')),c+' incomplete evidence')
            for k in ('scope','kind'):require(e[k] in defs['evidence']['properties'][k]['enum'],c+' '+k)
            p=e['page'];q=norm(e['quote'])
            require(type(p)==int and 1<=p<=len(pages) and q and q in pages[p-1],c+' quote not found on stated page')
    return n
if __name__=='__main__':
    d=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8-sig'),object_pairs_hook=unique)
    print(json.dumps({'paper_id':d['paper_id'],'present':validate(d,Path(sys.argv[2]).read_text(encoding='utf-8-sig')),'checked':len(CODES)}))

