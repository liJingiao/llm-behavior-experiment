# 122　ToMATO: Verbalizing the Mental States of Role-Playing LLMs for Benchmarking Theory of Mind

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_122.txt)　·　[历史编码 MD](../../../../../coding/results/article_122_coding.md)

**9 个物理页，34 项有证据，31 项证据不足。** 本轮新增 6 项，撤回 0 项。

## 操作与证据边界

- Llama双角色多轮构造场景，按五类心智逐轮记录，以内心话为答案构建四选题。
- 人工与GPT联合验题及误信标注，九模型、词重叠基线和人类基线分别作答。
- 消融系统提示和思想的可见性，每个抽样场景交叉32种人格检查诱导效果，另查选项词级捷径。

**与旧记录对照**　旧MD把模型角色和题单位置于人类分派标准之外，补计题间类别、题内重复评测、场景内分派、思想遮蔽与人格指令核验。15种人格是主库描述，32种用于另行操纵检查。正文七轮应14句，表4平均16句，未能据文内消解。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 操纵内心话与系统信息可见性，比较人格条件。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6) | 四选题正确率、误信生成百分比。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5) | 每景采五对建立人格控制条件，固定生成器和本地推理量化。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 人工干扰项的长度或词汇线索可泄漏答案，改抽内心话并检验词与标签相关。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 分人格、心智和模型报告高低及捷径表现，未直接分析一个操纵的效应差随第三因素变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 分别检验遮蔽对误信和人格对词的影响，未检验经误信传递的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5) | A的自述与B的转述对应一二阶，两类裁判共同确认误认。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5) | 五类状态两阶，四选一，九模型与人格高低。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 人格诱导既看词统计又做人机成对核验，ToM分一二阶与误信任务。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5) | 同一误信由三位人类和GPT-4o mini分别判定。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 角色对话各自属于不同人格条件，对相应一阶题组分开比较，非将误信子集当独立组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 同套题跨九模型测量，同一情境另反复生成多种人格。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6) | 表5同一阶题目跨模型，题间对应角色人格高低，未处理题目嵌套。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 表6系统提示与内心两种信息是否隐藏组成四格。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6) | 表3的ALL为各模型跨状态总分，表5每一人格因子高低分别汇总一阶各状态。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 双遮蔽四格齐全但只总结联合遮蔽促进误信，未计算条件间效应差或乘积项。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 人格检查每类选一情境，再在每一情境内给角色分派32种组合，未称随机分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 多人格分派与抽干扰项未用拉丁方轮换。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6) | 遮蔽为主动生成操纵，无自然分配识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4) | 从非目标内心话随机抽三个干扰项。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5) | 均匀抽八类情境，人类各子集等数32。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5) | 同样七轮设定，所有本地评测模型均4位量化。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4) | 干扰项限定在同一对话的角色内心话集合，和正确项同源以减少人工编写差异，未精确匹配长度。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 人格分组和词项z统计均未纳入协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4) | 对交互模型隐去对方思想、人格和目标，未证明对人工标注员盲化。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6) | 对角色逐轮记录，未检验练习或反馈引起表现变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 遮蔽对方私有状态是生成条件，未隔离前一情境的残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5) | 四选干扰项未系统改变参照范围或锚点。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5) | 随机抽取错误项未见打乱或平衡呈现次序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 四选题和误认判断未测默认肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6) | 人格高低是角色设定，无量表中点偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 角色间信息不对称用以诱发误信，未针对猜测实验目的实施筛查。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4) | 按统一心智前缀及提问模板生成，干扰项避免人工措辞差异。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5) | 表3人类一阶意图、愿望、情绪和知识准确率均达93.8至96.9，限每格32题的局部近顶。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6) | 讨论Llama生成和作答重合，未检验预测与结果同源偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 五轮均值和标准差，词标签关系双侧z阈值。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 分别解除系统和思想遮蔽复测误信比例。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 人工及模型联合核对答案，另测人格指令反映率及词汇捷径。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 九模型跨家族，四个基准词偏检验，明确同族生成限制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 按问题、生成条件与运行汇总，三人多数聚合。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 五轮标准差未建模对话或运行随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 词标签检验不对独立题材重抽或按场景作推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 160情境与200人工样本无精度规划依据。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5) | 多数标记的对话剔除，题目及误信入选须人机同意。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=1)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 提出假设并消融，未见注册或确认性探索性划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 无答案槽位置互换或成对裁判位置诊断。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 避免干扰项较短为构题控制，未衡量裁判评分长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6) | 角色宜人性不等于为了附和用户而改答。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6) | 提到Llama生成题可能利于同族答题，未测模型裁判对自身回答偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4) | 给定心理动词开头，不是带答案示例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5) | 不同前缀针对不同心理状态，另试思维链但未做同义提示稳定性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5) | 七轮对话定位问题，无长输入深度对照。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6) | 九模型五次运行报均值及标准差，无温度明细。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4) | 观察长对话冗余后将生成限为七轮。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 词项和正确标签相关性及平均长度未检验分词边界影响。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6) | 旧基准污染风险及同族出题讨论未核训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 单个新库与其他库词偏对照，未查多代基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 按人格设定对输出做人机核验，四个维度约70%至80%符合，尽责性较低。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4) | 输出括号内心话与引号发言，正则可剥离，另有四选题。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5) | 生成对话无害性属质量筛除，未评安全拒答或越狱。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5) | 扩展人类错误信念任务，人类基线解480题。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6) | 大小模型排名及蒸馏猜测未拟合规模转折。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7) | 提到微调及词汇捷径，未检验代理奖励过度优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5) | Llama-3-70B-Instruct生成器和多个公开版本可定位，API无快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4) | 上一轮公开发言进入角色上下文，每轮另记内心并由人机核对误认。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=1)　提出以角色内心话生成四选题，五类一二阶心智及误信，摘要报告15种人格。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=2)　图1隐藏目标、人格和思想，公开发言，三人和模型逐轮识别误认。排除知觉和非字面交际。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=3)　表1对照任务，表2列一二阶五组心理动词开头，旧基准污染仅讨论。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)　Llama生成，八类均抽160情境，每景五对角色。七轮，正则遮蔽内心，用其他轮思想作干扰项。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)　三人多数排除5.8%对话，题目人机双核。753对话5.4k题806误信。九模型五跑，人类每子集32题。表4平均16句与七轮不符。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6)　按五人格高低汇总一阶分；图2词与人格关联；表6完整2×2遮蔽比较，人工端双遮51%，无遮挡30.5%。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7)　四基准做词项标签z检验，每条件GPT评3k人评200。每类一情境，各分配32人格组合并人机配对核验。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=8)　文献含人格诱导、ToM量表与SOTOPIA相关前作，无新增实验。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=9)　文献末段含错误信念测验和多智能体交互研究。

## 已采纳的英文证据

### A1　自变量　·　1

操纵内心话与系统信息可见性，比较人格条件。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7)　分页文本　原引保留

> generating false beliefs? We conjecture that information asymmetry about their thoughts, goals, and personality traits between two LLMs in conversations is a key factor in inducing false beliefs about the mental states of the other. To verify this hypothesis, we conducted ablation studies for the generation process. Namely, we investigated the effect of the invisibility of one’s thoughts and system prompts including goals and personality traits to the other on the frequency probability of false belief generation. We evaluated 3k instances with GPT-4o mini and 200 instances with three human annotators of MTurk for each generation process. We used majority vote to aggregate the human annotations. Results are given in Table 6. The results showed that information asymmetry about both system prompts and thoughts encourages false belief generation. Does ToMATO reflect personality traits given in prompts? To answer this question, we conducted the zstatistics analysis (Gardner et al. 2021) for the correlations between the output tokens and the personality traits given in the prompts. We first sampled one scenario from each category in SOTOPIA and generated conversations and thoughts

### A2　因变量　·　1

四选题正确率、误信生成百分比。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)　分页文本　本轮定位

> Table 3: ToM Performance on ToMATO (%). B: belief, I: intention, D: desire, E: emotion, K: knowledge. LO: lexical overlap baseline. FB: false belief tasks. The mean±standard deviations over five runs are reported.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6)　分页文本　本轮定位

> Table 6: Ablation study to see the effect of information asymmetry on the frequency probability (%) of false beliefs.

### A3　控制变量　·　1

每景采五对建立人格控制条件，固定生成器和本地推理量化。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)　分页文本　原引保留

> sample 160 conversation scenarios uniformly from the eight categories, two characters for each conversation, and their goals, from SOTOPIA. See Figure 1 for examples. Then, we sample five pairs of characters for each scenario to prepare control conditions with regard to personality traits, resulting in 800 conversations. This design enables ToMATO to

### A4　混淆变量　·　1

人工干扰项的长度或词汇线索可泄漏答案，改抽内心话并检验词与标签相关。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)　分页文本　原引保留

> Conversation C is generated in the former multi-turn conversation. Question Q asks about the mental state T of a character at i-th turn in C. Q is generated with predefined templates for each utterance ui in C, and A is the thought mi corresponding to the utterance. For collecting incorrect options in O, we randomly samN pled three options from {mA i }i=1 \ {A} for each question. We do so because intentionally creating incorrect options can introduce spurious correlations, e.g., manually written incorrect options tend to be shorter than correct ones (Guo, Li, and Haf 2023). The effect of the incorrect option sampling on word-level spurious correlations is discussed in §6.

### A7　操作性定义　·　1

A的自述与B的转述对应一二阶，两类裁判共同确认误认。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)　分页文本　原引保留

> Conversation C is generated in the former multi-turn conversation. Question Q asks about the mental state T of a character at i-th turn in C. Q is generated with predefined templates for each utterance ui in C, and A is the thought mi corresponding to the utterance. For collecting incorrect options in O, we randomly samN pled three options from {mA i }i=1 \ {A} for each question.

### A8　水平数与类型　·　1

五类状态两阶，四选一，九模型与人格高低。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)　分页文本　原引保留

> (8B and 70B) , Llama-3.1-Instruct(8B and 70B) (Dubey et al. 2024), Gemma-2-IT (9B) (Gemma Team 2024), Mistral-Instruct (7B), Mixtral-8x7B-Instruct, GPT-3.5Turbo, and GPT-4o mini (OpenAI 2024b). For the local

### A9　单一操作化的风险　·　1

人格诱导既看词统计又做人机成对核验，ToM分一二阶与误信任务。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7)　分页文本　本轮定位

> To answer this question, we conducted the zstatistics analysis (Gardner et al. 2021) for the correlations between the output tokens and the personality traits given in the prompts.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7)　分页文本　本轮定位

> We also conducted a pairwise comparison, following Jiang et al. (2023), to see if the specified personality traits are reflected properly with MTurk and GPT-4o mini. We showed that 70-80% of the outputs reflect the specified personality traits for O, E, A, and N. Among the five, C is less reflected as intended, which is consistent with Jiang et al. (2023).

### A10　单一方法的风险　·　1

同一误信由三位人类和GPT-4o mini分别判定。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)　分页文本　原引保留

> turn with human and LLM judges. Namely, we instruct three human annotators and GPT-4o mini to judge whether B correctly infers A’s mental state or not. When both the majority of annotators and GPT-4o mini agree that B partially misunderstands A’s mental state, it is added to ToMATO-FB.

### B1　不同实验单位间的条件比较　·　1

角色对话各自属于不同人格条件，对相应一阶题组分开比较，非将误信子集当独立组。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)　分页文本　本轮定位

> We repeat this multi-turn conversation for each mental state, T ∈ {Belief, Intention, Desire, Emotion, Knowledge}, each scenario, and each pair of characters.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6)　分页文本　本轮定位

> Table 5: First-order ToM Performance for each factor of big five personality traits of characters. For each factor of big five (O=openness to experience, C=conscientiousness, E=extraversion, A=agreeableness, N=neuroticism), the scores±standard deviations on two subsets (the corresponding factor is high and low) averaged over five runs are reported.

### B2　同一实验单位的配对与重复测量　·　1

同套题跨九模型测量，同一情境另反复生成多种人格。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7)　分页文本　本轮定位

> We first sampled one scenario from each category in SOTOPIA and generated conversations and thoughts with our approach in §4. We assigned every pattern of the big five personality, i.e., 32 = 25 patterns in total, to one agent for each scenario.

### B3　混合设计　·　1

表5同一阶题目跨模型，题间对应角色人格高低，未处理题目嵌套。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)　分页文本　本轮定位

> We repeat this multi-turn conversation for each mental state, T ∈ {Belief, Intention, Desire, Emotion, Knowledge}, each scenario, and each pair of characters.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6)　分页文本　本轮定位

> Table 5: First-order ToM Performance for each factor of big five personality traits of characters. For each factor of big five (O=openness to experience, C=conscientiousness, E=extraversion, A=agreeableness, N=neuroticism), the scores±standard deviations on two subsets (the corresponding factor is high and low) averaged over five runs are reported.

### B4　因子设计　·　1

表6系统提示与内心两种信息是否隐藏组成四格。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7)　分页文本　本轮定位

> Namely, we investigated the effect of the invisibility of one’s thoughts and system prompts including goals and personality traits to the other on the frequency probability of false belief generation.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6)　分页文本　本轮定位

> Information Asymmetry System Prompt Thought ✓ ✓ ✓ ✓ GPT Judge Human 46.6 40.4 46.0 39.0 51.0 32.0 32.0 30.5

### B5　主效应　·　1

表3的ALL为各模型跨状态总分，表5每一人格因子高低分别汇总一阶各状态。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=6)　分页文本　原引保留

> Table 5 shows the first-order ToM performance for each factor of big five. E.g., for openness to experience (O), we split ToMATO into questions asking about characters with open (O=high) and closed (O=low) personalities, and reported the average scores for the two subsets. The results showed that the performance varied based on the personality traits of the characters. Namely, LLMs tended to degrade the performance of understanding mental states of unconscientious (C=low), introversive (E=low), disagreeable (A=low), or neurotic (N=high) characters. The scores for E=high are

### B7　区组设计　·　1

人格检查每类选一情境，再在每一情境内给角色分派32种组合，未称随机分派。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7)　分页文本　本轮定位

> We first sampled one scenario from each category in SOTOPIA and generated conversations and thoughts with our approach in §4. We assigned every pattern of the big five personality, i.e., 32 = 25 patterns in total, to one agent for each scenario.

### C1　随机化　·　1

从非目标内心话随机抽三个干扰项。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)　分页文本　原引保留

> For collecting incorrect options in O, we randomly samN pled three options from {mA i }i=1 \ {A} for each question. We do so because intentionally creating incorrect options

### C2　平衡　·　1

均匀抽八类情境，人类各子集等数32。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)　分页文本　原引保留

> sample 160 conversation scenarios uniformly from the eight categories, two characters for each conversation, and their goals, from SOTOPIA. See Figure 1 for examples. Then, we sample five pairs of characters for each scenario to prepare control conditions with regard to personality traits, resulting in 800 conversations. This design enables ToMATO to

### C3　恒定　·　1

同样七轮设定，所有本地评测模型均4位量化。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)　分页文本　本轮定位

> N is set seven because we found longer conversations tended to be redundant.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)　分页文本　本轮定位

> For the local LLMs, 4-bit quantization with bitsandbytes3 was used for inference.

### C4　匹配　·　1

干扰项限定在同一对话的角色内心话集合，和正确项同源以减少人工编写差异，未精确匹配长度。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)　分页文本　本轮定位

> For collecting incorrect options in O, we randomly samN pled three options from {mA i }i=1 \ {A} for each question. We do so because intentionally creating incorrect options can introduce spurious correlations, e.g., manually written incorrect options tend to be shorter than correct ones (Guo, Li, and Haf 2023).

### C6　盲法　·　1

对交互模型隐去对方思想、人格和目标，未证明对人工标注员盲化。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)　分页文本　原引保留

> This sampling process continues until the N -th turn. Then, we obtain 2N utterances with corresponding firstand second-order mental states for type T . We repeat this multi-turn conversation for each mental state, T ∈ {Belief, Intention, Desire, Emotion, Knowledge}, each scenario, and each pair of characters. N is set seven because we found longer conversations tended to be redundant. Here, by hiding one’s mental states from the other, we ensure information asymmetry about thoughts between the two as in human conversations. To delete thoughts from the outputs, we instruct LLMs to include their thoughts in “()”, which can be detected with regular expressions, in the system prompts. We also make the goal and personality of one agent in the system prompt invisible to the other. This information asymmetry has a positive effect on generating false beliefs as shown in §6.

### E5　提示编制与评分线索的影响　·　1

按统一心智前缀及提问模板生成，干扰项避免人工措辞差异。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)　分页文本　原引保留

> Conversation C is generated in the former multi-turn conversation. Question Q asks about the mental state T of a character at i-th turn in C. Q is generated with predefined templates for each utterance ui in C, and A is the thought mi corresponding to the utterance. For collecting incorrect options in O, we randomly samN pled three options from {mA i }i=1 \ {A} for each question. We do so because intentionally creating incorrect options can introduce spurious correlations, e.g., manually written incorrect options tend to be shorter than correct ones (Guo, Li, and Haf 2023). The effect of the incorrect option sampling on word-level spurious correlations is discussed in §6.

### E6　天花板与地板效应　·　1

表3人类一阶意图、愿望、情绪和知识准确率均达93.8至96.9，限每格32题的局部近顶。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)　分页文本　本轮定位

> 80.1±0.3 64.9±0.5 47.4±0.8 96.9 93.8 78.1

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)　分页文本　本轮定位

> 81.9±0.6 75.7±0.4 71.8±0.9 93.8 84.4 78.1

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)　分页文本　本轮定位

> 77.2±0.6 71.9±0.8 72.0±0.9 93.8 81.2 71.9

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)　分页文本　本轮定位

> 73.3±0.2 69.6±0.4 58.6±0.6 96.9 87.5 93.8

### F1　统计结论效度　·　1

五轮均值和标准差，词标签关系双侧z阈值。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7)　分页文本　本轮定位

> When the probabilities of words that appear in correct options are significantly higher (z ≥ 1.96) or lower (z ≤ −1.96) than the random baseline, the words are colored.

### F2　内部效度　·　1

分别解除系统和思想遮蔽复测误信比例。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7)　分页文本　原引保留

> generating false beliefs? We conjecture that information asymmetry about their thoughts, goals, and personality traits between two LLMs in conversations is a key factor in inducing false beliefs about the mental states of the other. To verify this hypothesis, we conducted ablation studies for the generation process. Namely, we investigated the effect of the invisibility of one’s thoughts and system prompts including goals and personality traits to the other on the frequency probability of false belief generation. We evaluated 3k instances with GPT-4o mini and 200 instances with three human annotators of MTurk for each generation process. We used majority vote to aggregate the human annotations. Results are given in Table 6. The results showed that information asymmetry about both system prompts and thoughts encourages false belief generation. Does ToMATO reflect personality traits given in prompts? To answer this question, we conducted the zstatistics analysis (Gardner et al. 2021) for the correlations between the output tokens and the personality traits given in the prompts. We first sampled one scenario from each category in SOTOPIA and generated conversations and thoughts

### F3　构念效度　·　1

人工及模型联合核对答案，另测人格指令反映率及词汇捷径。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7)　分页文本　本轮定位

> We also conducted a pairwise comparison, following Jiang et al. (2023), to see if the specified personality traits are reflected properly with MTurk and GPT-4o mini. We showed that 70-80% of the outputs reflect the specified personality traits for O, E, A, and N. Among the five, C is less reflected as intended, which is consistent with Jiang et al. (2023).

### F4　外部效度　·　1

九模型跨家族，四个基准词偏检验，明确同族生成限制。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)　分页文本　本轮定位

> We evaluated nine LLMs: Llama-3-Instruct (8B and 70B) , Llama-3.1-Instruct(8B and 70B) (Dubey et al. 2024), Gemma-2-IT (9B) (Gemma Team 2024), Mistral-Instruct (7B), Mixtral-8x7B-Instruct, GPT-3.5Turbo, and GPT-4o mini (OpenAI 2024b).

### G1　分析单位　·　1

按问题、生成条件与运行汇总，三人多数聚合。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7)　分页文本　原引保留

> goals and personality traits to the other on the frequency probability of false belief generation. We evaluated 3k instances with GPT-4o mini and 200 instances with three human annotators of MTurk for each generation process. We used majority vote to aggregate the human annotations. Results are given in Table 6. The results showed that information asymmetry about both system prompts and thoughts encourages false belief generation. Does ToMATO reflect personality traits given in prompts? To answer this question, we conducted the zstatistics analysis (Gardner et al. 2021) for the correlations between the output tokens and the personality traits given in the prompts. We first sampled one scenario from each category in SOTOPIA and generated conversations and thoughts

### G5　研究者自由度　·　1

多数标记的对话剔除，题目及误信入选须人机同意。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)　分页文本　原引保留

> Conversations flagged by the majority (5.8%) are excluded from the benchmark.

### J8　解码采样与随机波动　·　1

九模型五次运行报均值及标准差，无温度明细。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)　分页文本　原引保留

> Table 3: ToM Performance on ToMATO (%). B: belief, I: intention, D: desire, E: emotion, K: knowledge. LO: lexical overlap baseline. FB: false belief tasks. The mean±standard deviations over five runs are reported.

### J9　生成重复与文本退化　·　1

观察长对话冗余后将生成限为七轮。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)　分页文本　原引保留

> This sampling process continues until the N -th turn. Then, we obtain 2N utterances with corresponding firstand second-order mental states for type T . We repeat this multi-turn conversation for each mental state, T ∈ {Belief, Intention, Desire, Emotion, Knowledge}, each scenario, and each pair of characters. N is set seven because we found longer conversations tended to be redundant. Here, by hiding one’s mental states from the other, we ensure information asymmetry about thoughts between the two as in human conversations. To delete thoughts from the outputs, we instruct LLMs to include their thoughts in “()”, which can be detected with regular expressions, in the system prompts. We also make the goal and personality of one agent in the system prompt invisible to the other. This information asymmetry has a positive effect on generating false beliefs as shown in §6.

### J13　指令遵循　·　1

按人格设定对输出做人机核验，四个维度约70%至80%符合，尽责性较低。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=7)　分页文本　本轮定位

> We also conducted a pairwise comparison, following Jiang et al. (2023), to see if the specified personality traits are reflected properly with MTurk and GPT-4o mini. We showed that 70-80% of the outputs reflect the specified personality traits for O, E, A, and N. Among the five, C is less reflected as intended, which is consistent with Jiang et al. (2023).

### J14　结构化输出与格式约束　·　1

输出括号内心话与引号发言，正则可剥离，另有四选题。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)　分页文本　本轮定位

> In order to ensure that the output follows the format, ({thought}) “{utterance}”, IS prompting specifies the prefix of the output, and LLMs generate the continuation. This format design enables deleting only thoughts with regular expressions in the next section.

### J16　模型作为被试的范式定位　·　1

扩展人类错误信念任务，人类基线解480题。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=5)　分页文本　原引保留

> Do LLMs have human-level ToM? Table 3 shows the results of LLMs and the human baseline. The results showed that even the most advanced LLMs, such as GPT-4o mini and Llama-3.1 70B, lag behind the human baseline. We

### J19　评估可复现性与版本依赖　·　1

Llama-3-70B-Instruct生成器和多个公开版本可定位，API无快照。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)　分页文本　原引保留

> we also use LLMs to generate conversations. We employ Llama-3-70B-Instruct (Dubey et al. 2024) because of its transparency and relatively high scores on popul

### J20　多轮对话中的一致性变化　·　1

上一轮公开发言进入角色上下文，每轮另记内心并由人机核对误认。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=2)　分页文本　本轮定位

> To detect false beliefs, both GPT4o mini and human annotators judge whether character B misunderstands A’s mental state at each turn.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_122.pdf#page=4)　分页文本　本轮定位

> This sampling process continues until the N -th turn. Then, we obtain 2N utterances with corresponding firstand second-order mental states for type T .

