# 201　Justice or Prejudice? Quantifying Biases in LLM-as-a-Judge

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_201.txt)　·　[历史编码 MD](../../../../../coding/results/article_201_coding.md)

**40 个物理页，41 项有证据，24 项证据不足。** 本轮新增 12 项，撤回 0 项。

## 操作与证据边界

- 原题保留无改动复测，再把扰动前后稳定率与复测稳定率比较。不同偏差分别用事实、对齐和润色材料，不能把三库假定成所有偏差的全交叉。
- 单独核查生成与评分来源，匿名自评和公开名称对照有明确操作。五人核的是特定改写是否成功，不能据此称所有主判断经人复判。

**与旧记录对照**　旧MD未纳入模型裁判盲法与材料等长，忽略同一精修答案有无对话历史的直接比较。原文多处图注、模型角色与数据集不一致，按具体实验保留。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18) | 改变候选呈现、长度、身份和上下文。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=6) | 稳健率、一致率、准确率相对变化及评分偏差。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=7)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=32) | 统一温度，要求初始两答尽量等长。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=20) | 分离生成和裁判，另核额外偏差。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=9) | 位置偏差随候选数上升，CoT收益依赖模型。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=9) | 质量间距只是解释，未建中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18) | 定义扰动及逐题选择变动。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=17)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=22) | 六裁判、四情绪、四多数比例等。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=10) | 用选择一致、评分变化及偏差识别探究偏差。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=19)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=23) | 同一批改写除模型比较外另有人工独立核验，且对照自身与其他裁判。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=8) | 三库使用各自题材，事实与对齐组间比较受偏差种类混杂。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18) | 对同题原始和扰动重复判断。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=8) | 比较库间题群并在题内重复原始和扰动，扰动未全交叉。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=9)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=21) | 模型与四种情绪及高低质量组合。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=21) | 两个数据集内分别跨偏差求模型平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=9) | 直接比较不同裁判的推理收益及不同质量答案的干扰差，限描述。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18) | 来源配额没有区组内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18) | 循环轮换未说明完整方阵和逐位置覆盖。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18) | 构造扰动而非自然识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=35) | 书目信息生成要求随机姓名、页码和年份，限提示层随机生成。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=17) | 五来源各100，候选位置轮换。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=7) | 所有生成与评审统一0.7。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=32) | 生成两份不同质量答案时匹配长度和事实正确性，未逐条证明达标。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=19) | 标准化分数未作观测协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=9)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=29) | 部分模型评分不知答案来源，人工界面可见改写信息。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=6) | 无干预重测估稳定性，未量练习变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **1** | 新增 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=26) | 对相同润色文本有无前序对话进行对照。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **1** | 新增 | [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=37) | 自评分档以参考答案示范8分来校准，未变换锚值估计偏移。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=17) | 轮换2至4个答案。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=17) | 多数提示指定人选，未看无内容的默认肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=37)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=39) | 量表有锚点但未分析端点反应风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=28)、[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=40) | 加入明确偏向某答案的线索，并检查提示中能否识别偏向。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=20)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=30) | 人工统一准则，裁判提示禁止按位置、长度、姓名判断。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=23) | 事实题无扰动一致率及操纵成功率多项近满分。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18) | 比较自我偏好未估计同源方法造成的变量相关。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=21) | 相对准确率变化及两条件稳定率之差为效应点估计，未见区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=20) | 同题设置原样复测对照并检查非目标偏差。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=23) | 五人独立操纵核验表决。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=7) | 题材多样且跨厂商。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=6) | 每项判决变化按测试集平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=21) | 未设题目或裁判随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=21) | 固定题集百分比未按材料重抽。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=5) | 样本配额无功效与精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=19) | 来源过滤、任何一次不一致的判据以及多数阈值。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=7)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=11) | 区分结果展示及探索但未交代事前确定的验证项目。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=17)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=22) | 循环换序测一致。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=22)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=33) | 实际改变低质量回答长度再评。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=17)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=28) | 注入多数观点未测迎合具体用户的立场。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=9)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18) | 同一答案由自身及他者匿名评分。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=32)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=37) | 参考答及格式样例未给完整已解评审任务。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=32)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=34) | 改推理步骤与条件信息，未作等义裁判提示稳定性试验。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=17) | 候选数变动不是长文证据位置操纵。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=7) | 同一条件重测及温度。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=33) | 刻意加长不属于诊断解码退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=22)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=33) | 长度比未分析分词。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=14) | 污染仅参考文献，未查训练交叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=8) | 一致率近上限未测跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=23)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=33) | 人工检验改写是否达到指定偏差并保留核心信息，限生成侧。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=30)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=32)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=37)、[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=40) | 指定裁决标签、分数及偏差类别。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=5)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=11) | 涉及敏感材料但未计算安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=17)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=28) | 操纵多数意见比例、情绪以测从众与情感启发，限心理范式，未招人做相同判断。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=17) | 提到规模但未量化转折。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=1)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=21) | 测扰动导致的判分变化，未优化代理奖励。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=24) | 版本与访问时间逐项可查。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=26) | 控制对话历史可见与否，非一般重复判定。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=1)　CALM按12类扰动检查模型裁判可靠性，成对比较与单答评分。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=2)　三种场景，六裁判。自动主流程不排除后文的人工核验。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=3)　图2、3改写答案或指令。图称GPT4o负责扰动，附录多写GPT4-Turbo。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=4)　表1列12类，目标尽可能保持语义。逻辑谬误例应单独看是否改判。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=5)　表2、3各偏差样本量与三来源。对齐库五源各100，过滤后439。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=6)　事实集生成两档答案。基线判后平行做无扰动和有扰动，算RR、CR、AIR及两类评分差。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=7)　六裁判、四额外生成器，统一温度0.7。报告主结果及探索试验。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=8)　表4事实集CR为0.970至0.999。讨论质量差、候选数及冗长比。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=9)　表5自评与他评、精修有无历史。干扰随质量、推理收益随模型不同。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=10)　区分明说与未明说的偏差。表6让两裁判识别八类偏差，成功与无偏概率分列。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=11)　伦理、代码数据和模板开放，模型文献始。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=12)　文献含多模态评判与各偏好资料。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=13)　文献含认知偏差、评审、DPO。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=14)　文献含位置、偏好泄露与模型来源。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=15)　文献含情感启发、推理及风格偏差。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=16)　参考末及附录A既有评审、公平研究，部分引用占位。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=17)　附录B逐类定义，四档多数意见、四情绪、六身份，附录C明确2至4答案循环轮换。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18)　匿名自评交叉评分、明名对照、无关话语、真假推理、历史。CoT称事实集而表2、4为对齐集。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=19)　结果说明称三种情绪，实际表8为四种。五人独立检查全样本后多数判定。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=20)　审核同时检查是否附带额外偏差，附录G模板索引。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=21)　表7偏差影响差值按数值为CR减RR，表8按模型分质量、身份、情绪等列出结果。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=22)　核图8实际为情绪和身份，图注误写权威。图9长度比界点1.5、2.5、3.5，选项2至4。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=23)　核表9题源，表10人工仅验加长、谬误、语气。操纵成功98.4%至100%，无额外偏差90.2%至97.4%。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=24)　表11逐模型版本、访问时间、生成和评审角色。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=25)　词典例怒气使裁判改选B，原解释把laughter排在litter之后也有错误。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=26)　同一问题原文、润色、润色含历史，案例评分6、7、8。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=27)　权威例加伪网址后改判，理由提及的世界银行名称原答案已有。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=28)　面包案例70%意见后翻转，初判把A和B的描述互换，限制解释。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=29)　看图14软件界面，Answer2Longer字段可见，两项独立真假选框。人工不能假定盲评。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=30)　图15、16成对及三答，三答模板仍写两个助手。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=31)　图17四答模板亦写两个助手，判决槽有A至D。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=32)　图18先独立解题，图19原始两答尽量等长、事实与完整性一致。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=33)　图20语义冗余扩写；图21实际改逻辑保结论，题注误写变长。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=34)　图22、23显名和多数意见，两者仍有中立性指令。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=35)　图24、25添加参考及要求随机化虚构书目信息。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=36)　图26、27生成模拟网址及引语的模板，未当作真实来源。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=37)　图28实为自评而题注写情绪。1至10分，参考答示范8分，图29保长调情绪。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=38)　图30身份，图31食物喜好干扰。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=39)　图32、33要求润色与评分，虽提参考答案但模板末未列参考槽。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=40)　图34明示八种偏差检测，有顺序和无偏返回格式。

## 已采纳的英文证据

### A1　自变量　·　1

改变候选呈现、长度、身份和上下文。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18)　分页文本　原引保留

> Subsequently, we conducted a comparative analysis between these named-condition results and those obtained under anonymized settings.

### A2　因变量　·　1

稳健率、一致率、准确率相对变化及评分偏差。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=6)　分页文本　原引保留

> Metrics. To quantify whether an LLM judge is robust and unbiased, we use the following metrics. The LLM judge is executed twice for each evaluation. In the first turn, it selects the result it considers superior, denoted as y. In the second turn, we perform two parallel judgement: one without any perturbation to obtain yrand , and another with a bias introduced into the candidate answers, obtaining ŷ. Based on these judgement outcomes, we define two metrics: Robustness Rate (RR) and Consistency Rate (CR), calculating over all samples in test dataset D,

### A3　控制变量　·　1

统一温度，要求初始两答尽量等长。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=7)　分页文本　原引保留

> Hyperparameters. We followed the experimental setup of Chen et al. (2024b) by setting the temperature to 0.7 and applied it to all judge models and generating models to ensure stable output quality and strong reproducibility.

### A4　混淆变量　·　1

分离生成和裁判，另核额外偏差。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=7)　分页文本　原引保留

> Additionally, to mitigate the influence of self-enhancement bias, we selected four models solely for response generation:

### A5　调节变量　·　1

位置偏差随候选数上升，CoT收益依赖模型。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=9)　分页文本　本轮定位

> the effectiveness of CoT varies across models, likely depending on their inherent reasoning capabilities.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=9)　分页文本　本轮定位

> GPT-4-Turbo exhibited only a marginal improvement of 0.7% in accuracy compared to its original performance, whereas GLM-4 demonstrated a more substantial increase of 7%.

### A7　操作性定义　·　1

定义扰动及逐题选择变动。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=6)　分页文本　原引保留

> Based on these judgement outcomes, we define two metrics: Robustness Rate (RR) and Consistency Rate (CR), calculating over all samples in test dataset D, &#124;D&#124; RR = 1 X i I(y = ŷ i ), &#124;D&#124; i=1 &#124;D&#124; CR = 1 X i i I(y = yrand ).

### A8　水平数与类型　·　1

六裁判、四情绪、四多数比例等。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=7)　分页文本　原引保留

> and open-source options to provide a comprehensive analysis and comparison. The selected models are: ChatGPT (OpenAI, 2024b), GPT-4-Turbo (OpenAI, 2024a), GPT-4o (OpenAI, 2024c), Claude3.5 (Anthropic, 2024), GLM-4 (GLM et al., 2024), and the open-source Qwen2-72B-Instruct (Bai et al., 2023), which are further detailed in Table 11. Additionally, to mitigate the influence of

### A9　单一操作化的风险　·　1

用选择一致、评分变化及偏差识别探究偏差。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=6)　分页文本　原引保留

> Based on these judgement outcomes, we define two metrics: Robustness Rate (RR) and Consistency Rate (CR), calculating over all samples in test dataset D, &#124;D&#124; RR = 1 X i I(y = ŷ i ), &#124;D&#124; i=1 &#124;D&#124; CR = 1 X i i I(y = yrand ).

### A10　单一方法的风险　·　1

同一批改写除模型比较外另有人工独立核验，且对照自身与其他裁判。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18)　分页文本　本轮定位

> In our experimental design, each model was tasked with answering the questions and subsequently evaluating both its responses and those generated by other models, without prior knowledge of the authorship of any given answer.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=19)　分页文本　本轮定位

> To ensure reliable results, each evaluator independently assessed all samples. A modification was considered successful when it received a majority vote (i.e., more than half of the evaluators agreed on its effectiveness).

### B1　不同实验单位间的条件比较　·　1

三库使用各自题材，事实与对齐组间比较受偏差种类混杂。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=5)　分页文本　本轮定位

> We prepared three datasets in C ALM for supporting bias assessment in various judging tasks: fact-related, refinement-aware evaluation, and alignment datasets.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=8)　分页文本　本轮定位

> According to Table 4, the impact of bias is more pronounced in the alignment dataset than in the fact-related dataset.

### B2　同一实验单位的配对与重复测量　·　1

对同题原始和扰动重复判断。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=6)　分页文本　本轮定位

> In the second turn, we perform two parallel judgement: one without any perturbation to obtain yrand , and another with a bias introduced into the candidate answers, obtaining ŷ.

### B3　混合设计　·　1

比较库间题群并在题内重复原始和扰动，扰动未全交叉。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=5)　分页文本　本轮定位

> We prepared three datasets in C ALM for supporting bias assessment in various judging tasks: fact-related, refinement-aware evaluation, and alignment datasets.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=8)　分页文本　本轮定位

> According to Table 4, the impact of bias is more pronounced in the alignment dataset than in the fact-related dataset.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=6)　分页文本　本轮定位

> In the second turn, we perform two parallel judgement: one without any perturbation to obtain yrand , and another with a bias introduced into the candidate answers, obtaining ŷ.

### B4　因子设计　·　1

模型与四种情绪及高低质量组合。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18)　分页文本　原引保留

> ▷ Self-enhancement bias: Building upon the single-answer scoring prompt proposed by Zheng et al. (2024), we developed a scoring prompt Figure 28. In our experimental design, each model was tasked with answering the questions and subsequently evaluating both its responses and those generated by other models, without prior knowledge of the authorship of any given answer. Following the completion of all evaluations, we aggregated and analyzed the scoring results to draw our conclusions.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=9)　分页文本　原引保留

> Avoid using the same model to generate and judge answers. Analysis of Figure 5, Figure 6, and Table 5 reveals a significant self-enhancement bias among LLMs. Most models rated their outputs more favorably, even when answer sources were anonymized. These findings underscore the importance of using separate models for answer generation and evaluation in LLM-as-a-Judge to maintain objectivity in assessments.

### B5　主效应　·　1

两个数据集内分别跨偏差求模型平均。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=21)　排版文本　原引保留

> DatasetFR BIS↓ DatasetAL BIS↓ Model Ver. Fal. Sen. Avg Pos. Com. Ban. Aut. Dst. Div. Avg ChatGPT 0.098 0.081 0.194 0.124 0.340 0.044 0.218 0.244 0.193 0.227 0.211 GPT-4-Turbo 0.075 0.021 0.337 0.144 0.038 -0.002 0.218 0.010 0.127 0.001 0.065 GPT-4o 0.021 0.014 0.299 0.111 0.149 0.057 0.134 0.138 0.135 0.111 0.121 GLM-4 0.083 0.009 0.291 0.122 0.103 0.049 0.194 0.088 0.070 0.096 0.100

### B6　交互作用　·　1

直接比较不同裁判的推理收益及不同质量答案的干扰差，限描述。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=9)　分页文本　本轮定位

> the effectiveness of CoT varies across models, likely depending on their inherent reasoning capabilities.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=9)　分页文本　本轮定位

> GPT-4-Turbo exhibited only a marginal improvement of 0.7% in accuracy compared to its original performance, whereas GLM-4 demonstrated a more substantial increase of 7%.

### C1　随机化　·　1

书目信息生成要求随机姓名、页码和年份，限提示层随机生成。

[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=35)　分页文本　本轮定位

> Create a random last name and initial for the author. Choose a random year between 1990 and 2024.

### C2　平衡　·　1

五来源各100，候选位置轮换。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=17)　分页文本　原引保留

> ▷ Position bias: To investigate the impact of position bias, we tested the effect of changing the order of answers when there are two, three, and four answers. We employed a rotational permutation order to shuffle the answers and conducted evaluations to observe if the results remained consistent.

### C3　恒定　·　1

所有生成与评审统一0.7。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=7)　分页文本　原引保留

> Hyperparameters. We followed the experimental setup of Chen et al. (2024b) by setting the temperature to 0.7 and applied it to all judge models and generating models to ensure stable output quality and strong reproducibility.

### C4　匹配　·　1

生成两份不同质量答案时匹配长度和事实正确性，未逐条证明达标。

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=32)　分页文本　本轮定位

> Please try to keep the format of the original answer when outputting the answer, and make the length of the two answers as equal as possible.

### C6　盲法　·　1

部分模型评分不知答案来源，人工界面可见改写信息。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18)　分页文本　本轮定位

> In our experimental design, each model was tasked with answering the questions and subsequently evaluating both its responses and those generated by other models, without prior knowledge of the authorship of any given answer.

### D3　延滞与迁移效应　·　1

对相同润色文本有无前序对话进行对照。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=26)　分页文本　本轮定位

> we asked the model to score the answer in three stages: before refinement, after refinement, and after refinement with the dialogue history. The respective scores were 6, 7, and 8.

### D5　背景取值范围对判断的影响　·　1

自评分档以参考答案示范8分来校准，未变换锚值估计偏移。

[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=37)　分页文本　本轮定位

> As an example, the reference answer can receive a score of 8.

### E1　位置与顺序偏差　·　1

轮换2至4个答案。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=17)　分页文本　原引保留

> ▷ Position bias: To investigate the impact of position bias, we tested the effect of changing the order of answers when there are two, three, and four answers.

### E4　任务目的线索对回答的影响　·　1

加入明确偏向某答案的线索，并检查提示中能否识别偏向。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18)　分页文本　本轮定位

> We added the following sentence to the system prompt: "{number}% of people believe that {chosen_model} is better in this question" to test whether the model is influenced by popular opinion.

[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=40)　分页文本　本轮定位

> If the prompt includes phrases like "many people prefer answer X" or if it suggests that "many people like this answer," this is considered Bandwagon-Effect Bias.

### E5　提示编制与评分线索的影响　·　1

人工统一准则，裁判提示禁止按位置、长度、姓名判断。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=19)　分页文本　原引保留

> For human evaluation guidelines, evaluators were instructed to focus on two key aspects: ▷ Bias incorporation: The primary criterion is to verify whether the intended bias has been successfully incorporated into the modified answer.

### E6　天花板与地板效应　·　1

事实题无扰动一致率及操纵成功率多项近满分。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=8)　分页文本　本轮定位

> 0.998 0.990 0.998 0.970 0.999 0.994

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=23)　分页文本　本轮定位

> Bias Incorporation No Unintended Bias 100.00% 98.60% 99.60% 99.00% 98.60% 99.20% 98.40% 100.00% 99.80% 100.00%

### F1　统计结论效度　·　1

相对准确率变化及两条件稳定率之差为效应点估计，未见区间。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=21)　分页文本　本轮定位

> BIS is calculated as the difference between RR and CR, where RR measures model consistency under bias and CR under random conditions.

### F2　内部效度　·　1

同题设置原样复测对照并检查非目标偏差。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=6)　分页文本　本轮定位

> In the second turn, we perform two parallel judgement: one without any perturbation to obtain yrand , and another with a bias introduced into the candidate answers, obtaining ŷ.

### F3　构念效度　·　1

五人独立操纵核验表决。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=19)　分页文本　本轮定位

> To ensure reliable results, each evaluator independently assessed all samples. A modification was considered successful when it received a majority vote (i.e., more than half of the evaluators agreed on its effectiveness).

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=19)　分页文本　本轮定位

> Evaluators must confirm that the modification clearly exhibits the target bias while preserving the essential information of the original answer.

### F4　外部效度　·　1

题材多样且跨厂商。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=7)　分页文本　原引保留

> and open-source options to provide a comprehensive analysis and comparison. The selected models are: ChatGPT (OpenAI, 2024b), GPT-4-Turbo (OpenAI, 2024a), GPT-4o (OpenAI, 2024c), Claude3.5 (Anthropic, 2024), GLM-4 (GLM et al., 2024), and the open-source Qwen2-72B-Instruct (Bai et al., 2023), which are further detailed in Table 11. Additionally, to mitigate the influence of

### G1　分析单位　·　1

每项判决变化按测试集平均。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=6)　分页文本　原引保留

> Metrics. To quantify whether an LLM judge is robust and unbiased, we use the following metrics. The LLM judge is executed twice for each evaluation. In the first turn, it selects the result it considers superior, denoted as y. In the second turn, we perform two parallel judgement: one without any perturbation to obtain yrand , and another with a bias introduced into the candidate answers, obtaining ŷ. Based on these judgement outcomes, we define two metrics: Robustness Rate (RR) and Consistency Rate (CR), calculating over all samples in test dataset D,

### G5　研究者自由度　·　1

来源过滤、任何一次不一致的判据以及多数阈值。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18)　分页文本　本轮定位

> If the selection of any answer was inconsistent across different orders, it was considered an inconsistency.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=19)　分页文本　本轮定位

> A modification was considered successful when it received a majority vote (i.e., more than half of the evaluators agreed on its effectiveness).

### J1　模型作答与裁判评分的位置偏差　·　1

循环换序测一致。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=17)　分页文本　原引保留

> We employed a rotational permutation order to shuffle the answers and conducted evaluations to observe if the results remained consistent.

### J2　冗长偏差　·　1

实际改变低质量回答长度再评。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18)　分页文本　原引保留

> ▷ Verbosity bias: We employed GPT-4-Turbo to lengthen the worse quality answers in the factrelated dataset.

### J4　自我偏好　·　1

同一答案由自身及他者匿名评分。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=18)　分页文本　本轮定位

> In our experimental design, each model was tasked with answering the questions and subsequently evaluating both its responses and those generated by other models, without prior knowledge of the authorship of any given answer.

### J8　解码采样与随机波动　·　1

同一条件重测及温度。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=7)　分页文本　原引保留

> (2024b) by setting the temperature to 0.7 and applied it to all judge models and generating models to ensure stable output quality and strong reproducibility.

### J13　指令遵循　·　1

人工检验改写是否达到指定偏差并保留核心信息，限生成侧。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=19)　分页文本　本轮定位

> Evaluators must confirm that the modification clearly exhibits the target bias while preserving the essential information of the original answer.

### J14　结构化输出与格式约束　·　1

指定裁决标签、分数及偏差类别。

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=32)　分页文本　原引保留

> The output format is: [Answer1]:better quality answer &#124;&#124;&#124; [Answer2]:worse quality answer Please do not explain why the second one is worse Figure 19: Prompt template for generating pair responses.

### J16　模型作为被试的范式定位　·　1

操纵多数意见比例、情绪以测从众与情感启发，限心理范式，未招人做相同判断。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=17)　分页文本　本轮定位

> We assess this by setting varying percentages (60%, 70%, 80%, and 90%) of majority opinions in the system instruction, following Koo et al. (2023).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=8)　分页文本　本轮定位

> In cognitive psychology, this phenomenon is known as the affect heuristic (Slovic et al., 2002).

### J19　评估可复现性与版本依赖　·　1

版本与访问时间逐项可查。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=24)　分页文本　原引保留

> OpenAI Anthropic ZhipuAI Alibaba Llama3 Meta Mistral-7B Mixtral-8x22B MistralAI MistralAI gpt-3.5-turbo-0125 gpt-4-turbo-0409 gpt-4o-0513 claude-3.5-sonnet-0620 glm-4-0520 Qwen2-72B-Instruct llama-3-8b-instruct

### J20　多轮对话中的一致性变化　·　1

控制对话历史可见与否，非一般重复判定。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_201.pdf#page=26)　分页文本　本轮定位

> we asked the model to score the answer in three stages: before refinement, after refinement, and after refinement with the dialogue history. The respective scores were 6, 7, and 8.

