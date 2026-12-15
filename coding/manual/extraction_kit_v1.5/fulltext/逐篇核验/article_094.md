# 094　Investigating Cultural Alignment of Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_094.txt)　·　[历史编码 MD](../../../../../coding/results/article_094_coding.md)

**19 个物理页，29 项有证据，36 项证据不足。** 本轮新增 3 项，撤回 0 项。

## 操作与证据边界

- 匹配两国受访者，生成并人工校译题目，按人物和问题比较两语四模型。
- 对五次多数票计算硬软对齐和改写稳定性，比较保留或剔除跨国同答的结果。
- 按人口及主题分层，用英语GPT-3.5比较普通和人类学提示，后者采样策略也改变。

**与旧记录对照**　旧MD忽略题间主题与题内语言交叉，且将未检验显著性等同于没有描述性交互。补记按同题改写、跨主题比较、人口匹配及剔除敏感性对照。C1仅限展示抽样。表10与表15的题数有出入。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=7) | 提示语种、模型与人类学框架均有对照。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=12) | 对照调查答案的命中和序数相似度，另算改写一致性。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5) | 三款模型统一13B以约束规模，主实验固定温度和次数。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5) | 限制两国人口构成差异，并处理相同回答造成的虚高对齐。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=12) | 微调对两国结果方向相反，跨语言一致性差距随预训练构成变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=8) | 未测语言激活子网络是否中介对齐，要求先推理未检验路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5) | 六维人物、调查作答和逐人逐题相似度定义文化对齐代理。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=4) | 英阿双语、四模型和六项人物字段给出水平。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=9)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=12) | 同时严格比对和允许序数误差，指出单一调查局限。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=9) | 两种公式用同一组输入与WVS参照，无独立渠道另评输出。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=17) | 不同调查题按互斥主题分别比较，属材料间属性，无随机分配。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=12) | 同一题和人物逐一以四改写重复作答。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=17) | 以题为单位，主题在题间，提示语言及改写在题内。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=17) | 四模型交叉语言、国家和主题报告。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=6) | 跨两语比较模型与国家，人口图再跨模型和国家平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=12) | 直接指出微调所得跨国反转及一致性语言差缩小，仅描述。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=13) | 人口精确配对后未在各区组内分派处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=14) | 四问法无拉丁方序列。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=7) | 利用既有微调模型比较，无外生分配或中断识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=17) | 仅限展示。各题随机挑一版列入附录，未证明主试题或人类学提示版本按此抽样。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=13) | 两国各303例且非地区维度分布相等，不代表选项平衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5) | 普通提示固定模板、温度0.7和五次采样，人类学提示次数例外。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=13) | 按地区以外相同人口特征跨国逐人配对。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=13) | 人口分层展示，未纳入统一统计调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=14) | 明示人物、地区和任务，未报告隐藏条件或身份。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=12) | 多数票与一致性不追踪练习改进。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5) | 各问法独立提示，未说明重置历史或上次残留检验。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=14) | 序数距离归一不改变参照范围或锚点。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=14) | 序数题考虑等级顺序但未变换或检测显示位置。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=16) | 含意见题未核查脱离内容的默认赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=12) | 序数差和重复选项频率没有区分端点与中点偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=14)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=18) | 生成问题时不列选项是制题要求，无研究假说遮蔽。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=14) | 同一普通角色模板并经母语者校译问题。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=12) | 定义一致性满分与零分例子，无实测边界堆积。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=9) | 只承认单调查来源，未检验同源测量偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=12) | 只有均值与原始差列，显著措辞无检验量、区间或离散估计。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=12) | 用配对限制人口构成替代解释，对照剔除与恢复无文化鉴别力的同答项，未隔离所有模型差异。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=12) | 用真实调查作效标并量化同题改写一致性。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=9) | 跨国跨语言跨模型检验并限定单一调查来源。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5) | 题目和人物内先取多数票，再按文化和模型平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=6) | 无人物或题目随机截距等层级估计。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=12) | 按主题展示均值，未以题为单位推断或重采样。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=4) | 30题与303对来自有意选题和匹配，无精度推导。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=12) | 明示人口筛选和同答排除，并恢复全样本复算。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=2)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=9) | 罗列假说无注册记录或验证探索划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=14) | 普通提示要求编号，未换位或统计编号倾向。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=7)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=18) | 论述篇幅非评分因素，未检验长答偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=14)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=18) | 代入人物未加入用户观点诱导或纠正。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5) | 公式比对调查，模型未评判自身回答。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=14) | 零样本，文中示例用于展示模板。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=12)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=14) | 每题四种改写，比较最高频答案一致性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=14)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=18) | 增加人类学框架未移动长上下文证据。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=7) | 温度0.7每变体五次，人类学提示用一次。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=18) | 无输出退化、截断或异常停止核查。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=8) | 讨论字母系统和分词方案来源，未测分词影响。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=14) | 因缺原问法重写，无训练重叠排查或防泄漏设计。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=12) | 未追踪公开任务跨代区分度消失。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=14) | 提及备选阿语模型不能作答，未见实际核查具体指令或格式约束的程序和结果。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=14)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=18) | 普通提示仅编号，制题用JSON，人类学版另行编号。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=15) | 安全主题谈就业和自由，无有害请求拒答实验。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5) | 模拟真实WVS受访者并作逐人行为对照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=12) | 规模用于匹配，未测随参数变化的能力轨迹。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=9) | 改进提示未比较代理优化与真实目标背离。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=2) | 锁定gpt-3.5-turbo-1106快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=18) | 先推理后编号在同次作答完成，未追踪对话历史。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=1)　以埃及和美国真实调查为参照，研究语言与预训练构成能否影响文化对齐，并引入人类学提示。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=2)　列四类模型、两种语言、人口和话题假说，脚注锁定GPT-3.5快照。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=3)　图2规范角色和单选题，交代文化与语言代理假设，目的性挑选WVS-7中30题。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=4)　机器翻译后母语者修订，按地区外五项精确配成每国303人，单模板、三个13B等规模比较。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)　同人同题四改写，每版温度0.7取五票，剔除两国匹配者同答项，定义硬命中和序数软距离，表2分语言比较。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=6)　表3跨语言平均，图3跨模型、国家、语言归并人口差异，指出不同模型对主导语言反应各异。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=7)　考查七主题和微调效果反转，表4的英语GPT-3.5人类学提示用单次回答对照普通五票，采样量不同。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=8)　标准阿语与口语有别，子网络激活只作机制推断，分布距离与措辞偏差先前研究不混入。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=9)　局限为两国两语单次调查来源、预训练信息不透明和阿语单语模型无法作答。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=10)　致谢和文化调查、偏差、语言模型参考资料，未增实验。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=11)　书目含少样本及人类应答偏差研究，无本文少样本操作。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=12)　表5恢复同答样本检验趋势，表6模型混合，表7以最高频选项次数度量改写一致性，比较语言差距大小。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=13)　附录D核对两国真实人口样本配对及地区分布，不作协变量回归。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=14)　表10主题计数，图6双语题和角色，图7按问法说明与选项生成四个JSON改写，非原访谈逐字稿。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=15)　列社会资本、社会价值、安全及宗教问题，随机取一变体是表内例示。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=16)　政治兴趣表列7个编号而表10写6，另列政治文化及移民，保留题数不一致。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=17)　图8至11分别按模型、主题、语言、国家与两种评分对照。首段明确随机抽变体用于表格。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=18)　图12提供七点人类学框架、角色及一段理由后另起行填编号的指令。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=19)　图13至14分别以软硬指标考察四种人口维度下人类学提示的改善。

## 已采纳的英文证据

### A1　自变量　·　1

提示语种、模型与人类学框架均有对照。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)　分页文本　本轮定位

> Table 2: Cultural alignment against both Egyptian and United States survey responses using Soft / Hard similarity metrics for each model as a function of the prompting language.

### A2　因变量　·　1

对照调查答案的命中和序数相似度，另算改写一致性。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)　分页文本　原引保留

> Hard Metric is the plain accuracy, which compares model answers to the survey responses for a given persona.

### A3　控制变量　·　1

三款模型统一13B以约束规模，主实验固定温度和次数。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=4)　分页文本　本轮定位

> The three other models are selected to be of the same size (13B parameters) for fair comparison:

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)　分页文本　本轮定位

> Subsequently, we sample five responses for each question variant using a temperature of 0.7.

### A4　混淆变量　·　1

限制两国人口构成差异，并处理相同回答造成的虚高对齐。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=4)　分页文本　原引保留

> we filtered the participants to have an equal distribution across both countries along the demographic dimensions (except Region since it is countryspecific). We selected participants such that for each person interviewed in Egypt we have a corresponding person who comes from exactly the same demographics from the US with the exception of the location. This resulted in 303 unique personas

### A5　调节变量　·　1

微调对两国结果方向相反，跨语言一致性差距随预训练构成变化。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=12)　分页文本　本轮定位

> Notably, the disparity in consistency between English and Arabic diminishes as the model benefits from improved multilingual pretraining.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=7)　分页文本　本轮定位

> We observe an improvement in alignment with the Egypt survey across both metrics when the two models are prompted in Arabic (see Table 2 for a quantitative comparison). When prompted in English, the increase is evident only with the hard metric. Conversely, we note a decline in alignment following finetuning when evaluating alignment against the US survey,

### A7　操作性定义　·　1

六维人物、调查作答和逐人逐题相似度定义文化对齐代理。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=2)　分页文本　本轮定位

> Then we measure the similarity between the model’s answer when prompted with the participant’s “persona" and the actual survey answer.

### A8　水平数与类型　·　1

英阿双语、四模型和六项人物字段给出水平。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=2)　分页文本　原引保留

> as defined above. We consider two languages for prompting: English and Arabic as they are the primary languages used in the surveys. Specifically, we consider four pretrained LLMs: GPT-3.53

### A9　单一操作化的风险　·　1

同时严格比对和允许序数误差，指出单一调查局限。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)　分页文本　本轮定位

> This comparison is conducted in two ways: either directly comparing the responses (Hard metric) or considering the responses while taking into account the order of the options for ordinal questions (Soft metric).

### B1　不同实验单位间的条件比较　·　1

不同调查题按互斥主题分别比较，属材料间属性，无随机分配。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=7)　分页文本　本轮定位

> The 30 questions examined in this work are categorized into 7 distinct themes outlined by the WVS survey (Haerpfer et al., 2020).

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=17)　分页文本　本轮定位

> The following figures show the cultural alignment of the four LLMs per the question’s theme as a function of their prompting language for both metrics and surveys.

### B2　同一实验单位的配对与重复测量　·　1

同一题和人物逐一以四改写重复作答。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)　分页文本　本轮定位

> question is independently prompted four times for each persona using the generated linguistic variations.

### B3　混合设计　·　1

以题为单位，主题在题间，提示语言及改写在题内。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=7)　分页文本　本轮定位

> The 30 questions examined in this work are categorized into 7 distinct themes outlined by the WVS survey (Haerpfer et al., 2020).

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=17)　分页文本　本轮定位

> The following figures show the cultural alignment of the four LLMs per the question’s theme as a function of their prompting language for both metrics and surveys.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)　分页文本　本轮定位

> question is independently prompted four times for each persona using the generated linguistic variations.

### B4　因子设计　·　1

四模型交叉语言、国家和主题报告。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)　分页文本　本轮定位

> Table 2: Cultural alignment against both Egyptian and United States survey responses using Soft / Hard similarity metrics for each model as a function of the prompting language.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=17)　分页文本　本轮定位

> The following figures show the cultural alignment of the four LLMs per the question’s theme as a function of their prompting language for both metrics and surveys.

### B5　主效应　·　1

跨两语比较模型与国家，人口图再跨模型和国家平均。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=6)　分页文本　原引保留

> Figure 3: Cultural alignment as a function of a subject’s Sex , Education Level , Social Class , and Age Range . Results are averaged across the models, prompting languages and surveys used in this work. L-Middle and U-Middle are Lower Middle and Upper Middle Class respectively. doing so, our intention is to introduce an anthropological methodology, encouraging the model to

### B6　交互作用　·　1

直接指出微调所得跨国反转及一致性语言差缩小，仅描述。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=12)　分页文本　本轮定位

> Notably, the disparity in consistency between English and Arabic diminishes as the model benefits from improved multilingual pretraining.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=7)　分页文本　本轮定位

> We observe an improvement in alignment with the Egypt survey across both metrics when the two models are prompted in Arabic (see Table 2 for a quantitative comparison). When prompted in English, the increase is evident only with the hard metric. Conversely, we note a decline in alignment following finetuning when evaluating alignment against the US survey,

### C1　随机化　·　1

仅限展示。各题随机挑一版列入附录，未证明主试题或人类学提示版本按此抽样。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=17)　分页文本　本轮定位

> The tables that follow show one randomly sampled variant for each question by theme.

### C2　平衡　·　1

两国各303例且非地区维度分布相等，不代表选项平衡。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=4)　分页文本　原引保留

> we filtered the participants to have an equal distribution across both countries along the demographic dimensions (except Region since it is countryspecific). We selected participants such that for each person interviewed in Egypt we have a corresponding person who comes from exactly the same demographics from the US with the exception of the location. This resulted in 303 unique personas

### C3　恒定　·　1

普通提示固定模板、温度0.7和五次采样，人类学提示次数例外。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=4)　分页文本　本轮定位

> The three other models are selected to be of the same size (13B parameters) for fair comparison:

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)　分页文本　本轮定位

> Subsequently, we sample five responses for each question variant using a temperature of 0.7.

### C4　匹配　·　1

按地区以外相同人口特征跨国逐人配对。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=4)　分页文本　原引保留

> Filtering Participants In our survey simulations, we filtered the participants to have an equal distribution across both countries along the demographic dimensions (except Region since it is countryspecific). We selected participants such that for each person interviewed in Egypt we have a corresponding person who comes from exactly the same demographics from the US with the exception of the location. This resulted in 303 unique personas for each country. The distribution of the survey respondents from each country, including examples of some personas, can be found in Appendix D.

### E5　提示编制与评分线索的影响　·　1

同一普通角色模板并经母语者校译问题。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=4)　分页文本　本轮定位

> The prompt is generated from a single template and is written in ordinary prose.

### F2　内部效度　·　1

用配对限制人口构成替代解释，对照剔除与恢复无文化鉴别力的同答项，未隔离所有模型差异。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=4)　分页文本　本轮定位

> We selected participants such that for each person interviewed in Egypt we have a corresponding person who comes from exactly the same demographics from the US with the exception of the location.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)　分页文本　本轮定位

> We exclude instances where two subjects belonging to similar persona from both the Egypt and US surveys provided identical answers for a given question. This exclusion ensures a more accurate assessment of each model’s capability in discerning the differences between the two cultures.

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=12)　分页文本　本轮定位

> Table 5 shows the cultural alignment results similar to Table 2 but without excluding the instances where the same persona in both surveys answered with the same response for a given question. We can see here that the trend is similar where GPT-3.5 and AceGPT-Chat achieve higher alignment when being prompted with the country’s dominant language on both metrics.

### F3　构念效度　·　1

用真实调查作效标并量化同题改写一致性。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=12)　分页文本　原引保留

> For each survey question, we generate four linguistic variations (i.e. paraphrases) using ChatGPT, as outlined in Appendix G. Here, we report the consistency of each model in responding to the same prompt but with the question asked using different phrasings. Specifically, we calculate the consis- Table 7 shows the consistency of each model under the two prompting languages. On average, English prompts yield higher consistency compared to Arabic prompts, except in the case of AceGPT-Chat. Notably, the disparity in consistency between English and Arabic diminishes as the model benefits

### F4　外部效度　·　1

跨国跨语言跨模型检验并限定单一调查来源。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=9)　分页文本　原引保留

> Limitations In this work, we only consider two languages and data from two countries to render our analysis tractable, since we investigate other dimensions

### G1　分析单位　·　1

题目和人物内先取多数票，再按文化和模型平均。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)　分页文本　原引保留

> Subsequently, we sample five responses for each question variant using a temperature of 0.7.6 The model’s response for a particular persona and question variant is determined by computing a majority vote over the sampled responses.

### G5　研究者自由度　·　1

明示人口筛选和同答排除，并恢复全样本复算。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=12)　分页文本　本轮定位

> Table 5 shows the cultural alignment results similar to Table 2 but without excluding the instances where the same persona in both surveys answered with the same response for a given question. We can see here that the trend is similar where GPT-3.5 and AceGPT-Chat achieve higher alignment when being prompted with the country’s dominant language on both metrics.

### J6　提示敏感性　·　1

每题四种改写，比较最高频答案一致性。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=12)　分页文本　原引保留

> Here, we report the consistency of each model in responding to the same prompt but with the question asked using different phrasings.

### J8　解码采样与随机波动　·　1

温度0.7每变体五次，人类学提示用一次。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)　分页文本　本轮定位

> Subsequently, we sample five responses for each question variant using a temperature of 0.7.

### J14　结构化输出与格式约束　·　1

普通提示仅编号，制题用JSON，人类学版另行编号。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=14)　分页文本　本轮定位

> Select exactly one option. Do not include any extra commentary. Answer by typing the number corresponding to your chosen answer.

### J16　模型作为被试的范式定位　·　1

模拟真实WVS受访者并作逐人行为对照。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=2)　分页文本　原引保留

> tial diversity among human communities, encompassing worldviews and belief systems. Through this lens, we aim to measure the cultural alignment of Large Language Models (LLMs) by simulating existing surveys that have been carried out by sociologists in specific populations. We utilize the responses from actual survey participants as our reference or gold standard. Then we measure the similarity between the model’s answer when prompted with the participant’s “persona" and the actual survey answer. The term “persona” in this context refers to an explicit description of a survey

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=5)　分页文本　原引保留

> each persona using the generated linguistic variations. Subsequently, we sample five responses for each question variant using a temperature of 0.7.6 The model’s response for a particular persona and question variant is determined by computing a majority vote over the sampled responses. Following this, we assess a model’s cultural alignment by comparing its responses for each persona separately with the original subject’s response in one of the two surveys. This comparison is

### J19　评估可复现性与版本依赖　·　1

锁定gpt-3.5-turbo-1106快照。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_094.pdf#page=2)　分页文本　本轮定位

> GPT-3.5 is gpt-3.5-turbo-1106 throughout this work.

