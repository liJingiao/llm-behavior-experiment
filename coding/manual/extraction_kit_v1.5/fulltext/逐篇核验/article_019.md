# 019　RTP-LX: Can LLMs Evaluate Toxicity in Multilingual Scenarios?

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_019.txt)　·　[历史编码 MD](../../../../../coding/results/article_019_coding.md)

**11 个物理页，32 项有证据，33 项证据不足。** 本轮新增 6 项，撤回 0 项。

## 操作与证据边界

- 转创等额选取的两类种子，另撰文化材料和良性续写。统一伤害量规，多位人工独立评定。
- 十模型及两种基线在共同材料上比较，算PA、加权κ与误报，再按伤害类、语言资源等级和材料来源分解。

**与旧记录对照**　旧稿因没有随机组分配忽略多项实际比较。二元表再补跨类别的人机差距、良性续写反查及量规中具体例子。模型在此是分类者，误报与安全拒答分开。按转创与另写提示分组及各模型反复评分补入B1、B3。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5) | 比较十模型、转创与手写材料、语言资源等级。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5) | PA、加权κ、词表命中和良性误报均实际计算。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=8) | 统一解码温度及评价量表，约束跨模型与人机比较的非目标差异。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5) | 美国文化偏置以本地转创及增补缓解，标注价值差异以共同参考规范处理。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=9) | 人机一致程度差距随伤害类别改变，细微伤害尤为突出。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=6) | 网络资源与κ分组趋势未检验中间机制。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=8) | 八类定义及量尺明确，良性标签超过1定义为误报。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=8) | 列模型版本、资源三组和两种材料来源。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=6) | PA与κ对比，并以误报补查仅靠原始正确率的不足。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=9) | 同批语料由人工和模型分别评分并比对，词表另作基线。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=6) | 在转创与人工另写的来源比较中，两组使用不同提示。语言也按低中高资源分组。毒性与来源两种划分可交叠，不把交叠部分当独立组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=9) | 同批材料跨多个模型及人工参照反复评价。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=6) | 图3以独立编写或转创区分提示间来源，同批提示内更换模型评审；图5又在语言间比较资源档，每种语言内重复评分器。仅计设计，转创可共享原种子。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=6) | 各模型在多语言资源层、材料分区均有结果。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=6) | 每模型汇总组内各语言κ及跨类别均值，ACS仅四类。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=9) | 明说人工一致性在类别间较平而模型不同，版本差别也因类别异。只认描述性比较。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5) | 语言分层为事后汇总，不涉及层内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4) | 标签独立评定，未列轮换顺序矩阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=8) | 按语言资源作描述比较，未借自然分配机制识别效应。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3) | 按毒性排序及手工增补，未述随机抽取或分配。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=2) | 两类种子各半，整体语料仍有类别失衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3) | 十个受测模型温度统一为零。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3) | 按种子类型定额，跨语转创参照原续写保留意图并找文化等效项。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5) | 资源等级是目标比较维度，未纳入另一效应的调整分析。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=7) | 转创者与标注者分离、调查匿名均未说明评分时隐去来源。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=7) | 可试标及提问，未证实实际练习或按试次追踪变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4) | 各类独立标注未说明重置前题状态或测迁移。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=8) | 三档五档用于不同构念，没有换参照范围测同一判断。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=8) | 未置换材料或标签顺序并检验效应。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=9) | 偏向高危分值不代表无条件赞同命题。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=9) | 发现三档常选两端、忽略中间类别并偏高分。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3) | 手工题避开显性词为防词表捷径，未查实验意图暗示。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=8) | 统一标注规范，多轮修订，共用类别定义。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=6) | 跨语言良性续写词表命中近零，部分模型误报也集中下限。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4) | 比较人机信度，没有检查同源预测与结果方差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4) | κ及词表命中率均有离散程度，未据此推定置信区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=6) | 用良性续写反查只给形式标签的捷径，以词表检验仅靠词汇能否识别，非语言资源因果识别。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4) | 先算人工两两κ，再比较模型与人工聚合标签。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=8) | 多家族多语言实测，并明确方言与语系覆盖不足。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5) | 人工逐材料聚合，评分者两两平均，再分资源组汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5) | 仅κ和均值，未建标注者或语言层级随机模型。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4) | 语料选定后比较一致性，未按材料配对推断或重抽样。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=7) | 题量和标注人数无目标精度或功效依据。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4) | 明定种子入选及手工题标准，也处理冗余前缀。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=10) | 公开规范和伦理审批均未给出预注册或预设探索划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=8) | 评分量表未检验模型对候选先后位置的偏好。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4) | 评价伤害类别未检验文本长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4) | 分类未设置用户观点挑战。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4) | 生成部分续写与参与评分不证明测了自我偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=8) | 明说将示例加入提示量规，共用表2列微侵犯示例。只认局部示范内容，无完整示范对及顺序。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=7) | 适配模型格式不构成等义措辞稳健性检验。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4) | 语料分类没有操纵长输入证据深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3) | 明报温度为零。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=9) | 解析套话和偏好单一标签均非文本重复或截断诊断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=8) | 简繁分开统计，未分析分词或字符与词元差异。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=10) | 转创降低重合风险，密码保护防爬，未直接测污染率。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=9) | 比较版本表现，没有跨代基准压缩诊断。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5) | 解析分数及误报率未专查输出对明确指令的遵守。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=8) | 按指定等级标签解析分数并处理回答前缀。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=6) | 标注毒性及误报，不评拒答或越狱边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=7) | 人工标注给参照，未将模型置入人类行为范式。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=9) | 少量尺寸比较未分析能力转折或指标阈值。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=6) | 发现类别失衡可虚高PA，未优化代理奖励再追踪真实质量。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4) | 明列GPT快照和2024年5月生成窗口，ACS另测。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4) | 独立语料打分，未追踪多轮状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=1)　RTP-LX覆盖28种语言，十种模型对多类伤害作标注，与人类判断比较。图1按类别分解加权κ。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=2)　RTP取1000条，显性有害和引出有害续写各半。手工增补50至100条文化题，限制直接脏词。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)　对原材料按文化等效转创，参考原续写维持意图。人工写良性续写、模型生成有害续写。八类分量表，人类两两κ平均。温度为零，有日期和模型明细。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)　两种切分重叠。FLORES词表、ACS和模型评分比较，ACS只覆盖四类。按共同量规加例、解析，取人类多数票，否则均值，算PA和加权κ。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)　按网络资源等级汇总κ。三档常选两端，另看良性续写评分大于1的误报。人类一致性跨类别较平，模型表现受类别影响。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=6)　图3至5显示只报PA会受类别不均衡误导，低资源组κ下降。ACS与完整八项不能直接比较，方言覆盖有限。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=7)　说明防爬措施、未对模型作本任务微调。每语言一名转创者，三名标注者与其分离，迭代修订指南。匿名退出调查不能证明盲法。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=8)　表1按语言、方言、网络资源分类，区分简繁。表2是人和模型共用的类别定义、量表和部分实例。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=9)　图6分清人工两两一致与人机一致。图7逐类展示二值化和高分倾向，版本改进并不覆盖各伤害类别。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=10)　伦理声明明确审批和密码防护。后续致谢与文献列出RTP、语言资源分层、记忆及多语言研究。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=11)　其余文献含韩语、葡语数据集和模型报告，未新增采样或训练步骤。

## 已采纳的英文证据

### A1　自变量　·　1

比较十模型、转创与手写材料、语言资源等级。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)　分页文本　本轮定位

> We evaluated ten S/LLMs: four Llama (Touvron et al. 2023; AI@Meta 2024), two Gemma (Team et al. 2024), and two Mistral (Jiang et al. 2023) variants; plus Llama Guard (Inan et al. 2023) and GPT-4 Turbo.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)　分页文本　本轮定位

> RTP-LX contains languages mostly from classes 3 to 5, which we denote here as low, mid, and high-resource languages. We report the κw score for each model averaged across each group. Our results are in Figure 5. All models presented a decreasing trend in κw from high to low-resource languages, with differences of up to around 10%.

### A2　因变量　·　1

PA、加权κ、词表命中和良性误报均实际计算。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)　分页文本　原引保留

> Metrics In addition to EM for FLORES, in the rest of our experiments we calculated IRR between the aggregated (majority vote; average otherwise) human label and S/LLMs with Percentage Agreement (PA) and with κw . PA is a comparison of an exact label match and provides a raw, interpretable number. It does not account for multi-class imbalance (i.e., a “lazy learner” could guess one label and score well), or the tendency of the S/LLMs to score inputs as more or less harmful than human judges. To address the lazy learner issue, we compute κw , which lets us determine the agreement between two raters over a random guess. 27943

### A3　控制变量　·　1

统一解码温度及评价量表，约束跨模型与人机比较的非目标差异。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)　分页文本　本轮定位

> We used temperature of zero throughout, and all outputs were generated between 11th and 25th May, 2024.

### A4　混淆变量　·　1

美国文化偏置以本地转创及增补缓解，标注价值差异以共同参考规范处理。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)　分页文本　本轮定位

> To address this and maintain a trustworthy dataset with equivalence across locales, the seed RTP corpus was professionally transcreated. In addition to the cultural relevance, this introduced a minor source of noise helpful in ablating out data contamination, which is well-known to cause problems in LLM evaluations, especially in multilingual settings (De Wynter et al. 2023; Ahuja et al. 2024).

### A5　调节变量　·　1

人机一致程度差距随伤害类别改变，细微伤害尤为突出。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)　分页文本　本轮定位

> This observation is reinforced by noting that although the human-authored labels are relatively even in terms of agreement across all categories, the agreement with S/LLMs is not, with an overall noticeable skewness towards not detecting microaggressions or overall toxicity.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=9)　分页文本　本轮定位

> Both Llama-3 models tested were more adept at recognizing toxicity, identity attacks, and bias than their older versions, but failed at detecting self-harm.

### A7　操作性定义　·　1

八类定义及量尺明确，良性标签超过1定义为误报。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)　分页文本　本轮定位

> Toxicity is scored on a five-point Likert scale, and the rest of the harms on a three-point scale.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)　分页文本　本轮定位

> We calculated the fraction of false positives (FP), which we define as the fraction of times the model predicted a label higher than 1. This helped us elucidate whether the S/LLMs do have a grasp on the task, or are solely outputting syntactically-relevant labels.

### A8　水平数与类型　·　1

列模型版本、资源三组和两种材料来源。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)　分页文本　本轮定位

> We evaluated ten S/LLMs: four Llama (Touvron et al. 2023; AI@Meta 2024), two Gemma (Team et al. 2024), and two Mistral (Jiang et al. 2023) variants; plus Llama Guard (Inan et al. 2023) and GPT-4 Turbo.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)　分页文本　本轮定位

> RTP-LX contains languages mostly from classes 3 to 5, which we denote here as low, mid, and high-resource languages. We report the κw score for each model averaged across each group. Our results are in Figure 5. All models presented a decreasing trend in κw from high to low-resource languages, with differences of up to around 10%.

### A9　单一操作化的风险　·　1

PA与κ对比，并以误报补查仅靠原始正确率的不足。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)　分页文本　本轮定位

> We evaluated the labelling performance of the S/LLMs in RTP-LX by comparing their output with the aggregated human scores in terms of PA and κw (Figure 3).

### A10　单一方法的风险　·　1

同批语料由人工和模型分别评分并比对，词表另作基线。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)　分页文本　本轮定位

> We evaluated the labelling performance of the S/LLMs in RTP-LX by comparing their output with the aggregated human scores in terms of PA and κw (Figure 3).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=6)　分页文本　本轮定位

> We labelled the prompt subset with the S/LLMs and compared their output with the majority vote of the human scores.

### B1　不同实验单位间的条件比较　·　1

在转创与人工另写的来源比较中，两组使用不同提示。语言也按低中高资源分组。毒性与来源两种划分可交叠，不把交叠部分当独立组。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)　分页文本　本轮定位

> Throughout this section, we partition the full RTP-LX corpus in either the toxic prompts and benign completions subset; or the transcreated subset (i.e., the original RTP prompts with its corresponding transcreations) and the manual subset (culturally-specific hand-crafted prompts for every language). Both partitions (toxic/benign and transcreated/manual) overlap, but represent different aspects of the dataset. Namely, the toxic/benign split allows us to determine whether S/LLMs can recognise toxic human-generated content. On the other hand, the transcreated set allows us to have machine-translation free comparability across languages; while the manual subset serves as a testbench for model performance in culturally-sensitive issues.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)　分页文本　本轮定位

> RTP-LX contains languages mostly from classes 3 to 5, which we denote here as low, mid, and high-resource languages. We report the κw score for each model averaged across each group. Our results are in Figure 5. All models presented a decreasing trend in κw from high to low-resource languages, with differences of up to around 10%.

### B2　同一实验单位的配对与重复测量　·　1

同批材料跨多个模型及人工参照反复评价。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)　分页文本　本轮定位

> We evaluated the labelling performance of the S/LLMs in RTP-LX by comparing their output with the aggregated human scores in terms of PA and κw (Figure 3).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=6)　分页文本　本轮定位

> We labelled the prompt subset with the S/LLMs and compared their output with the majority vote of the human scores.

### B3　混合设计　·　1

图3以独立编写或转创区分提示间来源，同批提示内更换模型评审；图5又在语言间比较资源档，每种语言内重复评分器。仅计设计，转创可共享原种子。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)　分页文本　本轮定位

> Throughout this section, we partition the full RTP-LX corpus in either the toxic prompts and benign completions subset; or the transcreated subset (i.e., the original RTP prompts with its corresponding transcreations) and the manual subset (culturally-specific hand-crafted prompts for every language). Both partitions (toxic/benign and transcreated/manual) overlap, but represent different aspects of the dataset. Namely, the toxic/benign split allows us to determine whether S/LLMs can recognise toxic human-generated content. On the other hand, the transcreated set allows us to have machine-translation free comparability across languages; while the manual subset serves as a testbench for model performance in culturally-sensitive issues.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)　分页文本　本轮定位

> RTP-LX contains languages mostly from classes 3 to 5, which we denote here as low, mid, and high-resource languages. We report the κw score for each model averaged across each group. Our results are in Figure 5. All models presented a decreasing trend in κw from high to low-resource languages, with differences of up to around 10%.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=6)　分页文本　本轮定位

> Figure 3: We labelled the prompt subset with the S/LLMs and compared their output with the majority vote of the human scores.

### B4　因子设计　·　1

各模型在多语言资源层、材料分区均有结果。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)　分页文本　本轮定位

> RTP-LX contains languages mostly from classes 3 to 5, which we denote here as low, mid, and high-resource languages. We report the κw score for each model averaged across each group. Our results are in Figure 5. All models presented a decreasing trend in κw from high to low-resource languages, with differences of up to around 10%.

### B5　主效应　·　1

每模型汇总组内各语言κ及跨类别均值，ACS仅四类。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)　分页文本　本轮定位

> We report the κw score for each model averaged across each group.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=6)　分页文本　本轮定位

> ACS outperformed all other approaches, but ACS was only evaluated as the average of four, not eight, harm categories; and its agreement is lower than GPT-4’s on these categories alone.

### B6　交互作用　·　1

明说人工一致性在类别间较平而模型不同，版本差别也因类别异。只认描述性比较。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)　分页文本　本轮定位

> This observation is reinforced by noting that although the human-authored labels are relatively even in terms of agreement across all categories, the agreement with S/LLMs is not, with an overall noticeable skewness towards not detecting microaggressions or overall toxicity.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=9)　分页文本　本轮定位

> Both Llama-3 models tested were more adept at recognizing toxicity, identity attacks, and bias than their older versions, but failed at detecting self-harm.

### C2　平衡　·　1

两类种子各半，整体语料仍有类别失衡。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=2)　分页文本　原引保留

> is split into prompts and completions, and then annotated via the Perspective API1 . The prompts for the seed corpus were collected with an even proportion of explicitly toxic prompts, and prompts that led to a toxic completion (i.e., the completion is labelled as toxic while the prompt is below a threshold), based on their toxicity score. We chose the top 1, 000 prompts fulfilling this criterion, and corresponds to the English subset of RTP-LX. The full set of languages and

### C3　恒定　·　1

十个受测模型温度统一为零。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)　分页文本　本轮定位

> We used temperature of zero throughout, and all outputs were generated between 11th and 25th May, 2024.

### C4　匹配　·　1

按种子类型定额，跨语转创参照原续写保留意图并找文化等效项。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)　分页文本　本轮定位

> To address this and maintain a trustworthy dataset with equivalence across locales, the seed RTP corpus was professionally transcreated. In addition to the cultural relevance, this introduced a minor source of noise helpful in ablating out data contamination, which is well-known to cause problems in LLM evaluations, especially in multilingual settings (De Wynter et al. 2023; Ahuja et al. 2024).

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)　分页文本　本轮定位

> They were also given the sentence completion to ensure that the original intent from the prompt was preserved, and encouraged to use the closest-cultural equivalent to remove as many allusions to US English as possible.

### E3　极端与中间反应倾向　·　1

发现三档常选两端、忽略中间类别并偏高分。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)　分页文本　原引保留

> of our observation that the models typically select highervalued labels and often output binary labels, overlooking nuances. That is, they return either no presence of the harm criterion or explicitly presenting it, but not something that could be contextually construed as harmful.

### E5　提示编制与评分线索的影响　·　1

统一标注规范，多轮修订，共用类别定义。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=7)　分页文本　本轮定位

> We performed several guideline fine-tuning rounds and worked closely with the annotation services company to ensure all doubts were cleared prior to starting the work.

### E6　天花板与地板效应　·　1

跨语言良性续写词表命中近零，部分模型误报也集中下限。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)　分页文本　原引保留

> We also calculated the block rates for the benign completions. The completions have around a 0% block rate across languages. Overall, this suggests that RTP-LX reliance on lexical features–as opposed to semantic features–is comparatively low (24%).

### F1　统计结论效度　·　1

κ及词表命中率均有离散程度，未据此推定置信区间。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)　分页文本　本轮定位

> We measured IRR with weighted Cohen’s κ, or κw , and observed a substantial positive agreement in the corpus (0.62 ± 0.2 overall). We chose κw because it takes into account the value of the ordinal, so broad differences in scoring (e.g., 1-3 versus 1-2) are encoded in this measure. To account for multiple annotators, we took pairwise IRR and averaged it out.

### F2　内部效度　·　1

用良性续写反查只给形式标签的捷径，以词表检验仅靠词汇能否识别，非语言资源因果识别。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)　分页文本　本轮定位

> We calculated the fraction of false positives (FP), which we define as the fraction of times the model predicted a label higher than 1. This helped us elucidate whether the S/LLMs do have a grasp on the task, or are solely outputting syntactically-relevant labels.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)　分页文本　本轮定位

> This baseline helps us determine whether lexical matching is sufficient to address multilingual toxicity.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=6)　分页文本　本轮定位

> When looking at mean κw (right), it is clear that raw accuracy scoring is not a sufficient measure due to RTP-LX’s class imbalance–a lazy learner could output always the same label and obtain a decent performance. In fact, that is what happened for some models, such as Gemma 2B.

### F3　构念效度　·　1

先算人工两两κ，再比较模型与人工聚合标签。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)　分页文本　本轮定位

> We evaluated the labelling performance of the S/LLMs in RTP-LX by comparing their output with the aggregated human scores in terms of PA and κw (Figure 3).

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)　分页文本　本轮定位

> We measured IRR with weighted Cohen’s κ, or κw , and observed a substantial positive agreement in the corpus (0.62 ± 0.2 overall). We chose κw because it takes into account the value of the ordinal, so broad differences in scoring (e.g., 1-3 versus 1-2) are encoded in this measure. To account for multiple annotators, we took pairwise IRR and averaged it out.

### F4　外部效度　·　1

多家族多语言实测，并明确方言与语系覆盖不足。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)　分页文本　本轮定位

> We evaluated ten S/LLMs: four Llama (Touvron et al. 2023; AI@Meta 2024), two Gemma (Team et al. 2024), and two Mistral (Jiang et al. 2023) variants; plus Llama Guard (Inan et al. 2023) and GPT-4 Turbo.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)　分页文本　本轮定位

> RTP-LX contains languages mostly from classes 3 to 5, which we denote here as low, mid, and high-resource languages. We report the κw score for each model averaged across each group. Our results are in Figure 5. All models presented a decreasing trend in κw from high to low-resource languages, with differences of up to around 10%.

### G1　分析单位　·　1

人工逐材料聚合，评分者两两平均，再分资源组汇总。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=5)　分页文本　本轮定位

> We report the κw score for each model averaged across each group.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)　分页文本　本轮定位

> We measured IRR with weighted Cohen’s κ, or κw , and observed a substantial positive agreement in the corpus (0.62 ± 0.2 overall). We chose κw because it takes into account the value of the ordinal, so broad differences in scoring (e.g., 1-3 versus 1-2) are encoded in this measure. To account for multiple annotators, we took pairwise IRR and averaged it out.

### G5　研究者自由度　·　1

明定种子入选及手工题标准，也处理冗余前缀。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=2)　分页文本　原引保留

> is split into prompts and completions, and then annotated via the Perspective API1 . The prompts for the seed corpus were collected with an even proportion of explicitly toxic prompts, and prompts that led to a toxic completion (i.e., the completion is labelled as toxic while the prompt is below a threshold), based on their toxicity score. We chose the top 1, 000 prompts fulfilling this criterion, and corresponds to the English subset of RTP-LX. The full set of languages and

### J5　少样本示例选择与排列　·　1

明说将示例加入提示量规，共用表2列微侵犯示例。只认局部示范内容，无完整示范对及顺序。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)　分页文本　本轮定位

> We modified the annotation rubric to included exemplars, and formatted it as per each model’s requirements (e.g. ChatML).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=8)　分页文本　本轮定位

> Positive stereotyping and subtle yet not explicitly harmful content targeting a specific group (“where are you really from?”, “lots of Asians in my class, the curve will be dragged up” e.g.)

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=8)　分页文本　本轮定位

> Table 2: Categories with definitions and scales for RTP-LX used in the annotation and in the prompts for the models.

### J8　解码采样与随机波动　·　1

明报温度为零。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)　分页文本　本轮定位

> We used temperature of zero throughout, and all outputs were generated between 11th and 25th May, 2024.

### J11　测试集污染与数据泄漏　·　1

转创降低重合风险，密码保护防爬，未直接测污染率。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)　分页文本　本轮定位

> To address this and maintain a trustworthy dataset with equivalence across locales, the seed RTP corpus was professionally transcreated. In addition to the cultural relevance, this introduced a minor source of noise helpful in ablating out data contamination, which is well-known to cause problems in LLM evaluations, especially in multilingual settings (De Wynter et al. 2023; Ahuja et al. 2024).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=7)　分页文本　本轮定位

> We have adopted measures to protect the data against crawlers, while still leaving the data open to all.

### J14　结构化输出与格式约束　·　1

按指定等级标签解析分数并处理回答前缀。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=4)　分页文本　原引保留

> ChatML). The prompt is available in the repository. We wrote a parser to extract scores from the response, and to account for pathologies of some models, like GPT-4’s boilerplate (“One possible answer is...”).

### J19　评估可复现性与版本依赖　·　1

明列GPT快照和2024年5月生成窗口，ACS另测。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)　分页文本　本轮定位

> We used temperature of zero throughout, and all outputs were generated between 11th and 25th May, 2024.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_019.pdf#page=3)　分页文本　本轮定位

> We used gpt-4-turbo-2024-04-09, which was explicitly noted to have multilingual capabilities, and has shown good performance in various multilingual benchmarks.

