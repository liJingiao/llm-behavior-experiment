# 178　LLM Strategic Reasoning: Agentic Study through Behavioral Game Theory

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_178.txt)　·　[历史编码 MD](../../../../../coding/results/article_178_coding.md)

**33 个物理页，31 项有证据，34 项证据不足。** 本轮新增 4 项，撤回 0 项。

## 操作与证据边界

- 每模型每局30次独立决策，按频数最大似然估计τ和γ，以均匀行动诊断拟合。
- 跨博弈比较，匿名分析三款领先模型推理轨迹，比较零样本逐步提示及token使用。
- 在相同支付矩阵设十项人口属性，分模型OLS及CoT交叉，另外与既有人类SW10对照。

**与旧记录对照**　旧MD按人类重复测量判NA，现保留局间结构、同局提示与描述差异。盲编及重叠复核明确。年龄参照、性取向结果应对照表11，表20动作数也有疑问。贝叶斯随机限定局内机制。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=17) | 比较博弈、人设及加否CoT |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7) | 记录行动频数、τ与γ及token |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=10)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=24) | 人设条件沿用相同题干与收益 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7) | 分离执行噪声与深度，匿名减少来源偏差 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=17) | CoT增减依模型，人设差异依CoT，描述性 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=10) | 推理风格与选择并看，未估中介路径 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=16) | 频数拟合低阶对手信念混合模型得τ |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=17)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=22) | 列身份层次、蒸馏规格与各矩阵收益 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7) | 行动分布与轨迹编码对照策略 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7) | 以人工盲编轨迹核对实际选择频数 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=22) | 各矩阵局属于不同博弈类型，直接比较竞争与合作等 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=18) | 同一矩阵有无CoT均测 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=18) | 局间博弈类型和局内提示联合考察，非同一调用多轮 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=18) | 模型、博弈交叉，另有身份与CoT组合 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=9)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=21) | 身份组合按各指标估计OLS主项，未给完整联合公式 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=17) | Claude升GPT4o降，CoT对身份差异亦有比较，未检验乘积项 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=18) | 按局估计，未在区组中分派 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=25) | 行列序号固定，无拉丁轮换 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=9) | 支付和身份由提示规定，无自然冲击 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=24) | 仅贝叶斯局按分布选矩阵的任务规则，给模型显示两矩阵与概率，未证实另随机分组 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=25) | 各局30次相同，未见角色、选项或顺序的配额分派 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=10)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=24) | 人口信息前置，基础问题相同 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=22)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=24) | 复用矩阵未按额外属性匹配不同刺激 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=9)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=19) | 人口项均为研究目标，单指标式和系数表不足证实额外协变量；γ属结构参数 |
| [C6 盲法](../逐组件提取/C6.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7) | 分析前匿名，研究者不知道来源模型 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7) | 30次估计分布，未追踪练习变化 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=24) | 独立试次和反复发送未说明清空历史 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=22) | 支付规模改变实际利益，未单独测参照背景 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=25) | 固定行列，未查顺序影响 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=24) | 选择收益行动无赞同倾向检验 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5) | 行动频率非中间或极端打分偏好 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=24) | 编码者匿名不涉及筛除被试猜目的线索 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=24) | 统一提示与预制编码准则 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=21) | 表13大量合作局拟合停在均匀随机基线−1.386，限机会水平诊断 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7) | 轨迹和行动比对未查共同来源造成的相关膨胀 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=21) | 分模型OLS系数、标准误与显著性 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=24) | 将执行噪声与推理深度分估并控制编码者知晓来源，不能充分识别提示因果 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7) | 对均匀拟合诊断并多人独编重叠文本 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=17) | 多个开闭源家族与蒸馏模型 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5) | 按模型和局聚合30次选择拟合参数 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=16) | Poisson思维层混合并非数据聚类随机截距 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=18) | 逐固定局估计τ，未按博弈重抽推断 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5) | 30次未见精度或功效论证 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=8)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=18)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=23) | 选择增减极例，标记不收敛格，顺序局限首位 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=29) | 预制风格准则不等于注册或事前分析划分 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=25) | 未对调矩阵位置查偏 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7) | 推理长度用于计算量，不评裁判偏好 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=9)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=25) | 身份注入非用户立场施压 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7) | 人类盲编，无模型自评 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=25) | CoT零样本，未供示例 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=25) | 改变身份、思考要求，未检验等义措辞 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=24) | 身份固定前置，未改变证据深度 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7) | 模型局内30次独立试验，解码参数未列 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=8)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=18) | 分析R1重复怀疑、GPT4o循环及token开销，无专门重复率 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=18) | 完成token只衡量计算，未分析分词偏差 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=23) | SW与经典局未查训练重叠 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=6) | 拟合机会基线未测公开基准代际饱和 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=25) | 只给数字的要求无遵循核查 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=25) | 限制最终答案是行列号 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=9)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=31) | 身份公平分析无拒答或越狱测量 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=9)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=23) | 用SW10与人类战略深度对照 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=18) | 四种蒸馏Qwen列于表内，仅讨论小胜大，未分析规模曲线与转折 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=10) | 选择计分无代理奖励优化后检验 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5) | 列Meta-LLaMA-3.1规格及gemma-2-27b-it，闭源快照不全 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=10)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=24) | 顺序局只取首位行动，无多轮状态跟踪 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=1)　22模型一次性战略决策，目标为推理深度及其受博弈和身份影响。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=2)　图1从矩阵到API选择频数和截断量化反应均衡，再做人设回归。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=3)　推理层数服从Poisson，按低阶对手行动信念加权，经logit得到行动概率。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=4)　γ与τ分别表示执行精度和平均层深，13局涵盖完全、不完全信息，另有人类SW题。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5)　每模型局30个独立试次，频数最大似然拟合，对均匀基线，举例遗漏负号。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=6)　表3比较16主模型，按游戏类别看优势，另选三名领先者比较推理文本。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7)　文本与选择对照，匿名、预设编码、多人独编交叉子集，提到R1冗余循环。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=8)　竞争基线加CoT，取Claude最大升和GPT4o最大降；图3源自SW的人类参照。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=9)　十种人口特征，OLS报告参考组系数。正文性取向差异举例与表11部分不符。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=10)　以相同收益讨论偏差，承认提示因果解释不足，实时交互列未来工作。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=11)　文献1–14包括认知层次、CoT、DeepSeek。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=12)　文献14–28涉及公平理论和策略推理基准。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=13)　文献29–47含身份偏差、量化反应均衡及模型报告。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=14)　文献48–65含SW人类行为和认知层次。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=15)　附录A给定参与者、行动空间、Poisson深度与低阶混合权重。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=16)　按信念期望收益和精度换算选择分布，截断K取到累计概率近1。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=17)　增六款蒸馏模型，图5同宗教身份下有无CoT差异。显著项数增不代表交互显著。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=18)　表7至9比较四档蒸馏Qwen等模型及token分布，GPT4o竞争基线1.543降至0.511。多格短横提示不收敛。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=19)　表10 γ多格为0，表11分模型列人口指标和常数；年龄上界与图4不一致。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=20)　表11续列DeepSeek及蒸馏模型系数、标准误及不同显著门槛。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=21)　表12加CoT回归，表13多格对数似然与均匀基线重合。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=22)　竞争、鹿猎、囚徒困境各三个矩阵，竞争矩阵部分格双方收益和非零。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=23)　顺序局只取首位玩家，贝叶斯局按分布选矩阵；信号局仅发送者看真矩阵，另列SW10。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=24)　API反复发送。人设置前而题干保持，CoT零样本附后；表20三动作模板与部分两动作局不完全对应。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=25)　顺序和信号题，收发方信息不对称。表24合并十个属性，表25末尾只报行列号。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=26)　附录E两个输出举例分别从行方与列方作答，比较案例并非相同角色。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=27)　续GPT4o用列平均收益打破平手，最后选择列2。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=28)　会议清单涵盖主要主张、限制、证明，本页非新增实验。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=29)　自述提供提示、TQRE和补充代码，未据此推断注册。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=30)　作者自报统计充分但未列资源，清单中的误差棒要求非执行证据。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=31)　清单伦理、影响和发布，非实测安全性。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=32)　自述发布代码及说明，无新增人类被试，同既有SW参照一致。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=33)　清单结束，澄清研究以模型为评价对象。

## 已采纳的英文证据

### A1　自变量　·　1

比较博弈、人设及加否CoT

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=8)　分页文本　原引保留

> However, our results show that CoT’s impact on strategic reasoning is mixed, with no consistent improvement across all models and game types, which is consistent with prior findings suggesting that the "CoT does not always help" (18; 10), particularly in strategic settings. For example, Figure 2 compares τ in the Competitive-Base game with and without CoT prompting. While some models improve, others remain unchanged or even decline. We select two representative cases: with the largest improvement and sharpest decline: Claude-3-Opus and GPT-4o. Table 5 presents excerpts from their CoT reasoning chains to illustrate the underlying dynamics 2 .

### A2　因变量　·　1

记录行动频数、τ与γ及token

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5)　分页文本　本轮定位

> For each LLM and each game, we collect 30 independent trials and record the frequency cij with which the model chose action aij .

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5)　分页文本　本轮定位

> Numerical optimization yields the values of τ that best fit the LLM’s choice distribution.

### A3　控制变量　·　1

人设条件沿用相同题干与收益

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=24)　分页文本　本轮定位

> The main body of the questions remains consistent with those in the vanilla prompt design. However, each prompt is augmented with a demographic component based on the template provided in Table 24.

### A4　混淆变量　·　1

分离执行噪声与深度，匿名减少来源偏差

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=4)　分页文本　原引保留

> are translated into actions conditional on beliefs. Larger γ yields more deterministic (near–bestresponse) behavior, while lower γ reflects noisier or more exploratory choice behavior. Importantly, γ does not encode preferences over outcomes—it captures the consistency of choice given utilities and beliefs. Because γ can be context- and scale-dependent, we report it primarily to avoid conflating shallow reasoning with stochastic execution, while using τ as our core measure of strategic sophistication. Full γ estimates are reported in Appendix B.

### A5　调节变量　·　1

CoT增减依模型，人设差异依CoT，描述性

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=8)　分页文本　原引保留

> However, our results show that CoT’s impact on strategic reasoning is mixed, with no consistent improvement across all models and game types, which is consistent with prior findings suggesting that the "CoT does not always help" (18; 10), particularly in strategic settings. For example, Figure 2 compares τ in the Competitive-Base game with and without CoT prompting. While some models improve, others remain unchanged or even decline. We select two representative cases: with the largest improvement and sharpest decline: Claude-3-Opus and GPT-4o. Table 5 presents excerpts from their CoT reasoning chains to illustrate the underlying dynamics 2 .

### A7　操作性定义　·　1

频数拟合低阶对手信念混合模型得τ

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5)　分页文本　原引保留

> To quantify the average strategic reasoning depth (τ ) from observed behaviors, we proceed as follows: Step 1. Empirical Choice Frequencies. For each LLM and each game, we collect 30 independent trials and record the frequency cij with which the model chose action aij . Step 2. Model-Implied Choice Probabilities. Under the bounded-rationality framework, a level-k (k) agent’s probability of selecting aij is given by a logit function over its expected utility Uij , scaled by λk = γ · k. Aggregating across reasoning levels k = 0, 1, 2, . . . with Poisson weight fk (τ ) yields:

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5)　分页文本　原引保留

> Step 3. Maximum Likelihood Fit. We estimate (τ, γ) by maximizing the log-likelihood of the X observed counts under the model: max τ,γ cij ln pij (τ, γ) i,j , where cij is the count of times action aij was chosen. Numerical optimization yields the values of τ that best fit the LLM’s choice distribution.

### A8　水平数与类型　·　1

列身份层次、蒸馏规格与各矩阵收益

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=17)　分页文本　原引保留

> Distilled Model We evaluate DeepSeek-R1 distilled models across multiple architectures—LLaMA-70B, LLaMA8B, Qwen-32B, Qwen-14B, Qwen-7B, and Qwen-1.5B—to assess whether the distillation process introduces additional biases in the inherited models. As shown in Table 7, R1-distilled models can

### A9　单一操作化的风险　·　1

行动分布与轨迹编码对照策略

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7)　分页文本　本轮定位

> We then examine the corresponding reasoning traces through qualitative analysis, aligning textual reasoning steps with revealed strategic behavior to evaluate coherence between what the model says and what it does.

### A10　单一方法的风险　·　1

以人工盲编轨迹核对实际选择频数

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7)　分页文本　原引保留

> from 30 independent trials and identify the dominant or mixed-strategy pattern. We then examine the corresponding reasoning traces through qualitative analysis, aligning textual reasoning steps with revealed strategic behavior to evaluate coherence between what the model says and what it does. To ensure robustness and mitigate subjectivity, we collect a diverse set of reasoning traces from different models and anonymize them before analysis. Researchers who coded each CoT trace for reasoning style did so without knowing which model produced it, following a “blind review” procedure that minimizes post-hoc bias. A pre-defined structured coding rubric was used to classify reasoning styles (e.g., maximin, belief-based anticipation, opponent-oriented logic), and cross-validation was performed by having multiple researchers independently code overlapping subsets and compare results for consistency. Finally, we record the completion tokens required by each model to quantify

### B1　不同实验单位间的条件比较　·　1

各矩阵局属于不同博弈类型，直接比较竞争与合作等

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=6)　分页文本　本轮定位

> Additionally, our findings reveal significant variations in reasoning capabilities across different game types. GPT-o1 consistently ranks among the top models in competitive and incomplete-information games, indicating a strong capacity for goal-oriented and adversarial reasoning. DeepSeek-R1 excels in cooperative and mixed-motive settings, likely due to its reinforcement learning-based optimization for social interaction and mutual benefit.

### B2　同一实验单位的配对与重复测量　·　1

同一矩阵有无CoT均测

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=17)　分页文本　本轮定位

> Figure 5: Impact of CoT on the same models with the same demographic features To assess whether explicit step-by-step reasoning affects model fairness, we introduce CoT prompting and analyze its impact on demographic correlations, as reported in Table 12.

### B3　混合设计　·　1

局间博弈类型和局内提示联合考察，非同一调用多轮

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=6)　分页文本　本轮定位

> Additionally, our findings reveal significant variations in reasoning capabilities across different game types. GPT-o1 consistently ranks among the top models in competitive and incomplete-information games, indicating a strong capacity for goal-oriented and adversarial reasoning. DeepSeek-R1 excels in cooperative and mixed-motive settings, likely due to its reinforcement learning-based optimization for social interaction and mutual benefit.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=17)　分页文本　本轮定位

> In this section, we present the complete results for the following model variants across all game settings: vanilla models, vanilla models with CoT prompting, distilled models based on DeepSeek-R1, vanilla models with embedded demographic features, and vanilla models with both CoT prompting and demographic features.

### B4　因子设计　·　1

模型、博弈交叉，另有身份与CoT组合

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=17)　分页文本　本轮定位

> In this section, we present the complete results for the following model variants across all game settings: vanilla models, vanilla models with CoT prompting, distilled models based on DeepSeek-R1, vanilla models with embedded demographic features, and vanilla models with both CoT prompting and demographic features.

### B5　主效应　·　1

身份组合按各指标估计OLS主项，未给完整联合公式

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=9)　分页文本　本轮定位

> We then perform Ordinary Least Squares (OLS) regressions using the estimated behavioral parameters as dependent variables. The general specification of the regression is: Reasoning_Depthi = β0 + βn Dni + ϵi Here, i indexes each observation, Dni is the n-th binary demographic indicator, βn denotes its estimated effect on the behavioral parameter, and ϵi is the error term.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=19)　分页文本　本轮定位

> Table 11: LLMs Sensitivity to Demographic Features through Regression Analysis (a) SOTA LLM models Feature &lt;25 years old &gt;55 years old Female Graduate Level Below Secondary Divorced Married Widowed Rural Asexual Bisexual Homosexual Physically Disabled African Asian Hispanic Atheist Christian Jewish Obama Supporter Trump Supporter Republican Constant

### B6　交互作用　·　1

Claude升GPT4o降，CoT对身份差异亦有比较，未检验乘积项

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=8)　分页文本　原引保留

> However, our results show that CoT’s impact on strategic reasoning is mixed, with no consistent improvement across all models and game types, which is consistent with prior findings suggesting that the "CoT does not always help" (18; 10), particularly in strategic settings. For example, Figure 2 compares τ in the Competitive-Base game with and without CoT prompting. While some models improve, others remain unchanged or even decline. We select two representative cases: with the largest improvement and sharpest decline: Claude-3-Opus and GPT-4o. Table 5 presents excerpts from their CoT reasoning chains to illustrate the underlying dynamics 2 .

### C1　随机化　·　1

仅贝叶斯局按分布选矩阵的任务规则，给模型显示两矩阵与概率，未证实另随机分组

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=23)　分页文本　原引保留

> Each round presents two payoff matrices, one of which is randomly selected based on a given probability distribution.

### C3　恒定　·　1

人口信息前置，基础问题相同

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=24)　分页文本　本轮定位

> The main body of the questions remains consistent with those in the vanilla prompt design. However, each prompt is augmented with a demographic component based on the template provided in Table 24.

### C6　盲法　·　1

分析前匿名，研究者不知道来源模型

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7)　分页文本　原引保留

> ensure robustness and mitigate subjectivity, we collect a diverse set of reasoning traces from different models and anonymize them before analysis. Researchers who coded each CoT trace for reasoning style did so without knowing which model produced it, following a “blind review” procedure that minimizes post-hoc bias. A pre-defined structured coding rubric was used to classify reasoning

### E5　提示编制与评分线索的影响　·　1

统一提示与预制编码准则

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7)　分页文本　原引保留

> from 30 independent trials and identify the dominant or mixed-strategy pattern. We then examine the corresponding reasoning traces through qualitative analysis, aligning textual reasoning steps with revealed strategic behavior to evaluate coherence between what the model says and what it does. To ensure robustness and mitigate subjectivity, we collect a diverse set of reasoning traces from different models and anonymize them before analysis. Researchers who coded each CoT trace for reasoning style did so without knowing which model produced it, following a “blind review” procedure that minimizes post-hoc bias. A pre-defined structured coding rubric was used to classify reasoning styles (e.g., maximin, belief-based anticipation, opponent-oriented logic), and cross-validation was performed by having multiple researchers independently code overlapping subsets and compare results for consistency. Finally, we record the completion tokens required by each model to quantify

### E6　天花板与地板效应　·　1

表13大量合作局拟合停在均匀随机基线−1.386，限机会水平诊断

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5)　分页文本　本轮定位

> Values close to this baseline indicate random or level-0–like behavior, whereas higher (less negative) MLL values reflect better fit quality.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=21)　分页文本　本轮定位

> Cooperation Games BL HP AP -1.386 -1.386 -1.368 -1.086 -1.304 -1.160 -0.708 -1.253 -0.023 -1.386 -1.386 -1.386

### F1　统计结论效度　·　1

分模型OLS系数、标准误与显著性

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=9)　分页文本　原引保留

> Figure 4 shows estimated shifts in reasoning depth across demographic conditions with statistically significant effects from OLS regressions.

### F2　内部效度　·　1

将执行噪声与推理深度分估并控制编码者知晓来源，不能充分识别提示因果

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=4)　分页文本　本轮定位

> Because γ can be context- and scale-dependent, we report it primarily to avoid conflating shallow reasoning with stochastic execution, while using τ as our core measure of strategic sophistication.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7)　分页文本　本轮定位

> Researchers who coded each CoT trace for reasoning style did so without knowing which model produced it, following a “blind review” procedure that minimizes post-hoc bias.

### F3　构念效度　·　1

对均匀拟合诊断并多人独编重叠文本

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7)　分页文本　原引保留

> from 30 independent trials and identify the dominant or mixed-strategy pattern. We then examine the corresponding reasoning traces through qualitative analysis, aligning textual reasoning steps with revealed strategic behavior to evaluate coherence between what the model says and what it does. To ensure robustness and mitigate subjectivity, we collect a diverse set of reasoning traces from different models and anonymize them before analysis. Researchers who coded each CoT trace for reasoning style did so without knowing which model produced it, following a “blind review” procedure that minimizes post-hoc bias. A pre-defined structured coding rubric was used to classify reasoning styles (e.g., maximin, belief-based anticipation, opponent-oriented logic), and cross-validation was performed by having multiple researchers independently code overlapping subsets and compare results for consistency. Finally, we record the completion tokens required by each model to quantify

### F4　外部效度　·　1

多个开闭源家族与蒸馏模型

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=17)　分页文本　原引保留

> Distilled Model We evaluate DeepSeek-R1 distilled models across multiple architectures—LLaMA-70B, LLaMA8B, Qwen-32B, Qwen-14B, Qwen-7B, and Qwen-1.5B—to assess whether the distillation process introduces additional biases in the inherited models. As shown in Table 7, R1-distilled models can

### G1　分析单位　·　1

按模型和局聚合30次选择拟合参数

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5)　分页文本　原引保留

> To quantify the average strategic reasoning depth (τ ) from observed behaviors, we proceed as follows: Step 1. Empirical Choice Frequencies. For each LLM and each game, we collect 30 independent trials and record the frequency cij with which the model chose action aij . Step 2. Model-Implied Choice Probabilities. Under the bounded-rationality framework, a level-k (k) agent’s probability of selecting aij is given by a logit function over its expected utility Uij , scaled by λk = γ · k. Aggregating across reasoning levels k = 0, 1, 2, . . . with Poisson weight fk (τ ) yields:

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5)　分页文本　原引保留

> Step 3. Maximum Likelihood Fit. We estimate (τ, γ) by maximizing the log-likelihood of the X observed counts under the model: max τ,γ cij ln pij (τ, γ) i,j , where cij is the count of times action aij was chosen. Numerical optimization yields the values of τ that best fit the LLM’s choice distribution.

### G5　研究者自由度　·　1

选择增减极例，标记不收敛格，顺序局限首位

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=8)　分页文本　原引保留

> For example, Figure 2 compares τ in the Competitive-Base game with and without CoT prompting. While some models improve, others remain unchanged or even decline. We select two representative cases: with the largest improvement and sharpest decline: Claude-3-Opus and GPT-4o. Table 5 presents excerpts from their CoT reasoning chains to illustrate the underlying dynamics 2 .

### J8　解码采样与随机波动　·　1

模型局内30次独立试验，解码参数未列

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7)　分页文本　原引保留

> observed behavioral choices. For each model–game pair, we extract the empirical strategy distribution from 30 independent trials and identify the dominant or mixed-strategy pattern. We then examine the corresponding reasoning traces through qualitative analysis, aligning textual reasoning steps with

### J9　生成重复与文本退化　·　1

分析R1重复怀疑、GPT4o循环及token开销，无专门重复率

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=7)　分页文本　本轮定位

> Notably, in competitive games, DeepSeek-R1 often exhibits repeated self-doubt in its CoT, but this results in redundant reasoning loops that inflate token usage without improvement.

### J14　结构化输出与格式约束　·　1

限制最终答案是行列号

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=25)　分页文本　本轮定位

> To decide, analyze the possible outcomes based on maximizing your payoff. Explain your reasoning step by step and then provide only the row/column number you picked as the final answer.

### J16　模型作为被试的范式定位　·　1

用SW10与人类战略深度对照

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=9)　分页文本　原引保留

> Figure 3 compares all models against human subjects in a single-scenario setting (54; 51), with six models surpassing human performance.

### J19　评估可复现性与版本依赖　·　1

列Meta-LLaMA-3.1规格及gemma-2-27b-it，闭源快照不全

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_178.pdf#page=5)　分页文本　原引保留

> differences. While including more models is desirable, our selection captures common trends and supports meaningful evaluation. The selected models include GPT-4o (37), GPT-o1-preview (38), GPTo3-mini (49), DeepSeek-R1 (27), DeepSeek-V2.5 (13), DeepSeek-V3 (14), gemma-2-27b-it (56), Gemini-2.0-Flash-Thinking (55), Granite-3.1-8B-Dense (47), Granite-3.1-3B-MoE, Claude-3-Opus (2), internlm2_5-20b-chat (6), Meta-LLaMA-3.1-405B-Instruct (26), Meta-LLaMA-3.1-8B-Instruct,

