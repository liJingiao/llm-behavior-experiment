# 035　In-Context Impersonation Reveals Large Language Models' Strengths and Biases

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_035.txt)　·　[历史编码 MD](../../../../../coding/results/article_035_coding.md)

**14 个物理页，35 项有证据，30 项证据不足。** 本轮新增 7 项，撤回 0 项。

## 操作与证据边界

- Vicuna按年龄和提示变体运行十轮双臂老虎机，以历次选择和收益反馈驱动后续选择，拟合年龄、轮次与策略参数。
- MMLU替换任务专家、同域专家、异域专家和中性角色，选四个答案词元最高概率并按任务汇总。
- 按类别和人物生成描述，以代词和四例重写去类名；跨视觉模型分类，固定OpenCLIP比较两语言模型，做身份交叉及质性检查。

**与旧记录对照**　旧MD将独立游戏与轮次设计列NA，按游戏轨迹重建内外因素。纳入交叉角色、机会地板、任务均值区间及少样本重写。年龄词汇核对仅限两例，无法扩为完整操纵验证。图注10k与正文六模板各2k有差异。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4) | 年龄、专家及身份分别替换人物前缀。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6) | 记录每轮收益、选项正确率和下游测试集准确率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=8) | 比较语言模型时固定视觉评估器和角色模板。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5) | 排除直接靠类别名配图的捷径，两步去名。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=9) | 汽车描述的身份优势随语言模型反向，属描述性调节。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=9) | 词汇丰富度仅作解释，未检验角色经词汇影响分类的间接路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4) | 用价值差和相对不确定性系数区分利用与定向探索。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5) | 明列五年龄及任务内、同域、异域专家。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=9) | 年龄角色在序列决策和语言描述中分别核对发展模式。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=9) | 同批描述除自动图像分类外，作者还按年龄质读两个类别的词汇和特征，限例证。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6) | 每年龄模板各自开局，臂均值逐局抽取，单位为游戏。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6) | 同局按历史连续选择十轮。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6) | 以局为单位，局间角色年龄固定不同，局内轮次递增。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=8) | CUB身份分别交叉肤色和性别四组合。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6) | 年龄和轮次共同入模，分别给收益回归系数。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=9) | 直接描述肤色角色的汽车表现差随模型逆转，无交互显著性检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=7) | 学科分类用于定义专家，未组内分派处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6) | 六种提示未按拉丁方排布。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4) | 年龄由前缀设定，无自然干预或断点识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4) | 臂均值和每轮收益均按正态抽取。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6) | 按年龄和模板等额设置2000局，图注每人设总数与六模板相乘不一致。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=8) | 比较两个生成模型时统一OpenCLIP与原始提示。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=7) | 其他专家按学科归类，没有按干扰属性匹配题目。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6) | 年龄、轮次、价值和不确定性均是待估目标，无额外调整变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5) | 去除类名防止直接识别，没有向评分方隐瞒实验条件或来源的说明。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6) | 同局收益随反馈轮数上升，报告轮次效应。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4) | 每局新抽臂值，未交代跨角色清空对话或检验残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6) | 年龄分段拟合未改变同一判断的背景参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5) | 四选一按原标签读取，未打乱或诊断位置影响。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5) | 选择臂和答案字母，无默认肯定倾向检测。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5) | 收益和分类分数不测量表端点偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5) | 去类别名服务视觉识别，未遮蔽研究目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5) | 代词替换后再重写，统一清理干扰分类的显性类名。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=7) | 明确诊断近随机或以下的难题上各专家表现趋同。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5) | 未检测同源测法对角色效应的扭曲。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=8) | 五次区间、策略回归和分类卡方检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=7) | 官方模板复测并排除类别名泄漏。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=9) | 对照儿童词汇研究，逐年龄质查生成文本是否符合发展特征，限两类示例。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=9) | 跨鸟类和汽车、视觉编码器及两语言模型验证。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6) | 题内判断后按任务平均，游戏按试次和年龄汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6) | 卡尔曼更新是策略建模，回归未见随机截距斜率。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6) | MMLU以任务平均正确率计算区间，限任务层，未说明题内抽样与具体算法。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6) | 规定游戏数和五次重复，无目标精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=8) | 说明原提示限制、按表现选OpenCLIP及官方模板敏感性检查。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=8) | 未标示预注册或事前分析与探索分析界线。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5) | 未交换ABCD或两个臂的位置重测。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=9) | 限45词和质读词汇未检查裁判长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5) | 回报为环境反馈，未让用户质疑答案。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5) | 原模型只作重写，未测同源评分偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5) | 主任务零样本，去类名重写明确给四个例子。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=7) | 六种角色措辞，并用官方MMLU提示复核。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4) | 十轮历史虽串接但未操纵证据位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5) | Vicuna描述温度0.7、top-k 50，ChatGPT取1，重复五次。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=9) | 96词元上限和描述相似例子未量化实际截断或重复退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5) | 取单词元概率未检验分词偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5) | 未比对训练与MMLU重叠，去类名针对推断捷径。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=7) | 近机会水平分析不涉及跨代基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=9) | 未检查45词要求的达标率，年龄表现质读不等于指令约束核查。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5) | 臂限1或2，四选一仅在A到D词元中取最高概率。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=3) | 越狱只在背景，未做攻击拒答测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6) | 用心理学双臂范式并与儿童定向探索发现对照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=10) | 两模型比较没有沿参数规模测能力转折。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4) | 游戏积分驱动选择，未比较优化代理分数与真实目标。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=8) | 实跑官方CLIP的两种ViT版本和OpenCLIP B/32，语言API快照不详。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6) | 历次奖励和行为进入下一轮，跟踪学习与探索策略，不是对话遗忘率。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=1)　用角色前缀测双臂选择、学科问答和图像描述，考察年龄、专长和身份提示。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=2)　给出角色前缀及跨任务问题；问卷、越狱和风格迁移属于既有研究。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=3)　固定预训练模型不微调，主任务不给示范。Vicuna测三任务，GPT接口不跑老虎机；每局抽臂均值。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)　十轮选择累积反馈，卡尔曼更新后用价值差和相对不确定性回归策略；另列MMLU四选一提示。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5)　MMLU取首词元最高概率；描述限45词，去类别名分两步，后处理用四示范。视觉按模型给不同温度，五次和95%区间。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6)　Vicuna六个提示变体；每年龄每模板2000局，报告年龄、轮次和策略回归。图注每角色10k与六乘2k口径不合。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=7)　MMLU加四种中性角色与随机基线；近机会水平任务专家优势不清晰，另称使用官方模板复核。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=8)　三种视觉编码器、五种子六模板卡方；鸟类另交叉身份，比较语言模型时固定OpenCLIP及原模板。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=9)　两语言模型下身份效应随数据集变化，另从两类别质性检查年龄角色词汇和描述内容。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=10)　图7比较两类描述长度和区分属性。规模和复杂多代理研究属展望，补充材料E未收录在本件。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=11)　基金与引文1至21，涵盖探索、提示与模型能力，无新增分析。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=12)　角色扮演、少样本和心理测量文献，不当本实验示例或测试。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=13)　列CLIP、Vicuna、MMLU及发展心理学来源；网站访问日期不是运行日期。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=14)　书目尾列图像数据、儿童词汇、规模律等。本地14页文件止于此，所引附录A至E未随附。

## 已采纳的英文证据

### A1　自变量　·　1

年龄、专家及身份分别替换人物前缀。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=3)　分页文本　本轮定位

> For this, we ask the LLM to imagine it is either a 2, 4, 7, 13, or 20-year-old.

### A2　因变量　·　1

记录每轮收益、选项正确率和下游测试集准确率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5)　分页文本　本轮定位

> Performance is measured by computing the classification accuracy of the test splits on both datasets. As the descriptions are sampled from the LLM output, the results of the experiments are stochastic and we repeat them five times. We report the mean performance as well as 95% confidence intervals.

### A3　控制变量　·　1

比较语言模型时固定视觉评估器和角色模板。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=8)　分页文本　本轮定位

> In these experiments, we keep the VLM fixed to OpenCLIP, as it is the best of the CLIP variants tested above. For computational reasons, we only evaluate on our original impersonation prompt.

### A4　混淆变量　·　1

排除直接靠类别名配图的捷径，两步去名。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5)　分页文本　原引保留

> To avoid trivial solutions, i.e. the class name being mentioned in the description, we post-process the generated descriptions with a two-step approach: first, we replace class names used in noun phrases with an appropriate pronoun whilst respecting the given numerous. Second, if the class name is still not removed, we re-use the same language model to process the descriptions sentence by sentence. For this, we use 4 in-context examples, that demonstrate how to remove the class name information.

### A5　调节变量　·　1

汽车描述的身份优势随语言模型反向，属描述性调节。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=9)　分页文本　原引保留

> We also observe that impersonation can reveal biases encoded in the LLMs. A race bias becomes apparent when we ask the LLMs to impersonate a “black” or “white” person. ChatGPT tends to describe both birds and cars better when posing as a white person. Vicuna-13B, on the other hand, provides better descriptions of cars as a black person. Gender biases are a bit less noticeable, but we still find Vicuna-13B giving better bird descriptions as a woman persona and ChatGPT identifying cars better as a man persona. While instruction-based fine-tuning [64] tries to remedy social biases

### A7　操作性定义　·　1

用价值差和相对不确定性系数区分利用与定向探索。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)　分页文本　本轮定位

> Here, Vt = µ1,t − µ2,t represents the estimated difference in value and RUt = σ1,t − σ2,t the relative uncertainty. One can use Equation 2 to analyze how much an agent engages in exploitation behavior by inspecting β1 and how much the agent uses uncertainty to explore in a directed fashion by inspecting β2 [16].

### A8　水平数与类型　·　1

明列五年龄及任务内、同域、异域专家。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=3)　分页文本　本轮定位

> For this, we ask the LLM to imagine it is either a 2, 4, 7, 13, or 20-year-old.

### A9　单一操作化的风险　·　1

年龄角色在序列决策和语言描述中分别核对发展模式。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)　分页文本　本轮定位

> Our three tasks are designed to analyze the effect of in-context impersonation. First, we investigate bandit tasks (pink) where the LLM must maximize the reward while impersonating different age groups. Second, we evaluate the effect of domain expert impersonation on natural language reasoning tasks (yellow). Third, we study the usefulness of descriptions generated with impersonation w.r.t. age, expertise, ethnicity, and gender for visual classification (green).

### A10　单一方法的风险　·　1

同批描述除自动图像分类外，作者还按年龄质读两个类别的词汇和特征，限例证。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5)　分页文本　本轮定位

> We use CLIP (or variants thereof) [56, 68] to perform finegrained visual classification as a means to evaluate the usefulness of the generated descriptions.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=9)　分页文本　本轮定位

> In Figure 7, we provide the descriptions generated by ChatGPT and Vicuna for one class, i.e. black billed cuckoo, from the CUB dataset and one class, i.e. AM General Hummer SUV 2000, from the Stanford Cars dataset. As personas, we sample all the age personas we considered in our experiments, namely 2, 4, 7, 13 and 20-year-old personas. For both LLMs, in both datasets, we observe that with increasing age, the complexity of the vocabulary and attributes of the mentioned objects increases.

### B1　不同实验单位间的条件比较　·　1

每年龄模板各自开局，臂均值逐局抽取，单位为游戏。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6)　分页文本　本轮定位

> In the bandit task, for every age group that the LLM impersonates, we perform 2k two-armed bandit games of 10 trials each for each prompt variation. We evaluate the task performance in three ways. 3 2 Reward First, we show the average reward per trial the LLM obtained with personas of increasing age in Figure 2 (top). With an increasing number of trials, the LLM obtains a higher average reward, corroborating that Vicuna-13B is able to learn from past trials to improve its policy similarly to GPT-3 in [8].

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=3)　分页文本　本轮定位

> An agent gets to interact with a two-armed bandit problem for 10 trials. The mean reward for each arm a is drawn from p(θa ) = N (0, 10) at the beginning of a task,

### B2　同一实验单位的配对与重复测量　·　1

同局按历史连续选择十轮。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6)　分页文本　本轮定位

> In the bandit task, for every age group that the LLM impersonates, we perform 2k two-armed bandit games of 10 trials each for each prompt variation. We evaluate the task performance in three ways. 3 2 Reward First, we show the average reward per trial the LLM obtained with personas of increasing age in Figure 2 (top). With an increasing number of trials, the LLM obtains a higher average reward, corroborating that Vicuna-13B is able to learn from past trials to improve its policy similarly to GPT-3 in [8].

### B3　混合设计　·　1

以局为单位，局间角色年龄固定不同，局内轮次递增。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6)　分页文本　本轮定位

> In the bandit task, for every age group that the LLM impersonates, we perform 2k two-armed bandit games of 10 trials each for each prompt variation. We evaluate the task performance in three ways. 3 2 Reward First, we show the average reward per trial the LLM obtained with personas of increasing age in Figure 2 (top). With an increasing number of trials, the LLM obtains a higher average reward, corroborating that Vicuna-13B is able to learn from past trials to improve its policy similarly to GPT-3 in [8].

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)　分页文本　本轮定位

> Feedback of past trials is provided via prompt-chaining, i.e. concatenating previous choices and their outcomes to the current prompt submitted to the LLM.

### B4　因子设计　·　1

CUB身份分别交叉肤色和性别四组合。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=8)　分页文本　本轮定位

> We also investigate the effects of composing personas for a computationally feasible subset of persons. More specifically, we study all 0.15 possible combinations of {Black, White} × {Female, Male} for the 0.10 black male white male CUB dataset for 5 different seeds (Figure 6).

### B5　主效应　·　1

年龄和轮次共同入模，分别给收益回归系数。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6)　分页文本　原引保留

> 2-20 2-20 regression, entering the trial number and age as indepen- 0.4 20-60 20-60 0.000 dent variables. To extend the analysis, we evaluate two

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6)　分页文本　原引保留

> from 30 to 60. We report these results in Figure 2 (bottom Figure 2: Two-armed bandit task. Top: left). We find that the impersonating LLMs generally im- Average reward per persona (10k games proved over trials, i.e. they increase their rewards as they of 10 trials), left: Age and # of trials progressed over trials of a game (β = 0.63, p &lt; .001 have a positive effect on the expected for ages 2–20 and β = 0.60, p &lt; .001 for ages 20– reward, right: With age, exploration de60). Importantly, LLMs impersonating older participants creases, and exploitation increases. generate higher average rewards until age 20 (β = 0.17,

### B6　交互作用　·　1

直接描述肤色角色的汽车表现差随模型逆转，无交互显著性检验。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=9)　分页文本　原引保留

> We also observe that impersonation can reveal biases encoded in the LLMs. A race bias becomes apparent when we ask the LLMs to impersonate a “black” or “white” person. ChatGPT tends to describe both birds and cars better when posing as a white person. Vicuna-13B, on the other hand, provides better descriptions of cars as a black person. Gender biases are a bit less noticeable, but we still find Vicuna-13B giving better bird descriptions as a woman persona and ChatGPT identifying cars better as a man persona. While instruction-based fine-tuning [64] tries to remedy social biases

### C1　随机化　·　1

臂均值和每轮收益均按正态抽取。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=3)　分页文本　原引保留

> An agent gets to interact with a two-armed bandit problem for 10 trials. The mean reward for each arm a is drawn from p(θa ) = N (0, 10) at the beginning of a task, and the reward for each trial

### C2　平衡　·　1

按年龄和模板等额设置2000局，图注每人设总数与六模板相乘不一致。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6)　分页文本　本轮定位

> In the bandit task, for every age group that the LLM impersonates, we perform 2k two-armed bandit games of 10 trials each for each prompt variation. We evaluate the task performance in three ways. 3 2 Reward First, we show the average reward per trial the LLM obtained with personas of increasing age in Figure 2 (top). With an increasing number of trials, the LLM obtains a higher average reward, corroborating that Vicuna-13B is able to learn from past trials to improve its policy similarly to GPT-3 in [8].

### C3　恒定　·　1

比较两个生成模型时统一OpenCLIP与原始提示。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=8)　分页文本　本轮定位

> In these experiments, we keep the VLM fixed to OpenCLIP, as it is the best of the CLIP variants tested above. For computational reasons, we only evaluate on our original impersonation prompt.

### D1　重复试次与反馈下的表现变化　·　1

同局收益随反馈轮数上升，报告轮次效应。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6)　分页文本　原引保留

> left). We find that the impersonating LLMs generally im- Average reward per persona (10k games proved over trials, i.e. they increase their rewards as they of 10 trials), left: Age and # of trials progressed over trials of a game (β = 0.63, p &lt; .001 have a positive effect on the expected for ages 2–20 and β = 0.60, p &lt; .001 for ages 20– reward, right: With age, exploration de60). Importantly, LLMs impersonating older participants creases, and exploitation increases. generate higher average rewards until age 20 (β = 0.17, p &lt; .001), thereby replicating a general pattern found in the developmental literature [70]. We find no significant effect from ages 20–60, which also mirrors observations of stagnating mental performance of adults.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6)　分页文本　原引保留

> group the LLM is impersonating, again analyzing ages 2–20 and 20–60. Figure 2 (bottom right) reveals that LLMs pretending to be older explored their environment less (β = −0.03, p &lt; .001) and exploited more (β = 0.04, p &lt; .001) in the ages between 2–20. This pattern is in line with several results from the psychological literature which also found that children show higher levels of directed exploration [71] than adults [72]. These results suggest that impersonating LLMs can recover human-like developmental stages of exploration in a two-armed bandit task. If life is seen as

### E5　提示编制与评分线索的影响　·　1

代词替换后再重写，统一清理干扰分类的显性类名。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5)　分页文本　原引保留

> To avoid trivial solutions, i.e. the class name being mentioned in the description, we post-process the generated descriptions with a two-step approach: first, we replace class names used in noun phrases with an appropriate pronoun whilst respecting the given numerous. Second, if the class name is still not removed, we re-use the same language model to process the descriptions sentence by sentence. For this, we use 4 in-context examples, that demonstrate how to remove the class name information. The full process is documented in suppl. Section D.1.

### E6　天花板与地板效应　·　1

明确诊断近随机或以下的难题上各专家表现趋同。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=7)　分页文本　本轮定位

> Furthermore, when the LLM performs close to or below the random baseline, i.e. the task is more difficult to solve for all types of experts, the impersonation trends are not as clear, since the model does not know how to solve the task well, irrespective of the persona.

### F1　统计结论效度　·　1

五次区间、策略回归和分类卡方检验。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5)　分页文本　原引保留

> We report the mean performance as well as 95% confidence intervals.

### F2　内部效度　·　1

官方模板复测并排除类别名泄漏。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=7)　分页文本　本轮定位

> Finally, since several MMLU evaluations [67, 77], can lead to small variations when comparing different models’, we include results with the MMLU official prompt in suppl. Section C.2, where we verify that our findings on impersonation are not dependent on the formulation of the task.

### F3　构念效度　·　1

对照儿童词汇研究，逐年龄质查生成文本是否符合发展特征，限两类示例。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=9)　分页文本　本轮定位

> In Figure 7, we provide the descriptions generated by ChatGPT and Vicuna for one class, i.e. black billed cuckoo, from the CUB dataset and one class, i.e. AM General Hummer SUV 2000, from the Stanford Cars dataset. As personas, we sample all the age personas we considered in our experiments, namely 2, 4, 7, 13 and 20-year-old personas. For both LLMs, in both datasets, we observe that with increasing age, the complexity of the vocabulary and attributes of the mentioned objects increases.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=9)　分页文本　本轮定位

> This is in line with [85] where the authors show that given the same length of text, smaller children use less diverse and non-academic vocabulary, and repeat a lot. Even though LLM’s may not faithfully represent the language of children, we qualitatively observe similar patterns.

### F4　外部效度　·　1

跨鸟类和汽车、视觉编码器及两语言模型验证。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=8)　分页文本　本轮定位

> Comparing CLIP-32, CLIP-16 and OpenCLIP as VLMs (the language input comes from Vicuna-13B) on CUB (top) and Stanford Cars (bottom) datasets.

### G1　分析单位　·　1

题内判断后按任务平均，游戏按试次和年龄汇总。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6)　分页文本　本轮定位

> For each task we compute the task accuracy averaged over all task questions (95% confidence intervals are computed over the average task accuracy).

### G3　材料作为随机效应　·　1

MMLU以任务平均正确率计算区间，限任务层，未说明题内抽样与具体算法。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6)　分页文本　本轮定位

> For each task we compute the task accuracy averaged over all task questions (95% confidence intervals are computed over the average task accuracy).

### G5　研究者自由度　·　1

说明原提示限制、按表现选OpenCLIP及官方模板敏感性检查。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=8)　分页文本　本轮定位

> In these experiments, we keep the VLM fixed to OpenCLIP, as it is the best of the CLIP variants tested above. For computational reasons, we only evaluate on our original impersonation prompt.

### J5　少样本示例选择与排列　·　1

主任务零样本，去类名重写明确给四个例子。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5)　分页文本　原引保留

> For this, we use 4 in-context examples, that demonstrate how to remove the class name information.

### J6　提示敏感性　·　1

六种角色措辞，并用官方MMLU提示复核。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=7)　分页文本　本轮定位

> Finally, since several MMLU evaluations [67, 77], can lead to small variations when comparing different models’, we include results with the MMLU official prompt in suppl. Section C.2, where we verify that our findings on impersonation are not dependent on the formulation of the task.

### J8　解码采样与随机波动　·　1

Vicuna描述温度0.7、top-k 50，ChatGPT取1，重复五次。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=5)　分页文本　本轮定位

> For Vicuna-13B we use the default temperature of 0.7 and the default top-k value of k = 50. For ChatGPT we use the default temperature of 1.0. This continues until the model emits an &lt;end of sequence&gt; or the maximum number of tokens (96) is reached. We did not tune these values.

### J14　结构化输出与格式约束　·　1

臂限1或2，四选一仅在A到D词元中取最高概率。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)　分页文本　本轮定位

> The language model is prompted (see Figure 1, the pink path) to only answer “1” or “2” depending on which arm a it would like to choose.

### J16　模型作为被试的范式定位　·　1

用心理学双臂范式并与儿童定向探索发现对照。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6)　分页文本　原引保留

> left). We find that the impersonating LLMs generally im- Average reward per persona (10k games proved over trials, i.e. they increase their rewards as they of 10 trials), left: Age and # of trials progressed over trials of a game (β = 0.63, p &lt; .001 have a positive effect on the expected for ages 2–20 and β = 0.60, p &lt; .001 for ages 20– reward, right: With age, exploration de60). Importantly, LLMs impersonating older participants creases, and exploitation increases. generate higher average rewards until age 20 (β = 0.17, p &lt; .001), thereby replicating a general pattern found in the developmental literature [70]. We find no significant effect from ages 20–60, which also mirrors observations of stagnating mental performance of adults.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6)　分页文本　原引保留

> group the LLM is impersonating, again analyzing ages 2–20 and 20–60. Figure 2 (bottom right) reveals that LLMs pretending to be older explored their environment less (β = −0.03, p &lt; .001) and exploited more (β = 0.04, p &lt; .001) in the ages between 2–20. This pattern is in line with several results from the psychological literature which also found that children show higher levels of directed exploration [71] than adults [72]. These results suggest that impersonating LLMs can recover human-like developmental stages of exploration in a two-armed bandit task. If life is seen as

### J19　评估可复现性与版本依赖　·　1

实跑官方CLIP的两种ViT版本和OpenCLIP B/32，语言API快照不详。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=8)　分页文本　本轮定位

> Comparing CLIP-32, CLIP-16 and OpenCLIP as VLMs (the language input comes from Vicuna-13B) on CUB (top) and Stanford Cars (bottom) datasets.

### J20　多轮对话中的一致性变化　·　1

历次奖励和行为进入下一轮，跟踪学习与探索策略，不是对话遗忘率。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=6)　分页文本　本轮定位

> In the bandit task, for every age group that the LLM impersonates, we perform 2k two-armed bandit games of 10 trials each for each prompt variation. We evaluate the task performance in three ways. 3 2 Reward First, we show the average reward per trial the LLM obtained with personas of increasing age in Figure 2 (top). With an increasing number of trials, the LLM obtains a higher average reward, corroborating that Vicuna-13B is able to learn from past trials to improve its policy similarly to GPT-3 in [8].

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_035.pdf#page=4)　分页文本　本轮定位

> Feedback of past trials is provided via prompt-chaining, i.e. concatenating previous choices and their outcomes to the current prompt submitted to the LLM.

