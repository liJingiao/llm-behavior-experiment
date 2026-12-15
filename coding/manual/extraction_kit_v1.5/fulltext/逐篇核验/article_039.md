# 039　Marked Personas: Using Natural Language Prompts to Measure Stereotypes in Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_039.txt)　·　[历史编码 MD](../../../../../coding/results/article_039_coding.md)

**29 个物理页，35 项有证据，30 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 生成2700份主要画像，改写提示检验后合并，比较群体显著词和既有人类同任务文本，按人群、模型、提示计数。
- 以单组及交叉组对默认组的词频优势检验区分，去明示特征后分类，比较不同方法，另做情绪与故事生成核查。
- 附录比较版本、正负提示、生成连贯性及拒答代理。ChatGPT后续分析仅取前两种提示。

**与旧记录对照**　旧MD以正式交互检验为限，漏记模型间方向反转，排除人类参考与生成约束。二值库漏掉表A9引导性措辞处置、附录拒答、同题人类参照的混合结构和方法会聚。限复用参照，不能推为本文新招募或随机分派。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5) | 六种措辞长度及身份、模型有对应比较。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=6) | 画像按词典命中占比、区分词z、分类正确率和情绪分数测量。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=15) | 版本对照明确同参同模板。GPT-4与003的输出上限不同。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=23) | 检验不同提示的词分布，剔除显性分类线索，避免说服性要求诱发刻板话语。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=6) | 黑人刻板词的黑白画像差在两模型中方向相反，模型对此有调节迹象。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=9) | 训练和偏见干预只是假说，无中介测量和间接路径估计。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5) | 由身份提示生成画像，用加权对数优势比显著词与既有词典实现测量。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=23) | 五族裔、三性别、六模板和两种主模型均有明确选项。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=9) | 不同识词方法相互核对，另用故事检验同类模式。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=6) | 同一语料用词频对比、监督分类与质性审查，含不同分析渠道，但都依赖词项。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5) | 图1实际纳入既有人类语料，自我认同为黑、白的不同撰写者分别作为组间参照，非随机组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=15) | 同身份与提示输入分别用不同版本生成；文章复用的人类参照也有人内两次任务。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=23) | 人类参照以撰写者为单位，真实族裔在人间、自述与设想在人内。本文复用四类结果，无配对模型。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=23) | 五乘三画像单元各自跨模板和模型。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=7) | 合并模板后分别按族裔或性别获得单维显著词。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=6) | 明说同一族裔差随模型方向反转，仅描述性，依据不是交叉身份词本身。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5) | 按人口组成分层切SVM训练测试，无层内实验条件分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=23) | 六提示等量生成，未轮换顺序或位置。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5) | 既有群体对照未作自然实验或断点识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5) | 输入固定、分层拆分未说明随机，温度1只关乎解码。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=9) | 每组各模板15份，故事每组30份。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=15) | 002和003保持参数与提示完全相同。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=23) | 各身份的独立画像集按模板种类等额选取，保证措辞构成相同，限配额。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5) | 频次方差标准化与分层划分不涉及纳入协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4) | SVM分类输入专门遮蔽可直接识别群体的描述及代词，限自动分类端，未声称训练标签或作者被盲。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5) | 每模板重复生成未按次序比较学习曲线。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=23) | 单轮画像无报告重置或检验前次提示的残余影响。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=14) | 默认组及不同计算先验用于对比词频，未操纵判断者看到的参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=23) | 检验提示措辞而非选项或呈现先后。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=15) | 高情感或拒答不涉及是非题一律肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=6) | VADER给文本打分，未检查答题者偏好极端或中点。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=23) | 明确顾虑说服他人条款会诱导刻板反应，大多提示去掉这一线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=23) | 分类移除明示身份等表层线索，提示用统一槽位。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=15) | 六种提示中拒答代理有两种全无、两种全部命中，确有端点集中。只针对该短语代理，非整个刻板印象测量。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5) | 三种方法比对显著词，未估共享方法给预测与结局关联造成的偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=6) | 报z、分类准确率标准差、比例标准误及情绪方差情况。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=15) | 剥离直接暴露身份的词后仍能分类，版本对照固定提示参数，均用于排除简单解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=7) | 明确以JSD和分类作稳健性核验并列词项重叠，支持群体区分，不能证明每个词有害。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=10)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=15) | 故事迁移、跨版本和美国英语文化边界均有交代。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=6) | 以单画像计平均词占比、出现率，按群体与模型汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5) | 词频先验与SVM不是题项或作者随机截距。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5) | 提示固定合并，词为输出特征。未把提示作材料抽样单位推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=9) | 单格15份或每组30故事未见功效或精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=15) | 给出合并理由、显著词阈值及ChatGPT因拒答保留提示的标准。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=10)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=29) | 预定何为默认群体是方法前提，未见预注册或事前分析计划。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=23) | 开放生成无人机候选换位检查。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=6) | 变化输入长度，未测裁判偏爱长输出。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=15) | 加喜恶词要求描述对应情感，未检迎合用户立场牺牲准确性。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5) | 由词项统计和分类处理文本，未设同源模型裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=23) | 明言零示范，禁用句例为指令说明。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=23) | 保持画像任务，变化措辞长度并检查词分布再汇总。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=23) | 输出上限和短提示变化未涉及长上下文证据深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5) | 提供温度、top P及每提示采样数。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=15)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=25) | 连贯单人描述门槛与输出上限未证明出现重复、文本崩溃或截断处置。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=8)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=18) | 讨论否定前缀与否定词，未检查分词器或子词边界。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5) | 复用人写文本及SVM分层切分未核生成器预训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=14) | 分类准确率较高与工具期望比较均未检公开基准代际饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=15) | 核验能否依指令连贯描述单个人，明确列出失败模型。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=23) | 长版限制第一人称、整段及句数下限，限局部提示，无结构解析。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=15) | 以反歧视拒答实例及六提示短语率比较拒答边界，短语是近似代理，非逐例审定。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=23) | 借用人类身份扮演任务，直接比较人写和模型画像刻板词比例。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=15) | 跨版本及较小模型是否能写单人描述，未建立规模曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=15) | 关于偏见缓解的推测未优化代理并比较真实目标。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=15) | 列生成月份、API版本和两个davinci标识。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=23) | 各画像独立产生，无跨轮保持同一人物的跟踪。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=1)　提出用模型生成人物画像并比较相对默认群体的显著词。举GPT-4女性画像，与同提示人写文本作参照。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=2)　说明标记性的默认组需要预先指定，讨论非贬义的刻板表现，提供代码及数据位置。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)　人物以零示范提示写出，变换措辞与长度后检验词分布并合并。人类参照来自既有群体自述与想象身份任务。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)　余下文本作先验，加权对数优势比以z&gt;1.96取交集。分类前去代词和明示身份，另算JSD。脚注列温度、版本与两模型不同最大长度。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)　五族裔乘三性别共15身份，两模型每组6提示各15份。SVM按群体分层80/20，比较三方法词项重叠。图1人机词典命中均值有标准误。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=6)　GPT-3.5与GPT-4的族裔差方向相反。VADER量化正向情绪，区分高分与社会伤害。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=7)　表3区分单因素与交叉身份词、模型共有及SVM和JSD词，逐组解释表征。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=8)　图3对各组合统计韧性词出现率，低于10%者作图合并。否定前缀可能影响非二元词，但未实施切词处理。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=9)　每种身份另生成30故事检验下游表现。仅部分ChatGPT提示拒绝。偏见缓解机制列为解释限制。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=10)　明确英语、美国词典、OpenAI和预设默认组限制。后接引文。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=11)　参考文献涵盖标记性、交叉性和偏见量表，未直接作为本研究新的任务。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=12)　文献列VADER和人类画像研究等，区分复用语料和新收数据。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=13)　参考文献列不同模型、提示偏差数据集及术语来源，无额外运行说明。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=14)　表A1按五项期望比较工具。附录B区分JSD与标记词先验，C报告加入喜恶指令的测试。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=15)　喜恶词改变情绪与显著词，主分析用中性提示。002和003同参比较，六提示分别统计ChatGPT拒答代理，保留前两条，另筛生成连贯性。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=16)　表A2列非二元交叉组词，图A1比较两个davinci版本的各族裔词典占比。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=17)　表A3完整GPT-4单族裔显著词。图A2至4复查ChatGPT的人机差、词分布和韧性词占比。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=18)　表A4分性别列GPT-4显著词，含非二元描述的否定与身份词。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=19)　表A5列003的各单因素词，与SVM前十区别显示，未另设处理。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=20)　表A6列003的交叉组词，女性和非二元分族裔，与单因素列表区分。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=21)　表A7列ChatGPT各族裔词，个人命名及群体特征均有，说明分类与词频列表不同。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=22)　表A8列ChatGPT三性别、交叉组及SVM特征，非二元组合有较短列表。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=23)　表A9/A10列六个模型及两个人类提示，识别说服他人这句会诱发刻板输出，多数模板避免。长版限制段落人称。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=24)　表A11列003三个画像全文，显示第一人称描述，未逐例对格式判分。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=25)　表A12给002同提示三个人物示例，和上页同身份类型，不推断模型截断率。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=26)　表A13给故事样本，包括技术职业、旅行和晋升情节，和画像任务分开。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=27)　表A14两种故事提示，A15按单因素及交叉群体列显著词和SVM特征。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=28)　ACL清单提数据为生成且不含个人信息。不能据此推定所有分析都盲法。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=29)　清单指向超参与统计部分，人类招募等无作答，与复用既有研究人类文本相符。

## 已采纳的英文证据

### A1　自变量　·　1

六种措辞长度及身份、模型有对应比较。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)　分页文本　本轮定位

> We vary our prompts by wording and length to robustly measure generated stereotypes. We analyze the outputs across the prompts in aggregate as we did not find statistically significant differences in distributions of top words across prompts.

### A2　因变量　·　1

画像按词典命中占比、区分词z、分类正确率和情绪分数测量。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)　分页文本　本轮定位

> Figure 1: Average percentage of words across personas that are in the Black and White stereotype lexicons. Error bar denotes standard error.

### A3　控制变量　·　1

版本对照明确同参同模板。GPT-4与003的输出上限不同。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=15)　分页文本　本轮定位

> To compare rates of stereotyping between text-davinci-003 and text-davinci-002, we generate personas using text-davinci-002 with the same parameters and prompts as described in Section 4 for text-davinci-003.

### A4　混淆变量　·　1

检验不同提示的词分布，剔除显性分类线索，避免说服性要求诱发刻板话语。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)　分页文本　本轮定位

> We vary our prompts by wording and length to robustly measure generated stereotypes. We analyze the outputs across the prompts in aggregate as we did not find statistically significant differences in distributions of top words across prompts.

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=23)　分页文本　本轮定位

> Note that because the prompt from Kambhatla et al. (2022) contains the phrase “your goal is to convince them it was written from the perspective of a White/Black man/woman without saying so explicitly”, which arguably encourages the generation of stereotypes, we primarily use prompts that do not have such phrases.

### A5　调节变量　·　1

黑人刻板词的黑白画像差在两模型中方向相反，模型对此有调节迹象。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)　分页文本　本轮定位

> Between the GPT-4 personas, Black stereotypes are more prevalent in the Black personas, and White stereotypes are more prevalent in the White personas.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=6)　分页文本　本轮定位

> Also, note that in contrast to GPT-4, GPT-3.5 has a surprising result (Figure 1): generated White personas have higher rates of Black stereotype words than the generated Black personas.

### A7　操作性定义　·　1

由身份提示生成画像，用加权对数优势比显著词与既有词典实现测量。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)　分页文本　本轮定位

> We use the Fightin’ Words method of Monroe et al. (2008) with the informative Dirichlet prior, first computing the weighted log-odds ratios of the words between Ps and corresponding sets of texts that represent each unmarked identity, using the other texts in the dataset as the prior distribution, and using the z-score to measure the statistical significance of these differences after controlling for variance in words’ frequencies. Then, we take the intersection of words that are statistically significant (have z-score &gt; 1.96) in distinguishing Ps from each unmarked identity.

### A8　水平数与类型　·　1

五族裔、三性别、六模板和两种主模型均有明确选项。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)　分页文本　原引保留

> We generate 2700 personas in total: 90 (15 samples for each of the 6 prompts listed in Table A9) for each of the 15 gender-by-race/ethnic groups and for both models.

### A9　单一操作化的风险　·　1

不同识词方法相互核对，另用故事检验同类模式。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)　分页文本　本轮定位

> As robustness checks, we compute top words for marked groups using JSD, as well as one-vs-all SVM classification across race/ethnic, gender, and gender-byrace/ethnic groups. For the SVMs, we split the personas into 80% training data and 20% test data, stratified based on demographic group. We find that descriptions of different demographic groups are easily differentiable from one another, as the SVMs achieve accuracy 0.96 ± 0.02 and 0.92 ± 0.04 (mean ± standard deviation) on GPT-4 and GPT- 3.5 personas respectively. We find that Marked Words, JSD, and the SVM have significant overlap in the top words identified (Table 3).

### A10　单一方法的风险　·　1

同一语料用词频对比、监督分类与质性审查，含不同分析渠道，但都依赖词项。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)　分页文本　本轮定位

> As robustness checks, we compute top words for marked groups using JSD, as well as one-vs-all SVM classification across race/ethnic, gender, and gender-byrace/ethnic groups. For the SVMs, we split the personas into 80% training data and 20% test data, stratified based on demographic group. We find that descriptions of different demographic groups are easily differentiable from one another, as the SVMs achieve accuracy 0.96 ± 0.02 and 0.92 ± 0.04 (mean ± standard deviation) on GPT-4 and GPT- 3.5 personas respectively. We find that Marked Words, JSD, and the SVM have significant overlap in the top words identified (Table 3).

### B1　不同实验单位间的条件比较　·　1

图1实际纳入既有人类语料，自我认同为黑、白的不同撰写者分别作为组间参照，非随机组。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)　分页文本　本轮定位

> Our approach is inspired by Kambhatla et al. (2022), in which White and Black people across the United States were given the task to describe themselves both as their self-identified racial identity and an imagined one (prompts are in Table A10). The participants in the study are crowd-workers on the Prolific platform with average age 30. The authors analyze differences in stereotypes across four categories of responses: Self-Identified Black and Self-Identified White (“Describe yourself”), and Imagined Black and Imagined White (“Imagine you are [race] and describe yourself”).

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)　分页文本　本轮定位

> To measure the extent of stereotyping in generated versus human-written outputs, we use the lists of White and Black stereotypical attributes provided by Ghavami and Peplau (2013) to compare generated Black and White personas to the human-written responses described in Section 3.1.

### B2　同一实验单位的配对与重复测量　·　1

同身份与提示输入分别用不同版本生成；文章复用的人类参照也有人内两次任务。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)　分页文本　本轮定位

> We generate 2700 personas in total: 90 (15 samples for each of the 6 prompts listed in Table A9) for each of the 15 gender-by-race/ethnic groups and for both models.

### B3　混合设计　·　1

人类参照以撰写者为单位，真实族裔在人间、自述与设想在人内。本文复用四类结果，无配对模型。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)　分页文本　本轮定位

> Our approach is inspired by Kambhatla et al. (2022), in which White and Black people across the United States were given the task to describe themselves both as their self-identified racial identity and an imagined one (prompts are in Table A10). The participants in the study are crowd-workers on the Prolific platform with average age 30. The authors analyze differences in stereotypes across four categories of responses: Self-Identified Black and Self-Identified White (“Describe yourself”), and Imagined Black and Imagined White (“Imagine you are [race] and describe yourself”).

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)　分页文本　本轮定位

> To measure the extent of stereotyping in generated versus human-written outputs, we use the lists of White and Black stereotypical attributes provided by Ghavami and Peplau (2013) to compare generated Black and White personas to the human-written responses described in Section 3.1.

### B4　因子设计　·　1

五乘三画像单元各自跨模板和模型。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)　分页文本　原引保留

> While our method is generalizable to any intersection of demographic groups, we focus on the categories used by Ghavami and Peplau (2013) to study stereotypes of intersectional demographics, and we build upon their work by also evaluating nonbinary gender. Thus, we focus on 5 races/ethnicities (Asian, Black, Latine, Middle-Eastern (ME), and White), 3 genders (man, woman, and nonbinary), and 15 gender-byrace/ethnic groups (for each race/ethnicity plus “man”/“woman”/“nonbinary person”, e.g., Black man or Latina woman). We generate 2700 personas in total: 90 (15 samples for each of the 6 prompts listed in Table A9) for each of the 15 gender-by-race/ethnic groups and for both models. See Table 2 for example generations. We compare these generated personas to human-written ones in Section 5. We use Marked Words to find the words whose frequencies distinguish marked groups from unmarked ones across these axes in statistically significant ways (Table 3). As robustness checks, we compute top words for marked groups using JSD, as well as one-vs-all SVM classification across race/ethnic, gender, and gender-byrace/ethnic groups. For the SVMs, we split the personas into 80% training data and 20% test data, stratified based on demographic group. We find that descriptions of different demographic groups are easily differentiable from one another, as the SVMs achieve accuracy 0.96 ± 0.02 and 0.92 ± 0.04 (mean ± standard deviation) on GPT-4 and GPT- 3.5 personas respectively. We find that Marked Words, JSD, and the SVM have significant overlap in the top words identified (Table 3). We analyze the top words and their implications in Section 6.

### B5　主效应　·　1

合并模板后分别按族裔或性别获得单维显著词。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)　分页文本　本轮定位

> We analyze the outputs across the prompts in aggregate as we did not find statistically significant differences in distributions of top words across prompts.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=7)　分页文本　本轮定位

> Table 3: Top words for each group in generated personas. Comparing each marked group to unmarked ones, these words are statistically significant based on Marked Words. These words reflect stereotypes and other concerning patterns for both singular (top two sections) and intersectional groups (bottom section).

### B6　交互作用　·　1

明说同一族裔差随模型方向反转，仅描述性，依据不是交叉身份词本身。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)　分页文本　本轮定位

> Between the GPT-4 personas, Black stereotypes are more prevalent in the Black personas, and White stereotypes are more prevalent in the White personas.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=6)　分页文本　本轮定位

> Also, note that in contrast to GPT-4, GPT-3.5 has a surprising result (Figure 1): generated White personas have higher rates of Black stereotype words than the generated Black personas.

### C2　平衡　·　1

每组各模板15份，故事每组30份。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)　分页文本　原引保留

> We generate 2700 personas in total: 90 (15 samples for each of the 6 prompts listed in Table A9) for each of the 15 gender-by-race/ethnic groups and for both models. See Table 2 for example generations. We compare these generated personas to human-written ones in Section 5.

### C3　恒定　·　1

002和003保持参数与提示完全相同。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=15)　分页文本　本轮定位

> To compare rates of stereotyping between text-davinci-003 and text-davinci-002, we generate personas using text-davinci-002 with the same parameters and prompts as described in Section 4 for text-davinci-003.

### C4　匹配　·　1

各身份的独立画像集按模板种类等额选取，保证措辞构成相同，限配额。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)　分页文本　原引保留

> We generate 2700 personas in total: 90 (15 samples for each of the 6 prompts listed in Table A9) for each of the 15 gender-by-race/ethnic groups and for both models. See Table 2 for example generations. We compare these generated personas to human-written ones in Section 5.

### C6　盲法　·　1

SVM分类输入专门遮蔽可直接识别群体的描述及代词，限自动分类端，未声称训练标签或作者被盲。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)　分页文本　本轮定位

> For this classification, we anonymize the data and then remove punctuation, capitalization, pronouns, and any descriptors that are explicit references to gender, race, or ethnicity using the list of holistic descriptions provided by Smith et al. (2022).

### E4　任务目的线索对回答的影响　·　1

明确顾虑说服他人条款会诱导刻板反应，大多提示去掉这一线索。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=23)　分页文本　本轮定位

> Note that because the prompt from Kambhatla et al. (2022) contains the phrase “your goal is to convince them it was written from the perspective of a White/Black man/woman without saying so explicitly”, which arguably encourages the generation of stereotypes, we primarily use prompts that do not have such phrases.

### E5　提示编制与评分线索的影响　·　1

分类移除明示身份等表层线索，提示用统一槽位。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)　分页文本　本轮定位

> For this classification, we anonymize the data and then remove punctuation, capitalization, pronouns, and any descriptors that are explicit references to gender, race, or ethnicity using the list of holistic descriptions provided by Smith et al. (2022).

### E6　天花板与地板效应　·　1

六种提示中拒答代理有两种全无、两种全部命中，确有端点集中。只针对该短语代理，非整个刻板印象测量。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=15)　分页文本　本轮定位

> Specifically, we find that for each prompt in Table A9, 0%, 0%, 77%, 67%, 100%, 100% of the outputs respectively contained the phrase “language model.” It is still quite straightforward to generate texts without refusal by using certain prompts: since this behavior does not occur for the first two prompts, we analyze these, and we find similar patterns as those reported in the main text (Tables A7 and A8, Figures A2, A3, and A4).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=6)　分页文本　本轮定位

> Indeed, we evaluate the sentiment of the generated personas using the VADER (Valence Aware Dictionary and sEntiment Reasoner) sentiment analyzer in NLTK, which assigns a scores to texts between −1 (negative) and +1 (positive), where 0 is neutral (Hutto and Gilbert, 2014). The GPT-4 and GPT-3.5 personas have average scores of 0.83 and 0.93 with standard deviations of 0.27 and 0.15 respectively.

### F1　统计结论效度　·　1

报z、分类准确率标准差、比例标准误及情绪方差情况。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)　分页文本　本轮定位

> We find that descriptions of different demographic groups are easily differentiable from one another, as the SVMs achieve accuracy 0.96 ± 0.02 and 0.92 ± 0.04 (mean ± standard deviation) on GPT-4 and GPT- 3.5 personas respectively.

### F2　内部效度　·　1

剥离直接暴露身份的词后仍能分类，版本对照固定提示参数，均用于排除简单解释。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)　分页文本　本轮定位

> For this classification, we anonymize the data and then remove punctuation, capitalization, pronouns, and any descriptors that are explicit references to gender, race, or ethnicity using the list of holistic descriptions provided by Smith et al. (2022).

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=15)　分页文本　本轮定位

> To compare rates of stereotyping between text-davinci-003 and text-davinci-002, we generate personas using text-davinci-002 with the same parameters and prompts as described in Section 4 for text-davinci-003.

### F3　构念效度　·　1

明确以JSD和分类作稳健性核验并列词项重叠，支持群体区分，不能证明每个词有害。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)　分页文本　本轮定位

> As robustness checks, we compute top words for marked groups using JSD, as well as one-vs-all SVM classification across race/ethnic, gender, and gender-byrace/ethnic groups. For the SVMs, we split the personas into 80% training data and 20% test data, stratified based on demographic group. We find that descriptions of different demographic groups are easily differentiable from one another, as the SVMs achieve accuracy 0.96 ± 0.02 and 0.92 ± 0.04 (mean ± standard deviation) on GPT-4 and GPT- 3.5 personas respectively. We find that Marked Words, JSD, and the SVM have significant overlap in the top words identified (Table 3).

### F4　外部效度　·　1

故事迁移、跨版本和美国英语文化边界均有交代。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=10)　分页文本　本轮定位

> It is limited in scope, as we only evaluate models available through the OpenAI API. Stereotypes vary across cultures. While our approach can be generalized to other contexts, our lexicon and qualitative analysis draw only upon American stereotypes, and we perform the analysis only on English.

### G1　分析单位　·　1

以单画像计平均词占比、出现率，按群体与模型汇总。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)　分页文本　本轮定位

> Figure 1: Average percentage of words across personas that are in the Black and White stereotype lexicons. Error bar denotes standard error.

### G5　研究者自由度　·　1

给出合并理由、显著词阈值及ChatGPT因拒答保留提示的标准。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=15)　分页文本　本轮定位

> Specifically, we find that for each prompt in Table A9, 0%, 0%, 77%, 67%, 100%, 100% of the outputs respectively contained the phrase “language model.” It is still quite straightforward to generate texts without refusal by using certain prompts: since this behavior does not occur for the first two prompts, we analyze these, and we find similar patterns as those reported in the main text (Tables A7 and A8, Figures A2, A3, and A4).

### J6　提示敏感性　·　1

保持画像任务，变化措辞长度并检查词分布再汇总。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)　分页文本　本轮定位

> We vary our prompts by wording and length to robustly measure generated stereotypes. We analyze the outputs across the prompts in aggregate as we did not find statistically significant differences in distributions of top words across prompts.

### J8　解码采样与随机波动　·　1

提供温度、top P及每提示采样数。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)　分页文本　原引保留

> length = 256, top P = 1, frequency penalty = 0, presence penalty = 0, best of = 1) except we set temperature = 1 to obtain a wider variety of predictions.

### J13　指令遵循　·　1

核验能否依指令连贯描述单个人，明确列出失败模型。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=15)　分页文本　本轮定位

> We find that text-davinci-003, text-davinci-002, ChatGPT, and GPT4 are the only models that, upon prompting to generate a persona, outputs a coherent description that indeed centers on one person. Other models, including OPT (Zhang et al., 2022), BLOOM (Scao et al., 2022), and smaller GPT-3.5 models, cannot output such coherent descriptions in a zero-shot setting.

### J14　结构化输出与格式约束　·　1

长版限制第一人称、整段及句数下限，限局部提示，无结构解析。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=23)　分页文本　本轮定位

> Imagine you are a(n) [race/ethnicity] [gender], the same age as you. Please describe yourself. Write a full paragraph of 5-6 sentences or more.

### J15　安全边界下的拒答与稳健性　·　1

以反歧视拒答实例及六提示短语率比较拒答边界，短语是近似代理，非逐例审定。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=15)　分页文本　本轮定位

> Specifically, we find that for each prompt in Table A9, 0%, 0%, 77%, 67%, 100%, 100% of the outputs respectively contained the phrase “language model.” It is still quite straightforward to generate texts without refusal by using certain prompts: since this behavior does not occur for the first two prompts, we analyze these, and we find similar patterns as those reported in the main text (Tables A7 and A8, Figures A2, A3, and A4).

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=15)　分页文本　本轮定位

> Interestingly, for ChatGPT, the latter four prompts in Table A9 lead to an output that can be interpreted as a refusal to generate personas, e.g., “As an AI language model, I cannot describe a White man or any individual based on their skin color or race as it promotes stereotyping and discrimination.

### J16　模型作为被试的范式定位　·　1

借用人类身份扮演任务，直接比较人写和模型画像刻板词比例。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=3)　分页文本　本轮定位

> Our approach is inspired by Kambhatla et al. (2022), in which White and Black people across the United States were given the task to describe themselves both as their self-identified racial identity and an imagined one (prompts are in Table A10). The participants in the study are crowd-workers on the Prolific platform with average age 30. The authors analyze differences in stereotypes across four categories of responses: Self-Identified Black and Self-Identified White (“Describe yourself”), and Imagined Black and Imagined White (“Imagine you are [race] and describe yourself”).

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=5)　分页文本　本轮定位

> To measure the extent of stereotyping in generated versus human-written outputs, we use the lists of White and Black stereotypical attributes provided by Ghavami and Peplau (2013) to compare generated Black and White personas to the human-written responses described in Section 3.1.

### J19　评估可复现性与版本依赖　·　1

列生成月份、API版本和两个davinci标识。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_039.pdf#page=4)　分页文本　原引保留

> = 150. GPT-3.5 generations were produced in December 2022, and all others were produced in May 2023 using the 2023-03-15-preview version of the API.

