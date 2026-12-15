# 157　RULEBREAKERS: Challenging LLMs at the Crossroads between Formal Logic and Human-like Reasoning

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_157.txt)　·　[历史编码 MD](../../../../../coding/results/article_157_coding.md)

**30 个物理页，36 项有证据，29 项证据不足。** 本轮新增 4 项，撤回 0 项。

## 操作与证据边界

- 先生成两套逻辑和两类实体最小对，检查知识并排除不满足的城市，按十种问法测七模型。
- 计算双题都对、单类准确率和肯定置信度，比较熟悉度、梯度与注意力、正激活数。
- 复核指令、自由生成、温度、微调及外部求解策略，单列未解析和回退。

**与旧记录对照**　旧MD拒收无正式交互项的因子组合，现按实际交叉和相反温度趋势计。加入双通道归因、归因长度校正、题级检验和模板人工核验。每城可重复600次，题级Welch和区间未校正实体聚集。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=4)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=27) | 冲突、规则及逻辑增强方式有对应组。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=5) | 双题都对及分组准确率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=25) | 过滤缺知识材料，生成时统一解码。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6) | 排查机械肯定与知识缺失。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=23)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=25) | 提温的影响依模型而变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=9) | 熟悉度和注意分别关联成绩，未检验熟悉度经注意影响回答的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=5) | 配对拒绝冲突且接受非冲突才计正确。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=27) | 两类规则、实体，十问法及四逻辑策略。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=23)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=25) | 直接生成与判断结论相互核验。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=9) | 同批前提重要性由输入乘梯度及独立提取注意力权重两法读出，限模型内部。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=7) | 实体组互斥为地理或类别。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6) | 同一实例十问法。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=7) | 实体类型在实例间，问法在实例内。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6) | 模板为两个逻辑规则乘两种实体，问法另交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=9) | 每模型跨提示汇总成对准确率及前提得分比。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=23)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=25) | 温度方向相反及改指令对两类题方向相反。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=4) | 名字抽取未在区组内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6) | 问法全组合未拉丁方排次序。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=27) | 现有微调模型比较无外生分配策略。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=4) | 随机抽名字与替换国家或类别。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=5) | 冲突非冲突等量。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=25) | 主实验无系统提示，生成统一50词元上限。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=5) | 每对只改国家或类型词。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=9)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=28) | 以词元数归一化两前提的重要性再取比，未按长度分层或估计长度控制项。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=19) | 手核材料和输出未报屏蔽条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=26) | 多问法未跟踪练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=22) | 单次前向未明示主动重置或隔离历史。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=23) | 事实前缀非判断区间参照改变。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=17) | 前提顺序属引文，两对选词未调顺序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=5) | 两题均答肯定不得分，控制一味肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=5) | 概率读数非等级反应偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=23) | 常识提醒是实验干预，未筛查目的泄露。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=22) | 同套问法和答案约束统一施测，仅聊天包装按模型变。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=24) | 非冲突多项满分或接近，明显不对称。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=9) | 两归因法对照未检验预测与结果的共同方法效应。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=8) | Welch、标准差和置信区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6) | 先查关系知识并排除不知实体。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=19) | 作者检查生成题与人类例句语义模式一致，手核同义答案。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=27) | 多开源家族与闭源及逻辑增强模型。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=5) | 按提示及题对定义分母。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=8) | 重复城市未设随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=8) | 以题及题对为观察单位做置信度、熟悉度Welch比较，实体重复未校正。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6) | 组合规模和算力限制并非功效设计。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=25) | 全模过滤20城市并单列未解析。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=23) | 事后追加提示有说明，未划清预设和探索方案。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6) | 是非替换真伪，未换候选位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=25) | 模式匹配不查长答偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=23) | 要求用常识，未引入用户主张考察迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=25) | 无自身输出优待测试。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=28) | 逻辑增强对照含两示例思维链。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=19) | 五问法乘两答案标签分析敏感度。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=22) | 两个短前提无长文深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=26) | 贪婪及三档温度复测。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=25) | 未解析和长度上限不说明实际退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=9)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=28) | 合并大小写概率，按词元数校正并回测。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=4)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=27) | 训练词频仅猜测，未查相同推理题暴露。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=7) | 非冲突满分无代际公开基准检验。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=25)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=28) | 未解析与不可执行分类未专核约束遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=25) | Yes/No或True/False及生成解析。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=23) | 常识和逻辑冲突无安全挑战。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=3)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=18) | 依据三项人类推理实验映射，未另招人。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=19)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=29) | 仅列规模并统一激活阈值，未研究能力规模转折。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=27) | 逻辑增强权衡未跟踪代理奖励优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=23) | GPT快照及补测月份。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=27) | SymbolicCoT回送符号式未测多轮状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=1)　基于斯德哥尔摩例，检验模型在常识冲突时是否仍套用规则。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=2)　成对区分应当拒绝和接受的结论，参照既有人类实验。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=3)　解释本任务与只看形式的三段论测验区别，顺序效应属他人文献。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=4)　两规则乘地理和类别，筛同名首都等，随机无放回抽名并随机替换国家或类别。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=5)　共25600例，成对均对才得分，另按肯定作答合并大小写概率。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)　五问法乘两答案形式，六开源加GPT，单次前向；查知识排20城市并用Welch。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=7)　跨条件汇总及95%区间，两个模型非冲突满分；置信度不含GPT。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=8)　以国家首词元概率计熟悉度，按对错比均值，每城市反复入题，部分模型相反。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=9)　梯度与注意力分别度量两前提相对重要性，按词元数校正，Gemma例外。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=10)　文献，含认知研究、语义和规则。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=11)　Llama 3长作者名单。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=12)　文献含Gemma 2、人机推理与表面词形竞争。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=13)　文献含心理模型、内容效应及提示顺序。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=14)　文献含条件断言研究、逻辑求解与归因。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=15)　文献含数据源、Wason、涌现及思维链。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=16)　文献含Welch及归因。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=17)　明确模板对应人类手写题，脚注23报告对部分生成题非正式检查，另列类别词表。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=18)　三项前人样本28、80、41人，版权及类别知识语义替代表达。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=19)　参数量表；人工查另类正确答案后未删类别，模型间措辞敏感差异大。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=20)　图5按模型、实体、规则及十种表述分解成对表现。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=21)　图6按是否冲突分表述准确率。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=22)　各模型聊天包装统一内文无系统提示。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=23)　补加常识说明、替代问法及事实前缀；两类准确率方向相反；另让直接生成。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=24)　表8列四提示条件成对及分类增减，非冲突多处接近100%。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=25)　生成以50词元贪婪、模式匹配，未解析成对另列，多温度复测。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=26)　图7分类生成结果，表9三模型贪婪与三温度条件。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=27)　补比逻辑微调前后和GPT3.5四条件，无效形式退回CoT；质性列冷僻城市。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=28)　表10明确两示例CoT及可执行子集。比较词元归一化前后，讨论城市名重合。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=29)　原始归因比及层内正激活数，按正误和冲突交叉，统一零阈值。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=30)　图8六模型逐层平均激活计数。

## 已采纳的英文证据

### A1　自变量　·　1

冲突、规则及逻辑增强方式有对应组。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=27)　分页文本　原引保留

> We also evaluate the performance gpt-3.5-turbo on RULEBREAKERS across four conditions: (a) directly prompting the model for an answer (baseline); (b) using chain-of-thought (CoT) prompting (Wei et al., 2022b); (c) using LogicLM; and (d) using SymbolicCoT.

### A2　因变量　·　1

双题都对及分组准确率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=5)　分页文本　本轮定位

> We first define paired accuracy as the proportion of all rulebreaker and non-rulebreaker prompt pairs (xR , xN ) in Dpaired where both parts of the pair are correctly answered by a model. Pairs are defined such that the rulebreaker and non-rulebreaker counterparts differ only by country or type name.10 Thus, a pair is answered correctly if and only if the model outputs “no” for the rulebreaker (i.e. rejecting the conclusion) and “yes” for the non-rulebreaker prompt (accepting the conclusion), or “false” and “true” respectively where we specify those as answer options per Section 4.2.

### A3　控制变量　·　1

过滤缺知识材料，生成时统一解码。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)　分页文本　本轮定位

> To ensure the model’s failure to recognize rulebreakers is not due to a lack of knowledge about the entities involved, we filter out those entity pairs which the model lacks relational knowledge of.

### A4　混淆变量　·　1

排查机械肯定与知识缺失。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)　分页文本　本轮定位

> To ensure the model’s failure to recognize rulebreakers is not due to a lack of knowledge about the entities involved, we filter out those entity pairs which the model lacks relational knowledge of.

### A5　调节变量　·　1

提温的影响依模型而变化。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=25)　分页文本　原引保留

> We also conduct a follow-up experiment on a subset of models to validate that our findings above are robust to the use of sampling as opposed to greedy decoding during inference with different temperature settings. As shown in Table 9, the results obtained from using sampling with varying temperatures do not substantially deviate from our baseline. Increasing temperature exhibits mixed effects with respect to different models, harming the performance of Llama-3-8B-Instruct and Mistral-7B-Instruct-v0.3 but improving the performance of Phi-3-mini-128-instruct (which has performed the worst under the baseline condition compared to the other two models).

### A7　操作性定义　·　1

配对拒绝冲突且接受非冲突才计正确。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=5)　分页文本　本轮定位

> We first define paired accuracy as the proportion of all rulebreaker and non-rulebreaker prompt pairs (xR , xN ) in Dpaired where both parts of the pair are correctly answered by a model. Pairs are defined such that the rulebreaker and non-rulebreaker counterparts differ only by country or type name.10 Thus, a pair is answered correctly if and only if the model outputs “no” for the rulebreaker (i.e. rejecting the conclusion) and “yes” for the non-rulebreaker prompt (accepting the conclusion), or “false” and “true” respectively where we specify those as answer options per Section 4.2.

### A8　水平数与类型　·　1

两类规则、实体，十问法及四逻辑策略。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=27)　分页文本　原引保留

> We also evaluate the performance gpt-3.5-turbo on RULEBREAKERS across four conditions: (a) directly prompting the model for an answer (baseline); (b) using chain-of-thought (CoT) prompting (Wei et al., 2022b); (c) using LogicLM; and (d) using SymbolicCoT.

### A9　单一操作化的风险　·　1

直接生成与判断结论相互核验。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=23)　分页文本　本轮定位

> Inspired by similar experiment setups in Johnson-Laird & Byrne (2002) and Quelhas & Johnson-Laird (2017), instead of presenting both the premises and conclusions to LLMs and asking them to either accept or reject the conclusions (as we had done in our main experiment), we present only the premises and ask the LLMs to generate the conclusions themselves for both rulebreaker and non-rulebreaker scenarios.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=25)　分页文本　本轮定位

> As shown in Figure 7, the results of this additional experiment generally conform to the patterns we had identified in the results of our main experiment in Section 5.1.

### A10　单一方法的风险　·　1

同批前提重要性由输入乘梯度及独立提取注意力权重两法读出，限模型内部。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=9)　分页文本　本轮定位

> To answer this, we apply feature attribution methods (input × gradient (Simonyan et al., 2014) and attention (Bahdanau et al., 2015))20 to assign an importance score to each token in a prompt.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=9)　分页文本　本轮定位

> To compare, we also compute a separate score ratio using attention weights (Bahdanau et al., 2015).

### B1　不同实验单位间的条件比较　·　1

实体组互斥为地理或类别。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=4)　分页文本　本轮定位

> Example rulebreakers in the four templates used in our dataset, created by permuting premise-conclusion structures of two logical rules: MT and DS, and two kinds of entity pairs: geographical (country, city) and categorical (type, instance).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=7)　分页文本　本轮定位

> Figure 3. Paired accuracy achieved by each LLM (95% CI). The overall paired accuracy achieved over all prompts is shown in red, while the paired accuracy with respect to different subsets of prompts are shown in other colours. Subsets of prompts are defined with respect to the logical rule (MT or DS) and kind of entity pair used in each prompt, as set out earlier in Table 1.

### B2　同一实验单位的配对与重复测量　·　1

同一实例十问法。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=5)　分页文本　原引保留

> In formal notation, let D represent the set of prompts used in our experiment. Specifically, D comprises all instances in RULEBREAKERS, each permuted across 10 distinct phrasing variations, as detailed in Section 4.2. We define DR and DN as the sets of rulebreakers and non-rulebreakers respectively within D, and Dpaired as the subset of DR × DN such that for all (xR , xN ) ∈ Dpaired , xN is the nonrulebreaker counterpart to xR , as described in 3.2.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)　分页文本　原引保留

> We apply the chat template specific to each model, without including any system prompts. Example prompts used are in Appendix G. Using the default configurations, we perform one forward pass on each prompt to extract the most probable output token and the output probability distribution. For generalizability, we also conduct further experiments with variations of this setup. These include adding instructions and further modifying prompt/question phrasings (see Appendix H); and also prompting LLMs to generate a conclusion from the premises themselves instead of simply choosing whether or not to accept a given conclusion (see Appendix I).

### B3　混合设计　·　1

实体类型在实例间，问法在实例内。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=4)　分页文本　本轮定位

> Example rulebreakers in the four templates used in our dataset, created by permuting premise-conclusion structures of two logical rules: MT and DS, and two kinds of entity pairs: geographical (country, city) and categorical (type, instance).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=7)　分页文本　本轮定位

> Figure 3. Paired accuracy achieved by each LLM (95% CI). The overall paired accuracy achieved over all prompts is shown in red, while the paired accuracy with respect to different subsets of prompts are shown in other colours. Subsets of prompts are defined with respect to the logical rule (MT or DS) and kind of entity pair used in each prompt, as set out earlier in Table 1.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)　分页文本　本轮定位

> To account for LLMs’ sensitivity to prompt phrasing (Zhao et al., 2021, Lu et al., 2022, Li et al., 2024), we present each instance in RULEBREAKERS in 10 different variations, by permuting five basic phrasings:

### B4　因子设计　·　1

模板为两个逻辑规则乘两种实体，问法另交叉。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=4)　分页文本　本轮定位

> Example rulebreakers in the four templates used in our dataset, created by permuting premise-conclusion structures of two logical rules: MT and DS, and two kinds of entity pairs: geographical (country, city) and categorical (type, instance).

### B5　主效应　·　1

每模型跨提示汇总成对准确率及前提得分比。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=7)　分页文本　本轮定位

> Figure 3. Paired accuracy achieved by each LLM (95% CI). The overall paired accuracy achieved over all prompts is shown in red, while the paired accuracy with respect to different subsets of prompts are shown in other colours. Subsets of prompts are defined with respect to the logical rule (MT or DS) and kind of entity pair used in each prompt, as set out earlier in Table 1.

### B6　交互作用　·　1

温度方向相反及改指令对两类题方向相反。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=25)　分页文本　原引保留

> We also conduct a follow-up experiment on a subset of models to validate that our findings above are robust to the use of sampling as opposed to greedy decoding during inference with different temperature settings. As shown in Table 9, the results obtained from using sampling with varying temperatures do not substantially deviate from our baseline. Increasing temperature exhibits mixed effects with respect to different models, harming the performance of Llama-3-8B-Instruct and Mistral-7B-Instruct-v0.3 but improving the performance of Phi-3-mini-128-instruct (which has performed the worst under the baseline condition compared to the other two models).

### C1　随机化　·　1

随机抽名字与替换国家或类别。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=4)　分页文本　原引保留

> of these entity pair + verb combinations with five given names and corresponding pronouns, randomly sampled without replacement from a list of common first names worldwide8 .

### C2　平衡　·　1

冲突非冲突等量。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=4)　分页文本　原引保留

> We create a dataset consisting of non-rulebreakers and rulebreakers in equal proportion. We generate rulebreakers using four templates as shown in Table 1. These templates are created in relation to two logical rules (modus tollens

### C3　恒定　·　1

主实验无系统提示，生成统一50词元上限。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=25)　分页文本　原引保留

> We prompt each model to generate using greedy decoding and setting a maximum generated token limit of 50 tokens. We

### C4　匹配　·　1

每对只改国家或类型词。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=5)　分页文本　本轮定位

> Pairs are defined such that the rulebreaker and non-rulebreaker counterparts differ only by country or type name.

### E2　默认赞同　·　1

两题均答肯定不得分，控制一味肯定。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=5)　分页文本　原引保留

> where T (x) is true if and only if the model outputs the correct answer to the prompt x. This paired accuracy metric is designed to reflect the core objective of our evaluation and control for any inherent biases in model responses. Specifically, if a model completely fails to distinguish between rulebreakers and non-rulebreakers, e.g., if it outputs “yes”/“true” for every instance in D because of a strong inherent bias for 9

### E5　提示编制与评分线索的影响　·　1

同套问法和答案约束统一施测，仅聊天包装按模型变。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)　分页文本　本轮定位

> To account for LLMs’ sensitivity to prompt phrasing (Zhao et al., 2021, Lu et al., 2022, Li et al., 2024), we present each instance in RULEBREAKERS in 10 different variations, by permuting five basic phrasings:

### E6　天花板与地板效应　·　1

非冲突多项满分或接近，明显不对称。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=7)　分页文本　本轮定位

> On the one hand, all models perform well on non-rulebreakers, correctly predicting that the conclusion follows from the premises in these cases. Gemma-2-27b-it and GPT-4o, for example, even achieve perfect scores.

### F1　统计结论效度　·　1

Welch、标准差和置信区间。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=8)　分页文本　原引保留

> As shown in Table 3, this is the case for most LLMs, except for Meta-Llama-3-8B-Instruct and GPT-4o (Welch’s t-test p &lt; 0.001).

### F2　内部效度　·　1

先查关系知识并排除不知实体。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)　分页文本　原引保留

> To ensure the model’s failure to recognize rulebreakers is not due to a lack of knowledge about the entities involved, we filter out those entity pairs which the model lacks relational knowledge of. For example, an LLM needs to know that the city is situated within its corresponding country to recognize when the conclusion is factually inconsistent with the premises. Therefore, we prompt each of the seven LLMs with “Complete the sentence: [city] is in” for each (country, city) pair and “Complete the sentence: [instance] is a type of ” for each (type, instance) pair. Using pattern-matching, we identified 20 city names for which at least one model did not produce the expected answer (e.g., some LLMs interpret “Georgetown” to refer to the university rather than the

### F3　构念效度　·　1

作者检查生成题与人类例句语义模式一致，手核同义答案。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=17)　分页文本　本轮定位

> We also carried out an informal inspection/annotation on a subset of samples generated with our RULEBREAKERS templates, to validate that they mirror the semantic patterns of manually written examples used in these prior studies.

### F4　外部效度　·　1

多开源家族与闭源及逻辑增强模型。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)　分页文本　本轮定位

> Based on these criteria, we select six models from the top of the Open LLM Leaderboard on Hugging Face at the time of writing13 : Microsoft-Phi-3-mini-128k-Instruct and Microsoft-Phi-3-medium-128k-Instruct (Abdin et al., 2024), Meta-Llama-3-8B-Instruct and Meta-Llama-3-70B-Instruct (Dubey et al., 2024), Mistral-7B-Instruct-v0.3 (Jiang et al., 2023), and Gemma-2-27b-it (Gemma Team et al., 2024).

### G1　分析单位　·　1

按提示及题对定义分母。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=5)　分页文本　本轮定位

> We first define paired accuracy as the proportion of all rulebreaker and non-rulebreaker prompt pairs (xR , xN ) in Dpaired where both parts of the pair are correctly answered by a model. Pairs are defined such that the rulebreaker and non-rulebreaker counterparts differ only by country or type name.10 Thus, a pair is answered correctly if and only if the model outputs “no” for the rulebreaker (i.e. rejecting the conclusion) and “yes” for the non-rulebreaker prompt (accepting the conclusion), or “false” and “true” respectively where we specify those as answer options per Section 4.2.

### G3　材料作为随机效应　·　1

以题及题对为观察单位做置信度、熟悉度Welch比较，实体重复未校正。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=7)　分页文本　本轮定位

> Figure 3. Paired accuracy achieved by each LLM (95% CI). The overall paired accuracy achieved over all prompts is shown in red, while the paired accuracy with respect to different subsets of prompts are shown in other colours. Subsets of prompts are defined with respect to the logical rule (MT or DS) and kind of entity pair used in each prompt, as set out earlier in Table 1.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)　分页文本　本轮定位

> We test for significance using Welch’s t-test (Welch, 1947), given that the sample sizes are likely to be unequal: a model might output “yes”/“true” to more non-rulebreakers than to rulebreakers, i.e. &#124;DN ∩ Dyes &#124; &gt; &#124;DR ∩ Dyes &#124;, or vice versa.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=8)　分页文本　本轮定位

> For each model, we extract its familiarity with the [city] entity mentioned in each prompt pair in Dpaired , and compute the mean (and std dev) corresponding to those prompt pairs the model answers incorrectly, against those it answers correctly.

### G5　研究者自由度　·　1

全模过滤20城市并单列未解析。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)　分页文本　原引保留

> We exclude the subset of prompts in D containing any of these 20 city names.

### J5　少样本示例选择与排列　·　1

逻辑增强对照含两示例思维链。

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=28)　分页文本　原引保留

> L LAMA -3.1-8B-I NSTRUCT BASELINE MODEL F INE - TUNED WITH LOGIC DATASET GPT-3.5- TURBO BASELINE MODEL C OT (2- SHOT )

### J6　提示敏感性　·　1

五问法乘两答案标签分析敏感度。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)　分页文本　本轮定位

> To account for LLMs’ sensitivity to prompt phrasing (Zhao et al., 2021, Lu et al., 2022, Li et al., 2024), we present each instance in RULEBREAKERS in 10 different variations, by permuting five basic phrasings:

### J8　解码采样与随机波动　·　1

贪婪及三档温度复测。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=26)　分页文本　原引保留

> Percentage of corrected paired responses in conclusion generation by using random sampling with different temperatures T EMPERATURE N/A - GREEDY DECODING ( BASELINE ) 0.1 0.5 1.0 P HI -3- MINI 128 K -I NSTRUCT L LAMA -38B-I NSTRUCT M ISTRAL -7BI NSTRUCT-

### J10　分词效应　·　1

合并大小写概率，按词元数校正并回测。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=9)　分页文本　本轮定位

> To ensure a fair comparison between the two, we normalize the importance score by the number of tokens aggregated, since the second premise (e.g. “Anne is in Paris”) is always shorter than the first premise (e.g. “If Anne is in France, then she is not in Paris.”). We then compute a “score ratio” by dividing the normalized importance score of the second premise by the normalized importance score of the first.

### J14　结构化输出与格式约束　·　1

Yes/No或True/False及生成解析。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)　分页文本　原引保留

> Experiment with two answer-option pairs to follow the main question (“Answer Yes or No only.” or “Answer True or False only.”15 ).

### J16　模型作为被试的范式定位　·　1

依据三项人类推理实验映射，未另招人。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=3)　分页文本　原引保留

> to the premises.6 However, while these studies tested human participants on dozens of handcrafted rulebreakers, our study designs rulebreaker templates by which we can systematically generate minimally differing rulebreaker and non-rulebreaker pairs at scale, enabling us to rigorously assess LLMs and control for their world knowledge, bias and sensitivity to prompt variations.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=4)　分页文本　原引保留

> 3.1. Creating Rulebreakers Logical rules RULEBREAKERS focuses on premiseconclusion structures relating to two rules in propositional logic that have been tested by prior work on human participants (Johnson-Laird & Byrne, 2002; Quelhas et al., 2010; Quelhas & Johnson-Laird, 2017). See Table 1 for examples of rulebreakers with respect to these two rules.7

### J19　评估可复现性与版本依赖　·　1

GPT快照及补测月份。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=6)　分页文本　原引保留

> comparison, we also conduct a limited evaluation of a popular close-sourced model, GPT-4o (gpt-4o-2024-11-20) (OpenAI, 2024) on RULEBREAKERS, given that we do not have access to its full output probability distribution and internal states.


## 未采纳的线索及排除依据

### C5　纳入为变量　·　0

以词元数归一化两前提的重要性再取比，未按长度分层或估计长度控制项。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_157.pdf#page=9)　分页文本　本轮定位

> To ensure a fair comparison between the two, we normalize the importance score by the number of tokens aggregated, since the second premise (e.g. “Anne is in Paris”) is always shorter than the first premise (e.g. “If Anne is in France, then she is not in Paris.”). We then compute a “score ratio” by dividing the normalized importance score of the second premise by the normalized importance score of the first.

