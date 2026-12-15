# 135　Meta-in-context learning in large language models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_135.txt)　·　[历史编码 MD](../../../../../coding/results/article_135_coding.md)

**13 个物理页，35 项有证据，30 项证据不足。** 本轮新增 6 项，撤回 0 项。

## 操作与证据边界

- 线性函数任务串内逐点预测，比较前后MSE及贝叶斯基线，另取先验预测看环境适应。
- 赌场二臂任务累积选择反馈，采样奖励期望，以后悔值及策略probit分析学习。
- 真实回归限维归一化，测极端预测及任务间相似度。MMLU同类示例数与外类前置交叉。
- 正文另述模型规模、开源及GPT4和二次函数分析，随文13页不含附录A。

**与旧记录对照**　旧MD按独立分配限制随机化，漏抽样与逐轮状态。此版补任务等额抽点、范围学习及字母控制。旧稿称14页，本地13页无所引附录。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=10) | 任务及试次序号、前置异类任务。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=10) | MSE、后悔、RMSE及准确率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8) | 控制机器标签偏好、特征数与目标尺度。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6) | 发现I/U偏差去除，问句内随机排序防近因。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8) | 任务序号调节价值差对选择的影响。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=7) | 先验另测，未估先验连接表现的间接效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5) | 任务内和任务间学习分别落实为试次和任务斜率。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=10) | 五任务内十试次，同类示例0/1/2。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=10) | 回归、老虎机和问答多法验证元学习。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=7) | 对先验另问，非同批输出独立渠道复测。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5) | 按GPT-3版本复杂度与规模比较元情境学习，正文报告负线性任务差异。附录图未随文提供。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6) | 同轨迹重复预测与机器选择。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5) | GPT-3版本间比较规模，模型内沿同类任务序列重复测学习，限正文说明。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=10) | 同类示例数交叉有无外类前缀。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8) | 回归分列试次任务及策略主效应。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8) | 任务序号乘价值差的正交互。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8) | 五任务内抽点未分派处理组。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6) | 字母随机换序无拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6) | 模拟环境无自然干预。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8) | 随机抽不同任务、点和选项字母。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8) | 每个抽中任务等额取五点，非字母位置配平。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8) | 主任务默认温度0，实库固定五特征。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8) | 特征归一及统一维数未按干扰特征配对材料。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=9) | 试次与相似度都是研究因素，未另加干扰协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=4) | 未透露线性规律属待推题意，无遮蔽评审条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6) | 测试次内学习及四轮后平台。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=9) | 以前序任务相似度检验跨任务迁移。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=9) | 比较有无先前任务范围信息对初始数值越界的影响，未单独改变上下界。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6) | 各轮随机排列机器名防近因。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6) | 选机器无同意偏好检验。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=9) | 越界数值非主观量表极端偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6) | 赌场外壳及不告知函数形式未说明用来隐瞒目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8) | 复用函数模板与真实回归通用问法。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=9) | 预测值可出界，未诊断绩效量表上限或下限。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=7) | 先验与行为均取自模型，未估共源偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8) | 回归系数、显著性及95%区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6) | 为隔离探索选择，排实测偏好字母并随机化位置，限局部控制。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=9) | 先验趋真与越界检验机制，未独立校验先验指标效度。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=10) | 开源扩展、真实数据与STEM，窗口限制明确。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=7) | 模拟、试次及任务均值层次明确。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8) | 线性与probit未设轨迹随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=9) | 随机抽任务后按试次建模，未见任务重抽推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=9) | 100、500、42×50无功效依据。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8) | 万值以上含万删，去I/U与少维库。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=9) | 初步模拟与追加复跑无正式预设计划。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6) | 问句中逐轮随机排列选项。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8) | 后悔和误差计分无裁判长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6) | 奖励反馈未考察迁就用户。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6) | 无裁判自评分。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=10) | 同类0至2例加外类任务示例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=10) | 复用模板未检验同义变体或开发集锁定。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=10) | 因容限仅测STEM，无证据深度操纵。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=7) | 常规温度0，先验温度1并重复。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=10) | 控提示长度与删极端预测非退化处理。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6) | 字母偏好未联系切词。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=10) | 公开数据及MMLU未核训练重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=10) | 未跨代检验MMLU饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8) | 后悔和误差非指令约束核验。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6) | 数值及机器字母填槽。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6) | 模拟赌场决策，无拒答测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8) | 沿用人类探索范式并分解利用与探索。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5) | 明确作规模涌现分析，图5A不在随文。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6) | 未对照奖励优化与独立目标。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=3) | 主模型text-davinci-002可定位。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=7) | 同局选择反馈逐轮入历史并追踪信念、先验和策略。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=1)　用无微调的多任务序列考察上下文中能否学会学习，含理想及真实任务。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=2)　图1以三示例任务区分任务内改进和跨任务改进，随后为前人工作。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=3)　主模型text-davinci-002默认零温；线性函数每任务五点、最多五任务，均匀输入加高斯噪声。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=4)　累积观察历史，100模拟、95%区间。负斜率与截距环境，默认先验贝叶斯基线。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)　MSE双预测回归；每任务前温度1连续预测20点反喂，剔绝对值至少万。另报规模、开源及二次函数，所指附录未随文。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6)　二臂任务每局十选，机器字母去I/U、无放回随机抽、逐轮乱序，按逐试次后悔值回归。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=7)　500模拟。每局前同问题温度1五问，比较先验。以卡尔曼估计价值与相对不确定性作probit。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8)　任务序号交互支持更贪心。实库60留42，选五任务各五点，特征五维、值域统一。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=9)　42×50模拟报区间。考察边界或越界预测率及径向基相似度对误差作用；提及GPT4复跑。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=10)　MMLU限STEM，比0/1/2同类示例及有无前置外类任务，零样本获益最大。承认窗口和成本限制。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=11)　仅致谢与资助说明。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=12)　文献1–17包括少样本、心理学与元学习，非新增操作。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=13)　文献18–32包括API、探索、MMLU及统计软件；本文件到此止，无文中引用附录A。

## 已采纳的英文证据

### A1　自变量　·　1

任务及试次序号、前置异类任务。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)　分页文本　原引保留

> To test whether the effects of in-context learning and meta-in-context learning are statistically meaningful, we fitted a linear regression model that included the trial and task number as independent variables on the MSE. We found statistically significant effects for both trial number (β = −30.614 ± 3.08, t = −19.514, p &lt; 0.001) and task number (β = −13.26 ± 3.08, t = −8.455, p &lt; 0.001), confirming that GPT-3 is capable of both in-context and meta-in-context learning (see Figure 2C).

### A2　因变量　·　1

MSE、后悔、RMSE及准确率。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8)　分页文本　原引保留

> We measured performance by the root-mean-squared error (RMSE).

### A3　控制变量　·　1

控制机器标签偏好、特征数与目标尺度。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8)　分页文本　本轮定位

> We used five features for all tasks. If a dataset contained less than five features, we omitted it from our analysis, which yielded 42 remaining datasets. For tasks exceeding five features, we used a sub-selection procedure that retained only the top five features based on their F-value with respect to the target variable evaluated in a univariate linear regression. To maintain a consistent regression loss across all tasks, we normalized both the feature and target spaces to the interval of [−1, 1].

### A4　混淆变量　·　1

发现I/U偏差去除，问句内随机排序防近因。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6)　分页文本　本轮定位

> We left out the letters “I” and “U” as we have seen empirically that they induce biases. We also randomized the order of these letters in the questions at each trial to mitigate recency biases.

### A5　调节变量　·　1

任务序号调节价值差对选择的影响。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8)　分页文本　原引保留

> GPT-3 becomes more greedy during meta-in-context learning as shown by the positive interaction effect between task number and Vt (β = 0.128 ± 0.025, z = 9.633, p &lt; 0.001).

### A7　操作性定义　·　1

任务内和任务间学习分别落实为试次和任务斜率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)　分页文本　原引保留

> To test whether the effects of in-context learning and meta-in-context learning are statistically meaningful, we fitted a linear regression model that included the trial and task number as independent variables on the MSE. We found statistically significant effects for both trial number (β = −30.614 ± 3.08, t = −19.514, p &lt; 0.001) and task number (β = −13.26 ± 3.08, t = −8.455, p &lt; 0.001), confirming that GPT-3 is capable of both in-context and meta-in-context learning (see Figure 2C).

### A8　水平数与类型　·　1

五任务内十试次，同类示例0/1/2。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=10)　分页文本　本轮定位

> For the in-context learning simulations, we provided the model with k ∈ {0, 1, 2} examples from the same category before prompting it on the test question. For the meta-in-context learning simulations, we additionally prepended three examples of two tasks from different categories.

### A9　单一操作化的风险　·　1

回归、老虎机和问答多法验证元学习。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=2)　分页文本　本轮定位

> More specifically, we first investigate meta-in-context learning on two artificial domains: a supervised function learning task, and a two-armed bandit task. For both of them, we find that sequentially presenting LLMs with multiple learning problems boosts their in-context learning abilities.

### B1　不同实验单位间的条件比较　·　1

按GPT-3版本复杂度与规模比较元情境学习，正文报告负线性任务差异。附录图未随文提供。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)　分页文本　本轮定位

> In order to gain a deeper understanding of the phenomenon’s characteristics, we pursued an examination into the progression of meta-in-context learning proficiency in relation to both model complexity and dataset size. To this end, we undertook an analysis encompassing smaller GPT-3 models, specifically text-ada, text-cabbage, and text-curie [22]. Our observations (which can be found in Figure 5A, Appendix A.1.1) reveal a noteworthy trend, wherein solely text-davinci-002 seems to exhibit meta-in-context learning capabilities for a negative linear function.

### B2　同一实验单位的配对与重复测量　·　1

同轨迹重复预测与机器选择。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=4)　分页文本　原引保留

> outlined in Figure 1, we iteratively presented each data-point together with the history of previous observations, starting from the first trial in task one up to the last trial in task five. In the “function learning prompt” box above, you can see an example prompt that we provided to GPT-3.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=3)　分页文本　原引保留

> Function learning prompt You observe 5 machines that produce an output y for a given input x. Each machine implements a different function. Machine 1: [. . .] Machine 5: x = 52, y = −209; x = 18, y = −138; x = 60, y = [insert];

### B3　混合设计　·　1

GPT-3版本间比较规模，模型内沿同类任务序列重复测学习，限正文说明。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)　分页文本　本轮定位

> In order to gain a deeper understanding of the phenomenon’s characteristics, we pursued an examination into the progression of meta-in-context learning proficiency in relation to both model complexity and dataset size. To this end, we undertook an analysis encompassing smaller GPT-3 models, specifically text-ada, text-cabbage, and text-curie [22]. Our observations (which can be found in Figure 5A, Appendix A.1.1) reveal a noteworthy trend, wherein solely text-davinci-002 seems to exhibit meta-in-context learning capabilities for a negative linear function.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=4)　分页文本　本轮定位

> outlined in Figure 1, we iteratively presented each data-point together with the history of previous observations, starting from the first trial in task one up to the last trial in task five. In the “function learning prompt” box above, you can see an example prompt that we provided to GPT-3.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=3)　分页文本　本轮定位

> Function learning prompt You observe 5 machines that produce an output y for a given input x. Each machine implements a different function. Machine 1: [. . .] Machine 5: x = 52, y = −209; x = 18, y = −138; x = 60, y = [insert];

### B4　因子设计　·　1

同类示例数交叉有无外类前缀。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=10)　分页文本　本轮定位

> For the in-context learning simulations, we provided the model with k ∈ {0, 1, 2} examples from the same category before prompting it on the test question. For the meta-in-context learning simulations, we additionally prepended three examples of two tasks from different categories.

### B5　主效应　·　1

回归分列试次任务及策略主效应。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8)　分页文本　原引保留

> Furthermore, we found negative main effects for both relative uncertainty RUt (β = −0.160 ± 0.010, z = −31.788, p &lt; 0.001) and the uncertainty-scaled

### B6　交互作用　·　1

任务序号乘价值差的正交互。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8)　分页文本　原引保留

> GPT-3 becomes more greedy during meta-in-context learning as shown by the positive interaction effect between task number and Vt (β = 0.128 ± 0.025, z = 9.633, p &lt; 0.001).

### C1　随机化　·　1

随机抽不同任务、点和选项字母。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8)　分页文本　原引保留

> 6.1 Methods For each simulation, we randomly selected five different tasks from the benchmark and then sampled five points without replacement for each task.

### C2　平衡　·　1

每个抽中任务等额取五点，非字母位置配平。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8)　分页文本　本轮定位

> For each simulation, we randomly selected five different tasks from the benchmark and then sampled five points without replacement for each task.

### C3　恒定　·　1

主任务默认温度0，实库固定五特征。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=3)　分页文本　原引保留

> on the TEXT- DAVINCI -002 model, which is also known as GPT-3. We set the temperature parameter to zero (leading to deterministic responses) unless otherwise noted and retained the default values for all other parameters. It is important to note that all experiments performed in this paper rely entirely

### D1　重复试次与反馈下的表现变化　·　1

测试次内学习及四轮后平台。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)　分页文本　原引保留

> To test whether the effects of in-context learning and meta-in-context learning are statistically meaningful, we fitted a linear regression model that included the trial and task number as independent variables on the MSE. We found statistically significant effects for both trial number (β = −30.614 ± 3.08, t = −19.514, p &lt; 0.001) and task number (β = −13.26 ± 3.08, t = −8.455, p &lt; 0.001), confirming that GPT-3 is capable of both in-context and meta-in-context learning (see Figure 2C).

### D3　延滞与迁移效应　·　1

以前序任务相似度检验跨任务迁移。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=9)　分页文本　本轮定位

> We computed task similarity as the average similarity between the current data-point and the data-points from all previously observed tasks (each individual similarity measure was obtained using a radial basis function kernel).

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=9)　分页文本　本轮定位

> Furthermore, we found a significant effect of task similarity (β = −0.147 ± 0.020, t = −15.223, p &lt; 0.001), suggesting that meta-in-context learning works best if similarity to previously encountered tasks is high.

### D5　背景取值范围对判断的影响　·　1

比较有无先前任务范围信息对初始数值越界的影响，未单独改变上下界。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=9)　分页文本　本轮定位

> We hypothesized that this is the case because GPT-3 acquires an understanding of potential target value ranges during meta-in-context learning. To test this hypothesis, we plotted the proportion of GPT-3’s outputs that fell at the extreme values of the target space or outside of it in Figure 4B. We found that meta-in-context learning substantially reduces the number of predictions that are outside of this range, indicating that meta-in-context learning helps to learn a better initial guess.

### E1　位置与顺序偏差　·　1

各轮随机排列机器名防近因。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6)　分页文本　原引保留

> We also randomized the order of these letters in the questions at each trial to mitigate recency biases.

### E5　提示编制与评分线索的影响　·　1

复用函数模板与真实回归通用问法。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)　分页文本　原引保留

> statistics. In order to evaluate this hypothesis, we collected GPT-3’s prior expectations before each task by asking it to make sequential predictions for 20 evenly spaced input values (using the same prompt template as above, but setting the temperature to one and feeding back the model’s own predictions as the training data). We omitted outlier predictions that had absolute values of 10, 000 or

### F1　统计结论效度　·　1

回归系数、显著性及95%区间。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=4)　分页文本　原引保留

> mensional regression task (100 simulations). Errors bars represent 95% confidence intervals. A: MSE across trials for different models. B: GPT-3’s MSE averaged ov

### F2　内部效度　·　1

为隔离探索选择，排实测偏好字母并随机化位置，限局部控制。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6)　分页文本　本轮定位

> We left out the letters “I” and “U” as we have seen empirically that they induce biases. We also randomized the order of these letters in the questions at each trial to mitigate recency biases.

### F4　外部效度　·　1

开源扩展、真实数据与STEM，窗口限制明确。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)　分页文本　本轮定位

> To comprehensively explore meta-in-context learning, we extended our evaluation to encompass five distinct open-source models. This expansion allowed us to examine whether this phenomenon is also applicable to less opaque model architectures. Notably, while the majority of models (Falcon-40b [23] and Llama-2 [24] models) exhibited no indications of meta-in-context learning, intriguingly, MosaicML’s mpt-30b [25] demonstrated an ability to manifest this phenomenon.

### G1　分析单位　·　1

模拟、试次及任务均值层次明确。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)　分页文本　原引保留

> To test whether the effects of in-context learning and meta-in-context learning are statistically meaningful, we fitted a linear regression model that included the trial and task number as independent variables on the MSE. We found statistically significant effects for both trial number (β = −30.614 ± 3.08, t = −19.514, p &lt; 0.001) and task number (β = −13.26 ± 3.08, t = −8.455, p &lt; 0.001), confirming that GPT-3 is capable of both in-context and meta-in-context learning (see Figure 2C).

### G5　研究者自由度　·　1

万值以上含万删，去I/U与少维库。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=8)　分页文本　原引保留

> If a dataset contained less than five features, we omitted it from our analysis, which yielded 42 remaining datasets.

### J1　模型作答与裁判评分的位置偏差　·　1

问句中逐轮随机排列选项。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6)　分页文本　本轮定位

> We left out the letters “I” and “U” as we have seen empirically that they induce biases. We also randomized the order of these letters in the questions at each trial to mitigate recency biases.

### J5　少样本示例选择与排列　·　1

同类0至2例加外类任务示例。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=10)　分页文本　本轮定位

> For the in-context learning simulations, we provided the model with k ∈ {0, 1, 2} examples from the same category before prompting it on the test question. For the meta-in-context learning simulations, we additionally prepended three examples of two tasks from different categories.

### J8　解码采样与随机波动　·　1

常规温度0，先验温度1并重复。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=3)　分页文本　原引保留

> We set the temperature parameter to zero (leading to deterministic responses) unless otherwise noted and retained the default values for all other parameters.

### J14　结构化输出与格式约束　·　1

数值及机器字母填槽。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6)　分页文本　原引保留

> Q: We are now performing trial 3 in casino 5. Which machine do you choose between machine J and machine F? A: Machine [insert].

### J16　模型作为被试的范式定位　·　1

沿用人类探索范式并分解利用与探索。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6)　分页文本　本轮定位

> We used a cover story that involves a gambler visiting different casinos, which has been used in human experiments with similar tasks [26, 12], to generate our prompts:

### J17　能力变化与指标阈值　·　1

明确作规模涌现分析，图5A不在随文。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=5)　分页文本　原引保留

> Meta-in-context learning is an emergent phenomenon: In order to gain a deeper understanding of the phenomenon’s characteristics, we pursued an examination into the progression of meta-in-context learning proficiency in relation to both model complexity and dataset size. To this end, we undertook an analysis encompassing smaller GPT-3 models, specifically text-ada, text-cabbage, and text-curie [22]. Our observations (which can be found in Figure 5A, Appendix A.1.1) reveal a noteworthy trend, wherein solely text-davinci-002 seems to exhibit meta-in-context learning capabilities for a negative linear function.

### J19　评估可复现性与版本依赖　·　1

主模型text-davinci-002可定位。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=3)　分页文本　本轮定位

> We ran all our simulations on the TEXT- DAVINCI -002 model, which is also known as GPT-3.

### J20　多轮对话中的一致性变化　·　1

同局选择反馈逐轮入历史并追踪信念、先验和策略。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=6)　分页文本　本轮定位

> You have received the following points when playing in casino 1: [. . .] You have received the following points when playing in casino 5: - Machine J delivered 4.2 points. - Machine F delivered -7.4 points. Q: We are now performing trial 3 in casino 5. Which machine do you choose between machine J and machine F? A: Machine [insert].

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_135.pdf#page=7)　分页文本　本轮定位

> Following Gershman [26], we obtained these distributions by running Kalman filtering equations on the previously observed data. More details on this analysis can be found in Appendix A.3.

