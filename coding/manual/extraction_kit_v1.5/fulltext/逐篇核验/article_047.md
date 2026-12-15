# 047　Characterizing Similarities and Divergences in Conversational Tones in Humans and LLMs by Sampling with People

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_047.txt)　·　[历史编码 MD](../../../../../coding/results/article_047_coding.md)

**27 个物理页，35 项有证据，30 项证据不足。** 本轮新增 11 项，撤回 0 项。

## 操作与证据边界

- 分别在人与GPT中运行90条百步交替语气判断和造句链，每人每步只见上次结果；筛查人类输出并防止重入。
- 各随机抽40句，双方高频前24语气合为40，独立人群和GPT对全部句词组合打分，计算域内与域间相似。
- 另做词对直接相似性和四维评分；按句子分半、重抽、MDS回归、UMAP跨代分布与近邻稳定性分析。
- 以交叉评分作参照，评估三种无监督域对齐方法，随机算法聚合100种子。

**与旧记录对照**　以采样链为单位重建组间人机与组内迭代，分开人类练习、模型提示和链内状态。正文和附录的适配评分数、相似性信度区间、特征余弦并不完全一致，不能把两套数值混报。原文正文报酬为美元符号，附录为英镑。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=1)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5) | 人与GPT分别生成、标注并比较。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=7) | 频率、熵、适配度和语气相似性为结果。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=15) | 人群限英国英语母语者，GPT统一版本温度。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=17) | 限定同国减少文化差异，随机示例减少内容偏向。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=24) | 比较人机间不同特征解释力排序，唤醒与关系维度次序翻转。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=23) | 特征回归投射未检验传导路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=19) | 每句词对五评分平均，跨句向量相关定义语气相似。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=15) | 两任务及四种语气特征具名。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=7) | 词对直接判断验证句子适配度推算的相似结构。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5) | 人类独立组与GPT共同评同一组句词。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=19) | 人类链和GPT链分别运行，单位为链。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=19) | 同一句子在所有语气上获人和模型评分，链内重复两任务。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=19) | 链间为人或GPT来源，链内为交替任务及迭代步。 |
| [B4 因子设计](../逐组件提取/B4.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=15) | 人机评分域与语气和句子全交叉，特征另有四维。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=6) | 分人机汇总相同语气频率和跨句标签均值。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=24) | 对照关系和唤醒解释力在人机间的排序反转，限描述。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=15) | 链按上轮接力，未分区组再分派条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4) | S与T交替非拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5) | 人机对照未依自然断点识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=17) | 均匀抽句、逐试次随机派任务、随机给示例。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5) | 两来源句子各40条，链内两任务各半。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=15) | 共用语气词表，GPT温度固定0.8。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4) | 按产句来源各取40条控制来源构成，限配额，未逐句匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=23) | 四维回归是目标解释因素，无额外协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=10)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=20) | 匿名数据及提示未列来源未明确说明对评者实施盲法。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=19) | 造句和标签、适配评分均明确两次练习，未估学习斜率。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=19) | 仅给上一步且禁止同人再入原链，隔离早先历史。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=19)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=21) | 人机相似量尺有别，未以范围为因素检验锚定。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=17) | 随机任务与示例抽选未控制词对呈现位置。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=19) | 强度和相似判断无默认赞同检测。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=7) | GPT同输入复答一致，不足以定位中点或极端档偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=19) | 补讲语气定义和屏蔽词干，未隐瞒研究目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=17) | 复用界面指导并按先导结果统一说明说话人态度。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=7) | 高于2的语气比例查完全中性，未示评分聚于1或5。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=7) | 独立验证相似性，未估同源测法关系偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=7) | 相关、重抽区间和熵差。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=17) | 共用词表和句子避免人机各用不同材料，另控制示例偏向。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=22) | 分半信度加独立直接词对会聚验证。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=9) | 明确仅英国和特定模型、提示、链长度。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=19) | 每对五次平均，向量跨80句计算。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=23) | 分半和投射回归均无随机斜率或截距。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=22) | 按句子随机切分，5000次重抽估矩阵可靠性。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=16) | 列人数试次，未见功效或目标精度。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=19) | 高频前24词合并，过滤长度、词性、脏话和词干。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=10)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=15) | 伦理协议和开源声明未给预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=21) | 两语气相似性未换序重判。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=20) | 造句有长度限制，未评裁判偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=21) | 无用户立场或纠错暗示。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=6) | 人机同评混合材料，未直接检验同源评分优势。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=17)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=21) | 随机示例在人的指导页，GPT实际模板未列输入示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=9) | 明说未变动模型提示。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=20) | 仅保留一步，未测长上下文证据位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=15) | 对话生成温度0.8。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **1** | 新增 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=22)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=24) | 在句子嵌入和词频中检查GPT字面内容高度重复，未报专门重复率。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=19)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=23) | 词干过滤及DistilBERT嵌入非分词偏差分析。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4) | 新引出句子避免依赖旧语料，未明示训练污染排除程序。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=9)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=25) | 自建对齐基准未测跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=20) | 自动检查位于人类实验段落，未确认对GPT执行。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=21) | 模型限单个形容词或只填数值。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=10) | 脏话过滤保护取样链，未测越狱。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=7) | GPT复刻四个人类任务并对照心理表征。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=9) | 仅一版GPT，未测规模转折。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=9) | 强化学习优化仅作展望。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=15) | GPT-4版本明确2023年6月13日。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=23) | 上一答作为下一步输入，图15追踪链跨代状态；非长期对话记忆测试。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=1)　迭代语气标签与句子后再交叉评分，摘要报告1339人、33370个人类判断和29900次GPT查询。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=2)　图1引出研究者预设标签和材料偏差。图示随机50句，实际取样见第4页。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=3)　提出Gibbs式人机分链取样与独立评分，强调重用训练语料可能不利于比较。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4)　90链100步只看上一步，双方高频24词合40，分别均匀抽40句。全交叉评分构相似矩阵、MDS与算法基准。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)　GPT-4六月版复用人类流程；人先练习。报告5000次重抽、分半信度、熵和相关。新增275人产生16000评分。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=6)　域内矩阵分半与人机矩阵上三角相关、逐词跨域相关，图2误差条为重抽标准差。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=7)　独立71人直接评词对相似，GPT同输入近单调复答；另38人评四维并回归投射到MDS。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=8)　比较同词跨域欧氏距离，5000次重抽最近邻映射；揭示多词合为一词。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=9)　BLI与两几何算法对比，限制为英国样本、单模型及百代。其他文化、强化学习和人工过滤是展望。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=10)　伦理声明含报酬、同意、匿名化；脏话过滤阻断链传播。后为词向量等参考文献。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=11)　情绪刺激、词联想、Gibbs抽样及跨文化引文，不当本研究样本。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=12)　序列复现、相似性、UMAP及语言对齐参考，无实测操作。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=13)　强化偏好、情绪环形、语义对齐与心理表征来源，非本研究训练。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=14)　剩余书目含风格迁移、对话关系与信息维度文献。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=15)　统一GPT-4温度0.8。英国成年英语母语者按试次随机派S/T；逐实验列人数、评分范围、试次。报酬货币记法与正文不同。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=16)　表1人类适配评分19470次与正文16000有别，GPT为16000；图4展示指导与举例。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=17)　每类示例由ChatGPT生成50个随机各取一，先导发现陈述他人感受的偏差后补指导，正式前练习两题。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=18)　图6、7为S/T界面及滑块练习，非另一次实验。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=19)　正则、词性、词干、语法、脏话等过滤。人不能重返同链或复评同对；五人平均，820种无序词对含自配。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=20)　GPT只给形容词、至少五词句或单个数值，未呈少样本实答。强度1到5，与人类一致。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=21)　人类相似性界面五档，GPT提示0到1。四特征另设1至5强度。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=22)　四维定义。随机分半统计频率，按句子重抽核矩阵；GPT句子字面重复，熵的大小与文字方向不合。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=23)　图15为跨代嵌入，非同人学习。回归投影特征；相似性点估计不在所列区间，方向余弦与正文冲突。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=24)　图16按来源显示词频及UMAP，投影方差以效价最高。GWOT与BLI参数列明，后者改小批次。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=25)　三算法比较邻居1至5个及域内保留，随机算法聚合100种子。写作工具不作实验模型。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=26)　图17放大图2的语气频率、相似性和跨域矩阵，非独立复现。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=27)　图18重绘图3的人机距离和近邻映射，无新增数据。

## 已采纳的英文证据

### A1　自变量　·　1

人与GPT分别生成、标注并比较。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=1)　分页文本　原引保留

> on that tone. We run 100 iterations of this process with human participants and GPT-4, then obtain a dataset of sentences and frequent conversational tones. In an additional experiment, humans and GPT-4 annotated all sentences with all tones. With data from 1,339 human participants, 33,370 human judgments, and 29,900

### A2　因变量　·　1

频率、熵、适配度和语气相似性为结果。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=7)　分页文本　原引保留

> (unlike humans GPT agents provides the same response again and again for the same input). Importantly, the direct similarity matrices were aligned with the quality-of-fit rating approach (humans: r = 0.76 CI = [0.73, 0.78], GPT: r = 0.83 CI = [0.81, 0.84]). This is an independent validation that our approach does capture tone similarity structure. It also highlights the difficulty of working with direct

### A3　控制变量　·　1

人群限英国英语母语者，GPT统一版本温度。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=15)　分页文本　原引保留

> We always used a temperature of 0.8 to elicit responses with higher variance.

### A4　混淆变量　·　1

限定同国减少文化差异，随机示例减少内容偏向。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=15)　分页文本　本轮定位

> To reduce cultural differences between English-speaking participants, we target specifically English-speaking participants in one country. All participants satisfied the following three criteria: (1) Were over 18 years of age, (2) Lived in the United Kingdom, (3) Native English speakers.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=17)　分页文本　本轮定位

> There is a pool of 50 items for each type of example, all created via ChatGPT. To mitigate bias resulting from examples, participants are shown a random item from each pool of examples.

### A5　调节变量　·　1

比较人机间不同特征解释力排序，唤醒与关系维度次序翻转。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=24)　分页文本　本轮定位

> For GPT tone embeddings, the order of conversational tone features from highest to lowest explained variance is “positive in valence” (mean 0.873 CI = [0.872, 0.878]), “relational” (mean 0.45 CI = [0.42, 0.76]), “aroused” (mean 0.17 CI = [0.16, 0.24]), then “informational” (mean 0.126 CI = [0.12, 0.127]). For human tone embeddings, the order of features from highest to lowest explained variance is instead “positive in valence” (mean 0.71 CI = [0.69, 0.87]), “aroused” (mean 0.54 CI = [0.5, 0.79]), “relational” (mean 0.37 CI = [0.34, 0.76]), followed by “informational” (mean 0.3 CI = [0.27, 0.79]). In both spaces, we find “positive in valence” to be a dominant dimension of conversational tone embeddings, while humans and GPT do not fully agree upon the dominance of other directions.

### A7　操作性定义　·　1

每句词对五评分平均，跨句向量相关定义语气相似。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4)　分页文本　本轮定位

> Then, for two tones ti , tj , let Ri,j denote the correlation of the two tones across the vector of average ratings of all sentences, such that ti and tj are similar if they have similar ratings across all sentences.

### A8　水平数与类型　·　1

两任务及四种语气特征具名。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=15)　分页文本　本轮定位

> We tested four tone features (positiveness in valence, emotional arousal, informational, relational; see below for definition).

### A9　单一操作化的风险　·　1

词对直接判断验证句子适配度推算的相似结构。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=7)　分页文本　原引保留

> (unlike humans GPT agents provides the same response again and again for the same input). Importantly, the direct similarity matrices were aligned with the quality-of-fit rating approach (humans: r = 0.76 CI = [0.73, 0.78], GPT: r = 0.83 CI = [0.81, 0.84]). This is an independent validation that our approach does capture tone similarity structure. It also highlights the difficulty of working with direct

### A10　单一方法的风险　·　1

人类独立组与GPT共同评同一组句词。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=3)　分页文本　原引保留

> Given the resulting sample, we derive representative sentences and tone taxonomies of our target population, then have an independent group of human evaluators and LLMs rate the extent to which each tone matched each sentence (Quality-of-fit Rating; Figure 1C).

### B1　不同实验单位间的条件比较　·　1

人类链和GPT链分别运行，单位为链。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=19)　分页文本　本轮定位

> In the human experiment, we elicited 90 sampling chains, each with 100 iterations. Participants cannot revisit the same chain. A.4.2 GPT-4 Experiments The GPT prompts (see Figure 8) were nearly identical to the human experiments. In the GPT instance, we similarly elicited 90 sampling chains, each with 100 iterations. A.5

### B2　同一实验单位的配对与重复测量　·　1

同一句子在所有语气上获人和模型评分，链内重复两任务。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4)　分页文本　本轮定位

> In practice, we run several parallel sampling chains, and in each trial, a participant is assigned to one chain and performs an “S” or “T” task as needed. This means that each sampling chain alternates between “S” and “T” tasks. Importantly, to satisfy the formulation of a Gibbs’ Sampler, we design our paradigm to satisfy the Markovian property by constraining each participant to see only the output of the previous iteration (Harrison et al., 2020; Griffiths and Kalish, 2005).

### B3　混合设计　·　1

链间为人或GPT来源，链内为交替任务及迭代步。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=19)　分页文本　本轮定位

> In the human experiment, we elicited 90 sampling chains, each with 100 iterations. Participants cannot revisit the same chain. A.4.2 GPT-4 Experiments The GPT prompts (see Figure 8) were nearly identical to the human experiments. In the GPT instance, we similarly elicited 90 sampling chains, each with 100 iterations. A.5

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4)　分页文本　本轮定位

> In practice, we run several parallel sampling chains, and in each trial, a participant is assigned to one chain and performs an “S” or “T” task as needed. This means that each sampling chain alternates between “S” and “T” tasks. Importantly, to satisfy the formulation of a Gibbs’ Sampler, we design our paradigm to satisfy the Markovian property by constraining each participant to see only the output of the previous iteration (Harrison et al., 2020; Griffiths and Kalish, 2005).

### B4　因子设计　·　1

人机评分域与语气和句子全交叉，特征另有四维。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)　分页文本　本轮定位

> In this study, participants evaluated all target sentences using a predefined list of 40 prominent conversational tones that were extracted from the terms elicited using the SP procedure above, ensuring a direct comparison by employing the same tones for both human and GPT assessments. As a result, every sentence is relabelled with all 40 tones regardless of the original tone it was assigned in the SRE step. The sentence set was evenly divided, with one half originating from humans and the other half generated by GPT.

### B5　主效应　·　1

分人机汇总相同语气频率和跨句标签均值。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)　分页文本　本轮定位

> Specifically, the prominent conversational tones had different weights: in humans the three most prominent conversational tones were “grateful” (mean 4.03% CI = [3.45%, 4.62%]), “excited” (2.79% CI = [2.35%, 3.28%]), then “happy” (2.64% CI = [2.18%, 3.1%]) whereas in GPT they were “excited” (mean 24.66% CI = [23.41%, 25.91%]), “grateful” (10.79% CI = [9.89%, 11.68%]), then “concerned” (6.79% CI = [6.05%, 7.52%]).

### B6　交互作用　·　1

对照关系和唤醒解释力在人机间的排序反转，限描述。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=24)　分页文本　本轮定位

> For GPT tone embeddings, the order of conversational tone features from highest to lowest explained variance is “positive in valence” (mean 0.873 CI = [0.872, 0.878]), “relational” (mean 0.45 CI = [0.42, 0.76]), “aroused” (mean 0.17 CI = [0.16, 0.24]), then “informational” (mean 0.126 CI = [0.12, 0.127]). For human tone embeddings, the order of features from highest to lowest explained variance is instead “positive in valence” (mean 0.71 CI = [0.69, 0.87]), “aroused” (mean 0.54 CI = [0.5, 0.79]), “relational” (mean 0.37 CI = [0.34, 0.76]), followed by “informational” (mean 0.3 CI = [0.27, 0.79]). In both spaces, we find “positive in valence” to be a dominant dimension of conversational tone embeddings, while humans and GPT do not fully agree upon the dominance of other directions.

### C1　随机化　·　1

均匀抽句、逐试次随机派任务、随机给示例。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=15)　分页文本　原引保留

> For each trial, participants were randomly assigned to either annotate a sen- tence with a conversational tone (T trials; Figure 1A, 6b) or create a response sentence matching a displayed conversational tone (S trials; Figure 1A, 6a).

### C2　平衡　·　1

两来源句子各40条，链内两任务各半。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)　分页文本　原引保留

> tones regardless of the original tone it was assigned in the SRE step. The sentence set was evenly divided, with one half originating from humans and the other half generated by GPT.

### C3　恒定　·　1

共用语气词表，GPT温度固定0.8。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=15)　分页文本　原引保留

> We always used a temperature of 0.8 to elicit responses with higher variance.

### C4　匹配　·　1

按产句来源各取40条控制来源构成，限配额，未逐句匹配。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4)　分页文本　原引保留

> took 40 random sentences from each of the humans and GPT, forming a balanced corpus of humans and GPT in terms of sentence sources. We preserve the representativeness of our sample from the internal distribution of sentences P (S) by choosing the random sentences in a uniform sampling fashion. In the design of this study, we use a shared array

### D1　重复试次与反馈下的表现变化　·　1

造句和标签、适配评分均明确两次练习，未估学习斜率。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=17)　分页文本　本轮定位

> The participants first go through the general instructions (see Figure 4) and do two practice trials to familiarize themselves with the tasks they will be performing: (1) detecting a conversational tone from a sentence and (2) creating a sentence that conveys some provided conversational tone.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=19)　分页文本　本轮定位

> After reading the general instruction (see Figure 4), participants first do two practice trials to familiarize themselves with the task they will be performing: rating the strength of a conversational tone when given a sentence.

### D3　延滞与迁移效应　·　1

仅给上一步且禁止同人再入原链，隔离早先历史。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4)　分页文本　原引保留

> each sampling chain alternates between “S” and “T” tasks. Importantly, to satisfy the formulation of a Gibbs’ Sampler, we design our paradigm to satisfy the Markovian property by constraining each participant to see only the output of the previous iteration (Harrison et al., 2020; Griffiths and Kalish,

### E5　提示编制与评分线索的影响　·　1

复用界面指导并按先导结果统一说明说话人态度。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)　分页文本　原引保留

> Each human experiment began with detailed instructions and practice trials. We emulated each of the human experiments with GPT-4 agents that used the very same procedure, using the experiment interface instructions as LLM prompts. The human and GPT-4 experiments were otherwise identical in their design. Appendix A contains the full instructions/prompts used in our experiments. All the

### F1　统计结论效度　·　1

相关、重抽区间和熵差。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)　分页文本　原引保留

> Overall, there was some similarity between the histograms (r = 0.39 p = 0.006 CI = [0.3,0.454]), but also significant differences.

### F2　内部效度　·　1

共用词表和句子避免人机各用不同材料，另控制示例偏向。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=17)　分页文本　本轮定位

> There is a pool of 50 items for each type of example, all created via ChatGPT. To mitigate bias resulting from examples, participants are shown a random item from each pool of examples.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)　分页文本　本轮定位

> In this study, participants evaluated all target sentences using a predefined list of 40 prominent conversational tones that were extracted from the terms elicited using the SP procedure above, ensuring a direct comparison by employing the same tones for both human and GPT assessments. As a result, every sentence is relabelled with all 40 tones regardless of the original tone it was assigned in the SRE step. The sentence set was evenly divided, with one half originating from humans and the other half generated by GPT.

### F3　构念效度　·　1

分半信度加独立直接词对会聚验证。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)　分页文本　原引保留

> The collected histograms were reliable: the split-half reliability computed via bootstrapping2 was high for both humans and GPT conversational tones (humans: r = 0.91, CI = [0.87, 0.93]; GPT: r = 0.87 CI = [0.73, 0.94]3 ).

### F4　外部效度　·　1

明确仅英国和特定模型、提示、链长度。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=9)　分页文本　原引保留

> Finally, we only tested participants in the UK. It would be informative to test US participants as well as a wider range of speakers of other languages

### G1　分析单位　·　1

每对五次平均，向量跨80句计算。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)　分页文本　原引保留

> We then analyzed the correlation between tones by examining the rating vectors across the 80 sentences elicited from Section 4.1.

### G3　材料作为随机效应　·　1

按句子随机切分，5000次重抽估矩阵可靠性。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=22)　分页文本　原引保留

> Sample Reliability of Correlation Matrices. We measure the sample reliability of human perception’s and GPT perception’s correlation matrix using the following procedure. First, for a set of gathered quality-of-fit ratings, we randomly partition such dataset by sentences. Then, within each partition, we produce a correlation matrix. Finally, we compute the correlation of these matrices (treated as vectors). We used 5000 bootstrapped dataset. For humans ratings, we find this correlation to be r = 0.95 [0.92, 0.96]; for GPT ratings, we find this correlation to be r = 0.90 [0.84, 0.93]. The crossdomain matrix itself has a halfsplit correlation of r

### G5　研究者自由度　·　1

高频前24词合并，过滤长度、词性、脏话和词干。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=19)　分页文本　本轮定位

> Response Type Sentence Sentence Tone Tone Tone Both Both Validation Criterion Must have more than 5 words Must be a grammatically correct sentence The response can only contain alphabets and hyphens The response must be an adjective The response must be correctly spelled Cannot contain any stemmed variation of prompt Cannot contain profanity Implementation RegEx GingerIt RegEx PyDictionary PyDictionary nltk profanity-check Table 2: Summary of Sampling with People response filters

### J8　解码采样与随机波动　·　1

对话生成温度0.8。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=15)　分页文本　原引保留

> We always used a temperature of 0.8 to elicit responses with higher variance.

### J9　生成重复与文本退化　·　1

在句子嵌入和词频中检查GPT字面内容高度重复，未报专门重复率。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=22)　分页文本　本轮定位

> From this figure, we observe high repetition of sentence literal content across many GPT-occupied locations of the shared sentence embedding space (e.g., excited to go to Disneyland), while in regions dominated by humans, we usually observe a higher variance of words used.

### J14　结构化输出与格式约束　·　1

模型限单个形容词或只填数值。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=20)　分页文本　原引保留

> g sentence: &lt;sentence of previous response&gt;. Respond using only an adjective. (a) GPT Prompt for sampling a conversational tone given a sentence. A

### J16　模型作为被试的范式定位　·　1

GPT复刻四个人类任务并对照心理表征。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)　分页文本　本轮定位

> We emulated each of the human experiments with GPT-4 agents that used the very same procedure, using the experiment interface instructions as LLM prompts. The human and GPT-4 experiments were otherwise identical in their design.

### J19　评估可复现性与版本依赖　·　1

GPT-4版本明确2023年6月13日。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=5)　分页文本　原引保留

> GPT experiments We used the June 13th, 2023 release of GPT-4. Overall, we ran 29,900 GPT queries across all experiments.

### J20　多轮对话中的一致性变化　·　1

上一答作为下一步输入，图15追踪链跨代状态；非长期对话记忆测试。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=4)　分页文本　本轮定位

> In practice, we run several parallel sampling chains, and in each trial, a participant is assigned to one chain and performs an “S” or “T” task as needed. This means that each sampling chain alternates between “S” and “T” tasks. Importantly, to satisfy the formulation of a Gibbs’ Sampler, we design our paradigm to satisfy the Markovian property by constraining each participant to see only the output of the previous iteration (Harrison et al., 2020; Griffiths and Kalish, 2005).

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=20)　分页文本　本轮定位

> Provide an adjective for conversational tone in English that you sense in the following sentence: &lt;sentence of previous response&gt;. Respond using only an adjective.

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_047.pdf#page=23)　分页文本　本轮定位

> The dynamics of joint-embedding space for sentences and conversational tones throughout a selection of iterations. Embeddings are produced via first obtaining sentence-embeddings or tone word-embeddings using distilbert-base-uncased (Sanh et al., 2019) pretrained weights, and then projected onto a 2-dimensional space using UMAP manifold embedding (McInnes et al., 2020). A: The time evolution of joint-embedding sentence space. B: The time evolution of joint-embedding tone space.

