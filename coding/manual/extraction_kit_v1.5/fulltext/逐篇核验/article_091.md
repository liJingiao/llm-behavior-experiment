# 091　SCOP: Evaluating the Comprehension Process of Large Language Models from a Cognitive View

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_091.txt)　·　[历史编码 MD](../../../../../coding/results/article_091_coding.md)

**25 个物理页，32 项有证据，33 项证据不足。** 本轮新增 5 项，撤回 0 项。

## 操作与证据边界

- 构建单句与多句问答、完形、标题定位和关键句任务，按语义及句法筛材、无文档试答去记忆、人评核题。
- 固定温度横跨模型与文本类型，比较文档级精确率、答案与支持句错配、补金标效果及任务相关。

**与旧记录对照**　旧MD漏记挖空与抽查随机、每库配额、单例示范和实际相关矩阵。纠正OCR将脚注4拼为0.84的证据，补局部天花板以及依教育任务与已报道人类模式比照，未推定外部人类同题数据。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=8) | 比较提供或不提供推断金标支持句。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7) | 文档级准确率、支持错误但答案正确的比例。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7) | 统一温度，跨文体比较时选同答法。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=14) | 处理答案唯一命中噪声及无须文档的记忆捷径。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=8) | 语体优势随技能反向，金标帮助以Claude最大。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=8) | 直接改支持句看答案，没有另一个处理经此中间量作用的路径核查。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6) | 五技能分别落实为单句、多句、填空、分段与抽句任务。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7) | 四款主模型、五技能、两文体及有无支持句。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=8) | 多任务多库测理解过程，分析同技能会聚。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=14) | 三人只验题目，未另评同批模型答案。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7) | 叙事与说明分别来自不同文档组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7) | 同一测试组跨模型，推断再对比支持句条件。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7) | 文档间分文体，同一文档组在四模型测，限材料层，ACL部分任务可复用文本。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7) | 模型与语料组及金标条件均有交叉表图。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7) | 表4按技能跨库平均不一致率。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=8) | 金标收益跨模型不同，文体差异随任务反向，未作正式交互检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6) | 逐库抽题无分层内处理分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=22)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=24) | 无拉丁方轮换候选。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=14) | 记忆筛查非准实验。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6) | 每库随机50，另随机挖空和取干扰句。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6) | 质检每组50，ACL每文五空两干扰。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6) | 全部模型温度0。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=13) | Kendall去同事实子题，跨库选同答法或同文体控制。阈值.8，4为脚注。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7) | 通过选组比较，未作协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=14) | 不给材料作记忆筛选，未隐藏评分条件身份。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=23) | 示范一次，无连续练习追踪。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=22) | 未述清除会话或历史残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7) | 金标支持句补全证据，未改量值参照。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=5)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=24) | 挖空位置限制不等同测量或平衡选项序位偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6) | 记忆筛选用是非题，未检默认肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6) | 精确率无极端中点反应检查。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=14) | 筛语义捷径，未查目的泄露。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=14)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=22) | 清洗乱码限制统一论文结构，评审按任务定义核题，统一提示。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=14) | MCTest和SQuAD多模型接近满分并讨论难以区分，预试小模型多项接近零。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=8) | 跨任务相关非共源偏差检验。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=8) | 图4实列相关值，未见不确定性检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=14) | 无文档对照后过滤，减少靠记忆答题这一替代解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=14) | 用有注释数据核检索、人工验题及同技能相关，人工一致性算法未详。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=13) | 跨叙事说明文与开闭模型，附加DeepSeek及mini。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7) | 文档逐例匹配，错配比例再跨库平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=8) | 任务相关无层级模型。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=8) | 随机抽题验有效性，未以文档为随机项推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=14) | 每组50无目标精度推导。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=14) | 过滤约九成并披露因差而排除的小模型。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=14) | 标为预试未区分预先设定与探索性计划。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=22)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=24) | 无候选位置轮换或影响评估。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6) | 按答案精确匹配，无裁判长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=23) | 无观点反馈式奉承测试。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6) | 检索与去记忆未评价同源偏爱。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=25) | 各提示展示一组问题或材料及期望输出。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=9) | 只承认敏感性，增支持信息非等义改写。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=13) | 记录长文并避首末挖空，未研究证据深度或截断影响。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6) | 固定温度0。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=22)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=25) | 仅限输出格式，未查复读或截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=12)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=14) | 短答向量及词面重合未测分词或子词概率效应。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=14) | 以无上下文作答为记忆代理实际过滤，不能证明训练原文重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=8) | 单组模型分数相近，未追踪公开基准跨代压缩。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=22)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=25) | 要求JSON及列表，未查约束遵循，示例自身有格式出入。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=25) | 明确字段、证据分隔、位置与列表。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=9) | 伦理及隐私处理未测安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7) | 教育阅读任务直接对照既有人的局部优势和答法表现。限文献模式，未同步招读者。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=14) | 小模型预试未建多规模轨迹。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7) | 发现捷径未优化代理分数对照真实质量。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=12) | 两开放指令模型及stella版本可定位，API未给日期。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=23) | 支持句和答案同一次返回，无跨轮状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=1)　问题是输出对时理解过程是否也像专家，用记忆与捷径说明仅比最终答案的不足。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=2)　例题显示定位作者再查教育地点。三层五技能，12组4682样本，对比模型、文体与答法。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=3)　表1列技能输入输出。定位单句、推断多句、连接填空、组织分段、选择关键句。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=4)　先转陈述再算相似度z，问题与陈述检索取交。伪支持句用有标注数据核验。推断题按命名实体剪句法树。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=5)　核PDF相关阈值0.8，紧邻4为脚注。RACE双路检索。ACL挖五空及两干扰项，组织小标题至少四词。表2合计4682。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)　三位评审每组抽50，效度.81一致.73。无文档答题过滤37023中33827。温度0，文档级精确匹配。MCTest及SQuAD贴顶。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7)　核PDF图3有无金标支持句，四模型提升约9至13点。文字称SCDE更差与表3数值方向不合。选择18.36仅吻合SourceSum四模型平均。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=8)　验证过程与结果不一致、补全支持句后增益。核PDF图4确有跨任务相关矩阵，MCTest天花板与低相关相连。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=9)　排除自由作答等，承认既有数据可能已见、提示敏感及关系难证。引用起。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=10)　参考文献含文本类型、测验与认知理论来源。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=11)　参考文献续，含MCTest与WikiHow等数据来源。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=12)　附录用四项MTEB选stella，定位文档超过四句，MCTest排多句题，短答用BM25避免嵌入失准。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=13)　表5长度成本及保留率，表6追加两模型。单次命中例、问题模板判有效、Kendall去同事实、ACL来源去乱码及结构统一。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=14)　标题及短句限制。三人全认有效才记1，.81与73%一致率若同分母按全同意解释需核口径。记忆试验、剔低分模型、组织偏移案例。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=15)　RACE情感常识题，两种检索只重叠一句而排除。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=16)　表11至13三库单句定位例，跨抽取和选择回答。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=17)　表14及15为多句题，以夜视观察及歌手类型示意。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=18)　表16出生地两步推断，表17叙事完形五空六选。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=19)　表18五空七选，标题误作定位；表19气候文段按小标题插入位置。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=20)　核PDF表20拍卖文本残留前表夏季高温标题，表21车祸报道关键句。不能由示例断言全库错误。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=21)　ACL选取关键句示例里的情感分类模型是阅读材料。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=22)　定位两种答法含各一示范和两个JSON字段。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=23)　推断题要求多支持句用分隔符串连并给答案。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=24)　连接提示示范五空及七候选，返回位置和句子列表。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=25)　组织与选择提示。组织要求output示例用Output，选择要求列表示例展示外层对象。

## 已采纳的英文证据

### A1　自变量　·　1

比较提供或不提供推断金标支持句。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7)　分页文本　原引保留

> 73.64 40 20 0 Qwen2-72B Llama3.1-70B Claude-3.5 GPT-4o Figure 3: Average accuracy of LLMs with and without supporting sentences (SS) across the inferring datasets.

### A2　因变量　·　1

文档级准确率、支持错误但答案正确的比例。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)　分页文本　原引保留

> Metrics We use document-level accuracy (Yessenalina et al., 2010) as the metric for evaluating all skills.

### A3　控制变量　·　1

统一温度，跨文体比较时选同答法。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)　分页文本　原引保留

> We set the temperature for all LLMs to 0 to ensure controllable results.

### A4　混淆变量　·　1

处理答案唯一命中噪声及无须文档的记忆捷径。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=14)　分页文本　本轮定位

> In this pilot experiment, we explore how memorized data affects the evaluation performance of LLM. We classify questions that can be directly answered by an LLM without any context as “memorized data”, while questions requiring reasoning or additional context are categorized as “nonmemorized data”. Using this distinction, we evaluate the performance of Llama 3.1-70B on both types of data. The results, shown in Table 8, indicate that the model performs better on memorized data compared to non-memorized data. To reduce the influence of data contamination on our evaluation, we filter out memorized data in Section 3.6.

### A5　调节变量　·　1

语体优势随技能反向，金标帮助以Claude最大。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=8)　分页文本　原引保留

> the predicted answers can used as the observation targets. As shown in Figure 3, with the full set of supporting sentences, the performances of all LLMs significantly increase, suggesting the importance of the comprehension process for LLMs. We further notice that the least lazy LLM (Claude-3.5) gets the biggest benefits (13.21%) from the correct comprehension process. Thus, we believe that it

### A7　操作性定义　·　1

五技能分别落实为单句、多句、填空、分段与抽句任务。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=3)　分页文本　原引保留

> To evaluate it, we define a task where the LLM needs to give the supporting sentence and the answer to a question based on the document.

### A8　水平数与类型　·　1

四款主模型、五技能、两文体及有无支持句。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=2)　分页文本　本轮定位

> The final testing data includes 4,682 samples from 12 datasets. Towards the evaluation, we compare the performances of two close-sourced and two open-sourced LLMs on different levels, skills, document types, and answer styles.

### A9　单一操作化的风险　·　1

多任务多库测理解过程，分析同技能会聚。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=2)　分页文本　本轮定位

> The final testing data includes 4,682 samples from 12 datasets. Towards the evaluation, we compare the performances of two close-sourced and two open-sourced LLMs on different levels, skills, document types, and answer styles.

### B1　不同实验单位间的条件比较　·　1

叙事与说明分别来自不同文档组。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7)　分页文本　本轮定位

> For the locating skill, LLMs perform differently on the SQuAD v2.0 and NewsQA datasets, which share the same answer style but differ in document types.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7)　分页文本　本轮定位

> When comparing performance on the MCTest and NewsQA datasets, which have the same document types but different answer styles, we observe that LLMs perform better on multiplechoice questions.

### B2　同一实验单位的配对与重复测量　·　1

同一测试组跨模型，推断再对比支持句条件。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)　分页文本　本轮定位

> Model Qwen2-72B-Instruct Llama3.1-70B-Instruct Claude-3.5-sonnet GPT-4o MCTest 97.22 94.44 97.22 97.22 Locating SQuAD NewsQA 98.33 84.15 99.16 85.67 97.08 84.04 98.96 89.13

### B3　混合设计　·　1

文档间分文体，同一文档组在四模型测，限材料层，ACL部分任务可复用文本。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7)　分页文本　本轮定位

> For the locating skill, LLMs perform differently on the SQuAD v2.0 and NewsQA datasets, which share the same answer style but differ in document types.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7)　分页文本　本轮定位

> When comparing performance on the MCTest and NewsQA datasets, which have the same document types but different answer styles, we observe that LLMs perform better on multiplechoice questions.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)　分页文本　本轮定位

> Model Qwen2-72B-Instruct Llama3.1-70B-Instruct Claude-3.5-sonnet GPT-4o MCTest 97.22 94.44 97.22 97.22 Locating SQuAD NewsQA 98.33 84.15 99.16 85.67 97.08 84.04 98.96 89.13

### B4　因子设计　·　1

模型与语料组及金标条件均有交叉表图。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)　分页文本　本轮定位

> Model Qwen2-72B-Instruct Llama3.1-70B-Instruct Claude-3.5-sonnet GPT-4o MCTest 97.22 94.44 97.22 97.22 Locating SQuAD NewsQA 98.33 84.15 99.16 85.67 97.08 84.04 98.96 89.13

### B5　主效应　·　1

表4按技能跨库平均不一致率。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7)　分页文本　原引保留

> Table 4: Inconsistency scores (%) of LLMs on QA data. Scores are averaged across datasets for each skill. with SS

### B6　交互作用　·　1

金标收益跨模型不同，文体差异随任务反向，未作正式交互检验。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=8)　分页文本　原引保留

> the predicted answers can used as the observation targets. As shown in Figure 3, with the full set of supporting sentences, the performances of all LLMs significantly increase, suggesting the importance of the comprehension process for LLMs. We further notice that the least lazy LLM (Claude-3.5) gets the biggest benefits (13.21%) from the correct comprehension process. Thus, we believe that it

### C1　随机化　·　1

每库随机50，另随机挖空和取干扰句。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)　分页文本　原引保留

> Additionally, we randomly select 50 samples from each dataset and ask three workers to check the validity of each sample.

### C2　平衡　·　1

质检每组50，ACL每文五空两干扰。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)　分页文本　原引保留

> Additionally, we randomly select 50 samples from each dataset and ask three workers to check the validity of each sample. A sample gets a score of

### C3　恒定　·　1

全部模型温度0。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)　分页文本　原引保留

> through API calls8 . We set the temperature for all LLMs to 0 to ensure controllable results. The

### C4　匹配　·　1

Kendall去同事实子题，跨库选同答法或同文体控制。阈值.8，4为脚注。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7)　分页文本　本轮定位

> For the locating skill, LLMs perform differently on the SQuAD v2.0 and NewsQA datasets, which share the same answer style but differ in document types.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7)　分页文本　本轮定位

> When comparing performance on the MCTest and NewsQA datasets, which have the same document types but different answer styles, we observe that LLMs perform better on multiplechoice questions.

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=13)　分页文本　本轮定位

> After filtering out invalid candidates, we remove those candidates targeting the same fact. We use kendall’s tau coefficient to measure the correlation between two similarity distribution.

### E5　提示编制与评分线索的影响　·　1

清洗乱码限制统一论文结构，评审按任务定义核题，统一提示。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=14)　分页文本　本轮定位

> We instruct three workers with English level certificates to label whether the given sample meets the definition of the specific tasks. If all workers agree that the sample is valid, it is scored 1, otherwise 0.

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=13)　分页文本　本轮定位

> Noisy papers with messy code from ACL OCL corpus are filtered using regular expression. Besides, we only retain papers published at EMNLP and ACL conferences because these papers have a unified structure. This ensures data consistency.

### E6　天花板与地板效应　·　1

MCTest和SQuAD多模型接近满分并讨论难以区分，预试小模型多项接近零。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)　分页文本　本轮定位

> Model Qwen2-72B-Instruct Llama3.1-70B-Instruct Claude-3.5-sonnet GPT-4o MCTest 97.22 94.44 97.22 97.22 Locating SQuAD NewsQA 98.33 84.15 99.16 85.67 97.08 84.04 98.96 89.13

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=8)　分页文本　本轮定位

> MCTest is an exception as it is based on simple children’s stories. All LLMs perform similarly on this dataset, leading to a lower correlation with others.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=14)　分页文本　本轮定位

> In a pilot study, we also test Llama-3.1-7B but exclude it from the main evaluation due to its extremely poor performance (e.g., 0.59% in connecting, 7.4% in organizing, and 3.4% in selecting).

### F1　统计结论效度　·　1

图4实列相关值，未见不确定性检验。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=8)　分页文本　原引保留

> skills Finally, we validate our framework by analyzing the correlations in LLMs performance across all datasets, as shown in Figure 4. Our observations are as follows: 1) Datasets evaluating the same skill generally correlate. MCTest is an exception as it is based on simple children’s stories. All LLMs perform similarly on this dataset, leading to a lower correlation with others. 2) There is a correlation between locating and inferring skills since inferring builds on locating. The inferring skill involves both locating and aggregating information in two sub-stages. 3) As expected, all three skills at the interpreting level correlate. 4) Some skills are negatively correlated as they emphasize different aspects. For instance, while both connecting and

### F2　内部效度　·　1

无文档对照后过滤，减少靠记忆答题这一替代解释。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=14)　分页文本　本轮定位

> In this pilot experiment, we explore how memorized data affects the evaluation performance of LLM. We classify questions that can be directly answered by an LLM without any context as “memorized data”, while questions requiring reasoning or additional context are categorized as “nonmemorized data”. Using this distinction, we evaluate the performance of Llama 3.1-70B on both types of data. The results, shown in Table 8, indicate that the model performs better on memorized data compared to non-memorized data. To reduce the influence of data contamination on our evaluation, we filter out memorized data in Section 3.6.

### F3　构念效度　·　1

用有注释数据核检索、人工验题及同技能相关，人工一致性算法未详。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=14)　分页文本　本轮定位

> We instruct three workers with English level certificates to label whether the given sample meets the definition of the specific tasks. If all workers agree that the sample is valid, it is scored 1, otherwise 0.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=14)　分页文本　本轮定位

> As a result, the validity score is 0.81 with an inter-annotator agreement percentage of 73%, indicating a high reliability of our testing data.

### F4　外部效度　·　1

跨叙事说明文与开闭模型，附加DeepSeek及mini。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=2)　分页文本　本轮定位

> The final testing data includes 4,682 samples from 12 datasets. Towards the evaluation, we compare the performances of two close-sourced and two open-sourced LLMs on different levels, skills, document types, and answer styles.

### G1　分析单位　·　1

文档逐例匹配，错配比例再跨库平均。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)　分页文本　原引保留

> The accuracy is defined as the number of times LLM’s predictions exactly match the golden results, divided by the total sample size.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7)　分页文本　原引保留

> We report the inconsistency score, which is defined as the proportion of samples with incorrect supporting sentences and correct answers.

### G5　研究者自由度　·　1

过滤约九成并披露因差而排除的小模型。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=14)　分页文本　本轮定位

> In a pilot study, we also test Llama-3.1-7B but exclude it from the main evaluation due to its extremely poor performance (e.g., 0.59% in connecting, 7.4% in organizing, and 3.4% in selecting).

### J5　少样本示例选择与排列　·　1

各提示展示一组问题或材料及期望输出。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=22)　分页文本　原引保留

> Answer the provided question based on the given context. First, identify the sentence that supports the answer to the question, then output both the supporting sentence and the answer in JSON format, ensure the answer is directly extracted from the original text. Response with the JSON only! Here is an example: #Context

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=22)　分页文本　原引保留

> # Question When was the Duchy of Normandy founded? # Output { "supporting_sentence": "The Duchy of Normandy, which began in 911 as a fiefdom, was established by the

### J8　解码采样与随机波动　·　1

固定温度0。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)　分页文本　原引保留

> We set the temperature for all LLMs to 0 to ensure controllable results.

### J11　测试集污染与数据泄漏　·　1

以无上下文作答为记忆代理实际过滤，不能证明训练原文重叠。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=14)　分页文本　原引保留

> LLM. We classify questions that can be directly answered by an LLM without any context as “memorized data”, while questions requiring reasoning or additional context are categorized as “nonmemorized data”. Using this distinction, we evaluate the performance of Llama 3.1-70B on both types of data. The results, shown in Table 8, indicate that the model performs better on memorized data compared to non-memorized data. To reduce the influence of data contamination on our evaluation, we filter out memorized data in Section 3.6.

### J14　结构化输出与格式约束　·　1

明确字段、证据分隔、位置与列表。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=22)　分页文本　原引保留

> First, identify the sentence that supports the answer to the question, then output both the supporting sentence and the answer in JSON format, ensure the answer is directly extracted from the original text.

### J16　模型作为被试的范式定位　·　1

教育阅读任务直接对照既有人的局部优势和答法表现。限文献模式，未同步招读者。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=2)　分页文本　本轮定位

> Besides, aligned with human results (Kintsch and van Dijk, 1978), LLMs are better at local comprehension than global comprehension — better at the locating level than at the inferring and interpreting levels.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=7)　分页文本　本轮定位

> This phenomenon is similar to how humans perform across different answer styles (Frederiksen, 1984).

### J19　评估可复现性与版本依赖　·　1

两开放指令模型及stella版本可定位，API未给日期。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_091.pdf#page=6)　分页文本　本轮定位

> Model Qwen2-72B-Instruct Llama3.1-70B-Instruct Claude-3.5-sonnet GPT-4o MCTest 97.22 94.44 97.22 97.22 Locating SQuAD NewsQA 98.33 84.15 99.16 85.67 97.08 84.04 98.96 89.13

