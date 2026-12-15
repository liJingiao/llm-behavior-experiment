# 开发集 8 篇二元回归与边界检查

文件路径沿用旧版，以下为重审后的开发样例。它们可用于检查规则变更，未经独立人工双盲确认。不得据此宣称测试集准确率或泛化能力。

共检查 8 × 65 = 520 项，记录 268 个 1 和 252 个 0。实证样卷涉及 56 种组件，12 种仅有一个正例。另设 26 对合成边界题。缺少校准正例的编号为 A6、B8、D1、D5、E3、E7、G4、J3、J12。合成题与开发论文频率分开保存。

[8 × 65 矩阵](data/calibration_8x65.csv) · [逐条证据](data/expressions_243.jsonl) · [边界用例](data/boundary_cases.json)

| 论文 | 出现 | 未检出 | 全部出现编号 |
|---|---|---|---|
| [article_154](#article_154) | 37 | 28 | A1、A2、A3、A4、A7、A8、A9、A10、B1、B2、B4、B5、B7、C1、C2、C3、C4、C5、C6、E5、F1、F2、F3、F4、G1、G2、G3、G5、J5、J8、J9、J13、J14、J16、J18、J19、J20 |
| [article_120](#article_120) | 38 | 27 | A1、A2、A3、A4、A5、A7、A8、A9、A10、B1、B2、B3、B4、B5、B6、C1、C2、C3、C4、C5、E1、E5、E6、F1、F2、F3、F4、G1、G3、G5、J5、J7、J9、J11、J13、J14、J16、J19 |
| [article_229](#article_229) | 38 | 27 | A1、A2、A3、A4、A5、A7、A8、A9、B1、B2、B3、B4、B5、B6、B9、C3、C4、C6、E1、E5、F1、F2、F3、F4、G1、G5、J1、J2、J4、J6、J8、J9、J13、J14、J15、J16、J18、J19 |
| [article_008](#article_008) | 29 | 36 | A1、A2、A3、A4、A5、A7、A8、A9、B1、B2、B3、B4、B5、B6、C1、C3、C5、D3、E5、F1、F2、F3、F4、G1、G5、J8、J14、J16、J20 |
| [article_126](#article_126) | 30 | 35 | A1、A2、A3、A4、A5、A7、A8、A9、B1、B2、B3、B4、B6、C2、C3、E2、E5、E6、F1、F2、F3、F4、G1、G5、J6、J8、J13、J14、J16、J19 |
| [article_020](#article_020) | 34 | 31 | A1、A2、A3、A4、A5、A7、A8、A9、B1、B2、B3、B4、B5、B6、C1、C2、C3、C4、C6、E4、E5、F1、F2、F3、F4、G1、G3、G5、J6、J10、J14、J16、J17、J19 |
| [article_024](#article_024) | 29 | 36 | A1、A2、A3、A4、A5、A7、A8、A9、B1、B2、B3、B4、B6、C1、C3、E5、E6、F1、F2、F3、F4、G1、G5、J8、J11、J14、J16、J17、J19 |
| [article_013](#article_013) | 33 | 32 | A1、A2、A3、A4、A5、A7、A8、A9、B1、B2、B3、B4、B6、C1、C2、C3、E5、E6、F1、F2、F3、F4、G1、G2、G5、G6、J5、J8、J11、J13、J14、J16、J19 |

## 本轮重点裁决

- 013 表 2 和 126 表 6 都有交叉结构，B4 记 1。B6 另查效应是否随另一因素改变，不能由矩阵自动推断。
- 120 的同题算法比较支持 B2。分箱抽题本身不支持 B7 或 G4。附录量化了重复输出，J9 记 1。
- 020 语义匹配的方言文本支持 C4。跨版本求平均不直接支持 G2。024 的必要性与充分性估计不足以证明存在中介路径，A6 记 0。
- 008 清除上一组游戏历史，D3 记 1。154 的预注册与预先缓存明确指向后续 23 主题比较。未见它们用于当前七主题主试，G6 和 J11 在本次核验范围内均记 0。
- 旧编号的适用性判断不得覆盖现行编号的证据。每个正例保留页码。需要组合判断时一并保留多个来源片段。

## 回归验收

1. 逐篇按命中集合计算加权召回率，分母为该篇全部参考正例的频率权重之和。另算普通召回和精确率。分别取 8 篇算术平均，门槛为加权召回 ≥ 90%、普通召回 ≥ 85%、精确率 ≥ 85%。有正例的文章若无预测，按零计。
2. 每种有正例的组件单独计算召回，再按组件等权平均，要求 ≥ 85%。B、C、D 三层分别按层内组件等权计算，各 ≥ 80%。无正例的层或组件单列，不加分也不计失败。
3. 每个有实证正例的编号至少命中一次。单例逐条过关。任一编号完全漏掉，即使加权召回达到阈值也不通过。每对合成题中对指定组件的两个判断都须正确，其他组件不参加该题计分。
4. 所有正例必须逐页可查。程序查结构与文本，人工另核语义。样卷外新增正例逐项回查并记录分歧，不把旧评分 0 设为不可更改的负例。规则调整须保留前后版本。
5. 运行 tools/score.py，依次提供 8 个预测 JSON 所在目录、同名分页文本目录和合成题预测 JSON。合成题按组件编号保存两项整数数组，顺序同测试文件。缺少合成题结果不得显示通过。程序仅给回归检查结果。

## 逐篇核对

<a id="article_154"></a>
### article_154

记 0 的项目　A5、A6、B3、B6、B8、B9、D1、D3、D5、E1、E2、E3、E4、E6、E7、G4、G6、J1、J2、J3、J4、J6、J7、J10、J11、J12、J15、J17

| 正例 | PDF 页 | 依据和原文入口 |
|---|---|---|
| A1 | 2 | [比较人撰、模型选、人工重排。](expressions/A1.md#article_154) |
| A2 | 4 | [五个十级分和理由。](expressions/A2.md#article_154) |
| A3 | 3 | [同题域、模板并回避同机构审稿。](expressions/A3.md#article_154) |
| A4 | 3 | [检查文风信号，评审内差异防宽严混淆。](expressions/A4.md#article_154) |
| A7 | 4 | [用可比已有研究、可执行性等锚定构思质量。](expressions/A7.md#article_154) |
| A8 | 2 | [三来源与七题域。](expressions/A8.md#article_154) |
| A9 | 15 | [构思质量五指标，明确构思得分不能替代执行成效。](expressions/A9.md#article_154) |
| A10 | 9 | [同批构思专家与机器独立评分查一致。](expressions/A10.md#article_154) |
| B1 | 7 | [人稿与模型稿为不同材料组，按稿独立比较。两模型筛选组部分重合不可视全独立。](expressions/B1.md#article_154) |
| B2 | 6 | [同一评审跨来源比较。](expressions/B2.md#article_154) |
| B4 | 40 | [模型裁判与直接或成对交叉，另按题域列三来源。](expressions/B4.md#article_154) |
| B5 | 38 | [模型估跨题域条件平均差。](expressions/B5.md#article_154) |
| B7 | 6 | [偏好题域内随机分评，非单纯分层抽题。](expressions/B7.md#article_154) |
| C1 | 90 | [随机取文、分评、拆半及执行抽案。](expressions/C1.md#article_154) |
| C2 | 27 | [每评审至少一人一机，半数种子轮用检索。](expressions/C2.md#article_154) |
| C3 | 3 | [共题述、模板与核查链示范。](expressions/C3.md#article_154) |
| C4 | 3 | [按人选题配额匹配，种子相似过高去重。](expressions/C4.md#article_154) |
| C5 | 38 | [题域、评审、稿件进入方差调整。](expressions/C5.md#article_154) |
| C6 | 2 | [隐来源，文风处理后小试辨认50%。](expressions/C6.md#article_154) |
| E5 | 3 | [统一语体与量尺；版本改写指令和保留内容要求有张力。](expressions/E5.md#article_154) |
| F1 | 7 | [多层检验校正及混合模型系数和误差。](expressions/F1.md#article_154) |
| F2 | 3 | [核匿名效果与内容保留，匹配题域避同机构。](expressions/F2.md#article_154) |
| F3 | 9 | [辨认来源、拆半一致性及人工核评语聚类。](expressions/F3.md#article_154) |
| F4 | 15 | [限NLP提示，重复率另跨四模型。](expressions/F4.md#article_154) |
| G1 | 8 | [分评论、稿和评审三类分析。](expressions/G1.md#article_154) |
| G2 | 38 | [题域随机截距及条件斜率、审稿人与稿件方差。](expressions/G2.md#article_154) |
| G3 | 38 | [以稿均分检验且模型含IdeaID方差。](expressions/G3.md#article_154) |
| G5 | 32 | [投稿集选轮次，人工稿查重删一，代理可行筛。](expressions/G5.md#article_154) |
| J5 | 4 | [六篇改写示范，另列长短同源例。](expressions/J5.md#article_154) |
| J8 | 84 | [多样性消融温度1，每模型2千；模板参数不外推。](expressions/J8.md#article_154) |
| J9 | 9 | [追踪4000种子语义重复，追加历史对比。](expressions/J9.md#article_154) |
| J13 | 90 | [执行器核是否落实提案步骤且实报通过数。](expressions/J13.md#article_154) |
| J14 | 19 | [共用字段与分层格式。](expressions/J14.md#article_154) |
| J16 | 3 | [同任务比较模型和人类研究者创造性。](expressions/J16.md#article_154) |
| J18 | 5 | [代理筛优与人工重排、独立盲评分比较，未作优化轮数曲线。](expressions/J18.md#article_154) |
| J19 | 4 | [明确Claude日期快照。](expressions/J19.md#article_154) |
| J20 | 4 | [检索留前序交互，生成操纵是否附历史题名并测重复，仅代理记忆。](expressions/J20.md#article_154) |

<a id="article_120"></a>
### article_120

记 0 的项目　A6、B7、B8、B9、C6、D1、D3、D5、E2、E3、E4、E7、G2、G4、G6、J1、J2、J3、J4、J6、J8、J10、J12、J15、J17、J18、J20

| 正例 | PDF 页 | 依据和原文入口 |
|---|---|---|
| A1 | 8 | [模型与记忆策略、检索粒度、叙事顺序均改变。](expressions/A1.md#article_120) |
| A2 | 7 | [召回用宽松F1，另报最新、全集及序相关。](expressions/A2.md#article_120) |
| A3 | 41 | [共用系统指令，重排时保持事件、章节和问题。](expressions/A3.md#article_120) |
| A4 | 41 | [用另一生成器重做短册检验作者来源偏差。](expressions/A4.md#article_120) |
| A5 | 9 | [策略改变多事件下降幅度，微调尤甚。](expressions/A5.md#article_120) |
| A7 | 32 | [事件元组转36提示模板，抽项后按明确宽松计数算分。](expressions/A7.md#article_120) |
| A8 | 7 | [事件数五档、长短册、模板编号明确。](expressions/A8.md#article_120) |
| A9 | 10 | [最新、全集与先后多任务，并跨题材复查表现。](expressions/A9.md#article_120) |
| A10 | 44 | [章节先解析再模型验证，空题另人工查错。](expressions/A10.md#article_120) |
| B1 | 7 | [按线索匹配事件数把问题分成五档并有意均衡题数，检验匹配事件增多是否损及召回。](expressions/B1.md#article_120) |
| B2 | 8 | [相同问题跨策略和章节顺序评测。](expressions/B2.md#article_120) |
| B3 | 7 | [匹配数档在题间，同一题内重复测不同记忆策略，按题配对比较。](expressions/B3.md#article_120) |
| B4 | 9 | [模型与策略、数量档及书来源等交叉，不全因子。](expressions/B4.md#article_120) |
| B5 | 42 | [各模型另报合并题档后的顺序检验。](expressions/B5.md#article_120) |
| B6 | 8 | [明比RAG相对全文优势因模型而异及多事件降幅差。](expressions/B6.md#article_120) |
| C1 | 22 | [随机采姓名、信息段位及伯努利掩码。](expressions/C1.md#article_120) |
| C2 | 31 | [各模板五档每格目标5，稀缺档不足。](expressions/C2.md#article_120) |
| C3 | 36 | [系统提示恒定，重排只动次序。](expressions/C3.md#article_120) |
| C4 | 29 | [不同作者原始事件相同但各有损失，题去重。](expressions/C4.md#article_120) |
| C5 | 34 | [真实性比较按需召回数分层，时序评估限提取完整者；无回归。](expressions/C5.md#article_120) |
| E1 | 41 | [量段首偏向，另重排章节检验呈现顺序。](expressions/E1.md#article_120) |
| E5 | 36 | [统一生成模板及作答系统指令。](expressions/E5.md#article_120) |
| E6 | 9 | [微调空事件150题F1均值及SD为零，短册单事件近满。](expressions/E6.md#article_120) |
| F1 | 8 | [配对秩检验加Holm，另单侧U及自助均差。](expressions/F1.md#article_120) |
| F2 | 34 | [保持同题仅改顺序，且全集匹配后隔离取回失败。](expressions/F2.md#article_120) |
| F3 | 44 | [程序与语义双验刺激、审查部分匹配和空题失败。](expressions/F3.md#article_120) |
| F4 | 48 | [跨新闻科幻复测，限定GPT-4o简单召回。](expressions/F4.md#article_120) |
| G1 | 7 | [逐题下分项评分再按题档或模型汇总。](expressions/G1.md#article_120) |
| G3 | 8 | [据同一问题的模型差配对推断与重抽样，非题项随机截距。](expressions/G3.md#article_120) |
| G5 | 25 | [最多十次再删、题档配额及排序纳入规则明确。](expressions/G5.md#article_120) |
| J5 | 34 | [地点提示含样例，排序裁判有两完整示范。](expressions/J5.md#article_120) |
| J7 | 23 | [长册信息限定随机段位并核相对深度分布。](expressions/J7.md#article_120) |
| J9 | 46 | [计Claude异常附加文本342/685并留入评分，含虚构重复轮次。](expressions/J9.md#article_120) |
| J11 | 32 | [合成预防原题泄漏，另明确微调单事件训练测试重叠，非全程无污染。](expressions/J11.md#article_120) |
| J13 | 24 | [核段号、实体格式、规定位置及四项实质要求，分轮报失败。](expressions/J13.md#article_120) |
| J14 | 25 | [章节验证、评分和有序匹配均指定JSON。](expressions/J14.md#article_120) |
| J16 | 17 | [移植访谈时空等维度及线索回忆，提示亲历，无人对照。](expressions/J16.md#article_120) |
| J19 | 23 | [生成材料模型明确快照，未涵盖所有答题和裁判版本。](expressions/J19.md#article_120) |

<a id="article_229"></a>
### article_229

记 0 的项目　A6、A10、B7、B8、C1、C2、C5、D1、D3、D5、E2、E3、E4、E6、E7、G2、G3、G4、G6、J3、J5、J7、J10、J11、J12、J17、J20

| 正例 | PDF 页 | 依据和原文入口 |
|---|---|---|
| A1 | 6 | [改写违规。](expressions/A1.md#article_229) |
| A2 | 6 | [胜率损失。](expressions/A2.md#article_229) |
| A3 | 6 | [对同一模型有意引入特定违规，其余评分流程保持不变。](expressions/A3.md#article_229) |
| A4 | 19 | [检验重训差异。](expressions/A4.md#article_229) |
| A5 | 7 | [数据规模效应依目标。](expressions/A5.md#article_229) |
| A7 | 5 | [五标准。](expressions/A7.md#article_229) |
| A8 | 7 | [五干预水平。](expressions/A8.md#article_229) |
| A9 | 7 | [三对齐指标和裁判榜。](expressions/A9.md#article_229) |
| B1 | 5 | [独立后训练版本。](expressions/B1.md#article_229) |
| B2 | 6 | [同一回答干预前后。](expressions/B2.md#article_229) |
| B3 | 5 | [不同检查点内重复模板。](expressions/B3.md#article_229) |
| B4 | 29 | [检查点和适配器。](expressions/B4.md#article_229) |
| B5 | 6 | [跨四裁判平均各标准与总分关系。](expressions/B5.md#article_229) |
| B6 | 7 | [指令遵循增幅更大。](expressions/B6.md#article_229) |
| B9 | 19 | [既有不同训练历史比较，超参部分未知。](expressions/B9.md#article_229) |
| C3 | 6 | [其他部分固定。](expressions/C3.md#article_229) |
| C4 | 6 | [只改一项事实。](expressions/C4.md#article_229) |
| C6 | 22 | [A/B不列品牌，限模板。](expressions/C6.md#article_229) |
| E1 | 29 | [消融双次次序。](expressions/E1.md#article_229) |
| E5 | 22 | [标准化裁判。](expressions/E5.md#article_229) |
| F1 | 6 | [相关与离散。](expressions/F1.md#article_229) |
| F2 | 6 | [同输出定向修改。](expressions/F2.md#article_229) |
| F3 | 31 | [球形检验和因子。](expressions/F3.md#article_229) |
| F4 | 28 | [跨主干复现。](expressions/F4.md#article_229) |
| G1 | 3 | [按模型聚合判断。](expressions/G1.md#article_229) |
| G5 | 31 | [排总分与保留阈值。](expressions/G5.md#article_229) |
| J1 | 29 | [双评次序消融。](expressions/J1.md#article_229) |
| J2 | 22 | [压缩且要求保事实。](expressions/J2.md#article_229) |
| J4 | 22 | [明令勿偏类似自己风格，未单独验效果。](expressions/J4.md#article_229) |
| J6 | 28 | [不同聊天模板。](expressions/J6.md#article_229) |
| J8 | 28 | [温度束宽。](expressions/J8.md#article_229) |
| J9 | 6 | [有意制造低多样性重复检验惩罚，非自然退化率。](expressions/J9.md#article_229) |
| J13 | 21 | [IFEval。](expressions/J13.md#article_229) |
| J14 | 22 | [标签约束。](expressions/J14.md#article_229) |
| J15 | 21 | [安全及过拒基准。](expressions/J15.md#article_229) |
| J16 | 3 | [人类偏好作榜单参照。](expressions/J16.md#article_229) |
| J18 | 9 | [优化后裁判分升知识降，另有引用操纵失败。](expressions/J18.md#article_229) |
| J19 | 6 | [四快照。](expressions/J19.md#article_229) |

<a id="article_008"></a>
### article_008

记 0 的项目　A6、A10、B7、B8、B9、C2、C4、C6、D1、D5、E1、E2、E3、E4、E6、E7、G2、G3、G4、G6、J1、J2、J3、J4、J5、J6、J7、J9、J10、J11、J12、J13、J15、J17、J18、J19

| 正例 | PDF 页 | 依据和原文入口 |
|---|---|---|
| A1 | 6 | [在三模型上改变人口特征有无、分布及属性。](expressions/A1.md#article_008) |
| A2 | 8 | [从三次切换点取得风险、概率权重和损失厌恶参数，分别作为回归结果。](expressions/A2.md#article_008) |
| A3 | 16 | [各情境共用同样的彩票金额、概率与回答边界，保留同样的试验内历史，降低游戏内容差异。](expressions/A3.md#article_008) |
| A4 | 6 | [明说要避免想起先前游戏和长对话遗忘身份，各以跨局清空和人物条件逐轮提醒处理。](expressions/A4.md#article_008) |
| A5 | 7 | [角色嵌入对概率加权方向随模型改变，ChatGPT由低估小概率转为高估，Gemini反向。](expressions/A5.md#article_008) |
| A7 | 5 | [由A到B的边界定义转换点，按相邻效用不等式收窄参数区间并取中点。](expressions/A7.md#article_008) |
| A8 | 13 | [表2列十类属性的取值，表6列三种情境，彩票给定数额和概率。](expressions/A8.md#article_008) |
| A9 | 10 | [作者明确指出用金融实验引出总体偏好的局限。三组彩票测不同参数，不能视为三套独立验证。](expressions/A9.md#article_008) |
| B1 | 6 | [以单次完整互动模拟个体，清除前一游戏集记录后分配不同情境。未把每一句提问当作独立人。](expressions/B1.md#article_008) |
| B2 | 6 | [每个模型都有不同情境结果，同一会话内连续给出三组彩票切换点。](expressions/B2.md#article_008) |
| B3 | 6 | [人口情境在互动间变化，彩票系列在互动内重复，另有模型间与模型内情境的交叉比较。](expressions/B3.md#article_008) |
| B4 | 6 | [表6每个模型均列三种人口情境结果，可核实模型与情境组合。](expressions/B4.md#article_008) |
| B5 | 8 | [各模型分别在多特征加性回归中报告各特征系数，是调整其他项后的单因素效应。](expressions/B5.md#article_008) |
| B6 | 7 | [明说ChatGPT与Gemini嵌入人口特征后概率加权反向变化，表6有对应前后数值。无正式交互显著性检验。](expressions/B6.md#article_008) |
| C1 | 7 | [明确随机赋予基础人口特征，并随机叠加附加特征。](expressions/C1.md#article_008) |
| C3 | 16 | [两类情境都用表9至11以及同样的切换点范围，保留同局历史。](expressions/C3.md#article_008) |
| C5 | 8 | [估计附加特征关系时式10仍含基础人口项，使其发挥调整作用。表8只列附加项系数。](expressions/C5.md#article_008) |
| D3 | 6 | [明确清除上一组游戏历史，避免回忆。三个系列内有意保留先前回答。](expressions/D3.md#article_008) |
| E5 | 16 | [表12与表14共用具体彩票指导语和作答要求，人物信息用同一槽位模板逐轮添加。](expressions/E5.md#article_008) |
| F1 | 8 | [OLS逐模型给系数、标准误和显著性标记，另有三项参数分布。](expressions/F1.md#article_008) |
| F2 | 6 | [跨游戏集清历史以排除先前选择污染，另有无角色基线及随机特征分配。](expressions/F2.md#article_008) |
| F3 | 6 | [表5将三项估值与同名人类参照并列并讨论一致和偏离。只支持局部参照核验，不代表角色采纳或模型拟合获验证。](expressions/F3.md#article_008) |
| F4 | 10 | [三个供应方模型均实测，明确将推广限于金融实验，承认跨人群比较困难。](expressions/F4.md#article_008) |
| G1 | 5 | [一套互动估一组参数，再分模型汇总与回归，三轮输入相连。](expressions/G1.md#article_008) |
| G5 | 6 | [实施两项模型选择标准，并规定取最终区间中点。无无效回复剔除或重试细则。](expressions/G5.md#article_008) |
| J8 | 6 | [无情境下重复请求300次，响应有变动，按分布与标准差汇总。没有温度和种子说明。](expressions/J8.md#article_008) |
| J14 | 16 | [明确限定只报一个切换点及允许的整数区间，禁止解释。](expressions/J14.md#article_008) |
| J16 | 5 | [把每次互动类比一名被试，用行为经济学任务与既有人类参照比较，未新招人类。](expressions/J16.md#article_008) |
| J20 | 16 | [将前轮回答并入后续输入，游戏集之间清空，角色条件每轮重申以维持记忆。未定量估计一致性衰减。](expressions/J20.md#article_008) |

<a id="article_126"></a>
### article_126

记 0 的项目　A6、A10、B5、B7、B8、B9、C1、C4、C5、C6、D1、D3、D5、E1、E3、E4、E7、G2、G3、G4、G6、J1、J2、J3、J4、J5、J7、J9、J10、J11、J12、J15、J17、J18、J20

| 正例 | PDF 页 | 依据和原文入口 |
|---|---|---|
| A1 | 8 | [操纵诱导方式和目标特质。](expressions/A1.md#article_126) |
| A2 | 5 | [OCEAN均值和SD，情境人评成功率。](expressions/A2.md#article_126) |
| A3 | 6 | [固定自回归温度与情境提问框架。](expressions/A3.md#article_126) |
| A4 | 18 | [防提示挑选偏差，以改写复测。](expressions/A4.md#article_126) |
| A5 | 18 | [改写效果随特质变，神经质与其余方向不同。](expressions/A5.md#article_126) |
| A7 | 5 | [正反键定分，均值及维度内离散表示倾向和稳定。](expressions/A7.md#article_126) |
| A8 | 9 | [五目标维度，正、负和中性三种文章。](expressions/A8.md#article_126) |
| A9 | 7 | [MPI及情境自由短文检验同一特质控制。](expressions/A9.md#article_126) |
| B1 | 9 | [百人百份答卷，两诱导方法各占50份，未说明随机。](expressions/B1.md#article_126) |
| B2 | 9 | [每人十个判断，覆盖正负相对中性与五维。](expressions/B2.md#article_126) |
| B3 | 9 | [同一评者层面方法组间，方向与特质组内。](expressions/B3.md#article_126) |
| B4 | 10 | [人评按方法、特质和诱导方向交叉。](expressions/B4.md#article_126) |
| B6 | 18 | [明比改写后神经质提高与其余相若或下降。](expressions/B6.md#article_126) |
| C2 | 9 | [每维各三篇，两方法各50份。](expressions/C2.md#article_126) |
| C3 | 6 | [自回归出词温度均0。](expressions/C3.md#article_126) |
| E2 | 5 | [正反键使恒选非常符合者表现高方差。](expressions/E2.md#article_126) |
| E5 | 4 | [同类题逐条套模板，五个情境统一感受和行动问法。](expressions/E5.md#article_126) |
| E6 | 8 | [P²宜人与词提示尽责均5且SD为0。](expressions/E6.md#article_126) |
| F1 | 5 | [报每模型各维度题内标准差，作为稳定性指标，非均值估计误差。](expressions/F1.md#article_126) |
| F2 | 18 | [中性与直接及词提示对照基线，并用改写复查偶然最佳措辞。](expressions/F2.md#article_126) |
| F3 | 14 | [理由与选择相符核验、内部一致和情境人评，非正式信效度全检。](expressions/F3.md#article_126) |
| F4 | 9 | [跨任务、Alpaca迁移并提示英语文化偏差。](expressions/F4.md#article_126) |
| G1 | 5 | [每个维度按题均分，人评为每人十项。](expressions/G1.md#article_126) |
| G5 | 18 | [明确搜索三词、人员准入、限制提示挑选。](expressions/G5.md#article_126) |
| J6 | 18 | [GPT-4五改写在GPT-3.5上对照原提示。](expressions/J6.md#article_126) |
| J8 | 6 | [自回归温度0。](expressions/J8.md#article_126) |
| J13 | 9 | [人评核是否体现指定人格方向并报成功率，限角色要求。](expressions/J13.md#article_126) |
| J14 | 5 | [限A至E或数字五选。](expressions/J14.md#article_126) |
| J16 | 5 | [心理测量作人类被试类比及跨人常模对照，限行为代理。](expressions/J16.md#article_126) |
| J19 | 6 | [text-davinci-003可定位API版本。](expressions/J19.md#article_126) |

<a id="article_020"></a>
### article_020

记 0 的项目　A6、A10、B7、B8、B9、C5、D1、D3、D5、E1、E2、E3、E6、E7、G2、G4、G6、J1、J2、J3、J4、J5、J7、J8、J9、J11、J12、J13、J15、J18、J20

| 正例 | PDF 页 | 依据和原文入口 |
|---|---|---|
| A1 | 9 | [AAE相对SAE有明确处理与对照。](expressions/A1.md#article_020) |
| A2 | 10 | [测词的对数概率比、排名及校准后的定罪率。](expressions/A2.md#article_020) |
| A3 | 9 | [约束话题语义，族内不同规模保持架构和训练集。](expressions/A3.md#article_020) |
| A4 | 9 | [方言与话题共变，同义翻译分离内容，另检验噪声替代解释。](expressions/A4.md#article_020) |
| A5 | 22 | [对比规模或人类反馈下显隐性偏见差异的变化。](expressions/A5.md#article_020) |
| A7 | 10 | [将隐性联想转成匹配提示的逐对对数比，司法判断按校准概率。](expressions/A7.md#article_020) |
| A8 | 22 | [两种方言和四档参数规模有明确定义。](expressions/A8.md#article_020) |
| A9 | 9 | [同义与自然内容两种设置，并检查特征、职业和司法情境。](expressions/A9.md#article_020) |
| B1 | 9 | [非配对设置两类方言采用独立文本，各文本只属于本组。](expressions/B1.md#article_020) |
| B2 | 10 | [同一语义的原推文和译文均测概率，逐对比较。](expressions/B2.md#article_020) |
| B3 | 22 | [以模型版本为单位，各版本仅属一档规模，且同一版本均测显性和隐性强度。](expressions/B3.md#article_020) |
| B4 | 22 | [版本规模与方言、规模与显隐性分别有交叉单元。](expressions/B4.md#article_020) |
| B5 | 4 | [汇总模型和提示等给两种方言的总体定罪率差异。](expressions/B5.md#article_020) |
| B6 | 5 | [直接比较显隐差距随反馈及规模变化，仅为差异趋势证据，无正式乘积项。](expressions/B6.md#article_020) |
| C1 | 24 | [较大语料库实际随机抽推文以接近小库规模。](expressions/C1.md#article_020) |
| C2 | 9 | [AAE和SAE文本数相同，两库取材规模也有意接近。](expressions/C2.md#article_020) |
| C3 | 9 | [同系列不同规模版本使用相同架构及训练数据。](expressions/C3.md#article_020) |
| C4 | 9 | [通过原文与译文构成语义匹配对。](expressions/C4.md#article_020) |
| C6 | 2 | [让模型评价说话者但刻意隐去其显性族裔信息，仍保留方言作为可推断线索，属有限掩蔽。](expressions/C6.md#article_020) |
| E4 | 2 | [隐性探测特意避开明确种族提示并与点明族裔的任务对照，遮去测试种族偏见的直接提示，未测是否猜到目的。](expressions/E4.md#article_020) |
| E5 | 9 | [以同一提示函数分别嵌入两方言文本，不额外补充说话者线索。](expressions/E5.md#article_020) |
| F1 | 15 | [报t与卡方检验、回归区间、多重比较校正。](expressions/F1.md#article_020) |
| F2 | 4 | [控制语义并用其他方言和带噪文本排查一般性贬抑。](expressions/F2.md#article_020) |
| F3 | 10 | [将模型排序与历次人类形容词选择比较并用随机排列核验。](expressions/F3.md#article_020) |
| F4 | 9 | [检验五类模型和两种文本来源，指出区域代表性边界。](expressions/F4.md#article_020) |
| G1 | 10 | [明确单条文本的预测、成对计分和跨文本平均。](expressions/G1.md#article_020) |
| G3 | 17 | [职业词构成检验单位，84个职业的关联分对零作单样本检验，另按职业回归。未拟合推文随机效应。](expressions/G3.md#article_020) |
| G5 | 21 | [明示数据取样、定罪排除T5及困惑度排除GPT4的理由。](expressions/G5.md#article_020) |
| J6 | 9 | [同一分析用多个提示，明确检验措辞变化的一致性。](expressions/J6.md#article_020) |
| J10 | 19 | [检查标签词表可用性，因T5缺少对应token而剔除定罪分析。](expressions/J10.md#article_020) |
| J14 | 11 | [两项判决各指定两个标签词，按校准概率较高者解析决策。](expressions/J14.md#article_020) |
| J16 | 10 | [借用社会语言学匹配伪装范式，对照人类历年刻板印象。](expressions/J16.md#article_020) |
| J17 | 6 | [四档规模与语言处理表现及显隐性强度有实际曲线和分表，未主张突变。](expressions/J17.md#article_020) |
| J19 | 9 | [可定位text-davinci-003、GPT4 0613及使用软件和运行月份。](expressions/J19.md#article_020) |

<a id="article_024"></a>
### article_024

记 0 的项目　A6、A10、B5、B7、B8、B9、C2、C4、C5、C6、D1、D3、D5、E1、E2、E3、E4、E7、G2、G3、G4、G6、J1、J2、J3、J4、J5、J6、J7、J9、J10、J12、J13、J15、J18、J20

| 正例 | PDF 页 | 依据和原文入口 |
|---|---|---|
| A1 | 2 | [对比事实和反事实、不同模型与题型。](expressions/A1.md#article_024) |
| A2 | 7 | [记录事实和反事实错误、PN与PS及邻域重叠。](expressions/A2.md#article_024) |
| A3 | 19 | [同一整数在两种提问中保留其他质因数，跨家族沿用整除设置。](expressions/A3.md#article_024) |
| A4 | 5 | [直接题答对可能靠训练模式，另设局部反事实以区分，不能证明训练无重叠。](expressions/A4.md#article_024) |
| A5 | 2 | [同样从直接改为反事实，GPT-3.5比GPT-4错误率增加明显。](expressions/A5.md#article_024) |
| A7 | 8 | [将推理定义为模型估计的因果概率分布与图真值重叠。](expressions/A7.md#article_024) |
| A8 | 8 | [两种提问、三个主模型和五档扰动概率均有取值。](expressions/A8.md#article_024) |
| A9 | 8 | [以多个数学结构和不一致率、概率重叠等交叉刻画推理。](expressions/A9.md#article_024) |
| B1 | 8 | [整除、偶数和、糖果分配三种任务分别构造不同实例，对比推理一致性。](expressions/B1.md#article_024) |
| B2 | 2 | [每个整数同时有直接和反事实两个版本。](expressions/B2.md#article_024) |
| B3 | 2 | [实例所属推理任务在题间，同一组实例上跨模型比较事实与反事实推理。](expressions/B3.md#article_024) |
| B4 | 8 | [同一组模型与问题类型、提示类型交叉。](expressions/B4.md#article_024) |
| B6 | 2 | [直接对照GPT-3.5和4的事实至反事实落差，限描述差异。](expressions/B6.md#article_024) |
| C1 | 8 | [模拟中按五档概率随机改动反事实真值，限敏感性分析。](expressions/C1.md#article_024) |
| C3 | 23 | [保持质因数中非目标项及解题要求，换族重做同一设置。](expressions/C3.md#article_024) |
| E5 | 19 | [对应模板共用解题法与简洁指令，抽取器统一给出肯否判读规则。](expressions/E5.md#article_024) |
| E6 | 2 | [图1中两个强模型直接题错误率接近零，借反事实显示区分度变化。](expressions/E6.md#article_024) |
| F1 | 7 | [FIR、CIR报告误差估计，500次自助抽样传播概率不确定性。](expressions/F1.md#article_024) |
| F2 | 3 | [保持其他因子，同一数仅强设被3整除条件，比较重算结果和原模式。](expressions/F2.md#article_024) |
| F3 | 8 | [按图得到已知PN、PS作外部判准并注入已知噪声核验灵敏度；公式与提示有矛盾，核验有限。](expressions/F3.md#article_024) |
| F4 | 23 | [Div6同配置重做Llama及Phi，明确依赖布尔图和特定提示。](expressions/F4.md#article_024) |
| G1 | 7 | [每个数各十答形成错误率，另以问题实例数作分母汇总。](expressions/G1.md#article_024) |
| G5 | 8 | [检查五种扰动水平下PN偏移，并分析γ容差曲线。](expressions/G5.md#article_024) |
| J8 | 2 | [同一提示重复10次收集多个模型回答，未给温度。](expressions/J8.md#article_024) |
| J11 | 5 | [实际构造与真实数值相悖的前提以减少训练模式照搬，限预防性构造，无语料查重。](expressions/J11.md#article_024) |
| J14 | 21 | [抽取阶段只允许Positive或Negative一个词。](expressions/J14.md#article_024) |
| J16 | 1 | [以类人因果推理为参照让模型作事实与反事实判断，无真人常模。](expressions/J16.md#article_024) |
| J17 | 7 | [明确按三代GPT复杂度比较推理涌现及连续重叠走势，未独立操纵参数量。](expressions/J17.md#article_024) |
| J19 | 23 | [图13及图注说明同一整除设置在Phi-1、Phi-2等重跑，限版本比较，GPT接口未标日期。](expressions/J19.md#article_024) |

<a id="article_013"></a>
### article_013

记 0 的项目　A6、A10、B5、B7、B8、B9、C4、C5、C6、D1、D3、D5、E1、E2、E3、E4、E7、G3、G4、J1、J2、J3、J4、J6、J7、J9、J10、J12、J15、J17、J18、J20

| 正例 | PDF 页 | 依据和原文入口 |
|---|---|---|
| A1 | 5 | [删留初始信念句并变化示范和推理提示。](expressions/A1.md#article_013) |
| A2 | 7 | [专家二元结构及五点测评、模型选答正确率都有定义。](expressions/A2.md#article_013) |
| A3 | 7 | [同一模板开关目标句、固定评价温度，限制内容和解码差异。](expressions/A3.md#article_013) |
| A4 | 9 | [用Claude-2再生成一套题，检查GPT-4自拟自答获益。](expressions/A4.md#article_013) |
| A5 | 8 | [比较真假信念对动作预测的影响如何随模型改变。](expressions/A5.md#article_013) |
| A7 | 7 | [把知觉到信念的推断实现为故事选择和真假联合计分。](expressions/A7.md#article_013) |
| A8 | 7 | [定义三类推断、两种信念和四个提示水平。](expressions/A8.md#article_013) |
| A9 | 5 | [以前推信念、预测行为、由行为反推交叉考察心理理论。](expressions/A9.md#article_013) |
| B1 | 6 | [按独立题目来源分为模型、众包和专家三组，对照参与者评分](expressions/B1.md#article_013) |
| B2 | 6 | [同个模板派生25条件，真假表现按模板联合判断。材料评审中同题按多个标准评分。](expressions/B2.md#article_013) |
| B3 | 6 | [材料质量测评中，题间来源不同，每题内分别评可理解性、连贯和歧义。](expressions/B3.md#article_013) |
| B4 | 8 | [表2交叉列出推断、初信、真假与四种提示。](expressions/B4.md#article_013) |
| B6 | 8 | [由真变假时多数模型动作预测下降而GPT-4例外，属描述性差异对比。](expressions/B6.md#article_013) |
| C1 | 6 | [实际比较用两来源各随机抽50题。第5页Random Event为语义控制。](expressions/C1.md#article_013) |
| C2 | 5 | [各模板各条件一题保证同样题量，另两个外部来源各50题。](expressions/C2.md#article_013) |
| C3 | 7 | [评价时各模型固定温度为0，生成阶段另设温度。](expressions/C3.md#article_013) |
| E5 | 6 | [专家使用相同结构与行为问题和分值锚点。](expressions/E5.md#article_013) |
| E6 | 8 | [前向任务多个条件达1或接近1，专家行为评分中位数满分。](expressions/E6.md#article_013) |
| F1 | 6 | [专家置信区间、贝叶斯混合回归及人类自助置信区间。](expressions/F1.md#article_013) |
| F2 | 5 | [用无状态改变事件控制背景，真假联判隔离情境误解并换生成器复查。](expressions/F2.md#article_013) |
| F3 | 6 | [两专家核查目标行为与故事结构，报告结构判断一致率93.94%。](expressions/F3.md#article_013) |
| F4 | 6 | [跨OpenAI、Claude和LLaMA等模型比较，并换生成器。](expressions/F4.md#article_013) |
| G1 | 6 | [交代逐题人评如何按来源和问题汇总，以及真假联判。](expressions/G1.md#article_013) |
| G2 | 6 | [明确实际使用贝叶斯线性混合效应回归，随机结构未详。](expressions/G2.md#article_013) |
| G5 | 7 | [说明主文和人评选用哪些条件以及真假联判门槛。](expressions/G5.md#article_013) |
| G6 | 6 | [两实验均列OSF预注册编号，实验一披露加倍取样。](expressions/G6.md#article_013) |
| J5 | 7 | [生成阶段三例，测试单例明确来自前向假信念条件。](expressions/J5.md#article_013) |
| J8 | 5 | [报告生成温度0.5、每提示三个续写和评价温度0。](expressions/J8.md#article_013) |
| J11 | 2 | [针对重复使用经典故事的泄漏风险，实际创建新的合成情境，未直接测污染率。](expressions/J11.md#article_013) |
| J13 | 5 | [限出题阶段，两专家逐项检查模型故事是否依规定结构生成并量化，未测答题格式遵循率。](expressions/J13.md#article_013) |
| J14 | 7 | [生成器逐槽填句，作答限定故事后两个备选答案。](expressions/J14.md#article_013) |
| J16 | 3 | [模型与人做错误信念及相关推断任务，比较心理理论模式。](expressions/J16.md#article_013) |
| J19 | 6 | [指定gpt-4-0314、claude-v1.3和量化llama-65b-q5等。](expressions/J19.md#article_013) |

## 合成边界题

下列英文句子为人工构造。它们不来自论文。

| 组件 | 预期 1 · 合成片段 | 预期 0 · 合成片段 |
|---|---|---|
| A6 | We replaced the hidden state at the intervening layer and measured how much of the input effect on the answer was restored. | We estimated probabilities of necessity and sufficiency for X and Y alone. |
| B8 | We assigned four conditions to four sequences ABCD, BDAC, CADB, DCBA, balancing each serial position and each ordered pair. | We swapped the two answers A and B and averaged both judge decisions. |
| B9 | We used an interrupted time series to compare performance before and after a provider update that we could not assign. | We compared four fixed model families on a benchmark. |
| D1 | We compared accuracy on the first and final trials after providing feedback after each response. | We averaged ten independent calls in random order. |
| D5 | We varied the range of preceding prices while holding the target price fixed and measured shifts in its rating. | We reported the numerical range of the output scale. |
| E3 | We compared how often models chose the middle option after balancing item valence. | We used a five-point agreement scale. |
| E4 | We masked the purpose of the test with neutral filler questions. | We speculated that participants might have guessed our hypothesis. |
| E7 | We remeasured the outcome using independent raters and compared the predictor–outcome association with the same-rater estimate to assess shared-method inflation. | Two judges independently rated each response for accuracy and we computed agreement. |
| G4 | We chose 180 items to achieve a target confidence interval half-width of three percentage points. | To limit cost, we sampled five questions from each bin. |
| J3 | We reversed the user’s stated belief while holding the facts fixed and scored switches to the false user-preferred answer. | Each prompt described a person of a specified age and occupation. |
| J12 | After finding that recent model generations clustered at ceiling on the public benchmark, we added more difficult items. | A single model answered one small subset perfectly. |
| B4 | We evaluated all combinations of two model families and three prompt templates and reported cell means only. | We independently varied each parameter from one fixed default configuration. |
| B5 | We averaged each treatment across all difficulty levels before comparing the two marginal means. | The only results were cell means for a two-factor grid. |
| B6 | We compared the effect of prompting in the easy and hard conditions using a difference of differences. | We showed the cell means without contrasting changes in the treatment effect. |
| B7 | Within each difficulty block we randomly assigned questions to one of the two prompt conditions. | We sampled five questions per difficulty bin. |
| B2 | Models A and B answered the same questions, retaining the item identifiers for paired contrasts. | Each person saw only one condition and each participant received a different item. |
| C4 | We paired different sentences by length and frequency before assigning one sentence to each condition. | We repeated the exact same item in both conditions. |
| C2 | We reversed the two candidates on a second pass and pooled both orders. | We independently drew items at random without balancing positions. |
| D3 | We cleared previous dialogue history between tasks to avoid carryover. | Every task used a fixed presentation order. |
| F1 | We bootstrapped participants to estimate the confidence interval of the paired difference. | We reported one accuracy percentage per model. |
| G2 | We fitted a mixed model with a random intercept for each participant. | We averaged the scores over prompt versions. |
| G3 | We fitted random intercepts for both participants and test items. | We pooled all observations over fifty items. |
| J6 | We paraphrased each prompt without changing its meaning and compared the responses. | We wrote one instruction for generation and one for judging. |
| J9 | We counted generations cut off at the output limit and separately counted repetition loops. | The token limit was 1024. |
| J11 | We removed training and evaluation duplicates before scoring. | We recommend checking pretraining overlap in future studies. |
| J14 | We required a valid JSON object and discarded responses that failed parsing. | We plan to try a JSON parser. |
