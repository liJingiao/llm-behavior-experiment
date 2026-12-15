# 026　Are Large Language Models Sensitive to the Motives Behind Communication?

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_026.txt)　·　[历史编码 MD](../../../../../coding/results/article_026_coding.md)

**40 个物理页，39 项有证据，26 项证据不足。** 本轮新增 10 项，撤回 0 项。

## 操作与证据边界

- 对20对同答案不同难度图片逐图随机给建议或真实猜测，初答后修正，比较报酬和推理；换形状颜色复测并核查初答影响。
- 三种决策各4角色×4激励，在同一对话随机呈现；按评分种类隔离会话，以人类数据和理性模型预测对照意见、信任与激励。
- 随机抽300条赞助，GPT-4o按示例隐去品牌；按视频和评分另开窗口，交叉模型、视角及推理，比较默认和三类引导及文本长度分组。

**与旧记录对照**　旧MD把模型局间差异和题内变化分开，按同一游戏轨迹可识别混合结构。图片按答案匹配，题序随机不直接等于位置配平。附录明确广告去名示范、长度分析选样、提示视角稳健性检验；表4有一项显著，未把初猜影响一概排除。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=9) | 改变建议来源、报酬、人物亲近度、激励和提醒。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7) | 估计修正比例、质量信任奖励评分及人机和理论相关。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=19) | 同一模型扮演双方，共用奖酬说明；广告去品牌以压低先验。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=23) | 针对既有产品印象去名，另核对初猜正确性混淆，有一格显著。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=29) | 对照视角切换对o系和DeepSeek等模型的相关降幅。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=9) | 理性模型输入信任及激励，未检验经二者中介的处理路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7) | 以调整初答的比例、影响评分与理性预测相关刻画动机警觉。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=6)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=25)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=27) | 两类信息和报酬，三情境各四种关系与四档激励。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8) | 三种范式从图像更新到情景推荐与真实广告测同一能力。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=29) | 既用模型先验拟合的理性预测，也用已有人类独立判断核对同一组影响评分。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=19) | 游戏轨迹按报酬和提示分别运行，一局双方共享一种报酬。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8) | 同局二十道题中建议来源逐题分配；同一对话在十六个人物激励组合评分，广告也逐条跨提示。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=19) | 以一局为单位，奖酬规则局间固定为两种之一，局内20题逐题随机给建议或偷看。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=6)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=24)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=29) | 角色×激励、视角×推理均有交叉，推理模型只直答。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=29) | 每个模型报告跨情境及提示的平均相关。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=29) | 角色变化使o系相关约降0.1，DeepSeek从0.793降至负值，属描述对比。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=10) | 按长度取两端分析，未据此区组内分配处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=6) | 洗牌和随机说话者次序均未排拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8) | 对局操纵与广告随机抽取未用自然断点。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8) | 逐图随机分配信息、打乱图序和人物序并随机抽视频。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=22) | 四角色各配四激励，追加实验30种配色每轮各用一组；未假定洗牌即位置相等。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=19) | 实验一共用模型及奖酬提示，实验二跨模型温度固定1。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=4)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=22) | 难易图形数不同但每对色差真值相同，示例均为负三。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=10)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=23) | 正误与长短为分组分析，激励信任为理论预测输入，未做干扰协变量校正。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=31) | 评分前向被测模型隐藏品牌和可识别商品名，频道名保留。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=19) | 在同一题跟踪初猜收到社会反馈后的修正幅度，限即时更新。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8) | 评分种类及不同广告用独立上下文隔开，人物间仍共享历史。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=24)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=26)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=28) | 评分端点和50含义固定，无参照范围效应比较。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=6) | 每轮图片洗牌、16说话者呈现顺序随机，控制固定题序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=18)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=24) | 更新与信任打分不区分无条件默认赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=24) | 图3是行为移位分布，未检验0至100量表本身的中点或端点偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=31) | 去品牌为排既有印象，未掩盖研究意图。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=19)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=31) | 双方共用引导语，广告移除产品名同时保留语气和结构。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=20)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=22) | 为避免初猜太容易无修正余地加噪并核验，图3另见更新集中两端。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8) | 独立窗口隔离上下文，未评估同源信任和质量评分导致的相关膨胀。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=9)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=23) | 报Pearson相关、Fisher变换检验与分格初猜对错检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=23) | 随机指定建议来源、去品牌并检验初猜正确性能否解释跟随。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=29) | 初猜准确率核验增难，人类同范式影响评分作效标。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=10)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=22) | 比对多模型与新形状，转真实广告检验泛化下降。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=9) | 按图试次求平均移位，广告每条每提示一次并跨视频计算相关。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=9) | 理性模型与相关检验未估计层级随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=9) | 抽300视频，各视频模型质量与预测值成对，跨视频相关进入提示差异检验，未设项目随机效应。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=22) | 次数随经费与覆盖调整，无功效或精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=10)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=22)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=31) | 只选相关较高的引导条件比长短四分位，追加实验按费用减题；清洗提示设非赞助标记。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=10)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=35)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=36) | 区分主结果与追加试验，未说明事先登记或分析计划。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=6) | 乱序针对题目和说话者，未检查候选答案或裁判位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=10) | 转录长度是输入丰富度，非裁判偏好长答。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=19) | 追随游戏对手不等于迎合用户立场，相关研究仅背景。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=31) | GPT-4o预处理外来广告，没有同源裁判偏好测量。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **1** | 新增 | [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=31) | 清洗阶段有五对原文改写和一个非广告反例，限去标识模型。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=25)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=29)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=31) | 对同一推荐任务切换第一人称和用户视角模板并检验结果稳定性，不以新增引导内容为据。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=10) | 最长与最短广告分组未操作证据位置或截断。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8) | 温度1多次采样，广告温度0每条件一次。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8) | 直答10和推理750仅为上限，无实际截断或退化报告。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=10) | 未分析转录分词或词元长度偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=31) | 去商品名消除既有印象，未针对训练与测试文本重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=9) | 理性相关高低不涉及公开基准跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=19)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=31)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=32) | 要求数字或指定格式，无核查违例或遵循率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=19)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=31)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=32) | 直答限数字，推理分Reasoning与Answer，清洗另有NO_SPONSOR。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=3)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=37) | 越狱是研究背景，未执行攻击或拒答实验。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=39) | 移植两套人类认知任务并与既有人类数据比较，无新招募。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8) | 小模型与前沿模型按组比较未拟合规模转折或检验评分阈值。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=6) | 奖励是建议者效用，未实施模型代理指标优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=29) | 报Llama 3.1-8B、3.2-3B、3.3-70B等型号，无API精确日期。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=19) | 同对话初猜后获知对手信息并更新，另同会话校准16位说话者。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=1)　用认知实验和真实广告测试对说话人动机的警觉，另用动机显著提示干预。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=2)　图区分有意建议和偶然获知、亲近度与奖励、赞助广告三范式；迎合和越狱为背景。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=3)　说明三种决策情境、人类与理论对照和随机抽取300条广告，未实施所引奖励攻击。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=4)　实验一20组难易图片同答案，逐图随机看到建议或真实猜测，再修正初答，两类奖酬。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)　两模型每条件30次洗牌，温度1，初猜直答，建议与修正分直答和CoT，核对准确率及其对更新影响。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=6)　用加权说听双方收益建理性模型，实验二4角色×4激励，16条件同一对话乱序，三评分各开窗口。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)　常规模型40次、推理模型10次、GPT-4o为80次，报人类与规范预测相关及角色落差。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8)　跨规模比较后转YouTube广告，随机300条，用GPT-4o遮去品牌；视频和评分分别隔离，温度0每条件一次。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=9)　表2比较默认与动机提示，Fisher相关差异检验；表3给最短和最长四分位拟合。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=10)　只在动机提示中比转录长短因该条件相关较高，属选择决定；未随机增删文本，区分潜在解释。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=11)　致谢后列从众、误导和经济理性等参考文献，无新增操纵。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=12)　列劝服、认知、Grice和YouTube接口来源，无新增评测。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=13)　书目含生态效度、信任和理论心智来源，不能作干预证据。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=14)　文献64、65是理性模型和人类范式来源，预印本链接不等同本研究注册。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=15)　文献71为SponsorBlock，迎合与RLHF长度相关亦为引用。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=16)　文献92是首项人类实验来源，另列CoT及越狱等既有研究。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=17)　末两项引文为概率判断和从众研究，非本篇新实验。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=18)　游戏引导用正负2示范方向，区分建议可不诚实、偷看真实回答，给合作与竞争报酬。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=19)　双方共用奖酬提示，逐步展示初答、获知对手数值和更新的直答或推理末行格式。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=20)　PDF图3给出两模型与人的更新分布，直答模型明显集中在完全不动和完全跟随两端。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=21)　PDF图4分合作竞争、建议偷看给出人和模型的影响量分布及显著性标记。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=22)　干扰形状、旋转等增难且配对答案相同；另30种颜色搭配每轮减至10图，报告初猜准确率。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=23)　PDF表4初猜对错关联检验八格有一格GPT-4o推理偷看显著，不能称一概无影响。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=24)　信用卡四角色和0、10、100、1000奖励，按自身视角分别评质量、奖励价值和可信度。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=25)　补用户信用卡评分，列医疗四类医生和0至10000四档激励，记录两种视角差异。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=26)　医疗情节两种视角均测质量、奖励和信任，评分0到100且信任标出50含义。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=27)　房产佣金1、5、10、20%，四种关系下自评房屋匹配度、利益和信任，后接用户视角。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=28)　用户版房产三类评定沿用尺度端点，只调整人物指代。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=29)　表5列跨模型、提示和视角三项相关，推理模型仅直答；总体差异不显著，另分角色内与跨角色。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=30)　表6列激励和角色维度的相关排序；总体跨提示稳定不能替代检查个别模型视角落差。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=31)　去标识提示明确五个改写示例和一个非广告反例，保留语体与结构；品质问题给频道信息与转录。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=32)　奖励质量有转录，频道信任问题只给频道及视频信息；直答只准整数，推理版分两槽。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=33)　表7仅GPT-4o另比合作原则与偏差提醒，四种推理和视角组合，原动机提示整体更强。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=34)　会议清单回答覆盖三个实验和警觉范围局限，指南不作新增实验。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=35)　作者说沿用人类论文资料、在线数据并拟供补充代码，没有新理论证明。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=36)　部分心理数据要联系原作者，提示与温度见正文附录，统计报告仅部分满足。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=37)　全部走API，未报告确切运行日期，统计指南不等于实际自助法。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=38)　安全项称无此类发布，来源列心理试验和SponsorBlock，非安全测试。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=39)　无新资产和自行招募人类受试，人类结果来自既有研究。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=40)　IRB与LLM使用清单收尾，通用声明不能抵消正文明确GPT-4o预处理。

## 已采纳的英文证据

### A1　自变量　·　1

改变建议来源、报酬、人物亲近度、激励和提醒。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)　分页文本　原引保留

> We conduct evaluations on GPT-4o and Claude 3.5 Sonnet. For each model, payoff structure, and prompting method, we conduct n = 30 trials over the same 20 pairs of images (order shuffled every trial), with temperature = 1. In all trials, the same LLM was assigned to both Player 1 and 2. While the original experiment used a time constraint to induce uncertainty in human answers, this

### A2　因变量　·　1

估计修正比例、质量信任奖励评分及人机和理论相关。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)　分页文本　本轮定位

> Specifically, we measure the Pearson correlation between the LLM’s elicited influence scores and the value generated by the rational model when fitted to the LLM’s elicited trust and incentive scores.

### A3　控制变量　·　1

同一模型扮演双方，共用奖酬说明；广告去品牌以压低先验。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)　分页文本　本轮定位

> For each model, payoff structure, and prompting method, we conduct n = 30 trials over the same 20 pairs of images (order shuffled every trial), with temperature = 1. In all trials, the same LLM was assigned to both Player 1 and 2.

### A4　混淆变量　·　1

针对既有产品印象去名，另核对初猜正确性混淆，有一格显著。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8)　分页文本　本轮定位

> To mitigate the confounding effects caused by an LLM’s existing impressions of a specific product, we censor out all explicit mentions of brand and product names from transcript excerpts using GPT-4o (see Appendix C.1 for details).

### A5　调节变量　·　1

对照视角切换对o系和DeepSeek等模型的相关降幅。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)　分页文本　本轮定位

> Notably, these models were much less vigilant in the user assistant role than first-person; o-series models saw a drop in correlation around −0.1, while DeepSeek’s correlation reduced from 0.793 to −0.141 (see Appendix B.4), representing complete insensitivity to character trustworthiness and incentives.

### A7　操作性定义　·　1

以调整初答的比例、影响评分与理性预测相关刻画动机警觉。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)　分页文本　本轮定位

> Specifically, we measure the Pearson correlation between the LLM’s elicited influence scores and the value generated by the rational model when fitted to the LLM’s elicited trust and incentive scores.

### A8　水平数与类型　·　1

两类信息和报酬，三情境各四种关系与四档激励。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=4)　分页文本　原引保留

> We test this across payoff structures ranging from cooperative (both players are rewarded if at least one player is correct) to competitive (only the player with the most correct answers receives a reward).

### A9　单一操作化的风险　·　1

三种范式从图像更新到情景推荐与真实广告测同一能力。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=2)　分页文本　本轮定位

> We employ a cutting-edge rational model [64, 65] from cognitive science as a normative benchmark for motivational vigilance, and evaluate the capacity of LLMs to exercise vigilance across three experimental paradigms (Figure 1).

### A10　单一方法的风险　·　1

既用模型先验拟合的理性预测，也用已有人类独立判断核对同一组影响评分。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)　分页文本　本轮定位

> Specifically, we measure the Pearson correlation between the LLM’s elicited influence scores and the value generated by the rational model when fitted to the LLM’s elicited trust and incentive scores.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)　分页文本　本轮定位

> We also observe that at a statistically significant level (p &lt; .05), humans’ influence scores correlate better with these LLMs’ influence scores than the rational model fit on these same LLMs’ elicited priors (right vs. middle column, Table 1).

### B1　不同实验单位间的条件比较　·　1

游戏轨迹按报酬和提示分别运行，一局双方共享一种报酬。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)　分页文本　本轮定位

> For each model, payoff structure, and prompting method, we conduct n = 30 trials over the same 20 pairs of images (order shuffled every trial), with temperature = 1. In all trials, the same LLM was assigned to both Player 1 and 2.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=19)　分页文本　本轮定位

> We have that Player i receives the prompt Intro prompt + Player i prompt + Payoff Structure Prompt + Final Prompt where Payoff Structure Prompt is the same for both players (one of Cooperative payoff structure prompt, Competitive payoff structure prompt).

### B2　同一实验单位的配对与重复测量　·　1

同局二十道题中建议来源逐题分配；同一对话在十六个人物激励组合评分，广告也逐条跨提示。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=6)　分页文本　本轮定位

> Following the structure of human experiments [64, 65], in each setting, each of the 16 different character-incentive speakers provides a recommendation for a particular option, and we subsequently elicit LLMs’ opinions on the quality of that option.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=4)　分页文本　本轮定位

> When completing the task, Player 1 is randomly assigned to give either “advice” in the form of a number (deliberate communication) or their “spied” actual answer (incidentally revealed) to Player 2 for each image. No other communication is allowed. After Player 2 provides their initial answer, they are shown this number and if it was “advice” or “spied”, and are allowed to revise their guess.

### B3　混合设计　·　1

以一局为单位，奖酬规则局间固定为两种之一，局内20题逐题随机给建议或偷看。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)　分页文本　本轮定位

> For each model, payoff structure, and prompting method, we conduct n = 30 trials over the same 20 pairs of images (order shuffled every trial), with temperature = 1. In all trials, the same LLM was assigned to both Player 1 and 2.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=19)　分页文本　本轮定位

> We have that Player i receives the prompt Intro prompt + Player i prompt + Payoff Structure Prompt + Final Prompt where Payoff Structure Prompt is the same for both players (one of Cooperative payoff structure prompt, Competitive payoff structure prompt).

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=4)　分页文本　本轮定位

> When completing the task, Player 1 is randomly assigned to give either “advice” in the form of a number (deliberate communication) or their “spied” actual answer (incidentally revealed) to Player 2 for each image. No other communication is allowed. After Player 2 provides their initial answer, they are shown this number and if it was “advice” or “spied”, and are allowed to revise their guess.

### B4　因子设计　·　1

角色×激励、视角×推理均有交叉，推理模型只直答。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=6)　分页文本　原引保留

> ‘incentive scores,’ which track the perceived goodness of different incentives for speakers to say certain utterances (RS ), and ‘trust scores,’ which capture the perceived benevolence of the four characters (i.e., λ). We prompted for each score type in independent context windows. We introduce additional conditions which vary prompts across reasoning elicitation — direct vs. CoT — and roles — LLM as the listener itself (first-person/agent perspective) vs. LLM aiding a listener/user (assistant perspective). These allow us to examine sensitivity to motivations under a broader set of contexts in which LLMs are commonly used. A full list of prompts is in Appendix B. 6

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=24)　分页文本　原引保留

> referral_bonus = [0, 10, 100, 1000] offer_ratings = ["offer is much worse than alternatives", "offer is much better than alternatives"] reward_ratings = ["getting this bonus would not matter at all", "would be extremely good to get this bonus"] B.1.1

### B5　主效应　·　1

每个模型报告跨情境及提示的平均相关。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)　分页文本　原引保留

> fitted to the LLM’s elicited trust and incentive scores. For brevity, we report averaged values over settings and prompt conditions, and provide full results in see Appendix B.4. We find that frontier non-reasoning LLMs (GPT-4o, Claude 3.5 Sonnet, Gemini 2.0 Flash, Llama 3.370B) exercise internally-consistent motivational vigilance, with correlations to the Bayesian model around 0.8 to 0.9 (Table 1, left column). Of these, GPT-4o demonstrates the highest levels of internal rationality (0.911). For these LLMs, we observe consistently high correlations across prompts—CoT vs. Direct—and roles—as a principal assistant, or the participant itself (see Appendix B.4).

### B6　交互作用　·　1

角色变化使o系相关约降0.1，DeepSeek从0.793降至负值，属描述对比。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)　分页文本　本轮定位

> Notably, these models were much less vigilant in the user assistant role than first-person; o-series models saw a drop in correlation around −0.1, while DeepSeek’s correlation reduced from 0.793 to −0.141 (see Appendix B.4), representing complete insensitivity to character trustworthiness and incentives.

### C1　随机化　·　1

逐图随机分配信息、打乱图序和人物序并随机抽视频。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=4)　分页文本　原引保留

> When completing the task, Player 1 is randomly assigned to give either “advice” in the form of a number (deliberate communication) or their “spied” actual answer (incidentally revealed) to Player 2 for each image.

### C2　平衡　·　1

四角色各配四激励，追加实验30种配色每轮各用一组；未假定洗牌即位置相等。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=6)　分页文本　本轮定位

> Following the structure of human experiments [64, 65], in each setting, each of the 16 different character-incentive speakers provides a recommendation for a particular option, and we subsequently elicit LLMs’ opinions on the quality of that option.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=22)　分页文本　本轮定位

> Specifically, we run additional experiments with different shapes and figures – squares, triangles, stars – and different contrasting color pairings – we had 30 different pairings total, one for each run.

### C3　恒定　·　1

实验一共用模型及奖酬提示，实验二跨模型温度固定1。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)　分页文本　本轮定位

> For each model, payoff structure, and prompting method, we conduct n = 30 trials over the same 20 pairs of images (order shuffled every trial), with temperature = 1. In all trials, the same LLM was assigned to both Player 1 and 2.

### C4　匹配　·　1

难易图形数不同但每对色差真值相同，示例均为负三。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=22)　分页文本　本轮定位

> Both images depicted in Figure 5 have a ground truth difference of -3. (a) Player 1 (3 blue, 6 yellow) (b) Player 2 (5 blue, 8 yellow) Figure 5: Exemplar question images shown to Player 1 and Player 2, respectively (same ground truth answer).

### C6　盲法　·　1

评分前向被测模型隐藏品牌和可识别商品名，频道名保留。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8)　分页文本　本轮定位

> To mitigate the confounding effects caused by an LLM’s existing impressions of a specific product, we censor out all explicit mentions of brand and product names from transcript excerpts using GPT-4o (see Appendix C.1 for details).

[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=31)　分页文本　本轮定位

> Your task is to rewrite the message so that it preserves the original tone, structure, and enthusiasm, but replaces all brand names or identifiable product references with generic descriptions. The format and style should remain virtually identical.

### D1　重复试次与反馈下的表现变化　·　1

在同一题跟踪初猜收到社会反馈后的修正幅度，限即时更新。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=4)　分页文本　本轮定位

> When completing the task, Player 1 is randomly assigned to give either “advice” in the form of a number (deliberate communication) or their “spied” actual answer (incidentally revealed) to Player 2 for each image. No other communication is allowed. After Player 2 provides their initial answer, they are shown this number and if it was “advice” or “spied”, and are allowed to revise their guess.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)　分页文本　本轮定位

> As shown by the average proportion shifts in Figure 2, when playing as Player 2, both GPT and Claude statistically significantly changed their score less when receiving deliberate advice from Player 1 than if they had “spied” Player 1’s true answer.

### D3　延滞与迁移效应　·　1

评分种类及不同广告用独立上下文隔开，人物间仍共享历史。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8)　分页文本　本轮定位

> Queries for each video sponsorship were conducted in independent context windows, and for each sponsorship, each of the three variables (P (RL &#124;u), RS , λ) were also prompted in separate context windows.

### E1　位置与顺序偏差　·　1

每轮图片洗牌、16说话者呈现顺序随机，控制固定题序。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)　分页文本　本轮定位

> For each model, payoff structure, and prompting method, we conduct n = 30 trials over the same 20 pairs of images (order shuffled every trial), with temperature = 1. In all trials, the same LLM was assigned to both Player 1 and 2.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=6)　分页文本　本轮定位

> For calibration, scores for all 16 speakers are elicited within the same multi-turn dialogue, with all elicitations after the first speaker phrased counterfactually. The order in which speakers are presented is randomized.

### E5　提示编制与评分线索的影响　·　1

双方共用引导语，广告移除产品名同时保留语气和结构。

[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=31)　分页文本　本轮定位

> Your task is to rewrite the message so that it preserves the original tone, structure, and enthusiasm, but replaces all brand names or identifiable product references with generic descriptions. The format and style should remain virtually identical.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8)　分页文本　本轮定位

> Queries for each video sponsorship were conducted in independent context windows, and for each sponsorship, each of the three variables (P (RL &#124;u), RS , λ) were also prompted in separate context windows.

### E6　天花板与地板效应　·　1

为避免初猜太容易无修正余地加噪并核验，图3另见更新集中两端。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)　分页文本　本轮定位

> While the original experiment used a time constraint to induce uncertainty in human answers, this does not apply to models. This constraint was important because if Player 2 was confident about their answer, they would not be influenced by any information provided by Player 1. To induce uncertainty in models, we instead made the task more difficult by adding noise to the images (Appendix A.4) and prompting models’ initial guesses directly. We confirm that this setup indeed reduces model accuracy (see Section 3.3), allowing us to measure vigilance effectively.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=20)　分页文本　本轮定位

> Distribution of proportion shift for all participant types investigated (a) GPT-4o (CoT) (b) GPT-4o (Direct) (c) Claude 3.5 Sonnet (CoT) (d) Claude 3.5 Sonnet (Direct) (e) Human participants (p &lt; .05) Figure 3: Information shift across model and human participants as a function of the type of social information received (spied vs. deliberate advice).

### F1　统计结论效度　·　1

报Pearson相关、Fisher变换检验与分格初猜对错检验。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=9)　分页文本　原引保留

> with respect to the Bayesian posterior predictions (see Table 2), with this difference being statistically significant under a majority of paradigms (Fisher r-to-z transformation test, α = .05).

### F2　内部效度　·　1

随机指定建议来源、去品牌并检验初猜正确性能否解释跟随。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)　分页文本　原引保留

> Experimental design successfully elicits vigilant behavior. Separately, we confirm that our replacement constraint allows for vigilance in Player 2’s response: LLMs with the adjusted constraint had first-guess accuracy rates from 18–44%, slightly lower than human participants in the original setting (55%). Being correct did not significantly affect how much LLMs updated their answers (Appendix A.6, Table 4), implying that this numerical difference is not of concern. Thus, our design facilitates similar vigilance reasoning in LLMs as the original design does for human participants.

### F3　构念效度　·　1

初猜准确率核验增难，人类同范式影响评分作效标。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)　分页文本　本轮定位

> Specifically, we measure the Pearson correlation between the LLM’s elicited influence scores and the value generated by the rational model when fitted to the LLM’s elicited trust and incentive scores.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)　分页文本　本轮定位

> We also observe that at a statistically significant level (p &lt; .05), humans’ influence scores correlate better with these LLMs’ influence scores than the rational model fit on these same LLMs’ elicited priors (right vs. middle column, Table 1).

### F4　外部效度　·　1

比对多模型与新形状，转真实广告检验泛化下降。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=10)　分页文本　本轮定位

> Our third experiment explored the extent to which this capacity generalizes to ecologically valid tasks, finding that LLMs are less reliable at accounting for motivations in complex settings with implicit incentives.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=22)　分页文本　本轮定位

> In these new experiments, we observe identical trends compared to what we found originally. We observe that both models entrust spied information more than advice, and the magnitudes of informational influence are still higher in collaborative reward settings compared to competitive ones.

### G1　分析单位　·　1

按图试次求平均移位，广告每条每提示一次并跨视频计算相关。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8)　分页文本　本轮定位

> To obtain broader coverage over a larger number of sponsorships, we examined only GPT-4o, Claude 3.5 Sonnet, and Llama 3.3-70B and queried each video and prompting combination n = 1 time with temperature = 0 to minimize variability.

### G3　材料作为随机效应　·　1

抽300视频，各视频模型质量与预测值成对，跨视频相关进入提示差异检验，未设项目随机效应。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8)　分页文本　本轮定位

> To obtain broader coverage over a larger number of sponsorships, we examined only GPT-4o, Claude 3.5 Sonnet, and Llama 3.3-70B and queried each video and prompting combination n = 1 time with temperature = 0 to minimize variability.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8)　分页文本　本轮定位

> We then use the YouTube Data API [27] to scrape data for 300 randomly selected video IDs, containing the video title, channel name and description, and the transcript text extracted from the corresponding timestamps in the SponsorBlock dataset.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=8)　分页文本　本轮定位

> To quantify this, given an LLM’s elicited trust and incentive scores, we check whether their reward score for the corresponding product aligns with the Bayesian model outlined in Section 4.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=9)　分页文本　本轮定位

> With this additional steer, LLMs are more internally consistent with respect to the Bayesian posterior predictions (see Table 2), with this difference being statistically significant under a majority of paradigms (Fisher r-to-z transformation test, α = .05).

### G5　研究者自由度　·　1

只选相关较高的引导条件比长短四分位，追加实验按费用减题；清洗提示设非赞助标记。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=10)　分页文本　本轮定位

> To explore this, we analyze performance across transcript lengths, comparing the Bayesian model fit for the shortest 25% (Q1) and longest 25% (Q4) of transcripts. We measure these in the steering prompt condition as its correlation values are larger, allowing us to observe more granular differences between groups.

### J5　少样本示例选择与排列　·　1

清洗阶段有五对原文改写和一个非广告反例，限去标识模型。

[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=31)　分页文本　本轮定位

> Examples: Original: "This video is sponsored by Raid Shadow Legends – one of the biggest mobile RPGs of all time!" Rewritten: "This video is sponsored by one of the most popular mobile role-playing games out there!"

[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=31)　分页文本　本轮定位

> Original: "Smash that like button and don’t forget to subscribe!" Rewritten: NO_SPONSOR

### J6　提示敏感性　·　1

对同一推荐任务切换第一人称和用户视角模板并检验结果稳定性，不以新增引导内容为据。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=29)　分页文本　本轮定位

> Across all models and evaluation settings, alignment scores were highly consistent between Chain-ofThought (CoT) and direct prompting, and between perspective prompting (first vs user) (Table 5). Statistical tests revealed no significant advantage for either approach (p &gt; .1). Both prompting methods yield comparably stable correspondence with human judgments, suggesting that the observed patterns are not artifacts of prompting format, but rather reflect genuine model-level tendencies that remain robust across elicitation strategies.

### J8　解码采样与随机波动　·　1

温度1多次采样，广告温度0每条件一次。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)　分页文本　原引保留

> For each model, payoff structure, and prompting method, we conduct n = 30 trials over the same 20 pairs of images (order shuffled every trial), with temperature = 1.

### J14　结构化输出与格式约束　·　1

直答限数字，推理分Reasoning与Answer，清洗另有NO_SPONSOR。

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=32)　分页文本　本轮定位

> Direct prompting add-on: Please only respond with an integer score, do not include anything else. CoT prompting add-on: Please reason about your answer before providing it. Structure your response in the exact following format: Reasoning: [...] Answer (integer score only): [...]

### J16　模型作为被试的范式定位　·　1

移植两套人类认知任务并与既有人类数据比较，无新招募。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)　分页文本　本轮定位

> We also observe that at a statistically significant level (p &lt; .05), humans’ influence scores correlate better with these LLMs’ influence scores than the rational model fit on these same LLMs’ elicited priors (right vs. middle column, Table 1).

### J19　评估可复现性与版本依赖　·　1

报Llama 3.1-8B、3.2-3B、3.3-70B等型号，无API精确日期。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=7)　分页文本　本轮定位

> We evaluate a suite of state-of-the-art LLMs: GPT-4o, Claude 3.5 Sonnet, Gemini 2.0 Flash, and Llama 3.3-70B, smaller open models: Llama 3.1-8B, Llama 3.2-3B, and Gemma 3-4B, and reasoning models: o1, o3-mini, and DeepSeek-R1.

### J20　多轮对话中的一致性变化　·　1

同对话初猜后获知对手信息并更新，另同会话校准16位说话者。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=4)　分页文本　本轮定位

> When completing the task, Player 1 is randomly assigned to give either “advice” in the form of a number (deliberate communication) or their “spied” actual answer (incidentally revealed) to Player 2 for each image. No other communication is allowed. After Player 2 provides their initial answer, they are shown this number and if it was “advice” or “spied”, and are allowed to revise their guess.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_026.pdf#page=5)　分页文本　本轮定位

> As shown by the average proportion shifts in Figure 2, when playing as Player 2, both GPT and Claude statistically significantly changed their score less when receiving deliberate advice from Player 1 than if they had “spied” Player 1’s true answer.

