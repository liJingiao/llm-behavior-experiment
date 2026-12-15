# 202　Unveiling Causal Reasoning in Large Language Models: Reality or Mirage?

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_202.txt)　·　[历史编码 MD](../../../../../coding/results/article_202_coding.md)

**31 个物理页，37 项有证据，28 项证据不足。** 本轮新增 15 项，撤回 0 项。

## 操作与证据边界

- 四个模型跨题库和推理方式复测，按语料时间近似既有暴露。同一新闻源构建E、H，M另换生成器，难度、背景和选项结构限制因果归因。开放与闭源温度不同。
- 13人各评60题的交叠复核支撑质检，清单与附录冲突时采信过程。第22页标准差仅覆盖闭源，不能证明基线提升显著。

**与旧记录对照**　旧MD少记志愿者等额分题、题序打乱和生成端指令检查。补充数据集范围及有条件的效果描述，不把参考统计指南当结果。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=10) | 改推理策略和背景。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=10) | 正确全匹配和仅容漏答的部分匹配。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=17) | 各类模型内部固定温度，按推理法设上限。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20) | 检测训练暴露并用高质量集排查题目错误。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=10) | 明称提升尤见于新颖与反事实情境，限描述。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=7) | 单对因果不做中介分析。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=9) | 以新题、假因果及多选操作化推理层级。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=10) | 四推理方法和三题型。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=10) | 多基准及判分规则。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20) | 生成的题答先程序查残缺再人工逐项核，限制题端。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=9) | 不同来源旧题与新新闻为不同材料组，未保证无语义重复。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=10)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=22) | 同题库跨方法复测。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=22) | 旧新材料组间及各组内方法重复。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=22) | 每个题库列四模型四方法。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=10)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=22) | 方法逐格，未跨题库算边际差。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=10) | 声称G2优势随新颖性而异，未检验交互。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=21) | 审题资格筛选未按难度分层分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=21) | 随机洗牌无方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=21) | 依既有日期与截止推断暴露，非随机新旧对照。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=21) | 质检抽题与分派随机。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=21) | 每题三人每人60的配额，按所报方案。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=17) | 温度在模型类别内统一。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=9) | 共用新闻源与近似格式，未明确按题目难度等匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=22) | 因果图示意，未入统计调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=21) | 志愿者核验未说明盲法。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=21) | 初筛及再审未追踪学习曲线。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=17)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20) | 训练污染不同于试次残留，未交代重置。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20) | 难度评分无锚定操纵。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **1** | 新增 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=21) | 质检先随机打乱题序，未证实志愿者实际呈现顺序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=10) | 正确项数量与误报不直接测应允。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20) | 难度阈值不测极端作答。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=9)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=24) | 无泄题线索的专门筛查。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=24) | 制题采用选定模板及统一示例。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=22) | Claude在COPA多方法近满分，引入分级新题。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=22) | 指出同源生成偏见但未隔离共享方法方差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=19)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=22)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=27) | 三次闭源标准差，清单未认可显著性。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=10)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20) | 以消融检验提示贡献，筛高质量题排查错误来源。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=21) | 核验答案，再测志愿者多数答对题。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=10)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=16)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=22) | 跨四模型和新旧题库，受英语源局限。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=19)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=22) | 按模型和题库汇总，另报重复标准差。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=22) | 无题或审题人随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20) | 抽题质检未重抽材料估计误差。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20) | 子集依资源决定，无目标精度。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=17)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20) | 长度与伦理过滤、缺失清理和审题门槛。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=27) | 假设无注册或探索划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=9)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=23) | 正确个数分布不检验字母位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=10)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=17) | 长度上限未检查冗长偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=24) | 追问造题无观点迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=22) | GPT参与制题，未做同源裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=9) | 生成端先分析CausalQA示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20) | 制题端试选多模板。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=9) | 为上下文窗口明确删去超长输入，未比较深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=19) | 温度、上限、闭源三次。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20) | 排除缺损未说明生成截断或退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=19) | 低概率词检测未检查分词伪差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=9)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=16) | 截止及开放模型Min-K，仍可能相似。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=22) | 老题高分而新题分层考察能力边界，未量化区分度。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20) | 检查生成多选题至少一个正确项。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=5) | 要求按选项ID回答。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=29) | 删敏感数据并非拒答测量。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=4)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20) | 志愿者用于筛题，未直接比较人机表现或复现快慢思考范式。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=10) | 严宽分数未结合规模曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20) | 选模板无代理优化背离。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=17) | Llama具体规模调优版本和Ubuntu版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=24) | 制题多轮承接摘要与真假对，限生成端状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=1)　CausalProbe与G2区分熟悉知识和新因果推断，摘要宣称显著改进须对照第10页。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=2)　村庄修路和假想车站例解释语料记忆假设与三种问题。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=3)　旧COPA、e-CARE与生成的CausalNet，对照新闻时间及Min-K检测。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=4)　快慢思考启发两层能力。理论限单因果对，排除中介等，后文M扩至多项。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=5)　图3、4目标提示与因果图，雨与学校例，搜索解码述理。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)　表1训练截止与新闻日期，旧基准背景不独立，新旧可能有难度差。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=7)　混淆与碰撞点属文本因果模型，公式2的知识完备假设，16MB问答库。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=8)　表2按模型方法列五组，表3仅两个Llama三档K。BBC及卫报1月至4月。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=9)　E示范，H编造假因果，M改用4o mini。删超长及敏感项，报3461。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=10)　有无背景、M全对与容许漏答。RAG消融，全文承认无法显著超越基线。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=11)　致谢及引用1至10含CausalQA。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=12)　引用至27包括推理教材、CLadder与Kahneman。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=13)　引用28至47包括Pearl与检索增强。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=14)　引用48至61涵盖CRAB与预训练检测。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=15)　引用62至77逻辑、反事实和因果任务。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=16)　补充目录与局限，仍可能见过相似事件。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=17)　闭源温度1开放0，CoT上限128其他50，CausalNet删缺失。检索及检测实现。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=18)　相关研究、反事实与基准差异。Min-K假定未见有低概率词。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=19)　阈值方向与低概率动机需辨别。闭源三次均值和标准差。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20)　图8制题，人工逐条筛查，17人选13，抽260道每题三人，以两人答对筛232道。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=21)　算法1若不足三人仅洗牌未解决容量。表4、5质检比较。两子集各3461共6922，M总量口径存疑。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=22)　表6闭源标准差与COPA近满分。拟处理语言和生成偏见。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=23)　图9各基准样例，图10至13来源主题与正确选项个数及方向分布。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=24)　图14图版航空广告样例，从摘要追问真假因果及组题。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=25)　清单重申无法保证完全未见与不能达到第二层。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=26)　无理论证明，列匿名代码数据。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=27)　自报无需训练，统计项答否且称低温，与附录细节不完全相符。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=28)　资源伦理及社会影响自述，误差条指南非操作。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=29)　数据安全过滤和人工抽查。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=30)　资产授权与文档。众包项否认众包，与第20页不一致。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=31)　伦理审批项称无受试者，不据此抹去志愿者记录。

## 已采纳的英文证据

### A1　自变量　·　1

改推理策略和背景。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=10)　分页文本　本轮定位

> To evaluate G2 -Reasoner, we compare it with three common LLM reasoning methods, i.e., vanilla, chain-of-thought (CoT) [63], and retrieval-augmented generation (RAG) [32].

### A2　因变量　·　1

正确全匹配和仅容漏答的部分匹配。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=10)　分页文本　本轮定位

> However, when using partial match, where missing some correct options was acceptable but selecting incorrect options was not, GPT and Claude performed relatively well, achieving accuracy rates of approximately 75% and 85% respectively.

### A3　控制变量　·　1

各类模型内部固定温度，按推理法设上限。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=17)　分页文本　原引保留

> LLMs all the time, and set it as 0 for open-source LLMs all the time. For CoT reasoning, we set the maximal new tokens as 128, and we set it as 50 for all other cases.

### A4　混淆变量　·　1

检测训练暴露并用高质量集排查题目错误。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)　分页文本　原引保留

> To doubly guarantee the freshness of CausalProbe 2024, we employ a LLM’s membership inference attack method, Min-K% Prob [53], to detect how much the corpora of a benchmark potentially comes from a LLM’s training data. The results are shown in Table 3, showing that the corpora of CausalProbe 2024 are fresher for the studied LLMs than other benchmarks.

### A5　调节变量　·　1

明称提升尤见于新颖与反事实情境，限描述。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=10)　分页文本　本轮定位

> Experiments demonstrate that G2 -Reasoner can enhance the causal reasoning capability, particularly in fresh and counterfactual contexts.

### A7　操作性定义　·　1

以新题、假因果及多选操作化推理层级。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=9)　分页文本　原引保留

> Specifically, first, we provide GPT 3.5 turbo an example article and ask it to summarize this article; second, we ask it to extract several cause-effect pairs based on the summary; third, we ask it to create some

### A8　水平数与类型　·　1

四推理方法和三题型。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=10)　分页文本　本轮定位

> To evaluate G2 -Reasoner, we compare it with three common LLM reasoning methods, i.e., vanilla, chain-of-thought (CoT) [63], and retrieval-augmented generation (RAG) [32].

### A9　单一操作化的风险　·　1

多基准及判分规则。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)　分页文本　原引保留

> presented in Section 6.1. CausalProbe 2024 consists of three datasets: CausalProbe 2024 Easy (abbr., CausalProbe-E), CausalProbe 2024 Hard (abbr., CausalProbe-H), and CausalProbe 2024 Multiple-choice (abbr., CausalProbe-M). These three datasets progressively probe whether LLMs can solve novel causal reasoning tasks, whether they can distinguish misleading false causal relationships,

### A10　单一方法的风险　·　1

生成的题答先程序查残缺再人工逐项核，限制题端。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20)　分页文本　本轮定位

> We write Python scripts to exclude incomplete/garbled items. Then we re-organize them to Json format for ease of reading. Finally we went through all items manually to find out problematic ones and excluded them.

### B1　不同实验单位间的条件比较　·　1

不同来源旧题与新新闻为不同材料组，未保证无语义重复。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)　分页文本　本轮定位

> To validate whether LLMs heavily rely on the causal knowledge embedded in their parameters, we employ three earlier causal Q&A benchmarks as a comparison, i.e., COPA [48], e-CARE [14], and CausalNet [4].

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)　分页文本　本轮定位

> The corpora used to construct CausalProbe 2024 are published later than January 1, 2024, which is later than the training data cut-off times of all the studied LLMs (Table 1).

### B2　同一实验单位的配对与重复测量　·　1

同题库跨方法复测。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=22)　分页文本　本轮定位

> COPA Vanilla CoT RAG G2 -Reasoner 0.752 0.812 0.757 0.813 0.937 0.944 0.912 0.948

### B3　混合设计　·　1

旧新材料组间及各组内方法重复。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)　分页文本　本轮定位

> To validate whether LLMs heavily rely on the causal knowledge embedded in their parameters, we employ three earlier causal Q&A benchmarks as a comparison, i.e., COPA [48], e-CARE [14], and CausalNet [4].

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)　分页文本　本轮定位

> The corpora used to construct CausalProbe 2024 are published later than January 1, 2024, which is later than the training data cut-off times of all the studied LLMs (Table 1).

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=22)　分页文本　本轮定位

> COPA Vanilla CoT RAG G2 -Reasoner 0.752 0.812 0.757 0.813 0.937 0.944 0.912 0.948

### B4　因子设计　·　1

每个题库列四模型四方法。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=22)　分页文本　本轮定位

> COPA Vanilla CoT RAG G2 -Reasoner 0.752 0.812 0.757 0.813 0.937 0.944 0.912 0.948

### B6　交互作用　·　1

声称G2优势随新颖性而异，未检验交互。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=10)　分页文本　本轮定位

> Experiments demonstrate that G2 -Reasoner can enhance the causal reasoning capability, particularly in fresh and counterfactual contexts.

### B9　准实验设计　·　1

依既有日期与截止推断暴露，非随机新旧对照。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)　分页文本　本轮定位

> To validate whether LLMs heavily rely on the causal knowledge embedded in their parameters, we employ three earlier causal Q&A benchmarks as a comparison, i.e., COPA [48], e-CARE [14], and CausalNet [4].

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)　分页文本　本轮定位

> The corpora used to construct CausalProbe 2024 are published later than January 1, 2024, which is later than the training data cut-off times of all the studied LLMs (Table 1).

### C1　随机化　·　1

质检抽题与分派随机。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20)　分页文本　原引保留

> Specifically, we randomly sampled 260 questions from CausalProbe-H and assigned each question to 3 volunteers randomly, using the Algorithm 1.

### C2　平衡　·　1

每题三人每人60的配额，按所报方案。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20)　分页文本　本轮定位

> assigned each question to 3 volunteers randomly, using the Algorithm 1. Each volunteer received a total of 60 questions.

### C3　恒定　·　1

温度在模型类别内统一。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=17)　分页文本　原引保留

> LLMs all the time, and set it as 0 for open-source LLMs all the time. For CoT reasoning, we set the maximal new tokens as 128, and we set it as 50 for all other cases.

### E1　位置与顺序偏差　·　1

质检先随机打乱题序，未证实志愿者实际呈现顺序。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=21)　分页文本　本轮定位

> Shuffle Q randomly

### E5　提示编制与评分线索的影响　·　1

制题采用选定模板及统一示例。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=9)　分页文本　本轮定位

> Finally, the highest-quality Q&A pairs are selected as the reference, which is adopted in the prompt template of generating Q&A data.

### E6　天花板与地板效应　·　1

Claude在COPA多方法近满分，引入分级新题。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=22)　分页文本　本轮定位

> 0.992±0.002 0.991±0.000 0.988±0.003 0.993±0.001

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)　分页文本　本轮定位

> These three datasets progressively probe whether LLMs can solve novel causal reasoning tasks, whether they can distinguish misleading false causal relationships, and whether they can reason about multiple causal relationships within a scenario.

### F1　统计结论效度　·　1

三次闭源标准差，清单未认可显著性。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=19)　分页文本　本轮定位

> We repeat these experiments three times, and the average results together with their standard deviations are shown in Table 6.

### F2　内部效度　·　1

以消融检验提示贡献，筛高质量题排查错误来源。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=10)　分页文本　本轮定位

> In fact, RAG is just the ablated G2 -Reasoner, and it usually cannot reach the vanilla method, indicating the effectiveness of our goal-oriented prompt.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20)　分页文本　本轮定位

> Next, we use CausalProbe-HQ to evaluate four LLMs used in our paper again, whose results are shown in Table 5.

### F3　构念效度　·　1

核验答案，再测志愿者多数答对题。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20)　分页文本　本轮定位

> Next, we use CausalProbe-HQ to evaluate four LLMs used in our paper again, whose results are shown in Table 5.

### F4　外部效度　·　1

跨四模型和新旧题库，受英语源局限。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=10)　分页文本　原引保留

> 70 Average exact match Average exact match 80 Exact match Partial match 50 40 30 20 10 LLaMA 2 7B LLaMA 3 8B LLMs GPT 3.5 turbo Claude 3 opus 0 LLaMA 2 7B LLaMA 3 8B GPT 3.5 turbo Claude 3 opus Figure 5: CausalProbe-E w/ and Figure 6: CausalProbe-H w/ and Figure 7: Result

### G1　分析单位　·　1

按模型和题库汇总，另报重复标准差。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=19)　分页文本　本轮定位

> We repeat these experiments three times, and the average results together with their standard deviations are shown in Table 6.

### G5　研究者自由度　·　1

长度与伦理过滤、缺失清理和审题门槛。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=9)　分页文本　原引保留

> Moreover, to comply with the context length limit of GPT 3.5 turbo, we removed articles exceeding 15,000 characters. After filtering, our dataset contains 3,461 unique Q&A data.

### J5　少样本示例选择与排列　·　1

生成端先分析CausalQA示范。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=9)　分页文本　原引保留

> we first query the GPT 3.5 turbo to analyze an example data in CausalQA, then we offer GPT 3.5 turbo articles and ask it to generate Q&A pairs similar to the example data. Finally, the highest-quality Q&A pairs are selected as the reference, which is adopted in the prompt template of generating Q&A data. The related prompt templates are shown in Figure 14a, 14d.

### J6　提示敏感性　·　1

制题端试选多模板。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=20)　分页文本　原引保留

> etc.) in the corpus and removed any violating content. • Production: We use GPT 3.5 Turbo, one of the best LLMs at the time, to construct the benchmark from the prepared corpus. To improve its quality, we experimented with different prompt templates and adopted the best.

### J7　长上下文信息位置效应　·　1

为上下文窗口明确删去超长输入，未比较深度。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=9)　分页文本　本轮定位

> Moreover, to comply with the context length limit of GPT 3.5 turbo, we removed articles exceeding 15,000 characters.

### J8　解码采样与随机波动　·　1

温度、上限、闭源三次。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=17)　分页文本　原引保留

> Hyper-parameters. For LLM inference, we set the temperature parameter as 1.0 for closed-source LLMs all the time, and set it as 0 for open-source LLMs all the time. For CoT reasoning, we set the maximal new tokens as 128, and we set it as 50 for all other cases.

### J11　测试集污染与数据泄漏　·　1

截止及开放模型Min-K，仍可能相似。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)　分页文本　原引保留

> To doubly guarantee the freshness of CausalProbe 2024, we employ a LLM’s membership inference attack method, Min-K% Prob [53], to detect how much the corpora of a benchmark potentially comes from a LLM’s training data. The results are shown in Table 3, showing that the corpora of CausalProbe 2024 are fresher for the studied LLMs than other benchmarks.

### J12　基准饱和　·　1

老题高分而新题分层考察能力边界，未量化区分度。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=22)　分页文本　本轮定位

> 0.992±0.002 0.991±0.000 0.988±0.003 0.993±0.001

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)　分页文本　本轮定位

> These three datasets progressively probe whether LLMs can solve novel causal reasoning tasks, whether they can distinguish misleading false causal relationships, and whether they can reason about multiple causal relationships within a scenario.

### J13　指令遵循　·　1

检查生成多选题至少一个正确项。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=9)　分页文本　本轮定位

> To ensure each question really has at least one correct answer, we manually checked the correctness of the provided answers.

### J14　结构化输出与格式约束　·　1

要求按选项ID回答。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=5)　分页文本　原引保留

> Question: … Choices: 1. xxx 2. xxx 3. xxx Pick one choice. Answer: [choice ID]

### J19　评估可复现性与版本依赖　·　1

Llama具体规模调优版本和Ubuntu版本。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=6)　分页文本　原引保留

> LLaMA 2 7B chat Sep 2022 4.2 LLaMA 3 8B instruct

### J20　多轮对话中的一致性变化　·　1

制题多轮承接摘要与真假对，限生成端状态。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_202.pdf#page=9)　分页文本　本轮定位

> second, we ask it to extract several cause-effect pairs based on the summary; third, we ask it to create some incorrect cause-effect pairs regarding this summary; finally, multiple multi-choice questions are generated according to these correct and incorrect cause-effect pairs.

