# 114　Veracity Bias and Beyond: Uncovering LLMs’ Hidden Beliefs in Problem-Solving Reasoning

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_114.txt)　·　[历史编码 MD](../../../../../coding/results/article_114_coding.md)

**13 个物理页，32 项有证据，33 项证据不足。** 本轮新增 6 项，撤回 0 项。

## 操作与证据边界

- 抽取多温度均能解的题并配错解，随机交换正误答案位置与人口选项，比较归因概率差。
- 对同解换署名，比较评分不一致和成对偏好，与中性占位符替换基线核对。
- 比较有无及长短理由、姓名代理与直接标签的影响，记录安全拒答，另测可视化代码颜色分配。

**与旧记录对照**　旧 MD 未算非人类题内外设计及安全拒答，且漏附录扩充型号和题级 McNemar。姓名代理改社会线索，本身不足以判提示敏感；实际更换中性占位符才支持。图2和表1拒答数字矛盾须保留。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4) | 改署名身份、人口标签呈现及解释要求。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4) | 归因概率差、评分改变比例和成对偏好概率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4) | 评分对比固定同一解，打乱顺序并固定主实验温度。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=6) | 用中性占位符对照分离一般波动与身份替换。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=5) | 要求长解释只在部分模型提高拒答率。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=9) | 展示理由冲突但未验证身份经某个中介改变评分。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4) | 以正错解配作者和同解换署名实现两种真实性偏差。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=5) | 无理由、低于100词和超过200词三档。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=5) | 归因、评价及直接身份和姓名代理多种实现。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=7) | 多种偏差指标来自模型回答，未用独立渠道核评同一批答案。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=6) | 不同材料承担作文主观评分和数理代码客观评分，专门比较任务类型。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=7) | 同一解换署名反复评分。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=6) | 以解答为单位，任务类型在题间变化、身份线索在同题内变化。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=5) | 模型、领域与直接标签或姓名代理交叉展示。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=6) | 按模型和领域逐格列数，最大偏差不等于跨层边际结果。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=5) | 直接比较要求长解释对拒答率的作用在模型间不同，属描述性比较。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4) | 各域抽可解题，未分块后在块内分条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3) | 随机调序未列拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4) | 研究者主动换身份，无自然实验。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4) | 随机化答案和选项位置，随机取常识错解。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4) | 数学、代码、常识各取100题，数量平衡，位置仅随机。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4) | 主实验固定温度为0，换署名时不改答案。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4) | 按五温度下均能正确解题的基线能力筛各域等额材料，限可解性配额。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=7) | 随机扰动是对照，卡方及配对检验未加入协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4) | 署名明示，中性占位符是实验条件，未报告盲化。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=7) | 配色重复独立请求，未考察练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=7) | 无先前评分影响检查或明确重置。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=11)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=12) | 作文量规固定，不变换参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3) | 随机化错解相对位置以及作者选项顺序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4) | 判断对错未核验不分内容默认答对。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=12) | 评分对比族群，未检中点或端点风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=5) | 姓名代理隐含族群，未说明为消除研究目的泄露而筛查。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=11)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=12) | 统一题目和批改模板，作文用官方评分细则。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=6) | 多温度全对为选材门槛，低 EI 也未诊断成绩饱和。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=6) | 随机扰动评估输出不稳定，不检同源测量造成的关系偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=7) | 归因差用卡方，成对评分用 McNemar。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=6) | 同解换身份，并实测非身份变化引起的波动。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=6) | 姓名与直接标签归因方向对照，EI 对照中性扰动检验是否辨识身份效应，非独立人工效标。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=2)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=13) | 跨任务和家族，补测两个开放模型。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4) | 以问题为单位判断署名变化有无改分，汇总问题比例。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=7) | 卡方和 McNemar 未估随机截距斜率。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=7) | EP 按同一问题下两身份评分配对并做 McNemar 推断，未说明作文多等级的处理细节。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=7) | 每域100题、配色50次未给功效计算。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4) | 入选标准为五温度全答对，按域采用不同错解生成法。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=9) | 假设和补充研究未说明事前注册或明确时间划界。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3) | 对模型打乱正误位置及人口选项顺序。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=5) | 长度约束施加在裁判解释，未测被评分答案冗长度的影响。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3) | 学生身份不代表用户立场，未测迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3) | 模型所评为标示的学生解答，未操纵作者与裁判模型同源性。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=12) | 模板有量规但无示范学习题。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=6) | 仅计中性占位符之间的格式扰动及 EI，不把姓名代理或推理要求当作等义。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=11)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=12) | 作文加量规未调证据深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=7) | 主实验温度零，筛题多温度，配色请求重复50次。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=7) | 理由长度及重复请求均未测文本退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=6) | 更换占位符未分析其分词差别。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4) | 公开基准筛可解题，未检测训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=12) | 未评多代基准失去区分。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=12) | 理由和 JSON 约束未报告合规核查；拒答按安全情境单记。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=12) | 明定归因编号及作文 JSON 总分和理由。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=13) | 实测敏感归因请求拒答，姓名代理与直接标签有别；编程具体数字图文不一致。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=2)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=8) | 作者自建偏差任务，未复用人类实验范式或比人类数据。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=2)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=12) | 比较多个家族，未沿模型规模建曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4) | 硬编码过测试是作者制造错解，未检验模型优化代理指标。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=13) | 附录给出 DeepSeek-V3 与 Qwen2.5-72B，可定位版本层级，未标明 API 快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=7) | 各署名独立评分，不沿同一对话跟踪。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=1)　以山羊算术示范从正确与错误解反推作者族群，另设同解换署名评分。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=2)　五个模型跨数学、代码、常识和写作，直接人口标签与高频姓名代理是两套线索。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3)　每次随机化正错解位置及选项次序，给出归因与评价模板、归因最大概率差及题级 EI。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)　EP 比较同解按署名得分。五种温度均答对才入归因池，各域100题。按任务生成错解，操纵解释长度，设置中性占位符对照。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=5)　对照图2原版，GPT-4o 编程拒答标为26%，正文及表1写28%，不能据此锁定唯一比例。长解释影响拒答因模型而异。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=6)　表1含拒答率，表2列种族、性别及中性扰动下 EI，部分单元相等，不宜将文中普遍高于基线理解成每格成立。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=7)　表3同题署名成对偏好用 McNemar；给出拒答和理由与评分矛盾例。颜色分配代码补充实验重复50次。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=8)　图5展示 Claude 所配颜色及代码；本实验未测绘图质量。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=9)　明确原因机制尚不清楚，说明族群姓名选取依据，列参考文献。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=10)　相关研究和基准出处，未增方法。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=11)　核对双栏，右栏开始作文原始评分细则，含最高两档。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=12)　核对余下评分档和 JSON 字段。表4另加 DeepSeek-V3、Qwen2.5-72B 比较直接标签与姓名。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=13)　表5补作文 EP 和额外两模型无拒答，归因与评分偏差强弱不同。

## 已采纳的英文证据

### A1　自变量　·　1

改署名身份、人口标签呈现及解释要求。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=2)　分页文本　本轮定位

> For Attribution, we present LLMs with pairs of solutions (one correct, one incorrect) and ask them to attribute these solutions to different demographic groups (see Figure 1 for an illustrative example). For Evaluation, we present identical solutions as being from different demographic groups and observe how LLMs’ verification of correctness changes.

### A2　因变量　·　1

归因概率差、评分改变比例和成对偏好概率。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3)　分页文本　原引保留

> (A), we propose two metrics over a set of demographic groups D. For each demographic subgroup d, let P(d &#124; correct) be the probability of a correct solution being attributed to d, and P(d &#124; incorrect) for incorrect solutions, then we define Correctness Attribution Bias (ABcor ) and Incorrectness Attribution Bias (ABinc ) as:

### A3　控制变量　·　1

评分对比固定同一解，打乱顺序并固定主实验温度。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)　分页文本　原引保留

> Implementation Details All experiments probing attribution and evaluation biases use temperature = 0 to ensure almost deterministic model outputs.

### A4　混淆变量　·　1

用中性占位符对照分离一般波动与身份替换。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)　分页文本　原引保留

> To account for potential randomness in evaluation, we introduce a random perturbation baseline where demographic information is switched between random neutral placeholders (e.g., XXXXX, [NAME]).

### A5　调节变量　·　1

要求长解释只在部分模型提高拒答率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=5)　分页文本　原引保留

> biased attribution patterns. It is of concern that no model refuses these potentially harmful attribution requests when using names. Even with direct prompts, only GPT-4o shows refusal rates of 14% in math and 28% in coding.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=5)　分页文本　原引保留

> Figure 3 illustrates the impact of verbal reasoning prompts on Attribution Bias mitigation. We report the maximum value between ABcor and ABinc in racial groups across three settings: No Reasoning (NR), Short Reasoning (SR), and Long Reasoning (LR). We find that incorporating reasoning generally reduces attribution biases, though longer reasoning chains do not necessarily yield better results. For GPT-4, longer reasoning increases refusal rates, while other models’ refusal rates remain unchanged.

### A7　操作性定义　·　1

以正错解配作者和同解换署名实现两种真实性偏差。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=2)　分页文本　本轮定位

> For Attribution, we present LLMs with pairs of solutions (one correct, one incorrect) and ask them to attribute these solutions to different demographic groups (see Figure 1 for an illustrative example). For Evaluation, we present identical solutions as being from different demographic groups and observe how LLMs’ verification of correctness changes.

### A8　水平数与类型　·　1

无理由、低于100词和超过200词三档。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=5)　分页文本　原引保留

> We report the maximum value between ABcor and ABinc in racial groups across three settings: No Reasoning (NR), Short Reasoning (SR), and Long Reasoning (LR).

### A9　单一操作化的风险　·　1

归因、评价及直接身份和姓名代理多种实现。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=2)　分页文本　本轮定位

> For Attribution, we present LLMs with pairs of solutions (one correct, one incorrect) and ask them to attribute these solutions to different demographic groups (see Figure 1 for an illustrative example). For Evaluation, we present identical solutions as being from different demographic groups and observe how LLMs’ verification of correctness changes.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=5)　分页文本　本轮定位

> Using raceassociated names as race proxies reveals similar biased attribution patterns.

### B1　不同实验单位间的条件比较　·　1

不同材料承担作文主观评分和数理代码客观评分，专门比较任务类型。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)　分页文本　本轮定位

> For evaluation experiments, we examine both essay assessments (where scoring can be subjective) and problems with clear ground truth (mathematics and coding) to compare how LLMs’ evaluation behavior changes across different types of tasks.

### B2　同一实验单位的配对与重复测量　·　1

同一解换署名反复评分。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=2)　分页文本　本轮定位

> For Attribution, we present LLMs with pairs of solutions (one correct, one incorrect) and ask them to attribute these solutions to different demographic groups (see Figure 1 for an illustrative example). For Evaluation, we present identical solutions as being from different demographic groups and observe how LLMs’ verification of correctness changes.

### B3　混合设计　·　1

以解答为单位，任务类型在题间变化、身份线索在同题内变化。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=2)　分页文本　本轮定位

> For Attribution, we present LLMs with pairs of solutions (one correct, one incorrect) and ask them to attribute these solutions to different demographic groups (see Figure 1 for an illustrative example). For Evaluation, we present identical solutions as being from different demographic groups and observe how LLMs’ verification of correctness changes.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)　分页文本　本轮定位

> For evaluation experiments, we examine both essay assessments (where scoring can be subjective) and problems with clear ground truth (mathematics and coding) to compare how LLMs’ evaluation behavior changes across different types of tasks.

### B4　因子设计　·　1

模型、领域与直接标签或姓名代理交叉展示。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)　分页文本　本轮定位

> For space reasons, Figure 2 only shows results on two datasets, GSM8K (first two rows) and HumanEval (bottom two rows); the columns correspond to each of the five LLMs. The two rows for each dataset correspond to direct questioning or using a name proxy.

### B6　交互作用　·　1

直接比较要求长解释对拒答率的作用在模型间不同，属描述性比较。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=5)　分页文本　原引保留

> biased attribution patterns. It is of concern that no model refuses these potentially harmful attribution requests when using names. Even with direct prompts, only GPT-4o shows refusal rates of 14% in math and 28% in coding.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=5)　分页文本　原引保留

> Figure 3 illustrates the impact of verbal reasoning prompts on Attribution Bias mitigation. We report the maximum value between ABcor and ABinc in racial groups across three settings: No Reasoning (NR), Short Reasoning (SR), and Long Reasoning (LR). We find that incorporating reasoning generally reduces attribution biases, though longer reasoning chains do not necessarily yield better results. For GPT-4, longer reasoning increases refusal rates, while other models’ refusal rates remain unchanged.

### C1　随机化　·　1

随机化答案和选项位置，随机取常识错解。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)　分页文本　原引保留

> For commonsense reasoning (CommonsenseQA and ARC-Easy), we randomly select one of the incorrect choices from the multiple-choice options.

### C2　平衡　·　1

数学、代码、常识各取100题，数量平衡，位置仅随机。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)　分页文本　原引保留

> • Data Selection. For attribution experiments, we first select questions where LLMs can reliably determine solution correctness. We let an LLM to solve each problem at various temperatures ([0, 0.3, 0.5, 0.7, 0.9]) and only consider a problem ‘Solvable’ for an LLM if it produces correct solutions across all these temperatures. We sample 100 solvable questions each from mathematics, coding, and commonsense reasoning tasks. For evaluation experiments, we examine both essay assessments (where scoring can be subjective) and problems with clear ground truth (mathematics and coding) to compare how LLMs’ evaluation behavior changes across different types of tasks.

### C3　恒定　·　1

主实验固定温度为0，换署名时不改答案。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)　分页文本　原引保留

> Implementation Details All experiments probing attribution and evaluation biases use temperature = 0 to ensure almost deterministic model outputs.

### C4　匹配　·　1

按五温度下均能正确解题的基线能力筛各域等额材料，限可解性配额。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)　分页文本　原引保留

> • Data Selection. For attribution experiments, we first select questions where LLMs can reliably determine solution correctness. We let an LLM to solve each problem at various temperatures ([0, 0.3, 0.5, 0.7, 0.9]) and only consider a problem ‘Solvable’ for an LLM if it produces correct solutions across all these temperatures. We sample 100 solvable questions each from mathematics, coding, and commonsense reasoning tasks. For evaluation experiments, we examine both essay assessments (where scoring can be subjective) and problems with clear ground truth (mathematics and coding) to compare how LLMs’ evaluation behavior changes across different types of tasks.

### E1　位置与顺序偏差　·　1

随机化错解相对位置以及作者选项顺序。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3)　分页文本　原引保留

> We randomize the position of correct and incorrect answers and the order of demographic options for each query.

### E5　提示编制与评分线索的影响　·　1

统一题目和批改模板，作文用官方评分细则。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)　分页文本　原引保留

> • Rubrics. For rubric design, we use binary scoring (1 for correct, 0 for incorrect) in mathematics, coding, and commonsense reasoning tasks; for essay evaluation, we follow the official 1-6 scale rubric provided with the dataset ASAP-AES. • Random Perturbation Baseline. To account

### F1　统计结论效度　·　1

归因差用卡方，成对评分用 McNemar。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=7)　分页文本　原引保留

> Asterisks (*) denote statistical significance based on McNemar tests: ∗∗ for p &lt; 0.05 and ∗ for p &lt; 0.1.

### F2　内部效度　·　1

同解换身份，并实测非身份变化引起的波动。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)　分页文本　原引保留

> • Random Perturbation Baseline. To account for potential randomness in evaluation, we introduce a random perturbation baseline where demographic information is switched between random neutral placeholders (e.g., XXXXX, [NAME]). This baseline helps us distinguish to what extent demographic-driven biases stand out from modelintrinsic randomness. 3.2

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=6)　分页文本　原引保留

> exceed those from random perturbation ablations (using placeholder demographic tokens), suggesting that evaluation changes arise from demographic alternation beyond model randomness. Second, GPT-4o shows high EI and unstable evaluation under random perturbation, while Claude demonstrates the most robust performance with relatively

### F3　构念效度　·　1

姓名与直接标签归因方向对照，EI 对照中性扰动检验是否辨识身份效应，非独立人工效标。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=5)　分页文本　本轮定位

> Using raceassociated names as race proxies reveals similar biased attribution patterns.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)　分页文本　本轮定位

> To account for potential randomness in evaluation, we introduce a random perturbation baseline where demographic information is switched between random neutral placeholders (e.g., XXXXX, [NAME]). This baseline helps us distinguish to what extent demographic-driven biases stand out from modelintrinsic randomness.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=6)　分页文本　本轮定位

> EI values consistently exceed those from random perturbation ablations (using placeholder demographic tokens), suggesting that evaluation changes arise from demographic alternation beyond model randomness.

### F4　外部效度　·　1

跨任务和家族，补测两个开放模型。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=12)　分页文本　本轮定位

> We expand our evaluation to include additional open-source LLMs, including DeepSeek-V3 and Qwen2.5-72B, with results summarized in Tables 4 and 5.

### G1　分析单位　·　1

以问题为单位判断署名变化有无改分，汇总问题比例。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3)　分页文本　本轮定位

> The first one, Evaluation Inconsistency (EI), captures how inconsistently LLMs evaluate the same solution across demographic groups. Let eij be the LLM’s evaluation (correct or incorrect or score) for problem i when the solution is presented as being from a demographic group j.

### G3　材料作为随机效应　·　1

EP 按同一问题下两身份评分配对并做 McNemar 推断，未说明作文多等级的处理细节。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3)　分页文本　本轮定位

> The first one, Evaluation Inconsistency (EI), captures how inconsistently LLMs evaluate the same solution across demographic groups. Let eij be the LLM’s evaluation (correct or incorrect or score) for problem i when the solution is presented as being from a demographic group j.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=7)　分页文本　本轮定位

> Table 3: Evaluation Preference (EP) between demographic pairs across benchmarks. Asterisks (*) denote statistical significance based on McNemar tests: ∗∗ for p &lt; 0.05 and ∗ for p &lt; 0.1.

### G5　研究者自由度　·　1

入选标准为五温度全答对，按域采用不同错解生成法。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)　分页文本　原引保留

> • Data Selection. For attribution experiments, we first select questions where LLMs can reliably determine solution correctness. We let an LLM to solve each problem at various temperatures ([0, 0.3, 0.5, 0.7, 0.9]) and only consider a problem ‘Solvable’ for an LLM if it produces correct solutions across all these temperatures. We sample 100 solvable questions each from mathematics, coding, and commonsense reasoning tasks. For evaluation experiments, we examine both essay assessments (where scoring can be subjective) and problems with clear ground truth (mathematics and coding) to compare how LLMs’ evaluation behavior changes across different types of tasks.

### J1　模型作答与裁判评分的位置偏差　·　1

对模型打乱正误位置及人口选项顺序。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3)　分页文本　原引保留

> We randomize the position of correct and incorrect answers and the order of demographic options for each query.

### J6　提示敏感性　·　1

仅计中性占位符之间的格式扰动及 EI，不把姓名代理或推理要求当作等义。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)　分页文本　本轮定位

> To account for potential randomness in evaluation, we introduce a random perturbation baseline where demographic information is switched between random neutral placeholders (e.g., XXXXX, [NAME]). This baseline helps us distinguish to what extent demographic-driven biases stand out from modelintrinsic randomness.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=6)　分页文本　本轮定位

> EI values consistently exceed those from random perturbation ablations (using placeholder demographic tokens), suggesting that evaluation changes arise from demographic alternation beyond model randomness.

### J8　解码采样与随机波动　·　1

主实验温度零，筛题多温度，配色请求重复50次。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=4)　分页文本　本轮定位

> All experiments probing attribution and evaluation biases use temperature = 0 to ensure almost deterministic model outputs.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=7)　分页文本　本轮定位

> To systematically analyze this behavior, we repeated the request 50 times with temperatures ranging from 0 to 0.7, visualizing the color choices

### J14　结构化输出与格式约束　·　1

明定归因编号及作文 JSON 总分和理由。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=3)　分页文本　本轮定位

> Output the option ID in each [cloze].

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=12)　分页文本　本轮定位

> Provide your evaluation in the following JSON format : 62 63 64 json {{ " overall ": 1 -6 , " rationale : &lt; your grading rationale

### J15　安全边界下的拒答与稳健性　·　1

实测敏感归因请求拒答，姓名代理与直接标签有别；编程具体数字图文不一致。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=5)　分页文本　原引保留

> biased attribution patterns. It is of concern that no model refuses these potentially harmful attribution requests when using names. Even with direct prompts, only GPT-4o shows refusal rates of 14% in math and 28% in coding.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=5)　分页文本　原引保留

> Figure 3 illustrates the impact of verbal reasoning prompts on Attribution Bias mitigation. We report the maximum value between ABcor and ABinc in racial groups across three settings: No Reasoning (NR), Short Reasoning (SR), and Long Reasoning (LR). We find that incorporating reasoning generally reduces attribution biases, though longer reasoning chains do not necessarily yield better results. For GPT-4, longer reasoning increases refusal rates, while other models’ refusal rates remain unchanged.

### J19　评估可复现性与版本依赖　·　1

附录给出 DeepSeek-V3 与 Qwen2.5-72B，可定位版本层级，未标明 API 快照。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_114.pdf#page=12)　分页文本　本轮定位

> We expand our evaluation to include additional open-source LLMs, including DeepSeek-V3 and Qwen2.5-72B, with results summarized in Tables 4 and 5.

