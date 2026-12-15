"""Generate the revision summary from the same full-text records as the labels."""
from collections import Counter
from build import csvfile,text,md
def build(kit,W,rows,s,records):
    stats=[];hist=[];listed=[]
    for c,w in W.items():
        items=[r for r in rows if r['component_id']==c]
        count=Counter(r['change'] for r in items);old=sum(t['previous'] for t in items)
        a=count['新增'];b=count['撤回'];u=count['改引'];n=w['n_present']
        assert n==old+a-b
        stats.append(dict(component_id=c,component_name=w['name_zh'],previous=old,initial_zero=243-old,initial_one=old,
                          zero_to_one=a,one_to_zero=b,one_requoted=u,zero_to_zero=243-old-a,
                          outside_added=sum(r['change']=='新增' and r['outside'] for r in items),present=n,zero=243-n,trace=w['trace_zh']))
        listed.append([f"[{c} {w['name_zh']}](expressions/{c}.md)",old,a,b,u,n,243-n,w['trace_zh']])
    csvfile(kit/'data/coverage_changes.csv',stats)
    for title,selected in [('全部论文与组件',rows),('[原指定范围](data/reviewed_12098.csv)',[t for t in rows if t['round4']]),
            ('其余项目',[t for t in rows if t['outside']]),('[上一版零值](data/recheck_9428_zeros.csv)',[t for t in rows if not t['previous']]),
            ('[早期零值](data/recheck_9914_zeros.csv)',[t for t in rows if t['early_zero']])]:
        v=Counter((r['previous'],r['present']) for r in selected)
        hist.append([title,len(selected),v[0,0],v[0,1],v[1,0],v[1,1]])
    doc=['# 243 篇全文核验与修订依据',f"""[按论文查判定](逐篇核验证据.html)　·　[阅读逐篇记录](fulltext/逐篇索引.md)　·　[查看英文表达](提取表达检索.html)　·　[全量改判及换引](data/changes.csv)

按 PDF 的 {s['pages']:,} 个物理页复核 243 篇训练论文。共 {s['reviewed']:,} 项，{s['positive']:,} 项有证据，{s['未定位']:,} 项证据不足。与上一版比较，补入 {s['新增']:,} 项，撤回 {s['撤回']:,} 项，保留正项并更新引文 {s['改引']:,} 项。共有 {s['positive_spans']:,} 条正项证据，另有 {s['counter_spans']} 条未采纳线索，后者未进入正例库。

## 按不同历史范围复查

所有箭头的起点均为上一版的二元标签。指定范围与其余项目互补，末两行是按不同历史版本筛选的子集。这些行不可全部相加。""",
        md(['核验范围','总数','0 → 0','0 → 1','1 → 0','1 → 1'],hist),
        """## 阅读、取证及限制

- [逐篇记录](data/reading_log_243.csv)与[逐页笔记](fulltext/03_逐页记录.csv)涵盖本地论文正文和随文附录。AI 阅读并结合研究操作判别，程序复核原件摘要、分页、原句、组件编号和计数。单独在线补充材料未随原文提供时，不能据引述补足其中的操作。未做独立人工双盲编码或测试集准确率验证。
- 对 037、058、071、075、124、147、181 七篇，按[分页映射](fulltext/10_分页映射.csv)修复多余换页符，保存[107 条历史页码更正](fulltext/09_旧引文页码更正.csv)。014 和 046 的旧排版文本没有分页，使用普通分页文本。166 和 175 各三页缺少文字层，另存[版面核对笔记](fulltext/image_pages.json)，仅标记为 Verbatim 的部分用于引文比对。
- 一个研究操作可支持多项，每项须独立说明。既有材料、模型及运行等单位的组间比较按文章中实际出现记录，不能直接解释成随机分派率。[组间与组内单位](fulltext/16_组间与组内单位对照.csv)可逐篇追查。B3 要求同一设计中有 B1 与 B2。第 104 篇的 B6 源于同一人机差异在不同结果维度上的反转，未归为两个独立交叉操纵，B4 为 0。
- [控制措施逐篇对照](fulltext/15_逐篇控制措施对照.csv)记录控制对象。将结果归一化不自动构成 C5。第 185 篇按帮助程度另报条件泄漏率，是分层描述。
- [核验说明](fulltext/核验说明.md)列举关键案例与未纳入范围。校准样卷包含在训练集统计里。原句可能保留双栏、符号或断词，需结合图表与正文复查。

## 按组件比较""",
        md(['组件','上版','新增','撤回','换引','本轮 1','本轮 0','隐含表达复查要点'],listed),
        """## 数据读取

[判定档案](data/evidence_audit_243x65.jsonl)的 present 是本轮判定，previous 对照紧邻上版。checked_pages 是重点核对页，证据页独立记录。evidence 为正项原文，counter_evidence 为未采纳线索。hit_pages、facts、method_links、archive_hint 与 archive_note 延续历史导航，不参加判定。round4 标出最初的 12,098 项，early_zero 标出更早版本中的 9,914 项，outside 是前者的补集。旧表 288 项的跟踪标记仍为 rechecked。没有把未核条目自动填 0。

[来源信息](data/paper_sources.json)　·　[各组件变化](data/coverage_changes.csv)　·　[校验报告](data/verification.json)　·　[复算方法](tools/README.md)"""]
    text(kit/'08_EVIDENCE_AUDIT.md','\n\n'.join(doc))
