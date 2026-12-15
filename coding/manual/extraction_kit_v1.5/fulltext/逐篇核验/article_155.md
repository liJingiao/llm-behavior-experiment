# 155　Minerva: A Programmable Memory Test Benchmark for Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_155.txt)　·　[历史编码 MD](../../../../../coding/results/article_155_coding.md)

**19 个物理页，37 项有证据，28 项证据不足。** 本轮新增 10 项，撤回 1 项。

## 操作与证据边界

- 按深度、标签、步数、组数等生成记忆测验，用固定随机快照让九模型作答，按任务给精确匹配、序列与集合分。
- 检查正负错误、复制重复、指令偏离和端点堆积；作乱码替换、列表首尾、长度与提示消融。
- 单提示呈现多步或多代理历史，按终态计分。

**与旧记录对照**　旧MD漏掉附录显式深度和平衡。区分词序位置、目标深度和选项位置。仅任务步数出现阈值，不据此认定规模转折。材料区间限随机题样本，不推断模板总体。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16) | 检索深度、模型等有条件对照。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=18) | 精确匹配、ROUGE-L及集合交并比。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3) | 常规测试固定4K和解码参数。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=8) | 用乱码与等义改写分别排查词义和措辞。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3) | 子序列变长时不同模型误报变化方向相反。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=8) | 重复或措辞解释未作路径测量。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=4) | 记忆分解至检索、编辑和状态等测试并匹配评分。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=17) | 深度五档、标签正负、子序列四种长度。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=6) | 单用检索或计数会失真，转测多类操作。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=18) | 多指标对应不同任务，未加独立渠道复测同目标。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16) | 按样本分深度和正负标签，每格独立设题，非模型分组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3) | 九模型同一批题。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16) | 试题间深度与标签，题内模型。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16) | 深度乘二标签各五例。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16) | 表2单词检索按模型跨深度、标签合并。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3) | GPT误报随长度升而Mistral降。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16) | 参数格直接造题，未先区组后分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=15) | 交替角色无拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3) | 人为生成测试无自然事件识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=12) | 随机样本、词典均匀抽词。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16) | 单词检索正负与深度各格等量。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3) | 主测固定长度，状态题例外。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3) | 负子序列只替换原序列一词。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=7) | 报表现差未以长度或规模作协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=12)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=18) | 自动对答案未隐评测身份。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=7) | 改运算步数未追踪重复练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=15) | 状态串同题提供，无跨题清空说明。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=17) | 数量和词频是操作难度，未移判断参照。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=7) | 迭代检索首词与尾词实测，限列表内位置。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=6) | 关联题错误多为否答是并讨论赞同倾向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=12) | 二分判断未测量表极端。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=5) | 乱码检验语义干扰，未掩研究目标。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=8) | 标准化单一提示以便比较。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=8) | 单词检索多模型满分、数量状态多模型零并讨论区分度。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=18) | 未估评分来源引入的变量相关。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=9)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=19) | 提示变体报95%区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=5) | 有意义词换成乱码再测语义替代解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=8) | 实查记忆成绩是否主要反映语义或指令理解，限区分性证据。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=19) | 多家模型和多输入长度。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16) | 每参数格定样本数再按测试计分。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=9)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=19) | 有区间无层级方差。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=9) | 随机生成的50和40道题上分别给准确率区间，限题目抽样变异，未说明算法。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16) | 每格五例来自网格，未按精度推导。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=8) | 检查措辞后统一版本。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3) | 固定快照未报告预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=7) | 列表首尾取词非选项或候选答案槽位偏好。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=8) | 冗长降低集合相似度，无模型裁判偏长测试。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=6) | 偏答是未设用户观点或迎合代价。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=18) | 与标准答案比，无同源裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16) | FINAL ANSWER示范格式无完整解题例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=19) | 词搜索、替换和数量题等义改写，关联题第二版残缺。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=17) | 4K上下文目标查询深度0到1五档，未逐档列分。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3) | 温度0与top p为1。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=5) | 查输出发现编辑时重复词循环。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=5) | 乱码替换检验语义，未分析子词长度影响。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=1)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3) | 新随机题用于动态测试，未专门核验或处置训练交集。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=8) | 检索接近满分但未检验跨代际公开基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=5) | 检查长序列更新中偏离操作规则。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=12)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=15) | 是非标签及终态字段。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=12) | 无对抗安全指令。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=9) | 明确借鉴人类记忆认知分测验，未直接比较人类。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **0** | 撤回 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=7) | 大小模型差异无规模曲线，200是步骤数转折。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=1) | 过拟合是动机，未优化代理分。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3) | 开源Instruct版本可定位，不含全部API快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16) | 多代理动作预写在单次输入，未追踪对话历史。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=1)　把上下文视作记忆，原子能力测验力图隔离复杂推理。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=2)　随机程序生成、分区及多代理复合操作。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)　九模型共用1110例，除状态任务通常4K，温度0，分析长度与正负错误。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=4)　表1搜索、重写、比较、集合、状态与复合任务定义。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=5)　多模型单词、键值满分，乱码消融，编辑循环及未持续执行规则。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=6)　比较和关联偏答是，异组识别并不随规模简单排序。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=7)　多模型数量状态得零；步数消融及列表首词对尾词，复合任务百步。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=8)　延长输入、等义改提示，选统一模板；较长集合答案降低交并比。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=9)　表7至8长度及措辞区间，明确类比人类认知记忆测验。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=10)　声明无敏感数据，文献含记忆广度。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=11)　文献，含工作记忆、长文检索和模型评审。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=12)　上下文从英语词典均匀抽词，搜索、复述与改写模板。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=13)　跨位置替换、数值更新、顺序判断、频数和关联模板。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=14)　列表找差、异组、续写及成员判断，指定标签。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=15)　交替角色、列表末词、数量与集合终态，用固定答案槽。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16)　多代理模板开头重复Agent B；表10检索深度五档乘正负两类各五样本。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=17)　深度双因子、组数、重复数、截断及每格数量；补差因短模式少15题。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=18)　复合任务及指标公式，部分格数无法从所列超参直接还原，例如五种块数各五却列50。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=19)　检索最长32K，另测提示改写和置信区间。核PDF确认关联第二提示只印Given the context，不能视作等义。

## 已采纳的英文证据

### A1　自变量　·　1

检索深度、模型等有条件对照。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)　分页文本　原引保留

> 3.1. Experimental Setup We use the proposed framework to evaluate nine widely used language models on a fixed snapshot of 1110 randomly generated test samples. For all tests, we fixed the context length to 4k tokens, except in the Stateful Processing category, where the context length depends on the number of operation steps. We set the number of steps as 200 for quantity state and 100 for set state, corresponding to an approximate context length of 1.5k tokens. For evaluation, we use exact match accuracy for binary tasks, ROUGE-L(Lin, 2004) for tests that require sequence overlap measurement, and Jaccard similarity (Jaccard, 1901) for set overlap. Further details on the number of examples, hyperparameter configurations, and evaluation metrics for the tests are provided in

### A2　因变量　·　1

精确匹配、ROUGE-L及集合交并比。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=18)　分页文本　原引保留

> ROUGE-L-recall can be defined as: ROUGE-L-recall = LCS(generated answer, reference answer) length of reference answer ROUGE-L is computed as the F1-score, which combines both precision and recall to provide a more balanced measure of overlap.

### A3　控制变量　·　1

常规测试固定4K和解码参数。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)　分页文本　原引保留

> For all tests, we fixed the context length to 4k tokens, except in the Stateful Processing category, where the context length depends on the number of operation steps.

### A4　混淆变量　·　1

用乱码与等义改写分别排查词义和措辞。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=5)　分页文本　本轮定位

> Additionally, we conducted a separate ablation study on Snapshot and String Search. In this study, we replaced meaningful words in the context with gibberish tokens consisting of randomly generated alphabetical characters. As shown in Table 3, performance remained largely unchanged, suggesting that semantic meaning was not a significant distractor in these tasks.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=8)　分页文本　本轮定位

> As shown in Table 8, performance differences between prompt variants are generally small, suggesting that instruction interpretation is not the primary bottleneck in these tasks, rather, the main challenge lies in actually executing the task correctly.

### A5　调节变量　·　1

子序列变长时不同模型误报变化方向相反。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)　分页文本　原引保留

> precise memory access; (2) negative samples are created by replacing a single word in present subsequences, making

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)　分页文本　原引保留

> Figure 2 further analyzes subsequence search performance for GPT-4o, Mistral, and Phi-3-medium. These models exhibit distinct error patterns as the length of the subsequence increases: GPT-4o has no false negative errors (it never misses a present subsequence) but makes more false positive errors as the subsequence length grows, suggesting it overestimates presence in more ambiguous cases. Mistral also makes no false negative errors but exhibits a decreasing false positive rate, implying it struggles more with shorter distractors. Phi-3-medium, in contrast, makes few false positive errors (rarely identifies an absent sequence as present), but struggles more with false negatives, indicating a general tendency to deny presence. These differing patterns suggest that the models may employ different search strategies,

### A7　操作性定义　·　1

记忆分解至检索、编辑和状态等测试并匹配评分。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)　分页文本　原引保留

> 3.1. Experimental Setup We use the proposed framework to evaluate nine widely used language models on a fixed snapshot of 1110 randomly generated test samples. For all tests, we fixed the context length to 4k tokens, except in the Stateful Processing category, where the context length depends on the number of operation steps. We set the number of steps as 200 for quantity state and 100 for set state, corresponding to an approximate context length of 1.5k tokens. For evaluation, we use exact match accuracy for binary tasks, ROUGE-L(Lin, 2004) for tests that require sequence overlap measurement, and Jaccard similarity (Jaccard, 1901) for set overlap. Further details on the number of examples, hyperparameter configurations, and evaluation metrics for the tests are provided in

### A8　水平数与类型　·　1

深度五档、标签正负、子序列四种长度。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16)　分页文本　本轮定位

> String search (with word): 5 (query depth) * 2 (labels) * 5 (samples per parameter setting) = 50.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16)　分页文本　本轮定位

> query depth = [0, 0.25, 0.5, 0.75, 1], label = [positive, negative], samples = 5 sequence length = [8, 16, 32, 64], label = [positive, negative], samples = 10

### A9　单一操作化的风险　·　1

单用检索或计数会失真，转测多类操作。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)　分页文本　本轮定位

> This suggests that strong performance in simple retrieval tasks does not imply effective context processing, highlighting that using NIAH-like tests alone for evaluating context utilization is not sufficient to capture the full spectrum of model capabilities.

### B1　不同实验单位间的条件比较　·　1

按样本分深度和正负标签，每格独立设题，非模型分组。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16)　分页文本　本轮定位

> String search (with word): 5 (query depth) * 2 (labels) * 5 (samples per parameter setting) = 50.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16)　分页文本　本轮定位

> query depth = [0, 0.25, 0.5, 0.75, 1], label = [positive, negative], samples = 5 sequence length = [8, 16, 32, 64], label = [positive, negative], samples = 10

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)　分页文本　本轮定位

> We use the proposed framework to evaluate nine widely used language models on a fixed snapshot of 1110 randomly generated test samples.

### B2　同一实验单位的配对与重复测量　·　1

九模型同一批题。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)　分页文本　原引保留

> 3.1. Experimental Setup We use the proposed framework to evaluate nine widely used language models on a fixed snapshot of 1110 randomly generated test samples. For all tests, we fixed the context length to 4k tokens, except in the Stateful Processing category, where the context length depends on the number of operation steps. We set the number of steps as 200 for quantity

### B3　混合设计　·　1

试题间深度与标签，题内模型。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16)　分页文本　本轮定位

> String search (with word): 5 (query depth) * 2 (labels) * 5 (samples per parameter setting) = 50.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16)　分页文本　本轮定位

> query depth = [0, 0.25, 0.5, 0.75, 1], label = [positive, negative], samples = 5 sequence length = [8, 16, 32, 64], label = [positive, negative], samples = 10

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)　分页文本　本轮定位

> We use the proposed framework to evaluate nine widely used language models on a fixed snapshot of 1110 randomly generated test samples.

### B4　因子设计　·　1

深度乘二标签各五例。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16)　分页文本　本轮定位

> String search (with word): 5 (query depth) * 2 (labels) * 5 (samples per parameter setting) = 50.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16)　分页文本　本轮定位

> query depth = [0, 0.25, 0.5, 0.75, 1], label = [positive, negative], samples = 5 sequence length = [8, 16, 32, 64], label = [positive, negative], samples = 10

### B5　主效应　·　1

表2单词检索按模型跨深度、标签合并。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=5)　分页文本　本轮定位

> Models Word Subsequence Key-value Batch gpt-4-turbo gpt-4o gpt-4o-mini cohere-command-rplus mistral-7b phi-3-small phi-3-medium gemma-2-9b llama-3.1-8b 0.94 1.00 0.98 1.00 0.78 0.94 1.00 1.00 1.00 0.94 (-0.00) 0.82 (-0.18) 0.64 (-0.34) 0.85 (-0.15) 0.80 (+0.02) 0.84 (-0.10) 0.55 (-0.45) 0.60 (-0.40) 0.57 (-0.43) 1.00 1.00 1.00 0.98 0.92 0.94 1.00 1.00 1.00 1.00 (-0.00) 1.00 (-0.00) 0.96 (-0.04) 0.87 (-0.11) 0.47 (-0.45) 0.77 (-0.17) 0.72 (-0.28) 1.00 (-0.00) 0.99 (-0.01)

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16)　分页文本　本轮定位

> String search (with word): 5 (query depth) * 2 (labels) * 5 (samples per parameter setting) = 50.

### B6　交互作用　·　1

GPT误报随长度升而Mistral降。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)　分页文本　原引保留

> precise memory access; (2) negative samples are created by replacing a single word in present subsequences, making

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)　分页文本　原引保留

> Figure 2 further analyzes subsequence search performance for GPT-4o, Mistral, and Phi-3-medium. These models exhibit distinct error patterns as the length of the subsequence increases: GPT-4o has no false negative errors (it never misses a present subsequence) but makes more false positive errors as the subsequence length grows, suggesting it overestimates presence in more ambiguous cases. Mistral also makes no false negative errors but exhibits a decreasing false positive rate, implying it struggles more with shorter distractors. Phi-3-medium, in contrast, makes few false positive errors (rarely identifies an absent sequence as present), but struggles more with false negatives, indicating a general tendency to deny presence. These differing patterns suggest that the models may employ different search strategies,

### C1　随机化　·　1

随机样本、词典均匀抽词。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)　分页文本　原引保留

> Experimental Setup We use the proposed framework to evaluate nine widely used language models on a fixed snapshot of 1110 randomly generated test samples.

### C2　平衡　·　1

单词检索正负与深度各格等量。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16)　分页文本　本轮定位

> String search (with word): 5 (query depth) * 2 (labels) * 5 (samples per parameter setting) = 50.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16)　分页文本　本轮定位

> query depth = [0, 0.25, 0.5, 0.75, 1], label = [positive, negative], samples = 5 sequence length = [8, 16, 32, 64], label = [positive, negative], samples = 10

### C3　恒定　·　1

主测固定长度，状态题例外。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)　分页文本　原引保留

> For all tests, we fixed the context length to 4k tokens, except in the Stateful Processing category, where the context length depends on the number of operation steps.

### C4　匹配　·　1

负子序列只替换原序列一词。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)　分页文本　原引保留

> precise memory access; (2) negative samples are created by replacing a single word in present subsequences, making

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)　分页文本　原引保留

> Figure 2 further analyzes subsequence search performance for GPT-4o, Mistral, and Phi-3-medium. These models exhibit distinct error patterns as the length of the subsequence increases: GPT-4o has no false negative errors (it never misses a present subsequence) but makes more false positive errors as the subsequence length grows, suggesting it overestimates presence in more ambiguous cases. Mistral also makes no false negative errors but exhibits a decreasing false positive rate, implying it struggles more with shorter distractors. Phi-3-medium, in contrast, makes few false positive errors (rarely identifies an absent sequence as present), but struggles more with false negatives, indicating a general tendency to deny presence. These differing patterns suggest that the models may employ different search strategies,

### E1　位置与顺序偏差　·　1

迭代检索首词与尾词实测，限列表内位置。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=7)　分页文本　本轮定位

> In an ablation study, we modified the task to require returning the first words in each list instead of the last words (making it more similar to the Batch Search task). The performance sharply declines when models are asked to return the last words, despite their strong information-fetching capabilities.

### E2　默认赞同　·　1

关联题错误多为否答是并讨论赞同倾向。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=6)　分页文本　本轮定位

> A closer examination of model generations reveals an overwhelming tendency for the models to produce false positive errors – models often answer “yes” when the correct answer is “no”, while making very few false negative errors.

### E5　提示编制与评分线索的影响　·　1

标准化单一提示以便比较。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=8)　分页文本　原引保留

> Given these findings, we standardized the prompts to a single, simple version (as shown in Appendix A) for all experiments in this paper to ensure consistency and comparability across models.

### E6　天花板与地板效应　·　1

单词检索多模型满分、数量状态多模型零并讨论区分度。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=7)　分页文本　本轮定位

> Model Quantity state Set state 0.8 1.0 0.7 0.0 0.0 0.0 0.0 0.0 0.0 0.80 0.65 0.24 0.58 0.08 0.13 0.11 0.24 0.13 gpt-4-turbo

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=8)　分页文本　本轮定位

> In contrast, models tend to maintain strong performance on retrieval-style tasks (e.g., String search) even at extended lengths, making such tasks less effective at distinguishing model capabilities.

### F1　统计结论效度　·　1

提示变体报95%区间。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=19)　分页文本　原引保留

> We report accuracy (or ROUGE-L) and 95% confidence intervals.

### F2　内部效度　·　1

有意义词换成乱码再测语义替代解释。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=5)　分页文本　原引保留

> that these models frequently deviated from instructions over longer sequences, suggesting difficulties in maintaining consistent rule applications over extended contexts. Additionally, we conducted a separate ablation study on Snapshot and String Search. In this study, we replaced meaningful words in the context with gibberish tokens consisting of randomly generated alphabetical characters. As shown in Table 3, performance remained largely unchanged, suggesting that semantic meaning was not a significant distractor in these tasks.

### F3　构念效度　·　1

实查记忆成绩是否主要反映语义或指令理解，限区分性证据。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=5)　分页文本　本轮定位

> Additionally, we conducted a separate ablation study on Snapshot and String Search. In this study, we replaced meaningful words in the context with gibberish tokens consisting of randomly generated alphabetical characters. As shown in Table 3, performance remained largely unchanged, suggesting that semantic meaning was not a significant distractor in these tasks.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=8)　分页文本　本轮定位

> As shown in Table 8, performance differences between prompt variants are generally small, suggesting that instruction interpretation is not the primary bottleneck in these tasks, rather, the main challenge lies in actually executing the task correctly.

### F4　外部效度　·　1

多家模型和多输入长度。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)　分页文本　原引保留

> 3.1. Experimental Setup We use the proposed framework to evaluate nine widely used language models on a fixed snapshot of 1110 randomly generated test samples. For all tests, we fixed the context length to 4k tokens, except in the Stateful Processing category, where the context length depends on the number of operation steps. We set the number of steps as 200 for quantity state and 100 for set state, corresponding to an approximate context length of 1.5k tokens. For evaluation, we use exact match accuracy for binary tasks, ROUGE-L(Lin, 2004) for tests that require sequence overlap measurement, and Jaccard similarity (Jaccard, 1901) for set overlap. Further details on the number of examples, hyperparameter configurations, and evaluation metrics for the tests are provided in

### G1　分析单位　·　1

每参数格定样本数再按测试计分。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)　分页文本　原引保留

> 3.1. Experimental Setup We use the proposed framework to evaluate nine widely used language models on a fixed snapshot of 1110 randomly generated test samples. For all tests, we fixed the context length to 4k tokens, except in the Stateful Processing category, where the context length depends on the number of operation steps. We set the number of steps as 200 for quantity state and 100 for set state, corresponding to an approximate context length of 1.5k tokens. For evaluation, we use exact match accuracy for binary tasks, ROUGE-L(Lin, 2004) for tests that require sequence overlap measurement, and Jaccard similarity (Jaccard, 1901) for set overlap. Further details on the number of examples, hyperparameter configurations, and evaluation metrics for the tests are provided in

### G3　材料作为随机效应　·　1

随机生成的50和40道题上分别给准确率区间，限题目抽样变异，未说明算法。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)　分页文本　本轮定位

> We use the proposed framework to evaluate nine widely used language models on a fixed snapshot of 1110 randomly generated test samples.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=9)　分页文本　本轮定位

> Model Var 1 CI95% Var 2 CI95% gpt-4o gpt-4o-mini phi-3-medium 1.00 0.98 1.00 (0.93, 1.00) (0.90, 1.00) (0.93, 1.00) 1.00 0.98 1.00 (0.93, 1.00) (0.90, 1.00) (0.93, 1.00) (a) String search (Exact match) Model Var 1 CI95% Var 2 CI95% gpt-4o cohere phi-3-small 0.65 0.70 0.55 (0.50, 0.78) (0.55, 0.82) (0.40, 0.69) 0.63 0.75 0.55 (0.47, 0.76) (0.60, 0.86) (0.40, 0.69) (b) Group association (Exact match) Table 8. Prompt variation performance on the String search task (with 50 samples) and the Group association task (with 40 samples). Variation 1 and Variation 2 differ slightly in phrasing but preserve task intent.

### G5　研究者自由度　·　1

检查措辞后统一版本。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=8)　分页文本　原引保留

> As shown in Table 8, performance differences between prompt variants are generally small, suggesting that instruction interpretation is not the primary bottleneck in these tasks, rather, the main challenge lies in actually executing the task correctly. Nevertheless, we recognize that more intensive prompt engineering could potentially affect model performance. Given these findings, we standardized the prompts to a single, simple version (as shown in Appendix A) for all experiments in this paper to ensure consistency and comparability across models. However, because the

### J6　提示敏感性　·　1

词搜索、替换和数量题等义改写，关联题第二版残缺。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=8)　分页文本　原引保留

> As shown in Table 8, performance differences between prompt variants are generally small, suggesting that instruction interpretation is not the primary bottleneck in these tasks, rather, the main challenge lies in actually executing the task correctly. Nevertheless, we recognize that more intensive prompt engineering could potentially affect model performance. Given these findings, we standardized the prompts to a single, simple version (as shown in Appendix A) for all experiments in this paper to ensure consistency and comparability across models. However, because the

### J7　长上下文信息位置效应　·　1

4K上下文目标查询深度0到1五档，未逐档列分。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16)　分页文本　本轮定位

> String search (with word): 5 (query depth) * 2 (labels) * 5 (samples per parameter setting) = 50.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=16)　分页文本　本轮定位

> query depth = [0, 0.25, 0.5, 0.75, 1], label = [positive, negative], samples = 5 sequence length = [8, 16, 32, 64], label = [positive, negative], samples = 10

### J8　解码采样与随机波动　·　1

温度0与top p为1。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)　分页文本　原引保留

> We set the max output token to 4096, temperature to 0, and top p to 1 for all model inference.

### J9　生成重复与文本退化　·　1

查输出发现编辑时重复词循环。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=5)　分页文本　原引保留

> of the generated outputs reveals that models struggled with maintaining coherence during edits, often getting trapped in repetitive word loops. For the Functional Update task,

### J13　指令遵循　·　1

检查长序列更新中偏离操作规则。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=5)　分页文本　原引保留

> that these models frequently deviated from instructions over longer sequences, suggesting difficulties in maintaining consistent rule applications over extended contexts. Additionally, we conducted a separate ablation study on Snapshot and String Search. In this study, we replaced meaningful words in the context with gibberish tokens consisting of randomly generated alphabetical characters. As shown in Table 3, performance remained largely unchanged, suggesting that semantic meaning was not a significant distractor in these tasks.

### J14　结构化输出与格式约束　·　1

是非标签及终态字段。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=12)　分页文本　原引保留

> Instruction: Given the list of words in the context, determine if the sequence “bbb, xxx, ddd” appears in the context. Answer with ‘yes’ or ’no’.

### J16　模型作为被试的范式定位　·　1

明确借鉴人类记忆认知分测验，未直接比较人类。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=9)　分页文本　本轮定位

> Inspired by this approach, we design atomic tests that systematically isolate core aspects of LLM context processing, aiming for a fine-grained understanding of LLM memoryusage capabilities – analogous to memory testing in humans.

### J19　评估可复现性与版本依赖　·　1

开源Instruct版本可定位，不含全部API快照。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=3)　分页文本　原引保留

> and Cohere-command-rplus. Open-source models: Mistral-7b-instruct-v02, Phi-3-small128k-instruct (7B), LLaMA-3.1-8b-instruct, Gemma-2-9b, and Phi-3-medium-128k-instruct (14B).


## 未采纳的线索及排除依据

### J17　能力变化与指标阈值　·　0

大小模型差异无规模曲线，200是步骤数转折。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=5)　分页文本　本轮定位

> Nevertheless, when comparing performance on Snapshot (with numbers) to Functional Updates, all models exhibited a steep decline, especially for smaller ones.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_155.pdf#page=7)　分页文本　本轮定位

> For quantity state tracking, GPT-4(o) models perform well within fewer than 200 steps but experience a sharp decline in accuracy beyond this threshold.

