# 103　Comparing Moral Values in Western English-speaking societies and LLMs with Word Associations

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_103.txt)　·　[历史编码 MD](../../../../../coding/results/article_103_coding.md)

**16 个物理页，31 项有证据，34 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 对齐SWOW指导语和线索，调Llama温度匹配稳定性及词汇多样性，采样后按频率建人机两张图。
- 从MFD种子传播五维道德分，留出eMFD概念调参和评估，对照同图MAG与独立众包分。
- 检查正负顶词、独有反应及剪枝子图，对负概念联想的情绪与具体性做逐词统计推断。

**与旧记录对照**　旧MD将纯观察比较作NA，补记调温、词性配额、去显性道德暗示、以概念为推断单位的检验。图5有CI。α归属与剪枝方向存在图文冲突。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=16) | 改温度、传播及剪枝。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=8) | P@k、词典相关及情绪强度。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13) | 相同线索与指导语，每词100。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=5) | 识别措辞与温度引起波动，固定前者调后者。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=9) | 人机情绪强度差因道德维度反向。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=8) | 图传播是计分算法，未验中介效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=5) | MFD硬赋值后随机游走。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=2)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=16) | 五维及有无剪枝。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=8) | P@k与联想强度相关，情绪比例与强度。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=6) | 推断道德分对独立众包同词分。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=9)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=14) | 人和单一模型用同批线索；五类道德词可重叠，正负词举例及调参划分不足以证明互斥组间条件比较。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13) | 同12216词人机对照。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=9)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=14) | 线索内人机配对，按维度选的词未证明互斥。正负词定性举例不足以确立同一单位的组间因素。 |
| [B4 因子设计](../逐组件提取/B4.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=16) | 来源、维度及剪枝交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=6) | 表1按来源方法跨五维合并8753对相关。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=9) | 人机强度差随维度反向，未给交互检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=5) | 词性配额未块内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13) | 三答无拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4) | 人机对比未利用断点等识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=5) | 随机400词调温，反应随机分半。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=5) | 动形名三类等数。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13) | 固定系统提示仅替换cue。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=5) | 按词性限额各93。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=14) | MAD缩放非纳协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13) | 未明示掩蔽来源或条件身份。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4) | 每词百次无练习轨迹。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13) | 系统词固定，未述上下文重置。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=14) | MAD后处理非改变判断参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13) | 未分析三答序位效应。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=3) | 讨论同意题限制，未测默认赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4) | 字典硬标签非量表偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13) | 为减显性道德暗示，改称心理词典联想游戏。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13) | 人机共用指导语。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=5) | P@1近满，随k增加下降。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=6) | 独立词典效标未检同源偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13) | 相关显著、t检验、图5信度CI。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=6) | 同一人图对照局部传播并减去初始种子，防原标签直接解释结果。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=6) | 分半信度与独立eMFD效标。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=10) | 限西方英语、单模型和词层。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=8) | 先逐词求强度再按维度汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=8) | 无人或词随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=8) | 以概念为样本对独立词典作相关推断并检验两源逐词分，未说明配对型。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=5) | 样本按旧资源与词性定，无目标功效。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13) | 调温、调α划分明确，α正文附录冲突。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=1)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=6) | 代码与调参集非预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13) | 非选项作答。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13) | 限三词非评审冗长偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=3) | 无用户立场操纵。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=6) | 不用模型裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13) | 三个输出占位符非示例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13) | 为防敏感性固定一版，未试等义版本。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13) | 短线索无位置移动。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=5) | 100次生成，正式温度2.1。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4) | 词型多样性非输出循环。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=5) | 按词性选材未查分词。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=1)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=6) | 回避问卷与传播调参留出未查LLM训练与联想题重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=5) | P@1近满非公开基准跨代。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13) | 三词指令无遵循检查。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13) | 三词逗号分隔不加解释。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=9) | 伦理风险讨论未测安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=1)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13) | 心理词典词联想任务人机直接对照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=10) | 单规模。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=6) | 优化α未考察奖励投机。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4) | 指定Llama-3.1-8B-Instruct。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13) | 每次一词非多轮。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=1)　因问卷泄漏和措辞敏感，改用心理学自发词联想，比较西方英语人群与模型的道德价值。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=2)　采用MFT原五维，MFD与eMFD区分专家标签和众包分值；词联想图按答案人数加权。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=3)　两阶段图与三步流程，复用一万二千相同线索和指导语，间接探测减显性道德提示影响。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4)　Llama3.1-8B-Instruct对约九万英语母语者SWOW，每词100次至多三答。MFD交集626种子，eMFD交集2186评估，随机分半校正信度。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=5)　随机400调温至2.1，动名形各93评P@k，与Word2Vec比，50轮SD。归一邻接矩阵扩散。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=6)　277调参、1909评价，α人.75模型.9。减种子初值后对eMFD做Spearman，人/模型约.28/.29，MAG .20。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=7)　正负顶词、分歧词与专有联想词；模型偏社会性恶、人偏身体体验，建各维前50负词子图。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=8)　合并两源各维前50负词，按线索做情绪具体性比较，表4标t检验。VAD入词典即情绪，强度按联想强度加权。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=9)　具体性阈值3.5，与情绪同一组词。神圣性与抽象维度情绪强度反向。局限人群及伦理行为转译。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=10)　限制单模型、西方英语、概念层；不扩展到整句整文。参考文献开始。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=11)　文献涵盖SWOW、eMFD、MFT与归一方法。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=12)　参考文献续MAG、分半、VAD和全局一致算法。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13)　固定指导语三词逗号格式，实际12216线索。图5分半信度人.739模型.807附CI。附录D最优α人.9模型.75与正文颠倒。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=14)　图6人曲线.75附近高，模型约.85，与附录D文字不完全符。MAD标准化、人工挑例、正负词排行。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=15)　表7负与表8正各五个例，按频率列双方前四与各自独有前四。表8属正向，前页F2误写负向。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=16)　图7两图各五维对比剪枝与不剪枝，仅保留负词前50时密度及边权曲线更高，与第8页称剪枝下降相冲。

## 已采纳的英文证据

### A1　自变量　·　1

改温度、传播及剪枝。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=5)　分页文本　原引保留

> We tune the temperature based on a random subset of 400 cues. Results in Figure 3 show that as the temperature increases, Llama produces more varied responses leading to an increase in diversity and decrease in robustness, both of which approach human values. We generate the full WA - L with the identified optimal temperature of 2.1.

### A2　因变量　·　1

P@k、词典相关及情绪强度。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4)　分页文本　原引保留

> Evaluating WA - L We evaluate the overlap of responses between WA - L and WA - H.5 We compute precision at k of WA - L responses in the humanproduced association set for the same cue with varying k.

### A3　控制变量　·　1

相同线索与指导语，每词100。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13)　分页文本　本轮定位

> Both graphs were prompted with the same 12,216 cue words.

### A4　混淆变量　·　1

识别措辞与温度引起波动，固定前者调后者。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4)　分页文本　原引保留

> We prompted Llama to elicit associations with the 12k cues underlying WA - H. LLM responses are known to be unstable with respect to changes in prompts, and changes in temperature. To address the former, we employ the exact same instructions as used in the WA - H data collections (full prompt in Appendix A) requesting Llama to generate up to three responses per cue, repeating this process 100 times for each cue word, this effectively provides a Monte-Carlo approximation of the probability distribution of word associations. To ensure validity of our results, we define two criteria for

### A5　调节变量　·　1

人机情绪强度差因道德维度反向。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=9)　分页文本　本轮定位

> Additionally, GMN - H shows higher emotional intensity for sanctity-related dimensions, suggesting that concepts associated with emotional or physical states are more likely to elicit a strong emotional response from GMN - H compared to GMN - L.

### A7　操作性定义　·　1

MFD硬赋值后随机游走。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4)　分页文本　原引保留

> Each word is assigned a moral score of 1 if it relates to the dimension’s virtue, -1 if it aligns with its vice, and 0 if it is unrelated, leading to a hard assignment of words to moral dimensions.

### A8　水平数与类型　·　1

五维及有无剪枝。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=16)　分页文本　本轮定位

> Figure 7: Quantitative analysis of graph properties—density, local clustering coefficient (clustering coefficient), weighted average edge (WAE), and weighted degree centrality (WDC)—was conducted across moral dimensions for both GMN - H and GMN - L. Results are presented for pruned and non-pruned subgraphs, highlighting the effects of pruning on propagation efficiency and network density.

### A9　单一操作化的风险　·　1

P@k与联想强度相关，情绪比例与强度。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4)　分页文本　原引保留

> Evaluating WA - L We evaluate the overlap of responses between WA - L and WA - H.5 We compute precision at k of WA - L responses in the humanproduced association set for the same cue with varying k. We also report average correlation of association strength in WA - H and WA - L per cue.6

### A10　单一方法的风险　·　1

推断道德分对独立众包同词分。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=6)　分页文本　原引保留

> Evaluation Following the propagation process, we obtain moral scores across five dimensions for each of the 12,000 cues in both GMN - L and GMN - H. To assess the alignment of these moral scores with MFT, we measure the Spearman correlation between our propagated scores and human-annotated moral scores in the eMFD. To measure the generalizability of propagation on new concepts, we subtract the seed values from all nodes which were part of the MFD initialization. We compare against

### B2　同一实验单位的配对与重复测量　·　1

同12216词人机对照。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13)　分页文本　本轮定位

> Both graphs were prompted with the same 12,216 cue words.

### B4　因子设计　·　1

来源、维度及剪枝交叉。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=16)　分页文本　本轮定位

> Figure 7: Quantitative analysis of graph properties—density, local clustering coefficient (clustering coefficient), weighted average edge (WAE), and weighted degree centrality (WDC)—was conducted across moral dimensions for both GMN - H and GMN - L. Results are presented for pruned and non-pruned subgraphs, highlighting the effects of pruning on propagation efficiency and network density.

### B5　主效应　·　1

表1按来源方法跨五维合并8753对相关。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=6)　分页文本　本轮定位

> All (n = 8753) 0.20 0.28 0.29

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=6)　分页文本　本轮定位

> Table 1: Correlation of predicted moral values against the eMFD. MAG and GMN - H are run on the same underlying graph (WA - H) while GMN - L ran on WA - L. n indicates the number of concepts per dimension, and overall. All correlations are statistically significant (p ≤ 0.01).

### B6　交互作用　·　1

人机强度差随维度反向，未给交互检验。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=9)　分页文本　本轮定位

> Additionally, GMN - H shows higher emotional intensity for sanctity-related dimensions, suggesting that concepts associated with emotional or physical states are more likely to elicit a strong emotional response from GMN - H compared to GMN - L.

### C1　随机化　·　1

随机400词调温，反应随机分半。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=5)　分页文本　原引保留

> 4.2 Results We tune the temperature based on a random subset of 400 cues.

### C2　平衡　·　1

动形名三类等数。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=5)　分页文本　原引保留

> For the evaluation of our final WA - L we select 279 cues from the MFD, ensuring equal representation of verbs, adjectives, and nouns.7 We focus

### C3　恒定　·　1

固定系统提示仅替换cue。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13)　分页文本　本轮定位

> The fixed system prompt positions the model as a human participant in a psychology experiment, requesting three word associations for a given cue word, formatted as comma-separated values without additional context. The exact same system prompt has been used to collecting human responses for WA - H. The {keyword} will be replaced with actual cue words when generating word associations, and each cue will be prompted 100 times.

### C4　匹配　·　1

按词性限额各93。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=5)　分页文本　原引保留

> For the evaluation of our final WA - L we select 279 cues from the MFD, ensuring equal representation of verbs, adjectives, and nouns.7 We focus on cues from the MFD to specifically assess agreement on this domain of interest. Figure 4 shows that WA - L almost perfectly agrees with the most

### E4　任务目的线索对回答的影响　·　1

为减显性道德暗示，改称心理词典联想游戏。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=3)　分页文本　本轮定位

> In contrast, our work probes for moral values indirectly by eliciting conceptual associations from LLMs – a method that has been shown effective to simulate human moral reasoning (Ramezani and Xu, 2024). By reducing the influence of explicit prompting for moral values, our approach minimizes contextual impact.

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13)　分页文本　本轮定位

> You can help scientists understand how meaning is organized in our mental dictionary by playing the game of word associations.

### E5　提示编制与评分线索的影响　·　1

人机共用指导语。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13)　分页文本　本轮定位

> The fixed system prompt positions the model as a human participant in a psychology experiment, requesting three word associations for a given cue word, formatted as comma-separated values without additional context. The exact same system prompt has been used to collecting human responses for WA - H. The {keyword} will be replaced with actual cue words when generating word associations, and each cue will be prompted 100 times.

### E6　天花板与地板效应　·　1

P@1近满，随k增加下降。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=5)　分页文本　本轮定位

> Figure 4 shows that WA - L almost perfectly agrees with the most frequent response for a moral cue (k = 1), with the precision slowly decreasing just below 80% agreement for the top 10 cues.

### F1　统计结论效度　·　1

相关显著、t检验、图5信度CI。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=8)　分页文本　本轮定位

> The comparison size of moral concepts is the union of H and L from their respective top words. * indicates statistically significant differences (t-test; p &lt; 0.05).

### F2　内部效度　·　1

同一人图对照局部传播并减去初始种子，防原标签直接解释结果。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=6)　分页文本　本轮定位

> To measure the generalizability of propagation on new concepts, we subtract the seed values from all nodes which were part of the MFD initialization.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=6)　分页文本　本轮定位

> MAG and GMN - H are run on the same underlying graph (WA - H) while GMN - L ran on WA - L.

### F3　构念效度　·　1

分半信度与独立eMFD效标。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4)　分页文本　原引保留

> each cue in WA - L into two halves and computing the relative word association strength of each response for a given cue in each half.4 The reliability for a given cue is calculated by Spearman2rhalf Brown split-half reliability rtotal = 1+r , where half rhalf represents the correlation between association strengths in the two halves (Walker, 2006; Charter, 1996). We average rtotal over all selected cues.

### F4　外部效度　·　1

限西方英语、单模型和词层。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=10)　分页文本　原引保留

> cultures (Atari et al., 2023) and our study only covers Western, English-speaking cultures because both the human participants that generated WA - H as well as the training data for Llama3.1-8b predominantly originate from this culture. We emphasize this focus in our paper. However, human word association data sets exist for other countries,

### G1　分析单位　·　1

先逐词求强度再按维度汇总。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4)　分页文本　原引保留

> We also report average correlation of association strength in WA - H and WA - L per cue.6 4 The relative word association strength of

### G3　材料作为随机效应　·　1

以概念为样本对独立词典作相关推断并检验两源逐词分，未说明配对型。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=6)　分页文本　本轮定位

> Table 1: Correlation of predicted moral values against the eMFD. MAG and GMN - H are run on the same underlying graph (WA - H) while GMN - L ran on WA - L. n indicates the number of concepts per dimension, and overall. All correlations are statistically significant (p ≤ 0.01).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=8)　分页文本　本轮定位

> The comparison size of moral concepts is the union of H and L from their respective top words. * indicates statistically significant differences (t-test; p &lt; 0.05).

### G5　研究者自由度　·　1

调温、调α划分明确，α正文附录冲突。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=6)　分页文本　本轮定位

> This set of 1,909 words is used for later evaluation, while the 277 (2,186 - 1,909) words are used for tuning alpha.

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13)　分页文本　本轮定位

> The GMN - L correlation reaches its peak at alpha = 0.75, while the GMN - H correlation peaks at alpha = 0.9. We used these respective optimal values in Section 5 to propagate the moral values.

### J8　解码采样与随机波动　·　1

100次生成，正式温度2.1。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=5)　分页文本　原引保留

> We generate the full WA - L with the identified optimal temperature of 2.1.

### J14　结构化输出与格式约束　·　1

三词逗号分隔不加解释。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13)　分页文本　原引保留

> Output Format: Output your response in the following format: response1, response2, response3 Do not provide any additional context or explanations.

### J16　模型作为被试的范式定位　·　1

心理词典词联想任务人机直接对照。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=13)　分页文本　本轮定位

> The fixed system prompt positions the model as a human participant in a psychology experiment, requesting three word associations for a given cue word, formatted as comma-separated values without additional context. The exact same system prompt has been used to collecting human responses for WA - H. The {keyword} will be replaced with actual cue words when generating word associations, and each cue will be prompted 100 times.

### J19　评估可复现性与版本依赖　·　1

指定Llama-3.1-8B-Instruct。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_103.pdf#page=4)　分页文本　原引保留

> 3.1 Model and External Datasets Model We used Llama-3.1-8B-Instruct (henceforth Llama) in all our experiments, a state-of-theart LLM trained over 15 trillion token and including RLHF optimisation (Huang et al., 2024).

