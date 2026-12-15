# 120　Episodic Memories Generation and Evaluation Benchmark for Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_120.txt)　·　[历史编码 MD](../../../../../coding/results/article_120_coding.md)

**49 个物理页，38 项有证据，27 项证据不足。** 本轮新增 3 项，撤回 0 项。

## 操作与证据边界

- 抽取合成事件、指定段位，分结构和语义两步验证，失败重试再删，交叉编题分档限额。
- 六模型比较全文、检索和微调；严格识别微调单事件训练测试重合。
- 裁判抽项计宽松F1；全集正确再估次序。逐题配对检验、秩相关、重抽样。
- 消融分段、顺序、作者和真实性，手查空答错误，计Claude异常，新增领域复测。

**与旧记录对照**　旧MD漏裁判示例和退化；增列题层配对推断。微调单事件测试题全部进入训练，分清原模型污染预防与有意重合，不能按未见题泛化解释。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=8)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=38)、[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=41) | 模型与记忆策略、检索粒度、叙事顺序均改变。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=10) | 召回用宽松F1，另报最新、全集及序相关。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=36)、[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=41) | 共用系统指令，重排时保持事件、章节和问题。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=40)、[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=41)、[p.42](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=42) | 用另一生成器重做短册检验作者来源偏差。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=9) | 策略改变多事件下降幅度，微调尤甚。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=9)、[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=40) | 线索超载以表现解释，未测中间路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=4)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=30)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=32) | 事件元组转36提示模板，抽项后按明确宽松计数算分。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=7)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=31) | 事件数五档、长短册、模板编号明确。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=10)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=48) | 最新、全集与先后多任务，并跨题材复查表现。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=6)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=44) | 章节先解析再模型验证，空题另人工查错。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=9) | 按线索匹配事件数把问题分成五档并有意均衡题数，检验匹配事件增多是否损及召回。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=8)、[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=41) | 相同问题跨策略和章节顺序评测。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=8) | 匹配数档在题间，同一题内重复测不同记忆策略，按题配对比较。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=9)、[p.42](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=42)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=43) | 模型与策略、数量档及书来源等交叉，不全因子。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=8)、[p.42](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=42)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=43) | 各模型另报合并题档后的顺序检验。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=9) | 明比RAG相对全文优势因模型而异及多事件降幅差。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=31) | 档内限额选题不含二次分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=41) | 时序重排非拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=43)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=44) | 真实性子集无自然干预识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=23)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=29) | 随机采姓名、信息段位及伯努利掩码。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=7)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=31) | 各模板五档每格目标5，稀缺档不足。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=36)、[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=41) | 系统提示恒定，重排只动次序。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=22)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=27)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=29) | 不同作者原始事件相同但各有损失，题去重。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 1 | **1** | 更新引文 | [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=34)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=44) | 真实性比较按需召回数分层，时序评估限提取完整者；无回归。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=24)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=33) | 裁判提示未列来源不足以推断有意盲化。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=16)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=25) | 重复学习留后，返工未验练习效应。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=21)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=37) | 原料分会话和单题模板未说明残留控制。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=9) | 事件频率变化未设判断参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=28)、[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=41) | 量段首偏向，另重排章节检验呈现顺序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=25)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=44) | 布尔质检及空答案不测一概赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=35)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=43) | 相关部分分及真实性等级未测量表风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=36)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=37) | 明示记忆测试，未撤目的线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=24)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=36) | 统一生成模板及作答系统指令。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=9)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=39) | 微调空事件150题F1均值及SD为零，短册单事件近满。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=24)、[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=41) | 换作者不估同源测量导致的预测结果共变。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=8)、[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=41)、[p.46](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=46) | 配对秩检验加Holm，另单侧U及自助均差。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=34)、[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=41) | 保持同题仅改顺序，且全集匹配后隔离取回失败。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=6)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=24)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=35)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=44) | 程序与语义双验刺激、审查部分匹配和空题失败。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=10)、[p.47](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=47)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=48) | 跨新闻科幻复测，限定GPT-4o简单召回。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=7)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=31)、[p.46](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=46) | 逐题下分项评分再按题档或模型汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=8)、[p.46](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=46) | 配对推断未建章节及问题随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=8)、[p.46](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=46) | 据同一问题的模型差配对推断与重抽样，非题项随机截距。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=31) | 每格五题因成本，未按功效估计。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=25)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=31)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=34) | 最多十次再删、题档配额及排序纳入规则明确。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=8)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=38)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=43) | 主结果与消融分列未证预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=33)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=34) | 顺序比对按真值索引，非偏好选项位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=32)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=33)、[p.46](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=46) | 宽松计数和保留异常长答未测裁判独立偏好长度。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=37)、[p.46](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=46) | 自续人类反馈不构成实验者质疑处理。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=24)、[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=41) | 测的是答题者对材料来源的优势，未验同源裁判偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=21)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=34) | 地点提示含样例，排序裁判有两完整示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=36)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=37)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=38) | 三模板配不同记忆输入，未验等义改写稳定性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=23)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=28) | 长册信息限定随机段位并核相对深度分布。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=22)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=25) | 造题种子、失败重试并非解码设置或波动测量。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 保留 | [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=46)、[p.47](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=47) | 计Claude异常附加文本342/685并留入评分，含虚构重复轮次。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=7)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=18) | 各册词元数与他人词表研究非切词分析。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=3)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=32) | 合成预防原题泄漏，另明确微调单事件训练测试重叠，非全程无污染。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=9)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=39) | 短书若干满分未诊断公开基准跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 更新引文 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=24)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=27) | 核段号、实体格式、规定位置及四项实质要求，分轮报失败。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=25)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=33)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=34) | 章节验证、评分和有序匹配均指定JSON。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=37)、[p.45](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=45) | 空答测试虚构，不测安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=19)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=36) | 移植访谈时空等维度及线索回忆，提示亲历，无人对照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=9) | 各模型排名未作规模转折分析。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=9)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=32) | 单事件记忆过拟合未查代理奖励投机。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=23)、[p.47](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=47) | 生成材料模型明确快照，未涵盖所有答题和裁判版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=21)、[p.46](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=46)、[p.47](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=47) | 多轮筛地名与单答伪对话未测跨轮一致性。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=1)　从人类情景记忆及海马索引切入，报告约1万到10万词元上多事件召回困难。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=2)　提出合成防污染，释11库与三种记忆策略。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=3)　由自传记忆访谈引出时空、人物和内容提示，针对捷径、异域干扰与泄漏。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=4)　事件四元组及实体状态，以组合线索测编码特异性与线索超载。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=5)　表1列各组合及最新、时序任务，空答测虚构，百项静态世界构建章节。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=6)　截断几何抽事件，元数据定位段落，置唯一性限制，并以解析和模型双检。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=7)　20与200章配置，题数456及686。造空题按匹配事件数平衡。LLM抽项比正解，宽松F1及全对后秩相关。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=8)　六模型，全文、段检索或单事件微调。全题成对Wilcoxon与Holm排名，RAG相较全文的优势依模型变。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=9)　长册表3均值与SD，微调空题全失、单事件高、多事件降，图4按线索种类、数量看差异。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=10)　多事件仅全匹配后验序，表4另列最近和全集。讨论显式日期、章间独立、领域及训练限制。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=11)　参考文献含统计排序和训练记忆研究，非新证据。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=12)　文献续列测试、数据代码与检索等，访问日不代表实验日。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=13)　综述来源含BPE、访谈和海马时间细胞。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=14)　引用Tulving与稀疏注意等，人脑结果未在本研究重测。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=15)　文献末列RBMT等人类任务。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=16)　对照人类陈述性记忆，重复学习留待后续。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=17)　仿线索召回和陌生提示，不测认知失调。长窗技术是前人工作。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=18)　述检索与参数记忆，词表、重复、因果编辑均为他人发现。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=19)　说明人类访谈转用维度，将感知等统入内容，非原版访谈。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=20)　评旧基准捷径、污染和异域干扰等，列新题原则。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=21)　原子列表Claude生成两倍后去重筛粗，地名分会话筛除不合项。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=22)　随机抽日期姓名、洗牌其余，固定种子，合并细节成五元组。长短册共前缀，万次模拟比较几何与均匀分布。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=23)　均匀抽段数与证据段位、随机文风。列两作者模型及日期。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=24)　提示列字面位置唯一、段序等；精确解析通过后同源模型另核四条。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=25)　四布尔JSON，副角另取姓名；验证最多十次后剔除，拼章。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=26)　547词元跑酷示例含从夜到黎明，单一日历日约束仅自动查。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=27)　200留196，表7分生成器、轮数与失败类别，两者各弃4但非同4件，表8列分布。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=28)　两模型整册位置近均匀，段首偏人物。列线索及答案类型。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=29)　19/196章，去重后非空564/3886。独立半概率掩码替换内外候选，查确为空。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=30)　36模板含全集、最新及时间排列，所需痕迹依线索组合变。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=31)　表11实题与内外空题。每模板每档目标5题，可用不足导致部分格空，终得456/686。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=32)　单事件训练3199及468题，测试同单事件全重叠，其余测试独有。预测项按真项上限截取再算F1。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=33)　裁判拆列表，相关但未明确可给部分分。黑客松答案多项仍得满。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=34)　限定真值至少两项、全集吻合才评次序。给裁判两例，要求保留次序及首个未用索引。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=35)　长册两模型部分匹配约4%和8%，逐例看日期、地名和人名近似给分。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=36)　内容匹配例，示Jackson五日期及加地点后单日期。三种记忆共用系统词。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=37)　图6人名路径，全文和检索均要求仅据材料回答且视作亲历。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=38)　RAG与微调模板；短册排名变动，改章检索取前17作上界。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=39)　短册表13含空题地板，表14按章相较段在短册两事件档反而低，表15提示数与痕迹数交叉。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=40)　长册按线索分组，含时间更易虚构；人类对比未来开展，启动生成来源偏差对照。
- [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=41)　短册两生成来源，单侧U检验。事件、章节、题目不变仅按时序重排。
- [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=42)　表19–21含按生产来源分的模型差异检验。两事件组时序改善，整体未显著。
- [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=43)　表22–23列重排与原始各模型均值、单侧U检验；模型评196章分五档真实性。
- [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=44)　真实性合为两类，再按章组合把题归四组，分档与模型比，人工复查GPT-4o空题24错。
- [p.45](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=45)　单侧检验两模型不现实题更好。17内7外错误，逐回原章节查日期或人物拼错。
- [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=46)　图8 PDF配对548题和自助均差；Claude异常尾巴342/685，分母与686总题不同，保留整答。
- [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=47)　异常单答内重复虚构对话超过320次。另用10月版Claude生成新闻、科幻长短四册。
- [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=48)　GPT-4o在新增域仍多事件下降。列11册、含未作主评的百万词元版本，示新闻样章。
- [p.49](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=49)　附虚构声明，无新增测试。

## 已采纳的英文证据

### A1　自变量　·　1

模型与记忆策略、检索粒度、叙事顺序均改变。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=8)　排版文本　原引保留

> As baseline models for our benchmark, we evaluate several LLMs, including GPT-4o, GPT-4o-mini, Claude 3 Haiku, Claude 3.5 Sonnet, Llama 3.1 405B (instruct) and the recent o1-mini. We consider memory in LLMs as functioning through three primary forms: (1) In-Context Memory, where information is processed within the model’s context window; (2) Retrieval-Augmented Generation (RAG), where external memory is accessed through a vector database; and (3) Parametric Memory via Fine-Tuning, where memory is stored within the model’s parameters.

### A2　因变量　·　1

召回用宽松F1，另报最新、全集及序相关。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=7)　排版文本　原引保留

> semantic comparisons, and not as a judge making subjective assessments. Then, from these predicted and ground truth answers, we compute an optimistic F1-score bound (our primary comparison metric) using a lenient methodology detailed in Appendix B.3.2. For chronological questions, we additionally use Kendall’s τ coefficient: this is applied only to answers that fully match the ground truth, allowing us to assess the correctness of the ordering within this matching set.

### A3　控制变量　·　1

共用系统指令，重排时保持事件、章节和问题。

[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=41)　分页文本　原引保留

> temporal ordering is investigated and quantified by producing a chronologically sorted version of the (default Claude) short book benchmark, maintaining identical events, chapter content, and questions, but reordering chapters chronologically. This ordered book is evaluated on the gpt-4o-mini, gpt-4o, claude-3-haiku, and claude-3-5-sonnet models, and results are provided in Tab. 22 (with the previous

### A4　混淆变量　·　1

用另一生成器重做短册检验作者来源偏差。

[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=41)　分页文本　本轮定位

> We provide the results in Tab. 20, with the previous results using Claude for reference. Overall, we observe mixed performance patterns: • Claude models seem to perform better on Claude books, • GPT models show better performance on Claude books for all questions, except for hallucination questions. We performed additional one-sided Mann-Whitney U tests for assessing whether GPT models perform equally or significantly better, compared to the Claude models. The results are available in Tab. 21, and demonstrates that there is statistical dominance of gpt models over the claude models for the GPT book, contrary to the Claude book.

### A5　调节变量　·　1

策略改变多事件下降幅度，微调尤甚。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=9)　排版文本　原引保留

> overfitting on this type of question, with GPT-4o a close second (0.81). However, as the number of matching events increases, the cue is less specific and becomes overloaded: i.e., for questions with two or more events matching the cue, we observe a consistent decline in performance for all models (F1 ≤0.60). For the fine-tuned model, the decrease is more pronounced (F1 ≤0.37): this

### A7　操作性定义　·　1

事件元组转36提示模板，抽项后按明确宽松计数算分。

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=32)　排版文本　原引保留

> #iditems otherwise. This policy is nevertheless straightforward to tune, since it does not rely on an additional generative model. At the end, the sum of the matching scores S is the quantity that assesses the number of true positives, from which the precision S/#pred and recall S/#gt are computed (with #gt the number of ground truth items and #pred the number of predictions). The F1-score is then computed as their harmonic mean.

### A8　水平数与类型　·　1

事件数五档、长短册、模板编号明确。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=7)　排版文本　原引保留

> To ensure variety in the number of events to be recalled, we filter the corpus of questions to balance the number of queries that correspond to zero, one, two, three to five, and more than five events. More details on this process are provided in Appendix B.2.4.

### A9　单一操作化的风险　·　1

最新、全集与先后多任务，并跨题材复查表现。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=10)　排版文本　原引保留

> chronological ordering to be significantly more involved than latest state recall. Tab. 4 considers all queries involving more than one event, and shows the (i) fraction of exactly matched latest states, (ii) the fraction of exact matches between the predicted set and the whole ground truth set (possibly in a different order) and (iii) the Kendall’s τ computed across the ground truth and the matched states for those exact matches. Results confirm the expectations, and highlight significant challenges in tracking

### A10　单一方法的风险　·　1

章节先解析再模型验证，空题另人工查错。

[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=44)　分页文本　本轮定位

> We manually analyze the answers provided by gpt-4o on the long book (default Claude book) for the questions with empty answers (0 matching events). Of the 150 questions with 0 matching events, 24 (16%) produced incorrect answers.

### B1　不同实验单位间的条件比较　·　1

按线索匹配事件数把问题分成五档并有意均衡题数，检验匹配事件增多是否损及召回。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=7)　分页文本　本轮定位

> To ensure variety in the number of events to be recalled, we filter the corpus of questions to balance the number of queries that correspond to zero, one, two, three to five, and more than five events.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=9)　分页文本　本轮定位

> However, as the number of matching events increases, the cue is less specific and becomes overloaded: i.e., for questions with two or more events matching the cue, we observe a consistent decline in performance for all models (F1 ≤0.60).

### B2　同一实验单位的配对与重复测量　·　1

相同问题跨策略和章节顺序评测。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=8)　排版文本　原引保留

> We evaluate the performance of various models and memory strategies on our benchmark. We mostly report results on the long book and defer an extended set of results to Appendix E. Overall performance comparison. Using the F1-score as our primary metric, we compare models and strategies across all questions. Fig. 3 shows the Critical Difference (CD) plot based on the Wilcoxon signed-rank test (Benavoli et al., 2016) between each pair of algorithm (adjusted by Holm’s method) that allows to rank models according to their average performance on the long book in a

### B3　混合设计　·　1

匹配数档在题间，同一题内重复测不同记忆策略，按题配对比较。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=7)　分页文本　本轮定位

> To ensure variety in the number of events to be recalled, we filter the corpus of questions to balance the number of queries that correspond to zero, one, two, three to five, and more than five events.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=8)　分页文本　本轮定位

> Using the F1-score as our primary metric, we compare models and strategies across all questions.

### B4　因子设计　·　1

模型与策略、数量档及书来源等交叉，不全因子。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=9)　排版文本　原引保留

> Table 3: Performance on recall tasks: average and standard deviation F1-score as a function of the number of events matching a given cue (long book). Number of events matching the cues Memory Model 0 (150) 1 (150) 2 (90) 3-5 (98) 6+ (60) gpt-4o-mini 0.51±0.50 0.54±0.46 0.44±0.36 0.47±0.27 0.50±0.17 gpt-4o 0.84±0.37 0.81±0.38 0.60±0.31 0.57±0.21 0.53±0.14 In-context claude-3-haiku 0.84±0.37 0.39±0.48 0.37±0.30 0.37±0.28 0.38±0.19

### B5　主效应　·　1

各模型另报合并题档后的顺序检验。

[p.42](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=42)　分页文本　本轮定位

> We observe a consistent improvement across all cases with bin counts of 2 and for the majority of cells. However, as observed in the additional one-sided Mann-Whitney U test results in Tab. 23 (assessing whether ordered models perform equally or significantly better), it is not possible to conclude in a statistically different performance overall.

[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=43)　分页文本　本轮定位

> Table 23: Ablation ordered vs unordered books: one-sided Mann-Whitney U tests. Model gpt-4o-mini gpt-4o claude-3-haiku claude-3-5-sonnet Book vs book ordered vs unordered p-value 0.23 0.27 0.40 0.06

### B6　交互作用　·　1

明比RAG相对全文优势因模型而异及多事件降幅差。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=8)　分页文本　本轮定位

> Notably, except for GPT-4o, models utilizing RAG generally outperform their in-context counterparts, suggesting that retrieval methods can enhance episodic memory capabilities by effectively narrowing down the relevant context for each query.

### C1　随机化　·　1

随机采姓名、信息段位及伯努利掩码。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=22)　排版文本　原引保留

> dates are created by sampling days among the start and end raw material range. The full names are created by randomly sampling first and last names. The other items are direct shuffling of the raw materials. The content details are left unchanged. We ensured that there is no duplicated items. An additional seed parameter is used for reproducibility.

### C2　平衡　·　1

各模板五档每格目标5，稀缺档不足。

[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=31)　分页文本　本轮定位

> We then target the extraction of Ntarget = 5 questions for each of the 36 question ids and for each of the 5 bins, resulting in up to 900 questions per experiment.

### C3　恒定　·　1

系统提示恒定，重排只动次序。

[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=36)　分页文本　本轮定位

> The system prompt is always set to "You are an expert in memory tests." for the three model types.

### C4　匹配　·　1

不同作者原始事件相同但各有损失，题去重。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=29)　分页文本　本轮定位

> After building all the questions for all the chapters, we filter the duplicates.

### C5　纳入为变量　·　1

真实性比较按需召回数分层，时序评估限提取完整者；无回归。

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=34)　分页文本　本轮定位

> Then, we consider the identified items that entirely match with the ground truth answer. This selection ensures that we specifically compare the ordering ability, and not the retrieval one.

[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=44)　分页文本　本轮定位

> Table 24: Ablation between questions related to realistic and non-realistic events: for questions on the long book, F1-score average performance and deviation as a function of the number of ground truth answers.

### E1　位置与顺序偏差　·　1

量段首偏向，另重排章节检验呈现顺序。

[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=41)　排版文本　原引保留

> Our initial design deliberately avoids chronological ordering to test the ability of the model to reconstruct temporal sequences, even from non-linear presentations. In this section, the role of temporal ordering is investigated and quantified by producing a chronologically sorted version of the (default Claude) short book benchmark, maintaining identical events, chapter content, and questions, but reordering chapters chronologically. This ordered book is evaluated on the gpt-4o-mini, gpt-4o,

### E5　提示编制与评分线索的影响　·　1

统一生成模板及作答系统指令。

[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=36)　分页文本　本轮定位

> The system prompt is always set to "You are an expert in memory tests." for the three model types.

### E6　天花板与地板效应　·　1

微调空事件150题F1均值及SD为零，短册单事件近满。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=9)　排版文本　原引保留

> Fine-tuning gpt-4o-mini 0.00±0.00 0.83±0.35 0.37±0.32 0.28±0.21 0.19±0.07 o1-mini performs the best, RAG only minimally helps, smaller models struggle to avoid confabulation, and the fine-tuned model consistently fails, highlighting a critical limitation of naive fine-tuning.

### F1　统计结论效度　·　1

配对秩检验加Holm，另单侧U及自助均差。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=8)　排版文本　原引保留

> Overall performance comparison. Using the F1-score as our primary metric, we compare models and strategies across all questions. Fig. 3 shows the Critical Difference (CD) plot based on the Wilcoxon signed-rank test (Benavoli et al., 2016) between each pair of algorithm (adjusted by Holm’s method) that allows to rank models according to their average performance on the long book in a principled manner. GPT-4o with in-context memory and Claude 3.5 Sonnet6 with RAG memory

### F2　内部效度　·　1

保持同题仅改顺序，且全集匹配后隔离取回失败。

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=34)　分页文本　本轮定位

> Then, we consider the identified items that entirely match with the ground truth answer. This selection ensures that we specifically compare the ordering ability, and not the retrieval one.

### F3　构念效度　·　1

程序与语义双验刺激、审查部分匹配和空题失败。

[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=44)　分页文本　本轮定位

> We manually analyze the answers provided by gpt-4o on the long book (default Claude book) for the questions with empty answers (0 matching events). Of the 150 questions with 0 matching events, 24 (16%) produced incorrect answers.

### F4　外部效度　·　1

跨新闻科幻复测，限定GPT-4o简单召回。

[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=48)　排版文本　原引保留

> We evaluate these additional books using GPT-4o (our highest-performing model according to Fig. 3) on simple recall tasks to assess generalization across domains. The results are summarized in Tab. 27, which includes the previously obtained results from the default book. These experiments confirm our previous finding of a consistent performance decline for queries with two or more matching events.

### G1　分析单位　·　1

逐题下分项评分再按题档或模型汇总。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=7)　排版文本　原引保留

> Our evaluation strategy employs an LLM-as-a-judge approach to assess the correctness of the model’s answers. The evaluator LLM is prompted to perform two key tasks: First, it (i) identifies relevant items by extracting them as a list from the AI-generated answer for each question, allowing us to evaluate the number of predicted items. Second, it (ii) scores the relevance of these predicted answers against each ground truth item, with the sum of the scores interpreted as the number of

### G3　材料作为随机效应　·　1

据同一问题的模型差配对推断与重抽样，非题项随机截距。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=8)　分页文本　本轮定位

> Using the F1-score as our primary metric, we compare models and strategies across all questions. Fig. 3 shows the Critical Difference (CD) plot based on the Wilcoxon signed-rank test (Benavoli et al., 2016) between each pair of algorithm (adjusted by Holm’s method) that allows to rank models according to their average performance on the long book in a principled manner.

[p.46](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=46)　分页文本　本轮定位

> Fig. 8 reports a Gardner-Altman paired estimation plot (Ho et al., 2019), comparing pairs of experiments. The plot shows that the performance of various models is not constant across questions. Mean model-by-model differences, built through bootstrapping are also shown in the bottom part of the plot.

### G5　研究者自由度　·　1

最多十次再删、题档配额及排序纳入规则明确。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=25)　排版文本　原引保留

> For building the whole document, the candidate chapter generation process is applied on all events {0, . . . Nevents − 1}. If the candidate does not pass the validation (either by the direct of by the LLM-as-a-judge round), a new candidate is generated until itermax = 10. We discard all the events that fail to have a valid candidate chapter after itermax.

### J5　少样本示例选择与排列　·　1

地点提示含样例，排序裁判有两完整示范。

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=34)　分页文本　本轮定位

> Consider these examples: Example 1: Groundtruth list: ['Ice Preservation Discussions', 'Theater Show', 'Parkour Workshop'] Predicted list: ['Theater Performance', 'Tech Hackathon', 'Ice Preservation Talks'] {{ "groundtruth_indexes": [0, 1, 2], "predicted_indexes": [1, −1, 0], "explanation": "Theater Performance matches Theater Show (index 1), Tech Hackathon has no match (−1), Ice Preservation Talks matches Ice Preservation Discussions (index 0)." }} Example 2:

### J7　长上下文信息位置效应　·　1

长册信息限定随机段位并核相对深度分布。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=23)　分页文本　本轮定位

> For each event, we sample the number of paragraphs uniformly among {1, . . . , 10}, and each event feature (among date, location, entity and content) between one and the number of paragraphs.

### J9　生成重复与文本退化　·　1

计Claude异常附加文本342/685并留入评分，含虚构重复轮次。

[p.46](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=46)　排版文本　原引保留

> As observed in adbertram (2023), Claude-3.5 tends to append spurious text to a correct answer, leaking fine-tuning instructions. This happens on roughly 50% (342/685) of the queries, and seldom produces very long texts: a redacted excerpt for one of the longest texts, carrying on for over 320 iterations among human and assistant is reported in the following. In our study, we leverage the entire text, including the spurious part, to evaluate Claude-3.5 – which affects its F1 score.

### J11　测试集污染与数据泄漏　·　1

合成预防原题泄漏，另明确微调单事件训练测试重叠，非全程无污染。

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=32)　分页文本　原引保留

> Note that regarding the testing data for the fine-tuning experiment, we use the set of questions indicated in Sec. B.2.4 (as for the other experiments). Specifically, all questions involving a single chapter (i.e., corresponding to the bin {1}) are present in both the training and the test sets, while all other questions appear only in the test set.

### J13　指令遵循　·　1

核段号、实体格式、规定位置及四项实质要求，分轮报失败。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=24)　分页文本　本轮定位

> Check that the number of paragraphs is correct, each paragraph beginning with "(X) " with X a number, and with increments of one, • Check that the other entities have always the form $entity_X, with X an integer, • Check the presence verbatim of the date, location, entity and content detail in the specified paragraph, while checking their absence in the other paragraphs.

### J14　结构化输出与格式约束　·　1

章节验证、评分和有序匹配均指定JSON。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=25)　分页文本　本轮定位

> Please analyze the following text enclosed between [TEXT START] and [TEXT END] markers, and answer the four questions below with a simple true or false. Provide your answers in a JSON format with the question numbers as keys and the boolean answers as values.

### J16　模型作为被试的范式定位　·　1

移植访谈时空等维度及线索回忆，提示亲历，无人对照。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=17)　分页文本　本轮定位

> We use prompts/cues to ask the models episodic questions, mimicking cue-based recall in humans. (iii) We design a systematic approach to cue generation, splitting cues into episodically relevant categories (time, space, people, details) and methodically varying cue specificity. (iv) Testing with unfamiliar cues to assess the model’s ability to provide negative answers when appropriate.

[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=36)　分页文本　本轮定位

> You are participating in an episodic memory test. You will be presented with a text to read and internalize as if you had personally experienced the events described.

### J19　评估可复现性与版本依赖　·　1

生成材料模型明确快照，未涵盖所有答题和裁判版本。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_120.pdf#page=23)　排版文本　原引保留

> The template prompt for generating each candidate chapter is described in Listing 7. The template is filled with the right event and its meta-data, before it is fed to an LLM for generation. In our experiments, we used both Claude 3.5 Sonnet (2024-06-20) and GPT-4o (2024-05-13). Only the book built from Claude 3.5 Sonnet has been used in the main paper, but we provide the outputs for both model at Huet et al. (2025), and additional evaluation on the GPT-4o book is provided in

