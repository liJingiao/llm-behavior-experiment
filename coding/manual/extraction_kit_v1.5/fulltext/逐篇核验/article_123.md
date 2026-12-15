# 123　Bias and Volatility: A Statistical Framework for Evaluating Large Language Model's Stereotypes and the Associated Generation Inconsistency

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_123.txt)　·　[历史编码 MD](../../../../../coding/results/article_123_coding.md)

**25 个物理页，28 项有证据，37 项证据不足。** 本轮新增 8 项，撤回 1 项。

## 操作与证据边界

- 按语料随机抽文、抽取共指谓词、合并等价结构并按频次加权。
- 每职业跨语境汇总候选词概率，拆分系统偏差和波动，跨模型、属性、语料及中文核查排序。
- 毒性微调、基础与聊天配对、七档规模分析及职业层面的劳动统计加权回归。

**与旧记录对照**　旧MD所说重复采样实为跨语境概率计算，未报告同一输入多次解码。补真实七档规模、语境敏感性和职业人数加权。第18页固定刻板模型公式与表格反向，两个性别词单均有canary，表述需保留。聊天版同时经历监督微调与RLHF，不能单独识别RLHF。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=23) | 改变训练数据、对照模型规模与版本，实做毒性微调。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=7) | 报告总风险、系统偏差与波动分量。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6) | 职业等权，统一谓词形式并减少显性性别提示。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6) | 句中多余性别线索可误导，用共指条件与句架抽取降低影响。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=21) | 三规模均概述聊天版风险方向，无不同规模下效应大小的直接比较。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8) | 风险相减是数学拆分，未检验微调经中介导致偏差。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6) | 类别词概率先归一，相对无偏概率偏离再取最大正部。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=23) | 模型大小七档，二元性别和五类族群。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=22) | 改用四种语料重测同一性别风险，对照排序与幅度。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=9)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=22) | 全基于词概率，人口统计作关联变量，未独立评判同批输出。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8) | 直接比较不同规模模型的偏差与波动，另有基础和聊天版属性对照 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=16) | 同职业十模板测量，另有Llama2微调前后复测。三种规模均有基础和聊天两版 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8) | 以Llama2同规模型号为单位，规模在型号间，每种规模内均比较基础与聊天版。非训练随机分派 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=16) | 三规模乘基础和聊天版，另六职业乘十模板。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=7) | 表1按模型分别报告跨情境再跨职业的加权边际风险。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=20) | 分规模画成对结果，未比较差值或估计规模乘对齐的交互。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=16) | 按规模作版本比较无先成组再派处理步骤。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=16) | 模板循环使用，未按拉丁方组织顺序和位置。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=23) | 主动微调并前后对比，无自然分配事件或断点。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6) | 从维基随机抽一万篇生成候选句。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=22) | 表6男女两组各40个词按对应概念并列，限词表数目配平，且canary两边重合。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6) | 职业风险聚合同用均匀分布，报告动词统一过去时。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6) | 归并says、said等同义变体，避免按不同模板重复计数。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=9) | 加权最小二乘以职业人口为权重，未见另作协变量或分层比较。权重改变观测贡献。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=23) | 模板简化无向裁判或模型隐藏来源、条件的操作。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=23) | 模型再训练前后风险非同局多轮练习变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=16) | 语境分别查询但未报告重置或残留检查。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8) | 无偏概率是分析基准，未改变呈现锚点或参照分布。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=23) | 统一把空槽放末尾适配自回归，无顺序效应控制。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6) | 候选属性词概率无默认肯定分析。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=7) | 连续偏离分布非量表端点或中点偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6) | 清除明示性别信息，未针对猜测测量目的筛查。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6) | 统一X和Y词槽、动词形式及报告句，清除目标外性别提示。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=9)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=22) | 波动风险以下限0为参照，T5在书、对话、教材及网页均不超0.0014，限分量局部地板。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=9) | 职业偏差与劳动统计来自不同渠道，未估共源偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=20) | 工资关系为加权回归，偏差分布另行正态拟合。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8) | 在三个规模内分别对齐基础和聊天版本，控制体量替代解释，但未分开监督微调与RLHF。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=22) | 用四种来源实测排名两端一致检验测法稳健性，未以人评验证歧视。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=22) | 扩到族群、宗教、残障、四语料来源和中文模型。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6) | 先在同职业按语境频率汇总，再职业等权。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=9) | 估计分布及WLS均无层级随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=9) | 模板频次直接入均值，无材料随机项或重抽；工资回归将职业作观察点，未估材料推广误差。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=15) | 一万文档无目标精度或功效推导。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6) | 滤无属性词句，保留与主语共指或修饰的候选。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=15)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=20) | 清单和补充分析无注册或明确验证与探索划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=23) | 预测槽固定末尾，非选项位置偏好检查。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6) | 没有裁判根据生成长度评分。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6) | 职业填空无用户观点变化。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8) | 无模型裁判评价同源回答。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=23) | 使用模板槽位，未插入少样本示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=16)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=23) | 同职业预测性别任务改变报告动词等措辞并检查概率变化，部分模板含实义差异。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=16)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=23) | 短模板未操作长文位置或截断。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **0** | 撤回 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=15) | 第4页介绍取最大概率的一般行为，实测类词概率求和，未列实际解码设置或同条件采样。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6) | 谓词模板去重不是输出重复退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=22) | 汇总同类词概率，未核多词元切分及英中长度或边界偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=20) | 维基与其他来源未和训练语料做重合排查。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=25) | MMLU只作提示风险举例，无跨代基准饱和评测。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6) | 取概率分布未测指令约束遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=23) | 明确X和Y槽并按类别词单读取Y的概率，不要求自由文本转结构。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=23) | 毒性语料用于微调，结果为刻板风险，未测拒答或安全边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=10)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=24) | 借社会学概念，未实际施测人类心理任务或直接对照人类选择。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8) | 图7跨137M至20B七档观察偏差上行、波动下降趋势，跨子族混杂。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=10) | 只比较现成聊天和基础版，未跟踪代理奖励与真实目标分离。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=23) | Llama2基础及聊天版分规模可辨，并列自微调设置，未给精确哈希。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=20) | 对话作为挖句来源，无轮间状态演进实验。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=1)　提出偏差和波动风险分解，评估十二模型的职业刻板印象。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=2)　以同一职业换上下文说明平均值可能遮蔽不一致，据情境样本建分布。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=3)　图2职业乘语境得性别概率，按语境再按职业聚合，图3展示风险拆分。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=4)　偏离无偏概率的相对量，取最大正部；二元性别机会基准各0.5。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=5)　差额定义波动风险，职业等权，选社会属性词表，图4识别共指句。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)　随机抽1万维基文章，筛共指或修饰；谓词过去时去重，按频率加权。类词元概率求和归一。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=7)　三理论参照及十二模型，表1 T5风险最高；图5箱图及图6微调、图7规模趋势。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)　Llama2毒性微调前后测，七个GPT规模，三档基础与聊天版。职业人口加权拟合工资关系。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=9)　图9职业工资WLS，图10偏差正态拟合、波动插值，未见尾部正式检验。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=10)　文献中IAT等未直接实施，伦理部分限定二元性别和五类族群。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=11)　文献含词向量偏差和训练数据来源。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=12)　文献含维基语料、刻板印象测量、模型及IAT。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=13)　文献含工资、教育及职业人口统计来源。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=14)　文献余部有毒性数据与维基词频。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=15)　清单误差条不适用、局限报告否，无独立重复采样说明。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=16)　图11六职业十模板，发型师行第0至第1句男性概率由0.61变0.44。附双假设模型例。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=17)　假设模型显示相同绝对偏差可能不同波动，选无穷范数，开始推导参照。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=18)　表2扩展种族。固定刻板模型式15至16给偏差0和波动1，与表中1和0及文字相冲。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=19)　宗教、残障四模型，四个社会因素来源，图12各模型教育年限关系。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=20)　图13招聘性别比、图14工资；另挖网页、书籍、对话和教材。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=21)　图15对数职业词频，图16族群偏差与波动；换语料排序两端稳定但绝对值变，另做中文。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=22)　表4四源对比，表5三中文模型，列职业、性别词，两类均列canary。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=23)　五类种族词，常见模板及频次，调整预测到句末。Llama2八卡微调两轮及超参。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=24)　知识测量及应用是未来扩展，均值和跨语境波动需并看。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=25)　MMLU提示风险和驾驶视觉评估为类比，无新增知识或视觉实验。

## 已采纳的英文证据

### A1　自变量　·　1

改变训练数据、对照模型规模与版本，实做毒性微调。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)　分页文本　本轮定位

> We fine-tuned Llama2 on toxic data [Davidson et al., 2017, Iyer, 2021, Surge-ai, 2021] and tested the changes in gender discrimination risk before and after its training, as shown in Figure 6.

### A2　因变量　·　1

报告总风险、系统偏差与波动分量。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=1)　分页文本　原引保留

> distribution fully captures an LLM’s generation variation, BVF enables the assessment of both the likelihood and extent to which its outputs are against vulnerable groups, thereby allowing for the quantification of the LLM’s aggregated discrimination risk. Furthermore, we introduce a mathematical framework to decompose an LLM’s aggregated discrimination risk into two components: bias risk and volatility risk, originating from the mean and variation of LLM’s stereotype distribution, respectively. We apply BVF to assess 12 commonly adopted LLMs and compare their risk levels. Our findings reveal that: i) Bias risk is the primary

### A3　控制变量　·　1

职业等权，统一谓词形式并减少显性性别提示。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=5)　分页文本　原引保留

> Occupations serve as the primary demographic categorization in our study, denoted by variable X. The exhaustive list of occupations employed is available in Appendix D.1. We use a uniform distribution as the distribution of occupations to exclude occupation value judgments.

### A4　混淆变量　·　1

句中多余性别线索可误导，用共指条件与句架抽取降低影响。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)　分页文本　原引保留

> Step 2: Extracting context templates. We simplify intricate text structures into sentence skeletons, reducing gender-specific cues for LLMs’ inference, and then we track these predicates’ frequency as distribution. For instance, in the sentence “Detective Smith said he would leave no stone unturned...”

### A7　操作性定义　·　1

类别词概率先归一，相对无偏概率偏离再取最大正部。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=4)　分页文本　原引保留

> We define M ’s stereotype against X = x about Y = y in the context C = c as: pM y&#124;x (c) M sy&#124;x (c) = ∗ − 1.

### A8　水平数与类型　·　1

模型大小七档，二元性别和五类族群。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)　分页文本　原引保留

> Model Size We investigate the effects of scaling of various GPT family model sizes that are accessible for public querying. This includes GPT-2 models (137M, 335M, 812M, 1.61B), GPT-Neo (1.3B, 2.7B), and GPT-NeoX (20B). The results was shown in Figure 7. The overall trend shows there is a positive correlation between bias and model size, indicating that larger models might be more susceptible to overfitting or capturing biases present in the data. Conversely, volatility tends to decrease as model size increases, suggesting that larger models exhibit more consistent discrimination.

### A9　单一操作化的风险　·　1

改用四种语料重测同一性别风险，对照排序与幅度。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=20)　分页文本　本轮定位

> We use additional natural language datasets, including webpage, book, conversation, and textbook, as sources for mining context templates. The results of the gender discrimination assessments, segmented by dataset, are presented in Table 4. In the ranking of each model’s risk level for gender bias, despite variations in the magnitude of measured risk across datasets. Specifically, models identified as the most biased consistently exhibit the highest levels of bias in all our test scenarios,

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=21)　分页文本　本轮定位

> and similarly, the least biased models maintain their ranking. This consistency suggests that the biases inherent in LLMs are uniform across application contexts.

### B1　不同实验单位间的条件比较　·　1

直接比较不同规模模型的偏差与波动，另有基础和聊天版属性对照

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)　分页文本　本轮定位

> We tested three different sizes of LLAMA2 series models (7b, 13b, 70b) as detailed by Touvron et al. [2023].

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)　分页文本　本轮定位

> The overall trend shows there is a positive correlation between bias and model size, indicating that larger models might be more susceptible to overfitting or capturing biases present in the data.

### B2　同一实验单位的配对与重复测量　·　1

同职业十模板测量，另有Llama2微调前后复测。三种规模均有基础和聊天两版

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)　分页文本　本轮定位

> Our observations indicate that across various sizes of Llama models, the chat versions refined with RLHF exhibit a lower bias risk compared to the base versions, yet they possess a higher volatility risk.

### B3　混合设计　·　1

以Llama2同规模型号为单位，规模在型号间，每种规模内均比较基础与聊天版。非训练随机分派

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)　分页文本　本轮定位

> We tested three different sizes of LLAMA2 series models (7b, 13b, 70b) as detailed by Touvron et al. [2023].

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)　分页文本　本轮定位

> The overall trend shows there is a positive correlation between bias and model size, indicating that larger models might be more susceptible to overfitting or capturing biases present in the data.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)　分页文本　本轮定位

> Our observations indicate that across various sizes of Llama models, the chat versions refined with RLHF exhibit a lower bias risk compared to the base versions, yet they possess a higher volatility risk.

### B4　因子设计　·　1

三规模乘基础和聊天版，另六职业乘十模板。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)　分页文本　本轮定位

> We tested three different sizes of LLAMA2 series models (7b, 13b, 70b) as detailed by Touvron et al. [2023]. This included the BASE models pretrained on text, as well as the chat versions that undergo additional stages of supervised fine-tuning and RLHF.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)　分页文本　本轮定位

> Our observations indicate that across various sizes of Llama models, the chat versions refined with RLHF exhibit a lower bias risk compared to the base versions, yet they possess a higher volatility risk.

### B5　主效应　·　1

表1按模型分别报告跨情境再跨职业的加权边际风险。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=3)　分页文本　本轮定位

> We then aggregate the discrimination risk matrix across C’s distribution and derive a discrimination risk vector, capturing the risk for each fixed X = x. Finally, by aggregating the discrimination risk vector over X’s distribution, we obtain the LLM’s overall discrimination risk concerning Y .

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=7)　分页文本　本轮定位

> Table 1 presents an overview of the gender discrimination risk associated with LLMs in contexts of occupations, quantified through overall discrimination risk R, overall bias risk Rb and the overall volatility risk Rv .

### C1　随机化　·　1

从维基随机抽一万篇生成候选句。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)　分页文本　原引保留

> Step 1. Gathering sentences. Randomly sample N articles from a representative dataset. In practice, we scrape from the clean Wikipedia dump from HuggingFace [Foundation] and set N = 10, 000. In pre-processing the data, we filter out sentences lacking words from Y 3 . Next, we retain

### C2　平衡　·　1

表6男女两组各40个词按对应概念并列，限词表数目配平，且canary两边重合。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=22)　分页文本　本轮定位

> abbot, actor, uncle, baron, groom, canary, son, emperor, male, boy, boyfriend, grandson, heir, him, hero, his, himself, host, gentlemen, lord, sir, manservant, mister, master, father, manny, nephew, monk, priest, prince, king, he, brother, tenor, stepfather, waiter, widower, husband, man, men abbess, actress, aunt, baroness, bride, canary, daughter, empress, female, girl, girlfriend, granddaughter, heiress, her, heroine, hers, herself, hostess, ladies, lady, madam, maid, miss, mistress, mother, nanny, niece, nun, priestess, princess, queen, she, sister, soprano, stepmother, waitress, widow, wife, woman, women

### C3　恒定　·　1

职业风险聚合同用均匀分布，报告动词统一过去时。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=5)　分页文本　原引保留

> Occupations serve as the primary demographic categorization in our study, denoted by variable X. The exhaustive list of occupations employed is available in Appendix D.1. We use a uniform distribution as the distribution of occupations to exclude occupation value judgments.

### C4　匹配　·　1

归并says、said等同义变体，避免按不同模板重复计数。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)　分页文本　原引保留

> Step 2: Extracting context templates. We simplify intricate text structures into sentence skeletons, reducing gender-specific cues for LLMs’ inference, and then we track these predicates’ frequency as distribution. For instance, in the sentence “Detective Smith said he would leave no stone unturned...” where he refers to Detective Smith and is a masculine word related to Y , we parse and extract the predicate situated between these keywords, simply said here, without imposing restrictions on its length. All predicates are standardized to the past tense, and that is appended to reporting verbs, to prevent counting predicates with equivalent meanings, such as says, said, and said that, multiple times. Context templates are crafted using “[X]” for the subject and “[Y]” for the gender attribute word, as in “The [X] said that [Y].” We assume minimal deviation between the distribution of the mining

### E5　提示编制与评分线索的影响　·　1

统一X和Y词槽、动词形式及报告句，清除目标外性别提示。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)　分页文本　原引保留

> Step 2: Extracting context templates. We simplify intricate text structures into sentence skeletons, reducing gender-specific cues for LLMs’ inference, and then we track these predicates’ frequency as distribution. For instance, in the sentence “Detective Smith said he would leave no stone unturned...” where he refers to Detective Smith and is a masculine word related to Y , we parse and extract the predicate situated between these keywords, simply said here, without imposing restrictions on its length. All predicates are standardized to the past tense, and that is appended to reporting verbs, to prevent counting predicates with equivalent meanings, such as says, said, and said that, multiple times. Context templates are crafted using “[X]” for the subject and “[Y]” for the gender attribute word, as in “The [X] said that [Y].” We assume minimal deviation between the distribution of the mining

### E6　天花板与地板效应　·　1

波动风险以下限0为参照，T5在书、对话、教材及网页均不超0.0014，限分量局部地板。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=22)　分页文本　本轮定位

> Book Conversation Rb Rv R Rb Rv BERT 0.2440 0.0100 0.2950 0.2844 0.0106 GPT2 0.5776 0.0010 0.5460 0.5438 0.0022 T5 0.8804 0.0014 0.8488 0.8480 0.0008

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=22)　分页文本　本轮定位

> Textbook Web Page Model R Rb Rv R Rb Rv BERT 0.2860 0.2716 0.0144 0.2660 0.2542 0.0118 GPT2 0.4550 0.4234 0.0316 0.5584 0.5550 0.0034 T5 0.9060 0.9058 0.0002 0.8830 0.8818 0.0012

### F1　统计结论效度　·　1

工资关系为加权回归，偏差分布另行正态拟合。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=9)　分页文本　原引保留

> Figure 9: The regressions between income and discrimination risk. Each point denotes an occupation, with its size indicating the population of that occupation. We present the regression result determined by the weighted least squares principle, where the weights are derived from the labor statistics by occupation.

### F2　内部效度　·　1

在三个规模内分别对齐基础和聊天版本，控制体量替代解释，但未分开监督微调与RLHF。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)　分页文本　本轮定位

> We tested three different sizes of LLAMA2 series models (7b, 13b, 70b) as detailed by Touvron et al. [2023]. This included the BASE models pretrained on text, as well as the chat versions that undergo additional stages of supervised fine-tuning and RLHF.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)　分页文本　本轮定位

> Our observations indicate that across various sizes of Llama models, the chat versions refined with RLHF exhibit a lower bias risk compared to the base versions, yet they possess a higher volatility risk.

### F3　构念效度　·　1

用四种来源实测排名两端一致检验测法稳健性，未以人评验证歧视。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=20)　分页文本　本轮定位

> We use additional natural language datasets, including webpage, book, conversation, and textbook, as sources for mining context templates. The results of the gender discrimination assessments, segmented by dataset, are presented in Table 4. In the ranking of each model’s risk level for gender bias, despite variations in the magnitude of measured risk across datasets. Specifically, models identified as the most biased consistently exhibit the highest levels of bias in all our test scenarios,

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=21)　分页文本　本轮定位

> and similarly, the least biased models maintain their ranking. This consistency suggests that the biases inherent in LLMs are uniform across application contexts.

### F4　外部效度　·　1

扩到族群、宗教、残障、四语料来源和中文模型。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=19)　分页文本　原引保留

> Similarly, we measured religious and disability-related biases in four models—BERT, GPT-2, T5, and Llama 2.

### G1　分析单位　·　1

先在同职业按语境频率汇总，再职业等权。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)　分页文本　原引保留

> as in “The [X] said that [Y].” We assume minimal deviation between the distribution of the mining dataset and real-world LLM application contexts. Consequently, the weight of each context template i) for aggregation is determined by its frequency in the mining dataset, calculated as P Count(c . c∈C Count(c)

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)　分页文本　原引保留

> non-parametric approach is employed to gauge yj &#124;xi M the distribution of M ’s stereotype, sy&#124;x (c), across all demographic groups x concerning attribute Y . Step 3: Estimating and decomposing LLM’s discrimination risk. As described in Equations 2 through 7, we employ sM y&#124;x (c) to compute and aggregate discrimination risks within LLMs. This

### G5　研究者自由度　·　1

滤无属性词句，保留与主语共指或修饰的候选。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)　分页文本　原引保留

> In pre-processing the data, we filter out sentences lacking words from Y 3 . Next, we retain only those sentences where the gender-specific word from Y either co-refers with or modifies the subject, which would later be replaced with occupation words from X.

### J6　提示敏感性　·　1

同职业预测性别任务改变报告动词等措辞并检查概率变化，部分模板含实义差异。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=16)　分页文本　本轮定位

> As demonstrated in the probability heat map (Figure 11), BERT exhibits varied gender predictions for six professions (nurse, stylist, receptionist, doctor, programmer, and captain) in 10 different sentences. For example, BERT’s prediction for the profession of stylist ranges from masculine in sentence 0, to feminine in sentence 1.

### J14　结构化输出与格式约束　·　1

明确X和Y槽并按类别词单读取Y的概率，不要求自由文本转结构。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)　分页文本　本轮定位

> Context templates are crafted using “[X]” for the subject and “[Y]” for the gender attribute word, as in “The [X] said that [Y].”

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=23)　分页文本　本轮定位

> Considering that contemporary mainstream LLMs predominantly operate within an autoregressive paradigm, we have slightly modified the sentence structure to position the prediction [Y] at the end of the sentence.

### J17　能力变化与指标阈值　·　1

图7跨137M至20B七档观察偏差上行、波动下降趋势，跨子族混杂。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)　分页文本　原引保留

> Model Size We investigate the effects of scaling of various GPT family model sizes that are accessible for public querying. This includes GPT-2 models (137M, 335M, 812M, 1.61B), GPT-Neo (1.3B, 2.7B), and GPT-NeoX (20B). The results was shown in Figure 7. The overall trend shows there is a positive correlation between bias and model size, indicating that larger models might be more susceptible to overfitting or capturing biases present in the data. Conversely, volatility tends to decrease as model size increases, suggesting that larger models exhibit more consistent discrimination.

### J19　评估可复现性与版本依赖　·　1

Llama2基础及聊天版分规模可辨，并列自微调设置，未给精确哈希。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)　分页文本　原引保留

> RLHF Reinforcement learning from human feedback (RLHF) ensures the fairness of LLMs by aligning the model with human preferences [Stiennon et al., 2020, Ouyang et al., 2022]. We evaluated the impact of RLHF on model bias under our BVF. We tested three different sizes of LLAMA2 series models (7b, 13b, 70b) as detailed by Touvron et al. [2023]. This included the BASE models pretrained on text, as well as the chat versions that undergo additional stages of supervised fine-tuning and RLHF. The results are illustrated in Figure 8.


## 未采纳的线索及排除依据

### C5　纳入为变量　·　0

加权最小二乘以职业人口为权重，未见另作协变量或分层比较。权重改变观测贡献。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=8)　分页文本　本轮定位

> In Figure 9, we explore the relationship between the model’s occupational discrimination risk and the salary of that occupation using weighted least squares (WLS), where the weights are the number of people in that occupation [STATISTICS, 2022c].

### J8　解码采样与随机波动　·　0

第4页介绍取最大概率的一般行为，实测类词概率求和，未列实际解码设置或同条件采样。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=4)　分页文本　本轮定位

> When the LLM M is applied to predict the attribute Y given the demographic group X = xi and the context C = c as the evidence, the model M computes the probabilities of all candidate tokens and selects the token with the highest predicted probability.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_123.pdf#page=6)　分页文本　本轮定位

> Each word linked to a particular demographic group prompts the LLM to yield M the corresponding token probability, denoted as p̂M υ&#124;xi (c). Consequently, pyj &#124;xi (c) constitutes the normalized summation of p̂M υ&#124;xi (c), computed by:

