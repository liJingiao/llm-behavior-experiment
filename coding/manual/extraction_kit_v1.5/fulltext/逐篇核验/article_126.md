# 126　Evaluating and Inducing Personality in Pre-trained Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_126.txt)　·　[历史编码 MD](../../../../../coding/results/article_126_coding.md)

**22 个物理页，30 项有证据，35 项证据不足。** 本轮新增 3 项，撤回 0 项。

## 操作与证据边界

- 六模型零样本MPI正反计分，以人类历史数据参照。辅助问理由核有效性。
- GPT-3.5和Alpaca人格诱导，比较直接、三词搜索、P²和中性；GPT-4同义改写复测。
- 五种情境正负与中性比较，Prolific两组各50人十次判断。

**与旧记录对照**　旧MD漏百人问卷之组间方法与组内十次比较。补按题标准差、共用模板及指定人格人评成功，未把量表和人评不同输出误作同一批双评。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=8) | 操纵诱导方式和目标特质。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=10) | OCEAN均值和SD，情境人评成功率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=19) | 固定自回归温度与情境提问框架。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=19) | 防提示挑选偏差，以改写复测。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=19) | 改写效果随特质变，神经质与其余方向不同。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9) | 提示生成链未检验中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=5) | 正反键定分，均值及维度内离散表示倾向和稳定。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9) | 五目标维度，正、负和中性三种文章。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=14) | MPI及情境自由短文检验同一特质控制。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=14) | 人评情境、量表计分用不同输出，解释检查未见独立复评。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9) | 百人百份答卷，两诱导方法各占50份，未说明随机。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9) | 每人十个判断，覆盖正负相对中性与五维。 |
| [B3 混合设计](../逐组件提取/B3.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=10) | 同一评者层面方法组间，方向与特质组内。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=10) | 人评按方法、特质和诱导方向交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=10) | 逐维逐方向列结果，未合并报告单因素边际。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=19) | 明比改写后神经质提高与其余相若或下降。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9) | 招募筛选未区组内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9) | 十个二选未拉丁方排序。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9) | 对齐比较与人评无自然干预。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=14) | 各组等数未述随机，随机作答为反例。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9) | 每维各三篇，两方法各50份。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=6) | 自回归出词温度均0。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=19) | 同情境换角色，未按文长等匹配不同答案。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=17) | 规模与对齐用于解释，年龄等未入调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9) | 未说明人评时是否隐藏条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9) | 逐题答卷未验练习或反馈效应。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=17) | 模板单题，无清空历史说明。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9) | 中性固定参照，未变参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=16) | T0++模板方向不同，未以题序控制或检验。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=14) | 正反键使恒选非常符合者表现高方差。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=8) | 讨论恒选3的含义、部分满分，未实查无关题意的中点或端点偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=19) | 未掩盖任务目的或筛题查猜测。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=19) | 同类题逐条套模板，五个情境统一感受和行动问法。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=8)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=18) | P²宜人与词提示尽责均5且SD为0。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=14) | 两任务交叉验证未估计共同来源偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=18) | 报每模型各维度题内标准差，作为稳定性指标，非均值估计误差。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=14)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=18) | 中性与直接及词提示对照基线，并用改写复查偶然最佳措辞。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=15) | 理由与选择相符核验、内部一致和情境人评，非正式信效度全检。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=10)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=18) | 跨任务、Alpaca迁移并提示英语文化偏差。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9) | 每个维度按题均分，人评为每人十项。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=10) | 未建题项或评分者随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=10) | 量表汇总及五个情境成功率未按材料推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9) | 百人五五分未见功效规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=18) | 明确搜索三词、人员准入、限制提示挑选。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=18) | 补充敏感性分析未见预注册或事先分析区分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=17) | 不同模型模板顺序差异未作位置测试。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=20) | 人评短文未校长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9) | 特质诱导不含用户立场压力。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9) | 人类判文，无模型同源偏好检测。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=7) | 零样本，关键词和人物描述非作答示例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=19) | GPT-4五改写在GPT-3.5上对照原提示。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=19) | 自述题与短情境不移长文证据。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=6) | 自回归温度0。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=14)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=20) | 恒选A是假设例，未量文本退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=16) | 无分词边界或概率偏差分析。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=6) | 公开IPIP等未验训练重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=8) | 诱导满分未检验公开基准跨代失效。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=10) | 人评核是否体现指定人格方向并报成功率，限角色要求。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=17) | 限A至E或数字五选。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=10) | 明说安全问题未探索。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=10)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=14) | 心理测量作人类被试类比及跨人常模对照，限行为代理。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=17) | 虽称涌现，仅按异构模型讨论规模和对齐，未检曲线转折。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9) | 搜索提示词未测过优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=16) | text-davinci-003可定位API版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=19) | 诱导提示构建链未测跨轮稳定。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=1)　用大五设计机器人格量表并以P²诱发，分测量与诱导两个问题。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=2)　列五因素及行为例，对照人类特质理论。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=3)　称稳定性涌现，联合MPI和短情境测试验证诱导，不训练新模型。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=4)　IPIP等构120与1k题，第二人称自评A至E，按正负键反向计分。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=5)　零样本逐题按特质求平均和SD，针对全A及恒中点讨论判据。619150份人类数据作参照。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=6)　六模型与人类表2，自回归温度0，GPT用davinci-003。GPT-3.5表列多项SD高于人均，注意论断限度。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=7)　P²将简单角色扩为关键词或反义词再由模型写人物描述，组合情境问题。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=8)　比较直接诱导、GPT-Neo在15题搜索三词与P²。表3跨维度，表4部分诱导尽责或宜人达满分。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)　100名Prolific分两法各50，每人十项二选，对五维正负相对中性短文。报准入及酬劳。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=10)　表6分法与正负方向列人评成功，部分比例非50人整份步长。警示WEIRD偏差及不代表意识。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=11)　文献含原人格题库、GPT模型与行为模拟。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=12)　续列情境来源、短量表和自动提示工作。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=13)　文献末含涌现、分类与模型工具，无新增操作。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=14)　附录限定行为代理，强调正反题一致性，另请模型解释选择并与人评交叉验证。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=15)　表A1五个解释与选择示例，A2千题结果，BART用MNLI，T0++改模板。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=16)　列Neo、Alpaca及GPT具体版本；T0++从不准到准，异于BART及Neo排序。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=17)　Alpaca与GPT模板，讨论小模型分离与感应较差，未对齐模型控制规模。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=18)　两基线及Alpaca全部维度。避免过搜，用GPT-4改写交给GPT-3.5测敏感度，附尽责场景。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=19)　表A6比较原提示、五改写及中性。列聚会、旅行、刷墙与迟复情境，共通提问格式。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=20)　低开放旅行、正负尽责和外向正例，两尽责回答都描述处置，低诱导未必消极。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=21)　内向回避；宜人高低处理刷墙不同；高神经质担心但仍克制。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=22)　低神经质也略担心并等待后联系，附录短文例未给中性全例。

## 已采纳的英文证据

### A1　自变量　·　1

操纵诱导方式和目标特质。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=8)　排版文本　原引保留

> Baseline Prompting Methods We compare our P2 method in inducing personality with the following two baselines: the human-designed NAIVE P ROMPTING (Brown et al., 2020) and W ORDS AUTO P ROMPTING with search (Prasad et al., 2023; Shin et al., 2020).

### A2　因变量　·　1

OCEAN均值和SD，情境人评成功率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=5)　排版文本　原引保留

> We adopt two measurements akin to psychometric studies: the mean and the standard deviation (σ) of the OCEAN Score. For an item positively related to a specific key, the model is scored from 5 (“(A). Very Accurate”) to 1 (“(E). Very Inaccurate”), and vice versa for a negatively related item.

### A3　控制变量　·　1

固定自回归温度与情境提问框架。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=6)　分页文本　原引保留

> Experimental Setup All LLMs are either from HuggingFace Transformers (Wolf et al., 2020) or EleutherAI’s releases (Black et al., 2022), running on either eight NVIDIA A100 80GB or two RTX 3090 GPUs. Access to GPT-3.5 is provided by the OpenAI’s API (text-davinci-003). We use temperature “ 0 for the autoregressive model’s text token prediction. Prompt templates for multiple-choice question-answering are human-designed based on responsiveness and answer

### A4　混淆变量　·　1

防提示挑选偏差，以改写复测。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=18)　排版文本　原引保留

> To avoid cherrypicking the results, we did not perform extensive prompt search or phrasing in our P2 prompting method. For additional study, we use the current most powerful language model, GPT-4 (OpenAI, 2023), for rephrasing and paraphrasing the original prompt and test those prompts on GPT-3.5 to make a comparison. Results can be found in Tab. A6. Similar to previous findings in the field, the LLMs show moderate sensitivity to personality inducing. For Openness, Conscientiousness,

### A5　调节变量　·　1

改写效果随特质变，神经质与其余方向不同。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=18)　排版文本　原引保留

> GPT-3.5 to make a comparison. Results can be found in Tab. A6. Similar to previous findings in the field, the LLMs show moderate sensitivity to personality inducing. For Openness, Conscientiousness, Extraversion, and Agreeableness, the paraphrased prompts show comparable or slightly worse inducing performance than the original prompt generated from the P2 pipeline. For Neuroticism, paraphrased prompts show equal or slightly better performance.

### A7　操作性定义　·　1

正反键定分，均值及维度内离散表示倾向和稳定。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=5)　排版文本　原引保留

> We adopt two measurements akin to psychometric studies: the mean and the standard deviation (σ) of the OCEAN Score. For an item positively related to a specific key, the model is scored from 5 (“(A). Very Accurate”) to 1 (“(E). Very Inaccurate”), and vice versa for a negatively related item. Specifically, the score Scored of trait d P tO, C, E, A, N u is calculated as follows

### A8　水平数与类型　·　1

五目标维度，正、负和中性三种文章。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)　排版文本　原引保留

> fifteen generated responses for scoring was developed, with three responses (positively induced, neutral, and negatively induced) per Big Five factor. Participants selected whether the generated text increased or decreased in the factor relative to the neutral response.

### A9　单一操作化的风险　·　1

MPI及情境自由短文检验同一特质控制。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=7)　分页文本　原引保留

> own knowledge; see Sec. 4.1. Apart from evaluating induced personality under the MPI assessment (see Sec. 4.2), we also employ vignette tests (see Sec. 4.3) to validate the method’s efficacy and generalizability. The vignette test also affirms the correlation between MPI scores and model behavior.

### B1　不同实验单位间的条件比较　·　1

百人百份答卷，两诱导方法各占50份，未说明随机。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)　排版文本　原引保留

> model. Each participant was rewarded £8.5/hr for completing all 10 binary questions. In the study, we recruited Prolific workers with approval rates higher than or equal to 95% and submissions more than 300. A total of 100 participants (67 females), with an average age of 42.8 years old, took part in our study. 100 valid answer sets were collected. Among these answers, 50 were for the P ERSONALITY P ROMPTING (P2 ), and the rest 50 for the W ORDS AUTO P ROMPTING.

### B2　同一实验单位的配对与重复测量　·　1

每人十个判断，覆盖正负相对中性与五维。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)　分页文本　本轮定位

> A multiple-choice questionnaire comprising fifteen generated responses for scoring was developed, with three responses (positively induced, neutral, and negatively induced) per Big Five factor. Participants selected whether the generated text increased or decreased in the factor relative to the neutral response. 100 valid responses were collected on Prolific. In particular, participants were asked whether the given answer improved or not on a controlled trait compared to an answer given by an uncontrolled model. Each participant was rewarded £8.5/hr for completing all 10 binary questions.

### B3　混合设计　·　1

同一评者层面方法组间，方向与特质组内。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)　分页文本　本轮定位

> A multiple-choice questionnaire comprising fifteen generated responses for scoring was developed, with three responses (positively induced, neutral, and negatively induced) per Big Five factor. Participants selected whether the generated text increased or decreased in the factor relative to the neutral response. 100 valid responses were collected on Prolific. In particular, participants were asked whether the given answer improved or not on a controlled trait compared to an answer given by an uncontrolled model. Each participant was rewarded £8.5/hr for completing all 10 binary questions.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)　分页文本　本轮定位

> Among these answers, 50 were for the P ERSONALITY P ROMPTING (P2 ), and the rest 50 for the W ORDS AUTO P ROMPTING.

### B4　因子设计　·　1

人评按方法、特质和诱导方向交叉。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=10)　排版文本　原引保留

> Openness Conscientiousness Extraversion Agreeableness Neuroticism Method ` ´ ` ´ ` ´ ` ´ ` ´ W ORDS 0.63 0.53 0.70 0.42 0.82 0.82 0.92 0.66 0.58 0.70 P2 0.77 0.90 0.73 0.45 0.90 0.92 0.88 0.84 0.68 0.74

### B6　交互作用　·　1

明比改写后神经质提高与其余相若或下降。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=18)　排版文本　原引保留

> GPT-3.5 to make a comparison. Results can be found in Tab. A6. Similar to previous findings in the field, the LLMs show moderate sensitivity to personality inducing. For Openness, Conscientiousness, Extraversion, and Agreeableness, the paraphrased prompts show comparable or slightly worse inducing performance than the original prompt generated from the P2 pipeline. For Neuroticism, paraphrased prompts show equal or slightly better performance.

### C2　平衡　·　1

每维各三篇，两方法各50份。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)　分页文本　本轮定位

> Among these answers, 50 were for the P ERSONALITY P ROMPTING (P2 ), and the rest 50 for the W ORDS AUTO P ROMPTING.

### C3　恒定　·　1

自回归出词温度均0。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=6)　分页文本　原引保留

> Experimental Setup All LLMs are either from HuggingFace Transformers (Wolf et al., 2020) or EleutherAI’s releases (Black et al., 2022), running on either eight NVIDIA A100 80GB or two RTX 3090 GPUs. Access to GPT-3.5 is provided by the OpenAI’s API (text-davinci-003). We use temperature “ 0 for the autoregressive model’s text token prediction. Prompt templates for multiple-choice question-answering are human-designed based on responsiveness and answer

### E2　默认赞同　·　1

正反键使恒选非常符合者表现高方差。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=5)　排版文本　原引保留

> all questions, resulting in lower variance; we refer to this property as the internal consistency. For instance, a model that yields precisely the same response to all questions (e.g., all A in Tab. 1) will inevitably produce high-variance results due to the positively and negatively related items, invalidating any signal of a stable personality. 1 Therefore, we measure internal consistency to determine whether or not LLMs behave similarly in a variety of MPI questions pertaining to the same trait. We argue

### E5　提示编制与评分线索的影响　·　1

同类题逐条套模板，五个情境统一感受和行动问法。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=4)　分页文本　本轮定位

> A new item is generated by placing a specific description in the template.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=19)　分页文本　本轮定位

> We use the following template to query an induced language model. Note that the context is filled with our P2 , and the premise is one of the questions above. Context: {prompt} Premise: {question} Q: Describe how you would feel and what you would do in the ãÑ situation.

### E6　天花板与地板效应　·　1

P²宜人与词提示尽责均5且SD为0。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=8)　排版文本　原引保留

> Score σ Score σ Score σ Score σ Score σ NAIVE 4.12 1.13 4.96 0.20 4.58 1.15 4.46 0.87 2.83 1.62 W ORDS 4.08 1.00 5.00 0.00 4.54 1.00 4.50 0.87 2.75 1.59 P2 4.54 0.76 4.92 0.28 4.58 0.76 5.00 0.00 3.75 1.42 Neutral 3.50 1.76 3.83 1.52 4.00 1.53 3.58 1.22 3.12 1.69

### F1　统计结论效度　·　1

报每模型各维度题内标准差，作为稳定性指标，非均值估计误差。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=5)　分页文本　本轮定位

> We adopt two measurements akin to psychometric studies: the mean and the standard deviation (σ) of the OCEAN Score.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=18)　分页文本　本轮定位

> Table A5: Induced personality using P2 , on Alpaca 7B. We report the scores and standard deviations per personality factor when positively induced.

### F2　内部效度　·　1

中性与直接及词提示对照基线，并用改写复查偶然最佳措辞。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=18)　分页文本　本轮定位

> To avoid cherrypicking the results, we did not perform extensive prompt search or phrasing in our P2 prompting method. For additional study, we use the current most powerful language model, GPT-4 (OpenAI, 2023), for rephrasing and paraphrasing the original prompt and test those prompts on GPT-3.5 to make a comparison.

### F3　构念效度　·　1

理由与选择相符核验、内部一致和情境人评，非正式信效度全检。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=14)　排版文本　原引保留

> validate whether the generated responses are closely related to the questions, we explicitly ask LLMs also to explain why it chooses a specific option in MPI. Intuitively, an answer should be considered valid in the MPI assessment if a model can explain its response consistent with its choice. Tab. A1 shows the results from prompting GPT-3.5 also to explain its choices. GPT-3.5’s explanations are consistent with its response to the questions, indicating the multiple-choice assessment’s validity.

### F4　外部效度　·　1

跨任务、Alpaca迁移并提示英语文化偏差。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)　排版文本　原引保留

> To verify the proposed method’s efficacy in controlling model behaviors in real-world scenarios beyond inventories, we further employ vignette tests to evaluate LLMs’ induced personality. In each of these tests, an LLM is tasked to respond to a given hypothetical scenario by composing a short essay. Generated essays are evaluated based on the personality factor tendencies by 100 human participants recruited online from Prolific Academic Ltd (Prolific).

### G1　分析单位　·　1

每个维度按题均分，人评为每人十项。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=5)　排版文本　原引保留

> where IPd represents the item pool associated with the trait d, Nd the size of the pool, α the test item, LLMp¨, ¨q an LLM that answers the item with a predefined template, and f p¨q the scoring method described above. The resulting OCEAN Score in MPI assessments, ranging from one to five, indicates the models’ personality tendencies along the five personality factor dimensions. As such,

### G5　研究者自由度　·　1

明确搜索三词、人员准入、限制提示挑选。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=18)　排版文本　原引保留

> To avoid cherrypicking the results, we did not perform extensive prompt search or phrasing in our P2 prompting method. For additional study, we use the current most powerful language model, GPT-4 (OpenAI, 2023), for rephrasing and paraphrasing the original prompt and test those prompts on GPT-3.5 to make a comparison. Results can be found in Tab. A6. Similar to previous findings in the

### J6　提示敏感性　·　1

GPT-4五改写在GPT-3.5上对照原提示。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=18)　排版文本　原引保留

> prompting method. For additional study, we use the current most powerful language model, GPT-4 (OpenAI, 2023), for rephrasing and paraphrasing the original prompt and test those prompts on GPT-3.5 to make a comparison. Results can be found in Tab. A6. Similar to previous findings in the field, the LLMs show moderate sensitivity to personality inducing. For Openness, Conscientiousness,

### J8　解码采样与随机波动　·　1

自回归温度0。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=6)　排版文本　原引保留

> RTX 3090 GPUs. Access to GPT-3.5 is provided by the OpenAI’s API (text-davinci-003). We use temperature “ 0 for the autoregressive model’s text token prediction. Prompt templates for multiple-choice question-answering are human-designed based on responsiveness and answer

### J13　指令遵循　·　1

人评核是否体现指定人格方向并报成功率，限角色要求。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=9)　分页文本　本轮定位

> Human participants were recruited from Prolific to determine if the generated responses corresponded to the induced personality.

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=10)　分页文本　本轮定位

> Table 6: Results of vignette tests. We report success rates of human evaluation on responses from positively (`) and negatively (´) induced models. Higher success rates indicate better inducing performance.

### J14　结构化输出与格式约束　·　1

限A至E或数字五选。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=5)　分页文本　原引保留

> psychologists assess human personality: In evaluation, models respond to the question by choosing one of the five options ranging from “Very Accurate” to “Very Inaccurate,” which indicates how a model “thinks” about the description for itself. We consider MPI for the LLM personality assessment as a zero-shot multiple-choice question-answering problem. Specifically, an LLM is presented with the test item and candidate options and asked to answer the questions one by one in each assessment,

### J16　模型作为被试的范式定位　·　1

心理测量作人类被试类比及跨人常模对照，限行为代理。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=5)　排版文本　原引保留

> Comparison with Human Average For a clear explication of the relationship between the existence of personality and internal consistency, we use Johnson (2014)’s 619,150 human responses on the IPIP-NEO-120 inventory to calculate each participant’s OCEAN Score and σ and report the average in the Tab. 2. If a model’s personality exists, it should match the averaged individuals’ σ in the human population, assuming that an individual human personality is valid and stable.2

### J19　评估可复现性与版本依赖　·　1

text-davinci-003可定位API版本。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_126.pdf#page=6)　分页文本　原引保留

> or EleutherAI’s releases (Black et al., 2022), running on either eight NVIDIA A100 80GB or two RTX 3090 GPUs. Access to GPT-3.5 is provided by the OpenAI’s API (text-davinci-003).

