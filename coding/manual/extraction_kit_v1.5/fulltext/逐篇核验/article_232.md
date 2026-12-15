# 232　Can Large Language Models Infer Causation from Correlation?

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_232.txt)　·　[历史编码 MD](../../../../../coding/results/article_232_coding.md)

**17 个物理页，34 项有证据，31 项证据不足。** 本轮新增 9 项，撤回 0 项。

## 操作与证据边界

- 图2图形共同结果为B，文字写C且称A与B独立，却标A直接致B有效，不能按图例文字抽金标。表3四节点720仍入训练，与正文低于1K只进开发和测试不一致。
- 去重改变了版本，未声明重训，公式未单独保证测试与训练两两无交集。增强提示同时改角色、示例与推理，不能归因单项。

**与旧记录对照**　旧表易把题干的中介和混淆当研究设计。补计附录的泄漏检查、类别偏差边界、指标过拟合排查。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8) | 模型与表述扰动。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=7) | F1为主。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9) | 保持训练集和已保存的模型权重，仅在测试集上施加扰动。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=16) | 模板词与标签捷径。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9) | 扰动降幅依关系。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=15) | 中介是题中关系，未检实验机制路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=7) | 等价类全成立。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=14) | 学习率网格。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8) | 六类及改写。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=7) | 同一混淆矩阵四读数。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8) | 在各扰动中按微调解码器和BERT类分组对比。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9) | 固定实例重复扰动。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9) | 模型间及实例内。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8) | 模型与扰动交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=17) | 分模型跨关系统计All。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9) | 扰动效应依关系变。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=6) | 按节点划分数据集，非实验条件分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8) | 无拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=6) | 无自然冲击。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=15) | 部分按规模抽及重复二选一。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=17) | 示范正负等量，题库不均衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9) | 保存模型不变。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=16) | 同题仅换变量名及去重。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9) | 按目标关系拆分非额外调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=14) | 无盲评。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=14) | 训练轮数非答题变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=16) | 跨集重复非序列残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=14) | 无数值锚。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8) | 翻转字母命名非选项位置。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=17) | 提及全负，未专测赞同倾向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=14) | 无量尺中点。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=16) | 排查词组泄露标签。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=14) | 固定自回归问法。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=7) | 多模型低于机会。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=7) | 图金标非自评。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=16) | 词组与标签关联用点互信息，非显著检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9) | 隔离测试扰动。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9) | 检验能否测得稳健推断。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=14) | 跨模型及分布外。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=7) | 每题标注、按模型计。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8) | 无随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=6) | 抽样非材料推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=6) | 计算预算。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=16) | 验证调参与去重。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=17) | 称探索未划出预注册主检验。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=14) | 是非未换位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=14) | 无篇幅偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=14) | 未测迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=14) | 生成故事非裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=17) | 正负各一。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8) | 改写。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=6) | 长度统计无埋深。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=7) | 温度零。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=14) | 未测退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=6) | 词数统计未查切分。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=16) | 检出跨集重复并清理开发集，未证明预训练无泄漏。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8) | 高分后查泛化，未诊断前沿饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=14) | 限格式未另检遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=14) | 是非槽位。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9) | 扰动非越狱。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=14) | 故事无人类参照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8) | 尺寸列表未查突变。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9) | 微调高分用分布外对照排查过拟合，未做奖励攻击。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=6) | 具体版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=17) | 单轮思维链。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=1)　Corr2Cause剥离常识。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=2)　图1动机，现成及微调两个问题。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=3)　因果图、碰撞点、中介、等价类与PC算法。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=4)　核图2左图与文字变量名未同步，按等价类共性标注。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=5)　6325图2376类，六种关系和闭合系统。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=6)　表3去重207972；四节点720仍有576训练例。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=7)　17模型、三基线、F1主指标，API温度0。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8)　按关系和两种扰动细分。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9)　固定训练和模型，下降集中祖先后代，警示指标优化。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=10)　仅2至6节点，无隐藏混淆。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=11)　参考含图模型与推断。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=12)　参考含图同构与因果教材。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=13)　参考含因果发现。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=14)　验证集调参，限定是非，故事示例。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=15)　两组102，改写与重复类型。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=16)　跨集去重策略和词组标签点互信息。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=17)　分类型全负预测，组合提示使F1升准确率降。

## 已采纳的英文证据

### A1　自变量　·　1

模型与表述扰动。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=6)　分页文本　原引保留

> To test existing LLMs, we first include six commonly used BERT-based NLI models in the transformers library (Wolf et al., 2020): BERT (Devlin et al., 2019), RoBERTa (Liu et al.,

### A2　因变量　·　1

F1为主。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=7)　分页文本　原引保留

> We report F1 (main metric), precision, recall and accuracy. For the main metric, F1 score, we use the bold font to highlight the overall best performance, and underline to highlight the best performance within each category of models.

### A3　控制变量　·　1

保持训练集和已保存的模型权重，仅在测试集上施加扰动。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9)　分页文本　原引保留

> Specifically, we adopt the common setup of text adversarial attack (Morris et al., 2020; Jin et al., 2020) to preserve the training set and keep the same saved models, but run the inference on the perturbed test set. In this way, we separate the possibilities of the models only overfitting on the training data vs. mastering the reasoning skills.

### A4　混淆变量　·　1

模板词与标签捷径。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8)　分页文本　原引保留

> 4.5 ROBUSTNESS A NALYSIS Looking at the very high performance of the finetuned models, we raise the next question: Did the models really robustly learn the causal inference skills? Two Robustness Tests We design two simple robustness tests: (1) paraphrasing, and (2) variable refactorization. For (1) paraphrasing, we simply paraphrase the hypothesis by changing the text template for each causal relation to some semantically-equivalent alternatives in Appendix C. For (2) variable refactorization, we reverse the alphabet of the variable names, namely flipping A, B, C, to Z, Y, X and so on. The inspiration behind the two robustness tests comes from the spurious correlation analysis described in Appendix E. 8

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9)　分页文本　原引保留

> 2020) to preserve the training set and keep the same saved models, but run the inference on the perturbed test set. In this way, we separate the possibilities of the models only overfitting on the training data vs. mastering the reasoning skills. Results after Perturbation We can see from Table 5b that all the models drop drastically, by up to 39.29 on the paraphrased test set, and up to 62.30 after variable refactorization. The best-performing model, RoBERTa-Large MNLI, is especially sensitive towards paraphrasing, demonstrating the most drop among all models; however, it is the most robust against the variable refactorization,

### A5　调节变量　·　1

扰动降幅依关系。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9)　分页文本　原引保留

> Results after Perturbation We can see from Table 5b that all the models drop drastically, by up to 39.29 on the paraphrased test set, and up to 62.30 after variable refactorization. The best-performing model, RoBERTa-Large MNLI, is especially sensitive towards paraphrasing, demonstrating the most drop among all models; however, it is the most robust against the variable refactorization, maintaining a high F1 score of 67.87. We conduct fine-grained analysis for RoBERTa-Large MNLI under perturbation in Table 6b. We can see the the main source of the performance drop of the model comes from the two classes, Is-Ancestor (decreasing to 45.45%) and Is-Descendant (decreasing to

### A7　操作性定义　·　1

等价类全成立。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=5)　分页文本　原引保留

> hypotheses. For the causal relation r, we focus on six common causal relations between two nodes introduced in Section 2.1: Is-Parent, Is-Child, Is-Ancestor (excluding the parents), Is-Descendant (excluding the children), Has-Confounder (i.e., there exists a confounder, or common cause, of the two nodes), and Has-Collider (i.e., there exists a collider, or common effect, of the two nodes). In this way, the set of hypotheses contains all six meaningful causal relations between every pair of variables, resulting in a total size of 6 · N (N − 1)/2 = 3N (N − 1) hypotheses for a graph with N variables. To generate the ground-truth validity label, we start from the correlation sets in Step 3, then look up all the causal graphs in the same MEC corresponding to the given set of correlations, and check the necessity of the hypothesized causal relation. If the causal relationship proposed in the hypothesis is valid for all causal graphs within the MEC, then we generate the validity v = 1; otherwise, we generate v = 0. A special case of valid samples is that when the size of the MEC is 1, then there is a

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=7)　分页文本　原引保留

> Table 4: Overall performance. We report F1 (main metric), precision, recall and accuracy. For the main metric, F1 score, we use the bold font to highlight the overall best performance, and underline to highlight the best performance within each category of models. using the OpenAI API (https://openai.com/api/) with temperature 0. We also evaluate the

### A8　水平数与类型　·　1

学习率网格。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=14)　分页文本　原引保留

> When finetuning on our data, for GPT-based models, we use the default settings of the OpenAI finetuning API; and for BERT-based models, we use the transformers library (Wolf et al., 2020)

### A9　单一操作化的风险　·　1

六类及改写。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8)　分页文本　原引保留

> models really robustly learn the causal inference skills? Two Robustness Tests We design two simple robustness tests: (1) paraphrasing, and (2) variable refactorization. For (1) paraphrasing, we simply paraphrase the hypothesis by changing the text template for each causal relation to some semantically-equivalent alternatives in Appendix C. For (2) variable refactorization, we reverse the alphabet of the variable names, namely flipping A, B, C, to Z,

### B1　不同实验单位间的条件比较　·　1

在各扰动中按微调解码器和BERT类分组对比。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=7)　分页文本　本轮定位

> open-sourced decoder-only models (GPT2, GPT2-Large, GPT2-XL, LLaMA-7B, and LLaMA2-7B)

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8)　分页文本　本轮定位

> Finetuned BERT-Based Models BERT-Base 69.29 54.42 95.32 BERT-Large 85.26 77.51 94.74

### B2　同一实验单位的配对与重复测量　·　1

固定实例重复扰动。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8)　分页文本　原引保留

> 4.5 ROBUSTNESS A NALYSIS Looking at the very high performance of the finetuned models, we raise the next question: Did the models really robustly learn the causal inference skills? Two Robustness Tests We design two simple robustness tests: (1) paraphrasing, and (2) variable refactorization. For (1) paraphrasing, we simply paraphrase the hypothesis by changing the text template for each causal relation to some semantically-equivalent alternatives in Appendix C. For (2) variable refactorization, we reverse the alphabet of the variable names, namely flipping A, B, C, to Z, Y, X and so on. The inspiration behind the two robustness tests comes from the spurious correlation analysis described in Appendix E.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9)　分页文本　原引保留

> Specifically, we adopt the common setup of text adversarial attack (Morris et al., 2020; Jin et al., 2020) to preserve the training set and keep the same saved models, but run the inference on the perturbed test set. In this way, we separate the possibilities of the models only overfitting on the training data vs. mastering the reasoning skills. Results after Perturbation We can see from Table 5b that all the models drop drastically, by up to 39.29 on the paraphrased test set, and up to 62.30 after variable refactorization. The best-performing model, RoBERTa-Large MNLI, is especially sensitive towards paraphrasing, demonstrating the most drop among all models; however, it is the most robust against the variable refactorization, maintaining a high F1 score of 67.87. We conduct fine-grained analysis for RoBERTa-Large MNLI under perturbation in Table 6b. We can see the the main source of the performance drop of the model comes from the two classes, Is-Ancestor (decreasing to 45.45%) and Is-Descendant (decreasing to 29.41%), while the other classes stay relatively robust, keeping their F1 scores over 70%. From this analysis, we make the following suggestions to future studies testing this C ORR 2C AUSE skill of LLMs. First, it is safe to use it as a test set to benchmark existing LLMs’ performance, since the data we generate is out-of-distribution from the training data of the current LLMs. Then, when testing finetuned models, it is very important to accompany adversarial attack together with the i.i.d. test set. We open-source our perturbed test sets for future work to test the generalizability skill.

### B3　混合设计　·　1

模型间及实例内。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=7)　分页文本　本轮定位

> open-sourced decoder-only models (GPT2, GPT2-Large, GPT2-XL, LLaMA-7B, and LLaMA2-7B)

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9)　分页文本　本轮定位

> to preserve the training set and keep the same saved models, but run the inference on the perturbed test set.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8)　分页文本　本轮定位

> Finetuned BERT-Based Models BERT-Base 69.29 54.42 95.32 BERT-Large 85.26 77.51 94.74

### B4　因子设计　·　1

模型与扰动交叉。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=7)　分页文本　原引保留

> When inspecting the behavior of finetuned models, we adopt a large set of models, including GPTbased models (GPT-3 Ada, Babbage, Curie, and Davinci) using the OpenAI finetuning API for classification at https://platform.openai.com/docs/guides/fine-tuning, open-sourced decoder-only models (GPT2, GPT2-Large, GPT2-XL, LLaMA-7B, and LLaMA2-7B), BERT-based models from scratch (BERT-Base, BERT-Large, RoBERTa-Base, and RoBERTa-Large), and BERTBased NLI models (BERT-Base MNLI, BERT-Large MNLI, RoBERTa-Base MNLI, and RoBERTaLarge MNLI) using the transformers library (Wolf et al., 2020). See training details in Appendix A.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8)　分页文本　原引保留

> 4.5 ROBUSTNESS A NALYSIS Looking at the very high performance of the finetuned models, we raise the next question: Did the models really robustly learn the causal inference skills? Two Robustness Tests We design two simple robustness tests: (1) paraphrasing, and (2) variable refactorization. For (1) paraphrasing, we simply paraphrase the hypothesis by changing the text template for each causal relation to some semantically-equivalent alternatives in Appendix C. For (2) variable refactorization, we reverse the alphabet of the variable names, namely flipping A, B, C, to Z, Y, X and so on. The inspiration behind the two robustness tests comes from the spurious correlation analysis described in Appendix E.

### B5　主效应　·　1

分模型跨关系统计All。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=17)　分页文本　本轮定位

> Relation Type All Is-Parent Is-Ancestor Is-Child Is-Descendant Has-Collider Has-Confounder

### B6　交互作用　·　1

扰动效应依关系变。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9)　分页文本　原引保留

> Results after Perturbation We can see from Table 5b that all the models drop drastically, by up to 39.29 on the paraphrased test set, and up to 62.30 after variable refactorization. The best-performing model, RoBERTa-Large MNLI, is especially sensitive towards paraphrasing, demonstrating the most drop among all models; however, it is the most robust against the variable refactorization, maintaining a high F1 score of 67.87. We conduct fine-grained analysis for RoBERTa-Large MNLI under perturbation in Table 6b. We can see the the main source of the performance drop of the model comes from the two classes, Is-Ancestor (decreasing to 45.45%) and Is-Descendant (decreasing to

### C1　随机化　·　1

部分按规模抽及重复二选一。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=15)　分页文本　原引保留

> Randomly sample one out of the two Two different strings, but semantically equivalent Randomly sample one out of the two Table 10: De-duplication methods for the six causal relation types and their verbalizations.

### C2　平衡　·　1

示范正负等量，题库不均衡。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=17)　分页文本　原引保留

> Since our experiments in Section 4.2 are based on plain, zero-shot prompts, we explore whether better prompting strategies could improve the performance. We enhance the query prompt by incorporating several strategies: (1) Utilizing a system prompt that specifies the model’s expertise (“You are a highly intelligent question-answering bot with profound knowledge of causal inference.”); (2) Including a pair of few-shot examples, one positive and one negative; (3) Implementing chain-of-thought prompting with “Let’s think step by step.” to encourage the language model to generate step-by-step reasoning. In Table 13, we present the evaluation results on the relatively affordable model, GPT-3.5,

### C3　恒定　·　1

保存模型不变。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9)　分页文本　原引保留

> Specifically, we adopt the common setup of text adversarial attack (Morris et al., 2020; Jin et al., 2020) to preserve the training set and keep the same saved models, but run the inference on the perturbed test set. In this way, we separate the possibilities of the models only overfitting on the training data vs. mastering the reasoning skills.

### C4　匹配　·　1

同题仅换变量名及去重。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8)　分页文本　本轮定位

> For (2) variable refactorization, we reverse the alphabet of the variable names, namely flipping A, B, C, to Z, Y, X and so on.

### E4　任务目的线索对回答的影响　·　1

排查词组泄露标签。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=16)　分页文本　本轮定位

> We check for spurious correlations in the data by reporting in Table 11 the point-wise mutual information (PMI) between the label and any n-gram with no more than four tokens.

### E5　提示编制与评分线索的影响　·　1

固定自回归问法。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=14)　分页文本　本轮定位

> When querying the autoregressive LLMs, we formulate the prompt as follows: Question: [premise] Can we deduct the following: [hypothesis]? Just answer "Yes" or "No."

### E6　天花板与地板效应　·　1

多模型低于机会。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=7)　分页文本　本轮定位

> Notably, many models are worse than random guess, which means that they totally fail at this pure causal inference task.

### F1　统计结论效度　·　1

词组与标签关联用点互信息，非显著检验。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=16)　分页文本　本轮定位

> We check for spurious correlations in the data by reporting in Table 11 the point-wise mutual information (PMI) between the label and any n-gram with no more than four tokens.

### F2　内部效度　·　1

隔离测试扰动。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8)　分页文本　原引保留

> 4.5 ROBUSTNESS A NALYSIS Looking at the very high performance of the finetuned models, we raise the next question: Did the models really robustly learn the causal inference skills? Two Robustness Tests We design two simple robustness tests: (1) paraphrasing, and (2) variable refactorization. For (1) paraphrasing, we simply paraphrase the hypothesis by changing the text template for each causal relation to some semantically-equivalent alternatives in Appendix C. For (2) variable refactorization, we reverse the alphabet of the variable names, namely flipping A, B, C, to Z, Y, X and so on. The inspiration behind the two robustness tests comes from the spurious correlation analysis described in Appendix E. 8

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9)　分页文本　原引保留

> 2020) to preserve the training set and keep the same saved models, but run the inference on the perturbed test set. In this way, we separate the possibilities of the models only overfitting on the training data vs. mastering the reasoning skills. Results after Perturbation We can see from Table 5b that all the models drop drastically, by up to 39.29 on the paraphrased test set, and up to 62.30 after variable refactorization. The best-performing model, RoBERTa-Large MNLI, is especially sensitive towards paraphrasing, demonstrating the most drop among all models; however, it is the most robust against the variable refactorization,

### F3　构念效度　·　1

检验能否测得稳健推断。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8)　分页文本　原引保留

> 4.5 ROBUSTNESS A NALYSIS Looking at the very high performance of the finetuned models, we raise the next question: Did the models really robustly learn the causal inference skills? Two Robustness Tests We design two simple robustness tests: (1) paraphrasing, and (2) variable refactorization. For (1) paraphrasing, we simply paraphrase the hypothesis by changing the text template for each causal relation to some semantically-equivalent alternatives in Appendix C. For (2) variable refactorization, we reverse the alphabet of the variable names, namely flipping A, B, C, to Z, Y, X and so on. The inspiration behind the two robustness tests comes from the spurious correlation analysis described in Appendix E. 8

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9)　分页文本　原引保留

> 2020) to preserve the training set and keep the same saved models, but run the inference on the perturbed test set. In this way, we separate the possibilities of the models only overfitting on the training data vs. mastering the reasoning skills. Results after Perturbation We can see from Table 5b that all the models drop drastically, by up to 39.29 on the paraphrased test set, and up to 62.30 after variable refactorization. The best-performing model, RoBERTa-Large MNLI, is especially sensitive towards paraphrasing, demonstrating the most drop among all models; however, it is the most robust against the variable refactorization,

### F4　外部效度　·　1

跨模型及分布外。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=14)　分页文本　原引保留

> When finetuning on our data, for GPT-based models, we use the default settings of the OpenAI finetuning API; and for BERT-based models, we use the transformers library (Wolf et al., 2020)

### G1　分析单位　·　1

每题标注、按模型计。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=5)　分页文本　原引保留

> hypotheses. For the causal relation r, we focus on six common causal relations between two nodes introduced in Section 2.1: Is-Parent, Is-Child, Is-Ancestor (excluding the parents), Is-Descendant (excluding the children), Has-Confounder (i.e., there exists a confounder, or common cause, of the two nodes), and Has-Collider (i.e., there exists a collider, or common effect, of the two nodes). In this way, the set of hypotheses contains all six meaningful causal relations between every pair of variables, resulting in a total size of 6 · N (N − 1)/2 = 3N (N − 1) hypotheses for a graph with N variables. To generate the ground-truth validity label, we start from the correlation sets in Step 3, then look up all the causal graphs in the same MEC corresponding to the given set of correlations, and check the necessity of the hypothesized causal relation. If the causal relationship proposed in the hypothesis is valid for all causal graphs within the MEC, then we generate the validity v = 1; otherwise, we generate v = 0. A special case of valid samples is that when the size of the MEC is 1, then there is a

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=7)　分页文本　原引保留

> Table 4: Overall performance. We report F1 (main metric), precision, recall and accuracy. For the main metric, F1 score, we use the bold font to highlight the overall best performance, and underline to highlight the best performance within each category of models. using the OpenAI API (https://openai.com/api/) with temperature 0. We also evaluate the

### G5　研究者自由度　·　1

验证调参与去重。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=16)　分页文本　原引保留

> To compose each split, we apply the same de-duplication method for the test, train, and development sets.

### J5　少样本示例选择与排列　·　1

正负各一。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=17)　分页文本　原引保留

> Since our experiments in Section 4.2 are based on plain, zero-shot prompts, we explore whether better prompting strategies could improve the performance. We enhance the query prompt by incorporating several strategies: (1) Utilizing a system prompt that specifies the model’s expertise (“You are a highly intelligent question-answering bot with profound knowledge of causal inference.”); (2) Including a pair of few-shot examples, one positive and one negative; (3) Implementing chain-of-thought prompting with “Let’s think step by step.” to encourage the language model to generate step-by-step reasoning. In Table 13, we present the evaluation results on the relatively affordable model, GPT-3.5,

### J6　提示敏感性　·　1

改写。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=8)　分页文本　原引保留

> Two Robustness Tests We design two simple robustness tests: (1) paraphrasing, and (2) variable refactorization. For (1) paraphrasing, we simply paraphrase the hypothesis by changing the text template for each causal relation to some semantically-equivalent alternatives in Appendix C. For (2) variable refactorization, we reverse the alphabet of the variable names, namely flipping A, B, C, to Z, Y, X and so on. The inspiration behind the two robustness tests comes from the spurious correlation

### J8　解码采样与随机波动　·　1

温度零。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=7)　分页文本　原引保留

> using the OpenAI API (https://openai.com/api/) with temperature 0.

### J11　测试集污染与数据泄漏　·　1

检出跨集重复并清理开发集，未证明预训练无泄漏。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=16)　分页文本　本轮定位

> We notice that some duplicates are across the splits, so we prioritize keeping the test and training sets untouched (to minimally affect the experimental results), and then reduce the development set by removing the cross-split duplicates

### J14　结构化输出与格式约束　·　1

是非槽位。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=14)　分页文本　原引保留

> Prompts When querying the autoregressive LLMs, we formulate the prompt as follows: Question: [premise] Can we deduct the following: [hypothesis]? Just answer "Yes" or "No." Answer: B G ENERATING NATURAL S TORIES To generate the natural stories based on our symbolic

### J18　代理指标的过度优化　·　1

微调高分用分布外对照排查过拟合，未做奖励攻击。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9)　分页文本　本轮定位

> to preserve the training set and keep the same saved models, but run the inference on the perturbed test set.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9)　分页文本　本轮定位

> In this way, we separate the possibilities of the models only overfitting on the training data vs. mastering the reasoning skills.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=9)　分页文本　本轮定位

> To avoid the Goodhart’s law, we recommend using this dataset to benchmark the pure causal inference skills for LLMs that have not seen this dataset.

### J19　评估可复现性与版本依赖　·　1

具体版本。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_232.pdf#page=6)　分页文本　原引保留

> 2020); its instruction-tuned versions (Ouyang et al., 2022), text-davinci-001, text-davinci-002, and text-davinci-003; and GPT-3.5 (i.e., ChatGPT), and the latest GPT-4 (OpenAI, 2023) by April 2023,

