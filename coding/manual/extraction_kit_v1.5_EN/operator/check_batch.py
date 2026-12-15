"""Validate exact source matches, IDs and optional review logs. Python 3.10+, offline."""
import argparse,csv,hashlib,json,sys
from pathlib import Path
from validate import validate, require, unique, norm, CODES
ORDER=[s+str(i) for s,n in zip('ABCDEFGJ',(10,9,6,5,7,4,6,20)) for i in range(1,n+1) if s+str(i) in CODES]
def read(p):return p.read_text(encoding='utf-8-sig')
def load(p):return json.loads(read(p),object_pairs_hook=unique)
def plain(x):return type(x) is str and bool(norm(x))
def pages(raw):
    parts=raw.split('\f')
    if len(parts)>1 and not parts[-1].strip():parts.pop()
    require(any(map(norm,parts)),'empty source')
    return parts
def notes(a,pid,labels,n):
    require(type(a) is dict and set(a)=={'paper_id','pages_reviewed','missing_materials','zero_checks'} and a['paper_id']==pid,'wrong review keys or paper ID')
    r=a['pages_reviewed']
    require(type(r) is list and all(type(x) is int for x in r) and sorted(r)==list(range(1,n+1)),'page coverage is incomplete or duplicated')
    m=a['missing_materials']
    require(type(m) is list and all(map(plain,m)),'invalid missing_materials')
    expected={c for c in labels if labels[c]['present']==0}
    z=a['zero_checks']
    require(type(z) is dict and set(z)==expected,'review must cover exactly the final zeros')
    for c,v in z.items():
        require(type(v) is dict and set(v)=={'pages','lead','missing'} and plain(v['lead']) and plain(v['missing']),c+' needs a search path and missing evidence')
        pg=v['pages']
        require(type(pg) is list and pg and all(type(i) is int and 1<=i<=n for i in pg),c+' invalid review page')
def files(path,ext):
    require(path.is_dir(),'missing folder '+str(path))
    return {p.stem:p for p in path.glob('*'+ext) if p.is_file() and not p.name.startswith('.')}
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('sources',type=Path,help='only the expected paginated .txt files')
    ap.add_argument('results',type=Path,help='one corresponding .json per source')
    ap.add_argument('--reviews',type=Path,help='separate final-zero and coverage logs')
    ap.add_argument('--export',type=Path,help='a new directory to receive the checked matrix, evidence and file digests')
    args=ap.parse_args()
    src=files(args.sources,'.txt');out=files(args.results,'.json')
    require(bool(src),'no source files')
    require(src.keys()==out.keys(),'source and result IDs differ '+str(sorted(src.keys()^out.keys())))
    logs=files(args.reviews,'.json') if args.reviews else {}
    if args.reviews:require(logs.keys()==src.keys(),'review IDs differ from sources')
    matrix=[];evidence=[];digests={};problems=[];blanks={};limited={}
    for pid in sorted(src):
        try:
            d=load(out[pid]);raw=read(src[pid]);ps=pages(raw)
            validate(d,raw)
            require(d['paper_id']==pid,'paper_id does not match filename')
            require(not pid.startswith(('=', '+', '-', '@','\t','\n','\r')),'unsafe matrix row ID')
            labels=d['components']
            if logs:
                a=load(logs[pid]);notes(a,pid,labels,len(ps))
                if a['missing_materials']:limited[pid]=a['missing_materials']
            blank=[i for i,s in enumerate(ps,1) if not norm(s)]
            if blank:blanks[pid]=blank
            matrix.append([pid]+[labels[c]['present'] for c in ORDER])
            for c in ORDER:
                for e in labels[c].get('evidence',[]):
                    evidence.append(dict(paper_id=pid,component_id=c,**e))
            digests[pid]={k:hashlib.sha256(v[pid].read_bytes()).hexdigest() for k,v in [('source',src),('result',out),('review',logs)] if v}
        except (ValueError,TypeError,KeyError,OSError) as exc:problems.append(pid+' - '+str(exc))
    require(not problems,'\n'.join(problems))
    count=sum(sum(row[1:]) for row in matrix)
    summary=dict(papers=len(matrix),cells=len(matrix)*65,present=count,zeros=len(matrix)*65-count,spans=len(evidence),review_logs_checked=bool(logs),inspect_blank_pages=blanks,missing_materials=limited,semantic_approval=False)
    if args.export:
        folder=args.export
        folder.mkdir(parents=True,exist_ok=False)
        with (folder/'presence.csv').open('w',encoding='utf8',newline='') as f:csv.writer(f).writerows([['paper_id']+ORDER]+matrix)
        (folder/'evidence.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in evidence),encoding='utf8')
        (folder/'checks.json').write_text(json.dumps(dict(summary,sha256=digests),ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(summary,ensure_ascii=False))
if __name__=='__main__':
    try:main()
    except (ValueError,TypeError,KeyError,OSError) as e:sys.exit('Validation failed. '+str(e))
