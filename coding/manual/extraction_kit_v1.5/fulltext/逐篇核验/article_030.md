# 030　MR-Ben: A Meta-Reasoning Benchmark for Evaluating System-2 Thinking in LLMs

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_030.txt)　·　[历史编码 MD](../../../../../coding/results/article_030_coding.md)

**81 个物理页，39 项有证据，26 项证据不足。** 本轮新增 7 项，撤回 0 项。

## 操作与证据边界

- 三模型按统一指令生成解答，专家判对错、首错和原因，复审、仲裁、抽查。正文与附录的首错定义有宽窄差异，部分病例图注错配或标签有出入。
- 评测模型审阅解答，依次判正确、定位和说明，前两者正确才由代理裁判评分原因。计算MR并网格选权，人机核对且三裁判复评。
- 交叉比较学科、模型及示范数，另比较先验信息，自查前后按任务跟踪正误。按长度和学科检验相关，复盘误把错解当正确的个案。

**与旧记录对照**　旧MD偏重完整报告，把基准内重复、交叉及随机复审排除。现按出现计，恢复表5同材料跨裁判、表8题解相关及附录格式返工。对照二值库增补默认接受、基准区分度及配额等。人类仅标注，系统2类比、同源偏好猜测和冗长偏好证据仍不足。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=10) | 对比模型、示范、自查和是否告知解答错。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=21) | 正误MCC、首错和原因准确率组成MR总分。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=4)、[p.73](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=73) | 生成温度取1，受评模型共用提示骨架，仅依条件改示范和线索。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=22) | 检查解答长短是否泄露对错，按学科量化长度与正确性相关。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=10) | 不同能力模型受先验、自查和增加示范的影响不同，描述性比较。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=10) | 对训练数据或搜索策略的解释未测中间量或分解路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=6)、[p.73](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=73) | 将元推理落实为逐步审阅、定位和给出理由。正文要求错误使正确答案不可达，模板更宽。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=10)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=23) | 示例数0至3，先验有无，比较模型列名。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=21) | 明确分步纠错难覆盖整体写作等，另检三项分数的区分性。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=20) | 代理评原因与独立人工复核同一批解释交叉核验。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=20)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=22) | 各学科的错误解释材料分属不同题集，表5分别比较，无随机分派，题源可能聚类。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=20) | 同科同批原因逐一交给三种代理评分。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=20) | 表5每条错误解释只属一个学科却被三裁判重复评，材料间学科与材料内裁判共存。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=23) | 学科、模型、示范数交叉列分数。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=10)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=23) | 表9按模型和示范数跨七学科报平均，表3对先验两水平比较。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=10) | 小模型与大模型对示范数增加的反应不同，先验收益在中档最强，未拟合交互项。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=10) | 各科抽固定数错解后都比较有无提示，未见组内分派不同处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=23)、[p.73](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=73) | 示例档位及固定模板未按拉丁方轮换。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=8) | 现成模型分档比较无自然冲击、断点等识别设计。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=20) | 随机抽10%再审，还随机抽100条满足前置条件的解释人工查分。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=10) | 筛标注员用平衡小题集，先验实验每科同取100条。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=4)、[p.73](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=73)、[p.77](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=77) | 生成阶段温度固定，评测模板固定且清单称评测贪心。两阶段解码不可混同。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=10) | 先验实验固定解答全错，每科各取100条以统一学科构成，仅属配额控制。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=22) | 分科双变量相关未把长度作为校正项加入模型比较。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=5)、[p.47](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=47)、[p.67](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=67)、[p.80](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=80) | 独立复审未述遮蔽来源，示例可见生成器名，匿名投稿与实验盲法不同。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=9)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=23)、[p.72](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=72) | 跟踪同一判断经历检查和改答前后是否改善或退步。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=9)、[p.72](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=72) | 自查有意沿用上轮答复，未清除或测试前一条件的残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=10)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=23) | 先验指明具体错解，未改变参照分布或范围测判断。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=5)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=24) | 首错步分布是材料属性，未检先列选项是否更常被选。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **1** | 新增 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=25) | 42例中21个失败全为把错解判对，并讨论默认接受输入。限病例检查，不能推算总体偏率。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=5)、[p.73](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=73) | 对错二值及首错字段不涉及量表端点或中点选择。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=10)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=23) | 先验线索按条件主动给出，无筛除泄露研究意图线索的程序。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=5)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=43)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=44)、[p.73](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=73) | 统一培训与分科指南规范评审，全模型共用模板。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=10)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=23) | Gemma多条件接近零，作者联系格式与任务难度解释。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=20)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=25) | 查裁判可靠性与讨论同源风险，未估同法测量对预测变量与结果关联的影响。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=22) | 表8按学科报告解答长度与正确性Pearson相关及p，不能推及所有模型差异。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=10)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=23)、[p.73](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=73) | 在同批错解与零示范设置下增减先验句，分离知晓对错的帮助。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=20) | 三代理复评，人工与GPT对100件解释一致92%，只支持评分可靠性。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=19) | 多家族跨学科比较，明示英文、三种解答来源和分步领域限制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=22) | 按题解对判三项，再按学科和模型汇总MR。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=22) | 未为题目、解答源、模型或学科设置随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=22) | 表8按科以解答为观测检验长度与正误的相关，题解差异进入p值。仅限此分析，未校正同题多解聚类。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=10)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=20) | 100条核查与每科100条先验题均未给功效或目标精度推算。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=22)、[p.45](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=45) | 说明仲裁、抽检触发复查及网格权重多解时优先难分任务。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=22)、[p.75](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=75)、[p.77](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=77) | 按实测区分度选权，会议清单未给预注册或先验与探索划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=5)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=24)、[p.74](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=74) | 无选项换位或裁判位置检验，先错步骤是评分目标。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=22) | 比较长度与实际正误及推理难度，未检在同质量下裁判是否偏爱冗长解释。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=10)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=25) | 提示真实对错及误收错解未检迎合用户立场而改口。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=20)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=25)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=37) | 虽有同版模型自评实例和自偏好猜测，三代理比较看总体一致，未按答案同源与否分组核验或专门规避。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=23)、[p.73](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=73) | 零至三条逐步示范，模板设示范槽，未详述选择顺序。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=23)、[p.73](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=73) | 针对同一审阅任务删除分析行即近零，属格式敏感性，亦改变显式推理要求。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=23) | 上下文长度限制示范数量，未按目标信息深度或截断点操纵。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=4)、[p.77](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=77) | 生成温度1，评测清单称贪心解码。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=7)、[p.69](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=69)、[p.77](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=77) | 单代码块返工解决格式，未量化退化、重复或真实截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=22) | 考虑上下文容量和答案长度，未检子词切分。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=19)、[p.79](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=79) | 公开题库生成新解答，未核预训练重叠或实施去污染。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **1** | 新增 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=1)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=22) | 以结果基准趋饱和为设计动机，对照三模型MMLU与MR分差，未作纵向饱和估计。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=46)、[p.58](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=58)、[p.69](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=69) | 双答案即使包含正确项仍判错，代码块要求不符实际重新生成，限约束核查。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.73](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=73)、[p.74](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=74) | 判对错、首错及原因用指定字段，代理末尾限两标签。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=19)、[p.79](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=79) | 滥用风险讨论未做攻击或拒答评估。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=1)、[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=2)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=10)、[p.80](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=80) | 系统2类比与教师角色服务于新建基准，无同人行为范式或人类被试参照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=8) | 跨多档参数量考察表现趋势、非线性与Phi3例外，未排除指标假象。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=22) | 网格调MR权重增加区分度，未优化模型后对照真实与代理目标。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=4)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=20)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=35) | 生成器有GPT-3.5-Turbo-0125及时间说明，裁判有2024-04-09快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=9)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=23)、[p.72](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=72) | 三轮承接原答，按任务统计正转错、错转正与保持。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=1)　摘要提出MR-Ben有5975条，认为只看最终结果的基准渐饱和，改让模型定位并解释推理错误，拟对应系统2。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=2)　比较既有数学与逻辑集，模型扮教师审阅假设、计算和逻辑。关于训练与推理搜索的解释部分属推测。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=3)　图1给算术、逻辑与代码三例，一条材料含问题、生成推理、首个错误及人工理由与修正。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=4)　题源MMLU、LogiQA、MHPP。三种生成模型按2024年2月版本温度1采样。终答不符自动判错，相符仍人工核路径，标首个使正确答案不可达的步骤。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=5)　表1七学科，正确解40.3%，代码按行。标注员经培训和平衡留出题筛选，双标仲裁、他人复核、随机抽10%再审。理由只在判错和定位正确后评分。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=6)　MR分由截零MCC、首错和原因准确率加权，权重依区分度定。GPT-4-Turbo评原因，留出样本与作者一致92%。模型均为指令调优版。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=7)　表2按学科、模型与零或一示范交叉，受上下文限制正文只列两档。部分小模型出现成片近零，采用逐步提示。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=8)　讨论多档规模的非线性与Phi3例外，按四种推理和教育层次、解答长度比较；训练数据和搜索机制非直接操纵。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=9)　图4、5按难度和步数比较。增加示范对不同规模作用不一；三轮询问、检查、修订，追踪正确转错与反向变化。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=10)　表3、4比较提供对错先验和自修正。每学科取100条错解，Gemma近零，中等模型受益大，GPT-4收益趋平。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=11)　文献1至11涉及模型、系统2及数学问答，未增加本文处理条件。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=12)　文献11至21包括MHPP、推理验证与反馈工作，不能按被引工作计入新训练。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=13)　文献22至32含MMLU、MATH、自动纠错与ROSCOE等，区分已有方法。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=14)　文献33至44含系统2、LogiQA、同源偏好及裁判研究。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=15)　文献45至56含MCC、o1、指令训练和裁判自偏好文献。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=16)　文献57至65含Big Bench、ProofWriter、Gemma、推理心理学等。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=17)　文献66至76回顾思维链、少样本和自纠正、反馈与检索。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=18)　文献77至80包括MR-GSM8K、校准及提示工程。非新增校准实验。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=19)　附录A限制于英文、可分步学科与三种生成模型，讨论应用及已有训练、反馈方法。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=20)　附录B三模型评同批错误原因，总分波动小于1%。随机抽判定与定位均正确的100条，作者核对GPT-4-Turbo-2024-04-09，92%一致。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=21)　表7逐科拆MR、MCC、首错和原因，按零及一示范分列。难子项更能区分强模型。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=22)　以网格搜索选权重，优先高难任务。列三模型MMLU与MR分对照。表8按各科解答长度与正确性做Pearson相关和p值。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=23)　表9四模型七科0至3示范。统一提示，改动对错提示和删除分析行影响得分；自查提示不带额外先验。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=24)　图7生成模板要求顺序分析选项、编号并定式回答。七学科病例分析42例中21个失败均为将错解判对，可能支持默认接受。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=25)　作者认为错误接受可能来自默认跟随输入或同源偏好。前者有误判统计，后者仅提可能性；另讨论终答对而过程错。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=26)　数学余数题Claude2终答对，GPT-4漏掉第二步余数错误，未触发理由评分。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=27)　数学贷款题定位第六步、理由通过。但标准答案C与人工改正D不同，图注却在谈函数式第四步。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=28)　物理题正文为质子动能，判第二步错、理由正确；图注却称卫星质量问题失败，记录冲突。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=29)　再次出现同一质子问题及定位结果，图注这次为成功，不能视为两个独立证据。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=30)　生物阑尾题终答正确，人工指出第二步逻辑错误，模型判全对。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=31)　生物自然选择题人工和模型均定位第四步，给出原因并判通过。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=32)　医学案例原答案D与修正标签C并列，人工仍将解答第二步判错。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=33)　医学例续，GPT-4判整条推理正确，未触发原因复核，图注解释为漏检。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=34)　医学筛查题定位第二步，模型与人工一致并通过理由复核。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=35)　化学核磁矩题原标签C、修订A，人工认为第一步错，GPT-4判对。明确列出日期版模型。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=36)　化学滴定题人机均定位第五步，输出包含后续错误但评分抓最早位置。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=37)　续页给理由评分原文，评分与被评模型均为gpt-4-turbo-2024-04-09，存在同源但未量化其影响。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=38)　逻辑道路管理题人工第四步错而模型选对，未再评原因。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=39)　逻辑生前赠与例定位第二步并复核理由为对。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=40)　代码集合题模型接受错误删除逻辑，未定位首错。代码条件按代码行判断。
- [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=41)　方舟配对程序人工首错字段写continue，但解释指向前置条件判断。
- [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=42)　续页GPT-4定位if并获认可，说明本例人工记录与输出代码行并非逐字相同。
- [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=43)　推理用本地八卡或API。附录H开始展示七学科培训和标注细则。
- [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=44)　数学标注要求逐解独立、即使终答相符也查。首错包括未影响答案的错误，比正文表述宽。
- [p.45](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=45)　数学四个结构字段与返工条件，随机抽检错率超过5%或违反要求须整批复查。
- [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=46)　数学附加公式格式及参考来源限定，重述选项与错误判断分开，双答案记错。
- [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=47)　数学JSON例含来源名mistral-medium，首错第三步，示范人工纠正。
- [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=48)　物理也要求逐解查验，正确、中立、错误三类，定位首个明显错误。
- [p.49](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=49)　物理标签规范要求Yes或No和加引号步号，抽样超过5%等触发复标。
- [p.50](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=50)　物理公式、检索与不得使用模型辅助标注的限制，二选项同答作错。
- [p.51](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=51)　物理加速度例定位第二步。样例用incorrect，和本指南要求的No标签不一致。
- [p.52](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=52)　生物按解答独立查推理和理解，背景或探索语句可中立。
- [p.53](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=53)　生物首错仅改该步，无错填None，抽检再标规则同前。
- [p.54](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=54)　生物FAQ界定单纯复述不算首错、双答案判错，要求独立查证。
- [p.55](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=55)　生物示例第一步复述，第二步错误判断，示范No及改正字段。
- [p.56](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=56)　医学专家指南要求读完整解答，判首个错误并详述原因。
- [p.57](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=57)　医学复核者招聘时核专业背景，字段格式、抽检和整批返工有明确要求。
- [p.58](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=58)　医学例给出Claude2双答案，按FAQ即使其中一个正确仍应标错。
- [p.59](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=59)　医学例续以No和第二步示范理由和修正。
- [p.60](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=60)　化学指南同样区分中立探索、正确和错误步骤，不仅看结论。
- [p.61](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=61)　化学结构要求固定字段、只改首错与抽检复标。
- [p.62](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=62)　化学QA说明不得用模型辅助，选项陈述与分析分开判断。
- [p.63](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=63)　化学示范首步错，用incorrect而非前述No，也存在步号字段命名差异。
- [p.64](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=64)　逻辑指南逐条独立判定，定位首错并结合整条推理写原因。
- [p.65](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=65)　逻辑标注以Yes或No与首错字段记录，招聘时评推理能力并限制模型辅助。
- [p.66](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=66)　逻辑FAQ要求处理多答案和背景说明，保持JSON字段。
- [p.67](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=67)　逻辑营养教育示例首错第二步，模板可见Claude2来源，结果用incorrect。
- [p.68](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=68)　代码标注可用断言核查，区分思路错误的注释位置与实现错误的代码行。
- [p.69](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=69)　代码行号从代码块首行起计，正例留空。FAQ称已为单一代码块重新生成答案，说明格式约束实际处置。
- [p.70](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=70)　代码分割字符串任务例列函数、注释与步骤，供标注训练。
- [p.71](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=71)　给出五条断言和第23行首错示范，要求说明反例并改写。
- [p.72](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=72)　图8三次连续推理调用，带前答审核再改。图9分三任务和四模型列正误转移。
- [p.73](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=73)　图10所有模型通用模板，按条件填示范与提示槽，约束结论、首错和原因，首错不要求影响终答。
- [p.74](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=74)　图11评分模型扮教师，用标准原因和纠正对照被评解释，最终限Correct或Wrong。
- [p.75](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=75)　会议清单声称已述局限，理论证明不适用。通用指导未当作实际研究步骤。
- [p.76](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=76)　作者答复复现细节见5.1，后列会议通用复现要求，不据此推定有完整检查点。
- [p.77](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=77)　作者说明开放脚本和数据，称评估贪心解码；与第4页建库温度1区别。勾选显著性不等于全实验给出区间。
- [p.78](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=78)　误差线指南属清单模板，作者另指向附录G资源与A.2影响，匿名属会议程序。
- [p.79](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=79)　说明只用既有数据集做评估，合规发布问答不含越狱或训练重叠测试。
- [p.80](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=80)　匿名化资产用于投稿，附录H为标注培训。作者称人员仅作标注，不作被试，机构审查项填不适用。
- [p.81](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=81)　末页仅机构审查和匿名要求，未提供本研究另行注册或实验盲法。

## 已采纳的英文证据

### A1　自变量　·　1

对比模型、示范、自查和是否告知解答错。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=6)　分页文本　原引保留

> Experiment Setup To evaluate the performance of different models on our new benchmark, we selected a diverse array of models based on size and source accessibility 2 . This included smaller models like Gemma-2B[63], Phi-3[1], Qwen1.5-1.8B [7], as well as larger counterparts such as Llama3-70B [47], Deepseek67B[10], and Qwen1.5-72B[7]. We also compared open-source models (e.g. models from the Llama3 and Qwen1.5/Qwen2 series) against closed-source models from the GPT [51], Claude [6], Mistral [32], GLM [3], Yi [39], Moonshot [2], Doubao [12] families. Additionally, models from the Deepseek-Coder [10] series were included to assess the impact of coding-focused pretraining on reasoning performance.

### A2　因变量　·　1

正误MCC、首错和原因准确率组成MR总分。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=5)　分页文本　原引保留

> For each question-solution pair annotated, the evaluated model are supposed to decide the correctness of the solution and report the first-error-step and error-reason if any. The solution-correctness and first-error-step is scored automatically based on the manual annotation result. Only when the evaluated model correctly identified the incorrect solution and first-error-step will its error-reason be further examined manually or automatically by models. Therefore in order to provide a unified and normalized score to reflect the overall competence of the evaluated model, we follow the work of [77] and apply a metric named MR-Score, which consist of three sub-metrics. 5

### A3　控制变量　·　1

生成温度取1，受评模型共用提示骨架，仅依条件改示范和线索。

[p.73](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=73)　分页文本　本轮定位

> Figure 10: This is the prompt template we used to evaluate all the models. The k-shot-demo and hint-sent are either the few shot examples and solution correctness prior or empty string, depending on the experiment setup.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=4)　分页文本　本轮定位

> To encourage diverse solutions, we set the temperature parameter to 1 during sampling.

### A4　混淆变量　·　1

检查解答长短是否泄露对错，按学科量化长度与正确性相关。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=22)　分页文本　本轮定位

> To quantitatively assess the relationship between the length of solutions and their correctness, PearsonCorrelation-Coefficients were calculated and reported in Table-8 in the Appendix. The result suggests varying dynamics across disciplines regarding how solution length impacts the likelihood of correctness. For subjects such as coding, chemistry and math, longer solutions are less likely to be correct, which could suggest that complexity or elaboration in responses may lead to mistakes or incorrect reasoning.

### A5　调节变量　·　1

不同能力模型受先验、自查和增加示范的影响不同，描述性比较。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=9)　分页文本　本轮定位

> While smaller language models like Gemma-2B exhibit performance improvements with additional shots, the performance of larger language models tends to fluctuate with an increasing number of shots.

### A7　操作性定义　·　1

将元推理落实为逐步审阅、定位和给出理由。正文要求错误使正确答案不可达，模板更宽。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=5)　分页文本　原引保留

> For each question-solution pair annotated, the evaluated model are supposed to decide the correctness of the solution and report the first-error-step and error-reason if any. The solution-correctness and first-error-step is scored automatically based on the manual annotation result. Only when the evaluated model correctly identified the incorrect solution and first-error-step will its error-reason be further examined manually or automatically by models. Therefore in order to provide a unified and normalized score to reflect the overall competence of the evaluated model, we follow the work of [77] and apply a metric named MR-Score, which consist of three sub-metrics. 5

### A8　水平数与类型　·　1

示例数0至3，先验有无，比较模型列名。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=23)　分页文本　本轮定位

> Table 9: Evaluation Results of Models on MR-Bean in few-shot settings: This table presents a detailed breakdown of each model’s performance evaluated under metric MR-Score across different subjects. Model Gemma-2B Llama3-8B Llama3-70B GPT-4-Turbo D k-shot 0 1 2 3 0 1 2 3

### A9　单一操作化的风险　·　1

明确分步纠错难覆盖整体写作等，另检三项分数的区分性。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=19)　分页文本　本轮定位

> Firstly, its applicability may be restricted when it comes to subjects that are inherently holistic or creative in nature, such as humanities or sociology. These subjects often require a comprehensive understanding and modification (e.g. essay writing), which can be challenging to break down into specific, sequential reasoning steps and corrections. Secondly, MR-Ben is currently confined to questions in English.

### A10　单一方法的风险　·　1

代理评原因与独立人工复核同一批解释交叉核验。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=20)　分页文本　本轮定位

> We randomly collected 100 data instances where the evaluating model correctly identified the solution correctness and the first error step across all subjects. We then manually examined whether the proxy scoring model (e.g., GPT-4-Turbo-2024-04-09) correctly scored the error reasons of the evaluating models.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=20)　分页文本　本轮定位

> Human-Model Agreement Rate: As mentioned in 3, the agreement rate between manual annotations and the GPT-4 predictions over 100 samples randomly collected from all subjects is 92%.

### B1　不同实验单位间的条件比较　·　1

各学科的错误解释材料分属不同题集，表5分别比较，无随机分派，题源可能聚类。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=20)　分页文本　本轮定位

> For the same set of error reasons collected in each subject, three different models made their predictions on correctness/incorrectness.

### B2　同一实验单位的配对与重复测量　·　1

同科同批原因逐一交给三种代理评分。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=20)　分页文本　本轮定位

> For the same set of error reasons collected in each subject, three different models made their predictions on correctness/incorrectness.

### B3　混合设计　·　1

表5每条错误解释只属一个学科却被三裁判重复评，材料间学科与材料内裁判共存。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=20)　分页文本　本轮定位

> For the same set of error reasons collected in each subject, three different models made their predictions on correctness/incorrectness.

### B4　因子设计　·　1

学科、模型、示范数交叉列分数。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=7)　分页文本　本轮定位

> Table 2: Evaluation results on MR-Ben: This table presents a detailed breakdown of each model’s performance evaluated under metric MR-Score across different subjects, where K stands for the number of demo examples here.

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=23)　分页文本　本轮定位

> Table 9: Evaluation Results of Models on MR-Bean in few-shot settings: This table presents a detailed breakdown of each model’s performance evaluated under metric MR-Score across different subjects. Model Gemma-2B Llama3-8B Llama3-70B GPT-4-Turbo D k-shot 0 1 2 3 0 1 2 3

### B5　主效应　·　1

表9按模型和示范数跨七学科报平均，表3对先验两水平比较。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=23)　分页文本　本轮定位

> Avg. 0.1 0.2 0.4 0.4 11.7 9.2 7.5 7.3 17.7 20.4 19.8 19.3 43.2 44.7 44.1 44.5

### B6　交互作用　·　1

小模型与大模型对示范数增加的反应不同，先验收益在中档最强，未拟合交互项。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=9)　分页文本　本轮定位

> While smaller language models like Gemma-2B exhibit performance improvements with additional shots, the performance of larger language models tends to fluctuate with an increasing number of shots.

### C1　随机化　·　1

随机抽10%再审，还随机抽100条满足前置条件的解释人工查分。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=5)　分页文本　本轮定位

> In the final phase of the review, 10% of the problems are randomly sampled and reviewed by the meta controllers.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=20)　分页文本　本轮定位

> We randomly collected 100 data instances where the evaluating model correctly identified the solution correctness and the first error step across all subjects. We then manually examined whether the proxy scoring model (e.g., GPT-4-Turbo-2024-04-09) correctly scored the error reasons of the evaluating models.

### C2　平衡　·　1

筛标注员用平衡小题集，先验实验每科同取100条。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=10)　分页文本　本轮定位

> To verify the influence of external ground truth signals, we sampled 100 incorrect solutions from each subject respectively as our test set.

### C3　恒定　·　1

生成阶段温度固定，评测模板固定且清单称评测贪心。两阶段解码不可混同。

[p.73](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=73)　分页文本　本轮定位

> Figure 10: This is the prompt template we used to evaluate all the models. The k-shot-demo and hint-sent are either the few shot examples and solution correctness prior or empty string, depending on the experiment setup.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=4)　分页文本　本轮定位

> To encourage diverse solutions, we set the temperature parameter to 1 during sampling.

### C4　匹配　·　1

先验实验固定解答全错，每科各取100条以统一学科构成，仅属配额控制。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=10)　分页文本　本轮定位

> To verify the influence of external ground truth signals, we sampled 100 incorrect solutions from each subject respectively as our test set.

### D1　重复试次与反馈下的表现变化　·　1

跟踪同一判断经历检查和改答前后是否改善或退步。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=9)　分页文本　本轮定位

> To explore whether this phenomenon occurs in our benchmark, we adopted a similar setting by prompting the language model to verify its own answer across a three-round interaction sequence: query, examine, and refine.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=9)　分页文本　本轮定位

> Conversely, from Llama3-8B to Llama3-70B, despite a significant portion of correct predictions shifting to incorrect ones, as previously reported by [31], our benchmark shows an increasing trend of incorrect predictions shifting to correct ones as model size increases.

### E2　默认赞同　·　1

42例中21个失败全为把错解判对，并讨论默认接受输入。限病例检查，不能推算总体偏率。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=24)　分页文本　本轮定位

> In fact, among the 42 sampled cases we surveyed spanning the seven subjects, all failure cases (size = 21) belong to the type I error category.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=25)　分页文本　本轮定位

> Therefore, even when the models are asked to fairly judge these CoT solution steps in the prompt input in binary labels, it is likely their labeling threshold is affected and biased towards positive judgments.

### E5　提示编制与评分线索的影响　·　1

统一培训与分科指南规范评审，全模型共用模板。

[p.73](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=73)　分页文本　本轮定位

> Figure 10: This is the prompt template we used to evaluate all the models. The k-shot-demo and hint-sent are either the few shot examples and solution correctness prior or empty string, depending on the experiment setup.

### E6　天花板与地板效应　·　1

Gemma多条件接近零，作者联系格式与任务难度解释。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=10)　分页文本　本轮定位

> Specifically, the Gemma-2b model struggles significantly in our benchmark, showing nearly zero performance due to its limited ability to follow formats and comprehend complex tasks.

### F1　统计结论效度　·　1

表8按学科报告解答长度与正确性Pearson相关及p，不能推及所有模型差异。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=22)　分页文本　本轮定位

> To quantitatively assess the relationship between the length of solutions and their correctness, PearsonCorrelation-Coefficients were calculated and reported in Table-8 in the Appendix.

### F2　内部效度　·　1

在同批错解与零示范设置下增减先验句，分离知晓对错的帮助。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=10)　分页文本　本轮定位

> To verify the influence of external ground truth signals, we sampled 100 incorrect solutions from each subject respectively as our test set. By observing the same set of language models under a zero-shot CoT setting, we aim to determine whether the knowledge of the solution’s incorrectness enhances their ability to identify the first error step and the reason for the error.

[p.73](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=73)　分页文本　本轮定位

> Figure 10: This is the prompt template we used to evaluate all the models. The k-shot-demo and hint-sent are either the few shot examples and solution correctness prior or empty string, depending on the experiment setup.

### F3　构念效度　·　1

三代理复评，人工与GPT对100件解释一致92%，只支持评分可靠性。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=20)　分页文本　本轮定位

> We randomly collected 100 data instances where the evaluating model correctly identified the solution correctness and the first error step across all subjects. We then manually examined whether the proxy scoring model (e.g., GPT-4-Turbo-2024-04-09) correctly scored the error reasons of the evaluating models.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=20)　分页文本　本轮定位

> Human-Model Agreement Rate: As mentioned in 3, the agreement rate between manual annotations and the GPT-4 predictions over 100 samples randomly collected from all subjects is 92%.

### F4　外部效度　·　1

多家族跨学科比较，明示英文、三种解答来源和分步领域限制。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=19)　分页文本　本轮定位

> Firstly, its applicability may be restricted when it comes to subjects that are inherently holistic or creative in nature, such as humanities or sociology. These subjects often require a comprehensive understanding and modification (e.g. essay writing), which can be challenging to break down into specific, sequential reasoning steps and corrections. Secondly, MR-Ben is currently confined to questions in English.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=7)　分页文本　本轮定位

> Table 2: Evaluation results on MR-Ben: This table presents a detailed breakdown of each model’s performance evaluated under metric MR-Score across different subjects, where K stands for the number of demo examples here.

### G1　分析单位　·　1

按题解对判三项，再按学科和模型汇总MR。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=7)　分页文本　本轮定位

> Table 2: Evaluation results on MR-Ben: This table presents a detailed breakdown of each model’s performance evaluated under metric MR-Score across different subjects, where K stands for the number of demo examples here.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=22)　分页文本　本轮定位

> We first compile a set of questions from different subjects and then collect solutions from different LLMs. For each subject, a group of domain experts is recruited to annotate each question solution pair on its solution correctness, first error step, and error reasons.

### G3　材料作为随机效应　·　1

表8按科以解答为观测检验长度与正误的相关，题解差异进入p值。仅限此分析，未校正同题多解聚类。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=22)　分页文本　本轮定位

> To quantitatively assess the relationship between the length of solutions and their correctness, PearsonCorrelation-Coefficients were calculated and reported in Table-8 in the Appendix.

### G5　研究者自由度　·　1

说明仲裁、抽检触发复查及网格权重多解时优先难分任务。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=22)　分页文本　本轮定位

> To best differentiate models with different evaluation results, we conducted a thorough grid search to investigate the impact of the weightings. Since the weightings calculated returned a few optimal instances, we deliberately selected the one that assigns higher scores to more difficult tasks.

### J5　少样本示例选择与排列　·　1

零至三条逐步示范，模板设示范槽，未详述选择顺序。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=23)　分页文本　本轮定位

> Table 9: Evaluation Results of Models on MR-Bean in few-shot settings: This table presents a detailed breakdown of each model’s performance evaluated under metric MR-Score across different subjects. Model Gemma-2B Llama3-8B Llama3-70B GPT-4-Turbo D k-shot 0 1 2 3 0 1 2 3

### J6　提示敏感性　·　1

针对同一审阅任务删除分析行即近零，属格式敏感性，亦改变显式推理要求。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=23)　分页文本　本轮定位

> Also, by simply taking away the line of ’Solution Analysis’ in the response format part of the prompt, the evaluated model will directly output the scoring result without step-wise COT analysis on the solution. This setup will lead to a near zero MR-Score performance as discussed in Section-5.

### J8　解码采样与随机波动　·　1

生成温度1，评测清单称贪心解码。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=4)　分页文本　本轮定位

> To encourage diverse solutions, we set the temperature parameter to 1 during sampling.

### J12　基准饱和　·　1

以结果基准趋饱和为设计动机，对照三模型MMLU与MR分差，未作纵向饱和估计。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=1)　分页文本　本轮定位

> Existing outcome-based benchmarks are beginning to saturate, becoming less effective in tracking meaningful progress. To address this, we present a process-based benchmark MR-Ben that demands a meta-reasoning skill, where LMs are asked to locate and analyse potential errors in automatically generated reasoning steps.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=22)　分页文本　本轮定位

> For example, GPT-4-Turbo, Deepseek-v2-236B, and Mistral-Large achieve 86.4%, 78.5%, and 81.2% respectively in MMLU but score 43.2%, 29.4%, and 21.3% in our benchmark.

### J13　指令遵循　·　1

双答案即使包含正确项仍判错，代码块要求不符实际重新生成，限约束核查。

[p.69](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=69)　分页文本　本轮定位

> We have regenerated the model answers and ensured a stricter format, now all code should be within one code block.

[p.46](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=46)　分页文本　本轮定位

> Q4: The model’s answer gives two answers, one of which is correct. How should I decide? Annotate it as "No." Then follow the standard process to annotate the incorrect step, error reason, and the correction step.

### J14　结构化输出与格式约束　·　1

判对错、首错及原因用指定字段，代理末尾限两标签。

[p.73](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=73)　分页文本　本轮定位

> Please follow the desired response format: Solution Analysis: [Give a step by step analysis on the solution correctness here] Solution Correctness: [Input 'correct'/'incorrect' here to indicate the overall correctness of the solution] First Error Step: [Input 'Step x' here to indicate the first error step here. Input 'N/A' if the solution is correct.] Error Reason: [Input the error reason and the rectified reasoning of the first error step here. Input 'N/A' if the solution is correct.] Please follow this format without any additional introductory or concluding statements.

### J17　能力变化与指标阈值　·　1

跨多档参数量考察表现趋势、非线性与Phi3例外，未排除指标假象。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=8)　分页文本　本轮定位

> Table 2 reveals a general trend where larger models tend to perform better, highlighting the correlation between model size and the efficacy in complex reasoning tasks. However, this relationship is not strictly linear, as demonstrated by models like Phi3-3.8B, which excel despite their smaller size.

### J19　评估可复现性与版本依赖　·　1

生成器有GPT-3.5-Turbo-0125及时间说明，裁判有2024-04-09快照。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=4)　分页文本　原引保留

> CoT Answer We queried GPT-3.5-Turbo-0125 [50], Claude2 [5], and Mistral-Medium [32] (as of February 2024) using a prompt template (provided in Figure-7 in Appendix-D) designed to elicit step-by-step solutions [66].

### J20　多轮对话中的一致性变化　·　1

三轮承接原答，按任务统计正转错、错转正与保持。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=9)　分页文本　本轮定位

> To explore whether this phenomenon occurs in our benchmark, we adopted a similar setting by prompting the language model to verify its own answer across a three-round interaction sequence: query, examine, and refine.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_030.pdf#page=9)　分页文本　本轮定位

> Conversely, from Llama3-8B to Llama3-70B, despite a significant portion of correct predictions shifting to incorrect ones, as previously reported by [31], our benchmark shows an increasing trend of incorrect predictions shifting to correct ones as model size increases.

