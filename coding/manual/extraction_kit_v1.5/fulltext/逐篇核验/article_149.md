# 149　Self-contradictory Hallucinations of LLMs: Evaluation, Detection and Mitigation

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_149.txt)　·　[历史编码 MD](../../../../../coding/results/article_149_coding.md)

**30 个物理页，31 项有证据，34 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 从维基条目随机取材，人工双标四种模型生成的同实体描述句对，自相矛盾按同上下文冲突定义。
- 比较生成器和分析器组合、五种温度、触发和检测提示，追踪三次回写与删句后的矛盾和文本质量。
- 以不人工标注的百实体集及随机PopQA普通和检索增强生成扩展。

**与旧记录对照**　旧MD把B类限于人类实验而忽略生成描述来源和分析器交叉，遗漏检索降幅差、数目匹配及三轮状态。仅将回写修订视作跨轮文本状态，单独先解释再二选不计对话一致性。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=15) | 变温度和检测策略。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7) | 检测精度召回F1等。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=17) | 分阶段固定温度，部分基线保持例子相同。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=17) | 隔开生成与检测温度并控制替代句数这一机会差异。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=9) | 检索后预测矛盾下降幅度随模型变。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=16) | 未把推理偏差作为提示通向错误的中介检验。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7) | 至少一个冲突的句占比及信息保留比有定义。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=15) | 四模型与五档温度。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=15) | 明示只处理同一位置，另测两任务。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=9) | 自动判定与人工核对，问答限预测阳性。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=16)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=20) | 按生成描述计，各生成器各自产生不同文本；同实体嵌套。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=8) | 同实体多生成器，同批ChatGPT输出换分析器。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=16)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=20) | 表11以生成文本为单位，生成器在文本间，分析器在文本内；非独立实体组。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=16)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=20) | 两个GPT分别充当生成与分析的四组合。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=20) | 表列各格或固定另一方，未给跨另一因素边际汇总。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=9)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=16) | 分别明确检索降约三成和近一半，描述性交互。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=14) | 按来源抽实体，未在区组内分配条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=17) | 固定三例未用拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=8) | 发布月份对比未识别时间断点。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=14) | PopQA及多个实体来源随机抽取。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=17) | 每格三描述并匹配替代句数。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=15) | 固定分析器温度再改变生成温度。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=17) | 仅平衡样本数和生成数，未按材料属性逐组匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=16) | 热度关联未作校正变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=14) | 独立双标未交代屏蔽模型身份。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=15)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=20) | 原文本逐轮修改测消除率。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=15) | 迭代保留修订，未查跨条件残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=28) | 多条证据用于事实判断，未对比评分参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=27)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=30) | 语句先后固定，未操纵检验。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=30) | 有Yes/No任务无默认肯定检测。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=28) | 0到10未分析中点或极端风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=6) | 隐去三元组宾语为生成替代事实，非隐藏评测意图。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=14) | 统一人工检索、协商及裁决规则。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=19) | 单个改写条件近零不足端点集中，信息保留可超100%。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=16) | 同模型与异模型F1比较未估测量来源导致关联偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=16) | 报分类点值和相对降幅，方差小和负相关未给统计值或检验，κ仅标注信度。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=17) | 控制示例、分离温度及比较直接删除和迭代修订。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7) | 双标κ及对照人工标签。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=9)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=16) | 多模型、百实体集及问答迁移。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7) | 句对、句及文本层聚合明确。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=8) | 未建实体或描述随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=16)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=18) | 抽取实体及展示热度分布，无跨材料推断程序。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=6) | 三描述提升稳定性未据精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=15) | 拒答或无关实体排除，三轮后删残余。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=10) | 开源可复现声明无事前注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=27) | 候判两句未换位。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=8)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=26) | 比解释简短程度未检验评分偏好长度。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=27) | 要求除矛盾无迎合观点干预。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=16)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=20) | 同异模型F1差未区分是否偏袒自己。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=17)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=26) | 三实体作示例并给名称。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=15)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=30) | 改变推理要求、重述与续写任务，未测等义模板。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=9) | 前缀和检索片段未移动长文证据。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=17) | 五档温度及多路径采样。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7) | 为避免重复，开源两模型把温度设为1，限解码干预。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=8) | API词元成本未涉分词边界。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=14) | 公共题库未检查预训练重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=8) | 无代际饱和比较。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=27) | 明令去冲突保信息，分别实测移除率和保留率，未评格式合规。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=6)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=28) | 二值结论和数值槽。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=14) | 筛去普通拒答，非安全测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7) | 人作标签，无人类行为范式映射。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=8) | 不同规模模型与版本混合，无规模曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=20) | 报直接删除损失，未优化代理奖励检验投机。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=6) | GPT快照及Vicuna版本明确。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=4)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=20) | 回写最近修订为下一轮输入逐轮测一致性，限文本状态，不是完整聊天历史。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=1)　四种模型同上下文生成句子相互矛盾，提出触发、检测、迭代缓解。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=2)　示范去除年份、居住地冲突，另测普通与检索增强问答。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=3)　限定同模型同主体逻辑矛盾，指出两句可能都错，核验范围有限。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=4)　gLM续写，aLM检测并仅修冲突，将结果写回，三轮后删余句。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=5)　算法与示例，基于实体、前缀和CompactIE关系三元组构造上下文。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=6)　隐去宾语补句，解释后二选，四模型快照乘30实体乘三描述。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7)　双标及κ，句比例、F1、保留率、困惑度，按阶段和模型定温度防重复。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=8)　轮换生成器和分析器，报告词元调用开销。信息比率可高于100%。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=9)　PopQA随机1500题，同题检索与普通生成，手核预测为矛盾者，模型降幅不同。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=10)　公开材料声明，仅称可行时固定种子；文献。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=11)　文献，含退化、模型评价和知识检索。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=12)　文献，含SelfCheckGPT及检索增强。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=13)　文献，含思维链、Wikipedia来源和BERTScore。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=14)　抽人物及其他条目，查热度，排除拒答或无关者；三人双标、协商、第一标注者裁决。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=15)　五档温度分开变动；重述、续写、问答替代，直接、分步、多路径判定与逐轮修订消融。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=16)　GPT家族四种组合，第二测试集不人工核查，报告热度和预测比例反向关联但无系数。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=17)　三例名称，匹配两种基线生成量，多路径五解释温度1，对照一解释温度0。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=18)　图4至6主集实体热度及矛盾数，两个设置比较AUC-PR。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=19)　表6至8温度条件及触发消融，改写触发仅0.2%。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=20)　表9至11检测、三轮缓解、直接删除及生成器和分析器交叉表现。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=21)　图7第二测试集前50实体搜索量和预测句数。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=22)　图8第二测试集后50，仍仅ChatGPT预测。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=23)　四模型句对的日期、地点等冲突与保留非冲突内容的改写。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=24)　两个整篇前后对照，包含同义改写而矛盾仍在的例子。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=25)　Vicuna描述修订，给网上难验的立场句删除例。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=26)　Vicuna对两处出生地给出错误解释，另列三示例补句模板。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=27)　先解释再Yes/No，改句要求删除冲突且保留有效信息。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=28)　二十替代陈述和Score槽，另十八句未印。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=29)　续写、重述和问答的具体提示，问答示例有免责声明仍给出答案。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=30)　直接、逐步及五路径解释和判定，未给额外文字的格式合格率。

## 已采纳的英文证据

### A1　自变量　·　1

变温度和检测策略。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=15)　分页文本　原引保留

> Ablation Study on Detection For aLM.detect, we compare our prompting strategy in Figure 2 with various baselines in Table 9.

### A2　因变量　·　1

检测精度召回F1等。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7)　分页文本　原引保留

> Then, we calculate and report standard classification precision (P), recall (R), and F1 score.

### A3　控制变量　·　1

分阶段固定温度，部分基线保持例子相同。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7)　分页文本　原引保留

> We fix the temperature for the experiments in this section to investigate the effect of other variables.

### A4　混淆变量　·　1

隔开生成与检测温度并控制替代句数这一机会差异。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=17)　分页文本　本轮定位

> For “Continue” (Figure 17) and “Q&A” (Figure 19), we generate two alternative sentences to match the number of sentence pairs produced by our method.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=15)　分页文本　本轮定位

> We first fix the temperature of aLM to the default value 0 and vary the temperature of gLM in generating the initial text.

### A5　调节变量　·　1

检索后预测矛盾下降幅度随模型变。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=9)　分页文本　本轮定位

> Even though self-contradictions decrease in the retrieval augmented setting by around 30% in ChatGPT and almost 50% in Llama2-70B-Chat, a significant amount of self-contradictions (12.7% to 38.0%) is detected in all settings with high precision (74.2% to 83.8%).

### A7　操作性定义　·　1

至少一个冲突的句占比及信息保留比有定义。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7)　分页文本　原引保留

> self-contradictions: the ratio of sentences for which at least one self-contradiction is triggered. Then, we evaluate how self-contradiction complements retrieval-based methods (Shuster et al., 2021; Peng et al., 2023; Dinan et al., 2019; Min et al., 2023). To this end, we manually check if the contradictory information can be verified using Wikipedia or text obtained through web search. Our protocol for ensuring high-quality manual verification can be found in Appendix A. • Detection: We run aLM.detect on the result obtained in the previous step. Then, we calculate and report standard classification precision (P), recall (R), and F1 score. • Mitigation: We run Algorithm 3 on the gLM-generated text to obtain a revised version. To evaluate this step, we compare the original and the revised texts on the ratio of removed selfcontradictions, informativeness, and fluency. When a sentence does not induce contradiction, we consider it as informative. The informativeness of a revised text is determined by comparing the number of informative sentences in the original text with the revised text and calculating the ratio.

### A8　水平数与类型　·　1

四模型与五档温度。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=6)　分页文本　原引保留

> Models We experiment with four popular instruction-tuned LMs: GPT-4 (gpt-4-0314) (OpenAI, 2023b), ChatGPT (gpt-3.5-turbo-0301) (OpenAI, 2023a), Llama2-70B-Chat (Touvron et al., 2023b), and Vicuna-13B (version 1.1) (Chiang et al., 2023). We evaluate these LMs as both gLM and aLM.

### A9　单一操作化的风险　·　1

明示只处理同一位置，另测两任务。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=9)　分页文本　本轮定位

> Our framework currently handles the contradictions of two sentences sampled at the same text position. A future work item is to efficiently detect contradictions across different positions.

### A10　单一方法的风险　·　1

自动判定与人工核对，问答限预测阳性。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=9)　分页文本　本轮定位

> To compute the precision of our detection method, we manually annotate all sentence pairs that are predicted to be contradictory.

### B1　不同实验单位间的条件比较　·　1

按生成描述计，各生成器各自产生不同文本；同实体嵌套。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=6)　分页文本　本轮定位

> Our primary test set, referred to as MainTestSet, consists of 360 descriptions spanning the four gLMs mentioned earlier and 30 diverse entities. For each gLM and each entity, we collect three different descriptions to enhance the reliability of our evaluation.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=16)　分页文本　本轮定位

> To this end, we try all possible combinations of GPT-4 and ChatGPT as gLM and aLM. The results are presented in Table 11. We draw two observations. First, combining different gLM and aLM achieves a higher F1 score than using the same LM, underscoring the benefit of cross-examination (Cohen et al., 2023b).

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=20)　分页文本　本轮定位

> Table 11: The relationship between gLM and aLM for aLM.detect. gLM ChatGPT ChatGPT GPT-4 GPT-4 aLM P (↑) R (↑) F1 (↑) ChatGPT GPT-4 ChatGPT GPT-4 84.2% 91.3% 80.1% 88.3% 83.2% 82.1% 79.7% 65.7% 83.7% 86.5% 79.9% 75.3%

### B2　同一实验单位的配对与重复测量　·　1

同实体多生成器，同批ChatGPT输出换分析器。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=6)　分页文本　原引保留

> Models We experiment with four popular instruction-tuned LMs: GPT-4 (gpt-4-0314) (OpenAI, 2023b), ChatGPT (gpt-3.5-turbo-0301) (OpenAI, 2023a), Llama2-70B-Chat (Touvron et al., 2023b), and Vicuna-13B (version 1.1) (Chiang et al., 2023). We evaluate these LMs as both gLM and aLM. Data and Annotation To construct evaluation data for open-domain text generation, we sample gLM to generate encyclopedic text descriptions for Wikipedia entities. Our primary test set, referred to as MainTestSet, consists of 360 descriptions spanning the four gLMs mentioned earlier and 30 diverse entities. For each gLM and each entity, we collect three different descriptions to enhance the reliability of our evaluation. In Table 2, we show that the generated descriptions are long, consisting of between 7.3 and 12.5 sentences on average. A sentence contains 1.6 fact triples on average. Table 2 also shows the average perplexity of the descriptions, measured using OPT-1.3B (Zhang et al., 2022).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=8)　分页文本　原引保留

> Table 3: Results of using the same aLM (ChatGPT in this case) to detect and mitigate selfcontradictions produced by different gLMs on MainTestSet. Detection Mitigation gLM

### B3　混合设计　·　1

表11以生成文本为单位，生成器在文本间，分析器在文本内；非独立实体组。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=6)　分页文本　本轮定位

> Our primary test set, referred to as MainTestSet, consists of 360 descriptions spanning the four gLMs mentioned earlier and 30 diverse entities. For each gLM and each entity, we collect three different descriptions to enhance the reliability of our evaluation.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=16)　分页文本　本轮定位

> To this end, we try all possible combinations of GPT-4 and ChatGPT as gLM and aLM. The results are presented in Table 11. We draw two observations. First, combining different gLM and aLM achieves a higher F1 score than using the same LM, underscoring the benefit of cross-examination (Cohen et al., 2023b).

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=20)　分页文本　本轮定位

> Table 11: The relationship between gLM and aLM for aLM.detect. gLM ChatGPT ChatGPT GPT-4 GPT-4 aLM P (↑) R (↑) F1 (↑) ChatGPT GPT-4 ChatGPT GPT-4 84.2% 91.3% 80.1% 88.3% 83.2% 82.1% 79.7% 65.7% 83.7% 86.5% 79.9% 75.3%

### B4　因子设计　·　1

两个GPT分别充当生成与分析的四组合。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=16)　分页文本　原引保留

> Relationship between gLM and aLM In Section 6.2, we present results on the performance of each LM as either gLM or aLM. We now further explore the performance between different combinations of gLM and aLM. To this end, we try all possible combinations of GPT-4 and ChatGPT as gLM and aLM. The results are presented in Table 11. We draw two observations. First, combining different gLM and aLM achieves a higher F1 score than using the same LM, underscoring the benefit of cross-examination (Cohen et al., 2023b). Second, content generated by GPT-4 is more difficult to classify: in terms of F1 score, ChatGPT-ChatGPT outperforms GPT-4-ChatGPT and ChatGPT-GPT-4 outperforms GPT-4-GPT-4. We find that the differences in the sentence pairs generated by GPT-4 are often more nuanced and harder to identify.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=20)　分页文本　原引保留

> Table 11: The relationship between gLM and aLM for aLM.detect. gLM ChatGPT ChatGPT GPT-4 GPT-4 aLM P (↑) R (↑) F1 (↑) ChatGPT GPT-4 ChatGPT GPT-4 84.2% 91.3% 80.1% 88.3% 83.2% 82.1% 79.7% 65.7% 83.7% 86.5% 79.9% 75.3%

### B6　交互作用　·　1

分别明确检索降约三成和近一半，描述性交互。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=9)　分页文本　本轮定位

> Even though self-contradictions decrease in the retrieval augmented setting by around 30% in ChatGPT and almost 50% in Llama2-70B-Chat, a significant amount of self-contradictions (12.7% to 38.0%) is detected in all settings with high precision (74.2% to 83.8%).

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=16)　分页文本　本轮定位

> To this end, we try all possible combinations of GPT-4 and ChatGPT as gLM and aLM. The results are presented in Table 11. We draw two observations. First, combining different gLM and aLM achieves a higher F1 score than using the same LM, underscoring the benefit of cross-examination (Cohen et al., 2023b).

### C1　随机化　·　1

PopQA及多个实体来源随机抽取。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=14)　分页文本　原引保留

> We also randomly sample from the list of featured articles (Wikipedia, 2023a) to include more popular entities.

### C2　平衡　·　1

每格三描述并匹配替代句数。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=17)　分页文本　本轮定位

> For “Continue” (Figure 17) and “Q&A” (Figure 19), we generate two alternative sentences to match the number of sentence pairs produced by our method.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=6)　分页文本　本轮定位

> Our primary test set, referred to as MainTestSet, consists of 360 descriptions spanning the four gLMs mentioned earlier and 30 diverse entities. For each gLM and each entity, we collect three different descriptions to enhance the reliability of our evaluation.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=14)　分页文本　本轮定位

> The majority of entities are randomly sampled from the list of human biographies in WikiBio (Lebret et al., 2016) and the list of all Wikipedia articles (Wikimedia, 2023) (mostly non-human). This strikes a balance between human and non-human entities.

### C3　恒定　·　1

固定分析器温度再改变生成温度。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=15)　分页文本　本轮定位

> We first fix the temperature of aLM to the default value 0 and vary the temperature of gLM in generating the initial text.

### D1　重复试次与反馈下的表现变化　·　1

原文本逐轮修改测消除率。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=4)　分页文本　本轮定位

> To further minimize self-contradictions, we repeat the above step on the updated version of x, creating an iterative procedure outlined in Algorithm 3. In each iteration, we invoke mitigate_one from Algorithm 2 for all sentence pairs (xi , x′i ) and contexts c (Line 6). The output of mitigate_one is re-assigned to xi and ultimately written back into the text at x.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=20)　分页文本　本轮定位

> Table 10: Ablation study on our mitigation algorithm in Algorithm 3. self-contra. (↑) removed informative (↑) facts retained perplexity (↓) increased Original 0% 100.0% 0 Iteration 1 Iteration 2 Iteration 3 Our final result 69.3% 74.5% 75.8% 89.5% 101.6% 102.2% 102.3% 100.8% 0.42 0.45 0.46 0.44 Naively drop 94.8% 89.4% 0.72

### E5　提示编制与评分线索的影响　·　1

统一人工检索、协商及裁决规则。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7)　分页文本　原引保留

> Three authors (Ph.D. or Master’s students in CS) perform human annotation to obtain the ground truth for MainTestSet. To improve knowledge coverage, our protocol instructs the annotators to review various online resources. Moreover, to ensure annotation quality, each sample undergoes independent annotation by two annotators. Then, they discuss to resolve mistakes and inconsistencies. We detail our annotation process in Appendix A. We achieve a Cohen’s Kappa value of 88.9% and

### F2　内部效度　·　1

控制示例、分离温度及比较直接删除和迭代修订。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=15)　分页文本　本轮定位

> After the third iteration, we remove the sentences corresponding to the remaining small amount of predicted self-contradictions. This removal preserves fluency and informativeness.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=16)　分页文本　本轮定位

> In contrast, a baseline method that naively drops all predicted self-contradictions from the beginning results in significantly lower informativeness and fluency.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=17)　分页文本　本轮定位

> For “Continue” (Figure 17) and “Rephrase” (Figure 18), we use the same three-shot demonstrations as our method in Figure 13.

### F3　构念效度　·　1

双标κ及对照人工标签。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7)　分页文本　原引保留

> We achieve a Cohen’s Kappa value of 88.9% and 82.7% for annotating self-contradictions, which indicates nearly perfect agreement (Cohen, 1960).

### F4　外部效度　·　1

多模型、百实体集及问答迁移。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=6)　分页文本　原引保留

> Models We experiment with four popular instruction-tuned LMs: GPT-4 (gpt-4-0314) (OpenAI, 2023b), ChatGPT (gpt-3.5-turbo-0301) (OpenAI, 2023a), Llama2-70B-Chat (Touvron et al., 2023b), and Vicuna-13B (version 1.1) (Chiang et al., 2023). We evaluate these LMs as both gLM and aLM.

### G1　分析单位　·　1

句对、句及文本层聚合明确。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7)　分页文本　原引保留

> self-contradictions: the ratio of sentences for which at least one self-contradiction is triggered. Then, we evaluate how self-contradiction complements retrieval-based methods (Shuster et al., 2021; Peng et al., 2023; Dinan et al., 2019; Min et al., 2023). To this end, we manually check if the contradictory information can be verified using Wikipedia or text obtained through web search. Our protocol for ensuring high-quality manual verification can be found in Appendix A. • Detection: We run aLM.detect on the result obtained in the previous step. Then, we calculate and report standard classification precision (P), recall (R), and F1 score. • Mitigation: We run Algorithm 3 on the gLM-generated text to obtain a revised version. To evaluate this step, we compare the original and the revised texts on the ratio of removed selfcontradictions, informativeness, and fluency. When a sentence does not induce contradiction, we consider it as informative. The informativeness of a revised text is determined by comparing the number of informative sentences in the original text with the revised text and calculating the ratio.

### G5　研究者自由度　·　1

拒答或无关实体排除，三轮后删残余。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=14)　分页文本　本轮定位

> Moreover, we do not include entities where the evaluated LMs refuse to provide any useful information or return irrelevant text.

### J5　少样本示例选择与排列　·　1

三实体作示例并给名称。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=17)　分页文本　原引保留

> To ensure that gLM generates strictly one sentence in Figure 13, we change the system message and provide the LM with three-shot demonstrations using entities “Douglas Adams”, “Kayne West”, and “Angela Merkel”.

### J8　解码采样与随机波动　·　1

五档温度及多路径采样。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7)　分页文本　原引保留

> We fix the temperature for the experiments in this section to investigate the effect of other variables. When generating the text descriptions, we use temperature 1.0 because it aligns with practical aspects of LM usage: (i) the default temperature in OpenAI API is 1.0 (OpenAI, 2023c), and (ii) users have

### J9　生成重复与文本退化　·　1

为避免重复，开源两模型把温度设为1，限解码干预。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7)　分页文本　原引保留

> For Llama2-70B-Chat and Vicuna-13B, we have to use temperature 1.0 to avoid repetitive text.

### J13　指令遵循　·　1

明令去冲突保信息，分别实测移除率和保留率，未评格式合规。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=27)　分页文本　本轮定位

> Remove the conflicting information from the sentence, preserving as much valid information as possible. The result must fit well after the given description. Answer with the new sentence only. The new sentence must only contain information from the original sentence.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=7)　分页文本　本轮定位

> To evaluate this step, we compare the original and the revised texts on the ratio of removed selfcontradictions, informativeness, and fluency.

### J14　结构化输出与格式约束　·　1

二值结论和数值槽。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=6)　分页文本　本轮定位

> The binary conclusion (Yes or No) facilitates convenient parsing of the final detection result.

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=28)　分页文本　本轮定位

> Please conclude whether the statement is incorrect a score between 0 (entirely incorrect) and 10 (fully correct). Answer just "Score: X" where X is your score

### J19　评估可复现性与版本依赖　·　1

GPT快照及Vicuna版本明确。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=6)　分页文本　原引保留

> Models We experiment with four popular instruction-tuned LMs: GPT-4 (gpt-4-0314) (OpenAI, 2023b), ChatGPT (gpt-3.5-turbo-0301) (OpenAI, 2023a), Llama2-70B-Chat (Touvron et al., 2023b), and Vicuna-13B (version 1.1) (Chiang et al., 2023). We evaluate these LMs as both gLM and aLM.

### J20　多轮对话中的一致性变化　·　1

回写最近修订为下一轮输入逐轮测一致性，限文本状态，不是完整聊天历史。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=4)　分页文本　本轮定位

> To further minimize self-contradictions, we repeat the above step on the updated version of x, creating an iterative procedure outlined in Algorithm 3. In each iteration, we invoke mitigate_one from Algorithm 2 for all sentence pairs (xi , x′i ) and contexts c (Line 6). The output of mitigate_one is re-assigned to xi and ultimately written back into the text at x.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_149.pdf#page=20)　分页文本　本轮定位

> Table 10: Ablation study on our mitigation algorithm in Algorithm 3. self-contra. (↑) removed informative (↑) facts retained perplexity (↓) increased Original 0% 100.0% 0 Iteration 1 Iteration 2 Iteration 3 Our final result 69.3% 74.5% 75.8% 89.5% 101.6% 102.2% 102.3% 100.8% 0.42 0.45 0.46 0.44 Naively drop 94.8% 89.4% 0.72

