# 169　From Tokens to Words: On the Inner Lexicon of LLMs

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_169.txt)　·　[历史编码 MD](../../../../../coding/results/article_169_coding.md)

**25 个物理页，31 项有证据，34 项证据不足。** 本轮新增 8 项，撤回 1 项。

## 操作与证据边界

- 以保留前后缀位置分布的非词配平真词，分层探针与倒数第二位置对照
- 对单词元词人工拆分与拼写扰动，对天然多词元词做Patchscopes复读，比较输入透镜与余弦读出
- 后缀和国名拆词进行FFN更新定向或等量随机消融，另按词对照先前词元注意力
- 由最早可解层生成扩表向量，训练额外映射，三语料对照原模型和均值法，测预测准确及编码缩短

**与旧记录对照**　旧MD未按词项处理组间词长和词内多层结构，另补识别词项层双方向检验与机会率。余弦和透镜均从同一向量空间确定性读出，作为会聚指标。论文所称无微调仅限模型主体，测试集词频参与候选选择。图3、图11的若干峰值及顺序与文字不完全一致。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=23) | 人工拆词、错拼与定向或随机消融相较 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=10) | 真伪分类、逐层整词恢复和逐词元top1 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8) | 固定前100词元，逐词随机与目标消融同样数量 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=22) | 倒数第二位置及后缀拆词检验共现混淆，另用等量随机排除一般损伤 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=19) | 词元数分组的前位注意差随网络层改变方向 |
| [A6 中介变量](../逐组件提取/A6.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=22) | 从拆分输入经整词FFN更新到残差恢复和首都预测，选择置零中间更新验必要性，未量化间接效应 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6) | 以末词元最近输入向量或能否复读整词量化词汇恢复 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=23) | 2至5段、三种错拼、三个后缀和三种消融 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=23) | 拆词、错拼、自然多段、余弦和首都任务交叉检查整词表征 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **0** | 撤回 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=23) | 余弦和输入透镜是同一嵌入空间的两种几何指标，复读针对另一组天然多段词，无同批独立测量渠道 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=19) | 自然单与多词元为不同词项组，逐层直接比较注意 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=23) | 同一词逐层提取状态，逐词配不同消融 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=20) | 词间自然单与多段分组，词内重复逐层取注意，未拟合混合方差 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=10)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=20) | 拆词类别交叉层，扩表方法交叉语料 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=10)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=21) | 按数据集和层逐格报告；全词准确率未将新旧词作独立交叉因素估计，累计检索也非跨层平均 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=19) | 多段比单段的注意在1和2层高，3至17层低，分层检验未测乘积项 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8) | 词位匹配及每词同量消融未按同质词组分派条件 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4) | 重排构造非词不用拉丁方 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8) | 自然分词长短对照无准实验识别 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=22) | 随机拆分、错拼及随机更新消融 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8) | 真伪构成平衡数据集，消融数量也配平 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6) | 多项恢复试验统一原文前100词元 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8) | 人造非词匹配真词子词位置概率，随机对照与目标逐词配额 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=24) | 逐层t未加频率等协变量，RMS归一是向量变换 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=23) | 分类留出和自动检索未涉及遮蔽来源或处理 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=21) | 累计值为跨层曾成功比例，非反复练习 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=24) | 另起运行注入隐状态是读出操作，未说明为控制条件间残留而清理历史 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6) | 有无前文未操纵参照范围或判断锚 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4) | 明确保留词元前后缀位置分布降低位置线索偏差，限刺激内部序列 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6) | 探针分类与复读均未测默认赞同 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=10) | 向量和top1无量表极端或居中偏好 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4) | 防共现线索不涉及模型猜测实验目的 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8) | 跨层解码固定复读句与插入槽，国名消融共用首都问句 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=19) | 探针前层贴近随机，图3起始层恢复率近零，多模型同现 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=23) | 两指标走势对照未估计共同来源导致的相关偏差 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=20) | 每层两方向单侧t及逐层p，未注明校正 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=22) | 排除共现，定向置零对照正常和等量随机 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=18)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=23) | 改用ARC非词，另用余弦核验输入透镜 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=10)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=19) | 跨四模型复测，扩表另试不同领域及阿语 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=10) | 按词逐层统计恢复及注意，扩表按词元预测 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=20) | 逐层两组检验无文档或词随机效应 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=20) | 从文档取5571个双词元词，与单词元词逐层比较注意的t推断，限词组，未报重复词或文档聚类 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8) | 一万真词和千篇材料无最小效应或功效设计 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=10)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=22)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=25) | 恢复失败不扩表，依语料设最低测试频次，错拼限大于四字符 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=1)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=7) | 代码开源和机制假设无正式预注册 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4) | 探针的两类非供模型选择的候选位置 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6) | 复读正确率无文本长度裁判 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8) | 复读和首都题无用户意见压力 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6) | 以自身隐状态重建词不涉及自家裁判偏好 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=9) | 模板重复插值非输入示范题 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=9) | 不同模板属读出与扩表不同流程，未直接比同义提示敏感度 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6) | 上下文100词元和词内位置无长文本证据深度 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=10) | 判定top1不等于报告生成解码或复采参数 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6) | 复读为目标而非检测重复退化 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=10)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=22) | 操纵子词边界、拼写，因词表造成困惑度偏差改用top1 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=10)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=25) | 探针划分不查预训练重叠，扩表候选按测试频次选择 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=10) | 早层机会及扩表表现无公开基准跨代饱和 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6) | 检验能否恢复插值所指词，未另核执行复读次数等指令 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6) | 编号2为指定复读词的答案槽 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8) | 无越狱或拒答边界 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=1)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=18) | 心理词典仅脚注类比，借ARC材料由外置探针分类，无人类行为参照 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=19)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=21) | 比较层深与四款异构模型，未测参数规模跃迁 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=10) | 训练校正矩阵未对代理奖励过度优化作比较 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=19) | 给出Llama2-7B和Llama3-8B等可定位开放底模，无提交版本 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6) | 新运行读出指定激活，无多轮对话状态一致性 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=1)　研究子词怎样组合为整词表征。人为拆单词与天然多token分别测；心理词典是类比。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=2)　图1示意末子词融合、FFN写入及Patchscopes解读，23%多token词从未成功解码。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=3)　介绍BPE、残差、软词库和隐状态投影，实际问题从辨真伪词开始。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4)　Gutenberg一万真词，重排保留前后缀位置分布成平衡组，欧氏4邻居按层分类，八二分。末词元峰值89%，倒数第二61%。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=5)　大于三字符单词随机拆2至5词元，前取100词元，用输入嵌入透镜；四模型，另无上下文、错拼、余弦。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6)　天然多词元取末位各层状态在新运行中要求复读，任一层成功77.4%。图注峰值第5层，正文第7。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=7)　错拼词对照FFN输出及隐层，累计前者更早。再挑三后缀派生词拆根和缀作消融。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8)　逐词等量随机与定向消融，恢复85降至18，另查首都。1000文档5571个双词元词按层对照单词元注意。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=9)　词表扩充取最早可恢复层，未恢复不加，原词表拟合正交映射，冻结主体仍训练两张校正矩阵。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=10)　三语料按测试频率1、5、50选词，训练集拟合校正，原版及均值扩充作基线，词表差使困惑度不宜。正文20M与脚注一万条512长度口径不明。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=11)　致谢与文献含心理词典及词元化公平性。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=12)　文献含表征探针、FFN与词元擦除。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=13)　文献含非词感知、Patchscopes与维基语料。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=14)　文献含Mistral和正交Procrustes。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=15)　文献含ARC、分类层次表征与BPE等。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=16)　文献含Llama2、RMS和干预。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=17)　文献最后一条为分词与无噪信道。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=18)　误分类示例，ARC非词更易识别，补倒数第二词元对照。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=19)　另三模型趋势；注意力按层作两个反向单侧t检验，1至2层多词元更高、3至17层反向。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=20)　表3列0至31层，31层不显著，图9三和四词元复测。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=21)　四模型分拆、错拼和天然多词元逐层及累计恢复。Yi多词元累计高于Llama2的说法与图11不合。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=22)　图11累计曲线；错拼限大于四字符，表列替换示例实为换位。三后缀全取，识别更新后置零，随机层5%。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=23)　图12无、目标及随机消融；图13余弦对照输入透镜，走势相近但后半程高度有别。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=24)　按现有词表逐词元单独提各层状态，正交Procrustes映射，RMS归一后恢复目标幅度。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=25)　表5扩表编码词元减10.5%、13.5%、14.5%，阿语词识别率16%，推理速度无直接测时。

## 已采纳的英文证据

### A1　自变量　·　1

人工拆词、错拼与定向或随机消融相较

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=23)　分页文本　原引保留

> at ICLR 2025 Figure 12: Comparison of retrieval rates using logit lens for suffix-split words under three conditions: ablation of identified FFN layers (blue line), regular retrieval (orange line), and control with random FFN layer ablation (green line).

### A2　因变量　·　1

真伪分类、逐层整词恢复和逐词元top1

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=10)　分页文本　原引保留

> Instead, we measure the model’s token-level top-1 accuracy when it is given each token’s previous context.

### A3　控制变量　·　1

固定前100词元，逐词随机与目标消融同样数量

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6)　分页文本　原引保留

> correct (multi-token) word. We use the same models and dataset as in the previous experiments, though in this case we do not further split or add typos, as the words are already split into multiple tokens. Particularly, we feed each multi-token word (along with its 100-tokens context, as before)

### A4　混淆变量　·　1

倒数第二位置及后缀拆词检验共现混淆，另用等量随机排除一般损伤

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4)　分页文本　本轮定位

> This process ensures that nonword tokens maintain position distribution properties similar to word tokens, preserving natural positional patterns and mitigating potential distributional biases (Fig. 2a).

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=22)　分页文本　本轮定位

> This ensures that processing the suffix token is necessary to reconstruct the identity of the word, and reduces possible effects of strong distributional artifacts of token co-occurrence.

### A5　调节变量　·　1

词元数分组的前位注意差随网络层改变方向

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=19)　分页文本　本轮定位

> The results reveal that in layers 1 and 2, attention to prefix tokens in multi-token words is significantly higher than in single-token words, suggesting the early phase of Token Aggregation. From Layers 3 to 17, attention to single-token words is higher, indicating a shift in attention focus from prefix attention in relation regular close tokens.

### A6　中介变量　·　1

从拆分输入经整词FFN更新到残差恢复和首都预测，选择置零中间更新验必要性，未量化间接效应

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8)　分页文本　原引保留

> amine the FFN updates to the suffix token’s residual stream, and selectively ablate those associated with the original single-token word (∼5% of layers). As a control, for each word, we ablate an equal number of random FFN updates. Our results (Fig. 12 in App. E) show that removing the updates carrying full-word representations dramatically reduces retrieval rates—from 85% without ablation to just 18%. In contrast, ablating random FFN updates has little to no effect.

### A7　操作性定义　·　1

以末词元最近输入向量或能否复读整词量化词汇恢复

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=5)　分页文本　本轮定位

> For each layer, we report the rate of retrieval—the proportion of words for which the closest vector in the vocabulary space is the original (single token) word.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6)　分页文本　本轮定位

> We evaluate the model by computing the rate of retrieval—the proportion of times it generates the correct (multi-token) word.

### A8　水平数与类型　·　1

2至5段、三种错拼、三个后缀和三种消融

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=5)　分页文本　本轮定位

> We iterate the W IKI T EXT-103 dataset (Merity et al., 2017) and randomly split each single-token word longer than three characters into 2–5 sub-words tokens.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=22)　分页文本　本轮定位

> We run this experiment on all single-token words from W IKI T EXT-103 that end with one of three common suffixes: “ing,” “ion,” or “est”.

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=23)　分页文本　本轮定位

> Figure 12: Comparison of retrieval rates using logit lens for suffix-split words under three conditions: ablation of identified FFN layers (blue line), regular retrieval (orange line), and control with random FFN layer ablation (green line).

### A9　单一操作化的风险　·　1

拆词、错拼、自然多段、余弦和首都任务交叉检查整词表征

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=5)　分页文本　本轮定位

> We also compute a second measure, cosine similarity, to compare between the hidden representations and input embeddings. We find similar results to those obtained using logit lens.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8)　分页文本　本轮定位

> To investigate this, we evaluate the model’s ability to retrieve the capital cities of countries, using the prompt “The capital of [COUNTRY] is ”. We use single-token country names artificially split into two tokens, and follow the previous ablation protocol.

### B1　不同实验单位间的条件比较　·　1

自然单与多词元为不同词项组，逐层直接比较注意

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8)　分页文本　本轮定位

> To test this, we extract all two-token words in a subset of 1,000 W IKI T EXT-103 documents (a total of 5,571 words), and feed them, along with their context, to Llama2-7B. We then measure the average attention weights of the final token to the prefix token in each layer. As a control, we also measure the average attention weights assigned by single-token words to their preceding token.

### B2　同一实验单位的配对与重复测量　·　1

同一词逐层提取状态，逐词配不同消融

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=22)　分页文本　本轮定位

> Each word is then artificially split to two parts—the root word and the suffix.

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=23)　分页文本　本轮定位

> Figure 12: Comparison of retrieval rates using logit lens for suffix-split words under three conditions: ablation of identified FFN layers (blue line), regular retrieval (orange line), and control with random FFN layer ablation (green line).

### B3　混合设计　·　1

词间自然单与多段分组，词内重复逐层取注意，未拟合混合方差

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8)　分页文本　本轮定位

> To test this, we extract all two-token words in a subset of 1,000 W IKI T EXT-103 documents (a total of 5,571 words), and feed them, along with their context, to Llama2-7B. We then measure the average attention weights of the final token to the prefix token in each layer. As a control, we also measure the average attention weights assigned by single-token words to their preceding token.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=19)　分页文本　本轮定位

> To determine significance, we perform two one-sided t-tests per layer for the Llama2-7B case: (1) Testing whether attention to prefix tokens in multi-token words is higher than to previous tokens in single-token words. (2) Testing whether attention to previous tokens in single-token words is higher than to prefix tokens in multi-token words.

### B4　因子设计　·　1

拆词类别交叉层，扩表方法交叉语料

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=10)　分页文本　原引保留

> We apply our approach to L LAMA 2-7B and experiment with three datasets: W IKI T EXT-103 (Merity et al., 2017), abstracts of biomedical articles from P UB M ED (Xiong et al., 2024), and the Arabic split of W IKI 40B (Guo et al., 2020). For each dataset, we expand the model’s vocabulary with all multi-token words that appear at least m times in the test set.17 We then learn the refinement matrices WE and WU using 20M tokens from the train set.18 We evaluate models in a next-word prediction setup and compare our approach against two baselines: the original model with an unmodified vocabulary (original ); and an expanded model that follows our framework but uses the mean embeddings of the word’s tokens in E and U to initialize its new representation, instead of the detokenized representations r, following Gee et al. (2022; mean embedding). For evaluation, perplexity is not a suitable metric, as differences in vocabulary between the approaches skew perplexity scores and prevent a fair comparison. Instead, we measure the model’s token-level top-1 accuracy when it is given each token’s previous context.

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=10)　分页文本　原引保留

> Table 1: Token-level accuracy of finetuning-free vocabulary expansion for Llama2-7B on three datasets. We compare our method using detokenized representations (Ours) to the original model (Original) and to an expansion baseline using the word’s average token embeddings from E and U (Mean Embed.; Gee et al. 2022). Accuracy is reported for newly added words, where we distinguish between correctly predicting the new tokens (top row) and predicting either the word’s original first token, as the unexpanded model would, or its new token (middle row). We also report overall performance on all tokens (last row). Our method enables the frozen model to use the newly added input and output embeddings, while maintaining overall model performance. We apply our approach to L LAMA 2-7B and experiment with three datasets: W IKI T EXT-103 (Merity et al., 2017), abstracts of biomedical articles from P UB M ED (Xiong et al., 2024), and the Arabic split of W IKI 40B (Guo et al., 2020). For each dataset, we expand the model’s vocabulary with all multi-token words that appear at least m times in the test set.17 We then learn the refinement matrices WE and WU using 20M tokens from the train set.18 We evaluate models in a next-word prediction setup and compare our approach against two baselines: the original model with an unmodified vocabulary (original ); and an expanded model that follows our framework but uses the mean embeddings of the word’s tokens in E and U to initialize its new representation, instead of the detokenized representations r, following Gee et al. (2022; mean embedding). For evaluation, perplexity is not a suitable metric, as differences in vocabulary between the approaches skew perplexity scores and prevent a fair comparison. Instead, we measure the model’s token-level top-1 accuracy when it is given each token’s previous context.

### B6　交互作用　·　1

多段比单段的注意在1和2层高，3至17层低，分层检验未测乘积项

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=19)　分页文本　本轮定位

> The results reveal that in layers 1 and 2, attention to prefix tokens in multi-token words is significantly higher than in single-token words, suggesting the early phase of Token Aggregation. From Layers 3 to 17, attention to single-token words is higher, indicating a shift in attention focus from prefix attention in relation regular close tokens.

### C1　随机化　·　1

随机拆分、错拼及随机更新消融

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=5)　分页文本　原引保留

> We iterate the W IKI T EXT-103 dataset (Merity et al., 2017) and randomly split each single-token word longer than three characters into 2–5 sub-words tokens.

### C2　平衡　·　1

真伪构成平衡数据集，消融数量也配平

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4)　分页文本　原引保留

> To address this question, we construct a balanced dataset containing two groups: one with real English words, and another with artificially generated, meaningless nonwords (Frisch et al., 2000).

### C3　恒定　·　1

多项恢复试验统一原文前100词元

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6)　分页文本　原引保留

> correct (multi-token) word. We use the same models and dataset as in the previous experiments, though in this case we do not further split or add typos, as the words are already split into multiple tokens. Particularly, we feed each multi-token word (along with its 100-tokens context, as before)

### C4　匹配　·　1

人造非词匹配真词子词位置概率，随机对照与目标逐词配额

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4)　分页文本　原引保留

> with 53% of the words containing two tokens, 37.3% containing three tokens, and the rest four tokens. We generate the nonwords by shuffling tokens from the word dataset, ensuring that the prefix and suffix positions align with the original tokens’ positional probabilities. For example, the token “ing”, extracted from the final position of real words in the dataset (e.g., “directing” tokenized as “direct”, “ing”), is retained as a suffix in the nonwords dataset. This process ensures that nonword tokens maintain position distribution properties similar to word tokens, preserving natural positional patterns and mitigating potential distributional biases (Fig. 2a). We next apply

### E1　位置与顺序偏差　·　1

明确保留词元前后缀位置分布降低位置线索偏差，限刺激内部序列

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4)　分页文本　原引保留

> with 53% of the words containing two tokens, 37.3% containing three tokens, and the rest four tokens. We generate the nonwords by shuffling tokens from the word dataset, ensuring that the prefix and suffix positions align with the original tokens’ positional probabilities. For example, the token “ing”, extracted from the final position of real words in the dataset (e.g., “directing” tokenized as “direct”, “ing”), is retained as a suffix in the nonwords dataset. This process ensures that nonword tokens maintain position distribution properties similar to word tokens, preserving natural positional patterns and mitigating potential distributional biases (Fig. 2a). We next apply

### E5　提示编制与评分线索的影响　·　1

跨层解码固定复读句与插入槽，国名消融共用首都问句

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6)　分页文本　本轮定位

> In particular, we feed the model with the prompt “Repeat this word twice: 1) X 2)”, where X is the hidden representation of the last word token.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6)　分页文本　本轮定位

> Particularly, we feed each multi-token word (along with its 100-tokens context, as before) to the model, and extract the last token’s representation from each layer. We then use Patchscopes’ prompt in a new run to check if the model regenerates the original multi-token word.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8)　分页文本　本轮定位

> To investigate this, we evaluate the model’s ability to retrieve the capital cities of countries, using the prompt “The capital of [COUNTRY] is ”. We use single-token country names artificially split into two tokens, and follow the previous ablation protocol.

### E6　天花板与地板效应　·　1

探针前层贴近随机，图3起始层恢复率近零，多模型同现

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4)　分页文本　本轮定位

> In the model’s first few layers, representations from both groups are relatively indistinguishable and accuracy is close to chance level.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=19)　分页文本　本轮定位

> Figure 8: Mean true status accuracy by layer for distinguishing words from nonwords across multiple models (Llama2-7B, Llama3-8B, Mistral-7B, Yi-6B) using our dataset.

### F1　统计结论效度　·　1

每层两方向单侧t及逐层p，未注明校正

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=20)　分页文本　原引保留

> (***) Multi-token &gt; Single-token (***) Not significant (ns) Table 3: Results of one-sided t-tests comparing attention weights between multi-token and singletoken words across layers over Llama2-7B model.

### F2　内部效度　·　1

排除共现，定向置零对照正常和等量随机

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=4)　分页文本　原引保留

> be attributed to the distributional properties of words: it might be the case that models are recognizing common sequences of tokens, rather than identifying whole words. To test this hypothesis, we repeat the same experiment, this time using the penultimate token representation, for words three tokens or longer. By definition, such words also as frequently co-occur with the initial sub-word tokens in their words as the final tokens. Our results (Fig. 2b, orange line) show that the probe only reaches 61% classification accuracy, indicating that the high classification accuracy does not stem

### F3　构念效度　·　1

改用ARC非词，另用余弦核验输入透镜

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=23)　分页文本　原引保留

> To validate our use of the logit lens, we repeat the artificial split-word experiment using cosine similarity. We use the same setting of artifical splits based on suffixes detailed above in App. E. For the logit lens, we adapt the standard implementation to measure similarity between the hidden representation of the final token and the input embedding space (vocabulary space), rather

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=23)　分页文本　原引保留

> words in the vocabulary. In parallel, cosine similarity is used to compute the similarity between the same hidden states and the embeddings of the original words in the vocabulary space. Our results, shown in Fig. 13, demonstrate that both methods produce nearly identical patterns.

### F4　外部效度　·　1

跨四模型复测，扩表另试不同领域及阿语

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=19)　分页文本　原引保留

> Finally, we expand the comparison of our dataset across three additional models—Llama3-8B, Mistral-7B, and Yi-6B. Our results across these models (Fig. 8) mirror the trends observed with Llama2-7B, with accuracy improving as layers deepened but peaking and gradually declining in later layers. This consistency further supports our findings that the model’s ability to classify

### G1　分析单位　·　1

按词逐层统计恢复及注意，扩表按词元预测

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8)　分页文本　原引保留

> We then measure the average attention weights of the final token to the prefix token in each layer.

### G3　材料作为随机效应　·　1

从文档取5571个双词元词，与单词元词逐层比较注意的t推断，限词组，未报重复词或文档聚类

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=8)　分页文本　本轮定位

> To test this, we extract all two-token words in a subset of 1,000 W IKI T EXT-103 documents (a total of 5,571 words), and feed them, along with their context, to Llama2-7B. We then measure the average attention weights of the final token to the prefix token in each layer. As a control, we also measure the average attention weights assigned by single-token words to their preceding token.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=19)　分页文本　本轮定位

> To determine significance, we perform two one-sided t-tests per layer for the Llama2-7B case: (1) Testing whether attention to prefix tokens in multi-token words is higher than to previous tokens in single-token words. (2) Testing whether attention to previous tokens in single-token words is higher than to prefix tokens in multi-token words.

### G5　研究者自由度　·　1

恢复失败不扩表，依语料设最低测试频次，错拼限大于四字符

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=9)　分页文本　本轮定位

> Importantly, if a word is never successfully decoded from the hidden states in any of the layers in step (1), we assume it is not found in the model’s inner lexicon, and therefore do not add it to the vocabulary.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=25)　分页文本　本轮定位

> Using our method, we attempt to expand Llama2-7B’s vocabulary with all multitoken words appearing at least m times in the test set, where we use m = 1, 5, 50 for W IKI T EXT-103, P UB M ED, and Arabic W IKI 40B, respectively.

### J10　分词效应　·　1

操纵子词边界、拼写，因词表造成困惑度偏差改用top1

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=7)　分页文本　原引保留

> We have so far shown that LLMs perform a detokenization step: at some point, the hidden representation of the final token of a given word becomes strikingly similar to the (single-tokenx) vector of that word. This process is robust to artificial splits of single token words, to splits due to typos, and even to multi-token words, which the model can still recognize at the input layer, despite never having seen them there during training.

### J14　结构化输出与格式约束　·　1

编号2为指定复读词的答案槽

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6)　分页文本　原引保留

> representation of a model using the model’s language abilities. In particular, we feed the model with the prompt “Repeat this word twice: 1) X 2)”, where X is the hidden representation of the last word token. Our hypothesis is that if the multi-token word is found in the model’s internal lexicon,

### J19　评估可复现性与版本依赖　·　1

给出Llama2-7B和Llama3-8B等可定位开放底模，无提交版本

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=5)　分页文本　本轮定位

> We study four LLMs: Llama2-7B, Llama3-8B (Dubey et al., 2024), Mistral-7B (Jiang et al., 2023), and Yi-6B (AI et al., 2024).


## 未采纳的线索及排除依据

### A10　单一方法的风险　·　0

余弦和输入透镜是同一嵌入空间的两种几何指标，复读针对另一组天然多段词，无同批独立测量渠道

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=23)　分页文本　本轮定位

> In parallel, cosine similarity is used to compute the similarity between the same hidden states and the embeddings of the original words in the vocabulary space. Our results, shown in Fig. 13, demonstrate that both methods produce nearly identical patterns.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_169.pdf#page=6)　分页文本　本轮定位

> By definition, these words do not have a single embedding vector in the BPE vocabulary, so we cannot compare them to any existing vector, and thus cannot use logit lens.

