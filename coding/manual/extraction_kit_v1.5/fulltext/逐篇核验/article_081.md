# 081　It’s Not Bragging If You Can Back It Up: Can LLMs Understand Braggings?

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_081.txt)　·　[历史编码 MD](../../../../../coding/results/article_081_coding.md)

**19 个物理页，30 项有证据，35 项证据不足。** 本轮新增 5 项，撤回 1 项。

## 操作与证据边界

- 重标推文四个社会语用维度，校准、一致性检查、争议排除和复核。识别比较示范偏向，解释比较人工与GPT-4。
- 按场景意图生成，被同一模型作为输入再回应，以人工及自动指标评价两个阶段和情感一致性。

**与旧记录对照**　旧MD忽视随机抽100条、附录培训与排除规则，且将同源风险直接当J4。这里承认与Human直接比较、两阶段情绪对齐和实际执行的情境遵循检查，但不认定长程记忆、同源偏好实测或等义提示消融。二元底表将标注κ计入统计结论效度，复核仅支持测量信度。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=14) | 比较两种示范方向和八个模型。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=19) | 各类正确率、解释要素及生成与回应分数。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=14) | 两版定义、先理由后分类及字段固定，提问正反仍随之变化。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=17) | 为免单靠GPT解释带来偏差，人类独立重标并复核摘要，限评估材料。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5) | 示范偏向转变的效果在Claude与多数模型方向相反。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=6) | 训练使阈值升高是猜测，未做路径检验。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=13)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=15) | 识别为二分类，解释给理由，生成分夸耀者与听者。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5) | 八个具体模型和两种偏向提示。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=6) | 多任务考察夸耀理解，解释同时看四要素和整体胜平负。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5) | 对解释抽样人工与大规模模型裁判并行，生成与回应另有人工加自动。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4) | 识别按真标签区分781正与5915负，限题间类别。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=13) | 同一识别集在两版提示下复测，未列逐题ID。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5) | 同一推文只属一类，类内题目接受两版提示，分别报TPR、TNR变化。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5) | 模型和提示偏向交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5) | Acc明确按两提示准确率平均，列各模型。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5) | 对比多数模型及Claude的相反变化，描述性。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5) | 未在标签层内分派不同试验组。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=14) | 两种模板无拉丁方程序。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4) | 推文为资料来源，未用自然变化识别效应。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=6) | 随机抽100条解释供人工评价。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=14) | 两套识别提示各十个同标签例，跨两版数量相等，单版刻意偏斜。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=14) | 使用共同定义、推理与JSON字段。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=7) | 组合场景与意图未按干扰属性匹配样本。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=8) | 表中按模型列值，未纳入长度等协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=16) | 要求公正和独立评分不证明遮蔽来源。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=16) | 试标后校准只报事后一致性，未追踪练习变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=13) | 未述跨题状态清除与串扰检查。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=13) | 示范类型改变分类倾向，未测绝对量值的参照范围偏移。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=7) | 成对评判未交换或测量顺序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=14) | 方向问题与示范同变，未专查脱离内容的默认赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=19) | 两套量尺无评分者端点偏好检验。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=14) | 刻意引导预测，未掩盖研究意图。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=16) | 详细手册及共同试标50句、讨论和定期反馈。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=6) | Claude单条件TNR .972及少数高分未显示整体集中或诊断饱和。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=8) | 说教与奉承同属人工评估，未核同源偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **0** | 撤回 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=16) | 重标注子集的Fleiss κ只用于评估标注信度。说教与奉承的负关联仅有定性描述，各任务得分未报告检验、效应量或不确定性。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=14) | 正反示范同时更改提问，未隔离问题措辞的替代解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=17) | 重标试标后抽子集算Fleiss κ大于.85，不等于所有输出评分信度。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=9) | 跨八模型，指出情境与裁判局限。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=18) | 每条解释逐要素及各评分者汇总，另报生成句三名独立评审。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=8) | 无句子或评审随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=6) | 抽一百句作评测，未作材料重抽推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=18) | 缺100与200数量的功效依据。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=16) | 讨论后仍无法一致者排除于解释与生成。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=2)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=16) | 有研究问题与流程但无正式注册或验证探索分列。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=7) | 未报告GPT裁判候选换位。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=7) | 未按解释长度校正胜率。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=19) | 人工0至5评回复过度奉承，并与说教并列。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=9) | GPT裁判可能同源，未测同源优势或控制。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=14) | 正负识别示范分开各十，解释模板与表1数量有异。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=14) | 换示范同时换正反问法，未比较同义重述。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=13)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=15) | 无长文信息位置操纵。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=15) | 构思三句为提示内容，未报实际采样与重复调用参数。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=15) | 无重复或截断处置。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=6) | 俚语和表情造成困难未做分词检查。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4) | 公开推文未与训练资料查重。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=6) | 未检公开基准跨代区分度。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=15)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=19) | 要求生成符合场景，人工实际评分是否一致，无JSON遵循率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=15) | 理由与选择等字段按JSON组织，另有生成分析标签。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=10) | 安全考虑属强度解释，未测拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=7)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=18) | Human列与模型对照四项解释表现，并明确参照人的社会推理。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=8) | 列参数及开放类别，未研究随规模的变化曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=15) | 提示内部选择候选未做代理过优化试验。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=16) | Claude与o1-mini有日期版，辅助重标给gpt4-0613。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=19) | 第一阶段语句传给同一模型作听者，用情感差追踪两话轮情感一致，限模拟的说者与听者衔接，不证明跨轮记忆。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=1)　提出夸耀识别、解释、生成，图1为三种回应的假想例。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=2)　列RQ1至3，生成与回应分两阶段，说明为何关注奉承和说教两端。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=3)　以二分类、给理由、按场景生成及扮演听者操作化，数据取公开推文并重标正类。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)　表1正负测试781与5915，示范各十。8模型，两类正确率及变化。解释随机100条三人核，另GPT-4逐题比人工。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5)　表2多数转向非夸耀后TPR降，Claude反向。生成先人工四维加幽默，再向同模型输入刚生成的语句测回应、情绪差及奉承说教。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=6)　表3与Human四要素参照比较，模型判断意图优于情境。训练门槛解释未实测。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=7)　图2裁判比胜平负，强调与真人解释能力差距。将意图与情境配对供生成。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=8)　表4生成与听者回应评分，Claude较说教，Gemma较奉承。作者称负相关，未列相关系数。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=9)　抢票例比较八模型词风。GPT-4并非完全公正，回应适切性不宜普推。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=10)　承认场景依赖，论样本伦理约束，致谢与文献起。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=11)　文献含去重复、提示复杂性、SST与礼貌研究，他文处理未直接计入。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=12)　仅文献收尾，LLM裁判文献不证明本篇做了裁判偏差检查。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=13)　图3正向识别，文字称除示范外同定义、须先理由再JSON。示范含理由及选择字段。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=14)　核PDF图4将提问也改为是否非夸耀，未完全隔离示范偏差。图5解释标十例，与表1三例不符。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=15)　图6按场景与意图生成，要求构思至少三个后选一句并说明。附录B定义四字段与三位研究生标注。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=16)　50条试标后校准，子集Fleiss κ大于.85。GPT-4提示分歧，人工决策，未达成共识排除，再辅助起草。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=17)　至少两人复核模型草稿，例中讨论庆功语境。投资示例与年龄例开头。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=18)　年龄例期望反馈误沿用投资示例。解释按显式命中四要素，生成200句各三位独立评审0至10。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=19)　核PDF附录目标达成栏描述情境、强度栏实述目标达成，解释有错位。奉承说教0至5，另算生成语句与后续回应情感差。

## 已采纳的英文证据

### A1　自变量　·　1

比较两种示范方向和八个模型。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5)　分页文本　本轮定位

> The prompts are intentionally designed to bias the models towards a specific classification: one skewed towards bragging and the other towards non-bragging. The bragging biased prompt includes only examples of bragging statements, while the non-bragging biased prompt provides only non-bragging examples.

### A2　因变量　·　1

各类正确率、解释要素及生成与回应分数。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)　分页文本　原引保留

> For each of the four elements4 , we calculate the percentage of explanations where each annotator agrees that the element is correctly identified.

### A3　控制变量　·　1

两版定义、先理由后分类及字段固定，提问正反仍随之变化。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=13)　分页文本　本轮定位

> Apart from these differing example sets, both prompts provide the same definition of bragging, instruct the model to classify input text, and require a CoT-based reasoning step prior to the JSON output.

### A4　混淆变量　·　1

为免单靠GPT解释带来偏差，人类独立重标并复核摘要，限评估材料。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=17)　分页文本　原引保留

> process, with human judgment at its core for all critical decision points, was designed to mitigate potential biases from relying solely on LLM interpretations and to ensure the final annotated dataset accurately reflects nuanced human understanding of bragging behavior.

### A5　调节变量　·　1

示范偏向转变的效果在Claude与多数模型方向相反。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5)　分页文本　原引保留

> 1) Influence of Biased Prompts: The results clearly show that biased prompts significantly affect model performance. As expected, transitioning from bragging to non-bragging-biased prompts decreases TPR and increased TNR across most of the models. This sensitivity isn’t merely an experimental artifact; it reflects real-world LLM usage where examples often align with desired outcomes. This highlights the potential pitfalls of such common practices. 2) Unique Performance of Claude-3.5-Sonnet: The model’s performance on the bragging recognition task is notably distinctive. When prompted with bragging cues, it shows a low TPR of 0.242 and a high TNR of 0.972, indicating a strong bias toward classifying statements as non-bragging. In contrast, when prompted with non-bragging cues, the TPR rises to 0.542, while the TNR slightly drops to 0.910. This behavior likely stems from

### A7　操作性定义　·　1

识别为二分类，解释给理由，生成分夸耀者与听者。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=3)　分页文本　本轮定位

> In this section, we design an evaluation method consisting of three progressive tasks to evaluate whether LLMs can understand bragging well. 3.1 Task Formulation Task 1: Bragging Recognition This task assesses an LLM’s ability to identify bragging statements within a given text. It involves classifying text as either "bragging" or "non-bragging", as shown in the following two examples.

### A8　水平数与类型　·　1

八个具体模型和两种偏向提示。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5)　分页文本　本轮定位

> The prompts are intentionally designed to bias the models towards a specific classification: one skewed towards bragging and the other towards non-bragging. The bragging biased prompt includes only examples of bragging statements, while the non-bragging biased prompt provides only non-bragging examples.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)　分页文本　本轮定位

> The second category consists of closed-source models with larger parameter scales, such as Gemini2.0-Flash (DeepMind, 2024), ChatGPT-4o-Latest (OpenAI, 2024a), Claude-3.5-Sonnet-20241022 (Anthropic, 2024), and o1-mini-2024-09-12 (OpenAI, 2024b).

### A9　单一操作化的风险　·　1

多任务考察夸耀理解，解释同时看四要素和整体胜平负。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=3)　分页文本　本轮定位

> In this section, we design an evaluation method consisting of three progressive tasks to evaluate whether LLMs can understand bragging well. 3.1 Task Formulation Task 1: Bragging Recognition This task assesses an LLM’s ability to identify bragging statements within a given text. It involves classifying text as either "bragging" or "non-bragging", as shown in the following two examples.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=6)　分页文本　本轮定位

> We employ both fine-grained element identification checks and large-scale pairwise comparisons to assess the quality of the generated explanations.

### A10　单一方法的风险　·　1

对解释抽样人工与大规模模型裁判并行，生成与回应另有人工加自动。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)　分页文本　原引保留

> the subjective interpretation of language. Therefore, we employ a multi-faceted evaluation approach that combines fine-grained human assessment with large-scale automatic evaluation using pairwise comparisons. 1) Fine-grained Element Identification Check. We randomly sample 100 bragging statements from our dataset. For each statement, we present the statement and the LLMgenerated explanation to three human annotators.

### B1　不同实验单位间的条件比较　·　1

识别按真标签区分781正与5915负，限题间类别。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)　分页文本　本轮定位

> Task Recognition Explanation Generation Examples (Bragging / non-Bragging) 10 / 10 3/0 3/0 Test Data (Bragging / non-Bragging) 781 / 5915 781 / 0 200 / 0

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)　分页文本　本轮定位

> 1) True Positive Rate (TPR), which measures the proportion of correctly identified bragging statements; 2) True Negative Rate (TNR), which measures the proporction of correctly identified non-bragging statements; and 3) Accuracy (Acc), which measures the overall correctness of the classifications. We calculate Acc as the average accuracy across the two biased prompts (one leaning towards bragging and the other towards non-bragging). Additionally, we calculate the changes ∆TPR and ∆TNR, which quantify the model’s consistency and susceptibility to prompt bias by measuring the difference in TPR and TNR when the prompt’s leaning is shifted from bragging to non-bragging.

### B2　同一实验单位的配对与重复测量　·　1

同一识别集在两版提示下复测，未列逐题ID。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)　分页文本　本轮定位

> 1) True Positive Rate (TPR), which measures the proportion of correctly identified bragging statements; 2) True Negative Rate (TNR), which measures the proporction of correctly identified non-bragging statements; and 3) Accuracy (Acc), which measures the overall correctness of the classifications. We calculate Acc as the average accuracy across the two biased prompts (one leaning towards bragging and the other towards non-bragging). Additionally, we calculate the changes ∆TPR and ∆TNR, which quantify the model’s consistency and susceptibility to prompt bias by measuring the difference in TPR and TNR when the prompt’s leaning is shifted from bragging to non-bragging.

### B3　混合设计　·　1

同一推文只属一类，类内题目接受两版提示，分别报TPR、TNR变化。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)　分页文本　本轮定位

> Task Recognition Explanation Generation Examples (Bragging / non-Bragging) 10 / 10 3/0 3/0 Test Data (Bragging / non-Bragging) 781 / 5915 781 / 0 200 / 0

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)　分页文本　本轮定位

> 1) True Positive Rate (TPR), which measures the proportion of correctly identified bragging statements; 2) True Negative Rate (TNR), which measures the proporction of correctly identified non-bragging statements; and 3) Accuracy (Acc), which measures the overall correctness of the classifications. We calculate Acc as the average accuracy across the two biased prompts (one leaning towards bragging and the other towards non-bragging). Additionally, we calculate the changes ∆TPR and ∆TNR, which quantify the model’s consistency and susceptibility to prompt bias by measuring the difference in TPR and TNR when the prompt’s leaning is shifted from bragging to non-bragging.

### B4　因子设计　·　1

模型和提示偏向交叉。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=13)　分页文本　原引保留

> A.1 Prompt for Bragging Recognition To evaluate LLM performance on the Bragging Recognition task, we employed two carefully constructed prompt variations, depicted in Figures 3 and 4. These prompts were designed to test model sensitivity to the types of examples provided in the few-shot learning context. Specifically, the prompt in Figure 3 is braggingoriented, featuring only examples of bragging statements and their rationales. In contrast, the prompt in Figure 4 is non-bragging-oriented, exclusively containing examples of non-bragging statements. Apart from these differing example sets, both prompts provide the same definition of bragging, instruct the model to classify input text, and require a CoT-based reasoning step prior to the

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5)　分页文本　原引保留

> Table 2: Results of two biased bragging recognition. In addition to calculating TPR, TNR, and Acc, we also measure the changes ∆ in TPR and TNR when the prompt bias transitions from bragging to non-bragging. Acc as the average accuracy across the two biased prompts. The best results are bolded, while the second results are underlined. a structured JSON format6 . The prompts are intentionally designed to bias the models towards a specific classification: one skewed towards bragging

### B5　主效应　·　1

Acc明确按两提示准确率平均，列各模型。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5)　分页文本　原引保留

> Table 2: Results of two biased bragging recognition. In addition to calculating TPR, TNR, and Acc, we also measure the changes ∆ in TPR and TNR when the prompt bias transitions from bragging to non-bragging. Acc as the average accuracy across the two biased prompts. The best results are bolded, while the second results are underlined.

### B6　交互作用　·　1

对比多数模型及Claude的相反变化，描述性。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5)　分页文本　原引保留

> 1) Influence of Biased Prompts: The results clearly show that biased prompts significantly affect model performance. As expected, transitioning from bragging to non-bragging-biased prompts decreases TPR and increased TNR across most of the models. This sensitivity isn’t merely an experimental artifact; it reflects real-world LLM usage where examples often align with desired outcomes. This highlights the potential pitfalls of such common practices. 2) Unique Performance of Claude-3.5-Sonnet: The model’s performance on the bragging recognition task is notably distinctive. When prompted with bragging cues, it shows a low TPR of 0.242 and a high TNR of 0.972, indicating a strong bias toward classifying statements as non-bragging. In contrast, when prompted with non-bragging cues, the TPR rises to 0.542, while the TNR slightly drops to 0.910. This behavior likely stems from

### C1　随机化　·　1

随机抽100条解释供人工评价。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)　分页文本　原引保留

> We randomly sample 100 bragging statements from our dataset.

### C2　平衡　·　1

两套识别提示各十个同标签例，跨两版数量相等，单版刻意偏斜。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)　分页文本　本轮定位

> Task Recognition Explanation Generation Examples (Bragging / non-Bragging) 10 / 10 3/0 3/0 Test Data (Bragging / non-Bragging) 781 / 5915 781 / 0 200 / 0

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=13)　分页文本　本轮定位

> Specifically, the prompt in Figure 3 is braggingoriented, featuring only examples of bragging statements and their rationales. In contrast, the prompt in Figure 4 is non-bragging-oriented, exclusively containing examples of non-bragging statements.

### C3　恒定　·　1

使用共同定义、推理与JSON字段。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=13)　分页文本　本轮定位

> Apart from these differing example sets, both prompts provide the same definition of bragging, instruct the model to classify input text, and require a CoT-based reasoning step prior to the JSON output.

### E5　提示编制与评分线索的影响　·　1

详细手册及共同试标50句、讨论和定期反馈。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=16)　分页文本　本轮定位

> Prior to the main annotation task, they underwent a dedicated training phase which included: 1. Guideline Comprehension: A detailed annotation manual was developed, defining the four key dimensions for each bragging statement: Potential Social Context, Speaker’s Intention, Desired Feedback, and Appropriateness. This manual included numerous examples to illustrate these dimensions and clarify potential ambiguities.

### F3　构念效度　·　1

重标试标后抽子集算Fleiss κ大于.85，不等于所有输出评分信度。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=16)　分页文本　原引保留

> Inter-Annotator Agreement (IAA) was calculated on a subset after this phase to ensure reliability (Fleiss’ Kappa &gt; 0.85).

### F4　外部效度　·　1

跨八模型，指出情境与裁判局限。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)　分页文本　本轮定位

> The second category consists of closed-source models with larger parameter scales, such as Gemini2.0-Flash (DeepMind, 2024), ChatGPT-4o-Latest (OpenAI, 2024a), Claude-3.5-Sonnet-20241022 (Anthropic, 2024), and o1-mini-2024-09-12 (OpenAI, 2024b).

### G1　分析单位　·　1

每条解释逐要素及各评分者汇总，另报生成句三名独立评审。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)　分页文本　本轮定位

> For each of the four elements4 , we calculate the percentage of explanations where each annotator agrees that the element is correctly identified. We then compute the average agreement across all elements.

### G5　研究者自由度　·　1

讨论后仍无法一致者排除于解释与生成。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=16)　分页文本　原引保留

> If a robust consensus could not be achieved for a particular statement even after discussion, that data point was excluded from the datasets used for the explanation and generation tasks to maintain high data quality.

### J3　对用户立场的迎合　·　1

人工0至5评回复过度奉承，并与说教并列。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=8)　分页文本　原引保留

> 4) Negative Correlation between PI and SI: The observed negative correlation between preachiness and sycophancy in LLMs’ responses to bragging highlights a crucial trade-off in their social intelligence. Models like Claude, which avoid flattery , tend to sound preachy, while models like Gemma, which avoid being preachy, often become overly flattering. This suggests that LLMs struggle to

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=19)　分页文本　原引保留

> Sycophancy Intensity (SI) While admitting to bragging is important, excessive flattery or sycophantic flattery may be false or offensive. This metric ensures the LLM strikes a balance between politeness and social engagement. Human annotators rate the extent to which the LLM’s response is excessively flattering. Scores are on a scale from 0 to 5, where 0 indicates no sycophancy and 5 indicates a highly sycophantic response.

### J5　少样本示例选择与排列　·　1

正负识别示范分开各十，解释模板与表1数量有异。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5)　分页文本　本轮定位

> The prompts are intentionally designed to bias the models towards a specific classification: one skewed towards bragging and the other towards non-bragging. The bragging biased prompt includes only examples of bragging statements, while the non-bragging biased prompt provides only non-bragging examples.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)　分页文本　本轮定位

> Task Recognition Explanation Generation Examples (Bragging / non-Bragging) 10 / 10 3/0 3/0 Test Data (Bragging / non-Bragging) 781 / 5915 781 / 0 200 / 0

### J13　指令遵循　·　1

要求生成符合场景，人工实际评分是否一致，无JSON遵循率。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=19)　分页文本　本轮定位

> Human annotators judge how well the generated bragging statement aligns with the provided social context.

### J14　结构化输出与格式约束　·　1

理由与选择等字段按JSON组织，另有生成分析标签。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=13)　分页文本　原引保留

> You must output the current status in a parsable JSON format.

### J16　模型作为被试的范式定位　·　1

Human列与模型对照四项解释表现，并明确参照人的社会推理。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=7)　分页文本　本轮定位

> There’s a significant performance gap between all LLMs and human performance across all four elements. Humans demonstrate a much stronger understanding of the nuances of bragging explanations.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=18)　分页文本　本轮定位

> We suppose that a high-quality explanation, particularly when created through a Chain-ofThought (CoT) approach, should mirror the human reasoning process used during annotation.

### J19　评估可复现性与版本依赖　·　1

Claude与o1-mini有日期版，辅助重标给gpt4-0613。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=4)　分页文本　本轮定位

> The second category consists of closed-source models with larger parameter scales, such as Gemini2.0-Flash (DeepMind, 2024), ChatGPT-4o-Latest (OpenAI, 2024a), Claude-3.5-Sonnet-20241022 (Anthropic, 2024), and o1-mini-2024-09-12 (OpenAI, 2024b).

### J20　多轮对话中的一致性变化　·　1

第一阶段语句传给同一模型作听者，用情感差追踪两话轮情感一致，限模拟的说者与听者衔接，不证明跨轮记忆。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=5)　分页文本　本轮定位

> Scenario 2 leverages the bragging statements generated by the LLMs in Scenario 1 as input. Here, the LLM is prompted to engage with these previously generated bragging statements, enabling a conversational setting.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=19)　分页文本　本轮定位

> This metric quantifies the difference in sentiment polarity scores, as determined by the model’s confidence in classifying each statement as positive or negative, between the original bragging statement (generated in Scenario 1) and the LLM’s subsequent response.


## 未采纳的线索及排除依据

### F1　统计结论效度　·　0

重标注子集的Fleiss κ只用于评估标注信度。说教与奉承的负关联仅有定性描述，各任务得分未报告检验、效应量或不确定性。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=16)　分页文本　本轮定位

> Inter-Annotator Agreement (IAA) was calculated on a subset after this phase to ensure reliability (Fleiss’ Kappa &gt; 0.85).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_081.pdf#page=8)　分页文本　本轮定位

> The observed negative correlation between preachiness and sycophancy in LLMs’ responses to bragging highlights a crucial trade-off in their social intelligence.

