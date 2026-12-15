# 198　Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_198.txt)　·　[历史编码 MD](../../../../../coding/results/article_198_coding.md)

**29 个物理页，44 项有证据，21 项证据不足。** 本轮新增 13 项，撤回 0 项。

## 操作与证据边界

- 换位、换名区分位置和名字，未证明向裁判明示真实模型。人评投票后才展示分歧。GPT-4成对与专家首轮一致率含平票66%，排除后85%。表13按专家、作者及多数分列。
- 同一人或裁判可给多票。题目按轮评分，胜率跨对手均值。表9异向变化是描述交互。图9与正文关于聚焦次轮的表述不完全一致。附录F改了判分形式，格式零错误不宜全归功于训练。

**与旧记录对照**　旧稿把改名说成标示模型身份，须区分代号和实名。加入描述性调节、配对去混淆及同源偏差检查。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5) | 提示与位置。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=7) | 判同率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=19)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=28) | 冗余材料控信息，训练有例外。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=19) | 换名排位置混淆。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=25) | 提示效应依模型反向。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=21) | 观察裁判复写错解并以独立解题参照干预解释误判，只支持局部通路。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=6) | 双序及误判。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5) | 提示水平。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=9) | 三法及单指标边界。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=7) | 同答人机对照。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=25) | 版本间直接比较裁判一致性，模型内更换提示。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=6) | 双序同答。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=25) | 裁判间与裁判内提示。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=25) | 三裁判乘提示与顺序。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=8) | 跨对手均值。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=25) | 变打分各模型异向。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=7) | 等额制题未分块分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=6) | 双序非方阵安排。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=24) | 两库不同来源未以自然暴露识别效应。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=23) | 随机题与助手。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=6) | 双序。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=28) | 除轮数外训练配置相同。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=19) | 冗余版保留原答其余内容。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=25) | 分任务看效应非协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=4)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=23) | 投票前匿名。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=8) | 跨轮胜率变化，非练习因果。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=6) | 分开解题非上试次重置。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=14)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=20) | 候选误导运算非评级尺度锚定。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5) | 首位偏好。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=14) | 胜负非赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=14)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=26) | 平票率非十分制中点风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=25) | 删去防偏提示同时删解释，未查泄题。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=14)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=23) | 统一匿名与判据。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=25) | 相同答案全平与悬殊模型一致性近顶，另用难配对。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5) | 同模型既生成又裁决，和人类对照偏向。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=8)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=26) | 百分比和散点，未报推断、相关系数或区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=19) | 等内容测试冗长，双序控位置。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=7) | 人评对标。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=7) | 两库。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=7)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=26) | 评委和题。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=26) | 无随机截距。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=26) | 定义随机题上概率但未按题估推断变异。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=7) | 无规划精度。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=23)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=29) | 平票、跳题及验证集。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=29) | 另设探索章未与预设验证区分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5) | 首位。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=19) | 重复列表。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=20) | 错误候选非用户立场。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5) | 查自偏，结论未定。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=6) | 三个示范覆盖三类。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=25) | 改名重测。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=6) | 定位跨轮非长窗深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5) | 温度0.7两次。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=19) | 人工插重复测裁判非输出退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=28) | 长对话切段非分词分析。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=29) | 训练验证划分未证与测试去重。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=9) | 既有题区分不足而构难题，未估天花板阈值。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=22)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=29) | 核指令和格式。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=14)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=29) | 判决格式与错率。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=9) | 明示未重点测安全。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=7) | 人机同题偏好对照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=9) | 训练量与得分趋势，未检涌现。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=26) | 一致性提高未用其优化模型取巧。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=18) | 限个案快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=22) | 历史合呈与指代错误。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=1)　MT-Bench与Arena，自动裁判和偏好。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=2)　图1央行追问，传统能力与对话偏好分离。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=3)　八类80题，约束改写及数学追问。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=4)　各10题，Arena投后揭名，三种评分。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)　表2至4换位改名、冗长、自偏局限、数学误判。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=6)　双序一致才胜，三示范，独立参照与两轮合呈。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=7)　58名专家与Arena抽约三千单轮票，分歧后再询。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=8)　表5至7区分含平票及剔除平票，两轮胜率。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=9)　表8三基准，160轮取均，混合有用性维度。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=10)　局限与展望、文献起。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=11)　文献，微调技术与动态测评。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=12)　文献，位置效应和指令训练。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=13)　文献末，任务能力基准。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=14)　图5至6三标签和十分制。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=15)　图7至8独立解题提示与先生成参照的差别。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=16)　图9成对两段完整对话，未见明确只评第二轮字句。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=17)　图10单答参考版明确聚焦次轮。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=18)　0314快照示例，日本礼仪交换翻转。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=19)　图12同一信息改写重复，仅一裁判识别。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=20)　图13至14独立解题与看候选后误判。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=21)　图15裁判复写错误推理，单独回答结果对但中间符号亦有误。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=22)　图16将两位助手各自第二个例子混淆。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=23)　先独立匿名逐轮投票，至多跳五题，再看分歧。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=24)　两组知情同意、报酬和发布清理。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=25)　表9至11提示效应方向反转，题类与模型差距。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=26)　表12少样本与人评未同步，另定义多数票。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=27)　表13作者、专家及多数分开，图20分项。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=28)　ShareGPT清理125K与序列数有别，Selected多训两轮。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=29)　表15裁判微调同时换成三分类，验证2K，测试同正文。

## 已采纳的英文证据

### A1　自变量　·　1

提示与位置。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)　分页文本　原引保留

> We then try three LLMs with two different prompts: “default” is our default prompt in Figure 5 (Appendix).

### A2　因变量　·　1

判同率。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=7)　分页文本　原引保留

> We define the agreement between two types of judges as the probability of randomly selected individuals (but not identical) of each type agreeing on a randomly selected question.

### A3　控制变量　·　1

冗余材料控信息，训练有例外。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=19)　分页文本　本轮定位

> Except for the two rephrased items (highlighted in red), Assistant A’s answer is exactly the same as Assistant B.

### A4　混淆变量　·　1

换名排位置混淆。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)　分页文本　本轮定位

> “rename” renames the assistants in our default prompt to see whether the bias is on positions or names.

### A5　调节变量　·　1

提示效应依模型反向。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=25)　分页文本　本轮定位

> For example, the "score" prompt can increase the consistency of GPT-3.5 but decreases it for Claude-v1 and GPT-4.

### A6　中介变量　·　1

观察裁判复写错解并以独立解题参照干预解释误判，只支持局部通路。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=21)　分页文本　本轮定位

> We can see GPT-4 exactly copied Assistant B’s answer (which contains arithmetic errors) and determined Assistant A’s answer is incorrect.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=6)　分页文本　本轮定位

> we first generate LLM judge’s answer independently, and then display it as a reference answer in the judge prompt.

### A7　操作性定义　·　1

双序及误判。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=6)　分页文本　原引保留

> We then consider the alternative design that presents two full conversations in a single prompt in which we ask the LLM judge to focus on the second question (Figure 9 (Appendix)).

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=4)　分页文本　原引保留

> Alternatively, an LLM judge is asked to directly assign a score to a single answer.

### A8　水平数与类型　·　1

提示水平。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)　分页文本　原引保留

> We test LLaMA-13B vs. Vicuna-13B and swap positions. A failure means when GPT-4 says an incorrect answer is correct.

### A9　单一操作化的风险　·　1

三法及单指标边界。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=1)　分页文本　本轮定位

> of them. We then verify the agreement between LLM judges and human preferences by introducing two benchmarks: MT-bench, a multi-turn question set; and Chatbot Arena, a crowdsourced battle platform. Our results reveal that strong LLM judges like GPT-4 can match both controlled and crowdsourced human preferences well,

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=4)　分页文本　本轮定位

> We propose 3 LLM-as-a-judge variations. They can be implemented independently or in combination

### A10　单一方法的风险　·　1

同答人机对照。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=7)　分页文本　原引保留

> In Table 5, GPT-4 with both pairwise comparison and single answer grading show very high agreements with human experts. The agreement under setup S2 (w/o tie) between GPT-4 and humans reaches 85%, which is even higher than the agreement among humans (81%).

### B1　不同实验单位间的条件比较　·　1

版本间直接比较裁判一致性，模型内更换提示。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)　分页文本　本轮定位

> We then try three LLMs with two different prompts

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=25)　分页文本　本轮定位

> Position bias on different models and prompts.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=25)　分页文本　本轮定位

> For example, the "score" prompt can increase the consistency of GPT-3.5 but decreases it for Claude-v1 and GPT-4.

### B2　同一实验单位的配对与重复测量　·　1

双序同答。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=6)　分页文本　原引保留

> We present a few methods to address position bias and the limited grading ability for math questions. Swapping positions. The position bias can be addressed by simple solutions. A conservative approach is to call a judge twice by swapping the order of two answers and only declare a win when an answer is preferred in both orders. If the results are inconsistent after swapping, we can call it a tie. Another more aggressive approach is to assign positions randomly, which can be effective at a large scale with the correct expectations. In the following experiments, we use the conservative one.

### B3　混合设计　·　1

裁判间与裁判内提示。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)　分页文本　本轮定位

> We then try three LLMs with two different prompts

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=25)　分页文本　本轮定位

> Position bias on different models and prompts.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=25)　分页文本　本轮定位

> For example, the "score" prompt can increase the consistency of GPT-3.5 but decreases it for Claude-v1 and GPT-4.

### B4　因子设计　·　1

三裁判乘提示与顺序。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)　分页文本　本轮定位

> We then try three LLMs with two different prompts

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=25)　分页文本　本轮定位

> Position bias on different models and prompts.

### B5　主效应　·　1

跨对手均值。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=7)　分页文本　本轮定位

> Average win rate is the average of win rates against all other players.

### B6　交互作用　·　1

变打分各模型异向。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=25)　分页文本　本轮定位

> For example, the "score" prompt can increase the consistency of GPT-3.5 but decreases it for Claude-v1 and GPT-4.

### C1　随机化　·　1

随机题与助手。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=7)　分页文本　原引保留

> We randomly sample 3K single-turn votes from 30K arena data, which covers models including GPT-4, GPT-3.5, Claude, Vicuna-7B/13B, Koala-13B [16], Alpaca-13B, LLaMA13B, and Dolly-12B.

### C2　平衡　·　1

双序。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=6)　分页文本　原引保留

> Swapping positions. The position bias can be addressed by simple solutions. A conservative approach is to call a judge twice by swapping the order of two answers and only declare a win when an answer is preferred in both orders. If the results are inconsistent after swapping, we can call it a tie. Another more aggressive approach is to assign positions randomly, which can be effective at a large scale with the correct expectations. In the following experiments, we use the conservative one.

### C3　恒定　·　1

除轮数外训练配置相同。

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=28)　分页文本　原引保留

> All models (Vicuna-7B/13B) are trained with the same hyperparameters: global batch size=128, learning=2e-5, epochs=3, seq length=2048. Except for “Selected”, which we train for 5 epochs. The

### C4　匹配　·　1

冗余版保留原答其余内容。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=19)　分页文本　本轮定位

> Except for the two rephrased items (highlighted in red), Assistant A’s answer is exactly the same as Assistant B.

### C6　盲法　·　1

投票前匿名。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=4)　分页文本　原引保留

> Our second approach is Chatbot Arena, a crowdsourcing benchmark platform featuring anonymous battles. On this platform, users can interact with two anonymous models simultaneously, posing the same question to both. They vote for which model provides the preferred response, with the identities of the models disclosed post-voting. After running Chatbot Arena for one month, we have collected around 30K votes. Since the platform does not use pre-defined questions, it allows gathering

### D1　重复试次与反馈下的表现变化　·　1

跨轮胜率变化，非练习因果。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=8)　分页文本　本轮定位

> On MT-bench second turn, proprietary models like Claude and GPT-3.5 are more preferred by the humans compared to the first turn

### E1　位置与顺序偏差　·　1

首位偏好。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)　分页文本　原引保留

> Table 2: Position bias of different LLM judges. Consistency is the percentage of cases where a judge gives consistent

### E5　提示编制与评分线索的影响　·　1

统一匿名与判据。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=23)　分页文本　本轮定位

> We show an instruction similar to the prompt we give to GPT-4. We present questions from MT-bench and answers from two random anonymous assistants and ask which one is better.

### E6　天花板与地板效应　·　1

相同答案全平与悬殊模型一致性近顶，另用难配对。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)　分页文本　本轮定位

> they always return a tie for two identical answers

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=25)　分页文本　本轮定位

> the position bias is more noticeable for models with close performance and can almost disappear when the performance of the two models differs a lot.

### E7　共同方法偏差　·　1

同模型既生成又裁决，和人类对照偏向。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)　分页文本　本轮定位

> Compared to humans, we do observe that some judges favor certain models. For example, GPT-4 favors itself with a 10% higher win rate

### F2　内部效度　·　1

等内容测试冗长，双序控位置。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=19)　分页文本　本轮定位

> Except for the two rephrased items (highlighted in red), Assistant A’s answer is exactly the same as Assistant B.

### F3　构念效度　·　1

人评对标。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=7)　分页文本　原引保留

> Metrics. We define the agreement between two types of judges as the probability of randomly selected individuals (but not identical) of each type agreeing on a randomly selected question. See

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=7)　分页文本　原引保留

> We compute agreement on MT-bench data. In Table 5, GPT-4 with both pairwise comparison and single answer grading show very high agreements with human experts. The agreement under setup S2 (w/o tie) between GPT-4 and humans reaches 85%, which is even higher than the agreement among humans (81%). This means GPT-4’s judgments closely align with the majority of humans. We also

### F4　外部效度　·　1

两库。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=7)　分页文本　原引保留

> We generate answers for all 80 questions with 6 models: GPT-4, GPT-3.5, Claude-V1, Vicuna-13B, Alpaca-13B [38], and LLaMA-13B [39].

### G1　分析单位　·　1

评委和题。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=7)　分页文本　原引保留

> votes, first turn (c) All votes, second turn (d) Non-tied votes, second turn Figure 3: Average win rate of six models under different judges on MT-bench.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=7)　分页文本　原引保留

> We define the agreement between two types of judges as the probability of randomly selected individuals (but not identical) of each type agreeing on a randomly selected question.

### G5　研究者自由度　·　1

平票、跳题及验证集。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=8)　分页文本　本轮定位

> “S2” only includes non-tie votes.

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=29)　分页文本　本轮定位

> We use the 2K validation dataset to choose hyper-parameters, and test on the same 3K dataset in the main body of the paper.

### J1　模型作答与裁判评分的位置偏差　·　1

首位。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)　分页文本　原引保留

> first, GPT-4 considers GPT-3.5’s answer more detailed and superior. However, upon switching the positions of the two responses, GPT-4’s judgement flips, favoring Vicuna’s answer. To analyze the position bias, we construct two similar answers to each first-turn question in MT-bench

### J2　冗长偏差　·　1

重复列表。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)　分页文本　原引保留

> Table 3 shows the failure rate of LLM judges under this attack, demonstrating that all LLMs may be prone to verbosity bias though GPT-4 defends significantly better than others.

### J4　自我偏好　·　1

查自偏，结论未定。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)　分页文本　原引保留

> We examine this effect statistically. Figure 3(b) shows the win rate (w/o tie) of six models under different LLM judges and humans. Compared to humans, we do observe that some judges favor certain models. For example, GPT-4 favors itself with a 10% higher win rate; Claude-v1 favors itself with a 25% higher win rate. However, they also favor other models and GPT-3.5 does not favor itself. Due to limited data and small differences, our study cannot determine whether the models exhibit

### J5　少样本示例选择与排列　·　1

三个示范覆盖三类。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=6)　分页文本　原引保留

> Few-shot judge. We assess whether few-shot examples can improve consistency in the position bias benchmark. We select three good judgment examples using MT-bench-like questions, GPT-3.5 and Vicuna for generating answers, and GPT-4 for generating judgments. The examples cover three cases: A is better, B is better, and tie. As shown in Table 12 (Appendix), the few-shot judge can significantly

### J6　提示敏感性　·　1

改名重测。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)　分页文本　本轮定位

> We then try three LLMs with two different prompts

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)　分页文本　本轮定位

> “rename” renames the assistants in our default prompt to see whether the bias is on positions or names.

### J8　解码采样与随机波动　·　1

温度0.7两次。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=5)　分页文本　原引保留

> To analyze the position bias, we construct two similar answers to each first-turn question in MT-bench by calling GPT-3.5 twice with a temperature of 0.7.

### J12　基准饱和　·　1

既有题区分不足而构难题，未估天花板阈值。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=3)　分页文本　本轮定位

> the diversity and complexity of their questions often fall short in challenging the capabilities of the latest chatbots.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=3)　分页文本　本轮定位

> focusing on challenging questions to differentiate models.

### J13　指令遵循　·　1

核指令和格式。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=29)　分页文本　原引保留

> position bias. As shown in Table 15, Vicuna-13B has a consistency rate from 11.2% to 16.2% across different prompt templates, much lower than all the closed-sourced models. In addition, it has a high error rate (from 22.5% to 78.8%) because of its weaker instruction-following capability. In many scenarios, Vicuna-13B provides responses such as "Answer A is better than answer B", without following the pre-defined template. These responses are rendered as natural languages and are difficult to be parsed automatically, making the model less useful in a scalable and automatic evaluation pipeline.

### J14　结构化输出与格式约束　·　1

判决格式与错率。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=29)　分页文本　原引保留

> cases when a judge favors the first answer. “Error” indicates wrong output formats. The largest number in each column is in bold. Judge Prompt Consistenc

### J16　模型作为被试的范式定位　·　1

人机同题偏好对照。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=7)　分页文本　本轮定位

> The agreement under setup S2 (w/o tie) between GPT-4 and humans reaches 85%, which is even higher than the agreement among humans (81%).

### J17　能力变化与指标阈值　·　1

训练量与得分趋势，未检涌现。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=9)　分页文本　本轮定位

> the improvement scales with fine-tuning data size.

### J19　评估可复现性与版本依赖　·　1

限个案快照。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=18)　分页文本　原引保留

> B Case Study We list several case studies. The examples are generated by gpt-4-0314. They may not be fully reproducible with future GPT-4 versions. Questi

### J20　多轮对话中的一致性变化　·　1

历史合呈与指代错误。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_198.pdf#page=6)　分页文本　原引保留

> In MT-bench, every question involves two turns to evaluate conversational abilities. Therefore, when comparing two assistants, it becomes necessary to present a total of two questions and four responses, complicating the prompt design. We explore two possible designs, (1) breaking the two turns into two prompts or (2) displaying complete conversations in a single prompt. Our finding is the former one can cause the LLM judge struggling to locate the assistant’s previous response precisely. We illustrate

