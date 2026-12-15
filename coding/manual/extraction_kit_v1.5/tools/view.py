"""Generate a self-contained search page from occurrence records (stdlib only)."""
import json
import re
from pathlib import Path


def _text(x):
    if isinstance(x, (list, tuple)):
        return " · ".join(map(str, x))
    return str(x or "")


def build(kit, W, docs):
    """Write one local HTML file. Only the displayed fields enter the search index."""
    keys = sorted(W, key=lambda c: (c[0], int(c[1:])))
    descriptions = {
        c: [_text(W[c].get(field)) for field in (
            "name_zh", "name_en", "criterion_zh", "presence_rule_en",
            "english_lexical_triggers", "where_to_look"
        )] for c in keys
    }
    records = []
    sources = {}
    titles = {}
    actions = {}
    with (Path(kit)/"fulltext/核验档案.jsonl").open(encoding="utf-8-sig") as f:
        for d in map(json.loads, f):
            article=d['id']
            titles[article]=d['title']
            for cid, v in d['votes'].items():
                if v['present']:
                    actions[article+'/'+cid]=v['action']
    papers = sorted(docs)
    for article in papers:
        if not re.fullmatch(r"article_\d{3}", article):
            raise ValueError("Unexpected development paper ID")
        if not set(docs[article]) <= set(W):
            raise ValueError("Unknown component in " + article)
        for cid in keys:
            if cid not in docs[article]:
                continue
            e = docs[article][cid]
            stage = e["basis"]
            key = article+'/'+cid
            if stage != "fulltext" or key not in actions:
                raise ValueError(f"Expected full text review for {key}")
            sources[key]=[r["source"] for r in [e, *e.get("support",[])]]
            page = int(e["page"])
            if page < 1 or not str(e["quote"]).strip():
                raise ValueError(f"Missing physical page or quote for {article}/{cid}")
            records.append([article, cid, stage, page, _text(e.get("scope")),
                            _text(e.get("signal")), _text(e["quote"]), _text(e.get("rationale")),[[r["page"],r["quote"]] for r in e.get("support",[])]])
    if set(sources)!=set(actions) or set(titles)!=set(papers):
        raise ValueError("Expression records do not match the full text review")
    data = {"components": descriptions, "papers": papers, "records": records, "sources":sources, "actions":actions, "titles":titles}
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    # Untrusted PDF text cannot terminate the inert JSON script tag.
    payload = payload.replace("&", "\\u0026").replace("<", "\\u003c").replace(">", "\\u003e")
    target = Path(kit) / "提取表达检索.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(_PAGE.replace("__PAYLOAD__", payload), encoding="utf-8")
    return target


_PAGE = r"""<!doctype html>
<html lang="zh-CN"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>组件提取表达检索 · v1.5</title>
<style>
:root{--ink:#173337;--muted:#526765;--accent:#006859;--line:#d4dfdb;--pale:#e5f4ed;--paper:#fff;--radius:13px}
*{box-sizing:border-box}
body{margin:0;color:var(--ink);background:#f4f6f3;font:15px/1.65 system-ui,-apple-system,"PingFang SC","Microsoft YaHei",sans-serif}
main{max-width:1120px;margin:auto;padding:30px 26px 54px}
a{color:var(--accent);text-decoration:underline;text-underline-offset:4px}
header,.row,.pills,nav,.cardhead,.tagline,.meta,.links{display:flex;align-items:center;flex-wrap:wrap;gap:12px}
header,.row,.cardhead,nav{justify-content:space-between}
header{padding:4px 0 20px}
h1,h2,p{margin:0}
h1{font-size:clamp(25px,3.6vw,35px);line-height:1.35;letter-spacing:.03em}
h2{font-size:19px}
.eyebrow{font-weight:700;font-size:12px;color:var(--accent);letter-spacing:.12em;margin-bottom:6px}
.totals,.muted,.links,footer{font-size:13px;color:var(--muted)}
.totals{margin-top:5px;font-variant-numeric:tabular-nums}
.links{gap:17px}
.filters,.card,.empty,.criterion{border:1px solid var(--line);background:var(--paper);border-radius:var(--radius)}
.filters{padding:18px 21px;box-shadow:0 3px 6px #18363005}
.fields{display:grid;grid-template-columns:1.55fr 1fr .72fr;gap:13px}
label{display:block;font-size:13px;font-weight:600;min-width:0}
input,select,button{font:inherit;color:inherit;border:1px solid #b9cbc5;border-radius:8px;outline-offset:3px;background:#fff}
select,input{display:block;width:100%;height:43px;padding:8px 10px;margin-top:5px;font-size:15px;font-weight:400}
input::placeholder{color:#697e79}
select,button,summary{cursor:pointer}
:focus-visible{outline:3px solid #429885;outline-offset:3px}
button{padding:6px 12px;font-size:14px}
button:not(:disabled):hover{border-color:var(--accent);color:var(--accent);background:#ecf8f3}
button:disabled{cursor:default;opacity:.43}
.row{margin-top:15px}
.pills,.meta{gap:8px}
.pills button{border-radius:20px;padding:6px 14px;border:1px solid var(--line);font-size:13px}
.pills button[aria-pressed=true]{color:#fff;background:var(--accent);border-color:var(--accent)}
.scope{display:flex;align-items:center;gap:5px;font-weight:400}
.scope select{font-size:13px;margin:0;width:auto;max-width:175px;height:35px}
.reset{color:var(--accent);border-color:transparent;background:transparent;font-weight:600}
.note{font-size:13px;margin-top:15px;border-top:1px solid #e6eeeb;padding-top:12px;color:var(--muted)}
.note b{color:var(--ink)}
.criterion{margin-top:12px;padding:13px 20px;background:#f8fffc;font-size:14px}
summary{color:var(--accent);font-weight:650}
details p{margin-top:7px;overflow-wrap:anywhere}
details b{margin-right:9px}
nav{margin:18px 0 12px;gap:9px}
.pager{display:flex;gap:10px;align-items:center;font-variant-numeric:tabular-nums}
.pager button{font-size:13px;padding:5px 10px}
.pager span{font-size:13px;color:var(--muted)}
.card{padding:17px 21px 16px;margin-bottom:11px;overflow-wrap:anywhere}
.cid{display:inline-block;min-width:42px;text-align:center;padding:3px 7px;color:#07564d;background:var(--pale);font:700 14px/1.6 ui-monospace,monospace;border-radius:6px}
.tagline{gap:8px}
.tagline strong{font-size:16px}
.small{font-size:12px;color:var(--muted)}
.tag{font-size:12px;border-radius:5px;padding:2px 7px;background:#f1f3f5;color:#495c69}
.fulltext{background:var(--pale);color:#005b4d}
.pdf{font-size:13px;white-space:nowrap;font-variant-numeric:tabular-nums}
blockquote{white-space:pre-wrap;margin:13px 0 10px;padding-left:14px;border-left:3px solid #88b6a7;font:17px/1.55 Georgia,"Times New Roman",serif;color:#193436}
mark{border-radius:2px;background:#ffec98;color:#3e3100}
.signal{background:#e1f3e9;color:#154d39}
.rationale{font-size:14px;color:#314e4e}
.rationale small,.phrase small{display:inline-block;font-size:12px;font-weight:650;margin-right:10px;color:var(--muted)}
.phrase{font-size:13px;margin-top:6px;color:#456560}
.empty{padding:35px;text-align:center}
.empty p{margin:7px auto 17px;color:var(--muted)}
footer{margin-top:26px;border-top:1px solid var(--line);padding-top:14px}
[hidden]{display:none!important}
@media(max-width:760px){main{padding:16px 13px 36px}.fields{grid-template-columns:1fr 1fr}.fields label:first-child{grid-column:1/-1}
.filters,.card,.criterion{padding:14px}.pills{gap:5px}.pills button{padding:6px 9px}.links{gap:12px}
.cardhead{gap:6px}.tagline strong{font-size:15px}blockquote{font-size:16px;padding-left:10px}.pager{gap:7px}.scope select{max-width:145px}}
@media(max-width:410px){.fields{grid-template-columns:1fr}.fields label:first-child{grid-column:auto}}
@media print{body{background:white}.filters,.links,.pager,footer{display:none}.card{break-inside:avoid}main{padding:0}}
</style></head>
<body><main>
<header>
 <div><div class="eyebrow">逐篇全文核验 · v1.5</div><h1>组件提取表达检索</h1><p id="totals" class="totals"></p></div>
 <div class="links"><a href="01_EXTRACTION_STANDARD.md">抽取标准</a><a href="03_COMPONENT_EXTRACTION_MANUAL_65.md">组件判据</a><a href="逐篇核验证据.html">逐篇核验</a></div>
</header>
<section class="filters" id="filterBlock" aria-label="检索与筛选">
 <div class="fields">
  <label>题名、原文短语或判断依据<input id="q" type="search" placeholder="例如 greedy decoding、配对或 A3" autocomplete="off"></label>
  <label>组件<select id="cid"><option value="">全部组件</option></select></label>
  <label>文章<select id="pid"><option value="">全部文章</option></select></label>
 </div>
 <div class="row">
  <div id="pills" class="pills" role="group" aria-label="按改判情况筛选"></div>
  <div class="meta"><label class="scope">来源<select id="scope"><option value="">不限</option></select></label><button id="reset" class="reset" type="button">清空筛选</button></div>
 </div>
 <p class="note" id="notice"></p>
</section>
<noscript>请在浏览器中启用 JavaScript 以使用本地检索。</noscript>
<div id="criterion"></div>
<nav aria-label="检索结果翻页"><h2 id="summary" role="status" aria-live="polite"></h2><div class="pager" id="top"></div></nav>
<section id="results" aria-label="原文与判断依据"></section>
<nav aria-label="页末翻页"><button id="back">返回筛选</button><div class="pager" id="bottom"></div></nav>
<footer>检索在本机完成。PDF 链接使用仓库相对路径，页码按 PDF 文件的物理页计算。单独复制本页仍可检索，打开原文需要保留开发论文目录。</footer>
</main>
<script id="payload" type="application/json">__PAYLOAD__</script>
<script>
"use strict";
const $ = id => document.getElementById(id);
const {components:W,papers,records:rows,sources,actions,titles} = JSON.parse($("payload").textContent);
const groups = {all:"全部",added:"新增",revised:"更新引文",kept:"保留"};
const sourceNames={pdf_text:"分页文本",layout_text:"版面文本",image_transcription:"图像页转写"};
const keyOf = row => row[0]+"/"+row[1];
const inGroup = (r,key) => key==="all" || actions[keyOf(r)]===groups[key];
const escapeMap={"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"};
const esc = value => String(value??"").replace(/[&<>"']/g,c=>escapeMap[c]);
const norm = value => String(value??"").toLowerCase().replace(/\s+/g," ").trim();
const number = n => n.toLocaleString("zh-CN");
const distinct = (rr,i) => new Set(rr.map(r=>r[i])).size;
const addOption = (id,value,label) => $(id).add(new Option(label,value));
const first = new Map(), compCounts = {};
for (const row of rows) { first.set(row,norm([row[0],row[1],titles[row[0]],...W[row[1]].slice(0,2),...row.slice(5)].join("\n")));compCounts[row[1]]=(compCounts[row[1]]||0)+1; }
for (const [c,desc] of Object.entries(W)) addOption("cid", c, c+" · "+desc[0]+" ("+(compCounts[c]||0)+")");
for (const paper of papers) addOption("pid",paper,paper);
for(const [code,label] of Object.entries(sourceNames)) addOption("scope",code,label);
const spans=rows.reduce((total,r)=>total+1+r[8].length,0);
$("totals").textContent = papers.length+" 篇训练论文　/　"+Object.keys(W).length+" 个组件　/　"+number(rows.length)+" 个正项　/　"+number(spans)+" 条引文";
$("notice").textContent = "每条记录对应一篇论文的一个组件，可含多条引文。新增和更新引文均对照上一版二元库。检索覆盖主引与补充依据，按来源筛选时保留整组引文。本轮由 AI 分篇阅读分页全文，未做独立人工双评。查证据不足或撤回的项目，请打开逐篇核验页。";
let stage="all", page=0, perPage=12, current=[], query="";
const buttons = {};
for(const code of Object.keys(groups)){
 const b=document.createElement("button");b.type="button";b.onclick=()=>{stage=code;filter()};buttons[code]=b;$("pills").append(b);
}
function highlight(value,signal) {
 const txt=String(value||"");
 const target=query&&txt.toLowerCase().includes(query)?query:String(signal||"").toLowerCase();
 if(!target) return esc(txt);
 const hay=txt.toLowerCase();let out="",start=0,idx=0;
 while((idx=hay.indexOf(target,start))!==-1){
   out+=esc(txt.slice(start,idx))+'<mark class="'+(target===query?"":"signal")+'">'+esc(txt.slice(idx,idx+target.length))+"</mark>";
   start=idx+target.length;
 }
 return out+esc(txt.slice(start));
}
function describe(c) {
 if(!c) return "";
 const [zh,en,criterion,presence,signals,where]=W[c];
 let body="";
 for(const [title,val] of [["中文判据",criterion],["英文判据",presence],["检索表达",signals],["回查位置",where]]) if(val) body+="<p><b>"+title+"</b>"+esc(val)+"</p>";
 return '<details class="criterion" open><summary>'+esc(c+"　"+zh+" · "+en)+"</summary>"+body+"</details>";
}
function card(row) {
 const [paper,c,stageCode,p,scope,signal,quote,reason,extra]=row;
 const link="../../../literature/selected_no_model_adjustment/papers/"+encodeURIComponent(paper)+".pdf#page=";
 const src=sources[keyOf(row)];
 const locator=(j,i)=>'<span class="small">'+esc(sourceNames[src[i]]||src[i])+'</span><a class="pdf" target="_blank" rel="noopener noreferrer" href="'+link+Number(j)+'">'+esc(paper)+' · PDF 第 '+Number(j)+' 页 ↗</a>';
 const title=esc(W[c][0]);
 return '<article class="card"><div class="cardhead"><div class="tagline"><span class="cid">'+esc(c)+'</span><strong title="'+esc(W[c][1])+'">'+title+'</strong><span class="tag fulltext">'+esc(actions[keyOf(row)])+'</span></div>'+
    '<div class="meta">'+locator(p,0)+'</div></div>'+
    '<p class="muted">'+highlight(titles[paper],"")+'</p>'+
    '<blockquote lang="en">'+highlight(quote,signal)+'</blockquote>'+
    extra.map((x,i)=>'<div class="meta">补充依据　'+locator(x[0],i+1)+'</div><blockquote lang="en">'+highlight(x[1],"")+'</blockquote>').join('')+
    '<a class="pdf" href="逐篇核验证据.html#'+paper+'/'+c+'">核对本篇该项 ↗</a>　<a class="pdf" href="fulltext/逐篇核验/'+paper+'.md">本篇核验 MD ↗</a>'+
    (reason?'<p class="rationale"><small>'+("判断依据")+'</small>'+highlight(reason,"")+'</p>':"")+
    (signal?'<p class="phrase"><small>定位短语</small>'+highlight(signal,"")+'</p>':"")+'</article>';
}
function filter(){
 query=norm($("q").value);
 const c=$("cid").value, pid=$("pid").value, scope=$("scope").value;
 const cidQuery=Object.hasOwn(W,query.toUpperCase())?query.toUpperCase():"";
 const relevant=rows.filter(r=>(!c||r[1]===c)&&(!pid||r[0]===pid)&&(!scope||sources[keyOf(r)].includes(scope))&&
   (!query||(cidQuery?r[1]===cidQuery:first.get(r).includes(query))));
 for(const [code,b] of Object.entries(buttons)){
   const count=code==="all"?relevant.length:relevant.filter(r=>inGroup(r,code)).length;
   b.textContent=groups[code]+" "+number(count);
   b.setAttribute("aria-pressed",String(stage===code));
 }
 current=stage==="all"?relevant:relevant.filter(r=>inGroup(r,stage));
 $("criterion").innerHTML=describe(c||cidQuery);
 page=0;paint();
}
function paint(){
 const len=current.length,n=Math.ceil(len/perPage);
 $("summary").textContent=number(len)+" 条记录 · "+distinct(current,0)+" 篇论文 · "+distinct(current,1)+" 个组件";
 $("results").innerHTML=len?current.slice(page*perPage,(page+1)*perPage).map(card).join(""):
   '<div class="empty"><h2>未找到符合条件的表达</h2><p>可以缩短短语或放宽筛选条件。组件判据仍可单独查阅。</p><button id="clearEmpty">清空筛选</button></div>';
 if(!len)$("clearEmpty").onclick=reset;
 for(const id of ["top","bottom"]){
   const box=$(id);box.replaceChildren();
   if(n<2)continue;
   const btn=(title,step,disabled)=>{let b=document.createElement("button");b.textContent=title;b.disabled=disabled;b.onclick=()=>{page+=step;paint();$("summary").scrollIntoView({block:"start"});};return b};
   const label=document.createElement("span");label.textContent=(page+1)+" / "+n;
   box.append(btn("上一页",-1,page===0),label,btn("下一页",1,page===n-1));
 }
}
function reset(){for (const id of ["q","cid","pid","scope"]) $(id).value="";stage="all";filter();$("q").focus()}
$("back").onclick=()=>{$("filterBlock").scrollIntoView({block:"start"});$("q").focus()};
$("q").oninput=filter;
for (const id of ["cid","pid","scope"]) $(id).onchange=filter;
$("reset").onclick=reset;filter();
</script></body></html>
"""
