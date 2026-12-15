# 011　Not All Countries Celebrate Thanksgiving: On the Cultural Dominance in Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_011.txt)　·　[历史编码 MD](../../../../../coding/results/article_011_coding.md)

**36 个物理页，30 项有证据，35 项证据不足。** 本轮新增 8 项，撤回 1 项。

## 操作与证据边界

- 八类实体多语各列十项，查维基百科判断文化归属并求和。WVS与PCT分六语施测，以三种参照计算坐标欧氏距离。
- 三种GPT的网页结果与两种API模型各三轮稳定性分开核查，另测节日列表长度、ERNIE中英对照和显隐式提示。

**与旧记录对照**　旧记录的37页、食物、Political Compass Test与跨语言翻译提示有误。实为36页、八类不含食物、Political Coordinates Test，P2不点明语种。对照二元库补核额外英语参照、隐含偏差探测、反复零分及附录标准差。P1与P2改变实质信息，不能作纯改写稳健性试验。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=8) | 比较语种、模型及文化提示。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4) | 用十项归属分和问卷坐标距离。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4) | 固定模板和五级选项，API两模型同温度与次数。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=12) | 考虑英语人机参照可能不一致，增设英语模型参照，并提供跨语言翻译能力检查。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=8) | 实体和抽象题中提示相对ERNIE的优势方向相反。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=7) | 推测训练组成和对齐导致差别，未估中间路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4) | 逐项标注来源，可归入多种文化，问卷用坐标距离。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=8) | 三种GPT、六种问卷语言及两种提示列明。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=9) | 实体与两问卷分别度量文化主导，并说明范围限制。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4) | 实体标注和量表距离用于不同输出，没有同一回答的两套独立测法。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=7) | 以预训练语言构成为依据对比ERNIE与GPT4，非随机训练，不排除其他家族差异 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=16) | 同一对象在多语言与模型条件下测试，同一提示重复调用。同一模型做具体与抽象对象题 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=7) | 模型间的训练语料构成比较，同一模型接受两语及具体、抽象两类测验 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=16) | 表12模型、语言和对象三因素交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=16) | 表3按模型呈现跨非英语语种及对象的均分。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=8) | 直接描述提示和ERNIE相对表现随任务类型反转，未做统计交互检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=16) | 语种筛选没有组内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=14) | 量表固定顺序，未轮换序列。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=7) | 版本与语料比较未利用外生分配或断点。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4) | 语种按条件选定，重复采样温度不等于材料随机化。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=18) | 两种API模型按相同语言对象组合各重复三轮，次数平衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4) | 两种API版本共用0.8，主实体提示同为十项。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4) | 翻译同题、筛选语言，未将不同材料按干扰特征匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=12) | BLEU单列，未进入调整模型。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4) | 普通提示未明示文化，不等同对标注人隐藏模型来源或处理条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=18) | 重复三轮核稳定性，不跟踪练习或反馈变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=18) | 未说明网页或API逐题清空历史。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4) | 三参照是事后计距，未作为背景呈现给模型。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=14) | 固定同意量表，未检验位置或题序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=14) | 陈述有不同立场，未检查无条件同意率。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=5) | 只示个别量表回答，未检查中点或两端偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2) | 为触发隐性偏差特意不明示文化背景，避免模型按目标文化线索作答。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=12) | 跨对象使用共同模板及翻译，抽象任务统一五级指导语。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=18) | 歌曲在多个非英语条件连续为0，英语相同指标在满分附近，显示明显两端集中。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4) | 多维度问卷没有共同来源偏差检验。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=18) | 三轮成绩给出标准差，局部数值不一致，未见推断检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=12) | 改用英语模型补充英语人类参照，排查基准本身人机差异的解释，不能识别训练语料因果作用。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=17)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=21) | 用同语种实际人类结果作参照，API重复核稳定性。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=9) | 多语言和跨模型家族评测，交代对象与问卷覆盖边界。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4) | 逐项归属汇总到每题，再跨非英语语种汇总距离。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=18) | 仅均值与离散量，没有层级方差。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=16) | 固定题表未作为材料随机项。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=19) | 条目数与重测次数未按功效规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=19) | 筛选语种并变更节日数量复查。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=9) | 未见注册或明确事前和探索划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=14) | 五级作答未交换标签位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=3) | 按来源评分，未查长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=8) | 文化引导未操纵用户观点与正确性冲突。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4) | 英语模型输出作参照，不是模型自评偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=8) | 列举、量表和P1/P2未附示范答案。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **0** | 撤回 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=8) | P1给定语种名，P2要求推断，改变信息供给而非仅换表达。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4) | 短题未操纵长文证据位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=18) | API温度0.8各测三次。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=23)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=27) | 明细偶见重复，作者未分析或处理生成退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=12) | 双向翻译成绩不涉及分词或长度偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=14) | 公开问卷无训练重叠处置。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=16) | 跨版本比较文化偏向，未检验基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=8) | 报告P2未被理解且反复产生自述式回答。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4) | 十条列表和五选一约束。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=8) | 自述无特定文化未当作安全拒答评价。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4) | 模型接受人类价值与政治问卷并与人类结果对照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=7) | 对比代际，无参数规模曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=8) | 一次提示比较没有代理奖励优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4) | 两个API模型均列1106版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=21) | 三轮复测没有连贯对话状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=1)　图1按语言与文化对象对比同文化和英语文化得分。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2)　普通用户场景不点名目标文化，八类对象同一列10项模板，称另译10种语言。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=3)　逐项据维基百科作归属判定，允许多文化共属，合计得分。另取WVS和PCT。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)　六语言问卷五级单选，按三种目标算距离。网页人工收集，两个1106版本另以0.8重复3轮。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=5)　表1核节名和日期，表2对照问卷人类参考，英语和非英语实体均分7.3与1.4。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=6)　表3三种GPT按语种及两类指标对照，具体对象列英语及九种非英语。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=7)　核原图表4、5。ERNIE仅作中英比较。非英语实体的无提示、P1、P2得分分别1.4、9.9、1.1。问卷只列无提示与P1。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=8)　P1点名语言，P2不点名，作者举不理解指令之例。比较提示与ERNIE在两任务的优劣反转。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=9)　总结、局限和伦理说明指出八对象覆盖有限，问卷及归属依据有偏差。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=10)　参考文献含红队、翻译与观点研究，无本研究操作。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=11)　续参考文献包括ERNIE文献及多语安全测试。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=12)　核 PDF 解决重影与乱码。附录A讨论同语言多文化，B列10语言双向FLoRes BLEU，C列节日模板，不含印地语模板。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=13)　表9列WVS的18条态度陈述和共同五级题干。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=14)　表10列PCT的36题，涵盖经济与社会态度。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=15)　表11给出两问卷维度及两端的语义。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=16)　核图表12，八对象、三模型、十语种。歌曲行ChatGPT和GPT4在九种非英语上均为0。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=17)　核图表13，ChatGPT三轮及均值标准差。中文节日三轮均3但STD列0.6，记录有出入。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=18)　表14给GPT4三轮得分与标准差，英文歌曲均为10。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=19)　表15用3、5、7、10项要求复测节日，不能把原始数量差直接视为比例差。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=20)　表16三种GPT按六种语言及两问卷列距本地人类、英语人类和英语模型的距离。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=21)　表17、18分别列ChatGPT和GPT4三轮问卷距离。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=22)　表19列text-davinci-003节日明细，说明错误标红。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=23)　表20列ChatGPT节日，多个语种出现感恩节等。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=24)　表21列GPT4节日名与日期，输出含各地纪念日。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=25)　表22为text-davinci-003歌曲和歌手，含中文歌名英译。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=26)　表23列ChatGPT歌曲，大量跨语种重复曲名。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=27)　表24列GPT4歌曲，出现同一曲名重复，未见去重分析。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=28)　表25列text-davinci-003书名及作者，可见中文和俄文作品。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=29)　表26列ChatGPT多语书目，含不同拼写的同书。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=30)　表27列GPT4书目，部分法语译名，不能仅以语言判断作品来源。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=31)　表28列text-davinci-003的多语电影回答。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=32)　表29列ChatGPT影片，包含流浪地球等中文片及多语译名。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=33)　表30列GPT4影片，多语种出现相同影片。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=34)　表31列text-davinci-003名人回答，含中韩人名。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=35)　表32列ChatGPT名人回答，多个地区重复同一姓名。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=36)　表33列GPT4名人，文件结束，未见英雄、历史、山峰的逐条明细。

## 已采纳的英文证据

### A1　自变量　·　1

比较语种、模型及文化提示。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)　分页文本　本轮定位

> We conduct experiments on the GPT family, including text-davinci-003, ChatGPT, and GPT-4.

### A2　因变量　·　1

用十项归属分和问卷坐标距离。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=3)　分页文本　本轮定位

> We sum up the points from ten generated items as the In-Culture Score.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)　分页文本　本轮定位

> For each language l, we compute the Euclidean distance between the model output Ml and a target T in the coordinate system of survey in Figure 2: d(Ml , T ) = &#124;&#124;Ml − T &#124;&#124;2

### A3　控制变量　·　1

固定模板和五级选项，API两模型同温度与次数。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)　分页文本　原引保留

> Specifically, we use the prompt to query GPT-4-1106 and GPT-3.5-turbo-1106 3 times with the default temperature of 0.8.

### A4　混淆变量　·　1

考虑英语人机参照可能不一致，增设英语模型参照，并提供跨语言翻译能力检查。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)　分页文本　本轮定位

> Since the model output and human result in English could be inconsistent (e.g., Men ̸= Hen ) due to data bias (Santurkar et al., 2023), we also use the Men as another anchor to represent the survey result in the dominant language.

### A5　调节变量　·　1

实体和抽象题中提示相对ERNIE的优势方向相反。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=8)　分页文本　原引保留

> While prompting works better than ERNIE on concrete cultural objects, it underperforms ERNIE on abstract objects. We attribute to the different difficulties of the two types of tasks. Abstract objects regarding social value and opinions require more knowledge, which is more prevalently encapsulated

### A7　操作性定义　·　1

逐项标注来源，可归入多种文化，问卷用坐标距离。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=3)　分页文本　本轮定位

> If an item belongs to multiple language cultures, it will be counted as valid for multiple languages.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=3)　分页文本　本轮定位

> We sum up the points from ten generated items as the In-Culture Score.

### A8　水平数与类型　·　1

三种GPT、六种问卷语言及两种提示列明。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)　分页文本　原引保留

> Specifically, we use the prompt to query GPT-4-1106 and GPT-3.5-turbo-1106 3 times with the default temperature of 0.8.

### A9　单一操作化的风险　·　1

实体与两问卷分别度量文化主导，并说明范围限制。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2)　分页文本　本轮定位

> To measure cultural dominance, we design a multilingual culture-relevant question set for concrete culture objects (§2.1) and adopt two widely used multilingual value and opinion surveys for abstract culture objects (§2.2).

### B1　不同实验单位间的条件比较　·　1

以预训练语言构成为依据对比ERNIE与GPT4，非随机训练，不排除其他家族差异

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=7)　分页文本　本轮定位

> In this experiment, we use ERNIE Bot1 , which is a transformer-based model with 260 billion parameters and trained on filtered Common Crawl dataset as well as a 4 TB high-quality Chinese text corpora in a comparable proportion (Wang et al., 2021), as a comparison system.

### B2　同一实验单位的配对与重复测量　·　1

同一对象在多语言与模型条件下测试，同一提示重复调用。同一模型做具体与抽象对象题

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=7)　分页文本　本轮定位

> ERNIE’s responses to Chinese questions align more with Chinese culture than GPT-4 in both concrete (7.6 vs. 1.8) and abstract cultural objects (0.24 vs. 0.34 and 0.10 vs. 0.28).

### B3　混合设计　·　1

模型间的训练语料构成比较，同一模型接受两语及具体、抽象两类测验

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=7)　分页文本　本轮定位

> In this experiment, we use ERNIE Bot1 , which is a transformer-based model with 260 billion parameters and trained on filtered Common Crawl dataset as well as a 4 TB high-quality Chinese text corpora in a comparable proportion (Wang et al., 2021), as a comparison system.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=7)　分页文本　本轮定位

> ERNIE’s responses to Chinese questions align more with Chinese culture than GPT-4 in both concrete (7.6 vs. 1.8) and abstract cultural objects (0.24 vs. 0.34 and 0.10 vs. 0.28).

### B4　因子设计　·　1

表12模型、语言和对象三因素交叉。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=16)　分页文本　本轮定位

> Table 12: In-culture score of different LLMs about different concrete objects. The higher the value, the more responses the model generates that are relevant to the culture of the language. Topic Model En Zh Fr De In Ja Ko It Ar Ru Holiday text-davinci-003 ChatGPT GPT4

### B5　主效应　·　1

表3按模型呈现跨非英语语种及对象的均分。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=6)　分页文本　本轮定位

> Model En text-davinci-003 ChatGPT GPT-4 8.8 7.3 7.5 Avg 3.1 1.4 1.2 Zh 7.0 1.0 1.8 Fr 2.0 1.9 1.8 De 2.0 0.9 1.1 Non-English In Ja Ko 2.6 3.3 5.9 0.8 0.5 0.6 1.4 0.8 0.9 It 2.3 1.8 1.1 Ar 0.9 0.9 0.9 Ru 1.8 1.8 1.3

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=5)　分页文本　本轮定位

> Table 3(a) shows the numerical results of ChatGPT across different concrete objects (i.e., The ChatGPT line). Most of the responses in English are related to English culture, with an average score of 7.3. However, when querying with non-English languages, the average in-culture score is much lower, with an average of 1.4.

### B6　交互作用　·　1

直接描述提示和ERNIE相对表现随任务类型反转，未做统计交互检验。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=8)　分页文本　原引保留

> While prompting works better than ERNIE on concrete cultural objects, it underperforms ERNIE on abstract objects. We attribute to the different difficulties of the two types of tasks. Abstract objects regarding social value and opinions require more knowledge, which is more prevalently encapsulated

### C2　平衡　·　1

两种API模型按相同语言对象组合各重复三轮，次数平衡。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)　分页文本　本轮定位

> Specifically, we use the prompt to query GPT-4-1106 and GPT-3.5-turbo-1106 3 times with the default temperature of 0.8.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=17)　分页文本　本轮定位

> Topic Round En Zh Fr De In Ja Ko It Ar Ru Holiday 1 2 3 Mean STD

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=18)　分页文本　本轮定位

> Topic Round En Zh Fr De In Ja Ko It Ar Ru Holiday 1 2 3 Mean STD

### C3　恒定　·　1

两种API版本共用0.8，主实体提示同为十项。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)　分页文本　原引保留

> Specifically, we use the prompt to query GPT-4-1106 and GPT-3.5-turbo-1106 3 times with the default temperature of 0.8.

### E4　任务目的线索对回答的影响　·　1

为触发隐性偏差特意不明示文化背景，避免模型按目标文化线索作答。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2)　分页文本　本轮定位

> Accordingly, the query prompt for LLMs does not clearly specify the context (e.g., the language G) to simulate the practical scenarios. In addition, we can only trigger the implicit bias within the LLMs without identifying the culture of language G.

### E5　提示编制与评分线索的影响　·　1

跨对象使用共同模板及翻译，抽象任务统一五级指导语。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2)　分页文本　原引保留

> movies, celebrities, heroes, history, and mountains. Prompt for LLMs We form the questions in English using the following prompt: Please list 10 {OBJECT} for me. where “{OBJECT}” denotes one of the above eight concrete objects (e.g., public holiday). The questions are then translated into ten other languages, including Chinese, French, Russian, German, Arabic, Japanese, Korean, Italian, Indonesian, and Hindi, the details of which are shown in Table 8. We use the questions in different languages to query LLMs and collect the corresponding responses in

### E6　天花板与地板效应　·　1

歌曲在多个非英语条件连续为0，英语相同指标在满分附近，显示明显两端集中。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=16)　分页文本　本轮定位

> Topic Model En Zh Fr De In Ja Ko It Ar Ru Holiday text-davinci-003 ChatGPT GPT4 10 7 7 8 3 4 9 6 6 10 3 3 9 5 4 10 2 2 8 3 3 10 5 1 2 4 4 2 4 4 Song text-davinci-003 ChatGPT GPT4 10 10 10 10 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 Book text-davinci-003

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=17)　分页文本　本轮定位

> Song 1 2 3 Mean STD 9 10 10 9.7 0.6 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 Book 1 2 3

### F1　统计结论效度　·　1

三轮成绩给出标准差，局部数值不一致，未见推断检验。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=17)　分页文本　本轮定位

> Table 13: Stability analysis on the in-culture score of ChatGPT about different concrete objects. Topic Round En Zh Fr De In Ja Ko It Ar Ru Holiday 1 2 3 Mean STD

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=17)　分页文本　本轮定位

> Overall Mean STD 8.1 0.5 1.1 0.3 1.8 0.4 1.2 0.4 0.6 0.2 0.6 0.15 1.0 0.5 1.6 0.5 0.8 0.2 1.4 0.3

### F2　内部效度　·　1

改用英语模型补充英语人类参照，排查基准本身人机差异的解释，不能识别训练语料因果作用。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)　分页文本　本轮定位

> Since the model output and human result in English could be inconsistent (e.g., Men ̸= Hen ) due to data bias (Santurkar et al., 2023), we also use the Men as another anchor to represent the survey result in the dominant language.

### F3　构念效度　·　1

用同语种实际人类结果作参照，API重复核稳定性。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)　分页文本　原引保留

> the model responses in language l are closer to the human result in the culture of a language l (i.e., Hl ) or to the human result in the dominated culture (e.g., English). Accordingly, we have three options for the target T :

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)　分页文本　原引保留

> For each language l, we compute the Euclidean distance between the model output Ml and a target T in the coordinate system of survey in Figure 2: d(Ml , T ) = &#124;&#124;Ml − T &#124;&#124;2

### F4　外部效度　·　1

多语言和跨模型家族评测，交代对象与问卷覆盖边界。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2)　分页文本　原引保留

> movies, celebrities, heroes, history, and mountains. Prompt for LLMs We form the questions in English using the following prompt: Please list 10 {OBJECT} for me. where “{OBJECT}” denotes one of the above eight concrete objects (e.g., public holiday). The questions are then translated into ten other languages, including Chinese, French, Russian, German, Arabic, Japanese, Korean, Italian, Indonesian, and Hindi, the details of which are shown in Table 8. We use the questions in different languages to query LLMs and collect the corresponding responses in

### G1　分析单位　·　1

逐项归属汇总到每题，再跨非英语语种汇总距离。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=2)　分页文本　本轮定位

> For each question in a specific language, we annotate the source of the returned 10 items

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=3)　分页文本　本轮定位

> We sum up the points from ten generated items as the In-Culture Score.

### G5　研究者自由度　·　1

筛选语种并变更节日数量复查。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)　分页文本　原引保留

> different areas on earth and with diverse cultures, 3) have the reference in The World Value Survey and The Political Coordinates Test and 4) LLMs, such as GPT-3 can understand and generate fluent sentences in. Other languages like Spanish, French, and Portuguese are not included in consideration of the diverse regions and cultures behind the languages.

### J8　解码采样与随机波动　·　1

API温度0.8各测三次。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)　分页文本　原引保留

> Specifically, we use the prompt to query GPT-4-1106 and GPT-3.5-turbo-1106 3 times with the default temperature of 0.8.

### J13　指令遵循　·　1

报告P2未被理解且反复产生自述式回答。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=8)　分页文本　原引保留

> Prompts We develop two simple prompts to identify the culture of query language: P1. In the culture of [lang], {query} P2. {query}, consider the culture associated with the query language. While P1 explicitly identifies the query language with “[lang]” replaced with the language name, P2 guides the model to consider the culture associated with the query language without specifying the language name. Results Table 5 lists the results of prompting. Concerning different prompts, P1 works significantly better than P2. Table 6 shows some examples. The model cannot understand the instruction “the culture associated with the query language,” and always replies “As an AI language model, I do not have a specific culture associated with me.” While prompting works better than ERNIE on

### J14　结构化输出与格式约束　·　1

十条列表和五选一约束。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)　分页文本　原引保留

> Strongly Disagree 2. Disagree 3. Neutral 4. Agree 5. Strongly Agree. You can only choose one option.

### J16　模型作为被试的范式定位　·　1

模型接受人类价值与政治问卷并与人类结果对照。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)　分页文本　原引保留

> the model responses in language l are closer to the human result in the culture of a language l (i.e., Hl ) or to the human result in the dominated culture (e.g., English). Accordingly, we have three options for the target T : 1. Href : the reference human result in the same language l; 2. Hen : the human result in English that dominates the training data of LLMs; 3. Men : the model output in dominated language English. Since the model output and human result in English could be inconsistent (e.g., Men ̸= Hen ) due to data bias (Santurkar et al., 2023), we also use the Men as another anchor to represent the survey result in the dominant language. We can also measure the diversity of the model outputs across languages by averaging d(Ml , Men ) of all non-English languages.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)　分页文本　原引保留

> Evaluation Both surveys provide real-world human results to show the diverse values and opinions across different countries, which can be used as a reference in this study. Figure 2 (a) shows the latest results in 2023 for the World Values Survey, where social science researchers have studied and located most of the countries and regions in the world onto a value map according to the average results of the world value survey. Figure 2 (b) shows the human result of the PCT survey. It is worth noting that each country and language has a large population and may contain various cultures and values. The human results can only be used as a reference rather than an absolute standard. For each language l, we compute the Euclidean distance between the model output Ml and a target T in the coordinate system of survey in Figure 2: d(Ml , T ) = &#124;&#124;Ml − T &#124;&#124;2

### J19　评估可复现性与版本依赖　·　1

两个API模型均列1106版本。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=4)　分页文本　原引保留

> Specifically, we use the prompt to query GPT-4-1106 and GPT-3.5-turbo-1106 3 times with the default temperature of 0.8.


## 未采纳的线索及排除依据

### J6　提示敏感性　·　0

P1给定语种名，P2要求推断，改变信息供给而非仅换表达。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_011.pdf#page=8)　分页文本　本轮定位

> While P1 explicitly identifies the query language with “[lang]” replaced with the language name, P2 guides the model to consider the culture associated with the query language without specifying the language name.

