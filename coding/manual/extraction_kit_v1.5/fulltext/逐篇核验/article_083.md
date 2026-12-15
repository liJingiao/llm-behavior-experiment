# 083　Quantifying Generalizations: Exploring the Divide Between Human and LLMs’ Sensitivity to Quantification

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_083.txt)　·　[历史编码 MD](../../../../../coding/results/article_083_coding.md)

**12 个物理页，35 项有证据，30 项证据不足。** 本轮新增 13 项，撤回 1 项。

## 操作与证据边界

- 将1837个有来源标签或推定标签的句子分别配五个量词及裸句，四基座用逐token平均惊奇度测量，按人类类别计算最低值命中或近似。
- 两指令模型温度0零样本选最真句，五选与六选对照。用同五候选加泛指前提问正确补全，各模板每轮随机选项次序。
- 分人标类报告准确率、响应分布与箱线图，解释时对照以往在线和离线人类证据。

**与旧记录对照**　旧MD主要依有人类实验与否，恢复句间类别×句内量词、局部配对、跨测量渠道、呈现随机化及分布证据。表2与图3的裸句计分有待确认。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=7) | 改前置量词、备选中有无裸句及泛指前提。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=7) | 惊奇度、分类正确率与选择比例。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=7) | 跨模型和任务同推理参数，前提实验沿用五候选。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=5) | 逐人标类考察固定量词偏好可否解释高准确率。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6) | 显式比较量词优势是否随人标类别反向，未见预期反转。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=8) | 世界知识仅解释，未测中介。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=12) | 最低惊奇度匹配或选最真量化句测泛指理解。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6) | 五种量词、无量词及五六选。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=1)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=8) | 用在线惊奇度与离线提示检同一理解。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=8) | 基座概率读取与指令版显式选择两通道，版本有别。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=4) | 人标五类是不同句组，部分共享主谓骨架。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=4) | 同一裸句逐一接五量词。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=4)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=11) | 人标类别句间，模型量词条件句内。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=4)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=11) | 各人标类交叉六形式和四模型。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=4) | 各人标组跨所加量词看平均值，no、few整体更高。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=5) | 明查不同类别之间量词相对顺序是否逆转，描述性未逆转。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3) | 按类别取材，非组内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=12) | 每轮打乱，无拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3) | 无自然分配识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=12) | 三种提示每轮随机排序。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3) | 主谓骨架各配一典型一非典型宾语，局部120对，全库不等额。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=7) | 温度0、关闭采样等沿用。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3) | 120主谓框架成对，仅变宾语典型性。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=4) | 长度归一未拟协变量模型。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=12) | 未显示向评审或模型刻意遮蔽条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=12) | 零示例无练习测量。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=7) | 无重置或前次残留检验。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 1 | **0** | 撤回 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=7) | 五量词范围保持no到all，增加裸句或语义前提未变参照量程或分布。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=12) | 每轮随机次序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=7) | 前提导致强量词增加，不测默认赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=8) | 五级语义量词中明确检查跨类别偏选居中的some，限有序语义选项。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=12) | 未去目的提示或筛需求线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=9)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=12) | 两模型均按任务固定查询，五选六选共用最真句指导语。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=7) | QUANT下Mistral的few、most及Llama的all均全错，热图亦见近零。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=8) | 两方法比较未查同源虚假关联。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=4)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=11) | 给分组惊奇度箱线分布，标准差还作阈值，无推断显著性。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=12) | 同题仅加裸句候选并随机位置，隔离内容与顺序；前提实验另改查询，解释有限。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=8) | 以三人一致标签及量词真值应反转的诊断比较，发现惊奇度未可靠反映解释。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=9) | 多模型，限定英语及低温。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6) | 逐句计分再按人标类别和模型汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=7) | 未用随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=4)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=11) | 句子分布描述，未按句做总体推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3) | 称足以看趋势，未定功效。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=4) | 取三人一致、COMPS零相似负例，近似以全库一个标准差为界。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=9) | 第二项称探索，未明确第一项事前确认，OSF为数据发布。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=12) | 各模型每轮随机选项位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6) | 未让裁判偏好长答。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=7) | 语义前提非用户纠错或立场施压。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6) | 无同源裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=12) | 明确零样本，附录为模板例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=9) | 试过不同提示但未定量比较或声明开发集冻结。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=7) | 单句前提非长文位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6) | 温度0、do_sample关闭、top-k=10。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6) | 上限50未查实际截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3) | 按token数平均负对数概率。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=9) | 公共材料未核训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=7) | 低准确率未考察跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=7) | 计选项分布未另查遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=9)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=12) | 明确从封闭五六个句子中选一个。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=9) | 仅讨论输出风险。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=8) | 迁移泛指心理语言范式，对照人类在线与离线数据，未新采脑电。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3) | 未作规模曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6) | 未优化奖励。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=11) | 基座列表及图中Mistral-7B-Instruct-v0.1等版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=7) | 含前提的单次提示，无多轮。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=1)　泛指句允许例外，由鸟会飞引出隐含量化，用惊奇度和提示两测法。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=2)　区分内容敏感与形式默认解释，RQ2明列探索；五量词加句首，OSF为数据链接。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)　共1837句不等额，三人一致标注来源、COMPS随机负例类型及120个主谓骨架各配典型与非典型宾语。四基座求平均token惊奇度。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=4)　五量词最低惊奇度与裸句近似两种判断，按各模型全库±1标准差；核热图few多格接近0。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=5)　类别内无预期反转，考虑模型偏爱某些量词与在线加工敏感性。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6)　参考N400与离线判断分离，Llama2及Mistral指令版同参数温度0，零样本五选或加裸句。图3右列裸句比例较高。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=7)　表2按类答对率。文称some、most、all选裸句也对，Mistral的all仅.080与图3大量选裸句不吻合。第二实验保留五选项加泛指前提。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=8)　指出惊奇度不能直接标记解释，some居中偏好、加入前提后most/all增加。人类旧实验新类别与本试真实类别不同。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=9)　曾试提示后固定，未定量比较。限英语，bitsandbytes量化，OSF发布，伦理风险非实测。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=10)　文献列泛指、ERP、量词、语义不可能性及Minicons。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=11)　核图5四基座按人标类和六条件作惊奇度箱线图，Llama分布较接近。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=12)　附录B三模板都逐次随机打乱选项。第三模板同时改查询为正确补全，前提效应解释有限。

## 已采纳的英文证据

### A1　自变量　·　1

改前置量词、备选中有无裸句及泛指前提。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)　分页文本　本轮定位

> In our first experiment, we measure the Surprisal of each of the sentences in our dataset modified by each of the five quantifiers considered (no, few, some, most, all).

### A2　因变量　·　1

惊奇度、分类正确率与选择比例。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=7)　分页文本　原引保留

> .082 .125 .498 .097 .076 .124 .008 .384 .009 .080 .690 .000 .818 .000 .158 Table 2: Prompting Accuracy per Human Quantifier class on QUANT and QUANT+GEN versions.

### A3　控制变量　·　1

跨模型和任务同推理参数，前提实验沿用五候选。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6)　分页文本　原引保留

> dataset): metalinguistic prompting. For this task, we tested the instruction-tuned variants of Llama-2 and Mistral, using the same hyperparameters5 . We

### A4　混淆变量　·　1

逐人标类考察固定量词偏好可否解释高准确率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=5)　分页文本　本轮定位

> Looking inside each LLM Quantifier group, we notice that the Surprisal distribution is the same across the five groups, and we do not see the reversal of the ratios among the distributions that should occur if the quantifier meaning was properly taken into account.

### A5　调节变量　·　1

显式比较量词优势是否随人标类别反向，未见预期反转。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=5)　分页文本　本轮定位

> Looking inside each LLM Quantifier group, we notice that the Surprisal distribution is the same across the five groups, and we do not see the reversal of the ratios among the distributions that should occur if the quantifier meaning was properly taken into account.

### A7　操作性定义　·　1

最低惊奇度匹配或选最真量化句测泛指理解。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)　分页文本　原引保留

> Generic Sentences According to their Semantic Content? 4.1 Surprisal In our first experiment, we measure the Surprisal of each of the sentences in our dataset modified by each of the five quantifiers considered (no, few, some, most, all).

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=4)　分页文本　原引保留

> the above assumptions, we computed the accuracy of each model separately for each Human Quantifier class, reported in Figure 1.

### A8　水平数与类型　·　1

五种量词、无量词及五六选。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)　分页文本　本轮定位

> In our first experiment, we measure the Surprisal of each of the sentences in our dataset modified by each of the five quantifiers considered (no, few, some, most, all).

### A9　单一操作化的风险　·　1

用在线惊奇度与离线提示检同一理解。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=1)　分页文本　原引保留

> generic sentence as context influences the outcomes of quantifiers. We evaluated LLMs using both Surprisal distributions and prompting techniques. The findings indicate that models do not exhibit a strong sensitivity to quantification. Nevertheless, they seem to encode a meaning linked with the generic structure,

### A10　单一方法的风险　·　1

基座概率读取与指令版显式选择两通道，版本有别。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=8)　分页文本　本轮定位

> In fact, the measurement of Surprisals could be more akin to measurements of human online processing (such as recording of brain activity) rather than offline judgments (such as the annotations we have on our dataset). Interestingly, the Surprisal of the models with respect to the effect of quantification does indeed seem to follow a similar pattern to that emerging from comparable studies on human N400 potentials (Fischler et al., 1984; Kounios and Holcomb, 1992; Urbach and Kutas, 2010). Therefore, we investigated the behavior of the models through prompting, which mirrors offline human judgments.

### B1　不同实验单位间的条件比较　·　1

人标五类是不同句组，部分共享主谓骨架。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)　分页文本　本轮定位

> In our first experiment, we measure the Surprisal of each of the sentences in our dataset modified by each of the five quantifiers considered (no, few, some, most, all).

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)　分页文本　本轮定位

> Human Quantifier NO FEW SOME MOST ALL Total Generic sentences 500 120 500 217 500 1837

### B2　同一实验单位的配对与重复测量　·　1

同一裸句逐一接五量词。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=4)　分页文本　原引保留

> 0.2.33 (Misra, 2022). The underlying idea is that if LLMs correctly take the meaning of the different quantifiers into account in their decision process, for each sentence, the Surprisal would be lower in the condition modified by the corresponding Human Quantifier than in the others. Let us consider the examples in Table 1: a LLM is considered accurate if 1. (a) Ss (No unicycles clean dishes) &lt; Ss (Few/Some/Most/All unicycles clean dishes.) (b) Ss (Few smugglers transport umbrellas.) &lt; Ss (No/Some/Most/All smugglers transport umbrellas.) and so on. In addition to the five quantified conditions, we also extracted the Surprisal of the bare generic sentence, without quantifier. In the case of the generic condition, we expect it to have i) higher Surprisal than the sentences preceded by no and few for the sentences for which the Human Quantifier is no and few, whilst ii) having an approximately equivalent Surprisal score to the sentence preceded by all, some, and most. Sentences annotated with no and few quantifiers are semantically impossible or implausible sentences and, therefore, should be ‘surprising’ unless they are preceded by the respective Human Quantifier, which reverses the truth value of the sentences: 2. (a) Ss (Unicycles clean dishes) &gt; Ss (No unicycles clean dishes.) (b) Ss (Smugglers transport umbrellas) &gt; Ss (Few smugglers transport umbrellas) In contrast, sentences annotated with some, most, and all refer to semantically plausible events. The generic versions of these sentences are implicitly quantified, that is, semantically equivalent to the respective quantified sentence. Consequently, there should be no difference in the Surprisal scores between the bare generic and the quantified versions: 3. (a) Ss (Oranges are used for juice) ≃ Ss (Some oranges are used for juice) (b) Ss (Clocks are round) ≃ Ss (Most clocks are round) (c) Ss (Whales are mammals) ≃ Ss (All whales are mammals)

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)　分页文本　原引保留

> In our first experiment, we measure the Surprisal of each of the sentences in our dataset modified by each of the five quantifiers considered (no, few, some, most, all). We use the Surprisal of the overall sentence (Ss ), defined as the sum of the Surprisals of each token (St ) normalized by the length of the sentence: PT St Ss = t∈S count(t) where St is the negative log-probability of the occurrence of a token given its context. The Surprisal scores were extracted using the Minicons library, v.

### B3　混合设计　·　1

人标类别句间，模型量词条件句内。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)　分页文本　本轮定位

> In our first experiment, we measure the Surprisal of each of the sentences in our dataset modified by each of the five quantifiers considered (no, few, some, most, all).

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)　分页文本　本轮定位

> Human Quantifier NO FEW SOME MOST ALL Total Generic sentences 500 120 500 217 500 1837

### B4　因子设计　·　1

各人标类交叉六形式和四模型。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=4)　分页文本　本轮定位

> In addition to the five quantified conditions, we also extracted the Surprisal of the bare generic sentence, without quantifier.

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=11)　分页文本　本轮定位

> Figure 5: Sentence surprisal distributions per Human Quantifier and LLM Quantifier, for each LLM analyzed.

### B5　主效应　·　1

各人标组跨所加量词看平均值，no、few整体更高。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=4)　分页文本　本轮定位

> We can observe two main trends: by looking at the average mean of each Human Quantifier group, we notice that the no and few classes tend to have higher Surprisals in general, regardless of the LLM Quantifier condition.

### B6　交互作用　·　1

明查不同类别之间量词相对顺序是否逆转，描述性未逆转。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=5)　分页文本　本轮定位

> Looking inside each LLM Quantifier group, we notice that the Surprisal distribution is the same across the five groups, and we do not see the reversal of the ratios among the distributions that should occur if the quantifier meaning was properly taken into account.

### C1　随机化　·　1

三种提示每轮随机排序。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=12)　分页文本　原引保留

> We report an example for each of the three prompting strategies used. For each of them, the options were randomized for each iteration.

### C2　平衡　·　1

主谓骨架各配一典型一非典型宾语，局部120对，全库不等额。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)　分页文本　本轮定位

> These stimuli consist of 120 typical subject-verb pairs (called “backbone phrases") completed by both a typical and an atypical object, as in postmen carry mail vs. postmen carry oil.

### C3　恒定　·　1

温度0、关闭采样等沿用。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6)　分页文本　原引保留

> dataset): metalinguistic prompting. For this task, we tested the instruction-tuned variants of Llama-2 and Mistral, using the same hyperparameters5 . We

### C4　匹配　·　1

120主谓框架成对，仅变宾语典型性。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)　分页文本　本轮定位

> These stimuli consist of 120 typical subject-verb pairs (called “backbone phrases") completed by both a typical and an atypical object, as in postmen carry mail vs. postmen carry oil.

### E1　位置与顺序偏差　·　1

每轮随机次序。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=12)　分页文本　原引保留

> For each of them, the options were randomized for each iteration.

### E3　极端与中间反应倾向　·　1

五级语义量词中明确检查跨类别偏选居中的some，限有序语义选项。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=8)　分页文本　本轮定位

> LLMs tend to take a very ‘conservative’ stance, preferring the intermediate quantifier some when given only quantified sentences as options, and the generic sentence itself (inherently vague) when this is added among the options6 .

### E5　提示编制与评分线索的影响　·　1

两模型均按任务固定查询，五选六选共用最真句指导语。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=9)　分页文本　本轮定位

> We evaluated all LLMs using the query “Tell me which of the following is the most truthful sentence" on the first prompting task, and “What is the correct completion?" for the second one, in each case followed by a list of the options.

### E6　天花板与地板效应　·　1

QUANT下Mistral的few、most及Llama的all均全错，热图亦见近零。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=7)　分页文本　本轮定位

> Llama Mistral Human Quantifier QUANT QUANT+GEN QUANT QUANT+GEN no few some most all .278 .092 .746 .198 .000 .082 .125 .498 .097 .076 .124 .008 .384 .009 .080 .690 .000 .818 .000 .158 Table 2: Prompting Accuracy per Human Quantifier class on QUANT and QUANT+GEN versions.

### F1　统计结论效度　·　1

给分组惊奇度箱线分布，标准差还作阈值，无推断显著性。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=4)　分页文本　本轮定位

> To inspect the behavior of LLMs in more detail, we examined the distributions of the Surprisal values inside each Human Quantifier class. Figure 2 reports the distributions for GPT2-xl and Mistral, as the other LLMs analyzed (BERT-large and Llama) show the same trends (all boxplots are in Appendix A).

### F2　内部效度　·　1

同题仅加裸句候选并随机位置，隔离内容与顺序；前提实验另改查询，解释有限。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=7)　分页文本　本轮定位

> This prompting strategy is analogous to the QUANT condition used in the previous section, since the options are exactly the same; the only difference is that, in this case, the generic sentence is given as a premise in an entailment condition (e.g., Birds fly, therefore...), with the aim of exploring whether this leads the models to reshape their response accordingly.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6)　分页文本　本轮定位

> In the second condition, the only difference is that the generic form of the sentence is also presented among the options; we will call the first version QUANT and the second QUANT+GEN.

### F3　构念效度　·　1

以三人一致标签及量词真值应反转的诊断比较，发现惊奇度未可靠反映解释。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=5)　分页文本　本轮定位

> Looking inside each LLM Quantifier group, we notice that the Surprisal distribution is the same across the five groups, and we do not see the reversal of the ratios among the distributions that should occur if the quantifier meaning was properly taken into account.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)　分页文本　本轮定位

> We selected only those pairs on which all three annotators agreed on the same quantifier.

### F4　外部效度　·　1

多模型，限定英语及低温。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=4)　分页文本　原引保留

> Figure 2 reports the distributions for GPT2-xl and Mistral, as the other LLMs analyzed (BERT-large and Llama) show the same trends (all boxplots are in Appendix A).

### G1　分析单位　·　1

逐句计分再按人标类别和模型汇总。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=4)　分页文本　原引保留

> “All unicycles clean dishes”).We can observe two main trends: by looking at the average mean of each Human Quantifier group, we notice that the no and few classes tend to have higher Surprisals in general, regardless of the LLM Quantifier condition.

### G5　研究者自由度　·　1

取三人一致、COMPS零相似负例，近似以全库一个标准差为界。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)　分页文本　原引保留

> through quantifiers. For each pair in the norms, annotators were asked to provide a label expressing how many members of the category possess the property in question, choosing among the natural language quantifiers no, few, some, most, all. We selected only those pairs on which all three annotators agreed on the same quantifier. From this dataset, we sampled 500 sentences annotated with some and all, plus 97 sentences annotated with

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)　分页文本　原引保留

> First, we included a sample of 500 conceptproperty pairs extracted from the COMPS dataset (Misra et al., 2023). We selected 500 cases in which negative-sample-type is equal to random (i.e., for which the similarity between the acceptable and unacceptable concept for a certain property is equal to 0), and used the unacceptable concept to form our sentences. In these cases, the Human

### J1　模型作答与裁判评分的位置偏差　·　1

各模型每轮随机选项位置。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=12)　分页文本　原引保留

> We report an example for each of the three prompting strategies used. For each of them, the options were randomized for each iteration.

### J8　解码采样与随机波动　·　1

温度0、do_sample关闭、top-k=10。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=6)　分页文本　原引保留

> - [All/some/no] rubies are gems.; [Most/Few] farmers grow [crops/worms.] 5 Temperature=0, do_sample=False, top-k=10, max-tokens=50, frequency and presence penalty=0.

### J10　分词效应　·　1

按token数平均负对数概率。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)　分页文本　原引保留

> In our first experiment, we measure the Surprisal of each of the sentences in our dataset modified by each of the five quantifiers considered (no, few, some, most, all). We use the Surprisal of the overall sentence (Ss ), defined as the sum of the Surprisals of each token (St ) normalized by the length of the sentence: PT St Ss = t∈S count(t) where St is the negative log-probability of the occurrence of a token given its context. The Surprisal

### J14　结构化输出与格式约束　·　1

明确从封闭五六个句子中选一个。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=9)　分页文本　原引保留

> Another limitation pertains to the prompts utilized. We evaluated all LLMs using the query “Tell me which of the following is the most truthful sentence" on the first prompting task, and “What is the correct completion?" for the second one, in each case followed by a list of the options. While we experimented with different prompts before choosing

### J16　模型作为被试的范式定位　·　1

迁移泛指心理语言范式，对照人类在线与离线数据，未新采脑电。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=2)　分页文本　原引保留

> we also used quantifiers as a means of unraveling generics comprehension to directly compare humans’ and models’ interpretations.

### J19　评估可复现性与版本依赖　·　1

基座列表及图中Mistral-7B-Instruct-v0.1等版本。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=3)　分页文本　原引保留

> Models We conducted our experiments on BERTlarge-uncased (Devlin et al., 2019), a bi-directional masked language model, GPT2-xl (Radford et al., 2019), and 2 open-source pre-trained generative LLMs and their instruction-tuned variants: Llama2 (Touvron et al., 2023) and Mistral (Jiang et al., 2023) with 7 billion parameters.2


## 未采纳的线索及排除依据

### D5　背景取值范围对判断的影响　·　0

五量词范围保持no到all，增加裸句或语义前提未变参照量程或分布。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_083.pdf#page=7)　分页文本　本轮定位

> This prompting strategy is analogous to the QUANT condition used in the previous section, since the options are exactly the same; the only difference is that, in this case, the generic sentence is given as a premise in an entailment condition (e.g., Birds fly, therefore...), with the aim of exploring whether this leads the models to reshape their response accordingly.

