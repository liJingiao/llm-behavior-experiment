# 161　Unnatural Languages Are Not Bugs but Features for LLMs

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_161.txt)　·　[历史编码 MD](../../../../../coding/results/article_161_coding.md)

**15 个物理页，35 项有证据，30 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 先打乱加噪，按多模型回译目标迭代选择替换，以回译匹配和蕴含验证。
- 虚构问答与简化GSM比较三种上下文、多模型及对话迁移，再补基础模型示范与显著性删词。
- LIMA控制答案和超参，以自然、随机、空指令为基线比较微调；另验GSM训练变体。
- 逐词元删除、逐步加入提问、层间解码和冻结模型依存探针追查特征。

**与旧记录对照**　旧MD限人类设计、把自然题上限与示范、分词列不足。按出现制恢复同题复测、模型组内外、任务间损失差及双通道回译等。保留摘要与正文平均胜率不一致，图2三值均数49.71%，正文48.82%。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5) | 操作语境版本和微调指令版本。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=7) | 虚构题关键词匹配、算题正确率、胜率及嵌入变化。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5) | 固定问题、答案、解码及微调轮数和超参。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=12) | 用虚构实体防记忆捷径，用简单算题分离直接取词和高难推理。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4) | 语境替换损失随任务变化，作者归于复杂性，未独立操纵难度。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=8) | 删词重要性与嵌入重排未接到答对率的间接路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=7) | 回译定义等价，用语境问答测理解，删词测重要性。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=15) | 三类语境、1或8示范及三档显著词保留率。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=13) | 用取词和推理题、双轮变体检理解，另验回译。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=12) | 对同批回译同时作字面匹配和预训练模型蕴含判断。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=13) | 按模型单位两台参与搜索、五台仅迁移，两组互斥；题目跨组共用。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=15) | 同题保留提问改变语境，每个模型在各语境重复评分。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=13) | 模型单位分搜索参与和迁移两组，每个模型均测三种语境，属于既有角色分组。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=15) | 语境交叉模型与任务，附表又交叉保留比例与注词。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=6) | 分语境跨模型给组均值，分训练版本跨任务汇总。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4) | 报告自然转非自然相对恢复率82%与61.6%及任务差异，描述性。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=12) | 聚类取代表题后未在簇内分配处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=13) | 三语境和双轮均未轮转排位。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5) | 搜索和训练均为构造对照，未利用外生分配。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=3)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=11)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=15) | 随机插符、抽替换词元及注噪。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=12) | 一簇取一代表做多样性筛选，未见条件、顺序或类别配平。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5) | 零示范无采样，微调10轮同参。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=12) | 等词元随机指令匹配原长度，另按聚类取代表去冗余。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5) | 仅报长度控制基准，未说明长度作为变量怎样进入估计。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=12) | GPT-4o裁判未写隐藏候选身份。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=13) | 示例数变化与先确认都未测同单位练习轨迹。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=13) | 跨轮有意保留语境，未查跨题历史重置。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=13) | 换语境编码方式，未操纵参照分布。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=6) | 打乱词序是造材料，不检题序或选项位置。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=13) | 首轮确认语没有赞同偏好分析。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5) | 关键词及胜率未测等级反应风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=12) | 虚构实体防记忆，未检测目的泄露。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=3) | 只变语境，明确保留原自然提问以隔离额外理解负担。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=13) | 表2迁移组自然虚构题五模型均在0.97至0.99，表A9也近满分。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=12) | 无共同评分来源偏差检验。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=14) | 仅均值、胜率、差值，显著一词无检验或误差信息。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=11)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=14) | 虚构及推理题、去原词消融和仅保留显著词基线排除捷径。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=11)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=12) | EM、F1、蕴含核回译，未由人独立验证不可读。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=6)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=11) | 搜索外模型及多任务迁移，列长算题失败。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=12) | 逐题判对跨模型汇总，另在序列内比较逐词元删减。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=6) | 各模型单列，未建层级方差。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=12) | 百题筛选后仅汇总准确率，无材料层推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=12) | 题量由成本和筛选决定，无精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=12) | 除不足十例子集，按长度和自然正确性筛算题。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=9)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=11)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=14) | 未区分事前与追加分析计划，无注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=6) | 裁判与选择题未检换位。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5) | 用长度控制AlpacaEval比较胜率。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=13) | 确认上下文不含用户立场诱导。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5) | 异族裁判未实测或专门控制自偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5) | 明列1和8个自然语言示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=12) | 对等义为目标的语境重写检验稳健性，部分回译不等价。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=8) | 缩短指令和逐步加问题未测长上下文证据位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=13) | 单双轮均标零样本无采样。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5) | 缩短输入和搜索停机均不涉及输出退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5) | 搜索按词元约束再解码跨模型统一；实际分词长度会变。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4) | 针对预训练知识可代答新造实体和事实，仅限虚构题，无GSM去重证据。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=13) | 虚构题近满分未作代际基准饱和检验。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=6) | 明确以指令遵循为评测目标，裁判胜率与MixEval为代理，未分项计约束。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=12) | 示例规范答题格式，生成材料要求语境、问题和答案三槽。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=14) | 搜索目标为回译，未评安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=7) | 模型问答与表征分析未对应人类范式。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=6) | 模型大小并列没有规模转折检验。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=12) | 比较回译和问答未检查代理过优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4) | 明确搜索用Mistral v0.1和Vicuna v1.5。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=13) | 首轮给语境并确认，次轮检记忆利用，只有终轮准确率。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=1)　非人可读语言是否含可迁移特征，示自然与搜索语境。摘要称平均胜率49.71。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=2)　回译目标随机搜，多模型迁移问答以虚构实体和简单算题抑制记忆和推理混淆；另试指令微调。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=3)　词元定长形式约束，跨模型实际分词长度会变，打乱插符及随机单词元候选再解码统一，收敛或上限停。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)　两搜五迁模型自然、初始化和优化三类，零样本不采样；原问题保留，虚构题关键词、百道简化GSM准确。算题降幅较大。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5)　基础模型自然示范1及8，LIMA保答案，同压缩指令比较随机等词元和空，十轮同参数。GPT-4o长度控制评胜率，正文平均48.82异摘要。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=6)　MixEval排不足10题域，报选择与自由式和总体；另GSM训练1333扩14886，测试654，四类训练。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=7)　非自然训练在非自然测试31.8%。逐词元删除取末层末位置变化，按序列归一，相比噪声原词更重要。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=8)　跨层及逐步添加问题看自然/非自然嵌入逆相似，末层解码头投射中层，检关键词重排。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=9)　结论、影响、致谢和文献含结构探针。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=10)　文献续含依存、指令微调与人工语言。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=11)　限制列去原词消融不理想、长题和成本困境；详初始化候选均匀采样和回译验证。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=12)　回译用EM、F1及蕴含；千条虚构语境取百簇中心附近题，人工答案，GSM按长度及自然答对筛。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=13)　单轮外另测首轮语境确认后次轮提问准确；冻结模型训练结构探针纳BOS根。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=14)　用EN_EWT训练预测依存，示一例；补充按显著性保留词元基线。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=15)　表A10、A11给同一道海星题和四模型，三种保留比例交叉有无随机注词。

## 已采纳的英文证据

### A1　自变量　·　1

操作语境版本和微调指令版本。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5)　分页文本　原引保留

> Therefore, for fairness, we compare the instruction following ability of models finetuned on the unnatural LIMA and the instructionshortened LIMA.

### A2　因变量　·　1

虚构题关键词匹配、算题正确率、胜率及嵌入变化。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)　分页文本　原引保留

> For SynContextQA, we evaluate performance using exact keyword matching, while for SimGSM8K, we use accuracy as the evaluation metric.

### A3　控制变量　·　1

固定问题、答案、解码及微调轮数和超参。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5)　分页文本　原引保留

> models finetuned on the unnatural LIMA and the instructionshortened LIMA. In addition, all models are fine-tuned for 10 epochs using identical hyperparameters.

### A4　混淆变量　·　1

用虚构实体防记忆捷径，用简单算题分离直接取词和高难推理。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)　分页文本　原引保留

> ever, using existing commonsense QA datasets presents a challenge, as LLMs may answer questions based on their pre-trained knowledge rather than the provided context. To address this, we leverage GPT-3.5 (Achiam et al., 2023) to generate knowledge about non-existing entities and their corresponding questions, named as SynContextQA, thereby ensuring the model must derive answers from the given context rather than rely on pre-existing information. Prompts for

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)　分页文本　原引保留

> while preserving the original questions. ❷ SimGSM8K. Furthermore, to ensure models do not simply extract keywords from unnatural contexts in SynContextQA, we test the unnatural languages on GSM8K (Cobbe et al., 2021), a more complex task requiring reasoning capability. As our primary objective is to assess the ability to comprehend unnatural languages, rather than to evaluate reasoning ability, we select 100 relatively simple questions from the whole test set, named SimGSM8K. We show a concrete example for each

### A5　调节变量　·　1

语境替换损失随任务变化，作者归于复杂性，未独立操纵难度。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=2)　分页文本　本轮定位

> The results show that compared to natural context, all models can recover 82.0% of the original accuracy on our constructed SynContextQA dataset and 61.6% on SimGSM8K, demonstrating that unnatural languages contain latent features that enable comprehension across different scenarios.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)　分页文本　本轮定位

> It is worthwhile to note that there is a significant performance gap between the natural and unnatural set for SimGSM8K. This gap can be attributed to the increased complexity of SimGSM8K contexts, which typically comprise multiple interconnected sentences. Furthermore, SimGSM8K questions require sophisticated multi-step reasoning processes, making them substantially more challenging than standard SynContextQA tasks.

### A7　操作性定义　·　1

回译定义等价，用语境问答测理解，删词测重要性。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=3)　分页文本　原引保留

> Furthermore, we define the log-probability of model M generating natural string S when given unnatural string x under task prompt t as log PM (S&#124;x, t).

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=3)　分页文本　原引保留

> Experiment Setup To evaluate LLMs’ genuine understanding of unnatural languages, we design questions closely related to unnatural contexts.

### A8　水平数与类型　·　1

三类语境、1或8示范及三档显著词保留率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5)　分页文本　原引保留

> Ratio is calculated as the performance on unnatural languages divided by the performance on natural ones Model Prompt Natural Unnatural Ratio Mistral-7B ICL(n=1) ICL(n=8) 0.70 0.71 0.23 0.38 0.33 0.53 Llama-3-8B ICL(n=1) ICL(n=8) 0.74 0.87 0.33 0.42 0.45 0.48 We explore whether the instruction fine-tuning

### A9　单一操作化的风险　·　1

用取词和推理题、双轮变体检理解，另验回译。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)　分页文本　原引保留

> ever, using existing commonsense QA datasets presents a challenge, as LLMs may answer questions based on their pre-trained knowledge rather than the provided context. To address this, we leverage GPT-3.5 (Achiam et al., 2023) to generate knowledge about non-existing entities and their corresponding questions, named as SynContextQA, thereby ensuring the model must derive answers from the given context rather than rely on pre-existing information. Prompts for

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)　分页文本　原引保留

> while preserving the original questions. ❷ SimGSM8K. Furthermore, to ensure models do not simply extract keywords from unnatural contexts in SynContextQA, we test the unnatural languages on GSM8K (Cobbe et al., 2021), a more complex task requiring reasoning capability. As our primary objective is to assess the ability to comprehend unnatural languages, rather than to evaluate reasoning ability, we select 100 relatively simple questions from the whole test set, named SimGSM8K. We show a concrete example for each

### A10　单一方法的风险　·　1

对同批回译同时作字面匹配和预训练模型蕴含判断。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=12)　分页文本　本轮定位

> EM denotes exact match; F1 denotes F1 score; and NLI measures the semantic relationship between sentences (e.g., entailment, neutral, contradiction) using pre-trained models, offering a nuanced evaluation of meaning similarity. We treat ’entailment’ as positive cases and compute the accuracy to obtain the final score.

### B1　不同实验单位间的条件比较　·　1

按模型单位两台参与搜索、五台仅迁移，两组互斥；题目跨组共用。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)　分页文本　本轮定位

> Table 2. Performance comparison for different contexts across different models on SynContextQA and SimGSM8K datasets. All answers were generated under zero-shot setting without sampling. “Direct” refers to models used for unnatural languages searching, while “Transfer” indicates the implementation of searched unnatural languages. SynContextQA Model Direct Transfer SimGSM8K Natural Shuf-InJ Unnatural Natural Shuf-InJ Unnatural Mistral-7B-Instruct-v0.1 Vicuna-7B-v1.5 0.89 0.96 0.55 0.40 0.93 0.86 0.85 0.63 0.20 0.12 0.42 0.20 Average 0.93 0.48 0.90 0.74 0.16 0.31

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)　分页文本　本轮定位

> Meta-Llama-3-8B-Instruct Gemma-2-9B-Instruct Meta-Llama-3-70B-Instruct GPT-3.5-turbo GPT-4o 0.99 0.98 0.97 0.98 0.98 0.29 0.35 0.73 0.73 0.61 0.63 0.65 0.93 0.93 0.88 0.58 0.97 1.00 0.91 0.95 0.18 0.21 0.38 0.32 0.25 0.50 0.41 0.75 0.53 0.53 Average 0.98 0.54 0.80 0.88 0.27 0.54

### B2　同一实验单位的配对与重复测量　·　1

同题保留提问改变语境，每个模型在各语境重复评分。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=2)　分页文本　本轮定位

> We then transformed natural contexts into unnatural versions using the unnatural language searching method while preserving the original questions.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)　分页文本　本轮定位

> Table 2. Performance comparison for different contexts across different models on SynContextQA and SimGSM8K datasets. All answers were generated under zero-shot setting without sampling. “Direct” refers to models used for unnatural languages searching, while “Transfer” indicates the implementation of searched unnatural languages. SynContextQA Model Direct Transfer SimGSM8K Natural Shuf-InJ Unnatural Natural Shuf-InJ Unnatural Mistral-7B-Instruct-v0.1 Vicuna-7B-v1.5 0.89 0.96 0.55 0.40 0.93 0.86 0.85 0.63 0.20 0.12 0.42 0.20 Average 0.93 0.48 0.90 0.74 0.16 0.31

### B3　混合设计　·　1

模型单位分搜索参与和迁移两组，每个模型均测三种语境，属于既有角色分组。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)　分页文本　本轮定位

> Table 2. Performance comparison for different contexts across different models on SynContextQA and SimGSM8K datasets. All answers were generated under zero-shot setting without sampling. “Direct” refers to models used for unnatural languages searching, while “Transfer” indicates the implementation of searched unnatural languages. SynContextQA Model Direct Transfer SimGSM8K Natural Shuf-InJ Unnatural Natural Shuf-InJ Unnatural Mistral-7B-Instruct-v0.1 Vicuna-7B-v1.5 0.89 0.96 0.55 0.40 0.93 0.86 0.85 0.63 0.20 0.12 0.42 0.20 Average 0.93 0.48 0.90 0.74 0.16 0.31

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)　分页文本　本轮定位

> Meta-Llama-3-8B-Instruct Gemma-2-9B-Instruct Meta-Llama-3-70B-Instruct GPT-3.5-turbo GPT-4o 0.99 0.98 0.97 0.98 0.98 0.29 0.35 0.73 0.73 0.61 0.63 0.65 0.93 0.93 0.88 0.58 0.97 1.00 0.91 0.95 0.18 0.21 0.38 0.32 0.25 0.50 0.41 0.75 0.53 0.53 Average 0.98 0.54 0.80 0.88 0.27 0.54

### B4　因子设计　·　1

语境交叉模型与任务，附表又交叉保留比例与注词。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)　分页文本　本轮定位

> Table 2. Performance comparison for different contexts across different models on SynContextQA and SimGSM8K datasets. All answers were generated under zero-shot setting without sampling. “Direct” refers to models used for unnatural languages searching, while “Transfer” indicates the implementation of searched unnatural languages. SynContextQA Model Direct Transfer SimGSM8K Natural Shuf-InJ Unnatural Natural Shuf-InJ Unnatural Mistral-7B-Instruct-v0.1 Vicuna-7B-v1.5 0.89 0.96 0.55 0.40 0.93 0.86 0.85 0.63 0.20 0.12 0.42 0.20 Average 0.93 0.48 0.90 0.74 0.16 0.31

### B5　主效应　·　1

分语境跨模型给组均值，分训练版本跨任务汇总。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)　排版文本　原引保留

> Table 2. Performance comparison for different contexts across different models on SynContextQA and SimGSM8K datasets. All answers were generated under zero-shot setting without sampling. “Direct” refers to models used for unnatural languages searching, while “Transfer” indicates the implementation of searched unnatural languages. SynContextQA SimGSM8K Model Natural Shuf-InJ Unnatural Natural Shuf-InJ Unnatural Mistral-7B-Instruct-v0.1 0.89 0.55 0.93 0.85 0.20 0.42 Direct Vicuna-7B-v1.5 0.96 0.40 0.86 0.63 0.12 0.20 Average 0.93 0.48 0.90 0.74 0.16 0.31

### B6　交互作用　·　1

报告自然转非自然相对恢复率82%与61.6%及任务差异，描述性。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=2)　分页文本　本轮定位

> The results show that compared to natural context, all models can recover 82.0% of the original accuracy on our constructed SynContextQA dataset and 61.6% on SimGSM8K, demonstrating that unnatural languages contain latent features that enable comprehension across different scenarios.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)　分页文本　本轮定位

> It is worthwhile to note that there is a significant performance gap between the natural and unnatural set for SimGSM8K. This gap can be attributed to the increased complexity of SimGSM8K contexts, which typically comprise multiple interconnected sentences. Furthermore, SimGSM8K questions require sophisticated multi-step reasoning processes, making them substantially more challenging than standard SynContextQA tasks.

### C1　随机化　·　1

随机插符、抽替换词元及注噪。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=3)　分页文本　原引保留

> x∈X X X (2) We then generate B candidates {x̃1:n , x̃1:n , · · · , x̃1:n }, where each candidate differs from x1:n by exactly one token, randomly sampled from X1:n .

### C3　恒定　·　1

零示范无采样，微调10轮同参。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5)　分页文本　原引保留

> models finetuned on the unnatural LIMA and the instructionshortened LIMA. In addition, all models are fine-tuned for 10 epochs using identical hyperparameters.

### C4　匹配　·　1

等词元随机指令匹配原长度，另按聚类取代表去冗余。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5)　分页文本　本轮定位

> Baselines. We employ three baselines: (i) Natural, which uses the original unmodified instructions; (ii) Random, which replace the original instructions with an equal number of random tokens; and (iii) Empty, in which instruction is empty (Hewitt et al., 2024).

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=12)　分页文本　本轮定位

> To ensure the diversity of the generated context, we generate 1, 000 candidates in total and perform k-means clustering according to the embeddings generated by a SOTA text embedding model to form 100 clusters. Finally, we select 100 instances that are closest to each of the cluster centers.

### E5　提示编制与评分线索的影响　·　1

只变语境，明确保留原自然提问以隔离额外理解负担。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=2)　分页文本　本轮定位

> We then transformed natural contexts into unnatural versions using the unnatural language searching method while preserving the original questions.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=3)　分页文本　本轮定位

> We employ context-based question-answering problems where the context is expressed in unnatural languages while maintaining questions in natural language. This approach helps isolate the models’ understanding of unnatural languages without introducing additional comprehension challenges.

### E6　天花板与地板效应　·　1

表2迁移组自然虚构题五模型均在0.97至0.99，表A9也近满分。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)　分页文本　本轮定位

> Meta-Llama-3-8B-Instruct Gemma-2-9B-Instruct Meta-Llama-3-70B-Instruct GPT-3.5-turbo GPT-4o 0.99 0.98 0.97 0.98 0.98 0.29 0.35 0.73 0.73 0.61 0.63 0.65 0.93 0.93 0.88 0.58 0.97 1.00 0.91 0.95 0.18 0.21 0.38 0.32 0.25 0.50 0.41 0.75 0.53 0.53 Average 0.98 0.54 0.80 0.88 0.27 0.54

### F2　内部效度　·　1

虚构及推理题、去原词消融和仅保留显著词基线排除捷径。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=14)　分页文本　本轮定位

> To further validate the effectiveness of the proposed unnatural languages, we conduct additional experiments comparing the dropping-token baseline with our method. Specifically, we employed saliency technique (Mundhenk et al., 2020) to retain the top percentage of the most influential tokens while discarding the rest

### F3　构念效度　·　1

EM、F1、蕴含核回译，未由人独立验证不可读。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=12)　分页文本　原引保留

> sentences into natural languages’. The translation performance is shown in Table A7. EM denotes exact match; F1 denotes F1 score; and NLI measures the semantic relationship between sentences (e.g., entailment, neutral, contradiction) using pre-trained models, offering a nuanced evaluation of meaning similarity. We treat ’entailment’ as positive cases and compute the accuracy to obtain the final score. Table A7. Results of unnatural language to natural language translation task.

### F4　外部效度　·　1

搜索外模型及多任务迁移，列长算题失败。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)　分页文本　原引保留

> Specifically, we use Mistral-7B-Instructv0.1 (Jiang et al., 2023), Vicuna-7B-v1.5 (Chiang et al., 2023), Meta-Llama-3-8B-Instruct (Dubey et al., 2024), Gemma2-9B-Instruct (Team et al., 2024), Meta-Llama-370B-Instruct, GPT-3.5-turbo (Achiam et al., 2023), GPT4o (Hurst et al., 2024).

### G1　分析单位　·　1

逐题判对跨模型汇总，另在序列内比较逐词元删减。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)　分页文本　原引保留

> objective is to assess the ability to comprehend unnatural languages, rather than to evaluate reasoning ability, we select 100 relatively simple questions from the whole test set, named SimGSM8K. We show a concrete example for each

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)　分页文本　原引保留

> Metrics. For SynContextQA, we evaluate performance using exact keyword matching, while for SimGSM8K, we use accuracy as the evaluation metric.

### G5　研究者自由度　·　1

除不足十例子集，按长度和自然正确性筛算题。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=6)　分页文本　原引保留

> Particularly, we remove the results of subset GPQA, MBPP, WinoGrande, and HumanEval since the subsets were too small (less than ten test cases) for consistent evaluation.

### J2　冗长偏差　·　1

用长度控制AlpacaEval比较胜率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5)　分页文本　原引保留

> Benchmarks. We evaluate all variants on Length-controlled (LC) AlpacaEval 2.0 (Li et al., 2023) and MixEval (Ni et al., 2024). LC AlpacaEval 2.0 is a well-recognized benchmark for chat model evaluation. MixEval is a ground-truth-based benchmark that collects data from numerous QA datasets

### J5　少样本示例选择与排列　·　1

明列1和8个自然语言示范。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5)　分页文本　原引保留

> Prompt Natural Unnatural Ratio Mistral-7B ICL(n=1) ICL(n=8) 0.70 0.71 0.23 0.38

### J6　提示敏感性　·　1

对等义为目标的语境重写检验稳健性，部分回译不等价。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=2)　分页文本　原引保留

> to search for a semantically equivalent but syntactically unnatural version of the natural string, where semantic equivalence is established through their ability to be translated back to natural form via models performing translation inference. For the searching process, we employ a gradient-based stochastic sampling procedure to obtain a set of candidate unnatural strings; evaluate their probability of being translated back to the corresponding natural versions across multiple models; and select the unnatural candidate that yields

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)　分页文本　原引保留

> Table 2. Performance comparison for different contexts across different models on SynContextQA and SimGSM8K datasets. All answers were generated under zero-shot setting without sampling. “Direct” refers to models used for unnatural languages searching, while “Transfer” indicates the implementation of searched unnatural languages.

### J8　解码采样与随机波动　·　1

单双轮均标零样本无采样。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)　分页文本　原引保留

> Table 2. Performance comparison for different contexts across different models on SynContextQA and SimGSM8K datasets. All answers were generated under zero-shot setting without sampling. “Direct” refers to models used for unnatural languages searching, while “Transfer” indicates the implementation of searched unnatural languages.

### J10　分词效应　·　1

搜索按词元约束再解码跨模型统一；实际分词长度会变。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=3)　分页文本　本轮定位

> In practice, tokenized sequences of x have varying lengths across optimization iterations due to different models employing distinct tokenizers, with no direct one-to-one mapping between tokens and words.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=3)　分页文本　本轮定位

> These candidates are then decoded back to strings {x̃(1) , x̃(2) , · · · , x̃(B) } by model M for subsequent cross-model unification optimization.

### J11　测试集污染与数据泄漏　·　1

针对预训练知识可代答新造实体和事实，仅限虚构题，无GSM去重证据。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)　分页文本　本轮定位

> using existing commonsense QA datasets presents a challenge, as LLMs may answer questions based on their pre-trained knowledge rather than the provided context. To address this, we leverage GPT-3.5 (Achiam et al., 2023) to generate knowledge about non-existing entities and their corresponding questions, named as SynContextQA, thereby ensuring the model must derive answers from the given context rather than rely on pre-existing information.

### J13　指令遵循　·　1

明确以指令遵循为评测目标，裁判胜率与MixEval为代理，未分项计约束。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=5)　分页文本　本轮定位

> Therefore, for fairness, we compare the instruction following ability of models finetuned on the unnatural LIMA and the instructionshortened LIMA.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=6)　分页文本　本轮定位

> Both results strongly demonstrate our claim that unnatural languages contains generalizable patterns that could be help LLMs gain instruction-following ability via instruction finetuning.

### J14　结构化输出与格式约束　·　1

示例规范答题格式，生成材料要求语境、问题和答案三槽。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=12)　分页文本　本轮定位

> The case contains three parts: (1) context that provides specific information, where the length should be no longer than 40 characters; (2) a question that asked about that information; (3) the corresponding answer.

### J19　评估可复现性与版本依赖　·　1

明确搜索用Mistral v0.1和Vicuna v1.5。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=4)　分页文本　原引保留

> Furthermore, to balance efficiency in the unnatural languages searching algorithm with generalizability, we employ Mistral-7B-Instruct-v0.1 and Vicuna7B-v1.5, two renowned open-source models from distinct series, as the model set M in Algorithm 1.

### J20　多轮对话中的一致性变化　·　1

首轮给语境并确认，次轮检记忆利用，只有终轮准确率。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_161.pdf#page=13)　分页文本　原引保留

> To verify the model’s understanding of unnatural context and given that these are chat-based models, we implement a dialogue format for context-based question-answering. Specifically, each QA session consists of two turn. In the first turn, we provide the context in unnatural language to the model, which responds with “OK, got it.” In the second turn, we pose the question related to the previously provided context and evaluate the model’s response accuracy through keyword exact matching. Detailed results are shown in Table A9. The results serves as a complimentary results of Table 2 and it further

