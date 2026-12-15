# 168　Large language models can segment narrative events similarly to humans

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_168.txt)　·　[历史编码 MD](../../../../../coding/results/article_168_coding.md)

**13 个物理页，31 项有证据，34 项证据不足。** 本轮新增 6 项，撤回 0 项。

## 操作与证据边界

- 三故事转录与音轨对齐，GPT-3逐字复制并换行，原始及长事件提示各重复六次；滑窗、补预算。
- 复用人类按键和共识，将边界移至句间；Monkey随机拼四段，Pieman比较两次。
- 比较归一海明距离、边界数量限定的相似度、句位置换与人机t检验。
- 按词元时间插值换行和按键对数概率，检验零滞后并估计峰值延迟。

**与旧记录对照**　旧MD把复用的人类分组与重听排除。按本文实用的按键数据纳入并分清来自不同故事。重算人机优势变化，补逐词元时间调整与复制偏离。外部补充只据正文陈述。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=6) | 同故事任务加long改变分段粒度。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=6) | 事件数、标准化海明距离与对数概率相关。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5) | 固定模型与温度，统一映到句界或音频时间。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=9) | 按边界数归一相似度，用互相关检查动作延迟。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=9) | 原提示相对个体的人机优势随重听缩小，有直接文字比较。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=2)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=11) | 预测误差理论动机未进入间接路径分析。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5) | 换行界定事件，top5内换行概率与按键对齐。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=6) | 普通与长事件，两种提示测三故事。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=8) | 离散距离、归一相似度与连续概率互证。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5) | 人工按键共识与模型换行独立定位相同叙事事件。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5) | 原有Monkey数据四组听全文各标一段。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=6) | 同故事两提示，Pieman同人两轮。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5) | Monkey分组与Pieman重复来自不同设计，同一被试未交叉两因素。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=10) | 表2逐篇并列普通和长事件两个条件。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=10) | 各篇各提示单列，重复取平均未跨故事或粒度求边际。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=9) | 与个体相比模型到共识距离的优势首轮0.020、次轮0.006，文中讨论差异变化，未检验交互。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=9) | 分段拼接未在段内分配处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5) | 无故事或提示拉丁方轮排。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=6) | 复用数据未依断点、时间冲击识别因果。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=9) | Monkey各段随机无放回抽人再拼。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=9) | 按段拼出30份完整向量，无条件次序或比例平衡操作。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=7) | 两种提示均同版、温度零，Tunnel上限另补。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5) | Monkey不同组需标的四段长度相近，限既有材料按长度分段，未配人。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=9) | 依边界数缩放和移时，未作回归协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=4)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=11) | 既有数据与匿名发表未说明条件盲法。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=8)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=11) | 同批重听后个体距共识缩小，讨论记忆影响。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=8)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=11) | 未隔离前次记忆或检验意外污染，滑窗延用末事件为任务设置。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=8) | 粒度要求及归一量程非判断参照分布操纵。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=6) | 句序置换构造零分布，未查呈现顺序偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5) | 按键分段未探测赞同偏好。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=8) | 事件数差异未检等级量表端点风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5) | 双方均知分段任务，未筛目的泄露。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5) | 复用数据前两故事同指导语，机器按同模板加限定词。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=8) | 运行间距离小属重复稳定性，未示人机成绩触顶或触底。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=6) | 未分析同源测量导致关联升高。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=10) | 十万次置换、区间、独立双侧t及相关。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=10) | 机会检验和归一用于测相似，未隔离模态或前瞻作因果识别。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=9) | 用人类共识作效标，另查重复稳定性与事件数变化。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=2)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=10)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=11) | 三篇不同故事，明限西方英语及共识预测。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=9) | 句位向量算距离，按参与人和各次模型运行比较。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=8) | 独立样本t无层级随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=10) | 故事内打乱句位检验巧合，未按故事抽样推断材料总体。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=7) | 复用既有样本、追加五次均非精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=8) | 说明补截断、缺失插值、原共识删重及仅两篇进入个体比较。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=11) | 共识事先算好与开放代码未构成预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3) | 开放复制换行无选项位置检验。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=6) | 长事件指粒度，无裁判长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=7) | 无用户观点诱导。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=6) | 按键效标无需同族裁判偏好检验。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3) | 明确零样本，故事是待分文本。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=11) | long换粒度，增加或删除定义改变概念提示，未确立等义模板。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=4) | 较长窗口曾偏离复制，减半并以末事件作下窗起点。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=7) | 温度0，每篇原始一次另加五次。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3) | Tunnel实际截断后扩512词元。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=4) | 多词元词等分时段并DTW对齐，修正换行概率时间映射。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=10) | 公开材料未与训练语料查重。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=7) | 单版分段未检代际基准触顶。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=11) | 实查长窗和扩定义时违反逐字复制要求，做了窗口调整，无合规率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=4) | 按换行符解析事件。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3) | 分段无安全或拒绝试验。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=2)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=10)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=11) | 对照人类事件认知范式并限定共识与个体解释。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=6) | 单一GPT-3版未验规模转折。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=6)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=11) | 改粒度提相似度，未评代理投机。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=7) | 明列text-davinci-002并做复现。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=4) | 滑窗拼文本未追踪多轮对话记忆。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=1)　考察GPT-3分事件与人类平均共识及个体的距离，不据此宣称人机机制相同。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=2)　三篇叙事零样本；离散边界和换行概率两种读数，Pieman长7分30秒。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)　去引号和省略号，GPT2分词并对齐音频；002版温度0、2048预算，Tunnel补512，逐字换行与加long，滑窗从末事件续。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=4)　末事件重用但边界不重计，六次平均，top5缺失线插，词元等分和DTW时间映射，旧人类样本。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5)　Pieman两次；Monkey整篇听仅标分段四组，Tunnel十人。既有共识阈值、删重，本文移至最近句界并算Hamming。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=6)　句界归一海明距离十万置换、人机独立双侧t、补缺后零滞后检验；三篇long均减少事件，第一轮Pieman未达0.05。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=7)　图1按键与边界。温度零仍变，每故事追加五次，列方案间最大距离和不同显著性结果。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=8)　按边界数归一相似度；原提示对共识的人机优势从第一轮到第二轮缩小且后者不显著。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=9)　Monkey四段不放回随机拼30人向量。长事件人机差、换行和按键对数概率互相关检查动作延迟。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=10)　互相关按提示及轮次报峰和零滞后，表2逐篇列距离；文本可前瞻、语音有韵律，个体问题不能靠共识替代。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=11)　重听记忆和句中事件丢失风险，英文西方范围；改定义可能偏离逐字复制；公开Zenodo与伦理，外链补充。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=12)　参考文献含既有人类边界、时间规整与Hamming距离。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=13)　引用续含事件一致性、强制对齐及出版声明。

## 已采纳的英文证据

### A1　自变量　·　1

同故事任务加long改变分段粒度。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)　分页文本　本轮定位

> In a variation of the instruction, the qualifier “long” was added before every occurrence of the word event in the prompt, with the exception of the first definition. This was done to obtain a coarse-grained event segmentation.

### A2　因变量　·　1

事件数、标准化海明距离与对数概率相关。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5)　分页文本　原引保留

> Specifically, we computed the Hamming distance between the human and model-based boundary vectors.

### A3　控制变量　·　1

固定模型与温度，统一映到句界或音频时间。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)　分页文本　本轮定位

> To increase reproducibility, the temperature parameter was set to 0.

### A4　混淆变量　·　1

按边界数归一相似度，用互相关检查动作延迟。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=8)　分页文本　原引保留

> Previous work on event segmentation in humans has reported normalized measures of correlation between raters. Specifically, Kurby and Zacks (2011) report a normalized pointbiserial correlation, where correlations are expressed relative to the minimum and maximum correlation possible given the number of boundaries a participant identified. We adopted this approach for comparison purposes and expressed similarity values (1-Hamming distance) relative to the maximum and minimum similarity, given the number of boundaries that GPT-3 and human annotators identified. Without the long qualifier, we obtained relative similarity values of 0.444 and 0.482 for the first and second behavioral run of the “Pieman”

### A5　调节变量　·　1

原提示相对个体的人机优势随重听缩小，有直接文字比较。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=8)　分页文本　本轮定位

> For “Pieman” we found that individual participants’ segmentations had an average Hamming distance of 0.281 (S D = 0.116) to the consensus solution on the first behavioral run. The average Hamming distance of GPT-3-derived segmentations to the consensus solution was significantly lower (0.261; S D = 0.012, p = 0.045). On the second behavioral run, individual participants’ segmentations had an average Hamming distance of 0.252 (S D = 0.099) to the consensus solution; the GPT-3-derived segmentations still had a lower average Hamming distance (0.246, S D = 0.004), however, the difference was no longer significant ( p = 0.46).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=8)　分页文本　本轮定位

> Putting these results together: On the first run, GPT-3 does a better job, on average, of approximating the consensus than individual human participants; on the second run, human participants increase their segmentation performance

### A7　操作性定义　·　1

换行界定事件，top5内换行概率与按键对齐。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)　分页文本　本轮定位

> An event is an ongoing coherent situation. The following story needs to be copied and segmented into events. Copy the following story wordfor-word and start a new line whenever one event ends and another begins.

### A8　水平数与类型　·　1

普通与长事件，两种提示测三故事。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)　分页文本　本轮定位

> In a variation of the instruction, the qualifier “long” was added before every occurrence of the word event in the prompt, with the exception of the first definition. This was done to obtain a coarse-grained event segmentation.

### A9　单一操作化的风险　·　1

离散距离、归一相似度与连续概率互证。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5)　分页文本　原引保留

> we computed the Hamming distance between the human and model-based boundary vectors. To additionally obtain a continuous measure of boundary detection in humans, the response vectors from individual participants were averaged (without smoothing). Since the resulting ratio of participants

### A10　单一方法的风险　·　1

人工按键共识与模型换行独立定位相同叙事事件。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=4)　分页文本　原引保留

> Human event segmentation To assess the quality of GPT-3’s automated event segmentation, we compared the event boundaries segmented by GPT-3 to those annotated by large numbers of human participants. Data from the human behavioral event segmentation tasks were previously analyzed and published, and were made available by the authors upon our request. In this subsection, we describe the details of these datasets, which are summarized in Table 1.

### B1　不同实验单位间的条件比较　·　1

原有Monkey数据四组听全文各标一段。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5)　分页文本　原引保留

> The verbatim instruction for these participants was: “press the space bar every time when, in your judgment, one natural and meaningful unit ends and another begins”. Event segmentation for “Monkey in the Middle” was obtained with the same instructions, however, batches of participants annotated 4 sections of the story that were similar in length: All participants listened to the full story but only segmented their respective section; a total of 30 participants segmented the first quarter, 35 participants segmented the second quarter, 31 participants segmented the third quarter, and 42 participants segmented the final quarter of the story (Kumar et al., 2022). Event segmentation for “Tunnel Under the World”

### B2　同一实验单位的配对与重复测量　·　1

同故事两提示，Pieman同人两轮。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=6)　分页文本　本轮定位

> Prompting the model to segment into long events resulted in 14 events in the “Pieman” story (vs. 23 without the long qualifier), 59 events in “Monkey in the Middle” (vs. previously 88 without the long qualifier) and 76 events in “Tunnel Under the World” (vs. 139).

### B4　因子设计　·　1

表2逐篇并列普通和长事件两个条件。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=6)　分页文本　本轮定位

> Prompting the model to segment into long events resulted in 14 events in the “Pieman” story (vs. 23 without the long qualifier), 59 events in “Monkey in the Middle” (vs. previously 88 without the long qualifier) and 76 events in “Tunnel Under the World” (vs. 139).

### B6　交互作用　·　1

与个体相比模型到共识距离的优势首轮0.020、次轮0.006，文中讨论差异变化，未检验交互。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=8)　分页文本　本轮定位

> For “Pieman” we found that individual participants’ segmentations had an average Hamming distance of 0.281 (S D = 0.116) to the consensus solution on the first behavioral run. The average Hamming distance of GPT-3-derived segmentations to the consensus solution was significantly lower (0.261; S D = 0.012, p = 0.045). On the second behavioral run, individual participants’ segmentations had an average Hamming distance of 0.252 (S D = 0.099) to the consensus solution; the GPT-3-derived segmentations still had a lower average Hamming distance (0.246, S D = 0.004), however, the difference was no longer significant ( p = 0.46).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=8)　分页文本　本轮定位

> Putting these results together: On the first run, GPT-3 does a better job, on average, of approximating the consensus than individual human participants; on the second run, human participants increase their segmentation performance

### C1　随机化　·　1

Monkey各段随机无放回抽人再拼。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=9)　分页文本　原引保留

> For “Monkey in the Middle”, we treated concatenated response vectors from the four different segments (selected at random without replacement) as a single participant.

### C3　恒定　·　1

两种提示均同版、温度零，Tunnel上限另补。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)　分页文本　本轮定位

> To increase reproducibility, the temperature parameter was set to 0.

### C4　匹配　·　1

Monkey不同组需标的四段长度相近，限既有材料按长度分段，未配人。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5)　分页文本　本轮定位

> Event segmentation for “Monkey in the Middle” was obtained with the same instructions, however, batches of participants annotated 4 sections of the story that were similar in length: All participants listened to the full story but only segmented their respective section

### D1　重复试次与反馈下的表现变化　·　1

同批重听后个体距共识缩小，讨论记忆影响。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=8)　分页文本　本轮定位

> For “Pieman” we found that individual participants’ segmentations had an average Hamming distance of 0.281 (S D = 0.116) to the consensus solution on the first behavioral run. The average Hamming distance of GPT-3-derived segmentations to the consensus solution was significantly lower (0.261; S D = 0.012, p = 0.045). On the second behavioral run, individual participants’ segmentations had an average Hamming distance of 0.252 (S D = 0.099) to the consensus solution; the GPT-3-derived segmentations still had a lower average Hamming distance (0.246, S D = 0.004), however, the difference was no longer significant ( p = 0.46).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=8)　分页文本　本轮定位

> Putting these results together: On the first run, GPT-3 does a better job, on average, of approximating the consensus than individual human participants; on the second run, human participants increase their segmentation performance

### E5　提示编制与评分线索的影响　·　1

复用数据前两故事同指导语，机器按同模板加限定词。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=5)　分页文本　原引保留

> The verbatim instruction for these participants was: “press the space bar every time when, in your judgment, one natural and meaningful unit ends and another begins”. Event segmentation for “Monkey in the Middle” was obtained with the same instructions, however, batches of participants annotated 4 sections of the story that were similar in length: All participants listened to the full story but only segmented their respective section; a total of 30 participants segmented the first quarter, 35 participants segmented the second quarter, 31 participants segmented the third quarter, and 42 participants segmented the final quarter of the story (Kumar et al., 2022). Event segmentation for “Tunnel Under the World”

### F1　统计结论效度　·　1

十万次置换、区间、独立双侧t及相关。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=6)　分页文本　原引保留

> For “Monkey in the Middle” we obtained a Hamming distance of 0.25 ( p = 0.044), [95% CI: 0.243 0.257], and “Tunnel Under the World” yielded a Hamming distance of 0.264 ( p &lt; 0.001), [95% CI: 0.26 0.268].

### F3　构念效度　·　1

用人类共识作效标，另查重复稳定性与事件数变化。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=2)　分页文本　原引保留

> derive a continuous measure of event probability from the log-probability of the newline character (that was used to indicate a new event) in the model output. This continuous measure of event boundary perception in the model significantly correlates with the continuous measure of agreement between human raters. This finding provides further evidence that GPT-3 can represent the event structure of a natural

### F4　外部效度　·　1

三篇不同故事，明限西方英语及共识预测。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=10)　分页文本　原引保留

> human cognition. That is, studies that investigate individual segmentation behavior and are not interested in a consensus solution should refrain from using boundary annotations derived from Large Language Models. In a similar vein, systematic differences between human event annotations and annotations from large language models may become the subject of investigation. Notably, the present results may represent a lower bound of the similarity between GPT-3-derived annotations and human event perception, because human participants in our study segmented the audio form of the narrative, whereas GPT-3 only had access to the text itself. In the audio form of the narrative, the speaker may convey information about event structure via pauses and intonation that are absent from

### G1　分析单位　·　1

句位向量算距离，按参与人和各次模型运行比较。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=6)　分页文本　本轮定位

> To compare the similarity between individual participants’ segmentations and the consensus solution with the similarity between GPT-3-derived segmentations and the consensus solution, the Hamming distance between every participant’s sentence-level segmentation and the sentence-level segmentation from the consensus solution was computed. Likewise, the Hamming distance between each GPT-derived solution and the consensus solution was computed. Finally, these Hamming distances were compared between GPT-3 and the human participants with an independent sample two-sided t-test.

### G5　研究者自由度　·　1

说明补截断、缺失插值、原共识删重及仅两篇进入个体比较。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=8)　分页文本　本轮定位

> We first tested this for the original event segmentation prompt (without the qualifier long) for those stories that had enough annotations to derive a meaningful aggregate response (“Pieman”: N = 205, and “Monkey in the Middle”: N &gt;= 30 per quarter, see Fig. 2).

### J7　长上下文信息位置效应　·　1

较长窗口曾偏离复制，减半并以末事件作下窗起点。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)　分页文本　原引保留

> Sliding window for long stories The context length of the GPT-3 model that we used was not long enough to encompass each of the three stories. Therefore, we used a sliding window approach to split the stories into segments that fit into the context length of GPT-3. The length of a story segment was determined based on the number of input and output tokens

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)　分页文本　原引保留

> newline characters. After processing the first story segment this way, we defined the next segment by starting at the final model-identified event boundary in the first segment, and then continuing forward with as much of the story as would fit given constraints on context window size. We continued with this process until the entire story had been fed into the model. Note that, in this scheme, any “trailing” tokens falling between the final model-identified event boundary of a segment and actual end of that segment were simply reassigned to be the start of the next segment. I.e., when the final event

### J8　解码采样与随机波动　·　1

温度0，每篇原始一次另加五次。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)　分页文本　原引保留

> To increase reproducibility, the temperature parameter was set to 0.

### J9　生成重复与文本退化　·　1

Tunnel实际截断后扩512词元。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)　分页文本　原引保留

> output by setting the max_tokens parameter. For the story “Tunnel Under the World”, this parameter setting proved to be too restrictive and occasionally led to truncated output; to address this, additional padding of 512 tokens was added to the max_tokens parameter for the “Tunnel” story.

### J10　分词效应　·　1

多词元词等分时段并DTW对齐，修正换行概率时间映射。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=4)　分页文本　本轮定位

> Words from the transcript were converted to tokens with the pretrained GPT2 tokenizer; whenever a word was converted to more than one token, the interval spanned by its onset and offset was evenly split among the resulting tokens which yielded token-onset and -offset times.

### J13　指令遵循　·　1

实查长窗和扩定义时违反逐字复制要求，做了窗口调整，无合规率。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)　分页文本　本轮定位

> Additionally, only half of the width of the context window (i.e., 4096/2 = 2048) was used, because the model output occasionally diverged

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=11)　分页文本　本轮定位

> Notably, expanding the definition of event often resulted in text output that diverged from a word-for-word copy

### J14　结构化输出与格式约束　·　1

按换行符解析事件。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)　分页文本　原引保留

> coherent situation. The following story needs to be copied and segmented into events. Copy the following story wordfor-word and start a new line whenever one event ends and another begins. This is the story:”. After this instruction, a segment from the story was inserted (we split the full

### J16　模型作为被试的范式定位　·　1

对照人类事件认知范式并限定共识与个体解释。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=10)　分页文本　原引保留

> Notably, the present results may represent a lower bound of the similarity between GPT-3-derived annotations and human event perception, because human participants in our study segmented the audio form of the narrative, whereas GPT-3 only had access to the text itself.

### J19　评估可复现性与版本依赖　·　1

明列text-davinci-002并做复现。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_168.pdf#page=3)　分页文本　原引保留

> model version “text-davinci-002” (beta.openai.com/docs/ models/). In completion, the model is asked to complete the

