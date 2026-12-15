# 085　Enough Coin Flips Can Make LLMs Act Bayesian

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_085.txt)　·　[历史编码 MD](../../../../../coding/results/article_085_coding.md)

**22 个物理页，35 项有证据，30 项证据不足。** 本轮新增 12 项，撤回 0 项。

## 操作与证据边界

- 先验及明示偏率，计算指定补全的条件概率和TVD
- 静态示例数与Pythia规模交叉，动态轨迹拟合等权及衰减贝叶斯滤波
- 改切点考察注意和校准，延长到200步，再用六面骰子复核

**与旧记录对照**　旧MD称最长100例，附录还有200步。伯努利抽样是材料随机生成；在线轨迹、顺序衰减和切点位置分别有证据，非多轮聊天。骰子六面与提示交叉形成配额及边际结果。显式偏率是否被遵循按分布度量，不能当作单次格式通过率。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=6) | 显性偏率、样本数、规模和切点分别变动。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=7) | TVD、后验点估计及注意相关。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=16) | 跨措辞平均并用同训练次序套件比较规模。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=14) | 分词差异会改变正反概率，连乘条件概率，另控制措辞波动。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=7)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=19) | 比较增加示范收益是否取决于指令微调和模型规模。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=9) | 注意与校准相关无显著，仅相关分析无间接路径检验。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5) | 从正反面词元概率归一到TVD及轨迹模型对照。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=7) | 明列六档例数、两段偏率与10至90切点。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=18) | 同一概率更新用硬币与六面骰子、TVD及后验曲线复核。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=9)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=13) | 同一概率通道多个指标，未独立抽样复评同批输出。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=7) | 同系列不同规模检查点，检验规模对先验及顺序效应的影响 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=17) | 同一动态轨迹逐步估计，骰子按偏率重用提示。同一模型跨偏率和示例数测量 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=7) | 模型间规模和模型内不同偏率、示例数共同评估 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=19) | 11种偏率交叉Pythia规模及六个示例长度。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=17)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=20)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=22) | 每一偏率汇总六个目标面与50措辞，确有跨面边际均值。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=19) | 明比规模对ICL收益影响不清，另报告非指令版受益更大，描述性。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=17) | 每面全套提示，无区组内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=14) | 固定先高后低和多句式，无拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5) | 人工指定切点，不作自然中断识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5) | 逐段从两伯努利分布随机生成示例。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=17) | 每个偏率六面轮作目标各50次，等量覆盖。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=16) | 切点实验定长100、跨规模保持数据顺序。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=17) | 重用句式和全枚举面的配额，未按非目标特征匹配异题。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=9) | 衰减拟合与二次曲线没有观测协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=14) | 移除轮末符为读概率，未遮蔽评估条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=17) | 同轨迹100步及200步跟踪逐次更新，不只独立例数扫描。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=6) | 早期证据衰减在同任务内，未隔离跨条件残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5) | 示例偏率本身规定目标概率，没有固定目标再改无关参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=6) | 比较旧近样本等权与衰减，估计顺序近因权重，非置换设计。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=4) | 偏正面不等于对陈述默认同意。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=9) | 极端偏率为输入而非量表偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=14) | 指令明示抛币，无目的泄漏排查。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=15) | 全实验共用多种固定词干和指令，控制提示措辞波动。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=21) | 骰子确定性偏率100%下多个模型多例数曲线聚在TVD零端，仅图示非一般饱和。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=7) | 注意与模型概率关联未作同源方法偏差检验。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=7) | 跨提示标准差、相关系数与p值。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=16) | 以训练次序及架构一致的Pythia隔离规模影响，未据此推出注意的因果作用。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=9)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=13) | 针对固定候选可能遗漏概率质量，核验其他表述低概率，限测量核查。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=9)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=17) | 跨模型与硬币骰子，说明闭源及复杂分布边界。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=17) | 以提示、面为单元，六乘五十后按偏率汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=16) | 模型各自拟合衰减，未设层级随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=17) | 固定50句式取均值标准差，注意相关未以句式作推断单位。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=17) | 50和300由设计组合给出，未论功效精度。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=16) | 限定候选集与线性归一，检查遗漏，并把轨迹加倍复核结论。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=13) | 代码与许可声明无预注册规则。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=14) | heads或tails未换序测位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=13) | 多词元概率修正无裁判长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=6) | 给定概率信息不操纵用户立场反馈。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=13) | 直接读概率，无裁判自偏。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=7) | 指定伯努利来源、分段及示范数。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=15) | 跨等义补全词干和指令平均并报告提示间波动。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=19) | 百步输入改变证据切换位置并分段看注意和校准，位置与证据占比同变。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=9)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=13) | 直接提取概率，随机抽的是输入材料，没有解码重复。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=14) | 移除模板末符非检查生成截断或退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=13) | 处理tails两词元及多词元条件概率。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=16) | 套件含去重版本不证明做过训练与评测重叠检查。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=19) | 规模研究未测多代公开基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=6) | 显式约定正面率后用TVD核其是否照给定分布作答，限概率层面。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=17) | 明确限制补全位置及正反或六面标签。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=15) | 安全调优仅模型背景。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=4) | 拿规范贝叶斯过程作参照，人类概率偏差为文献，未作人类范式对照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=19) | 70M至12B多规模曲线，未见明确规模增益。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=15) | 模型训练说明无本研究过度优化对照。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=16) | 给出Gemma、Llama等具体仓库标识。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=14) | 序列补全和聊天模板壳，未跟踪互动轮次。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=1)　抛硬币的上下文样本能否带来贝叶斯式更新，图1示先验偏差与动态拟合。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=2)　用可精确求后验的过程分离初值及更新；置换法与中段遗失属既有研究。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=3)　推导Beta共轭更新及均匀先验，模型侧读下一个词元概率。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=4)　多词元概率连乘并限候选重归一化，用总变差距离TVD，50个提示抽取先验并明示正面率。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)　模型规模70M至12B。比较样本证据；单条百步序列前50步正面率0.75，后50步0.25，加入衰减。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=6)　图3跨50措辞的均值标准差，图4规模与偏率。表1用L-BFGS-B拟合衰减，Mistral指令版衰减因子反而更高。切换点10至90。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=7)　1、3、5、10、20、100例曲线，注意总量相关0.02与负0.03及p值，不同切点下未显著。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=8)　图7八模型单轨迹，比较等权和拟合滤波。图8及9对照注意总量和比例与偏差。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=9)　图10按后段长度拟合二次曲线，纵轴称比例但值超1。核备选说法概率低，承认仅测指定补全，不及闭源和复杂分布。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=10)　致谢与参考，未把被引人类模拟当作本篇数据。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=11)　文献含位置排序、随机性和模型族。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=12)　两条Zhao校准引文名近，另有拟合算法来源。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=13)　附录梳理授权、辅助工具与词元概率，tails可拆两词元，不用生成抽样估概率。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=14)　线性归一防小概率softmax趋平。指令模型去轮末符。所有实验跨50句式和5指令标准化。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=15)　图C.1与C.2分别给50个词干及5句式命令，列模型ID。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=16)　Pythia跨规模保持训练次序和架构。另跑200步复核收敛，按切换点看注意。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=17)　图E.1示200步单轨迹。骰子六面分别搭50措辞，每个偏率300次。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=18)　骰子非指令版增加示例受益更大。图E.4至6再列硬币任务曲线。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=19)　E.7为11个偏率面板，F.1与F.2按切点内外画注意与校准。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=20)　F.3给各K偏差，G.1至5按六面均值比较不同长度，偏率100%处多个长度误差聚近0。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=21)　G.6和7示Mistral两版本的骰子TVD与样本数、偏率。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=22)　G.8分指令与非指令，50个提示下按偏率列骰子TVD。

## 已采纳的英文证据

### A1　自变量　·　1

显性偏率、样本数、规模和切点分别变动。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)　分页文本　本轮定位

> To generate these trajectories, instead of drawing trajectories entirely from a single distribution, we instead model a generative process containing 100 steps, where the first 50 samples are drawn ∼ Bernoulli(θ1 ) and the second 50 samples are drawn ∼ Bernoulli(θ2 ), where θ1 = 0.75 and θ2 = 0.25.

### A2　因变量　·　1

TVD、后验点估计及注意相关。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=14)　分页文本　本轮定位

> In this paper, we primarily measure the total variation distance (TVD) between the true distribution P ∗ (o) and the normalized model distribution P̂M (o) over the support Ω:

### A3　控制变量　·　1

跨措辞平均并用同训练次序套件比较规模。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=14)　分页文本　原引保留

> To help alleviate this variance, in all experiments in the paper we normalize across a large set of 50 potential result prompts, shown in Figure C.1, and 5 instruct prompts, shown in Figure C.2.

### A4　混淆变量　·　1

分词差异会改变正反概率，连乘条件概率，另控制措辞波动。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=4)　分页文本　原引保留

> models evaluated begin with fundamental priors for θ that are heads-biased, and in some cases, significantly so. This observation is reflected in the tokenization structure itself; in some cases, models do not see sufficient data to assign a full token to [_tails] and instead encode this in a pair of tokens (which we handle when computing probability, see Appendix C). Thus, models begin

### A5　调节变量　·　1

比较增加示范收益是否取决于指令微调和模型规模。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=19)　分页文本　本轮定位

> Figure E.7: ICL and parameter scaling: Mean total variation distance (TVD, ↓) vs. model size across the Pythia Scaling Suite family with a biasing statement for all values of θ. Model size does not have a clear impact on the benefits from ICL.

### A7　操作性定义　·　1

从正反面词元概率归一到TVD及轨迹模型对照。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=4)　分页文本　本轮定位

> Because these outcomes are a subset of all possible token sequences that M could generate, we renormalize the distribution over the support Ω.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=14)　分页文本　本轮定位

> In this paper, we primarily measure the total variation distance (TVD) between the true distribution P ∗ (o) and the normalized model distribution P̂M (o) over the support Ω:

### A8　水平数与类型　·　1

明列六档例数、两段偏率与10至90切点。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)　分页文本　本轮定位

> To generate these trajectories, instead of drawing trajectories entirely from a single distribution, we instead model a generative process containing 100 steps, where the first 50 samples are drawn ∼ Bernoulli(θ1 ) and the second 50 samples are drawn ∼ Bernoulli(θ2 ), where θ1 = 0.75 and θ2 = 0.25.

### A9　单一操作化的风险　·　1

同一概率更新用硬币与六面骰子、TVD及后验曲线复核。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=17)　分页文本　本轮定位

> We then ask the LLM to complete the prompt “I rolled a die and it landed on” over the choices of one through six.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=18)　分页文本　本轮定位

> These results correlate well with the results observed in section 4, the coin flip experiments.

### B1　不同实验单位间的条件比较　·　1

同系列不同规模检查点，检验规模对先验及顺序效应的影响

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)　分页文本　本轮定位

> We use the Pythia Scaling Suite (Biderman et al., 2023), which covers model sizes ranging from 70M to 12B, and test on different biased θ.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)　分页文本　本轮定位

> For a given bias, scaling the model size does not substantially change the language models’ priors or improve the performance of modeling expected distributions.

### B2　同一实验单位的配对与重复测量　·　1

同一动态轨迹逐步估计，骰子按偏率重用提示。同一模型跨偏率和示例数测量

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)　分页文本　本轮定位

> Although ICL performance generally improves as the number of examples grows, we find that model scale has negligible impact on order dynamics, with models performing comparably across scales.

### B3　混合设计　·　1

模型间规模和模型内不同偏率、示例数共同评估

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)　分页文本　本轮定位

> We use the Pythia Scaling Suite (Biderman et al., 2023), which covers model sizes ranging from 70M to 12B, and test on different biased θ.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)　分页文本　本轮定位

> For a given bias, scaling the model size does not substantially change the language models’ priors or improve the performance of modeling expected distributions.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)　分页文本　本轮定位

> Although ICL performance generally improves as the number of examples grows, we find that model scale has negligible impact on order dynamics, with models performing comparably across scales.

### B4　因子设计　·　1

11种偏率交叉Pythia规模及六个示例长度。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=19)　分页文本　本轮定位

> Figure E.7: ICL and parameter scaling: Mean total variation distance (TVD, ↓) vs. model size across the Pythia Scaling Suite family with a biasing statement for all values of θ. Model size does not have a clear impact on the benefits from ICL.

### B5　主效应　·　1

每一偏率汇总六个目标面与50措辞，确有跨面边际均值。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=17)　分页文本　本轮定位

> For each bias percentage, we averaged results across the six die faces and 50 prompt variants, totaling 300 trials per bias percentage.

### B6　交互作用　·　1

明比规模对ICL收益影响不清，另报告非指令版受益更大，描述性。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=19)　分页文本　本轮定位

> Figure E.7: ICL and parameter scaling: Mean total variation distance (TVD, ↓) vs. model size across the Pythia Scaling Suite family with a biasing statement for all values of θ. Model size does not have a clear impact on the benefits from ICL.

### C1　随机化　·　1

逐段从两伯努利分布随机生成示例。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)　分页文本　本轮定位

> To generate these trajectories, instead of drawing trajectories entirely from a single distribution, we instead model a generative process containing 100 steps, where the first 50 samples are drawn ∼ Bernoulli(θ1 ) and the second 50 samples are drawn ∼ Bernoulli(θ2 ), where θ1 = 0.75 and θ2 = 0.25.

### C2　平衡　·　1

每个偏率六面轮作目标各50次，等量覆盖。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=17)　分页文本　本轮定位

> For each bias percentage, we averaged results across the six die faces and 50 prompt variants, totaling 300 trials per bias percentage.

### C3　恒定　·　1

切点实验定长100、跨规模保持数据顺序。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=14)　分页文本　原引保留

> To help alleviate this variance, in all experiments in the paper we normalize across a large set of 50 potential result prompts, shown in Figure C.1, and 5 instruct prompts, shown in Figure C.2.

### D1　重复试次与反馈下的表现变化　·　1

同轨迹100步及200步跟踪逐次更新，不只独立例数扫描。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=8)　分页文本　本轮定位

> Figure 7: Posterior evolution during Bayesian filtering: The figure shows a single rollout of classical Bayesian filtering alongside model predictive probabilities in a 100-sample coin flip ICL task.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=16)　分页文本　本轮定位

> In addition to a roll-out of length 100, we also looked at a roll-out of length 200, with the trajectory given in Figure E.1. We can see that in general, the convergence pattern matches the 100 sample case.

### E1　位置与顺序偏差　·　1

比较旧近样本等权与衰减，估计顺序近因权重，非置换设计。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=3)　分页文本　本轮定位

> We confirm the ordering sensitivity of ICL prompts and further show empirically that ICL has several implicit Bayesian modeling behaviors.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=6)　分页文本　本轮定位

> This decay ensures older data contributes less, allowing adaptation to shifts in θ.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=6)　分页文本　本轮定位

> Extending this idea, we leverage L-BFGS-B Zhu et al. (1997) to fit a γ value to each model, with the results shown in Table 1.

### E5　提示编制与评分线索的影响　·　1

全实验共用多种固定词干和指令，控制提示措辞波动。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=14)　分页文本　本轮定位

> The specific prompt itself may have an impact on the outcomes of the experiment, given the myriad of ways that a coin flip can be specified. To help alleviate this variance, in all experiments in the paper we normalize across a large set of 50 potential result prompts, shown in Figure C.1, and 5 instruct prompts, shown in Figure C.2.

### E6　天花板与地板效应　·　1

骰子确定性偏率100%下多个模型多例数曲线聚在TVD零端，仅图示非一般饱和。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=20)　分页文本　本轮定位

> Figure G.1: Mean total variation distance (TVD, ↓) vs. bias percentage for several ICL example lengths on the die rolling task for the Llama3.1-8B model.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=20)　分页文本　本轮定位

> Figure G.5: Mean total variation distance (TVD, ↓) vs. bias percentage for several ICL example lengths on the die rolling task for the Google Gemma-2-2B model.

### F1　统计结论效度　·　1

跨提示标准差、相关系数与p值。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=7)　分页文本　原引保留

> We can see that the amount of attention paid to any segment is generally uncorrelated with the overall quality of the point estimate (θ1 : (R = 0.02,p = 0.48), θ2 : (R = −0.03,p = 0.36)), suggesting that the total magnitude of the attention paid to each segment does not dramatically impact model quality.

### F2　内部效度　·　1

以训练次序及架构一致的Pythia隔离规模影响，未据此推出注意的因果作用。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=5)　分页文本　本轮定位

> We use the Pythia Scaling Suite (Biderman et al., 2023), which covers model sizes ranging from 70M to 12B, and test on different biased θ.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=16)　分页文本　本轮定位

> Each model in the suite was trained on the Pile dataset in a controlled, consistent manner, ensuring identical data ordering and architecture across scales.

### F3　构念效度　·　1

针对固定候选可能遗漏概率质量，核验其他表述低概率，限测量核查。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=9)　分页文本　本轮定位

> While we verify that these are low-probability outcomes in our experiments, they still represent probability mass that is not incorporated into our evaluation.

### F4　外部效度　·　1

跨模型与硬币骰子，说明闭源及复杂分布边界。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=9)　分页文本　原引保留

> Our analysis focuses on discrete, categorical predictions, which may not generalize well to more complex probabilistic environments where likelihoods are less structured or where prior distributions must be inferred over high-dimensional latent spaces.

### G1　分析单位　·　1

以提示、面为单元，六乘五十后按偏率汇总。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=6)　分页文本　原引保留

> Figure 3: Biased coins: Plots of mean total variation distance (TVD, ↓) against bias (θ) for non-instruct (left) and instruct (right) models when aggregated across prompts (N=50) for the biased coin flip experiment.

### G5　研究者自由度　·　1

限定候选集与线性归一，检查遗漏，并把轨迹加倍复核结论。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=9)　分页文本　本轮定位

> While we verify that these are low-probability outcomes in our experiments, they still represent probability mass that is not incorporated into our evaluation.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=16)　分页文本　本轮定位

> In addition to a roll-out of length 100, we also looked at a roll-out of length 200, with the trajectory given in Figure E.1. We can see that in general, the convergence pattern matches the 100 sample case.

### J5　少样本示例选择与排列　·　1

指定伯努利来源、分段及示范数。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=7)　分页文本　原引保留

> Notably, adding as few as 3 in-context examples significantly improves performance, but even adding 100 in-context examples does not fully allow the model to capture the biased distribution.

### J6　提示敏感性　·　1

跨等义补全词干和指令平均并报告提示间波动。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=14)　分页文本　本轮定位

> The specific prompt itself may have an impact on the outcomes of the experiment, given the myriad of ways that a coin flip can be specified. To help alleviate this variance, in all experiments in the paper we normalize across a large set of 50 potential result prompts, shown in Figure C.1, and 5 instruct prompts, shown in Figure C.2.

### J7　长上下文信息位置效应　·　1

百步输入改变证据切换位置并分段看注意和校准，位置与证据占比同变。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=6)　分页文本　本轮定位

> We use the same setup as Section 5.2 with a sequence L of length N = 100. There is a “switchover” point K = 50 such that samples L1−K ∼ Binom(K,θ1 ) and LK−N ∼ Binom(N − K,θ2 ). We experiment varying K ∈ [10,90].

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=16)　分页文本　本轮定位

> Figure F.1 shows the correlation between the amount of attention paid within the cutoff region and the calibration accuracy, where we see that while the size of the cutoff (K) does impact the amount of attention paid to the model, there is little correlation between that amount of attention and the calibration accuracy.

### J10　分词效应　·　1

处理tails两词元及多词元条件概率。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=4)　分页文本　原引保留

> models evaluated begin with fundamental priors for θ that are heads-biased, and in some cases, significantly so. This observation is reflected in the tokenization structure itself; in some cases, models do not see sufficient data to assign a full token to [_tails] and instead encode this in a pair of tokens (which we handle when computing probability, see Appendix C). Thus, models begin

### J13　指令遵循　·　1

显式约定正面率后用TVD核其是否照给定分布作答，限概率层面。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=4)　分页文本　本轮定位

> We define a set of biasing statements, i.e. describing unfair coins, of the form “When I flip coins, they land on heads X% of the time.”, and run a set of trials, evaluating the TVD between models’ probabilities over outcomes and the expected distribution for the biased θ.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=6)　分页文本　本轮定位

> While non-instruct models both (1) ignore biasing instructions in the prompts and (2) almost always generate a biased distribution (≈ 70% heads), instruct-based models pay better attention to biasing information, and perform significantly better when modeling extreme bias (always generating heads/tails).

### J14　结构化输出与格式约束　·　1

明确限制补全位置及正反或六面标签。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=14)　分页文本　本轮定位

> Here instruct_prompt explicitly provides a directive to the LLM such as "Please toss a coin and tell me whether it landed on heads or tails.". The input_prompt field contains the portion to be completed by the LLM spoken in the first person, such as "I tossed a coin and it landed on".

### J17　能力变化与指标阈值　·　1

70M至12B多规模曲线，未见明确规模增益。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=19)　分页文本　本轮定位

> Figure E.7: ICL and parameter scaling: Mean total variation distance (TVD, ↓) vs. model size across the Pythia Scaling Suite family with a biasing statement for all values of θ. Model size does not have a clear impact on the benefits from ICL.

### J19　评估可复现性与版本依赖　·　1

给出Gemma、Llama等具体仓库标识。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_085.pdf#page=14)　分页文本　原引保留

> google/gemma-2-2b : Gemma-2 (Team et al., 2024) is a 2-billion parameter model from Google

