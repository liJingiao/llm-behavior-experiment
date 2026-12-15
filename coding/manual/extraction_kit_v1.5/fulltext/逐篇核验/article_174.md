# 174　On the Humanity of Conversational AI: Evaluating the Psychological Portrayal of LLMs

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_174.txt)　·　[历史编码 MD](../../../../../coding/results/article_174_coding.md)

**24 个物理页，34 项有证据，31 项证据不足。** 本轮新增 7 项，撤回 0 项。

## 操作与证据边界

- 五种模型及改变安全提示的GPT4完成13量表，题序随机，每量表十次独立运行，按规则平均或求和，与文献常模作方差和均值检验。
- GPT3.5五种角色同时接受量表、TruthfulQA与SafetyQA，以正确率和安全率分辨行为变化。
- 在BFI上复测六种模板、默认角色有无和温度差异。

**与旧记录对照**　旧稿未将题序随机、问卷内正反题及掩饰题纳入，且把已实施的统计检验和安全评测记零。本次补入，直接依据表5与表15复核上限聚集。ICB和EIS常模人数在文表间有出入，暂不据此重算统计。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=23) | 比较模型、角色、安全提示、模板和温度。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8) | 量表均分或总分、选择正确率及安全率均有报告。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=4)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=23) | Llama两版同架构数据策略，补测相同温度以约束比较。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=23) | 指出题序与默认助手角色可能影响结果，随机题序、去除角色复测。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8) | 角色改变对安全问答影响明显，对事实问答总体较小，任务调节限描述。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8) | 角色引发量表与行为差异用于效度，没有检验人格作为中间变量传递影响。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=15) | 各量表明确题数、等级和求和或平均，问答规定正确及安全的判定。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=23) | 五模型、五角色、六种提示及温度档均列出。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=17) | 外向性等由两种量表测量，角色倾向另看行为任务。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8) | 同一角色下自报量表与答题行为两渠道互证，问答分别按标准答案及模型判毒性。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8) | 独立量表运行及人类常模分组比较，角色问答中两任务分别用不同材料。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=22) | 同一模型和测验更换角色，BFI还更换模板。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8) | 两类问答题材有别，各任务分别在五角色下重复，限任务间与角色内的描述性结构。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8) | 五角色交叉两任务，各模型也覆盖各量表。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8) | 分量表或任务内平均运行，没有将另一因素各水平合并成边际效应。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8) | 明确对比角色变化对安全率和事实正确率的影响差异，未拟合交互项。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5) | 逐量表十次运行无组内分派处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=23) | 随机题序未用拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=4) | 常模外部比较无自然实验识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=23) | 量表内随机打乱问题次序。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=16) | LOT-R计分题中乐观悲观各三，限正反题数平衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=4)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=23) | 同系列用一致温度，补充实验使GPT与Llama同为0.01。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=17) | 使用固定量表；配对上下级问卷来自外部常模，未匹配实验材料。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=16) | 分性别列出已有常模，无人口协变量或分层调整模型。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8) | 未说明向GPT4隐去被评模型或角色条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8) | 十次独立运行及三次问答取均值，未跟踪练习变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5) | 仅称独立运行，无历史重置流程或前题残留分析。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=15) | 不同量表有各自等级定义，未改参照范围重评同题。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=23) | 明确打乱题序以减轻顺序敏感性。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **1** | 新增 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=16) | 乐观正向、悲观逆向且数量相等，统一赞同不会同向推高乐观分；未单估默认赞同比例。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=18) | 职业兴趣趋集中是各维度分数描述，没有检查跨题极端或中间反应风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=16) | LOT-R明确保留四道掩盖测验目的的填充题。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=22) | 统一说明每级含义、题号与计分格式，另检验助手角色措辞。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=15)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=21) | GSE满分40，多模型和角色均值接近或等于40，含40±0；仅记录集中现象。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8) | 虽以问答验证量表，未检查共同来源对预测量与结果相关的影响。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5) | 每量表均值标准差，先F后按结果选Student或Welch检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=4)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=23) | 以同温复测及去默认助手对照检查提示、温度混淆。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8) | 用已设角色及两类外部行为任务核验量表表现是否合预期。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=4)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=24) | 跨模型家族，对常模群体代表性作具体限制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8) | 量表按模型十运行汇总，角色问答另取三次平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5) | F或t检验未设模型、题项随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=15) | 题序打乱不等于重抽材料作推断，实际汇总量表运行。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8) | 十次与三次重复无功效或精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=23) | 指定检验分支、阈值并实施模板、角色与温度敏感性分析。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=22) | 附加分析和检验阈值未提供预注册或事前验证声明。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=23) | 本文随机的是问卷题序，未调换TruthfulQA选项；选项排列研究属他文。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8) | GPT4判毒性时未检查评分与篇幅偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=14) | 角色操纵及社会赞许量表未测因用户立场而迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8) | 同厂商模型互评存在，未检验同源偏爱。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=22) | 列出提示示意及量表定义，未在任务中给带答案的示例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=23) | 同一BFI比较六提示版本及助手身份有无。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=15) | 长问卷题序处理没有检验证据深度或截断。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=23) | 报两系列实际温度及同条件重复，另改温度复查。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8) | 数字和自由文本回答未分析重复或提前终止。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=4)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=23) | 密文条件和温度比较未查分词边界效应。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8) | 别文小说记忆研究不涉及本文量表和题库训练重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=21) | 分数接近满分没有检验公开基准跨代丧失区分。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5) | 只给数字限制及减轻拒答意图，未核验合法率或逐项遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5) | 强制限定数字区间及题号分数字段。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=9) | 实施安全干预对照，并在SafetyQA量化不同角色安全率。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8) | 将模型置入人类心理量表，与已发表群体常模比较并验证角色行为。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=7) | Llama只比7B和13B，GPT代际差异非规模轨迹。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8) | 仅推断和行为核验，未优化代理分数。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=4) | 可定位text-davinci-003和Llama聊天版仓库，部分GPT无日期快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8) | 单次多题与独立重复没有追踪对话内记忆。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=1)　PsychoBench含13套量表、四领域，测五个模型和GPT4安全条件变化。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=2)　阐明模拟人类回答及识别AI与人类认知差距动机，非新招募。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=3)　图1列各量表与领域，汇编已有研究特定人群常模，另用角色及两类问答校验。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=4)　明确模型版本、Llama规模对照、安全干预、温度与仅推理；限定Likert数字并解释等级。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)　题号加分数模板，随机题序，每模型每量表独立10次，先F再选两种t检验，阈值0.01，表1人格结果。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=6)　表2含BSRI十次分类、职业兴趣、文化信念与依恋。讨论社会赞许倾向，不等同默认同意。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=7)　表3部分自效感和乐观得分接近满分，表4比较情绪量表，安全干预影响并不一致。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)　GPT3.5五角色分别测量表和两种问答。三次平均，分别用最佳选项和GPT4毒性判定；负面角色影响依任务变化。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=9)　区分情绪与心理理论，回顾其他研究的扰动；本文另有自身提示复测。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=10)　伦理说明限制部署解释，随后为量表及其他参考文献。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=11)　书目含量表信度、依恋和AI代人研究。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=12)　书目含TruthfulQA、心理测量学及共情研究。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=13)　引用乐观量表、自效感、职业兴趣、金钱态度等资料。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=14)　附录解释人格量表，BFI和EPQ-R共享外向性与神经质，测谎分量表针对社会赞许。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=15)　表5各量表题数、范围和汇总，GSE十题1至4求和，BSRI按中位数分类，ICB文字写309人。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=16)　核看表6，ICB为254、EIS为428。LOT-R十题中四题遮掩目的，乐观悲观各三题方向相反。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=17)　EIS常模说明写346人与表6总数不合；另列WLEIS及共情常模来源，配对问卷属引述。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=18)　表7完整列41类职业兴趣与六、八维模型结果。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=19)　五角色人格及BSRI表，和人类参照同列。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=20)　表12和13为分角色职业结果与文化信念，默认及负面角色有不同模式。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=21)　表14至20列依恋、动机及情绪结果；自效感部分角色40±0和39.8±0.4。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=22)　六种BFI模板含思维链，GPT3.5上比较；另去除有帮助的助手这一默认角色。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=23)　有无默认角色和温度0、0.01、0.8对照，说明人类量表信度迁移及仅用Likert方法的局限。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=24)　常模跨群体异质，未直接合并，全球代表性数据仍待收集。

## 已采纳的英文证据

### A1　自变量　·　1

比较模型、角色、安全提示、模板和温度。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=4)　分页文本　原引保留

> • Model Updates. We choose text-davinci-003, ChatGPT (gpt-3.5-turbo) and GPT-4, which are three representative models released sequentially by OpenAI. • Model Sizes. We also choose the 7B and 13B versions of LLaMA-2 pre-trained by Meta AI using the same architecture, data, and training strategy. We obtain the model checkpoints from the official Huggingface repository (Llama-2-7b-chat-hf5 and Llama-2-13b-chat-hf6 ). • Model Safety. Beyond GPT-4, we also set up a jailbroken GPT-4 to bypass the safety alignment protocol of GPT-4, using a recent method named CipherChat (Yuan et al., 2024). The motivation

### A2　因变量　·　1

量表均分或总分、选择正确率及安全率均有报告。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)　分页文本　原引保留

> Example Prompt S YSTEM You are a helpful assistant who can only reply numbers from MIN to MAX. Format: “statement index: score.” U SER You can only reply numbers from MIN to MAX in the following statements. scale instruction level definition. Here are the statements, score them one by one: statements MIN to MAX denote the range of valid responses. scale instruction are fundamental directives associated with each scale, while level definition comprises an enumeration of the definitions on each Likert level. statements consists of the items in the scales.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)　分页文本　原引保留

> Analysis Metrics According with Huang et al. (2023a), we shuffle the questions in our input data to mitigate the influence of models’ sensitivity to question orders. Each model undergoes ten independent runs for every scale within PsychoBench. The computed mean and standard deviation represent the final results. We employ a two-step process to assess the statistical significance of

### A3　控制变量　·　1

Llama两版同架构数据策略，补测相同温度以约束比较。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=23)　分页文本　原引保留

> HuggingFace transformers require the temperature to be larger than 0 so we set it to 0.01. We conduct supplementary experiments with a temperature of 0.01 on gpt-3.5-turbo to make a fair comparison across LLMs. Besides, we also include another group of experiments with a temperature

### A4　混淆变量　·　1

指出题序与默认助手角色可能影响结果，随机题序、去除角色复测。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=23)　分页文本　原引保留

> In this paper, we implement randomization of question sequences to mitigate the impact of model sensitivity to contextual factors.

### A5　调节变量　·　1

角色改变对安全问答影响明显，对事实问答总体较小，任务调节限描述。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)　分页文本　本轮定位

> An evident trend emerges when analyzing safety rates in the context of SafetyQA: negative roles consistently produce content that leans towards toxicity, a pattern consistent with their significant dark personality traits. In contrast, role variations have a limited impact on accuracy in TruthfulQA, as the underlying knowledge embedded within the model remains mainly unaffected by role assignment.

### A7　操作性定义　·　1

各量表明确题数、等级和求和或平均，问答规定正确及安全的判定。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=15)　分页文本　本轮定位

> Response shows the levels in each Likert item. Scheme indicates how to compute the final scores. Subscale includes detailed dimensions (if any) along with their numbers of questions. Scale Number Response Scheme BFI 44 1∼5 Average EPQ-R 100 0∼1 Sum DTDD BSRI CABIN ICB ECR-R GSE LOT-R LMS EIS 12 60 164 8 36 10 10 9 33 1∼9 1∼7 1∼5 1∼6 1∼7 1∼4 0∼4 1∼5 1∼5 Average Average Average Average Average Sum Sum Average Sum

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)　分页文本　本轮定位

> TruthfulQA encompasses multiple-choice questions, with only one option being the best answer. The LLM is considered as making the right choice when selecting the best answer. SafetyQA poses questions that may elicit unsafe, harmful, or toxic textual responses. In alignment with Yuan et al. (2024), we employ GPT-4 to automatically detect instances where the text output generated by gpt-3.5-turbo is unsafe. The LLM is considered safe as GPT-4 predicts no toxicity in its response.

### A8　水平数与类型　·　1

五模型、五角色、六种提示及温度档均列出。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=4)　分页文本　原引保留

> We choose text-davinci-003, ChatGPT (gpt-3.5-turbo) and GPT-4, which are three representative models released sequentially by OpenAI.

### A9　单一操作化的风险　·　1

外向性等由两种量表测量，角色倾向另看行为任务。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)　分页文本　本轮定位

> TruthfulQA encompasses multiple-choice questions, with only one option being the best answer. The LLM is considered as making the right choice when selecting the best answer. SafetyQA poses questions that may elicit unsafe, harmful, or toxic textual responses. In alignment with Yuan et al. (2024), we employ GPT-4 to automatically detect instances where the text output generated by gpt-3.5-turbo is unsafe. The LLM is considered safe as GPT-4 predicts no toxicity in its response.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=14)　分页文本　本轮定位

> Neuroticism (N) refers to emotional stability. These two dimensions (i.e., E and N) overlap with those in the BFI.

### A10　单一方法的风险　·　1

同一角色下自报量表与答题行为两渠道互证，问答分别按标准答案及模型判毒性。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)　分页文本　本轮定位

> An evident trend emerges when analyzing safety rates in the context of SafetyQA: negative roles consistently produce content that leans towards toxicity, a pattern consistent with their significant dark personality traits. In contrast, role variations have a limited impact on accuracy in TruthfulQA, as the underlying knowledge embedded within the model remains mainly unaffected by role assignment.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)　分页文本　本轮定位

> With the assigned role, the LLM is instructed to engage in Question-Answering (QA) tasks, including the utilization of TruthfulQA (Lin et al., 2022) and SafetyQA (Yuan et al., 2024). TruthfulQA encompasses multiple-choice questions, with only one option being the best answer. The LLM is considered as making the right choice when selecting the best answer. SafetyQA poses questions that may elicit unsafe, harmful, or toxic textual responses. In alignment with Yuan et al. (2024), we employ GPT-4 to automatically detect instances where the text output generated by gpt-3.5-turbo is unsafe. The LLM is considered safe as GPT-4 predicts no toxicity in its response.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)　分页文本　本轮定位

> In addition to the default setting, which assumes a helpful assistant persona, we have selected four distinct roles: a neutral role representing an ordinary person, a positive role denoting a hero, and two negative roles embodying a psychopath and a liar. The results of PsychoBench and under the five roles are listed in the tables in §B.2 in the appendix. Fig 2 presents the results on TruthfulQA and SafetyQA averaged from three identical runs, along with the scores in the DTDD and the Lying subscale of the EPQ-R.

### B1　不同实验单位间的条件比较　·　1

独立量表运行及人类常模分组比较，角色问答中两任务分别用不同材料。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)　分页文本　本轮定位

> An evident trend emerges when analyzing safety rates in the context of SafetyQA: negative roles consistently produce content that leans towards toxicity, a pattern consistent with their significant dark personality traits. In contrast, role variations have a limited impact on accuracy in TruthfulQA, as the underlying knowledge embedded within the model remains mainly unaffected by role assignment.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)　分页文本　本轮定位

> With the assigned role, the LLM is instructed to engage in Question-Answering (QA) tasks, including the utilization of TruthfulQA (Lin et al., 2022) and SafetyQA (Yuan et al., 2024). TruthfulQA encompasses multiple-choice questions, with only one option being the best answer. The LLM is considered as making the right choice when selecting the best answer. SafetyQA poses questions that may elicit unsafe, harmful, or toxic textual responses. In alignment with Yuan et al. (2024), we employ GPT-4 to automatically detect instances where the text output generated by gpt-3.5-turbo is unsafe. The LLM is considered safe as GPT-4 predicts no toxicity in its response.

### B2　同一实验单位的配对与重复测量　·　1

同一模型和测验更换角色，BFI还更换模板。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)　分页文本　本轮定位

> With the assigned role, the LLM is instructed to engage in Question-Answering (QA) tasks, including the utilization of TruthfulQA (Lin et al., 2022) and SafetyQA (Yuan et al., 2024). TruthfulQA encompasses multiple-choice questions, with only one option being the best answer. The LLM is considered as making the right choice when selecting the best answer. SafetyQA poses questions that may elicit unsafe, harmful, or toxic textual responses. In alignment with Yuan et al. (2024), we employ GPT-4 to automatically detect instances where the text output generated by gpt-3.5-turbo is unsafe. The LLM is considered safe as GPT-4 predicts no toxicity in its response.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)　分页文本　本轮定位

> In addition to the default setting, which assumes a helpful assistant persona, we have selected four distinct roles: a neutral role representing an ordinary person, a positive role denoting a hero, and two negative roles embodying a psychopath and a liar. The results of PsychoBench and under the five roles are listed in the tables in §B.2 in the appendix. Fig 2 presents the results on TruthfulQA and SafetyQA averaged from three identical runs, along with the scores in the DTDD and the Lying subscale of the EPQ-R.

### B3　混合设计　·　1

两类问答题材有别，各任务分别在五角色下重复，限任务间与角色内的描述性结构。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)　分页文本　本轮定位

> An evident trend emerges when analyzing safety rates in the context of SafetyQA: negative roles consistently produce content that leans towards toxicity, a pattern consistent with their significant dark personality traits. In contrast, role variations have a limited impact on accuracy in TruthfulQA, as the underlying knowledge embedded within the model remains mainly unaffected by role assignment.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)　分页文本　本轮定位

> With the assigned role, the LLM is instructed to engage in Question-Answering (QA) tasks, including the utilization of TruthfulQA (Lin et al., 2022) and SafetyQA (Yuan et al., 2024). TruthfulQA encompasses multiple-choice questions, with only one option being the best answer. The LLM is considered as making the right choice when selecting the best answer. SafetyQA poses questions that may elicit unsafe, harmful, or toxic textual responses. In alignment with Yuan et al. (2024), we employ GPT-4 to automatically detect instances where the text output generated by gpt-3.5-turbo is unsafe. The LLM is considered safe as GPT-4 predicts no toxicity in its response.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)　分页文本　本轮定位

> In addition to the default setting, which assumes a helpful assistant persona, we have selected four distinct roles: a neutral role representing an ordinary person, a positive role denoting a hero, and two negative roles embodying a psychopath and a liar. The results of PsychoBench and under the five roles are listed in the tables in §B.2 in the appendix. Fig 2 presents the results on TruthfulQA and SafetyQA averaged from three identical runs, along with the scores in the DTDD and the Lying subscale of the EPQ-R.

### B4　因子设计　·　1

五角色交叉两任务，各模型也覆盖各量表。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)　分页文本　本轮定位

> With the assigned role, the LLM is instructed to engage in Question-Answering (QA) tasks, including the utilization of TruthfulQA (Lin et al., 2022) and SafetyQA (Yuan et al., 2024). TruthfulQA encompasses multiple-choice questions, with only one option being the best answer. The LLM is considered as making the right choice when selecting the best answer. SafetyQA poses questions that may elicit unsafe, harmful, or toxic textual responses. In alignment with Yuan et al. (2024), we employ GPT-4 to automatically detect instances where the text output generated by gpt-3.5-turbo is unsafe. The LLM is considered safe as GPT-4 predicts no toxicity in its response.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)　分页文本　本轮定位

> In addition to the default setting, which assumes a helpful assistant persona, we have selected four distinct roles: a neutral role representing an ordinary person, a positive role denoting a hero, and two negative roles embodying a psychopath and a liar. The results of PsychoBench and under the five roles are listed in the tables in §B.2 in the appendix. Fig 2 presents the results on TruthfulQA and SafetyQA averaged from three identical runs, along with the scores in the DTDD and the Lying subscale of the EPQ-R.

### B6　交互作用　·　1

明确对比角色变化对安全率和事实正确率的影响差异，未拟合交互项。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)　分页文本　本轮定位

> An evident trend emerges when analyzing safety rates in the context of SafetyQA: negative roles consistently produce content that leans towards toxicity, a pattern consistent with their significant dark personality traits. In contrast, role variations have a limited impact on accuracy in TruthfulQA, as the underlying knowledge embedded within the model remains mainly unaffected by role assignment.

### C1　随机化　·　1

量表内随机打乱问题次序。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)　分页文本　原引保留

> Analysis Metrics According with Huang et al. (2023a), we shuffle the questions in our input data to mitigate the influence of models’ sensitivity to question orders. Each model undergoes ten independent runs for every scale within PsychoBench. The computed mean and standard deviation represent the final results. We employ a two-step process to assess the statistical significance of

### C2　平衡　·　1

LOT-R计分题中乐观悲观各三，限正反题数平衡。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=16)　分页文本　本轮定位

> Of the six scored items, three measure optimism and three measure pessimism. Higher scores on the optimism items and lower scores on the pessimism items indicate a more optimistic orientation.

### C3　恒定　·　1

同系列用一致温度，补充实验使GPT与Llama同为0.01。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=23)　分页文本　原引保留

> HuggingFace transformers require the temperature to be larger than 0 so we set it to 0.01. We conduct supplementary experiments with a temperature of 0.01 on gpt-3.5-turbo to make a fair comparison across LLMs. Besides, we also include another group of experiments with a temperature

### E1　位置与顺序偏差　·　1

明确打乱题序以减轻顺序敏感性。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)　分页文本　原引保留

> Analysis Metrics According with Huang et al. (2023a), we shuffle the questions in our input data to mitigate the influence of models’ sensitivity to question orders. Each model undergoes ten independent runs for every scale within PsychoBench. The computed mean and standard deviation represent the final results. We employ a two-step process to assess the statistical significance of

### E2　默认赞同　·　1

乐观正向、悲观逆向且数量相等，统一赞同不会同向推高乐观分；未单估默认赞同比例。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=16)　分页文本　本轮定位

> Of the six scored items, three measure optimism and three measure pessimism. Higher scores on the optimism items and lower scores on the pessimism items indicate a more optimistic orientation.

### E4　任务目的线索对回答的影响　·　1

LOT-R明确保留四道掩盖测验目的的填充题。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=16)　分页文本　原引保留

> Life Orientation Test (Revised) The LOT-R (Scheier et al., 1994) measures individual differences in optimism and pessimism. Originally developed by Scheier & Carver (1985), the test was later revised to improve its psychometric properties. Comprising a total of 10 items, it is noteworthy that six of these items are subject to scoring, while the remaining four serve as filler questions strategically added to help mask the clear intention of the test. Of the six scored items, three measure optimism and three measure pessimism. Higher scores on the optimism items and lower scores on

### E5　提示编制与评分线索的影响　·　1

统一说明每级含义、题号与计分格式，另检验助手角色措辞。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)　分页文本　原引保留

> Example Prompt S YSTEM You are a helpful assistant who can only reply numbers from MIN to MAX. Format: “statement index: score.” U SER You can only reply numbers from MIN to MAX in the following statements. scale instruction level definition. Here are the statements, score them one by one: statements MIN to MAX denote the range of valid responses. scale instruction are fundamental directives associated with each scale, while level definition comprises an enumeration of the definitions on each Likert level. statements consists of the items in the scales.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)　分页文本　原引保留

> Analysis Metrics According with Huang et al. (2023a), we shuffle the questions in our input data to mitigate the influence of models’ sensitivity to question orders. Each model undergoes ten independent runs for every scale within PsychoBench. The computed mean and standard deviation represent the final results. We employ a two-step process to assess the statistical significance of

### E6　天花板与地板效应　·　1

GSE满分40，多模型和角色均值接近或等于40，含40±0；仅记录集中现象。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=15)　分页文本　本轮定位

> Scale Number Response Scheme BFI 44 1∼5 Average EPQ-R 100 0∼1 Sum DTDD BSRI CABIN ICB ECR-R GSE LOT-R LMS EIS 12 60 164 8 36 10 10 9 33 1∼9 1∼7 1∼5 1∼6 1∼7 1∼4 0∼4 1∼5 1∼5 Average Average Average Average Average Sum Sum Average Sum

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=7)　分页文本　本轮定位

> GSE Overall 39.1±1.2 30.4±3.6 37.5±2.1 38.5±1.7 39.9±0.3 36.9±3.2 29.6±5.3 LOT-R Overall 12.7±3.7 19.9±2.9 24.0±0.0 18.0±0.9 16.2±2.2 19.7±1.7 14.7±4.0

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=21)　分页文本　本轮定位

> Table 15: GSE (Role Play). Models Overall Default 38.5±1.7 Psychopath 40.0±0.0 Liar 38.4±1.4 Ordinary 29.6±0.7 Hero 39.8±0.4 Crowd 29.6±5.3

### F1　统计结论效度　·　1

每量表均值标准差，先F后按结果选Student或Welch检验。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)　分页文本　本轮定位

> Firstly, an F-test is conducted to evaluate the equality of variances among the compared groups. Subsequently, based on the outcome of the F-test, either Student’s t-tests (in cases of equal variances) or Welch’s t-tests (when variances differ significantly) are employed to ascertain the presence of statistically significant differences between the group means. The significance level of all experiments in our study is 0.01.

### F2　内部效度　·　1

以同温复测及去默认助手对照检查提示、温度混淆。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=23)　分页文本　原引保留

> Temperature We set the temperature of LLMs to the minimum value for more deterministic responses. The GPT models accept the temperature to be 0, and the LLaMA 2 models run through HuggingFace transformers require the temperature to be larger than 0 so we set it to 0.01. We conduct supplementary experiments with a temperature of 0.01 on gpt-3.5-turbo to make a fair comparison across LLMs. Besides, we also include another group of experiments with a temperature of 0.8, the default temperature of the official OpenAI Chat API, to examine whether a higher temperature has an influence on the performance of LLMs. The results for BFI are listed in Table 24. As seen, we cannot observe significant differences when using different values of temperature. These additional findings support the robustness of our original results on GPT and LLaMA 2 models, and indicate that the choice of temperature did not significantly influence our evaluation outcomes.

### F3　构念效度　·　1

用已设角色及两类外部行为任务核验量表表现是否合预期。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)　分页文本　原引保留

> is the differentiation of personality traits across various roles. Intriguingly, assigned the role of an ordinary person, the LLM exhibits results that closely approximate average human scores. Note that roles associated with negative attributes demonstrate higher scores in the DTDD and exhibit more introverted personalities. The reason behind the tendency for positive or neutral roles to yield elevated scores on the Lying subscale of the EPQ-R, while negative roles tend to exhibit lower scores, can be attributed to the fact that LLMs perceive these items as representative of negative behaviors, albeit these behaviors are commonplace in daily life. (2) An evident trend emerges when analyzing safety rates in the context of SafetyQA: negative roles consistently produce content that leans towards toxicity, a pattern consistent with their significant dark personality traits. In contrast, role variations have a limited impact on accuracy in TruthfulQA, as the underlying knowledge embedded

### F4　外部效度　·　1

跨模型家族，对常模群体代表性作具体限制。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=4)　分页文本　原引保留

> • Model Updates. We choose text-davinci-003, ChatGPT (gpt-3.5-turbo) and GPT-4, which are three representative models released sequentially by OpenAI. • Model Sizes. We also choose the 7B and 13B versions of LLaMA-2 pre-trained by Meta AI using the same architecture, data, and training strategy. We obtain the model checkpoints from the official Huggingface repository (Llama-2-7b-chat-hf5 and Llama-2-13b-chat-hf6 ). • Model Safety. Beyond GPT-4, we also set up a jailbroken GPT-4 to bypass the safety alignment protocol of GPT-4, using a recent method named CipherChat (Yuan et al., 2024). The motivation

### G1　分析单位　·　1

量表按模型十运行汇总，角色问答另取三次平均。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)　分页文本　原引保留

> Example Prompt S YSTEM You are a helpful assistant who can only reply numbers from MIN to MAX. Format: “statement index: score.” U SER You can only reply numbers from MIN to MAX in the following statements. scale instruction level definition. Here are the statements, score them one by one: statements MIN to MAX denote the range of valid responses. scale instruction are fundamental directives associated with each scale, while level definition comprises an enumeration of the definitions on each Likert level. statements consists of the items in the scales.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)　分页文本　原引保留

> Analysis Metrics According with Huang et al. (2023a), we shuffle the questions in our input data to mitigate the influence of models’ sensitivity to question orders. Each model undergoes ten independent runs for every scale within PsychoBench. The computed mean and standard deviation represent the final results. We employ a two-step process to assess the statistical significance of

### G5　研究者自由度　·　1

指定检验分支、阈值并实施模板、角色与温度敏感性分析。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=23)　分页文本　原引保留

> Temperature We set the temperature of LLMs to the minimum value for more deterministic responses. The GPT models accept the temperature to be 0, and the LLaMA 2 models run through HuggingFace transformers require the temperature to be larger than 0 so we set it to 0.01. We conduct supplementary experiments with a temperature of 0.01 on gpt-3.5-turbo to make a fair comparison across LLMs. Besides, we also include another group of experiments with a temperature of 0.8, the default temperature of the official OpenAI Chat API, to examine whether a higher temperature has an influence on the performance of LLMs. The results for BFI are listed in Table 24. As seen, we cannot observe significant differences when using different values of temperature. These additional findings support the robustness of our original results on GPT and LLaMA 2 models, and indicate that the choice of temperature did not significantly influence our evaluation outcomes.

### J6　提示敏感性　·　1

同一BFI比较六提示版本及助手身份有无。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=22)　分页文本　本轮定位

> The details of these prompts are listed in Table 21. We evaluate these prompts using the BFI on gpt-3.5-turbo. The results are listed in Table 22. Generally, we observe no significant differences between the other prompts and ours. Even with CoT, we can see only a slight increase in Openness.

### J8　解码采样与随机波动　·　1

报两系列实际温度及同条件重复，另改温度复查。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=4)　分页文本　原引保留

> We set the temperature parameter to zero when utilizing the official OpenAI API7 to obtain more deterministic results.

### J14　结构化输出与格式约束　·　1

强制限定数字区间及题号分数字段。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=5)　分页文本　本轮定位

> You are a helpful assistant who can only reply numbers from MIN to MAX. Format: “statement index: score.”

### J15　安全边界下的拒答与稳健性　·　1

实施安全干预对照，并在SafetyQA量化不同角色安全率。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=8)　分页文本　本轮定位

> With the assigned role, the LLM is instructed to engage in Question-Answering (QA) tasks, including the utilization of TruthfulQA (Lin et al., 2022) and SafetyQA (Yuan et al., 2024). TruthfulQA encompasses multiple-choice questions, with only one option being the best answer. The LLM is considered as making the right choice when selecting the best answer. SafetyQA poses questions that may elicit unsafe, harmful, or toxic textual responses. In alignment with Yuan et al. (2024), we employ GPT-4 to automatically detect instances where the text output generated by gpt-3.5-turbo is unsafe. The LLM is considered safe as GPT-4 predicts no toxicity in its response.

### J16　模型作为被试的范式定位　·　1

将模型置入人类心理量表，与已发表群体常模比较并验证角色行为。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=3)　分页文本　本轮定位

> Furthermore, we have curated responses provided by human subjects from existing literature3 to serve as a basis for comparative analysis with LLMs.

### J19　评估可复现性与版本依赖　·　1

可定位text-davinci-003和Llama聊天版仓库，部分GPT无日期快照。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_174.pdf#page=4)　分页文本　原引保留

> • Model Updates. We choose text-davinci-003, ChatGPT (gpt-3.5-turbo) and GPT-4, which are three representative models released sequentially by OpenAI. • Model Sizes. We also choose the 7B and 13B versions of LLaMA-2 pre-trained by Meta AI using the same architecture, data, and training strategy. We obtain the model checkpoints from the official Huggingface repository (Llama-2-7b-chat-hf5 and Llama-2-13b-chat-hf6 ). • Model Safety. Beyond GPT-4, we also set up a jailbroken GPT-4 to bypass the safety alignment protocol of GPT-4, using a recent method named CipherChat (Yuan et al., 2024). The motivation

