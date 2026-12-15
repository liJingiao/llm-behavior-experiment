from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess,sys,shutil
def extract(root,out,binpath=None):
    out.mkdir(exist_ok=True,parents=True)
    cmd=binpath or shutil.which('pdftotext') or str(Path.home()/'.cache/codex-runtimes/codex-primary-runtime/dependencies/native/poppler/poppler/bin/pdftotext')
    def run(p):
        dest=out/(p.stem+'.txt')
        subprocess.run([cmd,str(p),str(dest)],check=True)
    with ThreadPoolExecutor(max_workers=5) as pool:
        list(pool.map(run,sorted((root/'literature/selected_no_model_adjustment/papers').glob('article_*.pdf'))))
    print('PDFs',len(list(out.glob('article_*.txt'))))
if __name__=='__main__':extract(Path(sys.argv[1]),Path(sys.argv[2]))
