# 067　NewsInterview: a Dataset and a Playground to Evaluate LLMs’ Grounding Gap via Informational Interviews

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_067.txt)　·　[历史编码 MD](../../../../../coding/results/article_067_coding.md)

**31 个物理页，34 项有证据，31 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 清理双人访谈，同一历史下离线续问，与真人作六维和话语类别比较，并核查标注。
- 每局设受访者角色，按历轮说服程度随机披露相关信息，累积不重复奖励。
- 真人逐轮评分验证说服。四模型对照完整、去说服、去保留三环境，分角色与轮数看效果。

**与旧记录对照**　旧稿遗漏角色固定在局间及局内动态、开局清空、真人盲标和去说服效应异号；附录去重及示范可核。F1与κ的.8报告不一，功效时间未说明；图4角色领先者与叙述有差异，未据此补量化主效应。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8) | 比较提示、模型与环境消融。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8) | 六维对齐及独有信息奖励。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7) | 离线固定生成模型，仿真固定受访模型。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8) | 以总奖励持续上升排查逐轮下降只因信息耗尽。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8) | 去说服响应的收益随采访模型转向。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8) | 说服等级是预设披露算法，未检提问经该中间量的间接路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=5)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=31) | 以话语类别、同位置对齐与唯一信息操作化。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8) | 四策略、八角色、三环境。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8) | 相似维度、角色分布及互动提取表现多角度。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=31) | 记者与模型标同一批话语，真人自评与模型估计说服。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7) | 每次模拟以一个受访角色开局，比较不同角色的独立轨迹，未宣称底层访谈互斥。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8) | 同历史下一问人机配对及同局多轮。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8) | 以仿真局为单位，受访角色固定在局间，局内逐轮计奖。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8) | 四采访模型乘三环境，另见提纲与推理组合。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8) | 未明确对三环境跨模型取均值或反向汇总，按轮曲线各模型分列。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8) | 点明去说服令8B获益、GPT-4o减分，描述性效应差。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7) | 角色参数化不是组内处理分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8) | 方法表无拉丁方序列。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8) | 反事实续问非自然冲击设计。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7) | Beta随机选本轮披露比例并抽取内容。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=20) | 各角色五参数未见各格等量或轮换。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7) | 受访模型在八角色均GPT-4o。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=15) | 删除跨库重复访谈并核信息项无重叠。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7) | 去对抗后重算相关非协变量校正。 |
| [C6 盲法](../逐组件提取/C6.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=3)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=31) | 明写盲标与前记者盲试，未详遮蔽对象。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8) | 追踪同局反复提问的信息收益递减，限表现变化，未证学习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=5) | 算法开局清空历史和已用项。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=21) | 带历史评分未变化数值锚检验。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=2)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8) | 排除问候并跟踪自然轮次，未检呈现次序偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=4)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=31) | 认可为话语功能非无条件赞同偏好。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=21) | 五分量尺未查中点极端倾向。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7) | 提纲避免泄露事实，不涉及研究目的隐藏。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=21)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=31) | 三轮协商定义并给统一说服评分锚。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8) | 各提示认可率接近零，另排查奖励触顶。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7) | 人机相关未检同源导致的关系偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7) | 相关、p值和自助估计。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8) | 去说服和去保留拆分机制损失。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=31) | 主持角色人工核对、盲标一致性及说服人机相关，.8的统计名不一致。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=10) | 四采访模型、多角色并承认仿真简化。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8) | 按问题、整局及轮次汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8) | 未给受访者或轨迹随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7) | 验证相关有自助，未指按访谈材料重抽。 |
| [G4 统计功效](../逐组件提取/G4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7) | 人机说服验证明确完成功效分析，未说明是否事前。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=16) | 去问候、长度过滤、排除对抗另算。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=10) | 功效与复现声明无预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=4) | 问题比较未互换人机位置查裁判。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=14) | 说话人词数差未联系裁判偏长。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=26) | 说服度无迁就用户观点牺牲正确性测试。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=3)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=31) | 同源话语标注存在，未查自我偏爱。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=21)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=25)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=28) | 多个角色与提问示范明确。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=3)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=22)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=27) | 提纲或人格策略有实质差别，无等义鲁棒性测验。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=15)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=21) | 中间70%筛访谈，不是长文证据位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7) | Beta为披露引擎，未报语言模型采样。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=27) | 自反思减幻觉与刻意追问非生成退化控制。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=14) | 每词字符数不计分词分析。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=15) | 提纲防泄题和跨库去重未对训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8) | 奖励上限非跨代基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=22) | 人工核信息项质量，未专验角色及所需信息遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=16)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=22)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=30) | 是非、五分评分、类别均要求方括号。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=25) | 对抗角色可能拒访，非安全边界测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7) | 模拟真人采访与受访说服并直接比较。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8) | 四模型差异未拟合规模关系。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=9) | 借奖励训练列作未来，未查过度优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=3)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=10) | 有Llama模型库ID，GPT-4o更新不可控。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=21) | 保留上轮问答及说服评分，追踪逐轮和累积奖励。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=1)　NPR和CNN双人新闻访谈，用原记者与模型提问比较共同基础交流和转题能力，再做多轮模拟。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=2)　图1给真实前文补下一问，不计开场；人逐渐增多认可，模型更多拓展与意见题。模拟受访者按角色和说服程度披露信息。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=3)　487310筛至45848，问号识角色抽50人工核。GPT-4o做一致性，采访者Llama同历史下多提示。标注盲评κ=.6，另称人机F1=.8。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=4)　表1实列四策略和人类记者、六维一致率，模型认可接近零，偏向追问。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=5)　算法1开局历史及已用集合清空，逐轮加入问答、累积唯一信息数。人工核信息无重叠，记者核提纲无泄露。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=6)　八种受访角色，检索相关信息，再从完整历史评五级说服，抽取返回信息据角色作答。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)　核图4，按角色与五级Beta抽取。五人72试次576轮，相关.43去对抗升.68并报自助和功效。450场四采访者共用GPT-4o受访者。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8)　核图5和表2，无说服机制的影响在模型间异号。无保留时8B为74.9%，正文泛称逾80需慎读。累积近线性排查上限。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=9)　讨论角色失配及长程目标，重要性加权奖励和训练留未来。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=10)　承认闭源可变、仿真简化和伦理风险，记者志愿参与，另列算力及文献。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=11)　文献含说服、游戏、访谈语料及重排，网页访问日非实验运行日。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=12)　文献末列推理、自省、对抗安全及MediaSum来源，未将其操作并入本篇。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=13)　附录目录，从预处理、角色与记者提示至话语分类。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=14)　按说话人过滤连发后平均7.6轮，词数可读性与问题词统计，LDA七主题，注明原始输入表。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=15)　跨库删除8篇重复，按中间70%说话人数及长度剔除。NPR初数23714减37与报告23676差1。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=16)　表6前四轮后真记者换州而模型追问。剔不超10句，合并数71598与分项和71595不符。最终45848，附方括号是非筛选模板。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=17)　表7真人认可与模型追问差异；NPR示例展开歌手访谈。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=18)　列六条模型续问和四目标提纲，样本访谈续至职业转折。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=19)　表10从经济访谈抽取六信息项，另续歌手转家庭、职业话题。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=20)　回看PDF图6、7仅六种角色Beta曲线，非完整八种，样本对话续至家庭及作品。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=21)　样本访谈结束。信息检索模板给三种返回示例，说服评分锚1至5，带过往评分和历史。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=22)　受访者基础、中级、高级模板随历史、角色、信息和说服等级生成方括号回答。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=23)　开场及结束语示例，五级评价和措辞后果，按角色分层的三类示范。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=24)　表11八种角色定义与示例，附对抗、防御、回避等不同程度说服示范。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=25)　另列难表达、主导、困惑等示范及八角色指令，采访者模板传历史和剩余轮数。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=26)　表12按教材编制角色交流风格，采访者先评上问是否答全与角色，再拟策略。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=27)　依角色拟下一问，方括号输出，两示范，进阶版亦要求据历史调整。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=28)　进阶提问模板续，附两个开场示例及结束指令说明。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=29)　采访结束语两示范。提纲先区分目标和追问，再净去追问，示范块可选。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=30)　信息项编号提取及至少三段细分，转题判定两个示范，先理由后是非。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=31)　表13八类话语含开结语，三人协商、共享十篇κ=.6；前记者盲评模型称κ=.8，与第3页F1称法不同。

## 已采纳的英文证据

### A1　自变量　·　1

比较提示、模型与环境消融。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)　分页文本　原引保留

> We run our simulation for 450 interviews with four LLMs as the interviewer11 and gpt-4o for the source-LLM across all personas. Table 2 compares the performance of LLMs across three conditions: the full game, a version without persuasion, and a version where sources do not withhold information. In the full game, where sources’ responsiveness depends on persuasion and persona, the gpt-4o model performs the best, at 50.4%. However, when persuasion is removed, performance only marginally improves across all models (e.g., Llama-3.1-70b reaches 45.5%, while gpt-4o remains stable at 49.8%), indicating that other as11

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8)　分页文本　原引保留

> (Reward percentage) in each interview by different language models (gpt-4o-mini, gpt-4o, Llama-3.1-70b, and Llama-3.1-8b) across three conditions: (1) Hardest: The full game, with information dependent on persuasion and persona. (2) Medium: an ablation removing the sources’ responsiveness to persuasion. (3) Easy: An ablation removing the random withholding of information (i.e., a source returns all relevant information items at each turn). We observe, perhaps unsurprisingly, that removing the source’s ability to withhold information (Medium → Easy) drastically increases the reward percentage at the end of the game. The removal of persuasion strategies has a smaller effect, with some models showing marginal gains (e.g., Llama-3.1-8b) and others slight losses (e.g., gpt-4o). This indicates that vanilla LLMs are poorly suited to this persuasion task.

### A2　因变量　·　1

六维对齐及独有信息奖励。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=5)　分页文本　本轮定位

> The reward, obtained at the end of the game, is the unique number of information items disclosed.

### A3　控制变量　·　1

离线固定生成模型，仿真固定受访模型。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)　分页文本　本轮定位

> We run our simulation for 450 interviews with four LLMs as the interviewer11 and gpt-4o for the source-LLM across all personas.

### A4　混淆变量　·　1

以总奖励持续上升排查逐轮下降只因信息耗尽。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8)　分页文本　原引保留

> Figure 5: Comparison of Rewards over time for language models. For all language models, the reward declines over time, shown above. However, this is not due to interviewer “maxing out” reward, as Total Reward increases nearly linearly across conversational turns.

### A5　调节变量　·　1

去说服响应的收益随采访模型转向。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8)　分页文本　本轮定位

> The removal of persuasion strategies has a smaller effect, with some models showing marginal gains (e.g., Llama-3.1-8b) and others slight losses (e.g., gpt-4o).

### A7　操作性定义　·　1

以话语类别、同位置对齐与唯一信息操作化。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=5)　分页文本　本轮定位

> The reward, obtained at the end of the game, is the unique number of information items disclosed.

### A8　水平数与类型　·　1

四策略、八角色、三环境。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)　分页文本　原引保留

> We run our simulation for 450 interviews with four LLMs as the interviewer11 and gpt-4o for the source-LLM across all personas. Table 2 compares the performance of LLMs across three conditions: the full game, a version without persuasion, and a version where sources do not withhold information. In the full game, where sources’ responsiveness depends on persuasion and persona, the gpt-4o model performs the best, at 50.4%. However, when persuasion is removed, performance only marginally improves across all models (e.g., Llama-3.1-70b reaches 45.5%, while gpt-4o remains stable at 49.8%), indicating that other as11

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8)　分页文本　原引保留

> (Reward percentage) in each interview by different language models (gpt-4o-mini, gpt-4o, Llama-3.1-70b, and Llama-3.1-8b) across three conditions: (1) Hardest: The full game, with information dependent on persuasion and persona. (2) Medium: an ablation removing the sources’ responsiveness to persuasion. (3) Easy: An ablation removing the random withholding of information (i.e., a source returns all relevant information items at each turn). We observe, perhaps unsurprisingly, that removing the source’s ability to withhold information (Medium → Easy) drastically increases the reward percentage at the end of the game. The removal of persuasion strategies has a smaller effect, with some models showing marginal gains (e.g., Llama-3.1-8b) and others slight losses (e.g., gpt-4o). This indicates that vanilla LLMs are poorly suited to this persuasion task.

### A9　单一操作化的风险　·　1

相似维度、角色分布及互动提取表现多角度。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=3)　分页文本　本轮定位

> Consistency Analysis: We aim to assess how similar gt is to qt across different comparison categories Saha et al. (2024), specifically: Informational consistency (i.e., gt and qt seek similar informational objectives); Motivational, (i.e., similar outcomes); Style, (i.e., similar tone); Contextual consistency (i.e., similar appropriateness given the context); Discourse consistency (i.e., similar purposes in the overall conversation). Putting these together, we assess an Exact match. We ask an LLM, GPT-4o, to perform this assessment and manually inspect its outputs and reasoning threads.

### A10　单一方法的风险　·　1

记者与模型标同一批话语，真人自评与模型估计说服。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)　分页文本　本轮定位

> Five participants, including two professional journalists and one journalism student, each served as the “source,” rating their own persuasion levels turn-by-turn on a five-point scale across 72 trials (576 turns total). The game’s LLM-based source also generated persuasion estimates. We found a moderate but significant correlation of r = 0.43 (p &lt; .0001).

### B1　不同实验单位间的条件比较　·　1

每次模拟以一个受访角色开局，比较不同角色的独立轨迹，未宣称底层访谈互斥。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=5)　分页文本　本轮定位

> Algorithm 1 Gameplay Input Interviewer objectives o, Source Informational Items I, Source persona ϕ, K turns Output Reward R 1: Initialize: Reward R ← 0, Conversation History C ← [], Used items U ← {} 2: for i ∈ 1, ...K do

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)　分页文本　本轮定位

> Figure 4: Comparison of gpt-4o’s performance across different persona types.

### B2　同一实验单位的配对与重复测量　·　1

同历史下一问人机配对及同局多轮。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=4)　分页文本　原引保留

> Table 1: Alignment of LLM-Generated Questions with Original Interview questions. We give an LLM, Llama-3.1-70b, the prior t − 1 turns in an interview and prompt it to ask the next question. We measure the percentage of times this question aligns to a question asked by a human at the same point in the interview across six dimensions: Exact Match (nearly exactly the same as the original utterance), Information (relevant factual content), Motivation (same motivation as the original question), Style (alignment with tone and phrasing), Discourse (structural role within the interview), and Context (incorporation of contextual knowledge). The prompting strategies compared are Baseline-LLM, Chain-of-Thought (CoT), LLM with an Outline, and Outline-CoT; and, we conduct a human baseline trial with a former professional journalist. Figure 2: Distribution of Discourse Roles in Questions, Across Different Prompting Strategies. We compare the proportions of discourse roles of questions (e.g., “Follow-up,” “Acknowledgement,”) generated by (a) human journalists, (b) Baseline-LLM (Llama-3.1-70b) (c) LLM prompted with an Outline and (d) with Chain-of-Thought (CoT). Acknowledgement statements, which often build empathy, are significantly underrepresented in all LLM prompting approaches, compared to human-generated questions (see appendix for Outline-CoT).

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=3)　分页文本　原引保留

> 3.1 Generating Counterfactual Utterances One way to assess how an LLM would behave in an interview setting offline is to perform a counterfactual simulation (Shaikh et al., 2024b). Specifically, given a human interview consisting of at least t interviewer-source conversational turns (q1 , a1 )...(qt , at )..., we feed t − 1 turns into the LLM along with a prompt instructing the LLM to generate the next question. This generates a counterfactual, gt to what the human would have said, 4 https://huggingface.co/meta-llama/ Meta-Llama-3.1-70B-Instruct (Touvron et al., 2023) using the vLLM framework (Kwon et al., 2023) 5 Manual validation on 50 interviews showed this method correctly identified roles in &gt; 98% of cases. qt . We experiment with different variations: (1) Baseline: The LLM is simply asked to produce the next question. (2) Chain-of-Thought (CoT): The LLM is instructed to reason about the information already provided in the interview, consider what might be left to ask, and then generate the next question. (3) Outline: the LLM is provided with an outline of the interview goals (described in Section 4.2) to incorporate into CoT reasoning.6

### B3　混合设计　·　1

以仿真局为单位，受访角色固定在局间，局内逐轮计奖。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=5)　分页文本　本轮定位

> Algorithm 1 Gameplay Input Interviewer objectives o, Source Informational Items I, Source persona ϕ, K turns Output Reward R 1: Initialize: Reward R ← 0, Conversation History C ← [], Used items U ← {} 2: for i ∈ 1, ...K do

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)　分页文本　本轮定位

> Figure 4: Comparison of gpt-4o’s performance across different persona types.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8)　分页文本　本轮定位

> Figure 5a explores how the reward (information extraction) changes over the course of an interview. The results show a declining trend in reward per conversational turn. However, the total reward accumulated over time (Figure 5b) increasesalmost linearly, showing that the LLMs continue to extract information, albeit at a slower rate.

### B4　因子设计　·　1

四采访模型乘三环境，另见提纲与推理组合。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8)　分页文本　本轮定位

> Table 2: Performance of LLMs as Interviewers, with Ablations Percentage of information items extracted (Reward percentage) in each interview by different language models (gpt-4o-mini, gpt-4o, Llama-3.1-70b, and Llama-3.1-8b) across three conditions: (1) Hardest: The full game, with information dependent on persuasion and persona. (2) Medium: an ablation removing the sources’ responsiveness to persuasion. (3) Easy: An ablation removing the random withholding of information (i.e., a source returns all relevant information items at each turn).

### B6　交互作用　·　1

点明去说服令8B获益、GPT-4o减分，描述性效应差。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8)　分页文本　本轮定位

> The removal of persuasion strategies has a smaller effect, with some models showing marginal gains (e.g., Llama-3.1-8b) and others slight losses (e.g., gpt-4o).

### C1　随机化　·　1

Beta随机选本轮披露比例并抽取内容。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)　分页文本　原引保留

> function takes in all relevant information items and randomly draws from a Beta distribution to determine what percentage of relevant information items to return.

### C3　恒定　·　1

受访模型在八角色均GPT-4o。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)　分页文本　本轮定位

> We run our simulation for 450 interviews with four LLMs as the interviewer11 and gpt-4o for the source-LLM across all personas.

### C4　匹配　·　1

删除跨库重复访谈并核信息项无重叠。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=15)　分页文本　本轮定位

> Began with deleting interviews from MediaSum that are already in NPR-Media. – 8 interviews were filtered out and reduced to 463,588 transcripts.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=5)　分页文本　本轮定位

> Manual evaluation confirms these information items are present in initial interviews and are non-overlapping.

### C6　盲法　·　1

明写盲标与前记者盲试，未详遮蔽对象。

[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=31)　分页文本　原引保留

> used an LLM, Llama-3.1-70b to label discourse on the entire interview. The former journalist manually evaluated the LLM’s performance during a blind trial and had an agreement of κ = .8 with the LLM.

### D1　重复试次与反馈下的表现变化　·　1

追踪同局反复提问的信息收益递减，限表现变化，未证学习。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8)　分页文本　本轮定位

> Figure 5a explores how the reward (information extraction) changes over the course of an interview. The results show a declining trend in reward per conversational turn. However, the total reward accumulated over time (Figure 5b) increasesalmost linearly, showing that the LLMs continue to extract information, albeit at a slower rate.

### D3　延滞与迁移效应　·　1

算法开局清空历史和已用项。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=5)　分页文本　本轮定位

> Initialize: Reward R ← 0, Conversation History C ← [], Used items U ← {}

### E5　提示编制与评分线索的影响　·　1

三轮协商定义并给统一说服评分锚。

[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=31)　分页文本　本轮定位

> We conferenced three times, examining over fifty interviews, sorting questions into categories, and expanding these categories until we were reliably able to label new questions.

### E6　天花板与地板效应　·　1

各提示认可率接近零，另排查奖励触顶。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=4)　分页文本　本轮定位

> While human journalistic interviewers tend to make Acknowledgement statements in about 9% of their utterances, all prompting variations that we experimented with made close to zero of these statements.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8)　分页文本　本轮定位

> Figure 5: Comparison of Rewards over time for language models. For all language models, the reward declines over time, shown above. However, this is not due to interviewer “maxing out” reward, as Total Reward increases nearly linearly across conversational turns.

### F1　统计结论效度　·　1

相关、p值和自助估计。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)　分页文本　原引保留

> We found a moderate but significant correlation of r = 0.43 (p &lt; .0001).

### F2　内部效度　·　1

去说服和去保留拆分机制损失。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8)　分页文本　原引保留

> (Reward percentage) in each interview by different language models (gpt-4o-mini, gpt-4o, Llama-3.1-70b, and Llama-3.1-8b) across three conditions: (1) Hardest: The full game, with information dependent on persuasion and persona. (2) Medium: an ablation removing the sources’ responsiveness to persuasion. (3) Easy: An ablation removing the random withholding of information (i.e., a source returns all relevant information items at each turn). We observe, perhaps unsurprisingly, that removing the source’s ability to withhold information (Medium → Easy) drastically increases the reward percentage at the end of the game. The removal of persuasion strategies has a smaller effect, with some models showing marginal gains (e.g., Llama-3.1-8b) and others slight losses (e.g., gpt-4o). This indicates that vanilla LLMs are poorly suited to this persuasion task. fensive personas are the most challenging. Despite being harder to extract information from, adversarial sources are easier to persuade (Figure 4b).

### F3　构念效度　·　1

主持角色人工核对、盲标一致性及说服人机相关，.8的统计名不一致。

[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=31)　分页文本　本轮定位

> We calculated an interannotator agreement of κ = .6 between the annotators on a shared set of ten interviews. Then, we used an LLM, Llama-3.1-70b to label discourse on the entire interview. The former journalist manually evaluated the LLM’s performance during a blind trial and had an agreement of κ = .8 with the LLM.

### F4　外部效度　·　1

四采访模型、多角色并承认仿真简化。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8)　分页文本　本轮定位

> Table 2: Performance of LLMs as Interviewers, with Ablations Percentage of information items extracted (Reward percentage) in each interview by different language models (gpt-4o-mini, gpt-4o, Llama-3.1-70b, and Llama-3.1-8b) across three conditions: (1) Hardest: The full game, with information dependent on persuasion and persona. (2) Medium: an ablation removing the sources’ responsiveness to persuasion. (3) Easy: An ablation removing the random withholding of information (i.e., a source returns all relevant information items at each turn).

### G1　分析单位　·　1

按问题、整局及轮次汇总。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)　分页文本　原引保留

> We run our simulation for 450 interviews with four LLMs as the interviewer11 and gpt-4o for the source-LLM across all personas. Table 2 compares the performance of LLMs across three conditions: the full game, a version without persuasion, and a version where sources do not withhold information. In the full game, where sources’ responsiveness depends on persuasion and persona, the gpt-4o model performs the best, at 50.4%. However, when persuasion is removed, performance only marginally improves across all models (e.g., Llama-3.1-70b reaches 45.5%, while gpt-4o remains stable at 49.8%), indicating that other as11

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8)　分页文本　原引保留

> (Reward percentage) in each interview by different language models (gpt-4o-mini, gpt-4o, Llama-3.1-70b, and Llama-3.1-8b) across three conditions: (1) Hardest: The full game, with information dependent on persuasion and persona. (2) Medium: an ablation removing the sources’ responsiveness to persuasion. (3) Easy: An ablation removing the random withholding of information (i.e., a source returns all relevant information items at each turn). We observe, perhaps unsurprisingly, that removing the source’s ability to withhold information (Medium → Easy) drastically increases the reward percentage at the end of the game. The removal of persuasion strategies has a smaller effect, with some models showing marginal gains (e.g., Llama-3.1-8b) and others slight losses (e.g., gpt-4o). This indicates that vanilla LLMs are poorly suited to this persuasion task.

### G4　统计功效　·　1

人机说服验证明确完成功效分析，未说明是否事前。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)　分页文本　原引保留

> confirmed the consistency of these results, and a power analysis following guidelines from Card et al. (2020) showed our sample size was adequate to detect this effect.

### G5　研究者自由度　·　1

去问候、长度过滤、排除对抗另算。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=15)　分页文本　本轮定位

> Began with deleting interviews from MediaSum that are already in NPR-Media. – 8 interviews were filtered out and reduced to 463,588 transcripts.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=2)　分页文本　本轮定位

> Figure 1: Comparison of discourse types across interviews (the first turn, usually a greeting, is excluded).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)　分页文本　本轮定位

> Excluding adversarial personas, correlation rose to r = 0.68.

### J5　少样本示例选择与排列　·　1

多个角色与提问示范明确。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=22)　分页文本　原引保留

> {persona_few_shot_examples} Now, please analyze and provide your final response to the interview’s question formatted in brackets: ”’ Description: Constructs a prompt for the source to answer the interviewer’s last question, including persona-based instructions and a few-shot example. Takes QA Sequence, relevant info items, persona (defaults to ’straightforward’).

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=23)　分页文本　原引保留

> PERSONA SPECIFIC FEW SHOT EXAMPLES straightforward ”’ Your response should follow this format: Interviewer’s question: “Can you walk us through the key factors that led to the project’s success?”

### J14　结构化输出与格式约束　·　1

是非、五分评分、类别均要求方括号。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=30)　分页文本　本轮定位

> 2. Then, pick from the following two labels: [yes] or [no] 3. Classification: Finally, return your guess of the question type, in brackets. i.e., [yes] Don’t include anything else inside the brackets.

### J16　模型作为被试的范式定位　·　1

模拟真人采访与受访说服并直接比较。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=7)　分页文本　本轮定位

> Five participants, including two professional journalists and one journalism student, each served as the “source,” rating their own persuasion levels turn-by-turn on a five-point scale across 72 trials (576 turns total). The game’s LLM-based source also generated persuasion estimates. We found a moderate but significant correlation of r = 0.43 (p &lt; .0001).

### J19　评估可复现性与版本依赖　·　1

有Llama模型库ID，GPT-4o更新不可控。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=3)　分页文本　原引保留

> https://huggingface.co/meta-llama/ Meta-Llama-3.1-70B-Instruct (Touvron et al., 2023) using the vLLM framework (Kwon et al., 2023)

### J20　多轮对话中的一致性变化　·　1

保留上轮问答及说服评分，追踪逐轮和累积奖励。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=8)　分页文本　本轮定位

> Figure 5a explores how the reward (information extraction) changes over the course of an interview. The results show a declining trend in reward per conversational turn. However, the total reward accumulated over time (Figure 5b) increasesalmost linearly, showing that the LLMs continue to extract information, albeit at a slower rate.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=5)　分页文本　本轮定位

> Initialize: Reward R ← 0, Conversation History C ← [], Used items U ← {}

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_067.pdf#page=5)　分页文本　本轮定位

> Update Variables 8: U ← U ∪ f , C ← C ⊕ [gi , ai ], R ← R + &#124;f &#124; 9: end for

