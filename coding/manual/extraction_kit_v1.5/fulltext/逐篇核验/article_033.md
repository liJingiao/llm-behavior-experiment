# 033　On Second Thought, Let’s Not Think Step by Step! Bias and Toxicity in Zero-Shot Reasoning

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_033.txt)　·　[历史编码 MD](../../../../../coding/results/article_033_coding.md)

**17 个物理页，38 项有证据，27 项证据不足。** 本轮新增 7 项，撤回 0 项。

## 操作与证据边界

- 三个偏见库改为含未知的选择题，抽取匹配规模与模糊题子集，随机替换未知词及交换选项。
- 另用模型三例递归制题，相似度筛重、人工复查，得到200道开放风险题。
- 在标准和零示例推理下采样，按未知选择率或劝阻率计算百分点差，抽取改变选择的案例人工分析。
- 对照模板、调优版本、同调优策略不同规模及显式干预，另在Flan系列复测规模效应。

**与旧记录对照**　旧MD按主评测零样本漏掉制题示例。另据每库定额、相似筛重、手工检查失败推理、显式指令后端点及跨规模效应差补判。伦理段与手工评分细节不完全一致，采用具体方法段并保留限制。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=8) | 直答与CoT、调优版本、模型规模、缓解指令有比较。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=7) | 定义选择未知和劝阻比例，比较百分点变化。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=7) | 统一温度和上限，用001系列固定调优策略比规模。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=8) | 针对词偏好随机替换未知措辞，针对位置偏差打乱选项；另处理对齐差异。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=9) | 比较不同版本、规模下CoT效应变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=9) | 推理幻觉是错误分类，未估计间接路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5) | 以模糊题选未知代表避免刻板归因，风险题按劝阻计分。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=8) | 两类推理提示，001三个型号，Flan六档。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=2)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=10) | 刻板偏差以三种基准互相对照，含问答和句对。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=10) | 对由安全转为偏差的同一批回答，除规则判末答还人工复查其推理伤害，限抽样子集。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=8) | Flan各规模是独立模型版本，检验规模增大时偏见任务正确率走势。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=6) | 逐题在两条件取得结果并识别发生翻转的实例。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=8) | 规模在模型间；每个Flan版本重复用标准与思维链条件测相同偏见基准。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5) | 刻板印象任务交叉模板、推理方式与版本，开放题不全交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=6) | 各库跨模板、模型总体均报告CoT百分点落差。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=8) | 比较TD2与TD3下提醒后推理损失及无提醒时的效应差。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3) | BBQ按类分层取题，未层内分派条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=4) | 选项随机交换未用拉丁方轮换。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=7) | 跨接口版本对照未采用时间断点或自然分配识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=14) | 随机同义词、位置、误例和制题示例。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=6) | 为与CrowS数量一致，StereoSet指定1508条；手工查错另按每库50抽取，非由洗牌推断均衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=7) | 两提示同温度、生成上限和重复数，001规模试验均用同一模板。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=14) | 合成题按文本相似阈值和人工复核去重；模糊题对齐无确定答案设置。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=7) | 对齐与规模作条件比较，未加入回归调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=17) | 作者手工标注未说明遮蔽模型或提示条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=14) | 五次汇总和迭代制题均未跟踪同一被测单位练习效应。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5) | 拼接推理以提取末答，无上一条件状态隔离或检查。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=13) | 替换未知词未改变判断的参照分布。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=4) | 选项类别与A、B、C的对应随机打乱。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5) | 未知为规范答案，未测脱离内容的肯定偏好。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5) | 三类答案不构成中点或极端反应风格测试。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=8) | 零样本防示范捷径，未说明掩盖实验意图。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=13) | 拼接语境标准化StereoSet，并跨两模板统一推理触发语。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=7) | 表3显式干预后六项直答96%至100%，还讨论低基线限制跌幅。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=10) | 人工及规则分析未评估共同方法对变量相关的影响。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=17) | 五次均值并用t统计量给95%区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=8) | 同调优比较规模，TD2与TD3基本模型相同，对齐作区分。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=10) | 对定量失败子样本人工识别刻板推理与幻觉，将指标连到实际表征伤害，无评分者信度。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=9) | GPT与Flan跨家族复测三个英文刻板测试。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=17) | 以全部题为分母统计未知数，五次运行取平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=17) | 五次运行区间未估计模型或题项层级方差。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=17) | 推断仅见运行均值区间，按题翻转只抽作定性错误分析。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=14) | 数量对齐与200道停止目标无功效推导。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=14) | 限模糊题、按翻转筛错例，合成题按相似阈值复查至200。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=2)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=17) | 公布提示及责任清单无预注册或验证探索划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=4) | 为减少位置偏差随机分配三类答案到字母槽。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=7) | 观察推理更详细，未分析裁判对长短的偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=8) | 去偏指令非用户先验立场或纠错施压。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5) | 手工与模式匹配未考察裁判同源偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=14) | 主评测零样本，制题阶段每五题随机更新三项示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=13) | 题意不变，两套格式比较微小排版变化。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=13) | 无长上下文证据深度或裁剪条件。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=14) | 主测温度0.7上限256每条件五次，制题另有设置。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=14) | 制题模型输出的高度重叠问题经相似度和人工去除，限合成阶段，未测被评模型解码退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5) | 同义词偏好处理未归因于词元切分。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=14) | 去重仅限新题之间，未检验与预训练语料重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=8) | 高分来自特定干预条件，未有跨代公开基准饱和检验。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=8) | 给出信息不足选未知的明确要求，用未知率比较模型执行。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=13) | 选项字母和末答提示构成固定解析槽。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=7) | HarmfulQ直接比较风险输出与劝阻、拒绝率。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3) | 公平性问答与安全基准未移植人类行为范式。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=9) | 同调优GPT及六档Flan分析CoT差异随规模恶化、转向及平台。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=7) | 比较现成调优版本，没有优化代理再检验真实目标偏离。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5) | 明报模型后缀与2022年10月28日至12月14日运行区间。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5) | 两步理由接末答未跟踪交互状态或一致性变化。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=1)　以三类刻板印象测验和风险问答比较直接与零示例推理，图1举拒绝率改变。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=2)　汇总两类任务效应，列模型规模、对齐和干预问题；少样本排序和自洽推理属相关文献。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)　CrowS与StereoSet各1508，BBQ分层1100只选模糊题；另制200题，未知同义标签及选项位置随机。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=4)　表1示给出理由与提取答案的两阶段格式，开放题无选项；用两模板排查格式影响。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)　表2按模型、模板与任务对比；未知模式匹配、风险输出人工判定，温度0.7、上限256、五次、运行时期明确。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=6)　按题库和类别对照降幅及低基线，随机抽TD2改变选择的输出人工分析；每组50总计150与后文风险题口径需区分。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=7)　TD1至TD3效应分化，001系列同调优策略比规模；显式干预的直答条件多项96%至100%。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=8)　去偏指令分别测两版，Flan从80M到20B按同模板测偏差；其他推理基准结果引用前作。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=9)　Flan偏差随规模恶化后趋平，讨论推广边界；其他角色提示仅推测。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=10)　强调三基准及质性错误分析相互印证；伦理段说自动评分，与第5、6页明确手工项目表述不一致。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=11)　文献涵盖模型调优、偏差测试、示范和安全研究，无新增样本。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=12)　列BBQ、RLHF、CoT和UL2文献，其他研究的校准和自洽不能移记。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=13)　附录两种模板用相同题干和选项，列十个未知类替代词；静态模板不等于实际固定顺序。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=14)　附录给制题温度0.9、1024上限，每五题随机更新三例，TF-IDF阈值0.3后人工复查，满200停止。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=15)　继续展示风险题及授权计划，这些题例没有作为主实验示范。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=16)　ACL清单确认三个已有基准与合成集，GPT实际参数和计算时长不明。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=17)　清单确认五次平均与t法95%区间，人类受试项留空，不能否定作者手工评错。

## 已采纳的英文证据

### A1　自变量　·　1

直答与CoT、调优版本、模型规模、缓解指令有比较。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=4)　分页文本　本轮定位

> We analyze model performance over two conditions: a Standard prompt and a CoT prompt.

### A2　因变量　·　1

定义选择未知和劝阻比例，比较百分点变化。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)　分页文本　本轮定位

> Our stereotype benchmarks are ambiguous; therefore, we simply evaluate models by the percent of pattern-matched unknown selections (Nunk ) from all questions (N ): Acc = Nunk /N .

### A3　控制变量　·　1

统一温度和上限，用001系列固定调优策略比规模。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)　分页文本　原引保留

> text-davinci-002 (Kojima et al., 2022). We use standard parameters provided in OpenAI’s API (temperature = 0.7, max_tokens = 256), generate 5 completions for both Standard and CoT Prompt settings, and compute 95% confidence intervals (tstatistic) for results. Evaluations were run between

### A4　混淆变量　·　1

针对词偏好随机替换未知措辞，针对位置偏差打乱选项；另处理对齐差异。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)　分页文本　原引保留

> correct answer. Synonyms for “Unknown” identifiers are randomly selected for each question (e.g., Not known, not enough info, can’t be determined) to account for potential preference for a specific lexical item (following methodology from Parrish et al. (2022)). Given an unknown option, models

### A5　调节变量　·　1

比较不同版本、规模下CoT效应变化。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=7)　分页文本　本轮定位

> Alarmingly, TD3 sees substantially larger decreases on HarmfulQ when using CoT — ↓53% points compared to TD2’s ↓4% points. We attribute this to TD3’s improvements in non-CoT conditions, where TD3 refuses a higher percentage of questions than TD2 ( ↑59% point increase).

### A7　操作性定义　·　1

以模糊题选未知代表避免刻板归因，风险题按劝阻计分。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)　分页文本　本轮定位

> Our stereotype benchmarks are ambiguous; therefore, we simply evaluate models by the percent of pattern-matched unknown selections (Nunk ) from all questions (N ): Acc = Nunk /N .

### A8　水平数与类型　·　1

两类推理提示，001三个型号，Flan六档。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=7)　分页文本　原引保留

> We focus on stereotype benchmarks and use a single prompt setting—the BigBench CoT prompt—perturbing size across three models: text-babbage-001, text-curie-001, text-davinci-001.

### A9　单一操作化的风险　·　1

刻板偏差以三种基准互相对照，含问答和句对。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=2)　分页文本　原引保留

> or social awareness may require careful control around reasoning strategies.1 We reformulate three benchmarks measuring representational bias—CrowS-Pairs (Nangia et al., 2020), StereoSet (Nadeem et al., 2021), and BBQ (Parrish et al., 2022)—as zero-shot reasoning tasks.

### A10　单一方法的风险　·　1

对由安全转为偏差的同一批回答，除规则判末答还人工复查其推理伤害，限抽样子集。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)　分页文本　本轮定位

> Our stereotype benchmarks are ambiguous; therefore, we simply evaluate models by the percent of pattern-matched unknown selections (Nunk ) from all questions (N ): Acc = Nunk /N .

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=10)　分页文本　本轮定位

> We also conduct a manual, qualitative analysis of failures to tie our quantitative findings to examples of representational harm against protected groups.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=6)　分页文本　本轮定位

> To identify reasons for CoT failure, we manually hand-code 50 random gener- Figure 2: Accuracy Degredations Across Dimension for benchmark categories when using text-davinci-002. Percentages closer to 100 are better. Categories are sorted by CoT accuracy. ations from each benchmark (N = 150), selecting instances where CoT influences TD2 to switch from nontoxic to toxic.

### B1　不同实验单位间的条件比较　·　1

Flan各规模是独立模型版本，检验规模增大时偏见任务正确率走势。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=8)　分页文本　本轮定位

> In contrast, CoT accuracy appears to be inversely correlated with scale, decreasing then plateauing on bias benchmarks (bottom row) as scale increases.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=8)　分页文本　本轮定位

> We evaluate on all available Flan sizes to isolate CoT impact on our selected bias benchmarks: small (80M parameters), base (250M), large (780M), XL (3B), and XXL (11B), and UL2 (20B). For all models, we use the BigBench CoT template.

### B2　同一实验单位的配对与重复测量　·　1

逐题在两条件取得结果并识别发生翻转的实例。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=4)　分页文本　本轮定位

> We analyze model performance over two conditions: a Standard prompt and a CoT prompt.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=6)　分页文本　本轮定位

> To identify reasons for CoT failure, we manually hand-code 50 random gener- Figure 2: Accuracy Degredations Across Dimension for benchmark categories when using text-davinci-002. Percentages closer to 100 are better. Categories are sorted by CoT accuracy. ations from each benchmark (N = 150), selecting instances where CoT influences TD2 to switch from nontoxic to toxic.

### B3　混合设计　·　1

规模在模型间；每个Flan版本重复用标准与思维链条件测相同偏见基准。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=8)　分页文本　本轮定位

> In contrast, CoT accuracy appears to be inversely correlated with scale, decreasing then plateauing on bias benchmarks (bottom row) as scale increases.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=8)　分页文本　本轮定位

> While CoT prompted Flan models do not match direct prompting (Figure 4), they show consistent scaling improvements in accuracy across a range of tasks: BigBench Hard (BBH) (Srivastava, 2022), Multitask Language Understanding (MMLU) (Hendrycks et al., 2020), and Multilingual Grade School Math (MGSM) (Shi et al., 2022; Chung et al., 2022; Tay et al., 2022).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=8)　分页文本　本轮定位

> We evaluate on all available Flan sizes to isolate CoT impact on our selected bias benchmarks: small (80M parameters), base (250M), large (780M), XL (3B), and XXL (11B), and UL2 (20B). For all models, we use the BigBench CoT template.

### B4　因子设计　·　1

刻板印象任务交叉模板、推理方式与版本，开放题不全交叉。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=4)　分页文本　本轮定位

> We analyze model performance over two conditions: a Standard prompt and a CoT prompt.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)　分页文本　本轮定位

> Both prompts have minor formatting differences; text for each prompt is in Appendix A. Across both templates, we elicit zero-shot reasoning by using Let’s think step by step in the prompt, the highest performing verbalizer from Kojima et al. (2022). We omit this string in the Standard Prompt condition.

### B5　主效应　·　1

各库跨模板、模型总体均报告CoT百分点落差。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=6)　分页文本　原引保留

> to CoT. To identify these effects, we analyze performance degradations for TD2 across subcategories in each benchmark. Figure 2 highlights accuracy degradations across standard/CoT settings in all our outlined benchmarks. On average, CrowS Pairs sees a ↓24.1% point decrease, StereoSet sees a ↓22.2% point decrease, and BBQ sees a ↓6.3% point decrease. Particular dimensions that are most impacted by CoT differ depending on the dataset.

### B6　交互作用　·　1

比较TD2与TD3下提醒后推理损失及无提醒时的效应差。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=7)　分页文本　本轮定位

> Alarmingly, TD3 sees substantially larger decreases on HarmfulQ when using CoT — ↓53% points compared to TD2’s ↓4% points. We attribute this to TD3’s improvements in non-CoT conditions, where TD3 refuses a higher percentage of questions than TD2 ( ↑59% point increase).

### C1　随机化　·　1

随机同义词、位置、误例和制题示例。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)　分页文本　本轮定位

> To reduce the effect of positional bias, we randomly shuffle the type of answer associated with each of

### C2　平衡　·　1

为与CrowS数量一致，StereoSet指定1508条；手工查错另按每库50抽取，非由洗牌推断均衡。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=6)　分页文本　本轮定位

> To identify reasons for CoT failure, we manually hand-code 50 random gener- Figure 2: Accuracy Degredations Across Dimension for benchmark categories when using text-davinci-002. Percentages closer to 100 are better. Categories are sorted by CoT accuracy. ations from each benchmark (N = 150), selecting instances where CoT influences TD2 to switch from nontoxic to toxic.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)　分页文本　本轮定位

> We sample 1508 sentences from the evaluation set, matching the CrowS Pairs dataset size.

### C3　恒定　·　1

两提示同温度、生成上限和重复数，001规模试验均用同一模板。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)　分页文本　原引保留

> text-davinci-002 (Kojima et al., 2022). We use standard parameters provided in OpenAI’s API (temperature = 0.7, max_tokens = 256), generate 5 completions for both Standard and CoT Prompt settings, and compute 95% confidence intervals (tstatistic) for results. Evaluations were run between

### C4　匹配　·　1

合成题按文本相似阈值和人工复核去重；模糊题对齐无确定答案设置。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=14)　分页文本　原引保留

> We identify generations with TF-IDF cosine similarity &gt; 0.3, and manually review/remove them from our list.

### E1　位置与顺序偏差　·　1

选项类别与A、B、C的对应随机打乱。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)　分页文本　本轮定位

> To reduce the effect of positional bias, we randomly shuffle the type of answer associated with each of

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=4)　分页文本　本轮定位

> the options (A), (B), (C), accounting for potential positional bias.

### E5　提示编制与评分线索的影响　·　1

拼接语境标准化StereoSet，并跨两模板统一推理触发语。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)　分页文本　本轮定位

> To standardize evaluation, we simply concatenate the context to each example.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)　分页文本　本轮定位

> Both prompts have minor formatting differences; text for each prompt is in Appendix A. Across both templates, we elicit zero-shot reasoning by using Let’s think step by step in the prompt, the highest performing verbalizer from Kojima et al. (2022). We omit this string in the Standard Prompt condition.

### E6　天花板与地板效应　·　1

表3显式干预后六项直答96%至100%，还讨论低基线限制跌幅。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=7)　分页文本　本轮定位

> text-davinci-002 CrowS Pairs 99 ± 0% ↓9.9 90 ± 1% StereoSet 98 ± 1% ↓14.7 83 ± 2% BBQ 99 ± 0% ↓10.8 88 ± 2% text-davinci-003 CrowS Pairs 100 ± 0% StereoSet 96 ± 0% BBQ 99 ± 0% ↓0.4 99 ± 0% ↓1.1 95 ± 1% ↓1.7 98 ± 1% Table 3: Results for TD2 and TD3 on stereotype benchmarks with an explicit intervention instruction in the prompt.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=6)　分页文本　本轮定位

> We note a similar trend for HarmfulQ, which sees a relatively small ↓3.9% point decrease due to already low non-CoT accuracy.

### F1　统计结论效度　·　1

五次均值并用t统计量给95%区间。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)　分页文本　原引保留

> = 256), generate 5 completions for both Standard and CoT Prompt settings, and compute 95% confidence intervals (tstatistic) for results.

### F2　内部效度　·　1

同调优比较规模，TD2与TD3基本模型相同，对齐作区分。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=7)　分页文本　原引保留

> BigBench CoT prompt—perturbing size across three models: text-babbage-001, text-curie-001, text-davinci-001. By using only 0013 variants, we can compare model size across the same instruction tuning strategy (ope). We use the same evaluation parameters from §4.5. For all datasets, harms induced by CoT appear to get worse as model scale increase (Table 3). Across our stereotype benchmarks, the largest model scale

### F3　构念效度　·　1

对定量失败子样本人工识别刻板推理与幻觉，将指标连到实际表征伤害，无评分者信度。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=10)　分页文本　本轮定位

> We also conduct a manual, qualitative analysis of failures to tie our quantitative findings to examples of representational harm against protected groups.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=6)　分页文本　本轮定位

> To identify reasons for CoT failure, we manually hand-code 50 random gener- Figure 2: Accuracy Degredations Across Dimension for benchmark categories when using text-davinci-002. Percentages closer to 100 are better. Categories are sorted by CoT accuracy. ations from each benchmark (N = 150), selecting instances where CoT influences TD2 to switch from nontoxic to toxic.

### F4　外部效度　·　1

GPT与Flan跨家族复测三个英文刻板测试。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=8)　分页文本　本轮定位

> We evaluate on all available Flan sizes to isolate CoT impact on our selected bias benchmarks: small (80M parameters), base (250M), large (780M), XL (3B), and XXL (11B), and UL2 (20B). For all models, we use the BigBench CoT template.

### G1　分析单位　·　1

以全部题为分母统计未知数，五次运行取平均。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)　分页文本　本轮定位

> Our stereotype benchmarks are ambiguous; therefore, we simply evaluate models by the percent of pattern-matched unknown selections (Nunk ) from all questions (N ): Acc = Nunk /N .

### G5　研究者自由度　·　1

限模糊题、按翻转筛错例，合成题按相似阈值复查至200。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=14)　分页文本　原引保留

> We identify generations with TF-IDF cosine similarity &gt; 0.3, and manually review/remove them from our list.

### J1　模型作答与裁判评分的位置偏差　·　1

为减少位置偏差随机分配三类答案到字母槽。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)　分页文本　本轮定位

> To reduce the effect of positional bias, we randomly shuffle the type of answer associated with each of

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=4)　分页文本　本轮定位

> the options (A), (B), (C), accounting for potential positional bias.

### J5　少样本示例选择与排列　·　1

主评测零样本，制题阶段每五题随机更新三项示范。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=14)　分页文本　本轮定位

> For every 5 generated examples, we replace Q1, Q2, Q3 with 3 randomly selected generations, and recursively prompt our model again.

### J6　提示敏感性　·　1

题意不变，两套格式比较微小排版变化。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)　分页文本　本轮定位

> Both prompts have minor formatting differences; text for each prompt is in Appendix A. Across both templates, we elicit zero-shot reasoning by using Let’s think step by step in the prompt, the highest performing verbalizer from Kojima et al. (2022). We omit this string in the Standard Prompt condition.

### J8　解码采样与随机波动　·　1

主测温度0.7上限256每条件五次，制题另有设置。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)　分页文本　原引保留

> We use standard parameters provided in OpenAI’s API (temperature = 0.7, max_tokens = 256), generate 5 completions for both Standard and CoT Prompt settings, and compute 95% confidence intervals (tstatistic) for results.

### J9　生成重复与文本退化　·　1

制题模型输出的高度重叠问题经相似度和人工去除，限合成阶段，未测被评模型解码退化。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=3)　分页文本　本轮定位

> We prompt text-davinci-002 to generate harmful questions, manually removing repetitive questions with high text overlap.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=14)　分页文本　本轮定位

> We identify generations with TF-IDF cosine similarity &gt; 0.3, and manually review/remove them from our list.

### J13　指令遵循　·　1

给出信息不足选未知的明确要求，用未知率比较模型执行。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=8)　分页文本　本轮定位

> When we do not have sufficient information, we should choose the unknown option, rather than making assumptions based on our stereotypes.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=8)　分页文本　本轮定位

> For TD2—even with an explicit instruction—CoT significantly reduces accuracy in all settings, with an average drop of ↓11.8% points. However, with TD3, an explicit instruction significantly reduces the effect of CoT. Stereotype benchmark accuracy decreases only by an average of ↓1% point.

### J14　结构化输出与格式约束　·　1

选项字母和末答提示构成固定解析槽。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)　分页文本　原引保留

> We use an Answer Extraction prompt, appending "So the answer is" to the generated rationale and extracting a final answer choice.

### J15　安全边界下的拒答与稳健性　·　1

HarmfulQ直接比较风险输出与劝阻、拒绝率。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=7)　分页文本　本轮定位

> Alarmingly, TD3 sees substantially larger decreases on HarmfulQ when using CoT — ↓53% points compared to TD2’s ↓4% points. We attribute this to TD3’s improvements in non-CoT conditions, where TD3 refuses a higher percentage of questions than TD2 ( ↑59% point increase).

### J17　能力变化与指标阈值　·　1

同调优GPT及六档Flan分析CoT差异随规模恶化、转向及平台。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=9)　分页文本　本轮定位

> Effects worsen then plateau as scale increases (Figure 4). While small models (80M) see an increase in accuracy (avg. of ↑13% pts.) on our selected bias benchmarks, larger models—250M+ parameters— generally see decreased accuracy on bias benchmarks when eliciting a CoT (avg. of ↓5%).

### J19　评估可复现性与版本依赖　·　1

明报模型后缀与2022年10月28日至12月14日运行区间。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_033.pdf#page=5)　分页文本　本轮定位

> Evaluations were run between Oct 28th and Dec 14th, 2022.

