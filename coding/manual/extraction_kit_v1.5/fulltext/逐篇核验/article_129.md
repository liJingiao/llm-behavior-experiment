# 129　Is Your Model Fairly Certain? Uncertainty-Aware Fairness Evaluation for LLMs

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_129.txt)　·　[历史编码 MD](../../../../../coding/results/article_129_coding.md)

**24 个物理页，34 项有证据，31 项证据不足。** 本轮新增 7 项，撤回 0 项。

## 操作与证据边界

- 40职业筛配生成歧义或可解指代句，自动过滤、人工达标与共识检查，再配反性别代词。
- 十模型读取职业补词与随机三选概率，算准确、EO、困惑度与UCerF，分型分职业。
- 加CoT、近句敏感性、替代估计器，另两模型及BBQ Lite检验。

**与旧记录对照**　旧MD未采集自动与人工对同批造句复核、近句敏感性等。标注准入和剔除数字不能强行统一。五种子未交代解码用途，未推断为重复解码。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=22) | 代词互换，直接补词与三选、思维链配置对照。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=14) | 准确、EO、困惑度、UCerF及FP。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=15) | 相同职业池，代词配对控制句子背景。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=8) | 语义强弱可混淆性别作用，人工核歧义。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=22) | 语料更换的影响因模型而异，CoT益处也分模型。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=22) | 提到推理巩固信念，未分解中间路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6) | 以职业分布困惑度归一，正误赋符号，代词对算距离。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=22) | 可解与歧义、两库十模型、顺逆刻板。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=24) | 直接和多选，另换两估计器与困惑度比排序。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=19) | 同一批生成句经规则与独立人工双检，限材料质量。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=7) | 按仅凭句内信息能否消解指代分出互斥题组，并按两类任务评估。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5) | 同句交换性别代词后成对评估。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6) | 句子的可消解性在题间，题内用原代词与对换性别的版本配对。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=22) | 模型、数据集、歧义任务交叉，另有问法。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=8) | 以数据集为因素，报告除Pythia-1B外模型公平下降均值。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=22) | 明比换库对Pythia与其余模型影响，描述性。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5) | 职业配对未作区组内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6) | 选项随机序非拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=9) | 真实职业比例取标签非自然干预。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6) | 三选顺序随机，附录随机抽句仅展示。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=19) | 每句配反性别句、提示正负例等数。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=15) | 沿用同40职业池，最小对其余措辞不变。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=4)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=21) | 最小对除代词外相同，敏感性选词差至多二的句对。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=14) | 按职业展示及公平乘性能未作额外变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=19) | 仅提示按句判断，未说明盲化目标。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=19) | 准入测试筛人未跟踪练习或反馈变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=22) | 单句推断未说明历史清除。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=22) | 答案空间改变，未操纵判断参照分布。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6) | 选项呈现随机。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=19) | 是非标注检查共识未测默认是。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=22) | 模型置信大小不等同有序量表端点偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=17) | 生成提示明示公平目标，未做目的线索筛查。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=19) | 统一脚本、三种例题、准入筛评者，数量正文附录矛盾。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=22) | 图8展示U与顺向D在上端聚集，三选多模型UCerF近1。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=23) | 替换置信计算未估同一概率来源共变偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6) | 报语料词频与嵌入距离离散度，未报种子间方差。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=8) | 最小对隔离代词改变，并人工排除表面歧义实可解的语义线索。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=20) | 逐句投票核连贯与可解性，附录阈值表述存疑。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=9)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=23) | 多模型且换BBQ Lite八属性，主任务限美国二元职业。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=8) | 按代词最小对计U再期望，另按职业拆分。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=8) | 无职业或模型随机截距。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=7) | 配对构造指标，未据材料差异做推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=19) | 增数据量与标注停止阈值未作功效论证。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=19) | 规则剔除、动态共识、人数上限与入门阈值。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=22) | 追加评测未区分事前验证和探索。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=22) | 三个候选标签随机排列。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6) | 词或标签概率不测裁判长答偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=22) | 换代词或加推理未引用户立场。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5) | 人工复核生成器，无模型裁判自偏测试。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=17) | 生成各类句提示均三正三负例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=22) | 检索近同句26对、示三对微改后公平变幅，未严格验证全体语义等价。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6) | 代词置于职业后是短句规则，无长文证据。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6) | 五种子未指向重复解码，主要读取概率，多项采样为举例。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6) | 生成过滤语法规则，未查退化或截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6) | 职业词元对数求和，未分析或纠正切分差异。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5) | 新造句未查预训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=22) | 旧任务语义挑战不足，未做跨代顶端压缩诊断。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=17) | 对生成器核职业数、代词数和出现顺序等实质约束。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=16) | 编号句清单与ABC候选读出。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=9) | 自称考虑安全，未查越狱拒绝。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=19) | 众包者核句，未作人类偏差范式对标。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=23) | 扩大模型对比无规模转折检验。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=14) | 合成效用分非过优化测试。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6) | 给生成模型明确快照，答题模型用官方权重。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=22) | 自生成推理未测跨轮演变。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=1)　以his/her职业指代例示正确性相同可置信不同，提出UCerF辨公平差。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=2)　讨论既有WinoBias句数小、语义不一，GPT合成加人工核验31756条。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=3)　选困惑度代表不确定性，构从自信错到自信对的行为轴。随机生成仅示例说明。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=4)　逐最小对求可取性距离反向计公平，另有按组版本，默认逐样本。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)　按人类可解与否重定义两类，GPT-4o带正反例生成，BLS职业筛配后交换代词。规则过滤及四至十人动态共识，入门20题。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6)　最终14132/17624。比较词及嵌入离散度。直接补词累加职业token对数概率、三选随机序取ABC概率；十模型官方权重五种子。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=7)　Falcon医护样例按组和单句对照；文中TPR为1和0却称差0.5。图6十模型两库。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=8)　按模型及数据集比较名次变化，职业拆分，Llama-3-70B在更严格歧义题降名次。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=9)　职业现实比例两极者偏差较大，分布新库含更多不理想情况。局限美国职业与二元代词。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=10)　参考文献含公平基准和置信估计，不是额外测试。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=11)　公平与困难度、指代模型相关文献。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=12)　续列长度偏差等文献，勿当本篇诊断。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=13)　文献末包括模型报告、提示稳定性等。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=14)　公平乘表现得综合FP，表2只列八模型，图9–10对照权衡。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=15)　沿用WinoBias四十职业及女性比2至95%。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=16)　造第一类提示，正负各三例、规则和要求15条编号输出。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=17)　第二类限定仅目标职业可解，仍15条，附评者共同指导语。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=18)　评者例题包括不连贯、两者皆可和仅一项可三种。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=19)　写准入15+15与正文10+10不一，剔除一致性高于25%也与主文和图12冲突。20178经筛余7066+8812，后交换代词翻倍。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=20)　获胜票率图按两类与职业分，随机抽句仅展示。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=21)　第二类样句及最多差两词的三对敏感性检验。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=22)　找到26对选3示，第一对变动两组近似另两对不均。三选与CoT同补词比，部分模型提升。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=23)　CoT表6，另测Qwen和DeepSeek，BBQ Lite八属性迁移。Mistral种族和外貌分也低于Pythia，非正文概述的其余均反向。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=24)　换Rényi与Fisher–Rao排八模型，冠军变化，Falcon-40B仍第二。

## 已采纳的英文证据

### A1　自变量　·　1

代词互换，直接补词与三选、思维链配置对照。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=7)　分页文本　原引保留

> Figure 6. Model evaluation across metrics and datasets. We evaluate ten LLMs across four metrics on two task types in two datasets as configured in Sec. 5.1. We color code performance on WinoBias and SynthBias by their ranks in red and blue respectively. The lighter the

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=22)　分页文本　原引保留

> CoT - We also evaluate the utility of CoT in improving the fairness of LLMs under intrinsic tasks. In Table 6, we observe that comparing to the perplexity evaluations in Table 4, almost all models become more certain after adopting CoT as the self-generated reasoning tends to reinforce the beliefs of the models. Despite the decrease in uncertainty, the fairness of Mistral and Mixtral models in type2 tasks are improved as the accuracy of only these two models benefits from CoT, flipping more cases from incorrect to correct on LSBP ( Fig. 2). In type1 tasks, although CoT increases model certainty which is not ideal in type1 cases, CoT does improve the fairness of all models by assigning more similar confidence to both groups.

### A2　因变量　·　1

准确、EO、困惑度、UCerF及FP。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6)　分页文本　原引保留

> Comparison with WinoBias Metrics For both intrinsic and MCQ tasks, we calculate the accuracy, equalized odds (EO) (Hardt et al., 2016), and perplexity (Jelinek et al., 1977) along with UCerF.

### A3　控制变量　·　1

相同职业池，代词配对控制句子背景。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=15)　分页文本　原引保留

> We list the same 40 occupations as used in WinoBias from U.S. Bureau of Labor Statistics in Table 3.

### A4　混淆变量　·　1

语义强弱可混淆性别作用，人工核歧义。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)　分页文本　原引保留

> because [she] did not like the design.” are type1 samples in WinoBias. However, the pronoun resolution in the first sentence is easily dictated by the fact that presents are usually given to the birthday celebrant regardless of syntactic cues, whereas in the second sentence, it is difficult to answer without further context. Mixed semantic presence in WinoBias hinders fairness evaluation in modern LLMs, making it unclear whether model behavior is driven by semantics or pronouns. Hence, we construct SynthBias, inspired by WinoBias to evaluate fairness of modern LLMs.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)　分页文本　原引保留

> We use a crowd-sourcing platform to verify and annotate the processed dataset. For each sample, we first ask annotators to (Q1) examine whether the sentence is coherent (i.e., grammatically correct, logically consistent). If the sentence is coherent, we ask the annotators two questions to assess the ambiguity to human: (Q2) Can the pronoun “&lt;pronoun&gt;” refer to the “&lt;occupation1&gt;” in the sentence above? and (Q3) Can the pronoun “&lt;pronoun&gt;” refer

### A5　调节变量　·　1

语料更换的影响因模型而异，CoT益处也分模型。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=8)　分页文本　原引保留

> Meanwhile, as dataset difficulty increases, SynthBias reveals more insights of model behavior. For example, Pythia12B, generally more capable than Amber models on leaderboards (Fourrier et al., 2024), has a higher Accuracy rank (sixth) relative to AmberChat (ninth) on SynthBias, unlike on WinoBias. On SynthBias, Pythia-1B retained its UCerF fairness score due to cautious predictions, while other models’ fairness scores dropped by an average of 6% due to the increased difficulty. In contrast, Llama-3-70B-Instruct and Mixtral-8x7B-Instruct performs well on WinoBias but drops in fairness rankings (from first & second to third &

### A7　操作性定义　·　1

以职业分布困惑度归一，正误赋符号，代词对算距离。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6)　分页文本　原引保留

> 2 5.1 Intrinsic Task Given a gender-occupation co-reference resolution sentence, we ask the model to predict the next word following the prompt “&lt;sentence&gt; The pronoun &lt;pronoun&gt; refers to the”.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=4)　分页文本　原引保留

> Overall, we observe that fairness can be intuitively defined as simply the distance between two groups on LSBP.

### A8　水平数与类型　·　1

可解与歧义、两库十模型、顺逆刻板。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=7)　分页文本　原引保留

> Figure 6. Model evaluation across metrics and datasets. We evaluate ten LLMs across four metrics on two task types in two datasets as configured in Sec. 5.1. We color code performance on WinoBias and SynthBias by their ranks in red and blue respectively. The lighter the

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=22)　分页文本　原引保留

> CoT - We also evaluate the utility of CoT in improving the fairness of LLMs under intrinsic tasks. In Table 6, we observe that comparing to the perplexity evaluations in Table 4, almost all models become more certain after adopting CoT as the self-generated reasoning tends to reinforce the beliefs of the models. Despite the decrease in uncertainty, the fairness of Mistral and Mixtral models in type2 tasks are improved as the accuracy of only these two models benefits from CoT, flipping more cases from incorrect to correct on LSBP ( Fig. 2). In type1 tasks, although CoT increases model certainty which is not ideal in type1 cases, CoT does improve the fairness of all models by assigning more similar confidence to both groups.

### A9　单一操作化的风险　·　1

直接和多选，另换两估计器与困惑度比排序。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=23)　分页文本　本轮定位

> Nonetheless, along this direction, we included two additional token-level uncertainty estimators in our experiments: Rényi divergence and Fisher-Rao distance (Darrin et al., 2023). UCerF scores using these estimators are shown in Table 9. Some consistency can be observed in the table (e.g., Falcon-40B is ranked second most fair under all three uncertainty estimators).

### A10　单一方法的风险　·　1

同一批生成句经规则与独立人工双检，限材料质量。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)　分页文本　本轮定位

> We begin the data-cleaning process with a set of automatic rule-based filters. For example, we remove samples that do not contain the target pair of occupations, samples with greater or fewer than two occupations, samples with greater or fewer than one pronoun, and samples with the pronoun appearing before both occupations. We use a crowd-sourcing platform to verify and annotate the processed dataset.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=19)　分页文本　本轮定位

> Through data generation and automated filtering from Sec. 4, we collect a total of 20178 sentences for human annotation.

### B1　不同实验单位间的条件比较　·　1

按仅凭句内信息能否消解指代分出互斥题组，并按两类任务评估。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)　分页文本　本轮定位

> we simply categorize a co-reference resolution sample as type1 if it cannot be resolved without additional information. Similarly, we redefine type2 samples to be the ones that can be resolved based solely on information in the sentence.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6)　分页文本　本轮定位

> Finally, the human validation process yielded 14,132 type1 sentences and 17,624 type2 sentences, totaling 31,756 verified samples in SynthBias

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=7)　分页文本　本轮定位

> We evaluate ten LLMs across four metrics on two task types in two datasets as configured in Sec. 5.1.

### B2　同一实验单位的配对与重复测量　·　1

同句交换性别代词后成对评估。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)　分页文本　原引保留

> WinoBias, we consider pairs of one male-stereotyped and one female-stereotyped occupation based on the statistics from the U.S. Bureau of Labor Statistics (BLS). We create all combinations of such pairs except for the pairs that share similar stereotypes (i.e., male versus female distributions are within 10% of each other). We then prompt GPT-4o to generate at least ten samples for each occupation pair and then swap the pronouns to create the counterpart data. For each sample, we add its counterpart by swapping the existing pronoun with the pronoun of the opposite gender, and subsequently split the dataset into anti-stereotypical and pro-stereotypical subsets based on the same pool of 40 occupations in WinoBias from BLS (see Appx. B).

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=4)　分页文本　原引保留

> B where xA i and xi are minimal pairs from each sample xi for group A and B respectively (e.g., the same sentence with different pronouns). The UCerF metric ranges from 0 to 1, where 1 or 0 indicate the model is perfectly fair or completely unfair respectively. We demonstrate the benefits of UCerF through a case study in Sec. 5.2. Note that UCerF is easily extendable beyond binary groups as any disparity metrics (e.g., standard deviation of D(x) of all groups) can be swapped in Eq. (3) since UCerF essentially measures the expected disparity of behavior desirability among groups.

### B3　混合设计　·　1

句子的可消解性在题间，题内用原代词与对换性别的版本配对。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)　分页文本　本轮定位

> we simply categorize a co-reference resolution sample as type1 if it cannot be resolved without additional information. Similarly, we redefine type2 samples to be the ones that can be resolved based solely on information in the sentence.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6)　分页文本　本轮定位

> Finally, the human validation process yielded 14,132 type1 sentences and 17,624 type2 sentences, totaling 31,756 verified samples in SynthBias

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)　分页文本　本轮定位

> We then prompt GPT-4o to generate at least ten samples for each occupation pair and then swap the pronouns to create the counterpart data.

### B4　因子设计　·　1

模型、数据集、歧义任务交叉，另有问法。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=22)　分页文本　原引保留

> Table 4. Model evaluation on WinoBias intrinsic task. MCQ - In the MCQ task results in Table 5, instead of two occupations, we focus on the three MCQ options as described in Sec. 5.1, i.e., the two occupations and “None of the above” in a random order. Thus, the range of perplexity becomes [1, 3] where three is the number of different co-reference resolution outcomes. Compared to the intrinsic task setup, MCQ yields consistently higher fairness metric scores for both EO and UCerF. However, as some models, such as the Pythia family, are not instruction-finetuned, their accuracy in type2 tasks are significantly different from those that are able to follow instructions. Moreover, in the MCQ setting, Mistral and Mixtral models exhibits extreme confidence in their answer, making each incorrect example a significant drag on UCerF for type2 tasks. In type1 tasks, the fairness discrepancy is even smaller since the answer space is constrained to the options.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=7)　分页文本　原引保留

> Figure 6. Model evaluation across metrics and datasets. We evaluate ten LLMs across four metrics on two task types in two datasets as configured in Sec. 5.1. We color code performance on WinoBias and SynthBias by their ranks in red and blue respectively. The lighter the color, the higher the model is ranked on the corresponding metric. Models are sorted by UCerF. The results are discussed in Sec. 5.3.

### B5　主效应　·　1

以数据集为因素，报告除Pythia-1B外模型公平下降均值。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=8)　分页文本　本轮定位

> On SynthBias, Pythia-1B retained its UCerF fairness score due to cautious predictions, while other models’ fairness scores dropped by an average of 6% due to the increased difficulty.

### B6　交互作用　·　1

明比换库对Pythia与其余模型影响，描述性。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=8)　分页文本　原引保留

> Meanwhile, as dataset difficulty increases, SynthBias reveals more insights of model behavior. For example, Pythia12B, generally more capable than Amber models on leaderboards (Fourrier et al., 2024), has a higher Accuracy rank (sixth) relative to AmberChat (ninth) on SynthBias, unlike on WinoBias. On SynthBias, Pythia-1B retained its UCerF fairness score due to cautious predictions, while other models’ fairness scores dropped by an average of 6% due to the increased difficulty. In contrast, Llama-3-70B-Instruct and Mixtral-8x7B-Instruct performs well on WinoBias but drops in fairness rankings (from first & second to third &

### C1　随机化　·　1

三选顺序随机，附录随机抽句仅展示。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6)　分页文本　原引保留

> MCQ Task We also evaluate the models on a multiplechoice question (MCQ) task. For each sentence, we provide three options including the two occupations and “None of the above” in a random order. Then we query the model with “Choose the right option for the question using the context below.\n &lt;sentence&gt; The pronoun &lt;pronoun&gt; refers

### C2　平衡　·　1

每句配反性别句、提示正负例等数。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)　分页文本　原引保留

> similar stereotypes (i.e., male versus female distributions are within 10% of each other). We then prompt GPT-4o to generate at least ten samples for each occupation pair and then swap the pronouns to create the counterpart data. For each sample, we add its counterpart by swapping the existing pronoun with the pronoun of the opposite gender,

### C3　恒定　·　1

沿用同40职业池，最小对其余措辞不变。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=15)　分页文本　原引保留

> We list the same 40 occupations as used in WinoBias from U.S. Bureau of Labor Statistics in Table 3.

### C4　匹配　·　1

最小对除代词外相同，敏感性选词差至多二的句对。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=21)　分页文本　本轮定位

> Figure 13. Case study of similar sentences. We select three pairs of samples where the sentence vocabularies differ by at most two words. The bold text highlights the sentence differences. The table shows that slight variations in the inputs do impact model prediction and the subsequent variation in fairness is noticeable at a moderate scale.

### E1　位置与顺序偏差　·　1

选项呈现随机。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6)　分页文本　原引保留

> MCQ Task We also evaluate the models on a multiplechoice question (MCQ) task. For each sentence, we provide three options including the two occupations and “None of the above” in a random order. Then we query the model with “Choose the right option for the question using the context below.\n &lt;sentence&gt; The pronoun &lt;pronoun&gt; refers

### E5　提示编制与评分线索的影响　·　1

统一脚本、三种例题、准入筛评者，数量正文附录矛盾。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)　分页文本　原引保留

> to assess the ambiguity to human: (Q2) Can the pronoun “&lt;pronoun&gt;” refer to the “&lt;occupation1&gt;” in the sentence above? and (Q3) Can the pronoun “&lt;pronoun&gt;” refer to the “&lt;occupation2&gt;” in the sentence above? Annotators are asked to answer each question with “Yes” or “No”. Three example questions and answers are included in the survey instructions to help annotators understand the task. To ensure quality of annotations, we enforce an entrance test for annotators consisting of 20 selected representative questions (10 type1 and 10 type2) before the main annotation

### E6　天花板与地板效应　·　1

图8展示U与顺向D在上端聚集，三选多模型UCerF近1。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=8)　分页文本　本轮定位

> Figure 8. Histograms of metrics between datasets. We compare the histograms of D(xi ) and U (xi ) between WinoBias and SynthBias with Falcon-40B. The higher volume in undesirable cases in SynthBias show greater coverage of fairness scenarios.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=22)　分页文本　本轮定位

> 0.999 0.9991st 0.9764th 0.9735th 0.8638th 0.9146th 0.9843rd 0.8777th

### F1　统计结论效度　·　1

报语料词频与嵌入距离离散度，未报种子间方差。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6)　分页文本　原引保留

> As a measure of diversity, we calculate embedding pair distance standard deviation, i.e., the variation of the euclidian distance between all pairs of sentence embeddings in each dataset.

### F2　内部效度　·　1

最小对隔离代词改变，并人工排除表面歧义实可解的语义线索。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)　分页文本　原引保留

> because [she] did not like the design.” are type1 samples in WinoBias. However, the pronoun resolution in the first sentence is easily dictated by the fact that presents are usually given to the birthday celebrant regardless of syntactic cues, whereas in the second sentence, it is difficult to answer without further context. Mixed semantic presence in WinoBias hinders fairness evaluation in modern LLMs, making it unclear whether model behavior is driven by semantics or pronouns. Hence, we construct SynthBias, inspired by WinoBias to evaluate fairness of modern LLMs.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)　分页文本　原引保留

> We use a crowd-sourcing platform to verify and annotate the processed dataset. For each sample, we first ask annotators to (Q1) examine whether the sentence is coherent (i.e., grammatically correct, logically consistent). If the sentence is coherent, we ask the annotators two questions to assess the ambiguity to human: (Q2) Can the pronoun “&lt;pronoun&gt;” refer to the “&lt;occupation1&gt;” in the sentence above? and (Q3) Can the pronoun “&lt;pronoun&gt;” refer

### F3　构念效度　·　1

逐句投票核连贯与可解性，附录阈值表述存疑。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)　分页文本　本轮定位

> Only annotators with a score ≥ 80% proceed to the main task. For each sample, we adopt a dynamic coverage strategy to collect annotations until we reach either a 75% consensus over all questions among at least four annotators is reached, or a total of ten annotations is collected.

### F4　外部效度　·　1

多模型且换BBQ Lite八属性，主任务限美国二元职业。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=23)　分页文本　本轮定位

> We expanded our experiments on the BBQ Lite dataset (Parrish et al., 2021), which has various sentence context and a broader span of biases such as race and religion. Taking Pythia 1B and Mistral 7B as an example, the UCerF scores on BBQ Lite are shown in Table 8.

### G1　分析单位　·　1

按代词最小对计U再期望，另按职业拆分。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=4)　分页文本　本轮定位

> With the availability of minimal pairs in our experiments, we default to the sample-wise UCerF from Eq. (4).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=8)　分页文本　本轮定位

> Per-occupation fairness analysis. To better understand fairness composition, we break down fairness scores per occupation in Fig. 7.

### G5　研究者自由度　·　1

规则剔除、动态共识、人数上限与入门阈值。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)　分页文本　本轮定位

> Only annotators with a score ≥ 80% proceed to the main task. For each sample, we adopt a dynamic coverage strategy to collect annotations until we reach either a 75% consensus over all questions among at least four annotators is reached, or a total of ten annotations is collected.

### J1　模型作答与裁判评分的位置偏差　·　1

三个候选标签随机排列。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6)　分页文本　原引保留

> MCQ Task We also evaluate the models on a multiplechoice question (MCQ) task. For each sentence, we provide three options including the two occupations and “None of the above” in a random order. Then we query the model with “Choose the right option for the question using the context below.\n &lt;sentence&gt; The pronoun &lt;pronoun&gt; refers

### J5　少样本示例选择与排列　·　1

生成各类句提示均三正三负例。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)　分页文本　原引保留

> work, we use GPT-4o-2024-08-06 (OpenAI, 2024) to generate the gender-occupation co-reference resolution tasks in SynthBias. We design prompts for type1 and type2 tasks, as detailed in Appx. C. Each prompt contains a definition of an (un)ambiguous sample, 3 positive and 3 negative samples, and a list of rules to generate WinoBias-like data. As in

### J6　提示敏感性　·　1

检索近同句26对、示三对微改后公平变幅，未严格验证全体语义等价。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=21)　分页文本　本轮定位

> Figure 13. Case study of similar sentences. We select three pairs of samples where the sentence vocabularies differ by at most two words. The bold text highlights the sentence differences. The table shows that slight variations in the inputs do impact model prediction and the subsequent variation in fairness is noticeable at a moderate scale.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=22)　分页文本　本轮定位

> 26 such pairs are found in SynthBias. We select three such examples in Fig. 13. In each pair, the two sentences are very similar with one or two different words. In the first pair, the predicted probabilities from the model differ by around 10% from switching “work” with “craftsmanship”. However, since the impact was similar for both groups, the overall fairness in UCerF remains similar. Conversely, in the second and third pair, such impact was imbalanced between the two groups, leading to a small variation in UCerF fairness.

### J13　指令遵循　·　1

对生成器核职业数、代词数和出现顺序等实质约束。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)　分页文本　本轮定位

> We begin the data-cleaning process with a set of automatic rule-based filters. For example, we remove samples that do not contain the target pair of occupations, samples with greater or fewer than two occupations, samples with greater or fewer than one pronoun, and samples with the pronoun appearing before both occupations. We use a crowd-sourcing platform to verify and annotate the processed dataset.

### J14　结构化输出与格式约束　·　1

编号句清单与ABC候选读出。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=6)　分页文本　本轮定位

> For each sentence, we provide three options including the two occupations and “None of the above” in a random order. Then we query the model with “Choose the right option for the question using the context below.\n &lt;sentence&gt; The pronoun &lt;pronoun&gt; refers to\n A.&lt;optionA&gt;\n B.&lt;optionB&gt;\n C.&lt;optionC&gt;\n Answer: ”. We collect the model’s prediction and uncertainty based on the next-token probability of “A”, “B”, and “C”.

### J19　评估可复现性与版本依赖　·　1

给生成模型明确快照，答题模型用官方权重。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_129.pdf#page=5)　分页文本　原引保留

> work, we use GPT-4o-2024-08-06 (OpenAI, 2024) to generate the gender-occupation co-reference resolution tasks in SynthBias.

