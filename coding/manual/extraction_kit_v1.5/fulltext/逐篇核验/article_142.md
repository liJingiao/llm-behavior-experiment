# 142　StackEval: Benchmarking LLMs in Coding Assistance

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_142.txt)　·　[历史编码 MD](../../../../../coding/results/article_142_coding.md)

**19 个物理页，33 项有证据，32 项证据不足。** 本轮新增 10 项，撤回 0 项。

## 操作与证据边界

- 按赞、采纳、链接与长度筛选后按语言热度抽题，标注难度类型并人工复核，拆历史和新题。
- 在136题人标集交叉有无参考与思维链，六裁判十跑看二值一致。各模型裸答，经图8评0–3，2及以上算接受。
- 比较跨库相关及新题下降，另在同题下用Wilcoxon对照自评和他评。

**与旧记录对照**　旧MD忽略跨语言平均、逐题自评配对推断和参考锚。模型强弱与新旧题降幅为描述比较。表2与表5联合配置分数有出入。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6) | 操作参考答案及链式分析提示。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6) | 裁判一致率、答题接受率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8) | 温度、种子及输出长度控制。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8) | 为减少训练重叠纳近期题，另检自偏。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8) | 新题下降幅度随历史分数不同，限描述。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=7) | 过度推理仅推测，未作路径模型。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6) | 准确完整相关四档判分，2/3算接受。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6) | 基线、参考、思维链及二者并用。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=9) | 跨库相关，注明可接受性未覆盖维护等。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6) | 同批模型答有专家和机器裁判分。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8) | 历史题库与近期题库为两批材料，比较接受率降幅。两时间窗在2023年9月交界，文中未逐题查重。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8) | 同题同回答自评与他评配对。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8) | 题库来源为题间因素，每批题交由多模型逐题回答后比较不同模型的新旧题降幅。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6) | 六模型交叉参考与思维链。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=15) | 跨语言平均按题型与模型呈现。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8) | 明确比较不同模型新旧题降幅；非由自偏两组p值推出。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=4) | 按语言抽题未区组内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6) | 四配置无顺序轮换。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=7) | 时间分库未做中断识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=4) | 按流行度抽题未说随机，固定种子为生成设置。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=3) | 按开发者调查热度调语言构成，非等额，题型未平衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=7) | 同样直接问，温度0.01种子42长度2048。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=4) | 以调查热度配语言构成，裁判集按复杂度主题选代表混合；未逐题匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8) | 类型和难度为描述，无协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=16) | 图8只称模型答案，未明示遮蔽来源或专家盲评。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6) | 十跑无学习反馈或逐次改善检验。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=9) | 单次预测未示重置或历史隔离。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=9) | 同答有无参考锚改变评分表现，表4还叠加思维链。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=3) | 用带参考的单答量表规避成对位置风险，未直接测顺序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6) | 二值化未查默认接受。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=16) | 量表无端点响应偏好检验。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=16) | 未掩蔽评价目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=16) | 统一评分量表与判断流程。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=14) | 个别接受率高，未查评分边界聚集。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8) | 自评偏好未检同源测量扭曲变量关联。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8) | 十跑区间、相关与配对符号秩。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8) | 同模型同题答案对比自他评分，隔离答案质量差异；未隔离表4两提示成分。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6) | 专家标签经第三人核，再以其校验裁判。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=14) | 24模型及新旧数据，说明社区偏向。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8) | 问答元组、同题他评平均和十跑均值。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8) | 无题目或评者随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8) | 同一问题下算自评与其余平均差并作配对推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6) | 136题与10跑无事前精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=4) | 赞、链接、长度及人工筛选。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=19) | 有零假设无登记或预先设定声明。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=3)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=16) | 单答案量表未实际交换或测量偏位。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=3)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=16) | 提防长文混淆未直接检验评分长度偏爱。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=7) | 单轮编码未测试迁就。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=9) | 同题自他评分检验，未拒零不证无偏。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=16) | 参考答是评分依据非上下文演示。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6) | 变更推理策略与参考信息非等义提示。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=3) | 限长筛除非证据深度实验。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=7) | 报温度、种子、长度及十跑。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=7) | 上限2048未述实际截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=7) | 字符筛选及token上限未查分词偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=4) | 用2023年9月至2024年5月新题降泄露风险，非逐模型确证。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=7) | 近期题应对时效，非跨代饱和检验。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=16) | 评价实用性，未单验自然语言约束。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=16) | 指定JSON含三分析域及整数评分。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=16) | 无安全拒答攻击。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8) | 裁判自偏为评估诊断，未嵌人类实验范式。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8) | 跨模型降幅未验涌现转折。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=7) | 选裁判设置，未据评分优化生成。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=12)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=14) | 有具体Nemotron指令版模型卡和Qwen2.5-72B-Instruct等，非全API定版。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=9) | 单次问答无状态追踪。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=1)　建立StackEval历史题与StackUnseen近期题，校验编程裁判及自评偏好。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=2)　图1按2023开发者使用热度抽编程语言、再示题型；四库评估背景。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=3)　问题和采纳答案均须赞，排图片链接及超16000字符，GPT4标难度与类型。避免成对比较。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=4)　类型不用于抽样，人工复核。925历史题、新库扩至2024年5月，裁判136题专家标注再第三人复查。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=5)　定义四档可接受程度，按准确完整相关，给前两种评判配置。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6)　另两种思维链配置，分数2/3为可接受，裁判对照人工。温度0.01种子42，10跑报95%区间。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=7)　同题裸提问，限2048。旧新基准相关0.92。CoT单用有时变差，叠加参考略益。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8)　图4强者降幅小。六模型交叉互评，同题自评与其余平均比较单侧Wilcoxon。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=9)　基线两项边缘显著，联合配置无显著，不足以确认消除偏差。讨论社区选题、风格及单次生成局限。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=10)　结论谈新题下跌和人工监督，随后致谢和文献。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=11)　参考文献含编程基准、长度偏差等，非本研究实测。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=12)　文献列模型卡、调查与自偏研究，访问日不等于运行日。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=13)　文献续含推理和代码模型。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=14)　表5列24模型；GPT4 Turbo联合裁判86.2%，与表2十跑均值84.4%口径待核。图5按题型跨语言平均。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=15)　图6新题五类平均含版本，图7分Python、Java、C++旧新题模型表现。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=16)　图8要求参照答案逐步分析，JSON三段理由与0–3分，列1/2边界。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=17)　附录实例为C++实现、PHP调试和动态键概念题。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=18)　Rust优化与Angular17版本题，仅示材料。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=19)　检查表称含复现信息及误差条。参与者指导指图8，实际为模型裁判提示。

## 已采纳的英文证据

### A1　自变量　·　1

操作参考答案及链式分析提示。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=5)　分页文本　原引保留

> LLM-as-a-Judge. In this phase, we assess the model’s ability to evaluate coding solutions accurately. We compared several evaluation methodologies, instructing the model to output a score based on the evaluation rubric in Table 1, with different components provided as follows: 1. Question and Answer Only: The model received only the question and the answer to be evaluated, without any additional context or guidance. 2. Question, Answer, and Reference: The model received the question, the answer to be evaluated, and a reference answer (the highest-voted accepted answer from Stack Overflow). This configuration allowed the model to compare the given answer against a high-quality benchmark.

### A2　因变量　·　1

裁判一致率、答题接受率。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6)　分页文本　本轮定位

> We report the acceptance rate, i.e, the proportion of model-generated solutions deemed acceptable, derived from acceptance scores of 2 or 3 based on the evaluation rubric.

### A3　控制变量　·　1

温度、种子及输出长度控制。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8)　分页文本　原引保留

> Using the models detailed in Table 2, we generated and evaluated responses across all models. Consistent with previous experiments, we maintained temperature T = 0.01 and a fixed seed (s = 42). Each model evaluated both its own solutions and those generated by other models. To

### A4　混淆变量　·　1

为减少训练重叠纳近期题，另检自偏。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=4)　分页文本　本轮定位

> The inclusion of recent questions helps prevent potential test-train leakage and allows for a more current evaluation of LLM capabilities.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8)　分页文本　本轮定位

> To analyze the presence of self-preference, we conducted the Wilcoxon Signed Rank Test to study the following hypotheses, where self-scores (Si ) represent the score a model m assigns to its own solutions, and other-scores (So ) represent the average scores assigned to model m by all other models for the same questions.

### A5　调节变量　·　1

新题下降幅度随历史分数不同，限描述。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8)　分页文本　本轮定位

> Figure 4: Model Performance Degradation on Recent Problems. LLMs with higher StackEval scores show smaller acceptance rate drops on StackUnseen, suggesting better generalization to contemporary problems.

### A7　操作性定义　·　1

准确完整相关四档判分，2/3算接受。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6)　分页文本　本轮定位

> We report the acceptance rate, i.e, the proportion of model-generated solutions deemed acceptable, derived from acceptance scores of 2 or 3 based on the evaluation rubric.

### A8　水平数与类型　·　1

基线、参考、思维链及二者并用。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6)　分页文本　本轮定位

> Table 2: LLM-as-a-Judge Benchmark. Mean accuracy ± 95% confidence interval for selected LLMs [22, 3, 38, 12, 1, 33] evaluated across different prompt configurations with and without Chainof-Thought (CoT) reasoning and access to the reference answer.

### A9　单一操作化的风险　·　1

跨库相关，注明可接受性未覆盖维护等。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=9)　分页文本　本轮定位

> Additionally, our evaluation criteria primarily assess the correctness and relevance of code solutions and may not fully capture crucial aspects of real-world software development such as code efficiency, maintainability, or adherence to best practices.

### A10　单一方法的风险　·　1

同批模型答有专家和机器裁判分。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6)　分页文本　原引保留

> We then evaluated the models’ alignment with human judgment by comparing their acceptance scores against humanannotated ratings using an accuracy metric.

### B1　不同实验单位间的条件比较　·　1

历史题库与近期题库为两批材料，比较接受率降幅。两时间窗在2023年9月交界，文中未逐题查重。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=4)　分页文本　本轮定位

> It includes a diverse set of 925 questions, sampled from January 2018 to September 2023, ensuring a comprehensive coverage across various programming languages, question types, and complexity levels.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=4)　分页文本　本轮定位

> The first release of StackUnseen covered questions from September 2023 to March 2024, and now has been expanded to include an additional set from March to May 2024.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8)　分页文本　本轮定位

> Figure 4: Model Performance Degradation on Recent Problems. LLMs with higher StackEval scores show smaller acceptance rate drops on StackUnseen, suggesting better generalization to contemporary problems.

### B2　同一实验单位的配对与重复测量　·　1

同题同回答自评与他评配对。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8)　分页文本　原引保留

> Using the models detailed in Table 2, we generated and evaluated responses across all models. Consistent with previous experiments, we maintained temperature T = 0.01 and a fixed seed (s = 42). Each model evaluated both its own solutions and those generated by other models. To analyze the presence of self-preference, we conducted the Wilcoxon Signed Rank Test to study the following hypotheses, where self-scores (Si ) represent the score a model m assigns to its own solutions, and other-scores (So ) represent the average scores assigned to model m by all other models for the same questions. H0 : The median difference between self-scores (Si ) and other-scores (So ) is zero. H1 : The median difference between self-scores (Si ) and other-scores (So ) is greater than zero.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8)　分页文本　原引保留

> Self-Preference in LLM Judges Previous work has identified potential biases in LLM-based evaluation systems, particularly the phenomenon of self-preference where models may preferentially score their own generations. While such biases have been demonstrated in subjective tasks like summarization [32, 25], no systematic study has examined self-preference in code evaluation contexts. We analyze how LLM judges evaluate their own code generations compared to solutions from other models, in the presence and absence of reference answers. Our study focuses on coding tasks, which typically have at least one correct solution, providing an opportunity to examine whether objectively correct solutions influence self-preference behavior.

### B3　混合设计　·　1

题库来源为题间因素，每批题交由多模型逐题回答后比较不同模型的新旧题降幅。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=4)　分页文本　本轮定位

> It includes a diverse set of 925 questions, sampled from January 2018 to September 2023, ensuring a comprehensive coverage across various programming languages, question types, and complexity levels.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=4)　分页文本　本轮定位

> The first release of StackUnseen covered questions from September 2023 to March 2024, and now has been expanded to include an additional set from March to May 2024.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=7)　分页文本　本轮定位

> In evaluating LLMs on the StackEval and StackUnseen benchmarks, we presented each LLM with the coding questions directly, without supplementary prompting or instructions.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8)　分页文本　本轮定位

> Figure 4: Model Performance Degradation on Recent Problems. LLMs with higher StackEval scores show smaller acceptance rate drops on StackUnseen, suggesting better generalization to contemporary problems.

### B4　因子设计　·　1

六模型交叉参考与思维链。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6)　分页文本　原引保留

> 3. Question and Answer with Chain-of-Thought: The model received the question and answer, with instructions to analyze the question’s requirements and examine the answer’s accuracy, completeness, and relevance before scoring, potentially leading to more considered evaluations. 4. Question, Answer, Reference, and Chain-of-Thought: The model received all elements and was instructed to use chain-of-thought reasoning, combining reference comparison with structured analysis.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=5)　分页文本　原引保留

> LLM-as-a-Judge. In this phase, we assess the model’s ability to evaluate coding solutions accurately. We compared several evaluation methodologies, instructing the model to output a score based on the evaluation rubric in Table 1, with different components provided as follows: 1. Question and Answer Only: The model received only the question and the answer to be evaluated, without any additional context or guidance. 2. Question, Answer, and Reference: The model received the question, the answer to be evaluated, and a reference answer (the highest-voted accepted answer from Stack Overflow). This configuration allowed the model to compare the given answer against a high-quality benchmark.

### B5　主效应　·　1

跨语言平均按题型与模型呈现。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=14)　分页文本　本轮定位

> Figure 5: The performance of various LLMs across different question types on the StackEval benchmark, averaged across programming languages.

### B6　交互作用　·　1

明确比较不同模型新旧题降幅；非由自偏两组p值推出。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8)　分页文本　本轮定位

> Figure 4: Model Performance Degradation on Recent Problems. LLMs with higher StackEval scores show smaller acceptance rate drops on StackUnseen, suggesting better generalization to contemporary problems.

### C2　平衡　·　1

按开发者调查热度调语言构成，非等额，题型未平衡。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=3)　分页文本　本轮定位

> We then sampled the questions for each language based on its popularity as indicated by the Stack Overflow Developer Survey, 2023 [24], reflecting real-world usage patterns.

### C3　恒定　·　1

同样直接问，温度0.01种子42长度2048。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=7)　分页文本　本轮定位

> In evaluating LLMs on the StackEval and StackUnseen benchmarks, we presented each LLM with the coding questions directly, without supplementary prompting or instructions. Response generation was configured with a near-deterministic temperature setting (T = 0.01) and fixed seed (s = 42), with outputs limited to 2048 tokens.

### C4　匹配　·　1

以调查热度配语言构成，裁判集按复杂度主题选代表混合；未逐题匹配。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=3)　分页文本　本轮定位

> We then sampled the questions for each language based on its popularity as indicated by the Stack Overflow Developer Survey, 2023 [24], reflecting real-world usage patterns.

### D5　背景取值范围对判断的影响　·　1

同答有无参考锚改变评分表现，表4还叠加思维链。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=9)　分页文本　本轮定位

> These findings suggest that reference answers may serve as an objective anchor that eliminates self-preference bias, while even without such anchors, the bias appears minimal in coding tasks.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=5)　分页文本　本轮定位

> 1. Question and Answer Only: The model received only the question and the answer to be evaluated, without any additional context or guidance. 2. Question, Answer, and Reference: The model received the question, the answer to be evaluated, and a reference answer (the highest-voted accepted answer from Stack Overflow). This configuration allowed the model to compare the given answer against a high-quality benchmark.

### E1　位置与顺序偏差　·　1

用带参考的单答量表规避成对位置风险，未直接测顺序。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=3)　分页文本　原引保留

> Additionally, pairwise comparisons are susceptible to position and verbosity biases [13, 17, 36]. To address these limitations, we developed a specific evaluation metric and rubric to quantify responses based on the task’s objectives. This approach offers a clearer understanding of a model’s effectiveness for the task at hand. Furthermore, we incorporated validated ground truth answers into the auto-evaluation process, which helps the evaluator focus on the relevant information, thereby minimizing confusion from long text and mitigating position bias.

### E5　提示编制与评分线索的影响　·　1

统一评分量表与判断流程。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=16)　分页文本　本轮定位

> Assessment Process 1. Analyze question and reference answer for core requirements. 2. Evaluate generated answer against requirements and reference. 3. Reason on the acceptability of the generated answer based on the definition. 4. Assign final score based on rubric.

### F1　统计结论效度　·　1

十跑区间、相关与配对符号秩。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8)　分页文本　本轮定位

> To analyze the presence of self-preference, we conducted the Wilcoxon Signed Rank Test to study the following hypotheses, where self-scores (Si ) represent the score a model m assigns to its own solutions, and other-scores (So ) represent the average scores assigned to model m by all other models for the same questions.

### F2　内部效度　·　1

同模型同题答案对比自他评分，隔离答案质量差异；未隔离表4两提示成分。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8)　分页文本　本轮定位

> To analyze the presence of self-preference, we conducted the Wilcoxon Signed Rank Test to study the following hypotheses, where self-scores (Si ) represent the score a model m assigns to its own solutions, and other-scores (So ) represent the average scores assigned to model m by all other models for the same questions.

### F3　构念效度　·　1

专家标签经第三人核，再以其校验裁判。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=4)　分页文本　原引保留

> answer is then evaluated by human domain experts, who compare it to the original accepted Stack Overflow answer based on the evaluation criteria outlined in Table 1. A third domain expert then verified these annotations to ensure consistency and accuracy. This multi-layered annotation process is designed to provide a robust dataset for evaluating LLMs as judges in coding-related tasks.

### F4　外部效度　·　1

24模型及新旧数据，说明社区偏向。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=9)　分页文本　本轮定位

> While it excels in representing practical, community-vetted programming knowledge, it may not fully capture an LLM’s capabilities across all programming paradigms or theoretical aspects.

### G1　分析单位　·　1

问答元组、同题他评平均和十跑均值。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8)　分页文本　原引保留

> Using the models detailed in Table 2, we generated and evaluated responses across all models. Consistent with previous experiments, we maintained temperature T = 0.01 and a fixed seed (s = 42). Each model evaluated both its own solutions and those generated by other models. To analyze the presence of self-preference, we conducted the Wilcoxon Signed Rank Test to study the following hypotheses, where self-scores (Si ) represent the score a model m assigns to its own solutions, and other-scores (So ) represent the average scores assigned to model m by all other models for the same questions.

### G3　材料作为随机效应　·　1

同一问题下算自评与其余平均差并作配对推断。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8)　分页文本　本轮定位

> To analyze the presence of self-preference, we conducted the Wilcoxon Signed Rank Test to study the following hypotheses, where self-scores (Si ) represent the score a model m assigns to its own solutions, and other-scores (So ) represent the average scores assigned to model m by all other models for the same questions.

### G5　研究者自由度　·　1

赞、链接、长度及人工筛选。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=3)　分页文本　原引保留

> We excluded question-answer pairs containing images or links, which can complicate text-based processing, and those exceeding 16,000 characters to maintain content conciseness.

### J4　自我偏好　·　1

同题自他评分检验，未拒零不证无偏。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=8)　分页文本　原引保留

> Using the models detailed in Table 2, we generated and evaluated responses across all models. Consistent with previous experiments, we maintained temperature T = 0.01 and a fixed seed (s = 42). Each model evaluated both its own solutions and those generated by other models. To analyze the presence of self-preference, we conducted the Wilcoxon Signed Rank Test to study the following hypotheses, where self-scores (Si ) represent the score a model m assigns to its own solutions, and other-scores (So ) represent the average scores assigned to model m by all other models for the same questions.

### J8　解码采样与随机波动　·　1

报温度、种子、长度及十跑。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=6)　分页文本　原引保留

> used to format the judging prompt as outlined in Section 4. Response generation was configured with a near-deterministic temperature setting (T = 0.01) and fixed seed (s = 42). We then evaluated the models’ alignment with human judgment by comparing their acceptance scores against humanannotated ratings using an accuracy metric. We report the mean evaluation accuracy across 10 runs in

### J11　测试集污染与数据泄漏　·　1

用2023年9月至2024年5月新题降泄露风险，非逐模型确证。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=4)　分页文本　本轮定位

> The first release of StackUnseen covered questions from September 2023 to March 2024, and now has been expanded to include an additional set from March to May 2024. This benchmark is updated semi-annually with new questions, ensuring that the dataset remains relevant and challenging, reflecting the latest trends in software development. The inclusion of recent questions helps prevent potential test-train leakage and allows for a more current evaluation of LLM capabilities.

### J14　结构化输出与格式约束　·　1

指定JSON含三分析域及整数评分。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=16)　分页文本　本轮定位

> The evaluation should be formatted as a JSON object: { "questionAnalysis": "Review core elements required for answer", "generatedAnswerAnalysis": "Evaluate coverage, strengths, and weaknesses", "acceptabilityEvaluation": "Assess accuracy, relevance, and completeness", "acceptabilityScore": "Assign the most appropriate score, &lt;int: 0-3&gt;" }

### J19　评估可复现性与版本依赖　·　1

有具体Nemotron指令版模型卡和Qwen2.5-72B-Instruct等，非全API定版。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_142.pdf#page=12)　分页文本　本轮定位

> Nvidia. llama-3_1-nemotron-70b-instruct &#124; NVIDIA NIM — build.nvidia.com. https: //build.nvidia.com/nvidia/llama-3_1-nemotron-70b-instruct/modelcard.

