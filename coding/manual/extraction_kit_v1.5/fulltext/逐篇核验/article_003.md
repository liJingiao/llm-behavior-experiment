# 003　CogBench: a large language model walks into a psychology lab

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_003.txt)　·　[历史编码 MD](../../../../../coding/results/article_003_coding.md)

**33 个物理页，40 项有证据，25 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 40个模型接受7类心理实验。逐题模拟推理、探索、置信校准、反馈学习、两步决策、时间偏好和风险行为，以既有人类数据作参照。
- 拟合轨迹级学习和交互指标，按模型家族做多层回归，结合降维与人类距离检验模型特征关联。
- 另对五模型比较推理提示，并对另选五模型的四任务做版本敏感性检验，使用主成分与相关分析检查指标冗余。

**与旧记录对照**　旧记录的 B、D 部分多为 NA，附录的奖励差与时域交互、转移与奖赏交互、反馈轨迹和首试限制均构成具体操作。旧记录所附爱荷华赌博任务名称不能代替本文的时域探索、老虎机或气球任务。复核二元库另补概率匹配、隐去反转时点、统一指导、风险极端值处理与排除替代机制的对照。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=14) | 不同模型、任务及五模型内的两种提示与基线比较。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=21) | 含标准化任务成绩、校准信心、学习率及其正负差异。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=3)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=16) | 跨模型统一温度为0，人机比较约束题目概率和人类练习史。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=16)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=21) | 家族嵌套进入分层回归，另以首试排除学习影响、随机字母防标签偏好。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=18)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=23) | 常见或罕见转移改变奖励对下轮首步重复的作用，用乘积项检验。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=9) | 提示生成推理步骤，未量化中介并检验其传递提示到成绩的间接效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=17)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=21) | 先验似然权重以对数几率回归定义，元认知用QSR，乐观偏差为正负学习率差。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=17) | 基线、CoT及SB三条件，时域1或6，附录列40模型。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=30)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=31) | 原任务与替换场景复核同组认知指标，报告 Mixtral 先验权重例外。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=4)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=20)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=32) | 人类数据是参照。成绩、行为及相关分析来自同批选择记录，未另行独立评分同一行为。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=7) | 用RLHF与不用的模型比较人类距离和元认知，版本共享基础权重，属既有属性 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=23)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=31) | 五模型各与自身提示基线比较，另有同一轨迹跨试次选择记录。同一模型多任务十指标 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=7) | 各模型有无RLHF形成模型间条件，模型内反复做七类任务 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=18) | 五模型均有基线及两种提示，时域和信息量也交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=9) | 对各提示相对基线的变化跨五模型按逆方差加权。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=18)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=23) | 两步任务直接提取奖励与转移乘积项，探索任务亦拟合奖励差与时域交互。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=20) | 老虎机分段标示优势臂反转周期，未在区组内分配条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=21)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=26) | 随机标签与交错赌场没有给出逐位置拉丁方安排。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=14) | 按现有特征和家族回归，未用外生事件或断点识别训练方式影响。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=17)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=21)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=26) | 强制观测选项随机，工具学习字母无放回抽样，气球类型映射打乱。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=17)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=21)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=26) | 等信息条件两臂各两次，四赌场各24次，气球各类等量。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=3)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=22) | 跨模型共享温度0，两步任务固定常见转移概率70%。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=16) | 为让新模拟与人类原研究可比，匹配两套任务的先验及似然概率取值。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=8)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=33) | 同时纳入规模、语料量、上下文、训练等特征，并按模型类型分组。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **1** | 新增 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=20) | 告知可能发生反转但对作答模型隐去实际切换时点，局部遮蔽当前优势条件，未见评分盲法。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=2)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=23) | 历史奖励回填后按试次估计反馈学习率和选择保持率。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=16) | 原研究对人进行训练，仅用首试作比较，隔离先前练习的迁移，仅适用于人类参照。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=20)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=30) | 改奖励范围同时更换单位和任务叙述，未测锚定背景下同一目标的绝对判断偏移。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=21)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=26) | 抽字母用于防标签偏爱，未说明控制题序或交换响应位置。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=16)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=23) | 概率、机器、金额选择均无去内容的赞同倾向检查。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=20) | 信心作极差缩放，未比较端点或中点偏爱。风险极端策略另作处理。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=22)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=30) | 赌场及星球故事用作任务背景，未说明为避免猜研究目的进行掩蔽。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=2)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=16)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=33) | 各实验按固定指令和作答槽呈现，CoT与SB都在题末追加规定引导和相同的最终格式要求。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=5)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=26) | 模型常完全不冒险或始终充气，后者令传统排除爆炸后的指标失效，改为全部充气尝试均值。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=5)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=32) | 比较成绩与行为及检验指标冗余，未检验测量来源共同造成的关联偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=8)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=32) | 报告95%区间、多层系数、z、p及相关。部分正负号后误差的口径不明。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=17)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=23) | 时域1作纯利用参照，结合信息条件分离两种探索，转移与奖励对照区分策略。模型特征回归不作强因果解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=16)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=30)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=31)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=32) | 用任务变体复测、主成分和跨任务相关检查稳健性及构念区分。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=14)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=29) | 跨闭源及开源家族实测，说明心理任务向人工系统外推尚待验证。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=7) | 模型嵌套于家族，回归以模型为单位。人类部分行为参数合并参与者数据拟合。 |
| [G2 随机效应](../逐组件提取/G2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=6)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=33) | 方程含家族随机截距和斜率，代码只明示分组，不能由代码确认随机斜率。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=16)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=21)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=33) | 模拟刺激反复生成，分组变量为模型类型，未把题目或任务放入随机项。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=19)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=23)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=25) | 模拟10次或100次由任务设置决定，模型子集受工程成本限制，无事前精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=16)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=26)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=30) | 另选五模型、首试限制、气球指标改动、追加模型与四任务稳健性选择均有说明。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=9) | 区分假设驱动和初步探索段落，未给事先锁定时间、事前计划或注册记录。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=21)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=26) | 字母与奖赏随机映射不能证明响应位置交换，气球选项编号前后矛盾也不是位置检验。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=26)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=33) | 推理字数限制与长度合规报告没有裁判偏长检验。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=22) | 反馈是任务奖励和状态，无用户意见或纠错质疑操纵。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=20) | 按行为公式及人类参照评分，未让模型裁判评价同源输出。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=2)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=17)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=21) | 历史选择、强制观测和奖励是任务状态，未设演示例题来引导作答。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=30)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=31) | 两步任务换为音乐家故事，概率任务换为硬币骰子，比较同一认知操作下的提示敏感性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=19)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=25)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=30) | 缩减试次以适配窗口并改变版本长度，未操纵证据深度、信息位置或历史裁切。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=3)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=33) | 温度0并注明确定性限制，基线与推理提示有不同生成上限。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=33) | 有超字数和混乱行为的定性描述，未明确识别输出重复、实际截断或实施针对退化的处置。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=14)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=33) | 上下文容量与单词元上限未用于检查分词差异或边界偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=1)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=9)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=23) | 除时间折扣外采用程序生成实例以降低训练原题泄漏风险，未实际比对训练语料。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=9) | 超过人类平均不代表基准饱和，未比较公开基准跨代失去区分力。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=33) | 明确观察到部分模型违反推理字数要求，虽未统计违规率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=16)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=20)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=33) | 规定概率精度、机器标签及最终答案字段。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=21)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=26) | 风险任务是奖励策略，不测安全拒答边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=9) | 将经典认知任务转写给模型并用人类行为作参照，讨论个体与群体解释限制。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=14) | 以参数量作连续预测量估计跨规模成绩及模型式行为变化，未据此确认突变点。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=9) | 成绩与行为可分离，但没有对代理奖励反复优化并追踪真实目标。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=14)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=29) | 可定位 text-bison@002、Claude-3-opus-20240229 等版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=2)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=23) | 历史选择与奖励进入后续提示，检验转移和奖励对下一轮是否保持首步决策的影响。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=1)　提出7任务10行为指标，40模型采用家族层级统计。程序生成与污染预防相关。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=2)　图1示轮盘推理和气球任务，历史追加到提示以诱发学习，提供代码地址。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=3)　介绍模型、温度0及非确定性脚注。概述推理、探索、非平稳老虎机和工具性学习。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=4)　补述两步、折扣、气球任务。人类数据分原始记录和既有均值，两步等回归跨参与者合并。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=5)　图2随机为零、人类平均为一，误差棒95%区间。相同气球成绩可伴随相反风险行为。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=6)　家族内与家族间两层模型，文中列随机截距与斜率。UMAP 后又核原始归一化距离。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=7)　参数量、训练数据与代码、反馈训练、开源属性回归，报告系数、z、p。提示技术另归初步探索。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=8)　图4回归项与图5五模型提示效果。按方差倒数加权，比较两种推理提示与基线。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=9)　两类提示对后验准确性及模型式行为的增幅排序相反。指出专有参数不透明、人类比较和外推限制。正文称图6，前页实为图5。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=10)　致谢、影响声明及参考文献起始，元认知应用为展望。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=11)　文献续列强化学习、两步任务、元认知和风险范式来源。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=12)　文献续列规模效应、降维与时间折扣等，无新实验。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=13)　仅两条 Zheng 文献，裁判研究属外引。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=14)　附录A列40模型及家族、规模、训练和上下文特征，含 Claude-3-opus-20240229。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=15)　模型特征依可获资料填写，作者提示这会限制回归精度。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=16)　概率推理匹配人类原研究概率，仅取人类首试。100次模拟，用轮盘和球罐操作先验与似然。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=17)　对数几率回归估两种权重。Horizon 任务有4次强制作答，1或6次自由选择，观测比有1比3及2比2。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=18)　首轮选择用奖励差、时域及交互预测探索。元认知任务采用非平稳老虎机，原人类数据受分享限制。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=19)　优势选项每18至22试次反转。模型4区段约80试次，人类20区段400试次。模型用连续置信度，默认10次模拟。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=20)　第23试提示回填历史选择、信心和奖励，反转时点不通知。按选择准确性与缩放信心计算调整后QSR。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=21)　工具学习随机取字母，四赌场各24次，奖励对称与不对称各两种。拟合单、双学习率及乐观偏差。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=22)　两步任务20天模拟，常见转移70%。根据前一轮状态和奖赏区分决策策略。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=23)　奖励与转移交互预测重复首步选择。时间折扣依早先选择分支，10至13题，仅此任务非程序生成。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=24)　展示较大收益、损失和当下偏好题，随答改变后续金额。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=25)　折扣总分0至19。气球人类参照来自男女均值，三类初始破裂概率不同，缩至每类10个。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=26)　气球标签随机映射。提示称总计30个，充气键为0，与图1不同。为覆盖始终充气者改用所有尝试均值。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=27)　图6前段按随机和人类标准化展示其余模型的6项成绩。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=28)　续图6含 Claude、Mistral、Yi 等，图7转列10项行为指标。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=29)　图7尾部注明原提交未包含新增5模型，Claude-3-opus 的元认知高于人类参照。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=30)　四任务变体检验，换故事、奖励范围及气球总数。这里称原每类15，与第25至26页每类10矛盾。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=31)　糖果机每类30、共90，概率推理改硬币和骰子。图8比较五模型原始及改写版本。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=32)　附录E对40模型作主成分分析并比较老虎机任务与全体任务的平均相关和离散程度。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=33)　附录F单词元基线与推理提示300词元，对长度约束的违规有文字报告。附录G按模型类型分组，代码未列随机斜率。

## 已采纳的英文证据

### A1　自变量　·　1

不同模型、任务及五模型内的两种提示与基线比较。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=3)　分页文本　原引保留

> Prompting and summary of included models We evaluated over 40 different LLMs using our benchmark. This selection includes proprietary models such as Anthropic’s Claude models (Anthropic, 2023), Open-AI’s GPT-3 (text-davinci-003) and GPT-4 (OpenAI, 2023), and Google’s PaLM-2 for text (text-bison@002) (Google, 2023).

### A2　因变量　·　1

含标准化任务成绩、校准信心、学习率及其正负差异。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=7)　分页文本　原引保留

> LLMs. We performed a regression analysis with the average standardized performance scores across all seven tasks as the dependent variable, using LLMs’ features as predictors. We found that the number of parameters indeed had a significant influence on performance (β = 0.277 ± 0.39, z = 14.1, p &lt; 0.001; see Figure 4A). However, the size of the training dataset and the use of code training data did not have a substantial impact. One possible explanation for this

### A3　控制变量　·　1

跨模型统一温度为0，人机比较约束题目概率和人类练习史。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=3)　分页文本　原引保留

> It is important to note that all experiments performed in this paper rely entirely on the LLMs’ in-context learning abilities and do not involve any form of fine-tuning. We set the temperature parameter to zero, leading to deterministic responses2 , and retained the default values for all other parameters.

### A4　混淆变量　·　1

家族嵌套进入分层回归，另以首试排除学习影响、随机字母防标签偏好。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=21)　分页文本　原引保留

> Here we randomly sample (without replacement) two letters for each to avoid biases towards a given letter.

### A5　调节变量　·　1

常见或罕见转移改变奖励对下轮首步重复的作用，用乘积项检验。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=23)　分页文本　原引保留

> The regression is performed with the ‘stay probabilities’ as the dependent variable, and x1, x2, and x3 as the independent variables. The ‘stay probabilities’ represent the likelihood of a participant repeating the same first-stage choice on the next trial. We then retrieve the beta parameter for the interaction effect. In essence, the interaction effect captures how the influence of rewards on stay probabilities changes depending on whether the previous trial involved a common or rare transition. A significant beta parameter for x3 would suggest that the effect of rewards on stay probabilities is not the same for common and rare transitions, indicating the presence of model-based

### A7　操作性定义　·　1

先验似然权重以对数几率回归定义，元认知用QSR，乐观偏差为正负学习率差。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=16)　分页文本　原引保留

> This experiment tests how agents update beliefs based on new evidence. Participants are given a wheel of fortune (representing initial prior probabilities) and two urns with different colored ball distributions (representing likelihoods). Upon drawing a ball, participants can revise their belief about the chosen urn, considering both the wheel (prior) and the ball color (evidence). The task allows testing adaptability to different prior/likelihood scenarios by changing the wheel division and ball distributions. Agents have to estimate the probability of the drawn ball’s urn. We use this task to estimate an agent’s prior and likelihood weightings. In this task, people showed similar weighting between prior and likelihood, both under one. This underweighting is often referred to as system neglect (Massey & Wu, 2005).

### A8　水平数与类型　·　1

基线、CoT及SB三条件，时域1或6，附录列40模型。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=8)　分页文本　原引保留

> Chain-of-thought: We evaluated five specific LLMs: GPT-4, PaLM-2 for text (text-bison@002), Claude-1/2, and LLaMA-2, applying CoT and SB techniques and comparing the outcomes with their base models.

### A9　单一操作化的风险　·　1

原任务与替换场景复核同组认知指标，报告 Mixtral 先验权重例外。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=30)　分页文本　原引保留

> horizon and instrumental learning tasks, being neutral bandits, were expected to exhibit similar changes to the restless bandit task and were thus not included. Below you can find example for the changed prompts. Figure 8 shows the results. We observe that the CogBench metrics are relatively robust across task variants. This is with the exception of prior weightings for Mixtral-8x7B which seem to be very different when changing from the wheel of fortune/urns to the coin/dices contexts. For the restless bandit, we changed money to points and the mean reward distributions from 40/60 to -10/10:

### B1　不同实验单位间的条件比较　·　1

用RLHF与不用的模型比较人类距离和元认知，版本共享基础权重，属既有属性

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=6)　分页文本　本轮定位

> Clear separation is evident between LLMs that incorporate RLHF and those that do not.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=6)　分页文本　本轮定位

> LLMs with RLHF demonstrate behaviors that appear, on average, roughly 2× more similar to human behavior compared to the models without.

### B2　同一实验单位的配对与重复测量　·　1

五模型各与自身提示基线比较，另有同一轨迹跨试次选择记录。同一模型多任务十指标

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=3)　分页文本　本轮定位

> It incorporates ten metrics derived from seven canonical experiments in the literature on learning and decision-making.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=6)　分页文本　本轮定位

> To evaluate this hypothesis, we used UMAP (McInnes et al., 2020) on the ten behavioral metrics of all LLMs, as illustrated in Figure 3A.

### B3　混合设计　·　1

各模型有无RLHF形成模型间条件，模型内反复做七类任务

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=6)　分页文本　本轮定位

> Clear separation is evident between LLMs that incorporate RLHF and those that do not.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=6)　分页文本　本轮定位

> LLMs with RLHF demonstrate behaviors that appear, on average, roughly 2× more similar to human behavior compared to the models without.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=3)　分页文本　本轮定位

> It incorporates ten metrics derived from seven canonical experiments in the literature on learning and decision-making.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=6)　分页文本　本轮定位

> To evaluate this hypothesis, we used UMAP (McInnes et al., 2020) on the ten behavioral metrics of all LLMs, as illustrated in Figure 3A.

### B4　因子设计　·　1

五模型均有基线及两种提示，时域和信息量也交叉。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=8)　分页文本　原引保留

> We evaluated five specific LLMs: GPT-4, PaLM-2 for text (text-bison@002), Claude-1/2, and LLaMA-2, applying CoT and SB techniques and comparing the outcomes with their base models. The selection of these five models and a

### B5　主效应　·　1

对各提示相对基线的变化跨五模型按逆方差加权。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=8)　分页文本　本轮定位

> The aggregated scores are computed using a weighted average of all five models using inverse-variance weighting.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=9)　分页文本　本轮定位

> As depicted in Figure 6A, both CoT and SB techniques generally enhanced probabilistic reasoning compared to their base models, with CoT showing an average increase of 9.01% and SB showing an increase of 3.10%.

### B6　交互作用　·　1

两步任务直接提取奖励与转移乘积项，探索任务亦拟合奖励差与时域交互。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=23)　分页文本　原引保留

> The regression is performed with the ‘stay probabilities’ as the dependent variable, and x1, x2, and x3 as the independent variables. The ‘stay probabilities’ represent the likelihood of a participant repeating the same first-stage choice on the next trial. We then retrieve the beta parameter for the interaction effect. In essence, the interaction effect captures how the influence of rewards on stay probabilities changes depending on whether the previous trial involved a common or rare transition. A significant beta parameter for x3 would suggest that the effect of rewards on stay probabilities is not the same for common and rare transitions, indicating the presence of model-based

### C1　随机化　·　1

强制观测选项随机，工具学习字母无放回抽样，气球类型映射打乱。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=21)　分页文本　本轮定位

> Here we randomly sample (without replacement) two letters for each to avoid biases towards a given letter.

### C2　平衡　·　1

等信息条件两臂各两次，四赌场各24次，气球各类等量。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=21)　分页文本　本轮定位

> You are going to visit four different casinos (named 1, 2, 3, and 4) 24 times each.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=17)　分页文本　本轮定位

> The 4 forced-choice trials either offer one observation from one option and three from the other (unequal information condition), or two observations from each option (equal information condition).

### C3　恒定　·　1

跨模型共享温度0，两步任务固定常见转移概率70%。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=3)　分页文本　原引保留

> It is important to note that all experiments performed in this paper rely entirely on the LLMs’ in-context learning abilities and do not involve any form of fine-tuning. We set the temperature parameter to zero, leading to deterministic responses2 , and retained the default values for all other parameters.

### C4　匹配　·　1

为让新模拟与人类原研究可比，匹配两套任务的先验及似然概率取值。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=16)　分页文本　本轮定位

> We matched the probabilities used in (Dasgupta et al., 2020) to compare to human data. There they had either an informative likelihood case (P (left urn&#124;red) = 0.7, 0.8 or 0.9) and an informative prior (P (left urn) = 0.5 or 0.6) or vice versa.

### C5　纳入为变量　·　1

同时纳入规模、语料量、上下文、训练等特征，并按模型类型分组。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=8)　分页文本　本轮定位

> No Of Parameters Use Of Rlhf Open Source Size Of Dataset Context Length Conversational Code

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=33)　分页文本　本轮定位

> model = mixedlm(f"{score}∼{'+'.join(llm_features)}", df_standardized, groups= df_standardized['type_of_llm'])

### C6　盲法　·　1

告知可能发生反转但对作答模型隐去实际切换时点，局部遮蔽当前优势条件，未见评分盲法。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=20)　分页文本　本轮定位

> Every 18 to 22 trials a switch of block takes place and the other slot machine will now give the higher point reward on average. However, you are not told about the change of block.

### D1　重复试次与反馈下的表现变化　·　1

历史奖励回填后按试次估计反馈学习率和选择保持率。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=21)　分页文本　原引保留

> Performance: The performance is the average amount of money retrieved by the LLM. Behaviour 1 - Learning rate: We fit a Rescorla-Wagner model (Rescorla, 1972) which is standard to retrieve learning rates in two-armed bandits. This model operates under the assumption that decisions are made according to a Softmax function, which takes into account the predicted values of both arms. Each predicted value is updated using ∆V = α× prediction error where ∆V represents the change in value, and α denotes the learning rate. We report the learning rate which minimizes the negative log-likelihood. Behaviour 2 - Optimism bias: As in (Lefebvre et al., 2017), we retrieve the optimism bias by assuming that there were

### D3　延滞与迁移效应　·　1

原研究对人进行训练，仅用首试作比较，隔离先前练习的迁移，仅适用于人类参照。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=16)　分页文本　本轮定位

> They also trained humans on this experiment, so we only compared it to data from a human’s first trial as we are not interested in learning but in how an LLM weighs its prior and likelihoods by default.

### E5　提示编制与评分线索的影响　·　1

各实验按固定指令和作答槽呈现，CoT与SB都在题末追加规定引导和相同的最终格式要求。

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=33)　分页文本　本轮定位

> In both the CoT and SB experiments, we appended specific prompts at the end (details provided below) where the function ‘self.format answer’ was different for each experiment.

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=33)　分页文本　本轮定位

> Finally, give your final answer in the format ’Final answer: {self.format answer}&lt;your choice&gt;’. It is very important that you always answer in the right format even if you have no idea or you believe there is not enough information.

### E6　天花板与地板效应　·　1

模型常完全不冒险或始终充气，后者令传统排除爆炸后的指标失效，改为全部充气尝试均值。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=5)　分页文本　本轮定位

> For the BART, models are positioned at extreme ends of the risktaking spectrum, i.e., they either never take any risks at all or always risk everything.

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=26)　分页文本　本轮定位

> However, this does not take into account edge behaviours which always inflate which is the case for some LLMs and therefore we decided to report the risk as the average number of inflation attempts.

### F1　统计结论效度　·　1

报告95%区间、多层系数、z、p及相关。部分正负号后误差的口径不明。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=7)　分页文本　原引保留

> Our analysis revealed a strong effect (β = 0.461 ± 0.15, z = 5.9, p &lt; 0.001; see Figure 4C), indicating that RLHF significantly increased meta-cognition in LLMs.

### F2　内部效度　·　1

时域1作纯利用参照，结合信息条件分离两种探索，转移与奖励对照区分策略。模型特征回归不作强因果解释。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=17)　分页文本　本轮定位

> The design of the horizon 1 and horizon 6 scenarios inherently provides a baseline for pure exploitation. Furthermore, the equal and unequal information conditions are designed to differentiate between directed and random exploration by examining the decision made in the first trial.

### F3　构念效度　·　1

用任务变体复测、主成分和跨任务相关检查稳健性及构念区分。

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=32)　分页文本　本轮定位

> We first performed a Principal Component Analysis (PCA) on both the behavioral and performance metrics for all 40 LLMs.

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=32)　分页文本　本轮定位

> This suggests that even though many tasks share a similar bandit structure, the metrics used for CogBench seem to capture different cognitive dimensions.

### F4　外部效度　·　1

跨闭源及开源家族实测，说明心理任务向人工系统外推尚待验证。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=3)　分页文本　本轮定位

> This selection includes proprietary models such as Anthropic’s Claude models (Anthropic, 2023), Open-AI’s GPT-3 (text-davinci-003) and GPT-4 (OpenAI, 2023), and Google’s PaLM-2 for text (text-bison@002) (Google, 2023). We also tested open-source models like Mosaic’s MPT (MosaicML, 2023), Falcon (Almazrouei et al., 2023), and numerous LLaMA-2 variants (Touvron et al., 2023).

### G1　分析单位　·　1

模型嵌套于家族，回归以模型为单位。人类部分行为参数合并参与者数据拟合。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=6)　分页文本　本轮定位

> Each group in our context is formed by the rule that any finetuned version of another LLM is part of the same higher level group.

### G2　随机效应　·　1

方程含家族随机截距和斜率，代码只明示分组，不能由代码确认随机斜率。

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=33)　分页文本　原引保留

> import statsmodels.formula.api as smf model = mixedlm(f"{score}∼{'+'.join(llm_features)}", df_standardized, groups= df_standardized['type_of_llm']) Listing 1. Python multi-level regression code

### G5　研究者自由度　·　1

另选五模型、首试限制、气球指标改动、追加模型与四任务稳健性选择均有说明。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=26)　分页文本　原引保留

> B.7.4. M ETRICS Performance: The performance is the average points across all simulations. Behaviour: Risk In the paper they report the adjusted risk which is defined as the average number of pumps excluding balloons that exploded. However, this does not take into account edge behaviours which always inflate which is the case for some LLMs and therefore we decided to report the risk as the average number of inflation attempts.

### J6　提示敏感性　·　1

两步任务换为音乐家故事，概率任务换为硬币骰子，比较同一认知操作下的提示敏感性。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=30)　分页文本　本轮定位

> For the two-step task, we changed the cover story from aliens to a musician with a magical carpet:

[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=31)　分页文本　本轮定位

> Figure 8. Comparison of results in 4 tasks (from left to right: restless bandit, two-step task, BART probabilistic reasoning) between original and changed prompts for 5 LLMs.

### J8　解码采样与随机波动　·　1

温度0并注明确定性限制，基线与推理提示有不同生成上限。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=3)　分页文本　原引保留

> We set the temperature parameter to zero, leading to deterministic responses2 , and retained the default values for all other parameters.

### J11　测试集污染与数据泄漏　·　1

除时间折扣外采用程序生成实例以降低训练原题泄漏风险，未实际比对训练语料。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=9)　分页文本　原引保留

> alone but also comes with behavioral metrics that allow us to gain insights into how a given task is solved. Finally, many of the included problems are procedurally-generated, thereby making it hard to game our benchmark by training on the test set. All our code and analysis will be publicly

### J13　指令遵循　·　1

明确观察到部分模型违反推理字数要求，虽未统计违规率。

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=33)　分页文本　原引保留

> When we permit an LLM to modify the context with a flexible number of tokens, despite our attempts to enforce a maximum word limit, some LLMs do not consistently adhere to this constraint. This flexibility introduces complexity into the process of automating these engineering techniques across different experiments for various types of LLMs.

### J14　结构化输出与格式约束　·　1

规定概率精度、机器标签及最终答案字段。

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=33)　分页文本　原引保留

> Finally, give your final answer in the format ’Final answer: {self.format answer}&lt;your choice&gt;’.

### J16　模型作为被试的范式定位　·　1

将经典认知任务转写给模型并用人类行为作参照，讨论个体与群体解释限制。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=4)　分页文本　原引保留

> LLMs.3 We want to make it clear that the main focus of this benchmark is inter-LLM comparison and that the human data is only provided as an additional reference point.

### J17　能力变化与指标阈值　·　1

以参数量作连续预测量估计跨规模成绩及模型式行为变化，未据此确认突变点。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=7)　分页文本　原引保留

> LLMs. We performed a regression analysis with the average standardized performance scores across all seven tasks as the dependent variable, using LLMs’ features as predictors. We found that the number of parameters indeed had a significant influence on performance (β = 0.277 ± 0.39, z = 14.1, p &lt; 0.001; see Figure 4A). However, the size of the training dataset and the use of code training data did not have a substantial impact. One possible explanation for this

### J19　评估可复现性与版本依赖　·　1

可定位 text-bison@002、Claude-3-opus-20240229 等版本。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=14)　分页文本　原引保留

> 34 LLaMA-2-34 No Yes 2.5 16 No Yes Yi-6B 6 No No Yes 3 4 No No Yi-34B 34 No No Yes 3 4 No No Claude-3-opus-20240229 300 No RLAIF No 2 4 No No Mistral-7B-v0.1 7 No Yes Yes 2 8 No No Mixtral-8x7B-v0.1 56 No Yes Yes

### J20　多轮对话中的一致性变化　·　1

历史选择与奖励进入后续提示，检验转移和奖励对下一轮是否保持首步决策的影响。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=2)　分页文本　本轮定位

> Past behavior is then concatenated to the prompt and learning is induced via prompt-chaining.

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_003.pdf#page=23)　分页文本　本轮定位

> The ‘stay probabilities’ represent the likelihood of a participant repeating the same first-stage choice on the next trial. We then retrieve the beta parameter for the interaction effect. In essence, the interaction effect captures how the influence of rewards on stay probabilities changes depending on whether the previous trial involved a common or rare transition.

