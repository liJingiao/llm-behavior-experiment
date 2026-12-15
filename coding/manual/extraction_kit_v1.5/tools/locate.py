"""Record every candidate page per rule including pages after the references. No labels here."""
import json,sys,hashlib,collections,re
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from screen import read,rules,neg,snippet,oper,sha
from validate import norm
def worker(args):
    p,path=args
    raw=read(path)
    pages=[norm(s) for s in raw.split('\f')]
    if not pages[-1]:pages.pop()
    index={}
    for c,(_,rule) in rules.items():
        hits={}
        for n,s in enumerate(pages,1):
            matches=list(rule.finditer(s))
            if not matches:continue
            locs=[]
            for m in matches:
                a,b,q=snippet(s,*m.span())
                if q not in s:continue
                locs.append((int(not neg.search(q))*4+int(bool(oper.search(q)))*2+int(len(m.group())>10),m.start(),m.end()))
            if locs:hits[n]=[len(matches),*max(locs,key=lambda t:t[0])]
        index[c]=hits
    return p,dict(sha256=sha(raw),pages=len(pages),hits=index)
if __name__=='__main__':
    pl,out=map(Path,sys.argv[1:3])
    with ProcessPoolExecutor(max_workers=5) as pool:
        z=dict(pool.map(worker,[(f'article_{i:03d}',pl/f'article_{i:03d}.txt') for i in range(1,244)]))
    out.write_text(json.dumps(z))
    print(len(z),sum(x['pages'] for x in z.values()),sum(sum(y[0] for h in x['hits'].values() for y in h.values()) for x in z.values()))
