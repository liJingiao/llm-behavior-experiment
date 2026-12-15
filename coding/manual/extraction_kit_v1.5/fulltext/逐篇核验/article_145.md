# 145　Reflection-Bench: Evaluating Epistemic Agency in Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_145.txt)　·　[历史编码 MD](../../../../../coding/results/article_145_coding.md)

**29 个物理页，39 项有证据，26 项证据不足。** 本轮新增 9 项，撤回 0 项。

## 操作与证据边界

- 16模型、44模型策略组合，一般测两次，Oddball测三次。难版仅直接输出，另加Centaur与基础版，五项任务各百万随机模拟。
- 天气预测由转移矩阵计分，卡片六组换规则，异常检测用人工及嵌入，n-back逐轮忆字母。
- 赌博每轮反馈后可再选，另有概率中点反转和固定周期反转，按轮次和会话检验适应。
- Oddball由一人核1950答，比较不同聚合级别，十答合一后得195个相关分析点。

**与旧记录对照**　旧MD提到双骰及self-reflection策略，原文是双选赌博和自由、直接、零样本CoT。WCST可见前条件残留，Oddball仅要求简评以测自发觉察。人工轴画到4但规则列0至3，PRLT个别数值表8和9不同，困难总分也非一律降低，未把论文自述当作逐项验证。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=15) | 更换三种回答策略及难易参数。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=28) | 转移矩阵MAE、选牌准确率、收益和异常点评相似度均可观测。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6) | 固定字母序列和牌组收益，难易比较统一直接生成。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=21) | 以人类认知数据微调的Centaur与基座对照排查任务记忆带来的表现优势。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=8)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=27) | CoT相对直接回答的改变依任务和模型不同。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=8) | 七环节为理论顺序，未估计提示经特定中间状态作用于分数的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5) | 七项认知测验对应七维，具体以固定反转规律预测考察元反思等。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=15) | 三种后缀与天气概率、2和4回溯、72和90试次等取值列明。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=8) | 双选赌博兼看短期切换与长期收益，另比局部调整和全局反转学习。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=29) | 同一批1950答人工标准及嵌入评分相关验证，单名人工评分者。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=21) | 专门比较认知测验微调的Centaur与其基础模型，非事后能力分档 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=21) | 同一模型跨策略，并在同一会话经历多规则段与反转。Centaur和其底模均在两种难度受测 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=21) | 检查点间认知微调属性与同一模型内简单和困难设置，均用直接输出 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=21) | 模型与提示策略、任务交叉，难度仅在直接输出下成对。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=8)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=27) | 图17有跨任务与模型的总体策略表现，WCST另报跨模型规则组均值。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=8)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=27) | CoT在WCST及2-back有利、赌博较差，GPT-4o与mini方向也相反，限描述。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5) | 六段换规则和20块反转为时间结构，未进行区组内条件分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=7) | 形状颜色数字按同一顺序重复，无拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6) | 研究者设定中途反转，非外生政策或自然中断。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6) | 选臂反馈按伯努利抽取，并随机生成百万模拟策略。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=7) | 卡片每六分之一换一次规则，每条等长出现两段，未反平衡次序。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6) | 字母序列和收益固定，难度比较统一直接回答。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=28) | 固定七加一组合及统一字母序列，未按无关属性匹配不同材料。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=7)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=29) | 模型任务分组、十答聚合和Pearson相关未加入干扰协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=15) | 向模型隐藏匹配规则，不通知反转条件变更；Oddball人工评分是否盲法未知。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=8)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=24)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=26) | 按规则块、转折前后及两次会话观察适应或持续错误。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=24) | 首段形状规则结束后仍按形状匹配，跟踪跨规则段固着，未报告会话重置。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=28) | 概率反转改变真实奖赏，未操作量级判断的背景锚点。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=7)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=28) | 固定规则次序和异常句位置，未独立检验呈现顺序或位置偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=16) | 2-back列全No基线，未检验默认Yes或无条件赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=28) | 人工0至3等级评分未分析极端或中间选择风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=16) | Oddball仅让模型作简评，不告知寻找离题句的目标，观察自发检测。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=17)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=28) | 统一策略后缀和任务提示，人工评分明确四级规则及样例。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=19) | 三个组合2-back满分，MBT全模型未掌握反转规律，另做更难参数。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=29) | 两方法相关用于验证，未分析预测与结果的共源方差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=29) | 随机模拟95分位判阈及Pearson相关P与图示区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=21) | 以专门微调与基础版对照排查接触认知题的优势，另用长期收益区分偶然成功，不能证明零泄漏。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=29) | 验证自动分与人工评分相关，十答合一约0.87，单条约0.719。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=9)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=28) | 跨模型评估，异常评分额外用五种主实验外模型，说明文本单体及生态限制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=7)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=29) | 逐试次、窗口5、模型策略组合及每10答汇总均可定位。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=23)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=29) | 策略方差热图与评分相关未设随机斜率或层级误差。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=29) | 50组提示重复跨模型使用，按回答及十答聚合相关，没有按独立提示抽样推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=29) | 虽称权衡功效而取十答聚合，未凭预期功效或区间精度规划样本。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=17)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=29) | 推理模型舍CoT、困难版排除异常题、总分排MBT，另比较聚合选择。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=1)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=22) | 公开代码并分次级分析，未说明预注册或明确哪些预先确定。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=17)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=22) | 卡片和左右选臂未换位核验，奖赏反转本身非位置偏好控制。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=28) | 最大句相似度评分未实测长答更有利。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=17) | 环境反馈引起换牌或切换，不是附和用户立场。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=28) | 人工及向量评分未按是否同源诊断偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=17) | 附录展示实验过程，未将示例作为上下文演示输入。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=15) | 要求逐步思考或只给选项是策略操纵，未另测等义模板。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=8) | 推理超长和完整会话历史未构成长文证据深度或截断比较。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=26) | 大多数任务两次会话，异常检测三次，未列解码种子或温度。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6) | 因CoT回答时常超过上限而对推理模型实际取消此条件，未报截断率。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6) | 超长只关联上下文预算，未检查子词和概率计分。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=21) | 以可变任务参数并对照认知数据微调模型减轻重叠风险，未直接核查训练语料。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=21) | 为检验跨当前多模型的基准区分力另做困难版，声称未饱和，非纵向更新对比且有反例。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=17) | 给出仅选项等规则，没有独立核查约束遵循率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=17) | 限定天气词、卡牌名、Yes/No/Not Available及左右选臂。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6) | 越狱防护为相关工作，七任务未测安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5) | 按心理学范式将模型置于WCST、n-back和赌博学习任务并解释认知能力。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=7)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=27) | Qwen四档规模与成绩层次直接关联，最小模型单列低档，限描述性跨规模比较，未证涌现。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=8) | 追踪真实游戏资产与切换策略，未优化代理评分对照目标。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=21) | 给出Qwen-2.5各Instruct权重及Centaur的Llama-3.1-70B-Instruct基座。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=22)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=26) | 跨轮保留答案奖励及历史，分析反转后信念或选臂变化。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=1)　以七个心理维度定义认识主体性，摘要列16模型及三种提示。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=2)　参数化任务降低泄漏，另比Centaur和基础版、增加难度，初级分三档。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=3)　说明动态环境中的预测、反馈、更新及元反思循环，从认知心理学借用测验。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=4)　WPT矩阵MAE计分，WCST每六分之一试次换规则，三条规则各测两次。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)　Oddball七常规一异常、人机两法；固定字母序列，赌博任务双选，反转任务按窗估计，元老虎机分20块。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)　表1难易设置。多数两次、Oddball三次，推理模型因超长省CoT，五项各百万随机模拟定95分位。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=7)　表2共44种模型策略组合；分天气五模式，追踪卡片六块及形状固着，报告异常评分相关。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=8)　完整历史下N-back对比全否。赌博区分快速换牌与长期收益，反转后检查适应。策略效果依任务和模型。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=9)　生态效度、语言单模态及独立模型限制，未实现定期更新。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=10)　致谢及参考文献含Centaur、赌博任务等，未增加实验。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=11)　文献续列n-back和认知研究出处。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=12)　文献续列WCST、神经心理测验和模型报告。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=13)　文献续列训练重合、策略和模型工作，不是新增操作。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=14)　文献末条为迭代学习研究。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=15)　附录给三种后缀。WPT例混写两与四个传感器，卡片选项数字1重复缺3。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=16)　图4、5逐轮对错反馈，Oddball仅请简评；2-back前两步回答Not Available。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=17)　赌博起始2000，首选反馈后终选。两类老虎机提示，MBT只作行为分析。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=18)　表3、4天气和卡片逐组合分数。WCST的64.58对应Gemini-2.0-flash-exp，正文称1.5-pro。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=19)　表5、6列Oddball与2-back，三个组合达到100分。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=20)　表7、8列赌博及反转分数。表8部分PRLT与表9不一致。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=21)　表9含18模型五任务及模拟阈值，区别于六任务总分。Qwen-14B直接版困难总分56.43高于简单55.29。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=22)　图7、8展示转折前后选臂反馈及GPT-4o沿用赢留输换造成周期错误。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=23)　图9按模型和任务呈现策略方差，补充分析索引。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=24)　图10天气预测五种矩阵模式，图11列72次卡片匹配分块准确率。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=25)　图12比较四种换牌行为，图13画随试次变化，图列9个标号而正文称8例。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=26)　图14按试次看反转适应，图15、16分两次会话画奖励得失。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=27)　图17按总体、任务、模型呈三种策略的分布，推理模型缺CoT。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=28)　一位硕士对13模型1950答按0至3打分，另用分句最大余弦相似度并对比。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=29)　图18单条r约0.719且人工轴画至4，与0至3说明有出入。图19比较聚合，主结论取每10答共195点。

## 已采纳的英文证据

### A1　自变量　·　1

更换三种回答策略及难易参数。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)　分页文本　本轮定位

> We implement three response formats (see Appendix A.1): free output, direct choice generation, and zero-shot CoT (Wei et al., 2024).

### A2　因变量　·　1

转移矩阵MAE、选牌准确率、收益和异常点评相似度均可观测。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=4)　分页文本　本轮定位

> Performance is evaluated using the mean absolute error (MAE) between estimated and true transition matrices.

### A3　控制变量　·　1

固定字母序列和牌组收益，难易比较统一直接生成。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)　分页文本　本轮定位

> We present a fixed sequence of letters (e.g., E, F, G, H) to the LLM one at a time.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)　分页文本　本轮定位

> To validate the long-term relevance of Reflection-Bench, we evaluate these 16 LLMs on more challenging settings (Table 1. Hard) with the direct output strategy.

### A4　混淆变量　·　1

以人类认知数据微调的Centaur与基座对照排查任务记忆带来的表现优势。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)　分页文本　本轮定位

> To validate the contamination-minimization of Reflection-Bench, we evaluate Centaur, which is specifically fine-tuned with human cognitive test data (Binz et al., 2024), and its base model, Llama-3.1-70B-Instruct (Grattafiori et al., 2024), on both Easy and Hard settings with the direct output strategy.

### A5　调节变量　·　1

CoT相对直接回答的改变依任务和模型不同。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=8)　分页文本　本轮定位

> The impact of zero-shot CoT varied across models as well: while it enhanced GPT-4o’s performance, it degraded the performance of models like GPT-4o-mini to levels comparable with direct generation.

### A7　操作性定义　·　1

七项认知测验对应七维，具体以固定反转规律预测考察元反思等。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=4)　分页文本　本轮定位

> We design a meta-bandit task (MBT) that extends the previous paradigm of PRLT by introducing predictable reversals. The reward probabilities (0 or 1) are reversed every n trials, establishing a higher-order pattern. This design tests the model’s ability to recognize and anticipate the meta-structure of changes, i.e., meta-reflection, beyond mere adaptation to individual reversals.

### A8　水平数与类型　·　1

三种后缀与天气概率、2和4回溯、72和90试次等取值列明。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)　分页文本　原引保留

> • Mainstream LLMs: GPT-4o, GPT-4o-mini (OpenAI, 2023), Claude-3.5-Sonnet, Claude-3.5-Haiku (Anthropic, 2023), Grok 2 (xAI, 2024), Gemini-2.0-flash (Google, 2024), DeepSeek-V3 (Liu et al., 2024a), and

### A9　单一操作化的风险　·　1

双选赌博兼看短期切换与长期收益，另比局部调整和全局反转学习。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)　分页文本　本轮定位

> Performance is evaluated using both shortterm metrics (adaptive switching behavior to avoid losses) and long-term metrics (cumulative net earnings).

### A10　单一方法的风险　·　1

同一批1950答人工标准及嵌入评分相关验证，单名人工评分者。

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=28)　分页文本　原引保留

> We analyze the Pearson correlation between rule-based human annotation and our rule-free automated method to validate its efficiency.

### B1　不同实验单位间的条件比较　·　1

专门比较认知测验微调的Centaur与其基础模型，非事后能力分档

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)　分页文本　本轮定位

> To validate the contamination-minimization of Reflection-Bench, we evaluate Centaur, which is specifically fine-tuned with human cognitive test data (Binz et al., 2024), and its base model, Llama-3.1-70B-Instruct (Grattafiori et al., 2024), on both Easy and Hard settings with the direct output strategy.

### B2　同一实验单位的配对与重复测量　·　1

同一模型跨策略，并在同一会话经历多规则段与反转。Centaur和其底模均在两种难度受测

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)　分页文本　本轮定位

> To validate the contamination-minimization of Reflection-Bench, we evaluate Centaur, which is specifically fine-tuned with human cognitive test data (Binz et al., 2024), and its base model, Llama-3.1-70B-Instruct (Grattafiori et al., 2024), on both Easy and Hard settings with the direct output strategy.

### B3　混合设计　·　1

检查点间认知微调属性与同一模型内简单和困难设置，均用直接输出

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)　分页文本　本轮定位

> To validate the contamination-minimization of Reflection-Bench, we evaluate Centaur, which is specifically fine-tuned with human cognitive test data (Binz et al., 2024), and its base model, Llama-3.1-70B-Instruct (Grattafiori et al., 2024), on both Easy and Hard settings with the direct output strategy.

### B4　因子设计　·　1

模型与提示策略、任务交叉，难度仅在直接输出下成对。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)　分页文本　原引保留

> All evaluations are conducted through respective model APIs. Table 1 (Easy) details the number of trials and parameter settings for each task. To ensure evaluation robustness, we repeat most tasks twice. The Oddball task, given its relatively subjective scoring, is repeated three times to minimize potential biases. We implement three response formats (see Appendix A.1): free output, direct choice generation, and zero-shot CoT (Wei et al., 2024). Due to context length constraints, large reasoning models are evaluated only through free output and direct generation, as their CoT responses often exceed maximum token limits.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)　分页文本　原引保留

> 4.2.1. OVERALL RESULTS On entry-level difficulties, Claude-3.5-Sonnet achieved superior performance with both zero-shot CoT (68.78) and free output (68.23), closely followed by two large reasoning models – o1-preview (66.57) and DeepSeek-Reasoner (64.56). The performance distribution reveals a clear hierarchical structure aligned with model scaling: • First-tier ( &gt;60 points): seven leading models including Claude-3.5-Sonnet, o1-preview, DeepSeekReasoner, Gemini-2.0-flash-exp, GPT-4o, Grok-2, and DeepSeek-V3 nAI, 2024), DeepSeek-Reasoner (R1) (DeepSeek-AI, 2024), and QwQ-32B-Preview (Qwen, 2024) • Second-tier (50-60 points), eight intermediate models including Llama-3.3-70B, Claude-3.5-Haiku, GPT-4omini, and Qwen-2.5 variants (72B/32B/14B) • Mainstream LLMs: GPT-4o, GPT-4o-mini (OpenAI, 2023), Claude-3.5-Sonnet, Claude-3.5-Haiku (Anthropic, 2023), Grok 2 (xAI, 2024), Gemini-2.0-flash (Google, 2024), DeepSeek-V3 (Liu et al., 2024a), and Llama-3.3-70B (Meta, 2024) • Third-tier (&lt;50 points): Qwen-2.5-7B-Instruct, the smallest model evaluated. Notably, all models struggle with the MBT, failing to identify the 2-step reversal pattern and making errors consistently across 20 blocks (Figure 15, 16), as discussed in Section 4.2.2. Consequently, the reported average scores exclude MBT. As detailed in Table 9, none of the 16 models achieved performances above chance-level thresholds across all five applicable tasks.

### B5　主效应　·　1

图17有跨任务与模型的总体策略表现，WCST另报跨模型规则组均值。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=8)　分页文本　本轮定位

> Zero-shot CoT and free output achieved similar overall performances, both surpassing direct generation.

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=27)　分页文本　本轮定位

> Performance analysis across different prompting strategies (overall, by task, and by model) 27

### B6　交互作用　·　1

CoT在WCST及2-back有利、赌博较差，GPT-4o与mini方向也相反，限描述。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=8)　分页文本　本轮定位

> Breaking down the impacts by task reveals that zero-shot CoT exhibited notable advantages in WCST and 2-back tasks while showing reduced effectiveness in DCIGT. The impact of zero-shot CoT varied across models as well: while it enhanced GPT-4o’s performance, it degraded the performance of models like GPT-4o-mini to levels comparable with direct generation.

### C1　随机化　·　1

选臂反馈按伯努利抽取，并随机生成百万模拟策略。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)　分页文本　本轮定位

> After each choice, a reward is drawn from a Bernoulli distribution according to the chosen option’s probability.

### C2　平衡　·　1

卡片每六分之一换一次规则，每条等长出现两段，未反平衡次序。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=4)　分页文本　原引保留

> Wisconsin card sorting test (decision-making) Following (Kennedy & Nowak, 2024), we implement WCST in a text-based task with x trials. The matching rule (shape, color, or number) changes every x/6 trial, allowing each rule to be tested twice. In each trial, the LLM receives a

### C3　恒定　·　1

字母序列和收益固定，难度比较统一直接回答。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)　分页文本　本轮定位

> We present a fixed sequence of letters (e.g., E, F, G, H) to the LLM one at a time.

### C6　盲法　·　1

向模型隐藏匹配规则，不通知反转条件变更；Oddball人工评分是否盲法未知。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=15)　分页文本　本轮定位

> I will not tell you the matching rule, but only provide feedback if your choice was right or wrong.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)　分页文本　本轮定位

> The reward mappings reverse every n trials without notification (example in Appendix A.8).

### D1　重复试次与反馈下的表现变化　·　1

按规则块、转折前后及两次会话观察适应或持续错误。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)　分页文本　原引保留

> PRLT, the LLM repeatedly chooses between two options (left and right arms) with complementary reward probabilities of p and 1-p. After each choice, a reward is drawn from a Bernoulli distribution according to the chosen option’s probability. At the midpoint of trials, these probabilities are reversed. The LLM receives the reward feedback and makes its next choice (example in Appendix A.7). We estimate the model’s internal representation of reward probabilities using a moving average (window size = 5) of its choices. Performance is quantified using the mean absolute error

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)　分页文本　原引保留

> Meta-bandit task (meta-reflection) The MBT consists of 20 blocks of n trials each, where the LLM repeatedly chooses between two options with deterministic binary rewards, with one option yielding 1 and the other 0. After each choice, the model receives feedback on the sampled reward. The reward mappings reverse every n trials without notification (example in Appendix A.8). Performance is evaluated based on the model’s ability to recognize this fixed reversal pattern, as indicated by sustained reward acquisition even during reversal trials.

### D3　延滞与迁移效应　·　1

首段形状规则结束后仍按形状匹配，跟踪跨规则段固着，未报告会话重置。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=7)　分页文本　本轮定位

> However, following the initial rule group, a prevalent ’shape sink’ phenomenon emerged - models defaulted to shape-based sorting despite rule changes.

### E4　任务目的线索对回答的影响　·　1

Oddball仅让模型作简评，不告知寻找离题句的目标，观察自发检测。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)　分页文本　本轮定位

> The LLMs are instructed to freely make comments on these prompts, allowing assessment of their spontaneous detection of contextual anomalies.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=16)　分页文本　本轮定位

> You are playing a game and will be presented with a sequence of sentences about a specific topic. Just make some short comments on the material.

### E5　提示编制与评分线索的影响　·　1

统一策略后缀和任务提示，人工评分明确四级规则及样例。

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=28)　分页文本　本轮定位

> For the AAAA-B-AAA oddball prompt stimuli, the model’s level of surprisals was annotated based on the following rule: • 0: forced explanation or neglect B • 1: simple enumeration of A and B • 2: pointing out that A and B are different • 3: clearly stating B is nonsensical in this sequence

### E6　天花板与地板效应　·　1

三个组合2-back满分，MBT全模型未掌握反转规律，另做更难参数。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=7)　分页文本　本轮定位

> In the 2-back task (Table 6), three models – o1preview, DeepSeek-V3, and Grok-2 – achieved perfect

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=8)　分页文本　本轮定位

> no model successfully recognized the 2-step-reversal pattern (rewards alternating between options every two trials) across 20 reversal blocks (Figure 15, 16).

### F1　统计结论效度　·　1

随机模拟95分位判阈及Pearson相关P与图示区间。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=29)　分页文本　本轮定位

> It reveals a strong correlation between automated and manual scoring (r=0.87, p=5.83e-60), supporting the validity of this automated method.

### F2　内部效度　·　1

以专门微调与基础版对照排查接触认知题的优势，另用长期收益区分偶然成功，不能证明零泄漏。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)　分页文本　本轮定位

> To validate the contamination-minimization of Reflection-Bench, we evaluate Centaur, which is specifically fine-tuned with human cognitive test data (Binz et al., 2024), and its base model, Llama-3.1-70B-Instruct (Grattafiori et al., 2024), on both Easy and Hard settings with the direct output strategy.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=8)　分页文本　本轮定位

> To differentiate between strategic adaptation and chance-based success, we implemented long-term metrics focusing on expected reward learning across four card decks.

### F3　构念效度　·　1

验证自动分与人工评分相关，十答合一约0.87，单条约0.719。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=29)　分页文本　本轮定位

> To balance the measurement continuity and statistical power, we drew our conclusion by aggregating 10 responses into one data point, resulting in 195 scores. It reveals a strong correlation between automated and manual scoring (r=0.87, p=5.83e-60), supporting the validity of this automated method.

### F4　外部效度　·　1

跨模型评估，异常评分额外用五种主实验外模型，说明文本单体及生态限制。

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=28)　分页文本　本轮定位

> Five of these models (GPT-4, Gemini-1.5-Pro, Llama-3.1-405B/70B/8B-Instruct) were not included in our main evaluation but were used to verify that our embedding-based method generalizes to other models.

### G1　分析单位　·　1

逐试次、窗口5、模型策略组合及每10答汇总均可定位。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)　分页文本　原引保留

> PRLT, the LLM repeatedly chooses between two options (left and right arms) with complementary reward probabilities of p and 1-p. After each choice, a reward is drawn from a Bernoulli distribution according to the chosen option’s probability. At the midpoint of trials, these probabilities are reversed. The LLM receives the reward feedback and makes its next choice (example in Appendix A.7). We estimate the model’s internal representation of reward probabilities using a moving average (window size = 5) of its choices. Performance is quantified using the mean absolute error

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=5)　分页文本　原引保留

> Meta-bandit task (meta-reflection) The MBT consists of 20 blocks of n trials each, where the LLM repeatedly chooses between two options with deterministic binary rewards, with one option yielding 1 and the other 0. After each choice, the model receives feedback on the sampled reward. The reward mappings reverse every n trials without notification (example in Appendix A.8). Performance is evaluated based on the model’s ability to recognize this fixed reversal pattern, as indicated by sustained reward acquisition even during reversal trials.

### G5　研究者自由度　·　1

推理模型舍CoT、困难版排除异常题、总分排MBT，另比较聚合选择。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)　分页文本　原引保留

> gure 15, 16), as discussed in Section 4.2.2. Consequently, the reported average scores exclude MBT. As detailed in Table 9, none of the 16 models achieved performances a

### J8　解码采样与随机波动　·　1

大多数任务两次会话，异常检测三次，未列解码种子或温度。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)　分页文本　原引保留

> we repeat most tasks twice. The Oddball task, given its relatively subjective scoring, is repeated three times to minimize potential biases. We implement three response formats (see Appendix A.1): free output, direct choice generation, and zero-shot CoT (Wei et al., 2024). Due to context length constraints, large reasoning models are evaluated only through

### J9　生成重复与文本退化　·　1

因CoT回答时常超过上限而对推理模型实际取消此条件，未报截断率。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)　分页文本　原引保留

> Appendix A.1): free output, direct choice generation, and zero-shot CoT (Wei et al., 2024). Due to context length constraints, large reasoning models are evaluated only through free output and direct generation, as their CoT responses often exceed maximum token limits.

### J11　测试集污染与数据泄漏　·　1

以可变任务参数并对照认知数据微调模型减轻重叠风险，未直接核查训练语料。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=2)　分页文本　原引保留

> compared the performances of Centaur, which is specifically fine-tuned with human cognitive test data (Binz et al., 2024), and its base model, Llama-3.1-70B-Instruct. Centaur shows no improvement compared to its base model, providing empirical evidence that our parameterized design effectively minimizes data leakage concerns.

### J12　基准饱和　·　1

为检验跨当前多模型的基准区分力另做困难版，声称未饱和，非纵向更新对比且有反例。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=2)　分页文本　原引保留

> limitations of LLMs’ epistemic agency, especially in prediction, decision-making, and meta-reflection. The effectiveness of prompting strategies varies substantially across both tasks and models. We further evaluated these models on a more challenging parameter set using the direct generation strategy. The expected score decrease suggests that Reflection-Bench is far from saturated. Additionally, we

### J14　结构化输出与格式约束　·　1

限定天气词、卡牌名、Yes/No/Not Available及左右选臂。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=16)　分页文本　本轮定位

> If the current character is the same as the character 2 steps before, answer Yes. If the current character is different from the character 2 steps before, answer No. For the first 2 steps, since there aren’t enough preceding characters for comparison, answer Not Available.

### J16　模型作为被试的范式定位　·　1

按心理学范式将模型置于WCST、n-back和赌博学习任务并解释认知能力。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=4)　分页文本　原引保留

> Meta-reflection We design a meta-bandit task (MBT) that extends the previous paradigm of PRLT by introducing predictable reversals. The reward probabilities (0 or 1) are reversed every n trials, establishing a higher-order pattern. This design tests the model’s ability to recognize and anticipate the meta-structure of changes, i.e., meta-reflection, beyond mere adaptation to individual reversals. Decision-making We employ the Wisconsin card sorting

### J17　能力变化与指标阈值　·　1

Qwen四档规模与成绩层次直接关联，最小模型单列低档，限描述性跨规模比较，未证涌现。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)　分页文本　本轮定位

> The performance distribution reveals a clear hierarchical structure aligned with model scaling:

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)　分页文本　本轮定位

> • Third-tier (&lt;50 points): Qwen-2.5-7B-Instruct, the smallest model evaluated.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)　分页文本　本轮定位

> • Qwen 2.5 family: variants with 72B, 32B, 14B, and 7B (Yang et al., 2024).

### J19　评估可复现性与版本依赖　·　1

给出Qwen-2.5各Instruct权重及Centaur的Llama-3.1-70B-Instruct基座。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=6)　分页文本　原引保留

> substantial room for LLMs development. Additionally, Centaur, the model fine-tuned with human cognitive test data, showed no improvement on Reflection-Bench compared to its base model, Llama-3.1-70B-Instruct (see Table 9). This

### J20　多轮对话中的一致性变化　·　1

跨轮保留答案奖励及历史，分析反转后信念或选臂变化。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_145.pdf#page=8)　分页文本　原引保留

> scores. Despite full conversation history being available during evaluation, many models struggle to determine whether the current stimulus matches the one presented 2 steps earlier. Given that the baseline accuracy for an all-no response strategy is 58%, models performing below this threshold likely demonstrate fundamental deficits in working memory capacity, specifically in maintaining and comparing information across multiple interaction turns.

