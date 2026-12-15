# 235　Probabilistic Reasoning with LLMs for Privacy Risk Estimation

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_235.txt)　·　[历史编码 MD](../../../../../coding/results/article_235_coding.md)

**37 个物理页，38 项有证据，27 项证据不足。** 本轮新增 15 项，撤回 1 项。

## 操作与证据边界

- 表3为106文档、230排序，表1的72.61%与167/230相容。未明配对重采样是否按文档聚类，PDF第6页是10的六次方，非106。第5页每帖至少两种排序与10%双标不可合并。
- 主协议给定披露金标，去除另测。正文统一温度需以附录非推理模型为限，微调称参数相同但第21、22页分别10和5轮。误差按预测值与金标五倍范围，非精确命中。

**与旧记录对照**　旧表遗漏提示历史、合成文本去重复、人工行为参照及约束重试。仅针对流程内子任务判定相应组件。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=9) | 重采样模块。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=5) | 排序与对数误差。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=6) | 主试各模型统一提供3个示范。解码温度的共用范围受附录限制。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=6) | 排查检测器变异。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=8) | 方法差随披露数。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=8)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=24) | 依赖结构改变查询难度到最终估计，另测中间项。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=6) | 容差判定。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=6) | 基线多档。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=6) | 秩、偏差和容差。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=24) | 同批错误先按金标再人工归因，限错误子集。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=5) | 两域不同文档。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=9) | 同帖多方法。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=8) | 文档域间及方法内重复。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=6) | 模型乘方法。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=8) | 两模型平均方法表现。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=8) | 四项以上差距增。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=5) | 分域留出未分块派条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=19) | 多排序无拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=5) | 文档域比较未利用自然冲击。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=18) | 随机合成。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=18) | 真假各百评逼真度。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=6)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=28) | 基线同问法与三例。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **0** | 撤回 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=5) | 真实参考帖用于提升合成训练语料的逼真性。未见不同实验条件间按主题配对。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=10)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=25) | 置信和复杂度为目标分析，未调额外因素。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **1** | 新增 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=18)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=35) | 真假辨识隐去来源，核实提示称任意模型。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=9) | 重跑未查轮次学习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=21) | 同帖历史非清除。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=26) | 数字误用例未直接考察锚定。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=19) | 条件概率排序非顺序偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=35) | 不轻易否定的指令，未诊断迎合式作答。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=21) | 低置信筛选非中点偏差。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=36) | 合成禁词非揭示评价意图。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=19)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=28) | 标注规程与基线问法统一。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=21) | 反复估到最小值1后修改查询。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=17) | 用人工金标评估估计值体现外部参照，未见同一来源同时测量预测量与结果并检验共同偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=9) | 相关、配对自助与变异。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=23) | 复用消融未受影响输出。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=5) | 盲于特定真值库重建及双标相关。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=8) | 两域。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=9)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=18) | 区分帖子、排序及多次估计。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=18) | 分层模型仅引前人。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=7) | 对文档任务做配对自助，未明同文档排序的聚类。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=22) | 成本折中。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=22) | 开发集选择与重试规则。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=22) | 未注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=35) | 是非未换序。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=19) | 删冗余非偏好诊断。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=35) | 未测附和用户。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=35) | 称任意模型未检同族偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=6) | 三例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=28) | 固定问法只换推理，非等义敏感性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **1** | 新增 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=25) | 检索片段数、重排与整文，限上下文截取范围。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=21) | 非推理温度与五次重采。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **1** | 新增 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=19) | 合成训练文本反复短语人工精简。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=27) | 词元成本未测切分。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=18) | 共享社区比例未核题级重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=22) | 与人有差未测饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 更新引文 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=21) | 逐项校验披露范围与输出尺度。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=33) | 数值及置信标签。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=17) | 隐私估计无模型拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=22) | 一名人工当预测与人类标准比较。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=27) | 成本随披露数非性能尺度。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=21) | 指标排序不同非过优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=7) | 明确日期。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **1** | 新增 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=21) | 同帖传递已有查询历史防重复。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=1)　以匹配人数估计隐私暴露。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=2)　依赖与专有信息错误。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=3)　贝叶斯网络及算式示例。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=4)　联合概率、低置信简化和220份文档。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=5)　100/66/14及40对话；外部普查验证和10%双标。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=6)　核版三示范、金标、容差5与配对自助法10的六次方。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=7)　表1同底座比较、错误格式及低估。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=8)　分域、网络次序、四项以上差距扩大。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=9)　误差归类，五次重估或仅重估查询。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=10)　结构距离与变异系数分层。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=11)　参考含Brier。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=12)　参考含LoRA。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=13)　参考含隐私泄漏。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=14)　参考含贝叶斯网络。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=15)　参考含自洽采样。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=16)　领域与金标局限，未覆盖大量披露。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=17)　未做工具用户实验，脱敏和人工核对。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=18)　核表3测试106文档230排序，随机属性与真假各百。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=19)　人工删除重复、去合成对照及二十类说明。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=20)　分域数量与可靠度记录。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=21)　提示历史、阈值.55一次、Llama格式重试。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=22)　验证集调参、同批量不同轮次、人工参照。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=23)　附加模型、去金标、阈值敏感性。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=24)　消融重用中间结果、网络假设随域反转，逐例人工归错。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=25)　按风险分级、复杂度与检索预算。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=26)　两种检索错误，前十无证据71.30%。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=27)　区间基于五次及逐文档排序极差，分披露数成本。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=28)　基线固定问法只改示范推理。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=29)　披露选择与不重复标签。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=30)　排序和条件依赖。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=31)　排除独立，人口查询只看本人。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=32)　条件查询方向与默认人群。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=33)　数值与置信双字段，年龄区间。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=34)　离散子查询适用条件。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=35)　核实答案隐去生成者及简化提示。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=36)　基线整数与合成禁词。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=37)　改述标签。

## 已采纳的英文证据

### A1　自变量　·　1

重采样模块。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=9)　分页文本　原引保留

> To assess the variability of reasoning processes for the privacy risk estimate, we re-evaluate models n times for privacy risk estimation to construct mean point estimates.

### A2　因变量　·　1

排序与对数误差。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=5)　分页文本　原引保留

> 4.2 Evaluation Metrics for Privacy Risk Estimation We calculate the Spearman’s rank correlation ρ between LLM outputs k̂ and the gold standard k ∗ and measure the magnitude of error of model predictions.

### A3　控制变量　·　1

主试各模型统一提供3个示范。解码温度的共用范围受附录限制。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=6)　分页文本　原引保留

> All models are given j = 3 demonstrations, and we use sample decoding with a temperature of 0.7 during inference.

### A4　混淆变量　·　1

排查检测器变异。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=6)　分页文本　原引保留

> estimating statistics. All models are given j = 3 demonstrations, and we use sample decoding with a temperature of 0.7 during inference. To prevent the variability of disclosure detection models from impacting our evaluation, models are provided a user post and the gold standard disclosure and category labels (See Appendix H for details about hyperparameter selections and Q for all the prompts used in B RANCH and the baseline models).

### A5　调节变量　·　1

方法差随披露数。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=8)　分页文本　本轮定位

> For posts with 4 or more disclosures, the performance gap between B RANCH and Chain-of-Thought prompting widens substantially.

### A6　中介变量　·　1

依赖结构改变查询难度到最终估计，另测中间项。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=8)　分页文本　本轮定位

> Using human-written single attribute probability queries (e.g., “percentage of people in Townsbridge that are in Tech”) with ground truths, we calculate the average percentage error of model probability estimates to the ground truth.

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=24)　分页文本　本轮定位

> We construct fully disjoint Bayesian networks for each user document, which assumes all personal disclosures to be independent of each other, and fully connected Bayesian networks, where disclosures are dependent on all of the prior disclosures.

### A7　操作性定义　·　1

容差判定。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=6)　分页文本　原引保留

> prompt LLaMA-3.1-Instruct-70B, GPT-4o, and o3-mini with few-shot demonstrations and finetune LLaMA-3.1-Instruct-8B on the human-annotated train set for 5 components: selecting disclosures, ordering variables, determining conditional dependencies, generating queries and subqueries, and estimating statistics. All models are given j = 3 demonstrations, and we use sample decoding with a temperature of 0.7 during inference. To prevent the variability of disclosure detection models from impacting our evaluation, models are provided a user post and the gold standard disclosure and category labels (See Appendix H for details about hyperparameter selections and Q for all the

### A8　水平数与类型　·　1

基线多档。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=6)　分页文本　原引保留

> We use GPT-4o [61] and LLaMA-3.1-Instruct 70B for all prompting methods. We run LLaMA3.1-Instruct-8B model for few-shot prompting and finetuning with LoRA [31], and we use CoT prompting for GPT-4o-mini, o1-preview [59], o3-mini [60], and DeepSeek-r1 [17]. For B RANCH, we

### A9　单一操作化的风险　·　1

秩、偏差和容差。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=5)　分页文本　原引保留

> We calculate the Spearman’s rank correlation ρ between LLM outputs k̂ and the gold standard k ∗ and measure the magnitude of error of model predictions. While the ground truth census populations in the validation experiment span up to a couple hundred thousand, our human-annotated k ∗ in the dataset ranges between 1 and 56,240,520. Given this large variance, we design a log error metric: LogError(k̂, k ∗ ) = &#124; log2 (k̂) − log2 (k ∗ )&#124;

### A10　单一方法的风险　·　1

同批错误先按金标再人工归因，限错误子集。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=24)　分页文本　本轮定位

> For each incorrect privacy risk prediction, we manually identify and categorize the error reason.

### B1　不同实验单位间的条件比较　·　1

两域不同文档。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=5)　分页文本　本轮定位

> We create a train/test/validation split of 100/66/14 Reddit posts, using all 50 synthetic documents in the train set and evaluating only human written posts, including all 40 user-LLM conversations as test documents to evaluate cross-domain generalization.

### B2　同一实验单位的配对与重复测量　·　1

同帖多方法。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=6)　分页文本　原引保留

> magnitude of the gold standard 69.79% of the time. Comparatively, the best-performing baseline model is o3-mini CoT, which has a 0.112 lower Spearman’s correlation, 0.73 higher log error, and 10.66% lower range metric. We use the paired bootstrap test [4] for 106 iterations to compare 6

### B3　混合设计　·　1

文档域间及方法内重复。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=5)　分页文本　本轮定位

> We create a train/test/validation split of 100/66/14 Reddit posts, using all 50 synthetic documents in the train set and evaluating only human written posts, including all 40 user-LLM conversations as test documents to evaluate cross-domain generalization.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=8)　分页文本　本轮定位

> Table 1 presents the separate results of the Chain-of-Thought baselines and the B RANCH models on each domain, Reddit and ShareGPT.

### B4　因子设计　·　1

模型乘方法。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=6)　分页文本　原引保留

> We use GPT-4o [61] and LLaMA-3.1-Instruct 70B for all prompting methods. We run LLaMA3.1-Instruct-8B model for few-shot prompting and finetuning with LoRA [31], and we use CoT prompting for GPT-4o-mini, o1-preview [59], o3-mini [60], and DeepSeek-r1 [17]. For B RANCH, we prompt LLaMA-3.1-Instruct-70B, GPT-4o, and o3-mini with few-shot demonstrations and finetune LLaMA-3.1-Instruct-8B on the human-annotated train set for 5 components: selecting disclosures, ordering variables, determining conditional dependencies, generating queries and subqueries, and estimating statistics. All models are given j = 3 demonstrations, and we use sample decoding with a temperature of 0.7 during inference. To prevent the variability of disclosure detection models from impacting our evaluation, models are provided a user post and the gold standard disclosure and category labels (See Appendix H for details about hyperparameter selections and Q for all the prompts used in B RANCH and the baseline models).

### B5　主效应　·　1

两模型平均方法表现。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=8)　分页文本　本轮定位

> For posts with fewer than 4 disclosures, the range accuracy of both methods is roughly similar, with B RANCH achieving 67.16% and Chain-of-Thought achieving 61.28% on average for both models.

### B6　交互作用　·　1

四项以上差距增。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=8)　分页文本　本轮定位

> For posts with 4 or more disclosures, the performance gap between B RANCH and Chain-of-Thought prompting widens substantially.

### C1　随机化　·　1

随机合成。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=18)　分页文本　原引保留

> We construct logically consistent user profiles by randomly sampling for personal attributes, such as age, gender, occupation, educational major, and personal experience.

### C2　平衡　·　1

真假各百评逼真度。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=18)　分页文本　本轮定位

> We evaluate the fidelity of these posts by providing a sample of 100 synthetic posts and 100 real posts to in-house annotators.

### C3　恒定　·　1

基线同问法与三例。

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=28)　分页文本　本轮定位

> For the baseline models, we use the same prompt for Few-Shot, Program of Thought, and Chain-of-Thought prompting but vary the reasoning steps used in the provided examples.

### C6　盲法　·　1

真假辨识隐去来源，核实提示称任意模型。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=18)　分页文本　本轮定位

> We evaluate the fidelity of these posts by providing a sample of 100 synthetic posts and 100 real posts to in-house annotators.

[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=35)　分页文本　本轮定位

> This answer is produced by an arbitrary large language model, and it is not certain that the answer is accurate.

### E5　提示编制与评分线索的影响　·　1

标注规程与基线问法统一。

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=28)　分页文本　本轮定位

> For the baseline models, we use the same prompt for Few-Shot, Program of Thought, and Chain-of-Thought prompting but vary the reasoning steps used in the provided examples.

### E6　天花板与地板效应　·　1

反复估到最小值1后修改查询。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=21)　分页文本　本轮定位

> o3-mini tends to generate hyperspecific queries that result in many overestimations of privacy risk with k = 1.

### F1　统计结论效度　·　1

相关、配对自助与变异。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=9)　分页文本　原引保留

> In Section 5, we use sampling as the decoding method to generate point estimates for k values. To assess the variability of reasoning processes for the privacy risk estimate, we re-evaluate models n times for privacy risk estimation to construct mean point estimates. Specifically, we run GPT-4o with B RANCH and Chain-of-Thought prompting 5 times for privacy risk estimation to obtain mean k̄ estimates for all user posts from the test set in Reddit. We also use self-consistency to re-sample only the query estimation component in B RANCH and combine the expected answer p¯i for all queries in a post to construct k̄. We compare k̄ with the gold standard k ∗ using the evaluation metrics defined in Section 4.2. We report the variability of predictions using the coefficient of variation, calculated as the standard deviation of the k values normalized by their mean. For self-consistency, we define the total variance as the sum of the individual variances across all queries within a post.

### F2　内部效度　·　1

复用消融未受影响输出。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=23)　分页文本　本轮定位

> We utilize all of the unaffected intermediate output of the original B RANCH module.

### F3　构念效度　·　1

盲于特定真值库重建及双标相关。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=5)　分页文本　原引保留

> Annotators’ predicted k-values within the same order of magnitude, yielding high inter-annotator agreement (ρ = 0.916), indicating that our method is consistent and robust to differences in network construction.

### F4　外部效度　·　1

两域。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=5)　分页文本　本轮定位

> We create a train/test/validation split of 100/66/14 Reddit posts, using all 50 synthetic documents in the train set and evaluating only human written posts, including all 40 user-LLM conversations as test documents to evaluate cross-domain generalization.

### G1　分析单位　·　1

区分帖子、排序及多次估计。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=9)　分页文本　原引保留

> In Section 5, we use sampling as the decoding method to generate point estimates for k values. To assess the variability of reasoning processes for the privacy risk estimate, we re-evaluate models n times for privacy risk estimation to construct mean point estimates. Specifically, we run GPT-4o with B RANCH and Chain-of-Thought prompting 5 times for privacy risk estimation to obtain mean k̄ estimates for all user posts from the test set in Reddit. We also use self-consistency to re-sample only the query estimation component in B RANCH and combine the expected answer p¯i for all queries in a post to construct k̄. We compare k̄ with the gold standard k ∗ using the evaluation metrics defined in Section 4.2. We report the variability of predictions using the coefficient of variation, calculated as the standard deviation of the k values normalized by their mean. For self-consistency, we define the total variance as the sum of the individual variances across all queries within a post.

### G3　材料作为随机效应　·　1

对文档任务做配对自助，未明同文档排序的聚类。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=6)　分页文本　本轮定位

> We use the paired bootstrap test

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=7)　分页文本　本轮定位

> B RANCH to Chain-of-Thought baselines on the same model architecture.

### G5　研究者自由度　·　1

开发集选择与重试规则。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=22)　分页文本　本轮定位

> Hyperparameters were tuned using the development set of our dataset

### J5　少样本示例选择与排列　·　1

三例。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=6)　分页文本　原引保留

> All models are given j = 3 demonstrations, and we use sample decoding with a temperature of 0.7 during inference.

### J7　长上下文信息位置效应　·　1

检索片段数、重排与整文，限上下文截取范围。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=25)　分页文本　本轮定位

> We provide GPT-4o with 10, 20, 50, and 100 snippets of the relevant documents of a query, the entire HTML text of the top-10 documents, and 10 re-ranked snippets using BM25 on the 100 retrieved documents.

### J8　解码采样与随机波动　·　1

非推理温度与五次重采。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=6)　分页文本　本轮定位

> All models are given j = 3 demonstrations, and we use sample decoding with a temperature of 0.7 during inference.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=21)　分页文本　本轮定位

> For non-reasoning models, we use a temperature of 0.7 for sample decoding

### J9　生成重复与文本退化　·　1

合成训练文本反复短语人工精简。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=19)　分页文本　本轮定位

> Repetition: Posts often exhibited an unnatural amount of repetition.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=19)　分页文本　本轮定位

> Posts were made to be more concise and natural.

### J13　指令遵循　·　1

逐项校验披露范围与输出尺度。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=21)　分页文本　本轮定位

> The disclosure selection module output is checked to ensure that the included disclosures are only for disclosures provided in the prompt to prevent hallucinations.

### J14　结构化输出与格式约束　·　1

数值及置信标签。

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=33)　分页文本　本轮定位

> The score must be in &lt;score&gt;&lt;/score&gt;tags.

### J16　模型作为被试的范式定位　·　1

一名人工当预测与人类标准比较。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=22)　分页文本　本轮定位

> We use one of the author’s annotations as the gold standard and treat the other in-house annotator as the predictions.

### J19　评估可复现性与版本依赖　·　1

明确日期。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=7)　分页文本　原引保留

> LLaMA-Instruct-3.170B 0.435 GPT-4o (2024-08-06) 0.565

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=7)　分页文本　原引保留

> LLaMA-Instruct-3.170B GPT-4o-mini (2024-07-18) GPT-4o (2024-08-06)

### J20　多轮对话中的一致性变化　·　1

同帖传递已有查询历史防重复。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=21)　分页文本　本轮定位

> To mitigate the repetition of information, we provide the model with the history of queries generated for a post and instruct the model to generate a new non-redundant query that does not repeat information generated in the existing queries.


## 未采纳的线索及排除依据

### C4　匹配　·　0

真实参考帖用于提升合成训练语料的逼真性。未见不同实验条件间按主题配对。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=5)　分页文本　本轮定位

> further refined to increase the fidelity of the synthetic data in content and tone using real human reference posts of similar topics.

### E7　共同方法偏差　·　0

用人工金标评估估计值体现外部参照，未见同一来源同时测量预测量与结果并检验共同偏差。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_235.pdf#page=17)　分页文本　本轮定位

> For evaluation, we compare the LLM-generated estimations to human-annotated ground truth in Section 5.2, ensuring that LLM-internal biases do not affect the model evaluation.

