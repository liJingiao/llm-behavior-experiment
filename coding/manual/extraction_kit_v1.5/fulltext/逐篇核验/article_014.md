# 014　Do LLMs write like humans? Variation in grammatical and rhetorical styles

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_014.txt)　·　[历史编码 MD](../../../../../coding/results/article_014_coding.md)

**7 个物理页，31 项有证据，34 项证据不足。** 本轮新增 12 项，撤回 0 项。

## 操作与证据边界

- 配对设计同时固定来源段落与目标长度。每篇保留六模型输出和两个人类段落，以第二段作参照。复核语料和M4用于考察外推。
- 三处容易误读的证据分别是随机森林名称、不同模型分别生成一次、脚注中单篇重复单词308次。前两者不能支持随机分派或同模型重复采样，最后一处直接支持输出退化。

**与旧记录对照**　旧 MD 沿用了无分页的 TXT，多处均标第1页，现重定位到PDF。旧表虽写出重复伪影却记J9为0。作者的脚注给出重复计数及词频失真，按出现记1。正文没有给出补充附件中才可能包含的温度和提示版本。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=4) | 在同一来源上比较人类与模型、不同参数量与指令调优状态。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=5) | 计66种语言特征、词频倍率与分类准确率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2) | 所有模型接收同一首段，按约500词设定续写长度，限制题材与长度差异。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3) | 作者追查异常高频词，发现一篇中人名重复308次，说明生成伪影能推高词频。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3) | 分类方法的准确率差随被分类模型类型改变，Lasso在基础版明显落后而其他模型相近，属描述性。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=6) | 推测调优过程解释风格，没有测量中介量来检验路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=5) | 把文体差异转为Biber特征、相对词频和可分辨性。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=4) | 同时给出模型名、8B及70B和两种调优状态。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=5) | 用语法特征频率和词汇使用分布等检查同一风格差异。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3) | 同一人机来源判别任务另用随机森林和稀疏逻辑回归，两算法原理不同，输入均为Biber特征。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3) | HAP-E与CAP为不同文本集合，分别承担训练或跨语料测试，明确互换方向。这里仅指语料来源这个材料间因素。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2) | 同一首段进入六个模型，生成文本与同源人类第二段配对。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3) | 语料集合之间更换原文，每篇内部重复比较六模型和人类，两个语料均实施同一流程。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=4) | 图3在Llama中包含8B和70B分别对应基础与指令版的四种组合。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=4) | 图中展示模型各自相对人的差异，未给出按规模或调优状态跨另一维平均的边际效应。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3) | 在多模型上都比较两分类器，并明确指出基础版存在特异的准确率差异，未报告正式交互检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2) | 多体裁建库，未见先区组再组内分配不同模型。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=4) | 模型分行分列是展示，不是平衡次序的拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=6) | 现有模型差异没有自然分派、断点或中断设计。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3) | 报告测试集比例、随机森林与猜测基准，均未说明题材抽取或实验分配中的随机步骤。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2) | 每个保留的原文对应六个模型各一份，按完整配对保证来源间样本数相同。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2) | 固定首段输入、目标续写长度与人类参照段。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2) | 从同一篇内选相邻等长段落，将模型续写与同题材的后一段匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3) | 配对检验和分类用特征，没有将体裁等作为干扰协变量控制。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3) | 来源用于训练和测试。未说明作者或评分者在判断时被隐去身份。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3) | 每个输入每模型一次输出，无同一对象练习或反馈后表现轨迹。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2) | 逐篇生成没有说明会话重置或历史隔离步骤。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=5) | 第一段是续写材料，未操纵背景分布观察评价锚定。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2) | 固定前后两段的功能，没有评估位置偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3) | 续写任务未检验不考虑内容的普遍赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=5) | 词频倍率是语料统计，未检验量表端点或中间偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=6) | 目标是仿写风格，没有说明向模型隐藏目的的处理。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2) | 各模型使用共同首段和一致的风格、语气、措辞及长度要求，完整模板未附。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3) | 跨语料分类中多个基础版分类器只达50%猜测基线，另有二分类准确率集中在93%至98%，仅指经验表现。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3) | 两个分类器共用输入特征，未检验共同测量来源影响变量关系。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=4) | 配对Wilcoxon、Bonferroni和配对Cohen's d均有明确正文证据。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=6) | 比较同系列基础与调优版本以检查单由基础训练文本造成偏差的解释，作者承认无法隔离调优细节。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3) | 用已知作者来源核验语言特征能否区分人机，并在留出集报告混淆矩阵。只限来源区分。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3) | 用CAP及另一个模型和体裁的M4验证迁移边界。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=5) | 文本对为比较单位，各词按每千词标准化并与人类第二段比较。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3) | 随机森林中的随机不属于层级模型随机截距或斜率。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3) | 对同一原文对应的模型与人类文本逐对做Wilcoxon符号秩检验，差异分布以材料对为推断单位，无混合模型随机项。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3) | 初始每库12000篇，效应量事后报告，未作样本规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=5) | 去除过短或拒答条目，词频图另设百万词频率门槛。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=6) | 区分主语料与泛化语料，没有正式预注册或事前与探索分析划界。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=4) | 续写没有模型裁判选择项的位置轮换。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=5) | 控制篇幅和标准化词频不构成裁判长度偏好的测量。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2) | 指示模仿风格未测赞同用户而改变事实判断。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3) | 使用统计分类器判别来源，无模型自评或偏好测量。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2) | 明确把第一段作为文体样本提供给模型，限一个示范片段，并非给定问答对。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=6) | 致谢提及探索提示，正文没有可核实的等义提示对比或开发后冻结。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2) | 固定500词片段，无插入位置、证据深度或截断条件比较。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2) | 六个输出分别来自六种模型，无同配置多次抽样或解码参数。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=4) | 脚注明确单篇人名重复308次，使总频率增至人类的52倍，属实际退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=5) | 词形还原合并的是词汇变体，没有涉及LLM词元切分和子词概率。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=6) | 讨论训练集构成，未检验生成片段与训练材料的重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=4) | 部分二分类准确率高，没有跨代公开基准失去区分度的分析。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2) | 对拒答和不可用短响应实际筛查并排除，仅确认可用性和最低长度处理。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2) | 要求500词及语气风格，没有标签集合或字段化输出。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2) | 一般拒答在清洗中剔除，未判断安全拒答原因。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=1)、[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3) | 同源人类写作是直接行为参照，人机产出的风格差异是研究对象。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=4) | 虽有两种规模直接比较且结果趋同，没有多点规模曲线、跃迁或阈值分析。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=6) | 比较调优前后风格，不含奖励优化轨迹及真实目标对照。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=4) | 可辨识Llama 3的规模与基础或指令检查点，未据此推断GPT接口日期。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=6) | 文本续写是单次任务，讨论师生反复修改不属于已开展实验。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=1)　比较六种模型和人的语法、词汇与修辞风格。正文提出基础版与指令版差异及规模比较，未假定每一体裁都做了交互检验。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　对照PDF图1和方法。每篇截两段相邻约500词，第一段供各模型续写，第二段作人类参照。剔除拒答和过短文本后主语料8290篇、复核语料9615篇。66项特征做配对检验，另用M4。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)　图2给出25%测试集。人机文体对比还用了随机森林和Lasso。注脚点明单篇重复 Deborah 308次，另有套话开头影响词频。跨语料部分基础模型分类降至随机水平。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=4)　对照图3，Llama规模与调优状态组成四格，三角形表示相对人类的显著差异。表1中 Deborah 的52是相对人类的倍率，不是重复次数。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=5)　图4以人类每百万词中多于一次为纳入线，按词形还原合并变体并报每千词频率。语言学词形归并不等同于模型分词控制。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=6)　讨论以同系列基础版对比调优版，承认GPT不可得未调模型、调优过程不公开。致谢提探索合适提示，无敏感性实验细节。页末开始参考文献。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=7)　参考文献9至30。文中所指SI未附在这7页中。模型公告或编译日期不作运行日期。

## 已采纳的英文证据

### A1　自变量　·　1

在同一来源上比较人类与模型、不同参数量与指令调优状态。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　原引保留

> range of language production. As illustrated in Figure 1, from each text we extracted two consecutive chunks of roughly 500 words (split at sentence boundaries). The first chunk was provided to each LLM to give it context and a sample of the writing style. The LLMs were prompted to write 500 more words in the same style, tone, and diction; their generated

### A2　因变量　·　1

计66种语言特征、词频倍率与分类准确率。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　原引保留

> between the seven text sources in HAP-E (human chunk 2 and the six LLMs) achieved a test accuracy of 66%, compared to an expected accuracy of 14% from random guessing.

### A3　控制变量　·　1

所有模型接收同一首段，按约500词设定续写长度，限制题材与长度差异。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> The first chunk was provided to each LLM to give it context and a sample of the writing style.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> The LLMs were prompted to write 500 more words in the same style, tone, and diction; their generated

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> text was then compared to the next 500-word chunk of the human text.

### A4　混淆变量　·　1

作者追查异常高频词，发现一篇中人名重复308次，说明生成伪影能推高词频。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)　分页文本　本轮定位

> Llama base models have a tendency to repeat themselves, so Llama 3 8B uses Deborah at 52 times the rate of humans largely because of a single document repeating it 308 times.

### A5　调节变量　·　1

分类方法的准确率差随被分类模型类型改变，Lasso在基础版明显落后而其他模型相近，属描述性。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)　分页文本　本轮定位

> Typical accuracies achieved by random forests were 93–98% even when trained on HAP-E and tested on CAP or vice versa (SI Appendix Table S9).

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)　分页文本　本轮定位

> Lasso-penalized logistic regression classifiers attained similar performance for all LLMs except for the Llama base models, which had accuracies around 75% (SI Appendix Table S10).

### A7　操作性定义　·　1

把文体差异转为Biber特征、相对词频和可分辨性。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　原引保留

> range of language production. As illustrated in Figure 1, from each text we extracted two consecutive chunks of roughly 500 words (split at sentence boundaries). The first chunk was provided to each LLM to give it context and a sample of the writing style. The LLMs were prompted to write 500 more words in the same style, tone, and diction; their generated

### A8　水平数与类型　·　1

同时给出模型名、8B及70B和两种调优状态。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　原引保留

> We used six LLMs: GPT-4o and GPT-4o Mini (21, 22) and Meta Llama 3 8B, 70B, 8B Instruct, and 70B Instruct (23), producing six LLM-authored texts for each human-authored text.

### A9　单一操作化的风险　·　1

用语法特征频率和词汇使用分布等检查同一风格差异。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　原引保留

> subtitles (24). The HAP-E corpus was used for our primary analyses, while CAP was used to evaluate the generalizability of the results to different texts. The LLMs sometimes refused to respond to prompts or gave short, unusable answers; after

### A10　单一方法的风险　·　1

同一人机来源判别任务另用随机森林和稀疏逻辑回归，两算法原理不同，输入均为Biber特征。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)　分页文本　本轮定位

> Typical accuracies achieved by random forests were 93–98% even when trained on HAP-E and tested on CAP or vice versa (SI Appendix Table S9).

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)　分页文本　本轮定位

> Lasso-penalized logistic regression classifiers attained similar performance for all LLMs except for the Llama base models, which had accuracies around 75% (SI Appendix Table S10).

### B1　不同实验单位间的条件比较　·　1

HAP-E与CAP为不同文本集合，分别承担训练或跨语料测试，明确互换方向。这里仅指语料来源这个材料间因素。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> The HAP-E corpus was used for our primary analyses, while CAP was used to evaluate the generalizability of the results to different texts.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)　分页文本　本轮定位

> Typical accuracies achieved by random forests were 93–98% even when trained on HAP-E and tested on CAP or vice versa (SI Appendix Table S9).

### B2　同一实验单位的配对与重复测量　·　1

同一首段进入六个模型，生成文本与同源人类第二段配对。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> The first chunk was provided to each LLM to give it context and a sample of the writing style.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> The LLMs were prompted to write 500 more words in the same style, tone, and diction; their generated

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> text was then compared to the next 500-word chunk of the human text.

### B3　混合设计　·　1

语料集合之间更换原文，每篇内部重复比较六模型和人类，两个语料均实施同一流程。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> The HAP-E corpus was used for our primary analyses, while CAP was used to evaluate the generalizability of the results to different texts.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)　分页文本　本轮定位

> Typical accuracies achieved by random forests were 93–98% even when trained on HAP-E and tested on CAP or vice versa (SI Appendix Table S9).

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> We used six LLMs: GPT-4o and GPT-4o Mini (21, 22) and Meta Llama 3 8B, 70B, 8B Instruct, and 70B Instruct (23), producing six LLM-authored texts for each human-authored text.

### B4　因子设计　·　1

图3在Llama中包含8B和70B分别对应基础与指令版的四种组合。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> We used six LLMs: GPT-4o and GPT-4o Mini (21, 22) and Meta Llama 3 8B, 70B, 8B Instruct, and 70B Instruct (23), producing six LLM-authored texts for each human-authored text.

### B6　交互作用　·　1

在多模型上都比较两分类器，并明确指出基础版存在特异的准确率差异，未报告正式交互检验。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)　分页文本　本轮定位

> Typical accuracies achieved by random forests were 93–98% even when trained on HAP-E and tested on CAP or vice versa (SI Appendix Table S9).

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)　分页文本　本轮定位

> Lasso-penalized logistic regression classifiers attained similar performance for all LLMs except for the Llama base models, which had accuracies around 75% (SI Appendix Table S10).

### C2　平衡　·　1

每个保留的原文对应六个模型各一份，按完整配对保证来源间样本数相同。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> We used six LLMs: GPT-4o and GPT-4o Mini (21, 22) and Meta Llama 3 8B, 70B, 8B Instruct, and 70B Instruct (23), producing six LLM-authored texts for each human-authored text.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> The LLMs sometimes refused to respond to prompts or gave short, unusable answers; after these were removed, there were n = 8, 290 HAP-E texts and n = 9, 615 CAP texts with outputs from all LLMs.

### C3　恒定　·　1

固定首段输入、目标续写长度与人类参照段。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> The first chunk was provided to each LLM to give it context and a sample of the writing style.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> The LLMs were prompted to write 500 more words in the same style, tone, and diction; their generated

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> text was then compared to the next 500-word chunk of the human text.

### C4　匹配　·　1

从同一篇内选相邻等长段落，将模型续写与同题材的后一段匹配。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> The first chunk was provided to each LLM to give it context and a sample of the writing style.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> The LLMs were prompted to write 500 more words in the same style, tone, and diction; their generated

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> text was then compared to the next 500-word chunk of the human text.

### E5　提示编制与评分线索的影响　·　1

各模型使用共同首段和一致的风格、语气、措辞及长度要求，完整模板未附。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> The first chunk was provided to each LLM to give it context and a sample of the writing style.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> The LLMs were prompted to write 500 more words in the same style, tone, and diction; their generated

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> text was then compared to the next 500-word chunk of the human text.

### E6　天花板与地板效应　·　1

跨语料分类中多个基础版分类器只达50%猜测基线，另有二分类准确率集中在93%至98%，仅指经验表现。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)　分页文本　原引保留

> Generalization across corpora. When each pairwise random forest was used to classify arXiv preprints from the M4 corpus, accuracy dropped significantly. Random forests trained on instruction-tuned LLMs were able to classify M4’s GPT-3.5 output with greater-than-chance accuracy, but models trained on the Llama base outputs attained only 50% accuracy, equal

### F1　统计结论效度　·　1

配对Wilcoxon、Bonferroni和配对Cohen's d均有明确正文证据。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　原引保留

> Differences between LLM and human use of features were tested for statistical significance with the paired Wilcoxon signed-rank test with Bonferroni multiple comparison correction.

### F2　内部效度　·　1

比较同系列基础与调优版本以检查单由基础训练文本造成偏差的解释，作者承认无法隔离调优细节。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=6)　分页文本　本轮定位

> While we do not have access to untuned versions of GPT, comparisons between Llama’s base and tuned models emphasize the degree to which instruction tuning pushes models to produce text that reads unlike a human.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=6)　分页文本　本轮定位

> This suggests that differences in style are not simply due to the selection of texts for training the base models, but due to the instruction-tuning process.

### F3　构念效度　·　1

用已知作者来源核验语言特征能否区分人机，并在留出集报告混淆矩阵。只限来源区分。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> Overall, only 4.2% of LLM texts were falsely classified as human, and only 9.8% of human texts were falsely classified as LLMs.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)　分页文本　本轮定位

> Confusion matrix for a random forest classifying HAP-E texts by their linguistic and rhetorical features, evaluated on the test set (25% of the HAP-E corpus, including n = 14, 535 human and LLM texts).

### F4　外部效度　·　1

用CAP及另一个模型和体裁的M4验证迁移边界。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> The HAP-E corpus was used for our primary analyses, while CAP was used to evaluate the generalizability of the results to different texts.

### G1　分析单位　·　1

文本对为比较单位，各词按每千词标准化并与人类第二段比较。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=5)　分页文本　原引保留

> Rates of word use by different LLMs (per 1,000 words) compared to the human use of each word in chunk 2, in the HAP-E corpus (log scale).

### G3　材料作为随机效应　·　1

对同一原文对应的模型与人类文本逐对做Wilcoxon符号秩检验，差异分布以材料对为推断单位，无混合模型随机项。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> Differences between LLM and human use of features were tested for statistical significance with the paired Wilcoxon signed-rank test with Bonferroni multiple comparison correction.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> producing six LLM-authored texts for each human-authored text.

### G5　研究者自由度　·　1

去除过短或拒答条目，词频图另设百万词频率门槛。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> The LLMs sometimes refused to respond to prompts or gave short, unusable answers; after these were removed, there were n = 8, 290 HAP-E texts and n = 9, 615 CAP texts with outputs from all LLMs.

### J5　少样本示例选择与排列　·　1

明确把第一段作为文体样本提供给模型，限一个示范片段，并非给定问答对。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> The first chunk was provided to each LLM to give it context and a sample of the writing style.

### J9　生成重复与文本退化　·　1

脚注明确单篇人名重复308次，使总频率增至人类的52倍，属实际退化。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=3)　分页文本　本轮定位

> Llama base models have a tendency to repeat themselves, so Llama 3 8B uses Deborah at 52 times the rate of humans largely because of a single document repeating it 308 times.

### J13　指令遵循　·　1

对拒答和不可用短响应实际筛查并排除，仅确认可用性和最低长度处理。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> The LLMs sometimes refused to respond to prompts or gave short, unusable answers; after these were removed, there were n = 8, 290 HAP-E texts and n = 9, 615 CAP texts with outputs from all LLMs.

### J16　模型作为被试的范式定位　·　1

同源人类写作是直接行为参照，人机产出的风格差异是研究对象。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> The first chunk was provided to each LLM to give it context and a sample of the writing style.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> The LLMs were prompted to write 500 more words in the same style, tone, and diction; their generated

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> text was then compared to the next 500-word chunk of the human text.

### J19　评估可复现性与版本依赖　·　1

可辨识Llama 3的规模与基础或指令检查点，未据此推断GPT接口日期。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_014.pdf#page=2)　分页文本　本轮定位

> We used six LLMs: GPT-4o and GPT-4o Mini (21, 22) and Meta Llama 3 8B, 70B, 8B Instruct, and 70B Instruct (23), producing six LLM-authored texts for each human-authored text.

