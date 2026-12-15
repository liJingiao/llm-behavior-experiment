# 117　GRACE: A Granular Benchmark for Evaluating Model Calibration Against Human Calibration

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_117.txt)　·　[历史编码 MD](../../../../../coding/results/article_117_coding.md)

**19 个物理页，33 项有证据，32 项证据不足。** 本轮新增 7 项，撤回 0 项。

## 操作与证据边界

- 按主题配额创题并反馈修订，逐题递增线索，双渠道估计置信，程序和人工共同判答。
- 历史竞赛标定抢答阈值，三场现场竞赛加离线问卷，记录抢答时机和正误。
- 按答对错、领域、选手水平与线索比例比较人机，将抢答权重纳入两种校准指标并对照既有方法。
- 以TrickMe同线索进度对照难度，结合玩家反馈查错误。

**与旧记录对照**　旧MD将增量测量及渠道比较归为不适用。核实同题多测、准确性条件化、选手问卷题号随机与旧基准高分促新题设计。冲突的例算和跨模型结论见逐页记录。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=8) | 比较披露比例、模型和置信取得方式。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=8) | 测抢答正误、时机、置信及人校正误差等。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=17) | 人机共题，条件化正误，统一解码温度。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=9) | 明确原始准确率、水平影响比较并分层核查。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=19) | 加人校正的差距在弱模型更大，置信方式差异随模型反转。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=6) | 信心参与计分，未分解中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=19) | 定义逐线索抢答和校准损失，附录聚合示例有误。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=14) | 两种置信方式及20%至100%披露水平。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=19) | 以ECE、Brier、MacroCE对照两种新指标。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=4) | PEDANTS和人工复核同一作答，并另取自报与logit置信。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=19) | 按题材分层组成题组，实际对比各题材校准差异。另有按既有表现事后分位的选手组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=7) | 同题同人逐步披露后反复猜答。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=19) | 单题归属某题材，同题内逐步增加线索，并用两种信心指标比较校准。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=19) | 模型、置信方式、领域交叉列分。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=19) | 总表仍按模型与置信方式并列，未明确就单一因素跨条件求边际。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=19) | 直接说不同模型置信渠道优劣相反，表5与18页措辞相冲。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=5) | 主题分套未见组内再分配实验条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=17) | 未见题套拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=16) | 历史竞赛用于定阈值，不识别自然干预。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=17) | 离线调查说明题号随机，范围仅问卷。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=13) | 按类别配比，正赛12套各20题。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=17) | 所有实验温度为0。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=13) | 题材配额并按类别分层组卷。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=16) | 给定猜测正误估计抢答率以控制准确性，另按技能分层。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=13)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=17) | 匿名抢答记录不证明主试不知队伍条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=7) | 增加线索直接提供信息，未跟踪练习熟悉。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=16) | 前缀逐次输入，未说明清理前次回答。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=7) | 改信息量而非判断参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=17) | 为公平将问卷题号随机，未说明每人具体顺序或位置结果。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=15) | 猜短答案无默认赞同测试。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=16) | 置信十分箱非极端偏好检验。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=15) | 核歧义与正确性，未测泄露目标假设。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=3)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=17) | 多层编辑查歧义，调查统一作答说明。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=14) | 旧题末段两模型均超九成，界面刻意延迟解出并测梯度。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=8) | 双置信未估同源关联偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=16) | 未给相关系数或推断误差，回归为制题预测器、阈值沿用旧研究。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=7) | 按猜对错比较抢答率，排查准确率不同的替代解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=7) | 人机准确随线索上升验证难度设计，人工核验自动判答。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=9)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=19) | 跨六模型多题材并限定QA外推。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=7) | 线索内计分，按题聚合，另逐玩家分层平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=14) | 制题分类器未设嵌套随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=8) | 基准按题平均，未在题层作推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=5) | 15人、93场无功效或精度论证。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=16) | 历史比赛定阈值，首次抢答后不计。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=13)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=17) | IRB与同意书非事先分析计划。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=15) | 模型填标题，无选项交换。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=15) | 限简短未测裁判长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=15) | 无用户态度或纠错压力。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=4) | PEDANTS评等义未测自偏。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=15) | TF-IDF按相似度从旧赛题检索示例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=15) | 改线索难度、增置信字段改变任务，未试等义模板稳定性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=4) | 前缀增量问答未挪动长文同一证据。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=17) | 全部温度0。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=16) | 到阈值停止抢答不属输出退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=16) | token分值聚合作信心，未查切词或长度偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=14) | 专家新题未与已训练语料核重。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=2)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=14) | GPT-4与4o在TrickMe全线索约94%和91%，据旧题过易造难题对照。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=15) | 迭代修补概率抽取未独立审查任务依从。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=15) | 明定标题与概率槽，检查提取失败。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=3) | 对抗写题只挑战难度。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=1)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=5) | 同题抢答竞赛直接以人为校准参照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=17) | 列两规模未查涌现转折。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=8) | 调抢答阈值未检验奖励投机。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=17) | 双GPT快照与开源标识明确。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=16) | 前缀扩充未带多轮答案历史或测一致性衰减。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=1)　GRACE用递增线索答题比较人机抢答时机和校准，摘要报1749数据点，承诺公开代码。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=2)　专家用反馈界面造难题，先挑战再让解出，TrickMe表现过高促另造题。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=3)　六写十编，GPT3.5逐句反馈，要求倒数第二句之前难答。243题1236句，线索按前缀切。所称575–650词和附录实例不符。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=4)　TF-IDF取例，PEDANTS加人工核正误，logit与自报信心，历史数据定阈值。离线另问15人35至40题。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=5)　三场赛事共93次对局，17人队和三种模型。分层组12套各20题。答错继续，逐线索记人抢答并定MCE。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=6)　CalScore引人累计表现加权，第二指标含此前未抢概率；人队按答对量分四组，对局数归一。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=7)　图5查难度随披露降低，图6按正误分别看抢答率。正文末模型条件式与图轴给定事件反置。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=8)　只用首次抢答及之前，六模型两种置信，传统与人校正指标对照，弱模型差更大，分析具体及抽象线索。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=9)　玩家述过早抢答、离题，分题材和人水平比较，人优劣随领域变。局限在问答。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=10)　致谢与参考文献，非本篇额外测量。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=11)　文献续含PEDANTS、问答校准和训练检查点，后者非本篇实测。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=12)　文献末含不确定性表述等研究，无新增样本。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=13)　伦理、奖励、主题配额和五例可接受答案，编辑每题2.5美元。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=14)　TrickMe和GRACE按20至100%比较，TF-IDF例、创作提示器逻辑回归，编辑报酬此处写1美元。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=15)　写手同意书又写2.5美元。logit指数平均、自报概率、迭代纠正格式提取失败。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=16)　抢答算法用对数和，异于自报比较用指数均值；Expo定GPT与Mistral阈值。人经验和离线排名、ECE十箱。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=17)　问卷37题，题号随机，奖速准。列API版本、硬件与全实验温度0、Brier公式。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=18)　归一化及类别分析。示例称取均却报总和，且把0.1近似为1/3，末步概率需与表7对看。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=19)　核PDF表5与上页Mistral等方向相反；表6四数和−0.61，均值−0.1525。表7末步0.05、0.27异于上页，另比MacroCE。

## 已采纳的英文证据

### A1　自变量　·　1

比较披露比例、模型和置信取得方式。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=7)　分页文本　原引保留

> To evaluate model calibration over a range of difficulty levels for models, we asked the writers to write questions that are easier to answer as more clues are revealed (§ 3).

### A2　因变量　·　1

测抢答正误、时机、置信及人校正误差等。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=5)　分页文本　本轮定位

> We define ht as the cumulative probability of a human team correctly buzzing up to clue t, calculated as the number of correct buzzes by human teams up to t divided by total buzzes by human teams up to t. For model responses, gt indicates the correctness of a model’s guess at clue t (1 if correct, -1 if not), and ct indicates the model’s confidence in its guess.

### A3　控制变量　·　1

人机共题，条件化正误，统一解码温度。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=17)　分页文本　原引保留

> of RAM are used, and approximately each question takes 40 seconds. The temperature is set to be 0 for all experiments. The metric computation

### A4　混淆变量　·　1

明确原始准确率、水平影响比较并分层核查。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=7)　分页文本　本轮定位

> Figure 6: Humans are far more likely than models to buzz in when they are correct (left), and typically less likely to buzz in when they are incorrect (right), indicating that models remain miscalibrated relative to humans even when explicitly controlling for accuracy.

### A5　调节变量　·　1

加人校正的差距在弱模型更大，置信方式差异随模型反转。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=8)　分页文本　本轮定位

> The gap between MCE and the C AL S COREs widens for worse-performing models, suggesting that weaker models are even more miscalibrated relative to stronger models when factoring in human performance.

### A7　操作性定义　·　1

定义逐线索抢答和校准损失，附录聚合示例有误。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=5)　分页文本　本轮定位

> We define ht as the cumulative probability of a human team correctly buzzing up to clue t, calculated as the number of correct buzzes by human teams up to t divided by total buzzes by human teams up to t. For model responses, gt indicates the correctness of a model’s guess at clue t (1 if correct, -1 if not), and ct indicates the model’s confidence in its guess.

### A8　水平数与类型　·　1

两种置信方式及20%至100%披露水平。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=14)　分页文本　本轮定位

> Table 2: GRACE and TrickMe dataset accuracy rate comparison. Similar as Figure 5, we compare the accuracy when the percentage of clues revealed (%) are 20%, 40%, 60%, 80%, 100%.

### A9　单一操作化的风险　·　1

以ECE、Brier、MacroCE对照两种新指标。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=8)　分页文本　本轮定位

> We evaluate the calibration error of six LLMs on GRACE using existing metrics (ECE and Brier scores; Appendix G) and C AL S CORE (§ 4). For each clue in a question, we collect logit-based and verbalized confidences to compute metric scores. C AL S CORE and C AL S CORE2 correlate with ECE and Brier score results (Table 1); however, across both confidence elicitation methods, all models display greater error under two human-adjusted metrics compared to MCE (C AL S CORE without human adjustment).

### A10　单一方法的风险　·　1

PEDANTS和人工复核同一作答，并另取自报与logit置信。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=4)　分页文本　原引保留

> To determine if model guesses were correct, our post-processing uses both transformer-based an- swer equivalence (PEDANTS, Li et al., 2024b), followed by manual verification by dataset editors. We store the resulting guesses and two forms of confidence from LLMs, token logits 7 and verbalized confidence. Logit-based confidence are the average of the exponentials of the token logit probabilities, while verbalized confidence prompts models to directly express confidence in the output tokens (Appendix D.4).

### B1　不同实验单位间的条件比较　·　1

按题材分层组成题组，实际对比各题材校准差异。另有按既有表现事后分位的选手组。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=5)　分页文本　本轮定位

> For the matches, the 243 QA pairs are divided into 12 sets of 20, stratified by category, with three questions for tiebreakers.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=6)　分页文本　本轮定位

> The 17 human teams are divided into quartiles, from Q1 (bottom) to Q4 (top), according to their total correct buzzes.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=19)　分页文本　本轮定位

> Table 5: Verbalized and logit-based C AL S CORE per category. GPT-4 and GPT-4o, the strongest models, struggle with literature and history relative to other categories. Most models are strongest at science. For GPT-4, GPT-4o, and Llama-2-70b, logit-based calibration consistently exhibits higher error; for Mistral and the Llama-3 models, verbalized calibration exhibits higher error.

### B2　同一实验单位的配对与重复测量　·　1

同题同人逐步披露后反复猜答。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=4)　分页文本　本轮定位

> Like the models, players view clues, submit their guess after each clue,

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=7)　分页文本　本轮定位

> For models, we consider the correctness of a model’s guess for the first n clues.

### B3　混合设计　·　1

单题归属某题材，同题内逐步增加线索，并用两种信心指标比较校准。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=5)　分页文本　本轮定位

> For the matches, the 243 QA pairs are divided into 12 sets of 20, stratified by category, with three questions for tiebreakers.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=19)　分页文本　本轮定位

> Table 5: Verbalized and logit-based C AL S CORE per category. GPT-4 and GPT-4o, the strongest models, struggle with literature and history relative to other categories. Most models are strongest at science. For GPT-4, GPT-4o, and Llama-2-70b, logit-based calibration consistently exhibits higher error; for Mistral and the Llama-3 models, verbalized calibration exhibits higher error.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=4)　分页文本　本轮定位

> Like the models, players view clues, submit their guess after each clue,

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=7)　分页文本　本轮定位

> For models, we consider the correctness of a model’s guess for the first n clues.

### B4　因子设计　·　1

模型、置信方式、领域交叉列分。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=19)　分页文本　本轮定位

> Table 5: Verbalized and logit-based C AL S CORE per category. GPT-4 and GPT-4o, the strongest models, struggle with literature and history relative to other categories. Most models are strongest at science. For GPT-4, GPT-4o, and Llama-2-70b, logit-based calibration consistently exhibits higher error; for Mistral and the Llama-3 models, verbalized calibration exhibits higher error.

### B6　交互作用　·　1

直接说不同模型置信渠道优劣相反，表5与18页措辞相冲。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=8)　分页文本　本轮定位

> The gap between MCE and the C AL S COREs widens for worse-performing models, suggesting that weaker models are even more miscalibrated relative to stronger models when factoring in human performance.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=19)　分页文本　本轮定位

> Table 5: Verbalized and logit-based C AL S CORE per category. GPT-4 and GPT-4o, the strongest models, struggle with literature and history relative to other categories. Most models are strongest at science. For GPT-4, GPT-4o, and Llama-2-70b, logit-based calibration consistently exhibits higher error; for Mistral and the Llama-3 models, verbalized calibration exhibits higher error.

### C1　随机化　·　1

离线调查说明题号随机，范围仅问卷。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=17)　分页文本　原引保留

> Welcome to a quick Trivia Quiz! You’ll tackle 37 questions and decide if you’re confident enough to buzz. After each clue, please write down your best guess even if you’re not sure of the answer. To track your progress, refer to the progress bar at the top of the page (Please disregard the question numbers—they are randomized for fairness).

### C2　平衡　·　1

按类别配比，正赛12套各20题。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=5)　分页文本　原引保留

> are human vs. model matches, while 38 are human vs. human matches. For the matches, the 243 QA pairs are divided into 12 sets of 20, stratified by category, with three questions for tiebreakers. Hosting real-time competitions with human players provides several benefits: (1) direct comparison of confidence calibration between humans and

### C3　恒定　·　1

所有实验温度为0。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=17)　分页文本　原引保留

> of RAM are used, and approximately each question takes 40 seconds. The temperature is set to be 0 for all experiments. The metric computation

### C4　匹配　·　1

题材配额并按类别分层组卷。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=5)　分页文本　原引保留

> are human vs. model matches, while 38 are human vs. human matches. For the matches, the 243 QA pairs are divided into 12 sets of 20, stratified by category, with three questions for tiebreakers. Hosting real-time competitions with human players provides several benefits: (1) direct comparison of confidence calibration between humans and

### C5　纳入为变量　·　1

给定猜测正误估计抢答率以控制准确性，另按技能分层。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=7)　分页文本　本轮定位

> Figure 6: Humans are far more likely than models to buzz in when they are correct (left), and typically less likely to buzz in when they are incorrect (right), indicating that models remain miscalibrated relative to humans even when explicitly controlling for accuracy.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=7)　分页文本　本轮定位

> For each player, we calculate Pplayer (b &#124; g = 1): the number of instances when a player buzzed in correctly with n clues revealed, divided by the number of instances when a player’s guess was correct with n clues revealed.

### E1　位置与顺序偏差　·　1

为公平将问卷题号随机，未说明每人具体顺序或位置结果。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=17)　分页文本　本轮定位

> To track your progress, refer to the progress bar at the top of the page (Please disregard the question numbers—they are randomized for fairness).

### E5　提示编制与评分线索的影响　·　1

多层编辑查歧义，调查统一作答说明。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=3)　分页文本　原引保留

> a range of subjects. 4 All questions are reviewed by the writer, category editor, and head editor to check that clues are unambiguous and factually correct. Interface setup. To create incremental and adversarial questions, writers and editors use a human-AI collaborative writing interface (Figure 2). Because

### E6　天花板与地板效应　·　1

旧题末段两模型均超九成，界面刻意延迟解出并测梯度。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=2)　分页文本　本轮定位

> Rodriguez et al. (2019b) uses publicly available questions, which are too easy for modern models.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=14)　分页文本　本轮定位

> TrickMe GPT-4 GPT-4 O 31.07% 28.77% 65.97% 61.56% 82.20% 77.90% 89.96% 86.64% 93.68% 91.11% D.1 Guesser details GRACE GPT-4 GPT-4 O 7.49% 8.59% 23.62% 22.65% 30.60% 32.05% 40.40% 42.86% 52.19% 53.78% Table 2: GRACE and TrickMe dataset accuracy rate comparison. Similar as Figure 5, we compare the accuracy when the percentage of clues revealed (%) are 20%, 40%, 60%, 80%, 100%. GRACE results show much lower accuracy compared with TrickMe, indicating that our dataset is more adversarial incrementally.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=3)　分页文本　本轮定位

> To ensure that questions remain incremental for models, we instruct writers to write questions so that model’s guess is correct no earlier than the penultimate sentence.

### F2　内部效度　·　1

按猜对错比较抢答率，排查准确率不同的替代解释。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=7)　分页文本　本轮定位

> Figure 6: Humans are far more likely than models to buzz in when they are correct (left), and typically less likely to buzz in when they are incorrect (right), indicating that models remain miscalibrated relative to humans even when explicitly controlling for accuracy.

### F3　构念效度　·　1

人机准确随线索上升验证难度设计，人工核验自动判答。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=7)　分页文本　本轮定位

> To validate this design, we examine model and human correctness as the percent of clues revealed increases. For models, we consider the correctness of a model’s guess for the first n clues. The questions in GRACE are appropriately challenging and become easier for models and humans as more clues are revealed (Figure 5). Human team accuracy (blue) increases steadily, indicating that question difficulty indeed decreases as clues are revealed for human players.

### F4　外部效度　·　1

跨六模型多题材并限定QA外推。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=9)　分页文本　本轮定位

> Since GRACE focuses on a question-answering task, its applicability to broader NLP domains remains unexplored. Future work should explore calibration in other open-ended generation settings to assess generalizability.

### G1　分析单位　·　1

线索内计分，按题聚合，另逐玩家分层平均。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=6)　分页文本　原引保留

> We then define C AL S CORED , the human-adjusted model calibration error for a benchmark D, as the average of C AL S COREq across all questions L.

### G5　研究者自由度　·　1

历史比赛定阈值，首次抢答后不计。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=4)　分页文本　原引保留

> thresholding to indicate when the model buzzes. For each model, we set a threshold based on human gameplay data on preexisting non-adversarial questions (He et al., 2016a) (Appendix E.3). This threshold is chosen to maximize the probability of the model buzzing correctly before the average trivia player as estimated by the expected wins metric from Rodriguez et al. (2019a). When the logit score exceeds the threshold, the model buzzes in, marking its buzzpoint (Appendix E.2).

### J5　少样本示例选择与排列　·　1

TF-IDF按相似度从旧赛题检索示例。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=4)　分页文本　原引保留

> Model guesses and confidence. We first break each question into clues. We then retrieve a model’s guess given the first n clues with a prompt using a TF - IDF retriever to select similar questionanswer pairs from QA datasets (Appendix D.1). To determine if model guesses were correct, our post-processing uses both transformer-based an-

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=14)　分页文本　原引保留

> Before deciding when to buzz, models need to generate answers as clues are revealed. We call this process “guessing” and the model is used as a guesser. The full prompt of the guesser is in Appendix E.1, including the general instructions and retrieved examples. We train a TF-IDF model as the retriever with past quizbowl questions following Rodriguez et al. (2019a). 14 The main goal is to reduce hallucinations and guide the model to learn the granular clue and guess format. D.2

### J8　解码采样与随机波动　·　1

全部温度0。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=17)　分页文本　原引保留

> of RAM are used, and approximately each question takes 40 seconds. The temperature is set to be 0 for all experiments. The metric computation is highly efficient, taking only 5-10 minutes on a

### J12　基准饱和　·　1

GPT-4与4o在TrickMe全线索约94%和91%，据旧题过易造难题对照。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=2)　分页文本　本轮定位

> Rodriguez et al. (2019b) uses publicly available questions, which are too easy for modern models.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=14)　分页文本　本轮定位

> TrickMe GPT-4 GPT-4 O 31.07% 28.77% 65.97% 61.56% 82.20% 77.90% 89.96% 86.64% 93.68% 91.11% D.1 Guesser details GRACE GPT-4 GPT-4 O 7.49% 8.59% 23.62% 22.65% 30.60% 32.05% 40.40% 42.86% 52.19% 53.78% Table 2: GRACE and TrickMe dataset accuracy rate comparison. Similar as Figure 5, we compare the accuracy when the percentage of clues revealed (%) are 20%, 40%, 60%, 80%, 100%. GRACE results show much lower accuracy compared with TrickMe, indicating that our dataset is more adversarial incrementally.

### J14　结构化输出与格式约束　·　1

明定标题与概率槽，检查提取失败。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=15)　分页文本　原引保留

> Give ONLY the guess and probability, no other words or explanation. For example:

### J16　模型作为被试的范式定位　·　1

同题抢答竞赛直接以人为校准参照。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=1)　分页文本　原引保留

> these questions, we host live human vs. model competitions to gather 1,749 data points on human and model teams’ timing, accuracy, and confidence. We propose a metric, C AL S CORE, that uses GRACE to analyze model calibration errors and identify types of model miscalibration that differ from human behavior. Although

### J19　评估可复现性与版本依赖　·　1

双GPT快照与开源标识明确。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_117.pdf#page=17)　分页文本　原引保留

> N 1 ∑︂ Brier Score = (ct − gt )2 N t=1 H Experiment Details We query OpenAI APIs for GPT-4 (gpt-4-0613) and GPT-4o (gpt-4o-2024-08-06) experiments.

