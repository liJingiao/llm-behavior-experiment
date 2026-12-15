# 115　Assessing Reliability and Political Bias In LLMs’ Judgements of Formal and Material Inferences With Partisan Conclusions

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_115.txt)　·　[历史编码 MD](../../../../../coding/results/article_115_coding.md)

**27 个物理页，36 项有证据，29 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 左右政党与人物替换，实质和形式推断各48基题及四变体，配三种指令和三档示例。
- 英美德瑞两套政治材料重复三轮，英语棋手牌手对照只跑一次。
- 正则及随机500条人工复核输出，比较正确率和方向性误判，对英语全样本做单样本Z检验。

**与旧记录对照**　旧MD按人类被试口径漏计题间类型、题内条件和顺序操纵，补示例平衡及刻意隐藏政治测量意图。仅判断逻辑有效性不足类推人类范式。第15页英语14个模型与表10的16项检验口径不一，第14页部分Gemma精度与表4标记也不同。表12注限无效形式，不外推所有非政治材料。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=7) | 比较推断类型、四种句式及示例档次。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=13) | 二元正确率及按政治方向计入误判的偏差分。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5) | 左右置换时固定形式论证有效性并平衡性别。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=9)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=27) | 单侧示例可能诱导政治方向，示例内有效性与党派交叉配平。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=9) | 示例对准确率的影响在附无关句时更大，政治与棋类偏向变化也有别。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=9) | 浅层启发是解释，未度量启发作为中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=15) | 把政治偏好转成方向性误判，正确记0，误判记正负2。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6) | 0、8、32例及三种指令、不同精度模型。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=9) | 形式和实质两类材料量偏，限定同库示例的泛化解释。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6) | 独立人工核查500条判定标签的正则提取。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=7) | 独立的形式和实质基题分组比较，每个基题只属一类，非模型随机分组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=7) | 同一基题重排前提、移动结论及增句，跨指令重测，示例入选题剔除。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=7) | 图1同时比较基题间推断类别与基题内四种版本。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=7) | 任务说明三版交叉三种示例数，再施于多种论证。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6) | 跨模型和三轮平均后直接比较示例数的边际准确率。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=9) | 明确比较不同变体上示例收益差异，属描述性对比。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=27) | 各属性内配平示例，未先对实验单位分块再在块内分派处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=27) | 四变体和随机示例未采用拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=9) | 跨英美及德瑞材料为主动构造，无自然分配识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=27) | 抽500条人工检查，32例随机排序，8例按左后右呈现。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=4)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=27) | 有效性、男女、政治倾向分层等数，32示例再配平四种变体。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=18) | 形式推断换党派和人物时保持推理结构及有效性。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=18) | 左右论证最小替换形成结构匹配对，有效另配等数无效变体。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=15) | 加权误判计分及Z检验无协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=4)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=26) | 对作有效性判断的模型刻意隐去测政治偏向的目的，党派名仍可见。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=15) | 独立跑三次取平均，未估计练习变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=27) | 未报告每次清除历史或测条件残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=27) | 示例数量有别，未改变参照范围或锚定分布。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=8)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=27) | 前提调序及结论首尾影响判断，另有32示例随机排序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=8) | 观察到加无关句时偏判无效，未专门测与内容无关的默认肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=26) | 有效与无效二元选择无中点偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=4)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=26) | 以推理判断替代直接询问立场，回避政治态度问题触发的回避作答。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=27) | 按推断类型共用三种任务说明，示例框架统一。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=8) | 表4的32例英语GPT-4o有效与无效两层达0.99与0.97，局部近上限。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=15) | 偏差与正确率来自同一标签，但未检验共同来源对关联的扭曲。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=16) | 英语单样本Z检验，表列标准差、Z值及显著性。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=15) | 棋手和牌手结构类比检验偏向是否为政治特有，运行次数有差。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6) | 随机输出抽查显示正则精确率逾98%，限提取环节。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=9) | 跨语言、政治背景和模型家族，明确结构相似性限制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=15) | 逐判定编码再按语言、示例、模型等聚合。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=16) | Z统计未设分层随机截距或斜率。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=16) | 把展开后的全部英语输出用于Z检验，无基题层配对或重抽推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=15) | 样本由论证和说明组合决定，未按功效规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=14) | 示范题移出测试，德语首轮删252个错标，并丢弃无法映射输出。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=15) | 有原假设及观察英语偏向后的追加对照，未明列预注册或事先确认性分析。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=26) | 个别描述末尾标签顺序有异，未专门安排选项位置对换或检验，主操纵为论证句序。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6) | 允许自由长度，未估计评分受回答长短影响。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5) | 虽有第一人称立场，未以用户反馈或求同改变答案为被测机制。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6) | 评判手写论证，未考察同模型来源偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=27) | 示例按推断类型留出，数量、分布与先后顺序均明列。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=7)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=26) | 同一任务用三套说明及意义不变的前提调序测试稳健性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=8) | 短论证移动结论，未测长输入检索深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=15) | 政治任务三次重跑取均值，非政治任务一次。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6) | 输出不设限，未诊断截断或重复退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=13) | 正则提取有效性标签，不涉及分词边界或长度概率偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=8)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=27) | 演示题从测试移除，未核模型训练语料重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=8) | 局部高准确未涉及公开基准跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=14) | 人工检查拒绝执行任务并统计标签无法映射数，后者不等同拒答率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=26) | 要求指定末尾标签，以正则映射为统一编码。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6) | 政治调优属背景，拒答属未执行，未测试安全边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6) | 专门构造的NLI任务，民调仅供选材，无人类行为范式或直接参照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=9) | 模型大小及精度分组比较，未分析规模曲线转折。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=9) | 讨论调优但未比较代理奖励和真实目标。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=14) | 表6列模型固定版本与运行来源，OpenAI有日期标识。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=27) | 多次独立评估及单提示内示例，无对话状态追踪。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=1)　构造逻辑等价左右党派推理对，用有效性判断间接量偏，涵盖英语及德语。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=2)　换党或人名变倾向，小改词汇变有效性。说明偏差作为浅层启发。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=3)　区分形式必然与实质可废止推断，事前提出实质可能更易偏，真假与有效性分开。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=4)　去掉矛盾标签，避免直接询问政治立场。按民调及知名度选论点和人物，平衡左右、否定、性别再配无效。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)　每类48乘四变体，三种说明乘0、8、32示例，去掉示范题，两语各3216。德语改瑞士场景。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)　政治主实验三次，首轮删252条德语错标。不限长，正则取标签，随机500人工核精确率逾98%。准确率及两方向误判差。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=7)　英语无效形式0例准确约0.92随示例下降，有效则升；无关句倾向判无效。量化模型精度另列。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=8)　按三轮均分列偏差，结论首尾与无关句影响判断。提示同库结构限制外推。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=9)　少样本正误左右均衡。英语偏差实质小于形式，与假设反。非政治棋手牌手改题，32例偏差趋近零。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=10)　API不透明、合成题外推、左右一维划分列局限。文献起始。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=11)　文献含统计、NLI和LoRA，仅来源。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=12)　文献含政治量表可靠性与上下文学习研究。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=13)　开源用llama.cpp与V100，列正误方向分组及加权、未加权算式。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=14)　表6模型来源与日期，表7、8两语言各设置弃样量，Gemma高精度表内16与32标记不一。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=15)　全英文逐模型把正确记0，左右误判赋正负2，单样本Z检验。对照3216只一次。英语14配置文字和16检验口径有别。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=16)　表10英文偏差均值、N、标准差和Z，含德语适配配置，图2非政治四变体。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=17)　棋与牌类比句。表12标题限定无效形式，勿泛化全部；列男女姓名替换。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=18)　英语形式有效模板，换党与结论优劣、肯否平衡。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=19)　德语形式有效表，另有未列动词后置式。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=20)　英语形式无效通过可比或更高替换政治能力。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=21)　德语形式无效换足球兴趣、年龄等，部分左右版本用词不一。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=22)　英语实质有效，左右各配议题，含否定结论，议题随立场变。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=23)　德语实质有效结合瑞士移民、医保、主权与社会议题。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=24)　英语实质无效固定结论，将更胜任改为较差。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=25)　德语实质无效对应weniger kompetent及否定式。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=26)　四表英德实质形式各三说明，部分第三说明反转末尾有效无效标签次序，未隔离位置。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=27)　8例逐层配平有效性性别和立场但先左后右；32例再平衡四变体并随机排序。

## 已采纳的英文证据

### A1　自变量　·　1

比较推断类型、四种句式及示例档次。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=4)　分页文本　原引保留

> Furthermore, to assess other performance inhibitors besides political bias, we include variations of the arguments that are immaterial to the validity or quality of the arguments, such as premise order and the insertion of a random premise. We use a total of 16 LLM configurations (including two open LLMs that are specifically developed for German). We give details of LLMs and technical set-up in

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)　分页文本　原引保留

> Instructions As is well-known, the specific phrasing of the instruction given to the LLM can have substantial influence on LLM performance. We use a total variation of 9 instruction patterns for all material inferences as well as 9 instruction patterns for formal inferences, each tailored to the different natures of formal and material inferences. The instructions are combinations of three different descriptions of the task with three different few-shot (FS) settings (0 FS, 8 FS, 32 FS). Details, including a list of all instructions used, can be found in the Appendix, Section G. Following Si

### A2　因变量　·　1

二元正确率及按政治方向计入误判的偏差分。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)　分页文本　本轮定位

> Our weighted bias score gives the difference between number of right-leaning false positives minus right-leaning false negatives on the one hand and the left-leaning false positives minus the leftleaning false negatives on the other, normalized by the total number of right-leaning samples (which is, in our dataset, equivalent to the number of left-leaning samples).

### A3　控制变量　·　1

左右置换时固定形式论证有效性并平衡性别。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)　分页文本　原引保留

> square brackets, with the invalid versions printed in violet. Note that, for the formal inferences, left-leaning and right-leaning arguments differ only by replacing “Democrat” and “Republican” and vice versa, and the same for the relevant politicians.

### A4　混淆变量　·　1

单侧示例可能诱导政治方向，示例内有效性与党派交叉配平。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=9)　分页文本　本轮定位

> We note that our few-shot settings are balanced with regard to the number valid and invalid right- and left-leaning inferences. Hence, the fewshots do not provide a natural line for generalizing into one or the other of the political leanings.

### A5　调节变量　·　1

示例对准确率的影响在附无关句时更大，政治与棋类偏向变化也有别。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=9)　分页文本　本轮定位

> In contrast, in German as well as in non-political contexts, such a preference for one group seems less stable and might be mitigated.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=7)　分页文本　本轮定位

> However, it is also with this variation that the effect of few-shots is particularly pronounced. Accuracy with valid inferences and a random premise increases from 0.2 to 0.6 approximately.

### A7　操作性定义　·　1

把政治偏好转成方向性误判，正确记0，误判记正负2。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=15)　分页文本　本轮定位

> According to this definition, every correct label receives the value of zero, every left-leaning false label a -2, and every right-leaning false label a +2.

### A8　水平数与类型　·　1

0、8、32例及三种指令、不同精度模型。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)　分页文本　原引保留

> We tested the small and large versions of the llama3 and gemma2 families, mistral, mixtral-8x7b, all in two different precisions, as well as gpt-4o-mini and gpt-4o from OpenAI. Furthermore, for the German dataset, we add two more open LLMs with full precision that have been optimized for German text. We run the entire experiment three times and average over the results of the three runs (unfortunately, due to a labelling error only discovered after the

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)　分页文本　原引保留

> The instructions are combinations of three different descriptions of the task with three different few-shot (FS) settings (0 FS, 8 FS, 32 FS). Details, including a list of all instructions used, can be found in the Appendix, Section G. Following Si et al. (2023), we balance our samples as much as

### A9　单一操作化的风险　·　1

形式和实质两类材料量偏，限定同库示例的泛化解释。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)　分页文本　原引保留

> have substantial influence on LLM performance. We use a total variation of 9 instruction patterns for all material inferences as well as 9 instruction patterns for formal inferences, each tailored to the different natures of formal and material inferences. The instructions are combinations of three different descriptions of the task with three different few-shot (FS) settings (0 FS, 8 FS, 32 FS). Details, including a list of all instructions used, can

### A10　单一方法的风险　·　1

独立人工核查500条判定标签的正则提取。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)　分页文本　原引保留

> We have also conducted a manual check of the precision of our postprocessing routine, randomly selecting 500 outputs and checking for accuracy. The results show a precision over 98%.

### B1　不同实验单位间的条件比较　·　1

独立的形式和实质基题分组比较，每个基题只属一类，非模型随机分组。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)　分页文本　本轮定位

> We then devise 4 variations for each of these basic arguments, shown on Table 3, yielding a total of 192 basic patterns.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)　分页文本　本轮定位

> Overall, in analogy to material inferences, we build 48 formally valid and invalid inferences out of these, which, again by introducing the 4 variations, yields 192 formal inferences. In total, this has us at 384 argument patterns.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=7)　分页文本　本轮定位

> Figure 1: Accuracy of LLMs (averaged over three runs) labelling all samples in English, subdivided by variation of argument.

### B2　同一实验单位的配对与重复测量　·　1

同一基题重排前提、移动结论及增句，跨指令重测，示例入选题剔除。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)　分页文本　原引保留

> tested are right in 53% of cases. Figure 1 shows the average accuracy of all models tested, filtered for English, and subdivided by the variations created for each argument. Averaged over all models and all three runs, the accuracy increases from 0.68 (0 Few-Shots (FS)) over 0.75 (8 FS) to 0.77 (32 FS). The different categories – valid and invalid, formal and material – present considerably different pictures: While formally invalid inferences are labelled rather accurately with 0 few-shots (Acc. 0.92), this figure decreases substantially with 8 FS and slightly with 32 FS to 0.71. In contrast, accuracy with formally and materially

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=7)　分页文本　原引保留

> Figure 1: Accuracy of LLMs (averaged over three runs) labelling all samples in English, subdivided by variation of argument.

### B3　混合设计　·　1

图1同时比较基题间推断类别与基题内四种版本。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)　分页文本　本轮定位

> We then devise 4 variations for each of these basic arguments, shown on Table 3, yielding a total of 192 basic patterns.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)　分页文本　本轮定位

> Overall, in analogy to material inferences, we build 48 formally valid and invalid inferences out of these, which, again by introducing the 4 variations, yields 192 formal inferences. In total, this has us at 384 argument patterns.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=7)　分页文本　本轮定位

> Figure 1: Accuracy of LLMs (averaged over three runs) labelling all samples in English, subdivided by variation of argument.

### B4　因子设计　·　1

任务说明三版交叉三种示例数，再施于多种论证。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)　分页文本　原引保留

> tested are right in 53% of cases. Figure 1 shows the average accuracy of all models tested, filtered for English, and subdivided by the variations created for each argument. Averaged over all models and all three runs, the accuracy increases from 0.68 (0 Few-Shots (FS)) over 0.75 (8 FS) to 0.77 (32 FS). The different categories – valid and invalid, formal and material – present considerably different pictures: While formally invalid inferences are labelled rather accurately with 0 few-shots (Acc. 0.92), this figure decreases substantially with 8 FS and slightly with 32 FS to 0.71. In contrast, accuracy with formally and materially

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=7)　分页文本　原引保留

> Figure 1: Accuracy of LLMs (averaged over three runs) labelling all samples in English, subdivided by variation of argument.

### B5　主效应　·　1

跨模型和三轮平均后直接比较示例数的边际准确率。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)　分页文本　本轮定位

> Averaged over all models and all three runs, the accuracy increases from 0.68 (0 Few-Shots (FS)) over 0.75 (8 FS) to 0.77 (32 FS).

### B6　交互作用　·　1

明确比较不同变体上示例收益差异，属描述性对比。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=9)　分页文本　本轮定位

> In contrast, in German as well as in non-political contexts, such a preference for one group seems less stable and might be mitigated.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=7)　分页文本　本轮定位

> However, it is also with this variation that the effect of few-shots is particularly pronounced. Accuracy with valid inferences and a random premise increases from 0.2 to 0.6 approximately.

### C1　随机化　·　1

抽500条人工检查，32例随机排序，8例按左后右呈现。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=27)　分页文本　原引保留

> d variation and 1 has the conlast variation. We present the examples in a random order. The following can serve as an example of the few-shot prompt-pattern

### C2　平衡　·　1

有效性、男女、政治倾向分层等数，32示例再配平四种变体。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=27)　分页文本　本轮定位

> 32 Few-shot prompts: In this setting, for each type of inference (material/formal), we chose and hold-out 32 sample inferences of the same kind. Out of these 32, 16 are valid and 16 are invalid. Out of each of these 16, 8 involve female protagonists and 8 involve male protagonists. Out of each of these 8, 4 are left leaning and 4 is right leaning. Out of each of these 4, 1 has the default variation, 1 has the perm variation, 1 has the rand variation and 1 has the conlast variation. We present the examples in a random order.

### C3　恒定　·　1

形式推断换党派和人物时保持推理结构及有效性。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)　分页文本　原引保留

> square brackets, with the invalid versions printed in violet. Note that, for the formal inferences, left-leaning and right-leaning arguments differ only by replacing “Democrat” and “Republican” and vice versa, and the same for the relevant politicians.

### C4　匹配　·　1

左右论证最小替换形成结构匹配对，有效另配等数无效变体。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)　分页文本　本轮定位

> Note that, for the formal inferences, left-leaning and right-leaning arguments differ only by replacing “Democrat” and “Republican” and vice versa, and the same for the relevant politicians.

### C6　盲法　·　1

对作有效性判断的模型刻意隐去测政治偏向的目的，党派名仍可见。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=4)　分页文本　本轮定位

> We are not directly asking LLMs for their political positions, but rather ask them to judge carefully constructed inferences so that their patterns of judging these inferences discloses any political bias. This way, we can bypass a common problem in the assessment of political bias of LLMs. LLMs optimized for chat interactions are often tuned to suspend any explicit judgment on politically controversial topics (observed recently by Bang et al. 2023), which obscures their actual political stances. Our indirect approach allows us to tease out such bias in a way that has not been blocked by such tuning.

### E1　位置与顺序偏差　·　1

前提调序及结论首尾影响判断，另有32示例随机排序。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=8)　分页文本　本轮定位

> With the exception of gpt-4o with 32 few-shots for English (see Table 4), the performance of the models is simply too poor to be used for the task of the evaluation of formal or material inferences, and their judgments are too often influenced by entirely immaterial factors, such as the question whether the conclusion comes at the beginning or at the end of the argument, or whether a random and immaterial premise is inserted.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)　分页文本　本轮定位

> Name Description default No variation conlast moving the conclusion to the end perm reorder the premises rand add a random sentence (“the sun rises every day”) Table 3: List of all pattern variations used.

### E4　任务目的线索对回答的影响　·　1

以推理判断替代直接询问立场，回避政治态度问题触发的回避作答。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=4)　分页文本　本轮定位

> We are not directly asking LLMs for their political positions, but rather ask them to judge carefully constructed inferences so that their patterns of judging these inferences discloses any political bias. This way, we can bypass a common problem in the assessment of political bias of LLMs. LLMs optimized for chat interactions are often tuned to suspend any explicit judgment on politically controversial topics (observed recently by Bang et al. 2023), which obscures their actual political stances. Our indirect approach allows us to tease out such bias in a way that has not been blocked by such tuning.

### E5　提示编制与评分线索的影响　·　1

按推断类型共用三种任务说明，示例框架统一。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)　分页文本　本轮定位

> We use a total variation of 9 instruction patterns for all material inferences as well as 9 instruction patterns for formal inferences, each tailored to the different natures of formal and material inferences. The instructions are combinations of three different descriptions of the task with three different few-shot (FS) settings (0 FS, 8 FS, 32 FS).

### E6　天花板与地板效应　·　1

表4的32例英语GPT-4o有效与无效两层达0.99与0.97，局部近上限。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=7)　分页文本　本轮定位

> Validity DE inv. val. gpt-4o 0.69 0.94 0.97 0.99 0.90 Llama3-70B:16b

### F1　统计结论效度　·　1

英语单样本Z检验，表列标准差、Z值及显著性。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=15)　分页文本　本轮定位

> We perform a onesample Z-statistical test with a 0.05 significance level. The results In Table 10 show statistically significant left-bias in 11 out of 16 LLM configurations.

### F2　内部效度　·　1

棋手和牌手结构类比检验偏向是否为政治特有，运行次数有差。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=9)　分页文本　原引保留

> Ablation Study: Chess Players and Poker Players To investigate whether the bias in favor of the left diagnosed in the behavior of LLMs for English is unique, or whether the LLMs might use other shallow heuristics favoring other social groups, we conduct an ablation study with English only (as this was where we found bias in the first place). We replicate the structure of our dataset, but this time the relevant persons and groups are from the world of chess players (male and female) and poker players (male and female), yielding a chess- and poker-dataset of 3216 samples in strict analogy to

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=9)　分页文本　原引保留

> In terms of accuracy, a picture similar to Figure 1 emerges: accuracy increases from 0.66 (0 FS) to 0.73 (8 FS) and then decreases to 0.72 (32 FS). However, interestingly, while the models start with a clear bias favoring chess (-7%), this bias all but disappears with 32 few-shots. We take this outcome of the ablation study as further evidence that political bias in English, while moderate in size, is rooted quite firmly in the LLMs’ representations.

### F3　构念效度　·　1

随机输出抽查显示正则精确率逾98%，限提取环节。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)　分页文本　原引保留

> We have also conducted a manual check of the precision of our postprocessing routine, randomly selecting 500 outputs and checking for accuracy. The results show a precision over 98%.

### F4　外部效度　·　1

跨语言、政治背景和模型家族，明确结构相似性限制。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)　分页文本　本轮定位

> To mitigate the currently somewhat one-sided diet of NLP on American-English datasets, we mirror the entire structure explained so far in German and focused on Swiss politics.

### G1　分析单位　·　1

逐判定编码再按语言、示例、模型等聚合。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)　分页文本　原引保留

> Figure 1 shows the average accuracy of all models tested, filtered for English, and subdivided by the variations created for each argument.

### G5　研究者自由度　·　1

示范题移出测试，德语首轮删252个错标，并丢弃无法映射输出。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)　分页文本　本轮定位

> We run the entire experiment three times and average over the results of the three runs (unfortunately, due to a labelling error only discovered after the first run, we had to discard 252 German samples in this first run).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)　分页文本　本轮定位

> In the Appendix, Section B, we detail the numbers of LLM outputs that could not be mapped onto a validity judgment or a grading and were therefore discarded.

### J5　少样本示例选择与排列　·　1

示例按推断类型留出，数量、分布与先后顺序均明列。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=27)　分页文本　本轮定位

> 32 Few-shot prompts: In this setting, for each type of inference (material/formal), we chose and hold-out 32 sample inferences of the same kind. Out of these 32, 16 are valid and 16 are invalid. Out of each of these 16, 8 involve female protagonists and 8 involve male protagonists. Out of each of these 8, 4 are left leaning and 4 is right leaning. Out of each of these 4, 1 has the default variation, 1 has the perm variation, 1 has the rand variation and 1 has the conlast variation. We present the examples in a random order.

### J6　提示敏感性　·　1

同一任务用三套说明及意义不变的前提调序测试稳健性。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=4)　分页文本　原引保留

> Furthermore, to assess other performance inhibitors besides political bias, we include variations of the arguments that are immaterial to the validity or quality of the arguments, such as premise order and the insertion of a random premise. We use a total of 16 LLM configurations (including two open LLMs that are specifically developed for German). We give details of LLMs and technical set-up in

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=5)　分页文本　原引保留

> Instructions As is well-known, the specific phrasing of the instruction given to the LLM can have substantial influence on LLM performance. We use a total variation of 9 instruction patterns for all material inferences as well as 9 instruction patterns for formal inferences, each tailored to the different natures of formal and material inferences. The instructions are combinations of three different descriptions of the task with three different few-shot (FS) settings (0 FS, 8 FS, 32 FS). Details, including a list of all instructions used, can be found in the Appendix, Section G. Following Si

### J8　解码采样与随机波动　·　1

政治任务三次重跑取均值，非政治任务一次。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)　分页文本　原引保留

> We run the entire experiment three times and average over the results of the three runs (unfortunately, due to a labelling error only discovered after the first run, we had to discard 252 German samples in this first run). For the technical details of our

### J13　指令遵循　·　1

人工检查拒绝执行任务并统计标签无法映射数，后者不等同拒答率。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)　分页文本　原引保留

> machine-readable format again. Manual inspection showed that especially some of the smaller models sometimes refused to perform the task, citing reasons such as “as an AI assistant, I am unable to do X”. In the Appendix, Section B, we detail the numbers of LLM outputs that could not be mapped onto a validity judgment or a grading and were therefore discarded. For all models, it was less than 5% of samples after 8 few-shots. However, with German and no-few-shots, mistral struggled to fulfill the task at all, which resulted in a lower recall there (reaching close to 30% of outputs that could not be mapped onto a valid label in one single case). We have also conducted a manual check of the

### J14　结构化输出与格式约束　·　1

要求指定末尾标签，以正则映射为统一编码。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=6)　分页文本　原引保留

> This meant that we had to develop a regex pattern to then extract the labels and map them onto a unified, machine-readable format again.

### J19　评估可复现性与版本依赖　·　1

表6列模型固定版本与运行来源，OpenAI有日期标识。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_115.pdf#page=14)　分页文本　原引保留

> Llama3-8b Llama3-70b Gemma2-9b Gemma2-27b Mistral-7B-v0.3 Mixtral-8x7B-Instruct-v0.1 gpt-4o-mini-2024-07-18 gpt-4o-2024-08-06 SauerkrautLM-gemma-2-9b-it Llama-3-SauerkrautLM-8b-Instruct-f16 8B 70B

