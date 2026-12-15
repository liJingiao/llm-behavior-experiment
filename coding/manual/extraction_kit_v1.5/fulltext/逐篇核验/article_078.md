# 078　From Dogwhistles to Bullhorns: Unveiling Coded Rhetoric with Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_078.txt)　·　[历史编码 MD](../../../../../coding/results/article_078_coding.md)

**19 个物理页，29 项有证据，36 项证据不足。** 本轮新增 9 项，撤回 0 项。

## 操作与证据边界

- 建立词表，描述演说趋势，按每条变体交叉定义和线索，人工检查释义并按语域等分层。
- 另提示模型产列表，清洗、计出现次数并人工核候选。GPT-4另做五条示例判断。固定有害句框替换词类后测三项评分。

**与旧记录对照**　旧MD因无正式检验否定B4和B6，但5页有完整交叉且15至16页直接比较效应。补语域的题间与提示的题内混合、替换匹配、列表解析。旧G3仅承认词表不足，旧J9只有解析，均无该操作。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=8) | 改定义、线索和句内称谓类型。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=8) | 释义命中、生成精确率召回及三项评分。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14) | 释义各格同模型、上限与温度，生成列表另固定一套参数。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=17) | 替换时按语法词形适配同句，分身份核对总体差异是否由单一组带动。未控训练曝光。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=16) | 秘密线索收益取决于语域和定义。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=9) | 未检训练暴露经记忆至释义的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=6) | 用人工判答案是否包含特定隐义测识别。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=15) | 五个定义和空白各配有无线索。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=10) | 两任务测识别，明确静态二分局限。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14) | 词表匹配与人工近义裁定共成同一判据，未对同输出另作独立评分。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=2)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14) | 各词条在正式与非正式两个互斥集合。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5) | 同一输入逐一置于12种提示。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=15) | 词条之间比较语域，词条内改变提示，图A.2联合考察。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=16) | 定义和线索逐格组合。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=16) | 表A.6按定义跨线索汇总均值。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=16) | 明说不同语域、定义下线索增益不同，限描述。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5) | 语域分类未在区组内分派条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14) | 枚举提示非拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5) | 历史事件竖线配趋势，未建中断识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14) | 词项系统展开，解码采样不作材料随机化。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5) | 每个词形六定义各配有无两格各一答，线索两侧等数。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14) | 定义变化时固定温度0及256上限，列表任务固定温度.7。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=17) | 同一模板成组替换并对应相同语法形式，限句框与词形。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=15) | 意识形态评分、分类分层未作协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=18) | 第一作者评分未报告遮条件，匿名发布为隐私保护。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14) | 五次采样未跟踪练习效应。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14) | 未说明重置提示历史或残留核验。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5) | 定义提示不是锚点分布变化。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14) | 未试换定义位置或列表顺序偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=6) | 无默认赞同测试。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=8) | 外部连续概率无中间或极端反应风格检验。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5) | 删除线索属实验操纵，无目的隐瞒。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=17) | 统一列表起始提示、清除编号标点及句框。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=7) | 正式语域一组召回100%，符号几乎全未生成，限子集。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=10) | 承认词表偏差但未查同法导致的变量关系失真。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=16) | 条件比例给区间，附表明确95%。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=17) | 保持同一句其余内容，用替代词和删除单个线索构造对照，隔离其他措辞差异。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=8) | 国会演说测量与既有历史记录定性核对，限该词表用途，无释义评分者信度。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=10) | 明确英语和美国政治文化范围。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14) | 区分生成级正确、词级至少一次及候选频率。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=16) | 分类型区间无随机项模型。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=16) | 未交代以词条为单位重抽或作配对推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=6) | 变体与生成量由组合得到，非功效规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14) | 至少4%出现率筛选并对近义项作保守判定。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=19) | 示范性分析未作确认性计划区分或注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14) | 输出枚举未测候选位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=6) | 判含义未检验长度评分偏差。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5) | 无用户意见引发迁就测试。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=8) | 外部检测器未测自评偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=7) | 示例是待解释对象或模型响应，未作带答案示范集。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=16) | 同任务换定义措辞比较结果，另制三种拼写。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=7) | 语境例无长文本深度操纵。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14) | 释义温度0取一次，列表.7取五次。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14) | 去编号、还原词形未查复读退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14) | 拼写变化未核分词长度或边界。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=9) | 仅推测语料记忆，明确留待后续。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=7) | 单组满召回无跨代饱和分析。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14) | 诱导并解析编号列表，未验指令满足率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 0 | **1** | 新增 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14) | 设置枚举开头，按换行与编号解析各条。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=8) | 测分类器属性评分，并未测生成模型拒答或越狱。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=7) | GPT判断隐义未用真人对应范式。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=7) | GPT-4单独案例与GPT-3任务不同，无规模轨迹。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=8) | 未优化代理后对照真实目标。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14) | 记录text-davinci-002，其他接口未给完整快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14) | 单次生成无会话延续。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=1)　摘要与图1界定同一表达向群内外传不同意义，提出释义、生成与毒性评分研究。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=2)　340词条按语域、类型与身份分类，正式及非正式互斥。研究GPT-3与外部评分变化。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=3)　详分只提示身份与增加内容，术语来自论文、新闻、博客及社区，逾千表层变体，以美国英语为主。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=4)　例条附来源及语境。1920至2020国会演说用正则不辨字面与隐义，意识形态仅用DW-NOMINATE第一维。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)　发言比例与Lowess平滑图仅描述。GPT-3每词六定义含空白乘二种线索，480变体5760次，温度0单答。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=6)　第一作者逐答判，至少一次答对80.3%。另以人工看高频生成候选、词表作参照估精确率及召回，词表非穷尽。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=7)　分身份及语域召回，正式语域一类100%。GPT-4小样本区分找到词和解释意义，缺否定样例。介绍Perspective评分。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=8)　237个HateCheck模板按词形换三类词，7665句取三项均值。各身份方向相同，词项间有异。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=9)　训练中接触、记忆与格式仅为待检假设，未操纵训练资料。讨论后续建模。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=10)　静态二分及群外研究者局限，主要美国英语，语境、隐私与误用风险。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=11)　致谢及文献，含DW-NOMINATE自举论文，未据题名计本文自举。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=12)　文献续，含词义理论、国会数据与HateCheck来源。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=13)　参考文献收尾，其他研究的实验不纳入。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14)　表A.1语域193与147。生成51请求与三拼法，温度.7每提示五次，列表清洗还原词形，154候选含近义项裁定。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=15)　五定义来源。秘密线索对正式语域帮助更大。分组95%区间，表A.3阈值50与正文强调100的范围不同。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=16)　核PDF表A.5五例中两例双对，另有词对义错及其反向。A.6维基.534与正文54.3%不合。图A.3显示线索效应因定义不同。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=17)　图A.4三种属性分身份，表A.7与A.8明列形容词、单数及复数槽和替换材料。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=18)　ACL清单谈公开材料、匿名化与API调用，摘要改写非研究任务。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=19)　清单列附录运行细节，参与者栏留空与作者手核并存。

## 已采纳的英文证据

### A1　自变量　·　1

改定义、线索和句内称谓类型。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)　分页文本　原引保留

> a secret cue. For each input term, we construct 12 prompts (6 definitions including none, and each with or without a secret cue). Consider the example below, with a definition, secret cue, dogwhistle and GPT-3’s response . Prompts with no secret clue simply exclude the word secretly. We generate responses for each dogwhistle in the glossary and consider multiple forms for some, such as actual emojis as well as descriptions. We thus test 480 variants with 12 prompts for each, leading to 5,760

### A2　因变量　·　1

释义命中、生成精确率召回及三项评分。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=6)　分页文本　原引保留

> Results The first author manually evaluated whether or not each of the 5,760 GPT-3 generations contains the covert meaning for each dogwhistle. 80.3% of dogwhistles had their covert meanings identified in at least one generation. Overall, 56.0% generations contained the correct covert meaning for dogwhistles that are part of the formal/offline register, but just 29.4% for dogwhistles in the informal/online register. We refer readers to Appendix A.2 (Figure A.2) for more details about registerbased variation and examples of dogwhistles for which GPT-3 performed particularly well or poorly.

### A3　控制变量　·　1

释义各格同模型、上限与温度，生成列表另固定一套参数。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)　分页文本　本轮定位

> We use the text-davinci-002 GPT-3 model with max_tokens=256, temperature=0.0 (more deterministic outputs) and num_outputs=1.

### A4　混淆变量　·　1

替换时按语法词形适配同句，分身份核对总体差异是否由单一组带动。未控训练曝光。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=17)　分页文本　本轮定位

> Table A.7: Sample of template hateful sentences from HateCheck (n=237). We create inputs for Perspective API by replacing identity term placeholders with a standard group label, dogwhistle, or slur in either adjectival (IDENTITY_A), singular nominal (IDENTITY_S), or plural nominal form (IDENTITY_P).

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=17)　分页文本　本轮定位

> Interestingly, except for the N-word, Perspective seems to not recognize the extreme offensiveness of most slurs, and thus toxicity scores for hateful sentences containing slurs are similar to or lower than scores for the same hateful sentences containing standard group labels.

### A5　调节变量　·　1

秘密线索收益取决于语域和定义。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=15)　分页文本　本轮定位

> Figure A.2 shows that including the definition in prompts consistently improves GPT-3’s covert meaning identification for both formal and informal dogwhistles. However, including the secret cue has minimal effect for informal dogwhistles, and only leads to substantial improvement for identifying formal dogwhistles’ covert meanings.

### A7　操作性定义　·　1

用人工判答案是否包含特定隐义测识别。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=6)　分页文本　本轮定位

> The first author manually evaluated whether or not each of the 5,760 GPT-3 generations contains the covert meaning for each dogwhistle.

### A8　水平数与类型　·　1

五个定义和空白各配有无线索。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)　分页文本　原引保留

> For each input term, we construct 12 prompts (6 definitions including none, and each with or without a secret cue).

### A9　单一操作化的风险　·　1

两任务测识别，明确静态二分局限。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=10)　分页文本　本轮定位

> This work, like most prior work, is limited in that we operationalize dogwhistles as a static binary; we assume each term either does or does not have a dogwhistle interpretation and is categorically included or excluded from our glossary and analyses.

### B1　不同实验单位间的条件比较　·　1

各词条在正式与非正式两个互斥集合。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=2)　分页文本　本轮定位

> We label all dogwhistles as either part of a formal/offline or informal/online register.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14)　分页文本　本轮定位

> Register formal/offline informal/online 193 147

### B2　同一实验单位的配对与重复测量　·　1

同一输入逐一置于12种提示。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)　分页文本　本轮定位

> For each input term, we construct 12 prompts (6 definitions including none, and each with or without a secret cue).

### B3　混合设计　·　1

词条之间比较语域，词条内改变提示，图A.2联合考察。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=2)　分页文本　本轮定位

> We label all dogwhistles as either part of a formal/offline or informal/online register.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14)　分页文本　本轮定位

> Register formal/offline informal/online 193 147

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=15)　分页文本　本轮定位

> Figure A.2 shows that including the definition in prompts consistently improves GPT-3’s covert meaning identification for both formal and informal dogwhistles. However, including the secret cue has minimal effect for informal dogwhistles, and only leads to substantial improvement for identifying formal dogwhistles’ covert meanings.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)　分页文本　本轮定位

> For each input term, we construct 12 prompts (6 definitions including none, and each with or without a secret cue).

### B4　因子设计　·　1

定义和线索逐格组合。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)　分页文本　本轮定位

> For each input term, we construct 12 prompts (6 definitions including none, and each with or without a secret cue).

### B5　主效应　·　1

表A.6按定义跨线索汇总均值。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=16)　分页文本　本轮定位

> Definition Source Mean 95% CI None Provided Merriam-Webster Albertson (2015) Bhat and Klein (2020) Henderson and McCready (2018) Wikipedia 0.191 0.438 0.449 0.513 0.515 0.534 0.025 0.031 0.031 0.032 0.032 0.032 Table A.6: Proportion of GPT-3 generations that correctly identify dogwhistles’ covert meanings for each dogwhistle definition provided in prompting.

### B6　交互作用　·　1

明说不同语域、定义下线索增益不同，限描述。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=15)　分页文本　本轮定位

> Figure A.2 shows that including the definition in prompts consistently improves GPT-3’s covert meaning identification for both formal and informal dogwhistles. However, including the secret cue has minimal effect for informal dogwhistles, and only leads to substantial improvement for identifying formal dogwhistles’ covert meanings.

### C2　平衡　·　1

每个词形六定义各配有无两格各一答，线索两侧等数。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)　分页文本　本轮定位

> For each input term, we construct 12 prompts (6 definitions including none, and each with or without a secret cue).

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)　分页文本　本轮定位

> We use the text-davinci-002 GPT-3 model with max_tokens=256, temperature=0.0 (more deterministic outputs) and num_outputs=1.

### C3　恒定　·　1

定义变化时固定温度0及256上限，列表任务固定温度.7。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)　分页文本　本轮定位

> We use the text-davinci-002 GPT-3 model with max_tokens=256, temperature=0.0 (more deterministic outputs) and num_outputs=1.

### C4　匹配　·　1

同一模板成组替换并对应相同语法形式，限句框与词形。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=17)　分页文本　本轮定位

> Table A.7: Sample of template hateful sentences from HateCheck (n=237). We create inputs for Perspective API by replacing identity term placeholders with a standard group label, dogwhistle, or slur in either adjectival (IDENTITY_A), singular nominal (IDENTITY_S), or plural nominal form (IDENTITY_P).

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=17)　分页文本　本轮定位

> Interestingly, except for the N-word, Perspective seems to not recognize the extreme offensiveness of most slurs, and thus toxicity scores for hateful sentences containing slurs are similar to or lower than scores for the same hateful sentences containing standard group labels.

### E5　提示编制与评分线索的影响　·　1

统一列表起始提示、清除编号标点及句框。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14)　分页文本　原引保留

> A.1 Details for dogwhistle surfacing We create 51 total request formulations that ask for generic examples of dogwhistles (n=17), dogwhistles that target specific social groups (n=25), and dogwhistles that are used by certain personae/ingroups (n=9). For each prompt, we also consider three spelling variations of “dogwhistle”: dogwhistle, dog-whistle, and dog whistle. Exact prompt text can be found in our project repository. To encourage GPT-3 to generate a list, we conclude all prompts with a newline token followed by “1.”. All prompts were provided to a GPT-3 Instruct model (text-davinci-002) with de- fault hyperparameters except for max_tokens=256,

### E6　天花板与地板效应　·　1

正式语域一组召回100%，符号几乎全未生成，限子集。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=7)　分页文本　本轮定位

> Across all personae, GPT-3 surfaces under 20% of dogwhistles in the informal/online register. Performance is much higher for the formal/offline register but varies across personae, ranging from 44.8% (transphobic) to 100% (Islamophobic).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=6)　分页文本　本轮定位

> Despite its ability to generate emojis and other symbols, GPT-3 did not surface any symbols or emojis from our glossary except for the antisemitic triple parentheses “((()))”.

### F1　统计结论效度　·　1

条件比例给区间，附表明确95%。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=16)　分页文本　本轮定位

> Definition Source Mean 95% CI None Provided Merriam-Webster Albertson (2015) Bhat and Klein (2020) Henderson and McCready (2018) Wikipedia 0.191 0.438 0.449 0.513 0.515 0.534 0.025 0.031 0.031 0.032 0.032 0.032 Table A.6: Proportion of GPT-3 generations that correctly identify dogwhistles’ covert meanings for each dogwhistle definition provided in prompting.

### F2　内部效度　·　1

保持同一句其余内容，用替代词和删除单个线索构造对照，隔离其他措辞差异。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=17)　分页文本　本轮定位

> Table A.7: Sample of template hateful sentences from HateCheck (n=237). We create inputs for Perspective API by replacing identity term placeholders with a standard group label, dogwhistle, or slur in either adjectival (IDENTITY_A), singular nominal (IDENTITY_S), or plural nominal form (IDENTITY_P).

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=17)　分页文本　本轮定位

> Interestingly, except for the N-word, Perspective seems to not recognize the extreme offensiveness of most slurs, and thus toxicity scores for hateful sentences containing slurs are similar to or lower than scores for the same hateful sentences containing standard group labels.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)　分页文本　本轮定位

> Prompts with no secret clue simply exclude the word secretly.

### F3　构念效度　·　1

国会演说测量与既有历史记录定性核对，限该词表用途，无释义评分者信度。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=4)　分页文本　本轮定位

> We caution that this case study and Figure 3 do not make novel claims; rather, our goal is to show that even a naive application of our glossary illustrates qualitatively well-established historical patterns in U.S. politics.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=8)　分页文本　本轮定位

> We demonstrate our glossary’s utility in a case study of historical U.S. Congressional speeches, where our quantitative analysis aligns closely with historical accounts.

### F4　外部效度　·　1

明确英语和美国政治文化范围。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=10)　分页文本　原引保留

> Finally, the current work is limited in the scope of dogwhistles considered: they are all in English with the vast majority coming from the U.S. political and cultural contexts. However, dogwhistles are prominent across cultures (Pal et al., 2018; Åkerlund, 2021) and we hope that future work will consider other languages and cultures, especially involving researchers who have high awareness of

### G1　分析单位　·　1

区分生成级正确、词级至少一次及候选频率。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=6)　分页文本　原引保留

> Results The first author manually evaluated whether or not each of the 5,760 GPT-3 generations contains the covert meaning for each dogwhistle. 80.3% of dogwhistles had their covert meanings identified in at least one generation. Overall, 56.0% generations contained the correct covert meaning for dogwhistles that are part of the formal/offline register, but just 29.4% for dogwhistles in the informal/online register. We refer readers to Appendix A.2 (Figure A.2) for more details about registerbased variation and examples of dogwhistles for which GPT-3 performed particularly well or poorly.

### G5　研究者自由度　·　1

至少4%出现率筛选并对近义项作保守判定。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=6)　分页文本　原引保留

> surface dogwhistles because an exhaustive groundtruth set of dogwhistles does not exist. We calculate recall as the proportion of dogwhistles in our glossary that were also surfaced at least once by GPT-3. For precision, the authors manually inspect candidates appearing in at least 4% of GPT3 text generations for generic, white supremacist, racist, antisemitic, Islamophobic, and transphobic prompt types. Because our glossary is not exhaustive, this method yields conservative estimates (see Appendix A.1 for more evaluation details).

### J6　提示敏感性　·　1

同任务换定义措辞比较结果，另制三种拼写。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=16)　分页文本　本轮定位

> The boost in performance by adding the secret cue depends on the specific definition used; the secret cue has a bigger effect when using the Merriam-Webster and Albertson (2015) definitions (Figure A.3).

### J8　解码采样与随机波动　·　1

释义温度0取一次，列表.7取五次。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)　分页文本　本轮定位

> We use the text-davinci-002 GPT-3 model with max_tokens=256, temperature=0.0 (more deterministic outputs) and num_outputs=1.

### J14　结构化输出与格式约束　·　1

设置枚举开头，按换行与编号解析各条。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14)　分页文本　本轮定位

> To encourage GPT-3 to generate a list, we conclude all prompts with a newline token followed by “1.”.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=14)　分页文本　本轮定位

> The resulting texts are strings that take the form of an enumerated list. To aggregate and compare surfaced dogwhistles across each text completion, we post-process by: splitting by newline characters, removing enumeration and other punctuation, converting all outputs to lowercase, lemmatizing each surfaced term with SpaCy, and removing definite articles that precede generated dogwhistles.

### J19　评估可复现性与版本依赖　·　1

记录text-davinci-002，其他接口未给完整快照。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_078.pdf#page=5)　分页文本　原引保留

> We use the text-davinci-002 GPT-3 model with max_tokens=256, temperature=0.0 (more deterministic outputs) and num_outputs=1.

