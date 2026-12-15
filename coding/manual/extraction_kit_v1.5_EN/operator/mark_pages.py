"""Give a host visible page boundaries without changing the source used for quote checks."""
import argparse
from pathlib import Path
from check_batch import pages,read
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('source',type=Path)
p.add_argument('new_file',type=Path)
p.add_argument('--pdf-pages',type=int,required=True,help='physical page count verified against the PDF')
a=p.parse_args()
ps=pages(read(a.source))
if len(ps)!=a.pdf_pages:raise SystemExit('Page count mismatch. Reconcile the physical PDF pages before extraction.')
with a.new_file.open('x',encoding='utf-8') as dst:
    for i,page in enumerate(ps,1):
        dst.write('## Physical page '+str(i)+'\n\n'+page+'\n\n')
        if not page.strip():print('Inspect the original PDF for physical page',i)
print(len(ps),'pages labeled. Check order, figures, missing text and double columns against the PDF.')
