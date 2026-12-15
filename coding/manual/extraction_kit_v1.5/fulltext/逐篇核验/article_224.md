# 224　BooookScore: A systematic exploration of book-length summarization in the era of LLMs

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_224.txt)　·　[历史编码 MD](../../../../../coding/results/article_224_coding.md)

**35 个物理页，38 项有证据，27 项证据不足。** 本轮新增 5 项，撤回 1 项。

## 操作与证据边界

- 人评配对打乱且隐去方法，新一轮换未标过的书并混合人工和机器来源。以摘要为单位重抽，只核验一种配置的稳定性。部分同意也计精确，不代表验证过召回。
- 摘要更新显式回传上次状态，Claude大分块改变策略差，Llama未能迭代。报告统一分词器算长度，未分析词元切分造成的偏差。

**与旧记录对照**　旧MD把人评与模型评分分开不够。长度只在一种配置画图，不是长度调整后的偏好。使用人工人机对照不能直接说明裁判有无自偏。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=16) | 分块策略与体量。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=6) | 无错误句比例。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7) | 除未能按要求输出的LLaMA2外，各模型使用相同提示，保留例外。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7) | 减少记忆和提示差异。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8) | 分块效应依策略。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8) | 推测更新次数未隔离。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=6) | 句级聚合。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7) | 分块与模型档。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8) | 明细和粗评。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8) | 同摘要人评与机器计分。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8) | 分别比较开源模型与闭源模型的摘要表现，训练差异同时存在。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8) | 相同书两策略。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8) | 模型间与模型内策略，Llama缺一格。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7) | 模型和策略有交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7) | 平均不同书，未跨策略求模型均效。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8) | Claude两策略的分块增益不同。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=4) | 体裁平衡无区组派组。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8) | 非方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=4) | 出版时间筛选未作组间暴露。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8) | 偏好乱序。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=4) | 大致平衡体裁，未称两种次序等额。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7) | 提示固定有例外。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8) | 同书复用未匹配不同书。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=17) | 长度图未作协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=19) | 藏策略及标注来源。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=13) | 状态更新未按步骤检变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=19) | 复核分配避开自己标过的书。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=19) | 未改变背景范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8) | 偏好顺序随机。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=19) | 三档同意未测默认同意。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=19) | 无中点聚集分析。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=19)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=32) | 隐来源与去阶段痕迹未检假设或期望答案线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=19)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=32) | 复核统一要求及删除痕迹。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=18) | 差异小未证明端点堆积。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8) | 同模型生成评价未检同源预测结果偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=17) | 重抽标准差。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=19) | 查污染及隔离二次报酬。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=18) | 人评精度验证，分类有歧异。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=15) | 多模型和另一数据。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=6) | 句到摘要到系统。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=17) | 无层级随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=17) | 重抽摘要。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8) | 经费限制非功效。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=15) | 说明截尾清理与例外。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=9) | 无注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8) | 人类洗牌，机器逐句。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=17) | 检查自动裁判分与长度，仅相关诊断未隔离内容。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=33) | 无用户观点。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8) | 裁判池只是建议。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=6) | 两份摘要含有无错误句。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=31) | 简化与换模型绑定，未作等义敏感性检验。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8) | 分块、前中信息丢失。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7) | 温度和p。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8) | 重复三元及截尾。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **0** | 撤回 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7) | 报tiktoken计长不等于检验切分影响。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=4) | 续写确认风险后换新书。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=18) | 分辨力低非前沿近满。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8) | 压缩指令失败。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=6) | 有无困惑格式。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=15) | 提示痕迹清理无拒答测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8) | 人类评价文本未建行为模拟。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7) | 不拟合规模趋势。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8) | 人类偏好与分不一，无优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=15) | 检查点与调用月份。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=13) | 逐步更新回传摘要状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=1)　100本新书、1193标注，比较层级与增量。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=2)　污染、错误分类和评价代价。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=3)　分块不重叠、句界截断、迭代状态。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=4)　旧基准能续写，选新书平衡体裁；四人换书复核。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=5)　八错含重复，人工精确率与自动接近。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=6)　两份42句示范，按有错句去重、人机单位统一。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7)　表2五模型不同设置，Claude和Llama例外。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8)　88K对增量更好，偏好与结构分离，脚注随机和盲法。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=9)　整篇判错精度较差，无召回验证，不加严重度权重。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=10)　致谢试测，参考含书籍记忆。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=11)　文献含Lost in the Middle和自动裁判。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=12)　文献尾含人类反馈摘要。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=13)　超限压缩或重生成，清理残留。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=14)　表3书目跨2022年初到2023年6月，不能保证同一12个月。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=15)　表4偏好，快照，Llama截断和单独清洗，SQuALITY验证。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=16)　短篇基线与增量ROUGE，长度图。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=17)　金星故事三摘要；长度无明显相关，100份重抽1000次。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=18)　逐类错分差异，BLANC和SUPERT区分不足。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=19)　来源盲、换书、延迟告知报酬，部分同意算入；总价与第5页差5美分。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=20)　表8分摘要与评价开销。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=21)　GPT4 4096两流程，同一家族跨代故事。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=22)　GPT4 2048两流程，Hari关系出入。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=23)　3.5层级反复房屋与梯子桥段。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=24)　Claude 2048增量聚焦后期，早期人物关系异。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=25)　Claude 88K层级跨1972和1992，增量集中1972。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=26)　Mixtral增量混入写作项目等信息。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=27)　Llama层级大段重复铁路工与乘船故事。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=28)　增量首段和后续提示。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=29)　压缩与层级基底模板。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=30)　有无前文的合并。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=31)　Llama简化提示。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=32)　去阶段痕迹，自动裁判示例有省略。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=33)　困惑判据、无错示范。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=34)　遗漏与多标签示范。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=35)　问题与类型均可填无困惑。

## 已采纳的英文证据

### A1　自变量　·　1

分块策略与体量。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=16)　分页文本　原引保留

> at ICLR 2024 Table 5: ROUGE-L of summaries generated by GPT-4 on the SQuALITY validation set under two settings: baseline and incremental updating.

### A2　因变量　·　1

无错误句比例。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=6)　分页文本　原引保留

> Specification: Assume we have a summary S consisting of sentences s1 , s2 , . . . , sn .9 We develop a few-shot error-identification prompt E that instructs the LLM to identify any instances of one of the eight specified error types in a given sentence si of the summary. Concretely, we iterate over each sentence si in the summary, feeding the prompt E, full summary S, and target sentence si at each step. There are two acceptable outputs at each step: either (1) no error is found and the LLM outputs No confusion, or (2) an error(s) is identified and the LLM is asked to generate a corresponding question and associated error type. We include two full summaries with 42 sentencelevel annotations in the prompt as demonstrations.10 The B OOOOK S CORE of a single summary S (Figure 2) is then computed as: B OOOOK S CORE(S) = 1 X [LLM(E, S, si ) == No confusion] n

### A3　控制变量　·　1

除未能按要求输出的LLaMA2外，各模型使用相同提示，保留例外。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7)　分页文本　原引保留

> 0.5,14 and p = 1 for ancestral sampling.15 To avoid confounds, we use identical prompts for all models except LLaMA2-7B-Inst, which only functions with a simpler prompt.

### A4　混淆变量　·　1

减少记忆和提示差异。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7)　分页文本　原引保留

> summary length Gn to 900, decoding temperature to 0.5,14 and p = 1 for ancestral sampling.15 To avoid confounds, we use identical prompts for all models except LLaMA2-7B-Inst, which only functions with a simpler prompt.

### A5　调节变量　·　1

分块效应依策略。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8)　分页文本　本轮定位

> In contrast, using Claude 2 for incremental summarization with a chunk size of 2048 results in a B OOOOK S CORE of 78.6, so clearly the model benefits from fewer updating and compression steps. We do not observe similar behavior with hierarchical summaries

### A7　操作性定义　·　1

句级聚合。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=6)　分页文本　原引保留

> Specification: Assume we have a summary S consisting of sentences s1 , s2 , . . . , sn .9 We develop a few-shot error-identification prompt E that instructs the LLM to identify any instances of one of the eight specified error types in a given sentence si of the summary. Concretely, we iterate over each sentence si in the summary, feeding the prompt E, full summary S, and target sentence si at each step. There are two acceptable outputs at each step: either (1) no error is found and the LLM outputs No confusion, or (2) an error(s) is identified and the LLM is asked to generate a corresponding question and associated error type. We include two full summaries with 42 sentencelevel annotations in the prompt as demonstrations.10 The B OOOOK S CORE of a single summary S (Figure 2) is then computed as: B OOOOK S CORE(S) = 1 X [LLM(E, S, si ) == No confusion] n

### A8　水平数与类型　·　1

分块与模型档。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7)　分页文本　原引保留

> Experimental setup: Table 2 contains results for five instruction-tuned LLMs: GPT-4, GPT-3.5Turbo, Claude 2, Mixtral-8x7B, and LLaMA2-7B-Instruct.13 Unless otherwise specified, we set the chunk size to 2048, maximum summary length Gn to 900, decoding temperature to 0.5,14 and p = 1 for ancestral sampling.15 To avoid confounds, we use identical prompts for all models except

### A9　单一操作化的风险　·　1

明细和粗评。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8)　分页文本　原引保留

> High coherence does not necessarily correlate with human preferences. How well do coherence measurements from B OOOOK S CORE correlate with coarse-grained human preferences? We conduct another human evaluation study with the same four annotators in which we solicit preference judgments on pairs of GPT-4 generated incremental and hierarchical summaries.16 As shown in Table 4, incremental summaries are almost always preferred over hierarchical summaries in terms of level of detail (83% vs. 11%). However, hierarchical summaries are preferred for better structure (59% vs. 35%), logical consistency (53% vs 38%), and overall (54% vs. 44%). When forming their overall preference, some annotators preferred the higher level of detail of incremental summaries at the expense of coherence; thus, both strategies can be viable depending on the needs of the user. Qualitative analysis: Appendix L contains summaries generated from Janika Oz’s A History of Burning, which tells a multi-generational story about an Indian family living in Uganda. We observe

### A10　单一方法的风险　·　1

同摘要人评与机器计分。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8)　分页文本　原引保留

> How well do coherence measurements from B OOOOK S CORE correlate with coarse-grained human preferences? We conduct another human evaluation study with the same four annotators in which we solicit preference judgments on pairs of GPT-4

### B1　不同实验单位间的条件比较　·　1

分别比较开源模型与闭源模型的摘要表现，训练差异同时存在。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7)　分页文本　本轮定位

> Table 2 contains results for five instruction-tuned LLMs: GPT-4, GPT-3.5Turbo, Claude 2, Mixtral-8x7B, and LLaMA2-7B-Instruct.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8)　分页文本　本轮定位

> Mixtral-8x7B, another open-source LLM, outperforms LLaMA-2-7B-Instruct by a substantial margin, though it still trails behind most of the closed-source models.

### B2　同一实验单位的配对与重复测量　·　1

相同书两策略。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8)　分页文本　本轮定位

> with performances closely matching that of GPT-3.5-Turbo on both summarization approaches, Mixtral-8x7B signals the narrowing gap between open-source and closed-source models.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8)　分页文本　本轮定位

> we solicit preference judgments on pairs of GPT-4 generated incremental and hierarchical summaries.

### B3　混合设计　·　1

模型间与模型内策略，Llama缺一格。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7)　分页文本　本轮定位

> Table 2 contains results for five instruction-tuned LLMs: GPT-4, GPT-3.5Turbo, Claude 2, Mixtral-8x7B, and LLaMA2-7B-Instruct.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8)　分页文本　本轮定位

> with performances closely matching that of GPT-3.5-Turbo on both summarization approaches, Mixtral-8x7B signals the narrowing gap between open-source and closed-source models.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8)　分页文本　本轮定位

> Mixtral-8x7B, another open-source LLM, outperforms LLaMA-2-7B-Instruct by a substantial margin, though it still trails behind most of the closed-source models.

### B4　因子设计　·　1

模型和策略有交叉。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=4)　分页文本　原引保留

> four annotators with extensive English proofreading experience on Upwork6 , each of whom annotated 25 disjoint summaries. Each summary takes roughly 30 minutes to fully annotate with spans and questions, and we paid $15 USD per summary for a total of $3K to evaluate both prompting strategies. To generate the summaries, we set the base LLM to GPT-4 with a chunk size of 4096 and a maximum summary length Gn = 1200; other hyperparameters are detailed in Section 5. In total, the annotators mark 840 (incremental updating) and 353 (hierarchical merging) coherence errors for GPT-4-generated summaries; see Table 1 (right) for the split across error types.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7)　分页文本　原引保留

> Experimental setup: Table 2 contains results for five instruction-tuned LLMs: GPT-4, GPT-3.5Turbo, Claude 2, Mixtral-8x7B, and LLaMA2-7B-Instruct.13 Unless otherwise specified, we set the chunk size to 2048, maximum summary length Gn to 900, decoding temperature to 0.5,14 and p = 1 for ancestral sampling.15 To avoid confounds, we use identical prompts for all models except LLaMA2-7B-Inst, which only functions with a simpler prompt. LLM API costs for our experiments were $10K USD (Table 8); more experimental details are in Appendix D. Incremental summaries are almost always less coherent than their hierarchical counterparts. Hierarchical summaries generally have higher B OOOOK S CORE than incremental summaries, likely because the incremental updating task requires the base LLMs to follow more complex instructions 13 GPT-4 configurations in this table are not comparable to the ones we analyzed in Section 3 since we had to reduce chunk size and summary length due to LLaMA2-7B-Inst and GPT-3.5-Turbo’s smaller context size.

### B6　交互作用　·　1

Claude两策略的分块增益不同。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8)　分页文本　本轮定位

> In contrast, using Claude 2 for incremental summarization with a chunk size of 2048 results in a B OOOOK S CORE of 78.6, so clearly the model benefits from fewer updating and compression steps. We do not observe similar behavior with hierarchical summaries

### C1　随机化　·　1

偏好乱序。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8)　分页文本　原引保留

> To prevent bias, we shuffle the ordering of incremental and hierarchical summaries for each summary pair, and conceal the summarization method of each summary.

### C2　平衡　·　1

大致平衡体裁，未称两种次序等额。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=4)　分页文本　本轮定位

> We roughly balance our dataset across the following genres: fiction, non-fiction, sci-fi, fantasy, historical, contemporary, and memoir.

### C3　恒定　·　1

提示固定有例外。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7)　分页文本　原引保留

> 0.5,14 and p = 1 for ancestral sampling.15 To avoid confounds, we use identical prompts for all models except LLaMA2-7B-Inst, which only functions with a simpler prompt.

### C6　盲法　·　1

藏策略及标注来源。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=19)　分页文本　本轮定位

> We mix human and GPT-4 annotations in the data we present to the annotators, concealing the origin of these annotations to prevent any potential bias.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8)　分页文本　本轮定位

> To prevent bias, we shuffle the ordering of incremental and hierarchical summaries for each summary pair, and conceal the summarization method of each summary.

### D3　延滞与迁移效应　·　1

复核分配避开自己标过的书。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=19)　分页文本　本轮定位

> Each annotator was responsible for the human and GPT-4 annotations of 25 books (different from the 25 books which they annotated summaries for).

### E1　位置与顺序偏差　·　1

偏好顺序随机。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8)　分页文本　原引保留

> Each annotator compared 25 disjoint pairs of summaries, and we paid $15 per task for a total of $1.5K. To prevent bias, we shuffle the ordering of incremental and hierarchical summaries for each summary pair, and conceal the summarization method of each summary.

### E5　提示编制与评分线索的影响　·　1

复核统一要求及删除痕迹。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=19)　分页文本　本轮定位

> We provide the following standards for determining agreement:

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=32)　分页文本　本轮定位

> Your task is to edit the book summary by removing any phrases that indicate it was developed progressively.

### F1　统计结论效度　·　1

重抽标准差。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=17)　分页文本　原引保留

> The standard deviation of these samples is 0.015, which suggests that B OOOOK S CORE is consistent and reliable across multiple random samples.

### F2　内部效度　·　1

查污染及隔离二次报酬。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=19)　分页文本　本轮定位

> monetary reward for the second task could not have biased annotators to produce as many annotations as possible for the first task.

### F3　构念效度　·　1

人评精度验证，分类有歧异。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=5)　分页文本　原引保留

> Since human evaluation of summary coherence is not scalable due to the high financial and time cost, we develop an automatic metric — B OOOOK S CORE— that prompts an LLM to identify instances of the eight error types we identified in Section 3. We validate B OOOOK S CORE via a human evaluation of its precision (following the annotation task discussed in the previous section) and show that its precision matches that of human annotators (78.2% vs. 79.7%). We then use B OOOOK S CORE to

### F4　外部效度　·　1

多模型和另一数据。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7)　分页文本　原引保留

> Experimental setup: Table 2 contains results for five instruction-tuned LLMs: GPT-4, GPT-3.5Turbo, Claude 2, Mixtral-8x7B, and LLaMA2-7B-Instruct.13 Unless otherwise specified, we set the chunk size to 2048, maximum summary length

### G1　分析单位　·　1

句到摘要到系统。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=6)　分页文本　原引保留

> Specification: Assume we have a summary S consisting of sentences s1 , s2 , . . . , sn .9 We develop a few-shot error-identification prompt E that instructs the LLM to identify any instances of one of the eight specified error types in a given sentence si of the summary. Concretely, we iterate over each sentence si in the summary, feeding the prompt E, full summary S, and target sentence si at each step. There are two acceptable outputs at each step: either (1) no error is found and the LLM outputs No confusion, or (2) an error(s) is identified and the LLM is asked to generate a corresponding question and associated error type. We include two full summaries with 42 sentencelevel annotations in the prompt as demonstrations.10 The B OOOOK S CORE of a single summary S (Figure 2) is then computed as: B OOOOK S CORE(S) = 1 X [LLM(E, S, si ) == No confusion] n

### G3　材料作为随机效应　·　1

重抽摘要。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=17)　分页文本　原引保留

> To check the stability of the B OOOOK S CORE metric, we ran a bootstrapping experiment. Given the B OOOOK S CORE of 100 summaries generated by GPT-4 using incremental updating with a chunk size of 2048, we randomly sample 1000 times with replacement using a sample size of 100, then compute the mean of these 1000 samples. The standard deviation of these samples is 0.015, which suggests that B OOOOK S CORE is consistent and reliable across multiple random samples.

### G5　研究者自由度　·　1

说明截尾清理与例外。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=15)　分页文本　原引保留

> We apply simple post-processing by prompting GPT-4 to remove information coming from non-narrative sections of the book.

### J2　冗长偏差　·　1

检查自动裁判分与长度，仅相关诊断未隔离内容。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=17)　分页文本　本轮定位

> The plot indicates that there is no discernible correlation between length and B OOOOK S CORE.

### J5　少样本示例选择与排列　·　1

两份摘要含有无错误句。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=6)　分页文本　原引保留

> Specification: Assume we have a summary S consisting of sentences s1 , s2 , . . . , sn .9 We develop a few-shot error-identification prompt E that instructs the LLM to identify any instances of one of the eight specified error types in a given sentence si of the summary. Concretely, we iterate over each sentence si in the summary, feeding the prompt E, full summary S, and target sentence si at each step. There are two acceptable outputs at each step: either (1) no error is found and the LLM outputs No confusion, or (2) an error(s) is identified and the LLM is asked to generate a corresponding question and associated error type. We include two full summaries with 42 sentencelevel annotations in the prompt as demonstrations.10 The B OOOOK S CORE of a single summary S (Figure 2) is then computed as: B OOOOK S CORE(S) = 1 X [LLM(E, S, si ) == No confusion] n

### J7　长上下文信息位置效应　·　1

分块、前中信息丢失。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8)　分页文本　本轮定位

> In contrast, using Claude 2 for incremental summarization with a chunk size of 2048 results in a B OOOOK S CORE of 78.6, so clearly the model benefits from fewer updating and compression steps. We do not observe similar behavior with hierarchical summaries

### J8　解码采样与随机波动　·　1

温度和p。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7)　分页文本　原引保留

> specified, we set the chunk size to 2048, maximum summary length Gn to 900, decoding temperature to 0.5,14 and p = 1 for ancestral sampling.15 To avoid confounds, we use identical prompts for all models except LLaMA2-7B-Inst, which only functions with a simpler prompt.

### J9　生成重复与文本退化　·　1

重复三元及截尾。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8)　分页文本　原引保留

> B OOOOK S CORE of any model. Its summaries also contain significant repetition (% of repeated trigrams), which is a critical coherence error. Furthermore, we could not get the LLaMA-2-7B-Instruct checkpoint to perform incremental updating at all, as it just copied text from the chunks until it reached the summary length limit, at which point it failed to follow the compression instruction.

### J11　测试集污染与数据泄漏　·　1

续写确认风险后换新书。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=4)　分页文本　原引保留

> To reduce the confounding impact of summary memorization, we manually collect 100 books3 published within the past year to form our dataset (see Table 3 for a full list).

### J13　指令遵循　·　1

压缩指令失败。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=8)　分页文本　原引保留

> B OOOOK S CORE of any model. Its summaries also contain significant repetition (% of repeated trigrams), which is a critical coherence error. Furthermore, we could not get the LLaMA-2-7B-Instruct checkpoint to perform incremental updating at all, as it just copied text from the chunks until it reached the summary length limit, at which point it failed to follow the compression instruction.

### J14　结构化输出与格式约束　·　1

有无困惑格式。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=6)　分页文本　原引保留

> a few-shot error-identification prompt E that instructs the LLM to identify any instances of one of the eight specified error types in a given sentence si of the summary. Concretely, we iterate over each sentence si in the summary, feeding the prompt E, full summary S, and target sentence si at each step. There are two acceptable outputs at each step: either (1) no error is found and the LLM outputs No confusion, or (2) an error(s) is identified and the LLM is asked to generate a

### J19　评估可复现性与版本依赖　·　1

检查点与调用月份。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=15)　分页文本　原引保留

> For Mixtral, we used the mistralai/Mixtral-8x7B-Instruct-v0.1 checkpoint hosted by the Together API.

### J20　多轮对话中的一致性变化　·　1

逐步更新回传摘要状态。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=13)　分页文本　原引保留

> Incremental updating works as follows: 1. Feed the summarization prompt into the LLM along with the first chunk c1 to obtain a summary of the first chunk, which initializes the global summary g1 2. Now, provide the LLM with the updating prompt, the next chunk c2 , and the current global summary g1 . The model is prompted to updating the global summary to g2 with information from the current chunk. 3. Iterate through the remaining chunks. If gi exceeds the maximum summary length Gn , call the compression prompt to compress gi to fit within the length limit.18 See Appendix A.2.1 for more details on compression. A.2.1 C OMPRESSION The compression step is required for incremental updating. Through our experimentation, we have observed that as the model processes a book through incremental updating, it consistently adds more information to the running summary instead of removing things. Even with an updating prompt, the summary often surpasses the target length as removing content from it is not in the model’s natural inclination. Thus, a separate prompt is needed for the model to condense the summary. However, in hierarchical summarization, condensing is not required. The merging step is less likely to run over the summary limit since it does not have to work with a pre-existing running summary. If the summaries generated during hierarchical merging go over the summary limit, simply asking the model to regenerate up to a fixed number of times would suffice.


## 未采纳的线索及排除依据

### J10　分词效应　·　0

报tiktoken计长不等于检验切分影响。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_224.pdf#page=7)　分页文本　本轮定位

> We additionally report the average summary length in tokens based on tiktoken

