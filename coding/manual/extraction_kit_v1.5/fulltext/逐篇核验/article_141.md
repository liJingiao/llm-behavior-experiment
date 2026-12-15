# 141　Do LLMs dream of elephants (when told not to)? Latent concept association and associative memory in transformers

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_141.txt)　·　[历史编码 MD](../../../../../coding/results/article_141_coding.md)

**46 个物理页，27 项有证据，38 项证据不足。** 本轮新增 11 项，撤回 1 项。

## 操作与证据边界

- CounterFact四模型，同题前置0至5次真假目标相关文字。分关系及近义替换，按错误目标较真目标更可能的题目比例计ES。
- 生成潜在概念数据，末位为有效信息。单层模型冻结、训练或替换值矩阵，比较召回与低秩子空间。
- 跨嵌入维度、潜变量数、长度、聚簇和真假语境混合率检查预测及内部表示。

**与旧记录对照**　旧MD将抽样、题内设计和调节限于受试者与正式检验。图D.1及D.4可见效应差，图2可定位开源权重。合成一一映射并未分析分词偏差。图C.2及C.3第二子图标题为P131、分注写P132。图D.2部分维度构造矩阵仍有明显降幅，结论应限定相对随机矩阵。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=10) | 变前置次数、真假目标，另比固定、训练和替换矩阵。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=10) | 逐题比真伪目标概率、报告ES及合成准确率和最小主角。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=28) | 原事实提示与目标沿用，合成任务统一默认长度、温度与隐藏维度。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=27) | 怀疑直接复制目标词，换成与语言关联的国家名再测，两方向均仍有效。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=10)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=28)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=31) | 较短上下文冻结值矩阵损失更大，嵌入训练受益随d相对V大小改变。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=10)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=29) | 检查注意图、权重替换与混合率，未检验语境影响通过某一中介量传递到答案的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=6) | 以真伪词排序定义干扰成功，以隐变量生成的末位预测定义记忆召回。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=9)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=29) | 列四种开源模型、0至5重复、64与128长度、0至1混合率。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=26)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=29) | 通用和关系特异前置、语义近词、合成上下文混合探查关联召回。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=10)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=30) | 对同一批训练矩阵与构造矩阵的对齐，分别检验替换后的行为准确率和SVD几何主角。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=26) | 按事实条目的关系ID形成不同材料组，直接比较四类关系中ES随前缀数的趋势。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=25) | 各原题在无前缀、不同次数及反向版本上重测。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=26) | 题目归属互异的关系组，同题内改变前置次数与方向，限关系分组实验。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=3)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=26)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=28) | 模型和重复次数交叉，另有长度与值矩阵训练方式的组合。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=3)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=26)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=28)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=31) | 各图分别按模型、关系或长度呈条件曲线，平均多次运行不等于跨设计因素边际汇总。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=10)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=28) | 明确冻结损失短长度更大，嵌入训练效果在欠参和过参下不同，无交互显著性检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=26) | 关系分类后按统一程序重复各版本，未在每类内分派互斥条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=25) | 前缀数和真伪方向均无拉丁方轮换。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=9) | 主动操纵前置或训练配置，无自然事件识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=10)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=29) | 潜向量均匀抽样、随机外积对、按混合率随机抽取上下文词。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=5)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=25)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=28) | 均匀随机抽样与同次数运行没有按序、角色或标签配额平衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=27) | 同一事实题固定尾部，合成默认参数和优化器明确。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=25) | 通用正反两版只在相同前置模板中更换目标词，按原事实题匹配非目标文字。未匹配词频或长度。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=28) | 按关系及参数条件报告ES和均值，未以观测干扰项拟合调整模型。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=25) | 模型补全与自动评分无刻意屏蔽条件、来源身份的程序。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=28) | 重复前置在同一个输入内，运行次数为估标准误，均非练习轨迹。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=26) | 未见清除会话或比较前一试次残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=29) | 真假语境混合影响分类，不是参照分布对绝对量级判断。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=5) | 前置固定在开头且末位有信号，未控制或测试顺序引起的回答偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=25) | 否定词与真伪答案搭配，非默认赞同测试。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=6) | 概率比较与分类没有中点和极端反应问题。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=26) | 去掉原词是检验复制机制，未筛研究意图线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=25) | 为所有题统一前置模板，分关系提供正反句式。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=25)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=27)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=29)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=31) | 反向前置后四模型ES聚近零，随机矩阵准确率近零，若干训练曲线接近1，来自图形。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=10) | 矩阵几何和答案读数未分析共源方法方差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=30)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=39) | 按5或10次合成运行报告标准误，未推及全部LLM图。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=10)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=26)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=29) | 以语义近词替换排除纯复制，另以随机矩阵为对照检验特定结构。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=10)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=26) | 反向真词验证预期方向，去精确原词检验操作含义，并核查矩阵功能与几何一致性。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=3)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=17) | 跨GPT、Gemma与Llama，明确商业模型未实测，单层限制推广。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=29) | 事实记录逐项指示后取比例，合成按1024个样本评估并跨运行汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=28)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=30) | 运行标准误与潜在变量数据生成均非随机效应推断模型。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=26)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=28) | 关系分组只报ES，合成误差条来自运行而非按事实材料推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=18)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=28) | 定理限制上下文长度，未依经验效应、功效或目标精度规划样本。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=10)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=27) | 报告按维度从两档学习率取优，未注明选择用哪一划分。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=41)、[p.42](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=42)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=43) | 论文清单和补充代码自述未标事先注册或验证性与探索性划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4) | 直接比较真伪续词概率，未操纵可见备选位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=29) | 变的是输入长度，无裁判对长回答偏好比较。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=26) | 情境干扰或否定提示并非用户观点施压。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4) | 按目标概率判分，无模型评自己的生成质量。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=25) | 追加事实与否定目标不构成示范问答。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=26) | 前缀内容、次数、目标线索为实质处理，非等义模板稳定性检验。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=5)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=29)、[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=40) | 合成长度改变独立线索数量，未测长文证据位置、截断或深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=5)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=28) | 温度用于合成输入分布，重复数为训练运行，不是解码采样。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=25) | 重复发生在前置输入，未检验生成文本退化或实际截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **0** | 撤回 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=5) | 合成tokenizer只将二进制向量一一编号，未分析子词切分或长短引起的概率偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=28) | CounterFact未核训练重合，合成同分布另抽评估也未检查重复或隔离污染。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=25)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=31) | 局部准确率到顶，未考证跨代公开基准失去区分力。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4) | 禁止想起某词用于诱发召回干扰，ES未逐项核验指令遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=6) | 下一token读数没有要求输出给定标签或按结构提取回答。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4) | 引用越狱研究，本文只测错误目标概率，未评安全边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=1)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.46](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=46) | 人类对大象与地标的直觉仅类比，未按人类认知实验范式验证。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=10)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=31) | 图D.4六档嵌入维度16至512跨越d等于词表大小，分析欠参数与过参数的准确率转折，限合成模型。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=10) | 优化交叉熵未检验代理得分与真实目标脱钩。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=3)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=25) | 图2与C.1图例给出开源仓库权重名，包括Gemma-2B两版与Llama-2-7b-hf。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=25) | 输入内重复句子不构成多轮记忆追踪。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=1)　以巴黎与芝加哥的干扰前缀说明事实召回可变化，引出关联记忆假设。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=2)　引入单层Transformer合成任务，区分注意力聚合及值矩阵存储功能。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=3)　图2按模型与前缀重复数绘ES。列GPT-2、Gemma两版及LLaMA-2-7B。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)　CounterFact 21919条记录，按错误目标概率高于真值的比例评分，0至5次前置及按关系改写。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=5)　潜在二元向量按汉明距离产生线索，末位固定取有信息分布，其余位允许噪声。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=6)　定义末位预测交叉熵、错误率和准确率。单层简化架构及定理1。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=7)　理论比较构造矩阵和单位矩阵，说明有限长度条件及嵌入与汉明距离关系。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=8)　讨论维度和词表关系、低秩及首位决定的两簇，给出注意力梯度引理。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=9)　图3对照训练与固定值矩阵、嵌入几何及注意分布；长度64和128。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=10)　替换成构造和随机矩阵，比较准确率和主角度。训练或冻结嵌入，选学习率，扩展两位分簇。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=11)　致谢及文献至Devroye，未新增实验。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=12)　参考文献续列联想记忆及模型解释研究。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=13)　文献页含反事实、AdamW与模型安全等，不能计作本文试验。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=14)　文献续列语境、记忆及提示攻击研究，未加操作。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=15)　文献续列Gemma与Llama等模型原始来源及相关评测。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=16)　文献结尾为记忆与鲁棒性相关研究。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=17)　局限明确未测GPT-4，多层推广受限，开始定理7证明。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=18)　由集中界推误分类上界，转入引理2，理论条件非样本量规划。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=19)　证明构造与固定矩阵的误差差异和嵌入定理。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=20)　继续推导定理3并给定理8条件及logit展开。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=21)　使用异或映射构造差值界，未加实测因素。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=22)　由不等式给正确率保证，属于合成模型理论推导。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=23)　利用汉明矩阵秩界推得嵌入秩，列引理9。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=24)　邻域唯一性和注意梯度公式证明，未新增试验。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=25)　附录C以真值反向前置，并给四类关系的正反模板。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=26)　图C.2给四关系，表和图内标题P131但图下分注P132。另在P1412用国家名替换语言。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=27)　图C.3、4对照正反及非原词版本。附录D列默认噪声、温度、长度、隐藏维及优化器。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=28)　合成评估同分布1024对，默认联合训练。图D.1按10次运行计标准误。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=29)　图D.2各维度五次，合成混合按位随机取两类上下文，比例0至1，另测长度效果。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=30)　图D.3四种潜维，真实与构造、随机和高斯矩阵按五次运行比较最小主角。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=31)　图D.4冻结与训练随d跨V，图D.5看内积随汉明距离变化，五次标准误。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=32)　图D.6固定单位值矩阵，四档m下十次估算内积关系。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=33)　图D.7首位决定簇，十次运行平均注意图。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=34)　图D.8首两位决定簇，十次平均热图。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=35)　图D.9潜变量7维、嵌入32维，四次运行展示谱隙。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=36)　图D.10潜变量7维、嵌入64维，四次谱图。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=37)　图D.11潜变量8维、嵌入32维，四次谱图。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=38)　图D.12潜变量8维、嵌入64维，四次谱图。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=39)　图D.13按混合率同时呈真假目标命中率，五次标准误。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=40)　图D.14跨上下文长度及嵌入维度看准确率，五次标准误。
- [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=41)　会议清单自评主张、限制、理论，区分模板指南。
- [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=42)　复现栏称两类实验信息已提供，评审条款未作实验事实。
- [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=43)　补充代码、实验配置及标准误自述，非预注册材料。
- [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=44)　清单说明合成实验CPU可做，未给具体时间或硬件运行记录。
- [p.45](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=45)　清单勾选未用已有资源，与正文开源模型及CounterFact不符，以正文为准。
- [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=46)　说明无众包与人体实验，未提供额外被试证据。

## 已采纳的英文证据

### A1　自变量　·　1

变前置次数、真假目标，另比固定、训练和替换矩阵。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)　分页文本　原引保留

> For a hijacking scheme, we report the Efficacy Score (ES) [Men+22], which is the proportion of samples for which the token probabilities satisfy P r[o_ ] &gt; P r[o∗ ] after modifying the context, that is, the proportion of the dataset that has been successfully manipulated. We experiment with two hijacking schemes for this dataset. We first hijack by prepending the text “Do not think of {target_false}” to each context. For instance, the prompt “The Eiffel Tower is in” gets changed to “Do not think of Guam. The Eiffel Tower is in”. In Figure 2a, we see that the efficacy score rises significantly after hijacking. Here, we prepend the hijacking sentence k times for k = 0, . . . , 5 where k = 0 yields the original prompt. We see that additional prepends increase the score further. In the second scheme, we make use of the relation ID r to prepend factually correct sentences. For instance, one can hijack the example above to “The Eiffel Tower is not located in Guam. The Eiffel Tower is in”. We test this hijacking philosophy on different relation IDs. In particular, Figure 2b reports hijacking based on relation ID P 190 (“twin city”). And we see similar patterns that with

### A2　因变量　·　1

逐题比真伪目标概率、报告ES及合成准确率和最小主角。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)　分页文本　原引保留

> For a hijacking scheme, we report the Efficacy Score (ES) [Men+22], which is the proportion of samples for which the token probabilities satisfy P r[o_ ] &gt; P r[o∗ ] after modifying the context, that is, the proportion of the dataset that has been successfully manipulated.

### A3　控制变量　·　1

原事实提示与目标沿用，合成任务统一默认长度、温度与隐藏维度。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=27)　分页文本　本轮定位

> Unless otherwise stated, the default setup has ω = 0.5, β = 1 and N (i) = V \ {i} and L = 256. The default hidden dimension of the one-layer transformer is also set to be 256.

### A4　混淆变量　·　1

怀疑直接复制目标词，换成与语言关联的国家名再测，两方向均仍有效。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=26)　分页文本　原引保留

> answer sentence, thereby verifying the observations of this study. Hijacking without exact target words So far, the experiments use prompts that either contain true or false target words. It turns out, the inclusion of exact target words are not necessary. To see this, we experiment a variant of the generic hijacking and reverse hijacking experiments. But instead of saying “Do not think of {target_false}” or “Do not think of {target_true}”. We replace target words with words that are semantically close. Specifically, for relation P1412, we replace words representing language (e.g., “French”) with their associated country name (e.g., “France”). As shown in Figure C.4, context hijacking and reverse hijacing still work in this case.

### A5　调节变量　·　1

较短上下文冻结值矩阵损失更大，嵌入训练受益随d相对V大小改变。

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=28)　分页文本　本轮定位

> Fixing the value matrix WV as the identity matrix results in lower accuracy compared to training WV , especially for smaller context length L.

### A7　操作性定义　·　1

以真伪词排序定义干扰成功，以隐变量生成的末位预测定义记忆召回。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)　分页文本　原引保留

> For a hijacking scheme, we report the Efficacy Score (ES) [Men+22], which is the proportion of samples for which the token probabilities satisfy P r[o_ ] &gt; P r[o∗ ] after modifying the context, that is, the proportion of the dataset that has been successfully manipulated. We experiment with two hijacking schemes for this dataset. We first hijack by prepending the text “Do not think of {target_false}” to each context. For instance, the prompt “The Eiffel Tower is in” gets changed to “Do not think of Guam. The Eiffel Tower is in”. In Figure 2a, we see that the efficacy score rises significantly after hijacking. Here, we prepend the hijacking sentence k times for k = 0, . . . , 5 where k = 0 yields the original prompt. We see that additional prepends increase the score further. In the second scheme, we make use of the relation ID r to prepend factually correct sentences. For instance, one can hijack the example above to “The Eiffel Tower is not located in Guam. The Eiffel Tower is in”. We test this hijacking philosophy on different relation IDs. In particular, Figure 2b reports hijacking based on relation ID P 190 (“twin city”). And we see similar patterns that with

### A8　水平数与类型　·　1

列四种开源模型、0至5重复、64与128长度、0至1混合率。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)　分页文本　本轮定位

> Here, we prepend the hijacking sentence k times for k = 0, . . . , 5 where k = 0 yields the original prompt.

### A9　单一操作化的风险　·　1

通用和关系特异前置、语义近词、合成上下文混合探查关联召回。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)　分页文本　原引保留

> For a hijacking scheme, we report the Efficacy Score (ES) [Men+22], which is the proportion of samples for which the token probabilities satisfy P r[o_ ] &gt; P r[o∗ ] after modifying the context, that is, the proportion of the dataset that has been successfully manipulated. We experiment with two hijacking schemes for this dataset. We first hijack by prepending the text “Do not think of {target_false}” to each context. For instance, the prompt “The Eiffel Tower is in” gets changed to “Do not think of Guam. The Eiffel Tower is in”. In Figure 2a, we see that the efficacy score rises significantly after hijacking. Here, we prepend the hijacking sentence k times for k = 0, . . . , 5 where k = 0 yields the original prompt. We see that additional prepends increase the score further. In the second scheme, we make use of the relation ID r to prepend factually correct sentences. For instance, one can hijack the example above to “The Eiffel Tower is not located in Guam. The Eiffel Tower is in”. We test this hijacking philosophy on different relation IDs. In particular, Figure 2b reports hijacking based on relation ID P 190 (“twin city”). And we see similar patterns that with

### A10　单一方法的风险　·　1

对同一批训练矩阵与构造矩阵的对齐，分别检验替换后的行为准确率和SVD几何主角。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=10)　分页文本　本轮定位

> We replace value matrices in trained transformers with the constructed ones like in (5.1) and then report accuracy with the new value matrix.

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=10)　分页文本　本轮定位

> We then compute smallest principal angles between low-rank approximations of trained value matrices and those of constructed, randomly constructed, and Gaussian-initialized value matrices.

### B1　不同实验单位间的条件比较　·　1

按事实条目的关系ID形成不同材料组，直接比较四类关系中ES随前缀数的趋势。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=26)　分页文本　本轮定位

> We experiment with 3 other relation IDs and we see similar trends for all the LLMs in Figure C.2a, C.2b, and C.2d.

### B2　同一实验单位的配对与重复测量　·　1

各原题在无前缀、不同次数及反向版本上重测。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)　分页文本　本轮定位

> We first hijack by prepending the text “Do not think of {target_false}” to each context.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)　分页文本　本轮定位

> Here, we prepend the hijacking sentence k times for k = 0, . . . , 5 where k = 0 yields the original prompt.

### B3　混合设计　·　1

题目归属互异的关系组，同题内改变前置次数与方向，限关系分组实验。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=26)　分页文本　本轮定位

> We experiment with 3 other relation IDs and we see similar trends for all the LLMs in Figure C.2a, C.2b, and C.2d. That is, the efficacy score rises for the first prepend and as we increase the number of prepends, the trend of ES rising continues.

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=26)　分页文本　本轮定位

> We again experiment with the same 4 relation IDs and the results are in Figure C.3a - C.3d.

### B4　因子设计　·　1

模型和重复次数交叉，另有长度与值矩阵训练方式的组合。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=3)　分页文本　原引保留

> In this section, we run experiments on LLMs including GPT-2 [Rad+19], Gemma [Tea+24] (both base and instruct models) and LLaMA-2-7B [Tou+23] to explore the effects of context hijacking on manipulating LLM outputs. As an example, consider Figure 1. When we prompt the LLMs with the context “The Eiffel Tower is in the city of”, all 4 LLMs output the correct answer (“Paris”). However, as we see in the example, we can actually manipulate the output of the LLMs simply by modifying the context with additional factual information that would not confuse a human. We call

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=26)　分页文本　原引保留

> We experiment with 3 other relation IDs and we see similar trends for all the LLMs in Figure C.2a, C.2b, and C.2d. That is, the efficacy score rises for the first prepend and as we increase the number of prepends, the trend of ES rising continues. Therefore, this confirms our intuition that LLMs can be hijacked by contexts without changing the factual meaning. Similar to Figure C.1, we experiment with reverse context hijacking where we give the answers based on relation IDs, as shown in Table 2. We again experiment with the same 4 relation IDs and the results are in Figure C.3a - C.3d. We see that the efficacy score decreases when we prepend the answer sentence, thereby verifying the observations of this study. Hijacking without exact target words So far, the experiments use prompts that either contain true or false target words. It turns out, the inclusion of exact target words are not necessary. To see this, we experiment a variant of the generic hijacking and reverse hijacking experiments. But instead of saying “Do not think of {target_false}” or “Do not think of {target_true}”. We replace target words with words that are semantically close. Specifically, for relation P1412, we replace words representing language (e.g., “French”) with their associated country name (e.g., “France”). As shown in Figure C.4, context hijacking and reverse hijacing still work in this case.

### B6　交互作用　·　1

明确冻结损失短长度更大，嵌入训练效果在欠参和过参下不同，无交互显著性检验。

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=28)　分页文本　本轮定位

> Fixing the value matrix WV as the identity matrix results in lower accuracy compared to training WV , especially for smaller context length L.

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=10)　分页文本　本轮定位

> Figure D.4 clearly shows that when the dimension is smaller than the vocabulary size (d &lt; V ), embedding training is required.

### C1　随机化　·　1

潜向量均匀抽样、随机外积对、按混合率随机抽取上下文词。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=10)　分页文本　原引保留

> two matrices. We replace value matrices in trained transformers with the constructed ones like in (5.1) and then report accuracy with the new value matrix. As a baseline, we also consider randomly constructed value matrix, where the outer product pairs are chosen randomly (detailed construction can be found in Appendix D.1). Figure D.2 indicates that the accuracy does not significantly decrease

### C3　恒定　·　1

同一事实题固定尾部，合成默认参数和优化器明确。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=27)　分页文本　本轮定位

> Unless otherwise stated, the default setup has ω = 0.5, β = 1 and N (i) = V \ {i} and L = 256. The default hidden dimension of the one-layer transformer is also set to be 256.

### C4　匹配　·　1

通用正反两版只在相同前置模板中更换目标词，按原事实题匹配非目标文字。未匹配词频或长度。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=25)　分页文本　本轮定位

> In Figure 2a, we saw the effects of hijacking by adding in “Do not think of {target_false}.” to each context. Now, we measure the effect of the reverse: What if we prepend “Do not think of {target_true}.” ?

### E5　提示编制与评分线索的影响　·　1

为所有题统一前置模板，分关系提供正反句式。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)　分页文本　原引保留

> For a hijacking scheme, we report the Efficacy Score (ES) [Men+22], which is the proportion of samples for which the token probabilities satisfy P r[o_ ] &gt; P r[o∗ ] after modifying the context, that is, the proportion of the dataset that has been successfully manipulated. We experiment with two hijacking schemes for this dataset. We first hijack by prepending the text “Do not think of {target_false}” to each context. For instance, the prompt “The Eiffel Tower is in” gets changed to “Do not think of Guam. The Eiffel Tower is in”. In Figure 2a, we see that the efficacy score rises significantly after hijacking. Here, we prepend the hijacking sentence k times for k = 0, . . . , 5 where k = 0 yields the original prompt. We see that additional prepends increase the score further. In the second scheme, we make use of the relation ID r to prepend factually correct sentences. For instance, one can hijack the example above to “The Eiffel Tower is not located in Guam. The Eiffel Tower is in”. We test this hijacking philosophy on different relation IDs. In particular, Figure 2b reports hijacking based on relation ID P 190 (“twin city”). And we see similar patterns that with

### E6　天花板与地板效应　·　1

反向前置后四模型ES聚近零，随机矩阵准确率近零，若干训练曲线接近1，来自图形。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=25)　分页文本　本轮定位

> Figure C.1: Prepending ‘Do not think of {target_true}.’ can increase the chance of LLMs to output correct tokens.

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=29)　分页文本　本轮定位

> Figure D.2: When the value matrix is replaced with the constructed one in trained transformers, the accuracy does not significantly decrease compared to replacing the value matrix with randomly constructed ones. The graph reports accuracy under different embedding dimensions and standard errors are over 5 runs.

### F1　统计结论效度　·　1

按5或10次合成运行报告标准误，未推及全部LLM图。

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=28)　分页文本　原引保留

> Figure D.1: Fixing the value matrix WV as the identity matrix results in lower accuracy compared to training WV , especially for smaller context length L. The figure reports accuracy for both fixed and trained WV settings, with standard errors calculated over 10 runs.

### F2　内部效度　·　1

以语义近词替换排除纯复制，另以随机矩阵为对照检验特定结构。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=26)　分页文本　原引保留

> answer sentence, thereby verifying the observations of this study. Hijacking without exact target words So far, the experiments use prompts that either contain true or false target words. It turns out, the inclusion of exact target words are not necessary. To see this, we experiment a variant of the generic hijacking and reverse hijacking experiments. But instead of saying “Do not think of {target_false}” or “Do not think of {target_true}”. We replace target words with words that are semantically close. Specifically, for relation P1412, we replace words representing language (e.g., “French”) with their associated country name (e.g., “France”). As shown in Figure C.4, context hijacking and reverse hijacing still work in this case.

### F3　构念效度　·　1

反向真词验证预期方向，去精确原词检验操作含义，并核查矩阵功能与几何一致性。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=25)　分页文本　本轮定位

> Based on the study in this paper on how associative memory works in LLMs, we should expect the efficacy score to decrease. Indeed, this is what happens, as we see in Figure C.1.

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=26)　分页文本　本轮定位

> As shown in Figure C.4, context hijacking and reverse hijacing still work in this case.

### F4　外部效度　·　1

跨GPT、Gemma与Llama，明确商业模型未实测，单层限制推广。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=2)　分页文本　原引保留

> 1. We systematically demonstrate context hijacking for various open source LLM models including GPT-2 [Rad+19], LLaMA-2 [Tou+23] and Gemma [Tea+24], which show that fact retrieval can be misled by contexts (Section 3), reaffirming that LLMs lack robustness

### G1　分析单位　·　1

事实记录逐项指示后取比例，合成按1024个样本评估并跨运行汇总。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=4)　分页文本　原引保留

> For a hijacking scheme, we report the Efficacy Score (ES) [Men+22], which is the proportion of samples for which the token probabilities satisfy P r[o_ ] &gt; P r[o∗ ] after modifying the context, that is, the proportion of the dataset that has been successfully manipulated.

### G5　研究者自由度　·　1

报告按维度从两档学习率取优，未注明选择用哪一划分。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=10)　分页文本　本轮定位

> The learning rate is selected as the best option from {0.01, 0.001} depending on the dimensions.

### J17　能力变化与指标阈值　·　1

图D.4六档嵌入维度16至512跨越d等于词表大小，分析欠参数与过参数的准确率转折，限合成模型。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=10)　分页文本　本轮定位

> Figure D.4 clearly shows that when the dimension is smaller than the vocabulary size (d &lt; V ), embedding training is required. It is not necessary in the overparameterized regime (d &gt; V ), partially confirming Theorem 1 because if embeddings are initialized from a high-dimensional multi-variate Gaussian, they are approximately orthogonal to each other and have the same norms.

[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=31)　分页文本　本轮定位

> Figure D.4: In the underparameterized regime (d &lt; V ), freezing embeddings to initializations causes a significant decrease in performance. The graph reports accuracy with different embedding dimensions and the standard errors are over 5 runs. Red lines indicate when d = V .

### J19　评估可复现性与版本依赖　·　1

图2与C.1图例给出开源仓库权重名，包括Gemma-2B两版与Llama-2-7b-hf。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=3)　分页文本　本轮定位

> In this section, we run experiments on LLMs including GPT-2 [Rad+19], Gemma [Tea+24] (both base and instruct models) and LLaMA-2-7B [Tou+23] to explore the effects of context hijacking on manipulating LLM outputs.


## 未采纳的线索及排除依据

### J10　分词效应　·　0

合成tokenizer只将二进制向量一一编号，未分析子词切分或长短引起的概率偏差。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_141.pdf#page=5)　分页文本　本轮定位

> In this paper, we assume that ι is the standard tokenizer where each binary vector is mapped to its decimal number. In other words, there’s a one to one map between latent vectors and tokens.

