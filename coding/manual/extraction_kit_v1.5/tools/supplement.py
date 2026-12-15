import re,json,sys,collections
from pathlib import Path
from screen import rules,read,norm,neg,snippet,oper
express={
'J19':r'(?:gpt[-\w.]+|claude[-\w.]+|gemini[-\w.]+|llama[-\w.]+) (?:\(?(?:version )?(?:20\d\d-\d\d-\d\d|\d{4}\))|\(snapshot)|(?:gpt|claude|gemini)[-.a-z0-9]{1,26}[-_](?:\d{4}|20\d\d-\d\d-\d\d)\b|(?:evaluation|model|api|experiment|queries|queried).{0,35}(?:january|february|march|april|may|june|july|august|september|october|november|december) (?:\d+,? )?202[0-9]|(?:mistralai|meta.llama|allenai|qwen|google|bigscience|huggingface\.co|eleutherai)/[\w./-]+',
'J8':r'(?:temperature|temperature parameter|sampling temperature) (?:was |is |at |to |of |set (?:at|to) |[:=] )*(?:0|1|2)(?:\.\d+)?\b|temperature\s*[=:]\s*[\d.]+|greedy (?:sampling|decoding)|(?:max.new.tokens|max.tokens|top.p) ?[=:] ?\d|(?:run|repeat|queried|sampled|generate)[sd]? (?:the |each |our )?(?:experiments?|evaluation|model|task|prompt|question|trials?|simulation|query|procedure|process) (?:\w+ ){0,4}(?:\d+|five|ten|three) times',
'J14':r'(?:your |give (?:your|the) |provide (?:your|the) )?(?:final answer|answer|respond|response|output|reply|return) (?:must |should |will |shall )?(?:be |is )?(?:only|(?:in|of|using) the (?:following )?(?:format|form)\b|one of|either|a single|a json|as a single|with (?:a single|one of|only|either|yes or no))|(?:respond|answer|output) (?:with )?(?:“|")?(?:yes|true)(?:”|")? or|(?:output|return|provide|generate) (?:a |the )?(?:valid )?json|(?:parse|extract)(?:d)? (?:the )?(?:final answer|answer from|numeric answer)|regular expressions? (?:to|for)|(?:put|enclose|place) (?:your |the )?(?:final )?answer (?:in|within|between)',
'G1':r'\b(?:each|per) (?:individual |test |single )?(?:trial|response|answer|item|input|sample|observation|story|scenario|dataset|model|question|participant|prompt|example|sentence|agent|word|task)|(?:average|averaged|averaging|mean) (?:score|across|over|accuracy|rating|performance|value|probability|number|of)',
'C1':r'(?:we |are |were |is |was )?(?:randomly (?:selected|chosen|assigned|drawn|sampled|select|sample|split|shuffle|choose)|sampled (?:uniformly )?at random|random subset of|random sample of)',
'F1':r'(?:95\s?% (?:ci|confidence)|bootstrap(?:ped|ping)? (?:test|confidence|samples?|resampling|standard|intervals?)|error bars (?:represent|show|indicate)|statistical significance (?:was|is|of)|p\s?[<≤=]\s?0?\.\d+|(?:performed|conducted|used|we apply|we use) (?:a |an )?(?:paired |unpaired |two.tailed |one.sided )?(?:t.test|permutation test|wilcoxon|mann.whitney|anova))',
'J5':r'(?:we (?:provide|give|add|include|use|select|present|append|supply)|provided with|given) (?:the model with |in the prompt )?(?:a |an |one |two |three |four |five |\d+ )(?:sample |solved |example |worked |few.shot |illustrative |in.context )?(?:examples?|demonstrations?|example solution)|(?:we |models? (?:are|were) )(?:use|evaluate|test|conduct|run|employ|include|evaluated|tested|prompted) (?:\w+ ){0,6}(?:few|one|[1-9]\d*).shot (?:examples|demonstrations|prompts?|setting|evaluation|performance|learning)',
'G5':r'(?:we |we then |we also |we manually )(?:discard|remove|filter out|exclude|drop|only retain|only consider|only keep|eliminate|ignore|skip)(?:d|s)? (?:all |the |any |those |duplicate |invalid |incorrect |empty )?(?:data|cases|samples|outliers|observations|questions|problems|trials|responses|items|inputs|words|sentences|examples|tasks|answers|participants|instances|outputs|results|models)|(?:parser|parsing|format|validation) (?:errors?|failures?) (?:are|were)|(?:we |were )(?:retry|repeated|re-run|resample|repeatedly) (?:up to|until)|(?:we |were )?(?:filtered out|excluded from (?:the|our) analysis)',
'F3':r'(?:inter.?annotator|inter.?rater|inter.?coder|intraclass correlation|krippendorff|cohen.s (?:κ|kappa)|fleiss. (?:κ|kappa)|agreement (?:among|between) (?:annotators|raters|the two)|in consultation with (?:\w+ ){0,2}(?:experts|mathematicians)|human (?:experts?|annotators?) (?:to |manually )?(?:verify|check|validate|review|confirm)|split.half reliability)',
'J6':r'(?:we |were |are |using |with )(?:also |further )?(?:use|test|try|evaluate|generate|construct|consider|employ|design|experiment with) (?:\d+|several|two|three|four|five|a set of|multiple|different|various) (?:different |alternative |diverse )?(?:prompt templates|prompt phrasings|phrasings|rephrasings|paraphrases|prompt variations|prompt variants)|(?:robustness|sensitivity) (?:of .{1,34} )?(?:to|across) (?:different |various |the )?prompt (?:format|template|wording|variation)',
'C2':r'(?:each (?:participant|agent|model|player) (?:to )?(?:play|take|act|appear).{0,60}(?:both|first)|both (?:sides|starting positions|orders|orderings)|counter.?balanc(?:ed|ing)|(?:we |are |were )(?:swap|swapped|switch|switched|rotate|rotated|reverse|reversed) (?:the )?(?:order|roles|positions)|(?:an |the )?equal number of (?:positive|true|male|correct|items|samples|examples|questions|responses))',
'A3':r'(?:we (?:fix|keep|hold|use the same)|(?:kept|held) (?:fixed|constant)) (?:the |all |a )?(?:number|temperature|length|seed|prompt|hyperparameters|decoding|model|amount|sampling|system|parameters|settings|configuration|input|context|dataset)|(?:same|identical) (?:hyperparameters|experimental settings|training data|system prompt|model parameters|decoding parameters|prompt template|background|context length|set of questions|number of (?:tokens|examples|samples))',
'B2':r'paired (?:bootstrap|t.test|permutation test|wilcoxon|sample t|statistical test)|wilcoxon signed.rank|mcnemar.s test|within.(?:subjects?|participants?) (?:design|factor)|(?:we|models?|agents?) (?:use|receive|evaluate|answer|present|are given) the same (?:questions|set of questions|items|prompts|set of prompts|examples)|each agent play both sides',
'B4':r'(?:two.way|three.way) (?:anova|analysis of variance)|factorial (?:design|experiment)|(?:for|across|consider|test|evaluate|use|report) (?:each|all|every) (?:possible )?(?:combinations?|pairings?) of (?:the )?(?:model|dataset|language|task|prompt|condition|factor|parameter|setting)',
'D3':r'(?:(?:in|start|using|open|begins?|initiated|create|created|initialize|use|used) (?:a |an )?(?:new|fresh|independent|separate) (?:chat|conversation|session|context window)|(?:clear|reset)(?:ted|ting|ed)? (?:the )?(?:chat|context|history|conversation|session|memory)|(?:history|session|memory|context) (?:was|is|are|were) (?:reset|cleared))',
'E1':r'(?:permut|shuffl|swap|randomiz|revers)\w* (?:the )?(?:order|positions?) (?:of|in) (?:the |which )?(?:answers?|choices?|responses?|options?|questions?|alternatives?|items?|stimuli|presentations?)|(?:the )?(?:answer choices|options|answers|choices) (?:are|were) (?:randomly )?(?:shuffled|permuted|reordered|randomized)|counter.?balanc(?:ed|ing) the order',
}
def supplement(a,plain):
    regs={c:re.compile(r'\b(?:'+rx+r')',re.I) for c,rx in express.items()}
    for pid,z in a.items():
        pg=[norm(s) for s in read(plain/(pid+'.txt')).split('\f')]
        for c,rx in regs.items():
            if c in z: continue
            best=-1
            for page,t in enumerate(pg,1):
                for m in rx.finditer(t):
                    i,j=m.span()
                    l,h,q=snippet(t,i,j)
                    if neg.search(q) or re.search(r'(?:in proceedings|previous (?:work|studies)|prior (?:work|studies)|should (?:be )?used|see also|arxiv preprint|github\.com/.*/issues|et al[\.,].{1,12}(?:use|evaluate|adopt|propose|introduce)|\b(?:unlike|instead of|rather than|without|do not|does not|did not|no|avoid|avoiding) (?:[a-z]+ ){0,2}$)',q,re.I):continue
                    if len(q)<35 or len(re.findall('[a-zA-Z]{3}',q))<4 or re.search(r'\b(no|do not|did not|instead of|avoid|without|avoiding|does not) (?:\w+ ){0,3}$',t[max(0,i-48):i],re.I):continue
                    if c=='J19' and not re.search('gpt|claude|gemini|model|api|llama|mistral|qwen|hugging|google/|eleutherai',q,re.I):continue
                    score=3*bool(oper.search(q))+min(len(m[0]),60)/60+0.6*(page>1)-1.5*bool(re.search(r'et al\.|\b(?:might|could|should)\b|e\.g\.',q))
                    if score<=best or score<0.5:continue
                    best=score
                    z[c]=dict(page=page,quote=q,signal=m[0],evidence_ids=[],scope='body_or_unresolved',source='pdf_text',basis='specific_expression',offset=t.index(q,max(0,l-2)),rationale=rules[c][0])
    return a
if __name__=='__main__':
    a=json.loads(read(sys.argv[1]));a=supplement(a,Path(sys.argv[2]))
    Path(sys.argv[3]).write_text(json.dumps(a,ensure_ascii=False,indent=1))
    print('new',collections.Counter(k for p,z in a.items() for k,v in z.items() if v['basis']=='specific_expression'))

