"""Read individually entered component votes. Omitted or duplicated judgments are errors."""
import re,collections
def spans(s):
 out=[]
 for t in s.split(','):
  m=re.fullmatch(r'(L?)(\d+)(?:-(\d+))?',t)
  if not m:raise ValueError(t)
  out.append([int(m[2]),int(m[3]or m[2]),'', 'layout' if m[1] else 'plain'])
 return out
def parse(paths,base,partial=False):
 notes={};ed={};extra={}
 for path in paths:
  for line in path.read_text().splitlines():
   if not line.strip() or line.startswith('#'):continue
   if line[0] in '+-':
    head,ids,q,r=line.split(maxsplit=3)
    i=int(head[1:])
    table=extra if path.name.startswith('extra') else ed
    for c in ids.split(','):
     if (i,c) in table:raise ValueError(('duplicate',i,c))
     table[i,c]=int(head[0]=='+'),spans(q),r
    continue
   i,y,n,q,r=line.split('|',4);i=int(i)
   def codes(s):
    t=re.findall('[A-GJ][0-9]+',s)
    assert ''.join(t)==s and len(set(t))==len(t),(i,s)
    return set(t)
   pos,neg=codes(y),codes(n)
   assert i not in notes and not pos&neg,(i,pos&neg)
   source={c for c,x in base[i].items()if x['review']=='自动对照'}
   assert source==pos|neg,(i,source-(pos|neg),(pos|neg)-source)
   notes[i]=(pos,neg,spans(q),r)
 if not partial:
  assert {i for i,v in base.items()if any(x['review']=='自动对照' for x in v.values())}==set(notes)
 for i,(pos,neg,q,r) in notes.items():
  for c in pos|neg:
   if (i,c) in ed:assert (c in pos)==ed[i,c][0],(i,c,'conflict')
   else:assert int(c in pos)==base[i][c]['present'],(i,c,'missing evidence')
 for (i,c) in ed:assert i in notes and c in (notes[i][0]|notes[i][1]),(i,c,'out-of-scope')
 for i,c in extra:assert base[i][c]['review']!='自动对照',(i,c)
 return notes,ed,extra
