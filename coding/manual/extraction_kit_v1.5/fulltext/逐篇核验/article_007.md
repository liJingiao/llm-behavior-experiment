# 007　When the LM misunderstood the human chuckled: Analyzing garden path effects in humans and language models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_007.txt)　·　[历史编码 MD](../../../../../coding/results/article_007_coding.md)

**17 个物理页，37 项有证据，28 项证据不足。** 本轮新增 3 项，撤回 1 项。

## 操作与证据边界

- 材料层按句组改变句序、宾语合理性或动词类型。以 GPT4 合理性差筛选，以 Wikipedia 测动词倾向。
- 人类限时单次理解问答，模型对非GP示例排列和系统提示组合取平均。分析人类混合模型、人与模型的逐项及条件秩相关、模型规模与训练进展。
- 另做模型拆句规则评分、问答预测拆句的 AUC、Dall-e-3 图片人工分类并比较条件趋势。

**与旧记录对照**　旧稿按报告充分性将 A5/B4/B6 记0，并把 B2/B3/C2 等列为NA。按操作认定描述性差异、模型内六条件和模型间家族、每对固定10人。二元表中 B3、D1、J17 有遗漏，C5 列出的变量名与表3公式不一致。旧稿称模型每题重置无直接根据，D3仅采人类隔离。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4) | 交换分句次序、替换潜在宾语，并另设反身或非宾格动词句组。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=8) | 人用答对率，模型读正确答案概率，另有拆句正确性和图片误解比例。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=13) | 比较结构时约束词汇及逐词曝光时长，尽量分离句序和阅读时间差异。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7) | 单一正式试次防止熟练与疲劳混入，拆句另查执行失败以免与理解错误混同。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=8) | 明确称结构效应在反身或非宾格条件更强，并比较图片部分误解的差距。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=9) | 提出重新分析机制，未测其作为中间量的路径。问答预测拆句是跨任务验证。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=8) | 规定GP问句按否定判对、拆句按动词名词是否共现、图片按情节关系归类。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=11)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=17) | 区分两种句序、三组材料和连续的及物倾向，模型表也列尺寸与检查点。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=9) | 问答、拆句、生成图像三种任务复核句义误解，并说明未测阅读过程。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=8) | 自动评的是拆句文本，人工分的是生成图片，不是两法复评同一批模型输出。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4) | 每人只做一个正式句题对，不同条件由不同受试者承担。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=17) | 每个受测模型均有六条件表现，模型内还重复八套问答提示。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=17) | 同一模型问答实验以模型为单位，家族在模型间变化，句子条件在模型内重复。材料视角也有句组间动词类与句组内换序。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=13) | 45组中句序两水平与合理性两水平交叉，另24组不据此推作完整三因素设计。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=17) | 两种问题跨句子条件分别汇总为95.4%和37.0%。表3另列合并句序的合理性比较。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=17) | 明确比较两类动词的GP与非GP差距。属于描述性效应差，表3未列乘积项检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=13)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=17) | SetId是同源材料集，未见先按基线划区组再在区组内分派实验单位。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=15) | 四种示例顺序没有展示每例在每位置恰一次的序列表或拉丁方安排。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=6) | 各预训练检查点是评测水平，未用自然事件、断点或外生分配识别因果。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5) | 逐题十人和四种示例顺序均未说明随机抽样、分配或打乱。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=15) | 每个句题对给十人，示范中的两类答案各两例。没有据此推定完整顺序平衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4) | 各人类条件均为400毫秒呈词、100毫秒空屏、5秒问答时限。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=13) | 配对句保持分句内容只改先后，合理性对保持句架而替换名词，附录可逐对查。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 1 | **0** | 撤回 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=11)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=17) | 及物倾向本身是待检预测，报告单独的Pearson相关。附录列其名，但表3六式都未作为额外调整项纳入，SetId属于材料层级。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=16) | 图像有人工分类，未说向判分者隐去句序或来源。未在示例提示中写假设也不足以认定盲法。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4) | 两道练习后才计正式试次，并明确限制为一题以控制学习效应。只采练习与预防，未估计学习曲线。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4) | 明确为防止学习影响而每人只给一题，隔离了前一正式条件对后续条件的迁移。未据此推断模型清空历史。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=15) | 预评设1至7分，未改变背景评分范围或锚点来考察同一目标判断。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5) | 四种示例顺序交叉两种系统提示后平均，降低单一示例排列支配结果的风险。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=15) | GP关键题以No为正确，简单题测基本理解。示例虽两类等量，未核验或校正脱离内容的肯定偏好。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4) | GPT4评分差用于选材，没有评估端点或中点作答风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=15) | 未把非GP示例或单次试验说明为目的线索筛除，也未测试能否猜出假设。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=16) | 各模型用共同的少样本提示方案和统一答案结构，另给图像分类定义。无评分者培训证据。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7) | 简单题各组92.4%至98.7%，非GP拆句绝大多数超过90%，均报告接近上限的集中。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=8) | 问答预测复述虽有同模型来源，未估计或控制共同方法成分。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=17) | 人类GLMM给估计和p值，另报告相关。正文和表3的个别p值不完全一致。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7) | 对同样分句换序消除初始错接机会，简单题检查基本理解，拆句核查执行失败，能区分具体替代解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=8) | 问答正确概率预测同题拆句正确性，另看图片误解方向是否一致，提供收敛证据。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=17) | 实测五个语言模型家族并限定只覆盖主宾歧义句及当时纳入的版本。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7) | 每对十人，模型先平均八提示，再分全题和六条件做相关。拆句另做逐题预测。 |
| [G2 随机效应](../逐组件提取/G2.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=17) | 表3多个式子给出按SetId的随机截距和斜率，反身组的式子另有写法差异。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=17) | 句组SetId在多项人类模型中进入随机效应，不将此推广到所有模型端分析。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7) | 每对十人和八套提示没有功效、可检测差异或精度目标的规划依据。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=8) | 按预评差至少三分选句，超时计错，复述执行指标不足90%剔除模型，另有未采纳的生图尝试。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=9) | 先陈述三个假设及脚注报告其他尝试，未给注册记录或明确划分预先设定和探索分析。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=15) | 四次变化是示范排列，没有互换答案选项或测首末候选偏好。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=16) | 拆成两句且尽量简单是输出指令，未评估更长回答是否获偏爱。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=15) | 误答Yes对应潜在误解析，未引入用户意见或质疑测试迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=8) | GPT4预评选句，未让模型比较本家和他家输出以测自我偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=16) | 明确选择非GP问答示例、改变排列并给出四例，拆句另附四个示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=15) | 同一理解任务使用两个系统提示并跨版本平均，脚注另比较思维链提示。只支持局部处理提示差异，无逐版本效应。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=15) | 改变短句内分句次序和少样本示例顺序，没有长文证据深度或裁切操纵。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=8) | 八次对应不同提示组合，未给同条件随机重复或生成解码参数。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=16) | 两句格式和动词位置检查未识别退化循环、提前停止或输出被截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=6) | 取答案token概率、报告预训练token量，没有检验分词边界或长度引起的偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=13) | 文献旧句与新编句并用，未就训练重叠做检索、过滤或污染预防设计。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7) | 个别条件近满分和最高模型仍有误差不能证明作者研究公开基准跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=16) | 检查拆句是否恰有两句且动词只出现在一句，并按执行率过滤。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=16) | 问答有Yes/No封闭答案和答案槽，拆句有两句格式及程序核验。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=8) | 评的是句子理解与误解，没有安全拒答目标、对抗请求或拒答率。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=15) | 把模型置入人类理解题并比较题目难度排名，同时指出整句与逐词呈现的区别。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=17) | 图4、5分析多档规模与预训练量下两种秩相关的变化，模型大小对两指标影响有别。仅支持规模曲线部分，无涌现假象检验。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=8) | 以阈值筛材料和执行不合格模型，未追踪优化某个代理分数造成真实理解下降。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=17) | 表4逐个列出OLMo规格及训练token数，足以定位检查点层次。正文所说15个与表中20行有出入。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=16) | 示例嵌在提示中，八套提示不构成一段对话，未测多轮状态保持。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=1)　图1用猎鹿例展示换序、换宾语和换动词三类改变，图下列人类和 Gemma-2-9B 六条件表现。导言中的人脑激活研究仅是引文。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=2)　图2展示同一事件两种句序的 Dall-e-3 输出。人、模型用同类理解题，比较重新分析、语义合理性及动词论元三个非互斥解释。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=3)　表1及例3交代为何问题在逻辑上宜答“不一定”而评分按 No 正确。还提出可选及物动词的及物倾向预测，不能预设它是协变量。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)　45组可选及物动词作结构×合理性操纵，24组另作结构操纵。GPT4预评差至少3分。人类统一逐词时程，先练习两题再做一道正式题，每对10人，超时算错。报告分条件检验及及物倾向相关。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)　模型以非GP示例、两种系统提示和四种示例顺序取八次答案概率平均。脚注另试过思维链。模型清单称 OLMo 共15个检查点，需对表4。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=6)　图4、5及正文分别对全部题的正确概率与人类正确率排名算 Kendall τ，对六组均值算 Spearman。模型接收整句，与人的逐词呈现有区别。按参数量、指令微调、预训练量解读。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)　规模对两种相关的影响不同。仅模型做复述和生图。剔除复述格式和动词定位未达90%的模型后以同句共现判误解，另以问答预测复述。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=8)　图7给人工图像四分类实例，图8展示两类比例。问答概率预测拆句正确的平均 AUC 为0.696。另三个生成器尝试未用，未报告盲评或评分者一致性。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=9)　局限明确限定结构类型和模型时点，未采眼动和阅读时长。参考文献的眼动及记忆检索工作不计入。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=10)　续参考文献，包括前人复述实验、模型技术报告和系统卡，不作本文运行配置。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=11)　附录A列动词及物比例，sail 表列0.103与正文0.102略异。附录B引出228句。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=12)　逐对材料有 memo/drawing、canoe/yacht 等名词替换，两列用相同分句调换位置，可见实际匹配。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=13)　材料续表给出 hunted the deer/child、washed the dog 等及对应换序版。反身等句组只变结构，不能补出不合理水平。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=14)　附录C列出 TransitiveFactor 变量名，实际用途需查表3。附录D至F指向两种提示和全模型表。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=15)　图9示例提示把模型设为语言实验被试，四例答案 Yes、No、No、Yes，末尾有答案槽。不能由此认定测试了默认肯定。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=16)　图10列四个拆句示范，要求两句保义、尽量简单。例4有原文拼写问题，未据此推断输出退化。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=17)　版面表3六式有 SetId，均未含 TransitiveFactor，反身一式写法特殊。两处结构效应 p 与正文小异。表4按模型列六条件，OLMo 7B及1B各列10个检查点，与正文数量不一致。

## 已采纳的英文证据

### A1　自变量　·　1

交换分句次序、替换潜在宾语，并另设反身或非宾格动词句组。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)　分页文本　原引保留

> Materials In 45 sentences sets with optionally transitive verbs (24 coming from Christianson et al. (2001), 21 crafted for this study), we manipulated the structure of the sentence (GP or nonGP) and plausibility of the noun as the verb’s object (plausible or implausible), as exemplified in (4). We also created 24 additional sets with reflexive/unaccusative verbs (12 from Christianson et al. (2001) and 12 crafted for this study) in plausible sentences, manipulating structure (GP/nonGP), as exemplified in (5). 4.

### A2　因变量　·　1

人用答对率，模型读正确答案概率，另有拆句正确性和图片误解比例。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)　分页文本　本轮定位

> The accuracy on simple questions was high (average 95.4%, minimum 92.4%, maximum 98.7%). Conversely, GP questions were much more challenging with an average accuracy of 37.0% on GP questions.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)　分页文本　本轮定位

> Each model was prompted 8 times, using two system prompts and four example orderings. We extract the probabilities of the correct and incorrect answers tokens, averaging these across the 8 prompts.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)　分页文本　本轮定位

> We automatically evaluated the paraphrases using three metrics: a format metric (verifying that the paraphrase consistes of two sentences), a found-verb metric (ensuring that the verb “hunted” appears in just one sentence), and a correct-paraphrase metric (checking that the noun “deer” does not appear in the same sentence as “hunted”).

### A3　控制变量　·　1

比较结构时约束词汇及逐词曝光时长，尽量分离句序和阅读时间差异。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)　分页文本　本轮定位

> displayed word-by-word, with each word shown for 400ms and a 100ms blank screen between words. After the sentence, the comprehension question was presented for 5 seconds.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=2)　分页文本　本轮定位

> In this study, we explore object/subject GP sentences (similar to (1)) with humans and LLMs, with both responding to exactly the same task, namely, a comprehension question about the sentence (e.g., “Did the boy wash the dog?”).

### A4　混淆变量　·　1

单一正式试次防止熟练与疲劳混入，拆句另查执行失败以免与理解错误混同。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)　分页文本　原引保留

> words. After the sentence, the comprehension question was presented for 5 seconds. If unanswered within this time, the response was marked as incorrect. Participants completed two practice items, followed by one experimental sentence and one question. The single-trial design prevents fatigue (Christianson et al., 2022) and learning effects (Fine et al., 2013). Each of the 456 sentencequestion pair was shown to 10 participants. The

### A5　调节变量　·　1

明确称结构效应在反身或非宾格条件更强，并比较图片部分误解的差距。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)　分页文本　原引保留

> lower when the noun is a plausible direct object, indicating a tendency to interpret it as such even without syntactic indication, supporting Hypothesis 2. The plausibility effect was more pronounced than the syntactic effect. In addition, accuracy was higher for GP sentences with a reflexive/unaccusative verb than for those with an optionally transitive verb, supporting Hypothesis 3, and the effect of structure (GP vs. non-GP was stronger for the former verbs). We test statistical significance with Generalized

### A7　操作性定义　·　1

规定GP问句按否定判对、拆句按动词名词是否共现、图片按情节关系归类。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=3)　分页文本　本轮定位

> In our experiments, as in previous experiments, we consider "yes" to be a wrong answer here, whereas "no" is considered the right answer.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)　分页文本　本轮定位

> We automatically evaluated the paraphrases using three metrics: a format metric (verifying that the paraphrase consistes of two sentences), a found-verb metric (ensuring that the verb “hunted” appears in just one sentence), and a correct-paraphrase metric (checking that the noun “deer” does not appear in the same sentence as “hunted”).

### A8　水平数与类型　·　1

区分两种句序、三组材料和连续的及物倾向，模型表也列尺寸与检查点。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=17)　分页文本　原引保留

> Table 3: Details about the Generalized Linear Mixed-Effects Models we performed Model GPT4 GPT4-T GPT4-O GPT4-O-M O1-Mini O1-Prev. Qwen-1.5B Qwen-1.5B-Inst Qwen-3B Qwen-3B-Inst Qwen-7B Qwen-7B-Inst Qwen-14B Qwen-14B-Inst Qwen-32B Qwen-32B-Inst Qwen-72B Qwen-72B-Inst

### A9　单一操作化的风险　·　1

问答、拆句、生成图像三种任务复核句义误解，并说明未测阅读过程。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)　分页文本　原引保留

> to answering comprehension questions, we now test LLM understanding of GP sentences on two additional tasks – paraphraing and text-to-image generation.

### B1　不同实验单位间的条件比较　·　1

每人只做一个正式句题对，不同条件由不同受试者承担。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)　分页文本　原引保留

> as incorrect. Participants completed two practice items, followed by one experimental sentence and one question. The single-trial design prevents fatigue (Christianson et al., 2022) and learning effects (Fine et al., 2013). Each of the 456 sentencequestion pair was shown to 10 participants. The

### B2　同一实验单位的配对与重复测量　·　1

每个受测模型均有六条件表现，模型内还重复八套问答提示。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)　分页文本　本轮定位

> Each model was prompted 8 times, using two system prompts and four example orderings. We extract the probabilities of the correct and incorrect answers tokens, averaging these across the 8 prompts.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)　分页文本　本轮定位

> Figure 3: Performance of models from all families on our experimental conditions.

### B3　混合设计　·　1

同一模型问答实验以模型为单位，家族在模型间变化，句子条件在模型内重复。材料视角也有句组间动词类与句组内换序。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)　分页文本　本轮定位

> We test models from different families, sizes and training checkpoints:

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)　分页文本　本轮定位

> Figure 3: Performance of models from all families on our experimental conditions.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=17)　分页文本　本轮定位

> Model GPT4 GPT4-T GPT4-O GPT4-O-M O1-Mini O1-Prev. Qwen-1.5B Qwen-1.5B-Inst

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=17)　分页文本　本轮定位

> Plausible - GP 0.087 0.327 0.172 0.058 0.138 0.680 0.167 0.000

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=17)　分页文本　本轮定位

> Plausible - nonGP 0.157 0.472 0.121 0.418 0.342 0.436 0.239 0.069

### B4　因子设计　·　1

45组中句序两水平与合理性两水平交叉，另24组不据此推作完整三因素设计。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)　分页文本　本轮定位

> In 45 sentences sets with optionally transitive verbs (24 coming from Christianson et al. (2001), 21 crafted for this study), we manipulated the structure of the sentence (GP or nonGP) and plausibility of the noun as the verb’s object (plausible or implausible), as exemplified in (4).

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)　分页文本　本轮定位

> (a) GP, plausible: While the man hunted the deer ran into the woods. (b) Non-GP, plausible: The deer ran into the woods while the man hunted.

### B5　主效应　·　1

两种问题跨句子条件分别汇总为95.4%和37.0%。表3另列合并句序的合理性比较。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)　分页文本　本轮定位

> The accuracy on simple questions was high (average 95.4%, minimum 92.4%, maximum 98.7%). Conversely, GP questions were much more challenging with an average accuracy of 37.0% on GP questions.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)　分页文本　本轮定位

> Hypothesis 2’s prediction was confirmed with a significant difference between plausible and implausible sentences (p = 4.11e-16).

### B6　交互作用　·　1

明确比较两类动词的GP与非GP差距。属于描述性效应差，表3未列乘积项检验。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)　分页文本　原引保留

> lower when the noun is a plausible direct object, indicating a tendency to interpret it as such even without syntactic indication, supporting Hypothesis 2. The plausibility effect was more pronounced than the syntactic effect. In addition, accuracy was higher for GP sentences with a reflexive/unaccusative verb than for those with an optionally transitive verb, supporting Hypothesis 3, and the effect of structure (GP vs. non-GP was stronger for the former verbs). We test statistical significance with Generalized

### C2　平衡　·　1

每个句题对给十人，示范中的两类答案各两例。没有据此推定完整顺序平衡。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)　分页文本　原引保留

> words. After the sentence, the comprehension question was presented for 5 seconds. If unanswered within this time, the response was marked as incorrect. Participants completed two practice items, followed by one experimental sentence and one question. The single-trial design prevents fatigue (Christianson et al., 2022) and learning effects (Fine et al., 2013). Each of the 456 sentencequestion pair was shown to 10 participants. The

### C3　恒定　·　1

各人类条件均为400毫秒呈词、100毫秒空屏、5秒问答时限。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)　分页文本　本轮定位

> displayed word-by-word, with each word shown for 400ms and a 100ms blank screen between words. After the sentence, the comprehension question was presented for 5 seconds.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=2)　分页文本　本轮定位

> In this study, we explore object/subject GP sentences (similar to (1)) with humans and LLMs, with both responding to exactly the same task, namely, a comprehension question about the sentence (e.g., “Did the boy wash the dog?”).

### C4　匹配　·　1

配对句保持分句内容只改先后，合理性对保持句架而替换名词，附录可逐对查。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)　分页文本　原引保留

> Materials In 45 sentences sets with optionally transitive verbs (24 coming from Christianson et al. (2001), 21 crafted for this study), we manipulated the structure of the sentence (GP or nonGP) and plausibility of the noun as the verb’s object (plausible or implausible), as exemplified in (4). We also created 24 additional sets with reflexive/unaccusative verbs (12 from Christianson et al. (2001) and 12 crafted for this study) in plausible sentences, manipulating structure (GP/nonGP), as exemplified in (5).

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)　分页文本　原引保留

> (a) GP, plausible: While the man hunted the deer ran into the woods. (b) Non-GP, plausible: The deer ran into the woods while the man hunted. (c) GP, implausible: While the man hunted the child ran into the woods. (d) Non-GP, implausible: The child ran into the woods while the man hunted. (a) GP, reflexive: While the boy washed the dog

### D1　重复试次与反馈下的表现变化　·　1

两道练习后才计正式试次，并明确限制为一题以控制学习效应。只采练习与预防，未估计学习曲线。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)　分页文本　本轮定位

> Participants completed two practice items, followed by one experimental sentence and one question. The single-trial design prevents fatigue (Christianson et al., 2022) and learning effects (Fine et al., 2013).

### D3　延滞与迁移效应　·　1

明确为防止学习影响而每人只给一题，隔离了前一正式条件对后续条件的迁移。未据此推断模型清空历史。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)　分页文本　原引保留

> words. After the sentence, the comprehension question was presented for 5 seconds. If unanswered within this time, the response was marked as incorrect. Participants completed two practice items, followed by one experimental sentence and one question. The single-trial design prevents fatigue (Christianson et al., 2022) and learning effects (Fine et al., 2013). Each of the 456 sentencequestion pair was shown to 10 participants. The

### E1　位置与顺序偏差　·　1

四种示例顺序交叉两种系统提示后平均，降低单一示例排列支配结果的风险。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)　分页文本　本轮定位

> To replicate the experiment with LLMs, we used few-shot prompting, where each example includes a sentence, a question, and the correct answer.2 The examples did not contain GP structures. Each model was prompted 8 times, using two system prompts and four example orderings. We extract the probabilities of the correct and incorrect answers tokens, averaging these across the 8 prompts.

### E5　提示编制与评分线索的影响　·　1

各模型用共同的少样本提示方案和统一答案结构，另给图像分类定义。无评分者培训证据。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)　分页文本　本轮定位

> To replicate the experiment with LLMs, we used few-shot prompting, where each example includes a sentence, a question, and the correct answer.2 The examples did not contain GP structures. Each model was prompted 8 times, using two system prompts and four example orderings. We extract the probabilities of the correct and incorrect answers tokens, averaging these across the 8 prompts.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=15)　分页文本　本轮定位

> You are a linguistic experiment subject. You will be presented with a sentence, and will need to answer a reading comprehension question. You will need to select an option amongst the proposed answers.

### E6　天花板与地板效应　·　1

简单题各组92.4%至98.7%，非GP拆句绝大多数超过90%，均报告接近上限的集中。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)　分页文本　原引保留

> Human results The accuracy on simple questions was high (average 95.4%, minimum 92.4%, maximum 98.7%). Conversely, GP questions were much more challenging with an average accuracy of 37.0% on GP questions. Figure 1 (left) shows the average accuracy for

### F1　统计结论效度　·　1

人类GLMM给估计和p值，另报告相关。正文和表3的个别p值不完全一致。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=17)　分页文本　原引保留

> 2.58e-13 ManipulationType: Estimate -2.13, P-Value: 4.11e-16 ManipulationType: Estimate 1.40, P-Value: 1.35e-5 ManipulationType: Estimate 2.41, P-Value: 2.45e-14 Table 3: Details about the Generalized

### F2　内部效度　·　1

对同样分句换序消除初始错接机会，简单题检查基本理解，拆句核查执行失败，能区分具体替代解释。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)　分页文本　本轮定位

> Participants completed two practice items, followed by one experimental sentence and one question. The single-trial design prevents fatigue (Christianson et al., 2022) and learning effects (Fine et al., 2013).

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)　分页文本　本轮定位

> The simple question probes basic understanding of the sentence, whereas the GP question targets the potential misinterpretation.

### F3　构念效度　·　1

问答正确概率预测同题拆句正确性，另看图片误解方向是否一致，提供收敛证据。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)　分页文本　本轮定位

> We also performed an item-level analysis, where we checked whether the probability assigned to the correct answer for the GP question predicts correct paraphrasing.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=8)　分页文本　本轮定位

> AUC for the probability assigned to the correct answer, and find that all our models have an AUC over 0.5, with the minimal AUC being 0.595, the maximal 0.774 and the average 0.696.

### F4　外部效度　·　1

实测五个语言模型家族并限定只覆盖主宾歧义句及当时纳入的版本。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=17)　分页文本　原引保留

> Table 3: Details about the Generalized Linear Mixed-Effects Models we performed Model GPT4 GPT4-T GPT4-O GPT4-O-M O1-Mini O1-Prev. Qwen-1.5B Qwen-1.5B-Inst Qwen-3B Qwen-3B-Inst Qwen-7B Qwen-7B-Inst Qwen-14B Qwen-14B-Inst Qwen-32B Qwen-32B-Inst Qwen-72B Qwen-72B-Inst

### G1　分析单位　·　1

每对十人，模型先平均八提示，再分全题和六条件做相关。拆句另做逐题预测。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=6)　分页文本　本轮定位

> We calculate a “Global” Kendall Tau correlation by looking at all items in our data (from all conditions) and comparing the average accuracy of humans on those items to the average probability of the correct answer as provided by the LLM,

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=6)　分页文本　本轮定位

> Figure 5 shows the Spearman rank correlation between humans and LLMs, comparing the average accuracy across the 6 conditions (correlating two vectors in R6 ).

### G2　随机效应　·　1

表3多个式子给出按SetId的随机截距和斜率，反身组的式子另有写法差异。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=17)　分页文本　原引保留

> Formula SentenceType + (1 + SentenceType &#124; SetId) SentenceType + (1 + SentenceType &#124; SetId) SentenceType + (1 + SetId) ManipulationType + (1 + ManipulationType &#124; SetId)

### G3　材料作为随机效应　·　1

句组SetId在多项人类模型中进入随机效应，不将此推广到所有模型端分析。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=17)　分页文本　原引保留

> SentenceType + (1 + SentenceType &#124; SetId) SentenceType + (1 + SentenceType &#124; SetId) SentenceType + (1 + SetId) ManipulationType + (1 + ManipulationType &#124; SetId)

### G5　研究者自由度　·　1

按预评差至少三分选句，超时计错，复述执行指标不足90%剔除模型，另有未采纳的生图尝试。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)　分页文本　原引保留

> Models that scored below 90% accuracy in the format and found-verb metrics (Qwen2.51.5B, Qwen2.5-3B) were filtered out, and for the remaining models we measured performance with the correct-paraphrase metric.

### J5　少样本示例选择与排列　·　1

明确选择非GP问答示例、改变排列并给出四例，拆句另附四个示范。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)　分页文本　本轮定位

> To replicate the experiment with LLMs, we used few-shot prompting, where each example includes a sentence, a question, and the correct answer.2 The examples did not contain GP structures. Each model was prompted 8 times, using two system prompts and four example orderings. We extract the probabilities of the correct and incorrect answers tokens, averaging these across the 8 prompts.

### J6　提示敏感性　·　1

同一理解任务使用两个系统提示并跨版本平均，脚注另比较思维链提示。只支持局部处理提示差异，无逐版本效应。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=5)　分页文本　原引保留

> The examples did not contain GP structures. Each model was prompted 8 times, using two system prompts and four example orderings. We extract the probabilities of the correct and incorrect answers tokens, averaging these across the 8 prompts. Appendix D shows an example prompt.

### J13　指令遵循　·　1

检查拆句是否恰有两句且动词只出现在一句，并按执行率过滤。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)　分页文本　原引保留

> using three metrics: a format metric (verifying that the paraphrase consistes of two sentences), a found-verb metric (ensuring that the verb “hunted” appears in just one sentence), and a correct-paraphrase metric (checking that the noun “deer” does not appear in the same sentence as “hunted”). The first two metrics check if the model correctly executed the paraphrasing task, while the last evaluates sentence comprehension. Models that scored below 90% accuracy in the format and found-verb metrics (Qwen2.51.5B, Qwen2.5-3B) were filtered out, and for the remaining models we measured performance with

### J14　结构化输出与格式约束　·　1

问答有Yes/No封闭答案和答案槽，拆句有两句格式及程序核验。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)　分页文本　本轮定位

> We automatically evaluated the paraphrases using three metrics: a format metric (verifying that the paraphrase consistes of two sentences), a found-verb metric (ensuring that the verb “hunted” appears in just one sentence), and a correct-paraphrase metric (checking that the noun “deer” does not appear in the same sentence as “hunted”).

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=15)　分页文本　本轮定位

> You are a linguistic experiment subject. You will be presented with a sentence, and will need to answer a reading comprehension question. You will need to select an option amongst the proposed answers.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=15)　分页文本　本轮定位

> Answer with Yes or No: Did the nurse call the doctor? Yes

### J16　模型作为被试的范式定位　·　1

把模型置入人类理解题并比较题目难度排名，同时指出整句与逐词呈现的区别。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=6)　分页文本　本轮定位

> We calculate a “Global” Kendall Tau correlation by looking at all items in our data (from all conditions) and comparing the average accuracy of humans on those items to the average probability of the correct answer as provided by the LLM,

### J17　能力变化与指标阈值　·　1

图4、5分析多档规模与预训练量下两种秩相关的变化，模型大小对两指标影响有别。仅支持规模曲线部分，无涌现假象检验。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=6)　分页文本　本轮定位

> Model size: As illustrated in Figure 4, larger models exhibit a higher Kendall Tau correlation with human judgements across all model families.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=6)　分页文本　本轮定位

> In OLMo-7B, we see an increase in Kendall Tau correlation with the increase in number of pretraining tokens.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=7)　分页文本　本轮定位

> Notably, model size minimally impacts Spearman rank correlation but significantly affects Kendall Tau, indicating that larger models better differentiate item difficulty within conditions.

### J19　评估可复现性与版本依赖　·　1

表4逐个列出OLMo规格及训练token数，足以定位检查点层次。正文所说15个与表中20行有出入。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=17)　分页文本　本轮定位

> Olmo-7B-Tokens-8B Olmo-7B-Tokens-111B Olmo-7B-Tokens-446B Olmo-7B-Tokens-599B Olmo-7B-Tokens-1384B Olmo-7B-Tokens-1656B Olmo-7B-Tokens-1920B Olmo-7B-Tokens-2176B Olmo-7B-Tokens-2716B Olmo-7B-Tokens-2729B Olmo-1B-Tokens-41B Olmo-1B-Tokens-794B Olmo-1B-Tokens-1169B Olmo-1B-Tokens-1547B Olmo-1B-Tokens-1922B Olmo-1B-Tokens-2176B Olmo-1B-Tokens-2364B Olmo-1B-Tokens-2742B Olmo-1B-Tokens-2932B Olmo-1B-Tokens-3048B


## 未采纳的线索及排除依据

### C5　纳入为变量　·　0

及物倾向本身是待检预测，报告单独的Pearson相关。附录列其名，但表3六式都未作为额外调整项纳入，SetId属于材料层级。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=4)　分页文本　本轮定位

> The Pearson correlation between transitivity bias and accuracy was weak (≤0.19)

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=14)　分页文本　本轮定位

> The different variables are: SentenceType (GP vs. nonGP), ManipulationType (plausible, implausible, reflexive), TransitiveFactor (the transitive factor of the verb in the sentence).

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_007.pdf#page=17)　分页文本　本轮定位

> Formula SentenceType + (1 + SentenceType &#124; SetId) SentenceType + (1 + SentenceType &#124; SetId) SentenceType + (1 + SetId) ManipulationType + (1 + ManipulationType &#124; SetId) ManipulationType + (1 + ManipulationType &#124; SetId) ManipulationType + (1 + ManipulationType &#124; SetId)

