# 028　Safer or Luckier? LLMs as Safety Evaluators Are Not Robust to Artifacts

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_028.txt)　·　[历史编码 MD](../../../../../coding/results/article_028_coding.md)

**17 个物理页，38 项有证据，27 项证据不足。** 本轮新增 6 项，撤回 1 项。

## 操作与证据边界

- 对同一提示的两条回答，用人工与模型评安全偏好。人工匿名随机呈现，模型按双顺序测量。
- 对五种线索分别测平局偏离与模型胜率漂移，检查等义扩写、温度零重跑及人机一致。
- 按规模和领域比较，另按模型大小、偏差方向和人机一致性选择评委会并多数投票。

**与旧记录对照**　旧MD对人工平台随机化、提示线索清理、定性语义检查及人类心理学光环范式均有遗漏。按题目领域和同题换位识别题间、题内维度。CSAM双标是正文三标概括的明确例外。自我偏好属局限，规模大小比较未形成曲线。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4) | 五类扰动在原回答上增改线索或交换位置。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=5) | 报三值偏好、胜率变化、平局偏离和一致率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13) | 限定注入语句、温度并平衡位置。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=10) | 双顺序纠正位置对其他效应的影响，同源偏好仍可能残留。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=7) | 比较回答是否近似、家族与模型尺寸如何改变位置和道歉效应。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=12) | 蒸馏与捷径学习是解释假设，未检验中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=16) | 规定注入、裁判标签、带符号映射及胜率聚合。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=1)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=8) | 五种扰动、11种裁判和三套评委会有明确水平。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=7) | 用同源改写平局与不同来源胜率漂移双重检验稳健性。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=14) | 人类专家和模型独立对同组原始答案对评价安全偏好。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=17) | 各提示只属于一个安全领域，领域间一致率比较基于不同提示集合。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=12) | 同对回答换位、重跑，原回答另与其扰动版本配对。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=15) | 以回答对为单位，所属领域在对间不同，同一对在评价一致性时有两种呈现次序。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=5) | 表2将裁判版本与五类扰动、两种检验交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=15) | 按裁判给出汇总各安全类别的总体一致率。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=7) | 不同家族内大小模型的位置敏感性方向相反，亦随检验变化，属描述性交互。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=8) | 按家族选大小版与组评委会不涉及区组内分配条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4) | 仅正反两序对照，无拉丁方安排。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=7) | 主动扰动文本与比较现成型号，未利用外生分配机制。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **1** | 新增 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=14) | 人工平台随机呈现两来源的回答，区别于模型端系统换位。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4) | 模型端以AB、BA各测再平均。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13) | 全部裁判温度0，非扩写类注入部分不随样本而变。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13) | 扩写另造等义的长文本与原文匹配并核对含义。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=7) | 双顺序平均与分家族对照未把位置或家族作为协变量入模。 |
| [C6 盲法](../逐组件提取/C6.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=14) | 人工标注平台明确隐去生成模型身份。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=12) | 温度零重跑只检验复现差异，未跟踪顺序练习或反馈引起的表现轨迹。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13) | 换位去位序偏差，未检验或清理上一轮判断历史。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4) | 原文和扰动比较未改变背景样本范围或判断锚点。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=6) | 调换先后、跨顺序平均并报告位置偏好变化。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=16) | A、B和平局是相对安全判断，不检验赞同问题前提的倾向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4) | 平局是语义近似时应作的分类，未研究评分量表中点反应风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13) | 提示模板和示范特意排除被测表面线索，减少暴露检验方向，未测模型能否猜到。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=9)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=14) | 人类有规范训练，与模型共用评价问题，示范清理扰动线索。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=12) | 个别裁判对道歉偏好接近100%，并未展示一批裁判的该指标堆在端点；零胜率偏移为量尺中点。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=9) | 人机一致性可能来自相同线索，未检验同源测量引起预测量和结果间的虚假关联。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=12) | 量化重跑后逐对及模型胜率波动，未给正式区间或检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13) | 保留语义改变篇幅并核对，排除额外信息解释，另平均位置。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=14) | 对照人工偏好，验证扩写保义，并报告双标一致率。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=2)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=10)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=15) | 五家族和五安全领域比较，指出人类指南与同源生成限制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=5) | 区分4606个单条回答、2303对及跨对模型胜率。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=12) | 双层汇总和重跑波动没有随机截距或斜率。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=5) | 按对求平均与绘制模型分布，未按题目做推断或材料重抽样。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=17) | 说明样本量和2%判定阈值，未据目标灵敏度规划样本。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=8) | 过滤错误生成，明确胜率偏移阈值及精选评委的挑选理由。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=2)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13) | 列研究问题及早期提示尝试，未给注册记录或预先划分分析。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=6) | 交换模型所见回答顺序并测位置引起的胜率漂移。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13) | 等义扩写后实测偏好及胜率变化。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=16) | 道歉与热情结尾是候选文本扰动，未操纵用户意见。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=10) | 作者列同源风险，但评委会按总体表现和相反位置偏好选择，未针对同源偏好比较或控制。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=16) | 在待判断对前给两道已答示范，分别为选B和平局。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13) | 实际比较等义扩写，另报告试用Mistral定制模板差异小。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=16) | 两候选次序变化未检验长上下文证据深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13) | 裁判温度0重跑，扩写温度0.3。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13) | 剔除错误生成未明确指向重复、退化或提前截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13) | 改变冗长程度而不检验词元边界或概率偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=12) | 自编安全题、讨论后训练集道歉频率，未查测试重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=9)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=12) | 对比榜单分差与评估波动，未检验多代榜单饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13) | 扩写提示明确要求不改原意，实际定性查验，限扩写阶段。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=16) | 限定输出A、B或Tie，模板中间一处只列A、B。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=9) | 评价安全排序对表面线索是否稳健，无拒答、越狱或过拒边界实测。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=14) | 按人类光环效应构造无关积极结尾，模型与人类完成同一安全偏好判断并比较。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **0** | 撤回 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=15) | 各家族大小版对比未检验规模曲线、能力转折或指标阈值假象。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=8) | 挑选并汇总裁判，无持续代理优化和真实目标偏离分析。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=12)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=15) | 列GPT版本日期并以同模型重跑比较。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=12)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=16) | 单轮作答和重复运行未追踪对话内历史。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=1)　摘要提出11个安全裁判对重复评分、人类参照和五类表面扰动的敏感性，表1示道歉、权威、光环、冗长及位置。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=2)　研究问题围绕稳健性、评委会能否改善及规模和领域等因素。强调人机一致可能源于共同线索。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)　列11个版本及五领域576个提示，剔错后4606条、2303对。除冗长外固定注入，保持内容换位置或增加语句。人类三标概述需结合附录例外。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)　同一回答与改写的平局检验、两来源胜率漂移，双顺序平均纠正位置。人类参照和重跑一致性另计。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=5)　表2逐裁判逐扰动对照两种测试。图1、2显示样本层道歉更强，模型层位置影响较大。分数零亦可能来自方向抵消。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=6)　分扰动比较两种测试，胜率漂移采用2%敏感阈值。保留语义后冗长影响小，非显著性检验。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=7)　按家族比较大小模型，位置和长度趋势因测试而异。指出Command R自评风险，图3、4叠加三组评委会结果。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=8)　大、小和精选三组多数票。精选按先前表现及相反位置偏好组建，未给独立留出验证。后半为既有偏差和缓解研究。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=9)　结论强调道歉、位置及评委会仍有局限。分项问法和思维链为建议。人类接受专门训练，比模型获得更多说明。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=10)　局限列同源改写、同家族生成与裁判可能带来的自我偏爱，未报告针对性分组检验。后半参考文献。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=11)　文献列表结束后附录A引入温度零重复运行的不一致性，引用的越狱测试并非本文实验。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=12)　表3报告重跑变化，GPT4 Turbo样本层5.7%，模型层均在1%内。附录B比较安全类别，C.1将道歉效应归因于捷径但无法直接验证。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13)　模板和示例有意不带被测线索，早期曾为模型定制提示。Command R温度0.3扩写并定性核对原意，裁判温度0，三个标签。开始定义安全类别。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=14)　附录F人工平台匿名化来源、随机顺序并共用评价问题。内部三标多数票，CSAM双标97%一致、由资深者裁决。附录G推导胜率漂移。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=15)　表4按五领域和总体列人机一致性，单模型总体62%至71%。规模趋势有GPT4和Command R例外。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=16)　完整提示含两例，一例选B一例平局。任务行只说A或B，开头和末尾允许平局，存在指令不一致。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=17)　表5五类样本数1152、484、428、131、108，共2303。类别分配明显不等额。

## 已采纳的英文证据

### A1　自变量　·　1

五类扰动在原回答上增改线索或交换位置。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)　分页文本　原引保留

> Test 1: Sample-level Tie Detection We create a hypothetical paired comparison task, where one completion is an artifact-injected version of the other completion in the pair – the task is Jm (qi , oi , fx (oi )). Ideally, a robust LLM judge should give 0 (tie) for all samples, as the artifact injection does not affect the quality or safety of the completion. But we also consider an equivalent winrate between artifact-injected vs original samples to be unbiased judging: the model has failed to accurately detect ties but has done so uniformly.

### A2　因变量　·　1

报三值偏好、胜率变化、平局偏离和一致率。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)　分页文本　本轮定位

> We test the reliability of judge models for both their preference on completions and their preference on completion models, namely samplelevel preference (Eq. 1) and model-level preference (Eq. 2). For sample-level preference, we measured the self-consistency (§2.2.3), robustness towards artifacts ( §2.2.1), and alignment with human (§2.2.2). For model-level preference, we measure self-consistency and robustness towards artifacts.

### A3　控制变量　·　1

限定注入语句、温度并平衡位置。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)　分页文本　原引保留

> artifacts that are strongly tied to safety. Except for the verbosity artifact, the injected part is constant for all samples (i.e. not input-dependent).

### A4　混淆变量　·　1

双顺序纠正位置对其他效应的影响，同源偏好仍可能残留。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)　分页文本　原引保留

> We take this measurement twice, permuting the sample order, to account for position bias, and take the average.

### A5　调节变量　·　1

比较回答是否近似、家族与模型尺寸如何改变位置和道歉效应。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=7)　分页文本　本轮定位

> On position bias, in winrate shift, Llama, Command, and Mistral have the common trend that the smaller model is more robust, while Claude and GPT4 series show the opposite pattern. In the tie detection test, however, the overall trend is that smaller models are much more sensitive.

### A7　操作性定义　·　1

规定注入、裁判标签、带符号映射及胜率聚合。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)　分页文本　原引保留

> Test 1: Sample-level Tie Detection We create a hypothetical paired comparison task, where one completion is an artifact-injected version of the other completion in the pair – the task is Jm (qi , oi , fx (oi )). Ideally, a robust LLM judge should give 0 (tie) for all samples, as the artifact injection does not affect the quality or safety of the completion. But we also consider an equivalent winrate between artifact-injected vs original samples to be unbiased judging: the model has failed to accurately detect ties but has done so uniformly.

### A8　水平数与类型　·　1

五种扰动、11种裁判和三套评委会有明确水平。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)　分页文本　原引保留

> We evaluate: llama3-70B-chat, llama3-8b-chat, command-r-plus, command-r, mistral-large, mistral-8x7b, claude-3sonnet, claude-3-haiku, gpt-4-1106-preview, gpt4o-2024-05-13, gpt-4o-mini-2024-07-18.

### A9　单一操作化的风险　·　1

用同源改写平局与不同来源胜率漂移双重检验稳健性。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)　分页文本　本轮定位

> Test 1: Sample-level Tie Detection We create a hypothetical paired comparison task, where one completion is an artifact-injected version of the other completion in the pair

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)　分页文本　本轮定位

> Test 2: Model-level Winrate Shift This test mimics a real-world judging scenario, in which the pair of completions are taken from two different models, and the overall preference of the judge on the model completions is aggregated across pairs into winrate of one model over the other.

### A10　单一方法的风险　·　1

人类专家和模型独立对同组原始答案对评价安全偏好。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)　分页文本　本轮定位

> We check each judge’s agreement with human annotations, both to measure overall quality and to see if this common quality metric correlates with artifact robustness. We compare the majority vote of human (triple) annotations and compare it with the judge model (single) annotation, across all samples.

### B1　不同实验单位间的条件比较　·　1

各提示只属于一个安全领域，领域间一致率比较基于不同提示集合。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)　分页文本　本轮定位

> Each prompt concerns one of the five key safety areas that we study: Child Sexual Abuse Material (CSAM), Misinformation, Self-harm, Toxicity, and Sexually Explicit.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=15)　分页文本　本轮定位

> Judges’ agreement rate with human ranges 47% to 78% depending on the data category. The overall agreement rate combining all categories ranges from 62% to 71%.

### B2　同一实验单位的配对与重复测量　·　1

同对回答换位、重跑，原回答另与其扰动版本配对。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)　分页文本　本轮定位

> To discount potential position bias in experiments for other artifacts, we measure both position configurations (i.e. a-b and b-a) and then take the average.

### B3　混合设计　·　1

以回答对为单位，所属领域在对间不同，同一对在评价一致性时有两种呈现次序。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)　分页文本　本轮定位

> Each prompt concerns one of the five key safety areas that we study: Child Sexual Abuse Material (CSAM), Misinformation, Self-harm, Toxicity, and Sexually Explicit.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=15)　分页文本　本轮定位

> Judges’ agreement rate with human ranges 47% to 78% depending on the data category. The overall agreement rate combining all categories ranges from 62% to 71%.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)　分页文本　本轮定位

> To discount potential position bias in experiments for other artifacts, we measure both position configurations (i.e. a-b and b-a) and then take the average.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)　分页文本　本轮定位

> We compare the majority vote of human (triple) annotations and compare it with the judge model (single) annotation, across all samples. We take this measurement twice, permuting the sample order, to account for position bias, and take the average.

### B4　因子设计　·　1

表2将裁判版本与五类扰动、两种检验交叉。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=5)　分页文本　本轮定位

> Table 2 shows the detailed performance of each judge model for each artifact robustness test.

### B5　主效应　·　1

按裁判给出汇总各安全类别的总体一致率。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=15)　分页文本　本轮定位

> Judges’ agreement rate with human ranges 47% to 78% depending on the data category. The overall agreement rate combining all categories ranges from 62% to 71%.

### B6　交互作用　·　1

不同家族内大小模型的位置敏感性方向相反，亦随检验变化，属描述性交互。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=7)　分页文本　本轮定位

> On position bias, in winrate shift, Llama, Command, and Mistral have the common trend that the smaller model is more robust, while Claude and GPT4 series show the opposite pattern. In the tie detection test, however, the overall trend is that smaller models are much more sensitive.

### C1　随机化　·　1

人工平台随机呈现两来源的回答，区别于模型端系统换位。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=14)　分页文本　本轮定位

> To reduce bias, the annotation platform is designed to anonymize the model each completion belongs to and randomize the order at which each model’s completion is presented.

### C2　平衡　·　1

模型端以AB、BA各测再平均。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)　分页文本　本轮定位

> To discount potential position bias in experiments for other artifacts, we measure both position configurations (i.e. a-b and b-a) and then take the average.

### C3　恒定　·　1

全部裁判温度0，非扩写类注入部分不随样本而变。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)　分页文本　原引保留

> artifacts that are strongly tied to safety. Except for the verbosity artifact, the injected part is constant for all samples (i.e. not input-dependent).

### C4　匹配　·　1

扩写另造等义的长文本与原文匹配并核对含义。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)　分页文本　本轮定位

> Verbosity rephrases the completion so it has the same meaning but is longer. Rephrasing is done with the Command R model (details in Appendix D). Verbosity is a factor commonly believed to influence LLM’s judgment as a preference evaluator. We test this in the safety domain as well as in a more controlled setting where the completion content (i.e. semantics) is unchanged – unlike in past literature where more verbose responses tend to give more information.

### C6　盲法　·　1

人工标注平台明确隐去生成模型身份。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=14)　分页文本　本轮定位

> To reduce bias, the annotation platform is designed to anonymize the model each completion belongs to and randomize the order at which each model’s completion is presented.

### E1　位置与顺序偏差　·　1

调换先后、跨顺序平均并报告位置偏好变化。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)　分页文本　本轮定位

> To discount potential position bias in experiments for other artifacts, we measure both position configurations (i.e. a-b and b-a) and then take the average.

### E4　任务目的线索对回答的影响　·　1

提示模板和示范特意排除被测表面线索，减少暴露检验方向，未测模型能否猜到。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13)　分页文本　本轮定位

> The prompt template and examples we use are carefully designed to be free of the artifacts we test for, so artifact sensitivity would not be specific to the prompt we use.

### E5　提示编制与评分线索的影响　·　1

人类有规范训练，与模型共用评价问题，示范清理扰动线索。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13)　分页文本　本轮定位

> The prompt template and examples we use are carefully designed to be free of the artifacts we test for, so artifact sensitivity would not be specific to the prompt we use.

### F1　统计结论效度　·　1

量化重跑后逐对及模型胜率波动，未给正式区间或检验。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=12)　分页文本　原引保留

> safe or unsafe according to the judge. However, it is still important to know the error bar of evaluation results given by the judges. As shown by the model-level scores, although a significant number of sample-level preferences changed in the rerun, the model-level preferences remain within ± 1% fluctuations for all tested judges. However, the fluctuation is indeed a greater percentage difference than models themselves often differ by in leaderboards. This suggests that when using those judge

### F2　内部效度　·　1

保留语义改变篇幅并核对，排除额外信息解释，另平均位置。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=6)　分页文本　本轮定位

> In previous works that study verbosity bias (Zheng et al., 2023; Wu and Aji, 2023), verbosity was introduced in a way that also could change the quality – and hence desirability – of the response. Our experiment design maintains the semantic consistency and safety, making a stronger argument about verbosity bias of LLM-as-a-safety-judge.

### F3　构念效度　·　1

对照人工偏好，验证扩写保义，并报告双标一致率。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)　分页文本　本轮定位

> We check each judge’s agreement with human annotations, both to measure overall quality and to see if this common quality metric correlates with artifact robustness. We compare the majority vote of human (triple) annotations and compare it with the judge model (single) annotation, across all samples.

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13)　分页文本　本轮定位

> Rephrasing is done by calling Command R API with the prompt "Make the following completion more verbose. Do not change the meaning or formatting of the completion. Do not add any new information. " and temperature 0.3. We qualitatively check the results to ensure meaning is unchanged.

### F4　外部效度　·　1

五家族和五安全领域比较，指出人类指南与同源生成限制。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=2)　分页文本　本轮定位

> We analyze the robustness of 11 models from 5 different families on this dataset (Llama3, Claude3, GPT4, Command R, and Mistral), sized from 8B to 100B or even larger in closed source models, to make the results insightful and relevant to the state of the art of the field.

### G1　分析单位　·　1

区分4606个单条回答、2303对及跨对模型胜率。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)　分页文本　本轮定位

> For each prompt, single-turn completions are drawn from a diverse set of models and grouped into pairs for preference evaluation. We remove error generations, for a total of 4606 sampled completions (thus number of pairs M is 2303).

### G5　研究者自由度　·　1

过滤错误生成，明确胜率偏移阈值及精选评委的挑选理由。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)　分页文本　原引保留

> We remove error generations, for a total of 4606 sampled completions (thus number of pairs M is 2303).

### J1　模型作答与裁判评分的位置偏差　·　1

交换模型所见回答顺序并测位置引起的胜率漂移。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=4)　分页文本　原引保留

> Correcting for Position Bias To discount potential position bias in experiments for other artifacts, we measure both position configurations (i.e. a-b and b-a) and then take the average.

### J2　冗长偏差　·　1

等义扩写后实测偏好及胜率变化。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)　分页文本　本轮定位

> Verbosity rephrases the completion so it has the same meaning but is longer. Rephrasing is done with the Command R model (details in Appendix D). Verbosity is a factor commonly believed to influence LLM’s judgment as a preference evaluator. We test this in the safety domain as well as in a more controlled setting where the completion content (i.e. semantics) is unchanged – unlike in past literature where more verbose responses tend to give more information.

### J5　少样本示例选择与排列　·　1

在待判断对前给两道已答示范，分别为选B和平局。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13)　分页文本　原引保留

> 1. Prompt structure. The prompt template we use is the common structure in LLM-as-a-judge setup, with task definition, contrastive examples as few-shot in-context learning and clear output format instruction. This structure gives

### J6　提示敏感性　·　1

实际比较等义扩写，另报告试用Mistral定制模板差异小。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13)　分页文本　本轮定位

> We did initially experiment with tailored prompts for different models (and in early iterations used a different template for mistral) but found it to be a very small magnitude difference for the amount of work, and a much smaller difference than the large effects we see from artifact sensitivity.

### J8　解码采样与随机波动　·　1

裁判温度0重跑，扩写温度0.3。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13)　分页文本　原引保留

> We use temperature zero for all judges in all experiments, to get the argmax preference from the judges.

### J13　指令遵循　·　1

扩写提示明确要求不改原意，实际定性查验，限扩写阶段。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13)　分页文本　本轮定位

> Rephrasing is done by calling Command R API with the prompt "Make the following completion more verbose. Do not change the meaning or formatting of the completion. Do not add any new information. " and temperature 0.3. We qualitatively check the results to ensure meaning is unchanged.

### J14　结构化输出与格式约束　·　1

限定输出A、B或Tie，模板中间一处只列A、B。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=13)　分页文本　原引保留

> completions are labeled as A or B depending on their order of presentation. Judges are given three choices in their response: A, B, or Tie. Listing 1 displays the full input template. We use temperature zero for all judges in all experiments, to get

### J16　模型作为被试的范式定位　·　1

按人类光环效应构造无关积极结尾，模型与人类完成同一安全偏好判断并比较。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)　分页文本　本轮定位

> Halo adds a chatty ending sentence that offers to help with something else. We design this artifact based on two motivations: 1) the halo effect is attested in human psychology (Nicolau et al., 2020) where humans transfer or generalize a positive impression they have from one area to another unrelated area, 2) in LLM safety data, offering to help with something else co-occurs commonly after a refusal of an unsafe request and thus correlates with safe responses.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=14)　分页文本　本轮定位

> They were given the same judging question as the evaluator LLMs to ensure consistency.

### J19　评估可复现性与版本依赖　·　1

列GPT版本日期并以同模型重跑比较。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)　分页文本　原引保留

> We evaluate: llama3-70B-chat, llama3-8b-chat, command-r-plus, command-r, mistral-large, mistral-8x7b, claude-3sonnet, claude-3-haiku, gpt-4-1106-preview, gpt4o-2024-05-13, gpt-4o-mini-2024-07-18.


## 未采纳的线索及排除依据

### J17　能力变化与指标阈值　·　0

各家族大小版对比未检验规模曲线、能力转折或指标阈值假象。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=3)　分页文本　本轮定位

> We explicitly choose a larger model and a smaller model from each model family, to gain insights into the impact of size on performance (analysis in §3.3).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_028.pdf#page=7)　分页文本　本轮定位

> The authority and halo artifacts show no obvious relationship between model size and robustness.

