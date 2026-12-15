# 105　Beyond Facts: Evaluating Intent Hallucination in Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_105.txt)　·　[历史编码 MD](../../../../../coding/results/article_105_coding.md)

**24 个物理页，30 项有证据，35 项证据不足。** 本轮新增 3 项，撤回 1 项。

## 操作与证据边界

- 构建多约束查询，按题目复杂度、话题及RAG缺项比较，跨多个模型。
- 自动逐条计约束分与全对率，与整体裁判及人评比对，做事实复核和替换裁判。
- 按任务聚合配对检验，另分解失败模式与调整评分权重。

**与旧记录对照**　旧MD漏记难度和随机缺项的题间比较、同题跨模型及交叉汇总；明确核验约束遵循。保留温度、难度定义和配对检验p值冲突，大小模型对比不计规模曲线。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6) | 调整约束数与缺项，比较模型和评分方法。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6) | 满分率、加权CS均值和Fact均有定义。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=15) | 正文统一温度0.3，但附录基线另写0，不能断言实际一致。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=16) | 怀疑生成与评分同源，以Claude更换裁判检验。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=21) | 更多约束与RAG难度另作描述，没有对同一处理跨水平差值作明确检验。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=4) | 隐含约束集为定义，未测遗漏中介输入和生成的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=5) | 从意图拆为约束，逐条满足与权重定义响应分。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=21) | 按四项分易难，另有任务、缺失输入类型及模型水平。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=17) | 多任务比较Perfect与CS，说明任务和模型覆盖局限。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=7) | 人工按同批答复评分，与自动方法作差。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=16)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=22) | 不同题分属互斥难度或随机删除一种必要信息的组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=17) | 同套题跨模型评测，同批回答由不同评分方式比较。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=22) | 以题为单位，缺项类型在题间，模型在题内。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=22) | 模型交叉话题、难度或缺项类型。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=17) | 表3固定模型任务后跨难度及主题聚合，模型差另跨任务平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=21) | 表4和表9有格间反向，作者未直接比较差异的差异。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=16) | 各主题取材有配额，无明确主题内分派缺失条件步骤。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=16) | 三篇文章没有拉丁方平衡。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=14) | 多款已有模型的基准比较无外生变化识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=16) | 随机移除RAG输入、抽取测试和人评样本、随机选写作约束。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=16) | 人评两类各500，报道四领域各50。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=16) | 正文固定温度且主评分权重固定，附录温度有异。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=16) | 按四类主题配额取报道，每一提示配同主题三篇。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=16) | 主题分表、流行度与难度绑定，未统计调整流行度。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=15)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=18) | 匿名收集评审者数据不等同于隐藏生成模型来源。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=15) | 重试只为获得评分一致，不追踪学习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=15) | 独立复核未交代清除上次会话状态。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=19) | 零至十分计分和优先级未操纵参照锚点。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=16) | 随机删一份材料，未平衡或测量呈现次序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=19) | 逐条是非判断未测无条件默认赞成。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=7) | 核密度比较人机分差，并非端点或中点反应风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=15)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=18) | 明示审查意图约束，未见遮蔽假说。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=15)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=18) | 评审者先读统一指引、按界面分解并逐条判断。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=22)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=24) | 缺失内容下Perfect多格为零，另有两裁判准确率逾97%，仅呈现端点集中。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=16) | 检验同源裁判偏好，没有测同源造成的自变量因变量虚假相关。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=17)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=23) | 跨任务配对t检验及裁判排名相关；表15部分p值与所报自由度不符。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=16) | 改用另一家族裁判检验同源评分能否解释排名，但子集也变了，排除力有限。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=15) | 对人工评分误差和事实自洽抽查实施验证。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=9) | 跨模型家族与任务，排除近期推理模型的边界明确。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=17) | 约束到答复到任务聚合，检验按六个任务均值。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=17) | 配对t检验没有问题或模型随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=17)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=23) | 配对仅用六个固定任务类别汇总值，未处理具体查询材料抽样变异。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=24) | 抽样量基于经费，没有精度或功效依据。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=16) | 基线两次不合则再试，事实复核五次取一致，另改权重。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=15) | IRB豁免与研究同意未提供注册或验证探索划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=20) | 单答分解评定，无候选顺序测试。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=19) | 字数约束违背不同于检验判分偏长。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=9) | 编造缺失内容未受用户立场操纵。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=16) | 更换GPT-4o裁判后比较排名以查偏向自家生成，非直接自选率。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=20) | 零样本，预检段示意缺材料时如何处理，并非给出实际示范问答组。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=15)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=20) | 不同评估流程和权重无等义重述稳定性试验。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=9) | 删除一项研究缺失识别，非截断长度或证据深度操作。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=15) | 给出温度、双次重试和五次独立核实，温度正文与附录不一。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=15) | 重试裁判打分不一致，不是处理文本重复退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=8) | 字母词数受限生成失误仅推测源自分词器，无切分分析。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=16) | 公开报道及生成题经过质量检查，无训练重叠筛查。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=24) | 高裁判准确率不能证明公开基准跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=20) | 逐项检查要求完成与否并统计违反类别。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=20) | 模板指定分组、START和X/Y。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=5) | 因材料缺失应拒答属于信息不足，不测安全边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=15) | 学生只作评分者，未与模型执行同一人类行为任务。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **0** | 撤回 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=14) | 大小版本对照及总体措辞，未拟合规模关系、阈值或追踪多尺度轨迹。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=16) | 比较指标和裁判，无直接优化代理再检验真实目标。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=14) | 列多款日期快照，7B别称实际指向8B。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=15)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=20) | 指示缺失则追问，未跟踪后续对话一致性。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=1)　界定意图幻觉为遗漏或误解，提出FAITH QA和加权约束分。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=2)　图1分别呈现忽略国别、误认材料齐全，概述意图与事实误差差别。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=3)　把问题分为必须、重要、可选原子约束，模型隐含约束集为概念定义。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=4)　先查齐备、拆出主体行动语境、分类，再对输出按约束二值评分。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=5)　加权满足比归一至十分，四任务共20068题，易难按4约束分，RAG随机删除必要输入。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)　七款模型、随机抽题和Perfect及均分；另随机1000答复两类各500人评，正文温度0.3。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=7)　表3跨难度主题聚合，表4按模型主题难度，部分硬题反升与正文笼统下降不符。MSE为0.50与4.72。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=8)　图4按类别独立算违反率，一答可违反多条。归因分词限制只是推测。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=9)　记录缺文章时编造与改题案例，并承认任务粒度、无推理模型及匿名采集。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=10)　书目含幻觉与Llama 3作者名录。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=11)　书目续列长上下文与RAG评测，不是本文深度操纵。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=12)　书目含GPT-4及多种幻觉检测工作，无新增任务。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=13)　书目结束，含自洽及检索噪声研究。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=14)　公开文章来源、模型许可与快照，文中LLaMA3-7B实际对应8B。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=15)　五名学生多数票、在线查证，基线两次不合重试且此处温度0，事实检查温度0.3独立五次、维基验证及抽检百例。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=16)　生成题经自动与人工复核；事实题将流行度和难度绑定，写作随机约束；按主题取50报道，换裁判500例排名相关.93，另改权重。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=17)　以六类任务为配对单位比较模型Perfect和CS，自由度5。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=18)　看图5原页，标注界面包含信息齐备预检、主体拆分、优先级和逐条是非。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=19)　表5裁判模板列约束、遗漏与误解，未直接显示正文提到的整数评分槽。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=20)　表6和7指定START起始、优先级分组及X/Y。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=21)　表8至9按难度主题计数并列故事诗歌结果；表中≤4与制题段小于3的写法不一致。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=22)　表10部分缺失类型Perfect多为0，表11分别统计未说明数量与编造；表头任务称谓和正文输入类型有错位，表12遗漏案例。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=23)　核表13编造与改题，表15第一对CS的t=2.9766、p=.0029与自由度5不符，双侧重算约.0309。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=24)　表16裁判准确率近满分，表17列测试集分配。表16为Claude-3.5，换裁判段写Claude-3，勿拼为同一设置。

## 已采纳的英文证据

### A1　自变量　·　1

调整约束数与缺项，比较模型和评分方法。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=5)　分页文本　原引保留

> We vary the difficulty of the task by adjusting the number of constraints.

### A2　因变量　·　1

满分率、加权CS均值和Fact均有定义。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)　分页文本　本轮定位

> We report (1) Perfect, indicating the rate of perfect responses (no hallucinated responses, C ONSTRAINT S CORE = 10), and (2) C ONSTRAINT S CORES (CS), the average score of all responses to provide a quantitative perspective.

### A3　控制变量　·　1

正文统一温度0.3，但附录基线另写0，不能断言实际一致。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)　分页文本　本轮定位

> For all baselines, we set the temperature τ = 0.3. For C ONSTRAINT S CORE, we use GPT-4o as the default model with temperature τ = 0.3 to generate and evaluate.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=15)　分页文本　本轮定位

> We performed a selfconsistency check for running 2 times. If the results do not match, rerun until the results match. The model setup follows Section 6, GPT-4o as the default model with temperature τ = 0 to generate and evaluate.

### A4　混淆变量　·　1

怀疑生成与评分同源，以Claude更换裁判检验。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=16)　分页文本　原引保留

> Evaluation bias testing across different judge models. We conducted additional analyses using Claude-3 as the base model for ConstraintScore evaluation on a smaller test set (500 examples) and compared performance trends with our original set. The performance patterns remain remarkably consistent, with a Pearson correlation of 0.93 between model rankings on both sets. This strong correlation suggests minimal bias from using GPT-4o for both generation and evaluation.

### A7　操作性定义　·　1

从意图拆为约束，逐条满足与权重定义响应分。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=4)　分页文本　原引保留

> For each intent constraint c ∈ C(q) and each response y, we define a binary satisfaction function Sϕ (c, y), parameterized with an LLM.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=3)　分页文本　原引保留

> To enable a fine-grained, query-centric evaluation, we introduce the notion of Intent Constraint—short statements that each express a single requirement the generation must address (see examples in Figure 2).

### A8　水平数与类型　·　1

按四项分易难，另有任务、缺失输入类型及模型水平。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=5)　分页文本　本轮定位

> Easy indicates constraint number ≤ 4, Hard indicates constraint number &gt; 4.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=5)　分页文本　本轮定位

> The LLM evaluates how well a human response aligns with an external article, using the query, response, and article as three required inputs. One of the inputs is randomly removed in each case.

### A9　单一操作化的风险　·　1

多任务比较Perfect与CS，说明任务和模型覆盖局限。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)　分页文本　本轮定位

> We report (1) Perfect, indicating the rate of perfect responses (no hallucinated responses, C ONSTRAINT S CORE = 10), and (2) C ONSTRAINT S CORES (CS), the average score of all responses to provide a quantitative perspective.

### A10　单一方法的风险　·　1

人工按同批答复评分，与自动方法作差。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)　分页文本　本轮定位

> We conduct a human evaluation to grade 1,000 randomly sampled responses. Specifically, we sample 1,000 prompt-response pairs from the Omission Dataset, with 500 from Fact QA and Creative Writing, respectively. The evaluation rubric for human annotators requires calculating the C ONSTRAINT S CORE based on how well the response addresses each of the decomposed intent constraints. Figure 3 shows the distribution of deviations from human scores for both the Baseline and C ONSTRAINT S CORE, using Kernel Density Estimation (KDE).

### B1　不同实验单位间的条件比较　·　1

不同题分属互斥难度或随机删除一种必要信息的组。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=5)　分页文本　本轮定位

> Easy indicates constraint number ≤ 4, Hard indicates constraint number &gt; 4.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=5)　分页文本　本轮定位

> The LLM evaluates how well a human response aligns with an external article, using the query, response, and article as three required inputs. One of the inputs is randomly removed in each case.

### B2　同一实验单位的配对与重复测量　·　1

同套题跨模型评测，同批回答由不同评分方式比较。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)　分页文本　本轮定位

> We conduct a human evaluation to grade 1,000 randomly sampled responses. Specifically, we sample 1,000 prompt-response pairs from the Omission Dataset, with 500 from Fact QA and Creative Writing, respectively. The evaluation rubric for human annotators requires calculating the C ONSTRAINT S CORE based on how well the response addresses each of the decomposed intent constraints. Figure 3 shows the distribution of deviations from human scores for both the Baseline and C ONSTRAINT S CORE, using Kernel Density Estimation (KDE).

### B3　混合设计　·　1

以题为单位，缺项类型在题间，模型在题内。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=5)　分页文本　本轮定位

> Easy indicates constraint number ≤ 4, Hard indicates constraint number &gt; 4.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=5)　分页文本　本轮定位

> The LLM evaluates how well a human response aligns with an external article, using the query, response, and article as three required inputs. One of the inputs is randomly removed in each case.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)　分页文本　本轮定位

> We evaluate LLMs on the test set (150 randomly sampled questions) of FAITH QA across every single category and difficulty due to monetary costs, while we encourage future research to leverage the extended version for enhanced evaluation.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=22)　分页文本　本轮定位

> Table 10: Results of Perfect (rate of hallucination-free generation). Reported on No Query (Query), No Response (Response), and No Article (Article) (higher is better).

### B4　因子设计　·　1

模型交叉话题、难度或缺项类型。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)　分页文本　本轮定位

> We evaluate LLMs on the test set (150 randomly sampled questions) of FAITH QA across every single category and difficulty due to monetary costs, while we encourage future research to leverage the extended version for enhanced evaluation.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=22)　分页文本　本轮定位

> Table 10: Results of Perfect (rate of hallucination-free generation). Reported on No Query (Query), No Response (Response), and No Article (Article) (higher is better).

### B5　主效应　·　1

表3固定模型任务后跨难度及主题聚合，模型差另跨任务平均。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=7)　分页文本　本轮定位

> Table 3: Overview results for FAITH QA. Metrics are reported on Perfect (rate of hallucination-free generation, higher the better) along with Constraint Scores (CS) (score of the generation, higher the better). Results are presented by aggregating across different difficulty and topic setups.

### C1　随机化　·　1

随机移除RAG输入、抽取测试和人评样本、随机选写作约束。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)　分页文本　原引保留

> We conduct a human evaluation to grade 1,000 randomly sampled responses.

### C2　平衡　·　1

人评两类各500，报道四领域各50。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=16)　分页文本　本轮定位

> We first curated a collection of 200 reports from publicly Accessible news websites, ensuring equal representation across four categories: culture, health, history, and technology (50 articles each). We then manually crafted taskspecific prompts for Response Evaluation and Content Analysis. Each prompt was paired with three RAG-retrieved reports on the same topic, which were integrated into the query to simulate realistic information retrieval and synthesis scenarios.

### C3　恒定　·　1

正文固定温度且主评分权重固定，附录温度有异。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)　分页文本　本轮定位

> For all baselines, we set the temperature τ = 0.3. For C ONSTRAINT S CORE, we use GPT-4o as the default model with temperature τ = 0.3 to generate and evaluate.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=15)　分页文本　本轮定位

> We performed a selfconsistency check for running 2 times. If the results do not match, rerun until the results match. The model setup follows Section 6, GPT-4o as the default model with temperature τ = 0 to generate and evaluate.

### C4　匹配　·　1

按四类主题配额取报道，每一提示配同主题三篇。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=16)　分页文本　本轮定位

> We first curated a collection of 200 reports from publicly Accessible news websites, ensuring equal representation across four categories: culture, health, history, and technology (50 articles each). We then manually crafted taskspecific prompts for Response Evaluation and Content Analysis. Each prompt was paired with three RAG-retrieved reports on the same topic, which were integrated into the query to simulate realistic information retrieval and synthesis scenarios.

### E5　提示编制与评分线索的影响　·　1

评审者先读统一指引、按界面分解并逐条判断。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)　分页文本　原引保留

> Specifically, we sample 1,000 prompt-response pairs from the Omission Dataset, with 500 from Fact QA and Creative Writing, respectively. The evaluation rubric for human annotators requires calculating the C ONSTRAINT S CORE based on how well the response addresses each of the decomposed intent constraints. Figure 3 shows the distribution of deviations from human scores for both the

### E6　天花板与地板效应　·　1

缺失内容下Perfect多格为零，另有两裁判准确率逾97%，仅呈现端点集中。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=22)　分页文本　本轮定位

> 0.20 0.07 0.00 0.00 0.27 0.33 0.00 0.13 0.27 0.07 0.47 0.60 0.40 0.07 0.20 0.07 0.00 0.00 0.20 0.20 0.00 0.13 0.53 0.07 0.00 0.20 0.27 0.00

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=22)　分页文本　本轮定位

> Table 10: Results of Perfect (rate of hallucination-free generation). Reported on No Query (Query), No Response (Response), and No Article (Article) (higher is better). LLMs struggle to notice the missing content.

### F1　统计结论效度　·　1

跨任务配对t检验及裁判排名相关；表15部分p值与所报自由度不符。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=17)　分页文本　本轮定位

> We conducted paired t-tests between all model pairs to statistically assess performance differences across our main result in Table 15. For each model pair, we compared both Perfect and CS across 6 diverse tasks (n=6, Fact QA, Creative Writing (Story), Creative Writing (Poem), Response Evaluation, Content Analysis (Relationship), Content Analysis (Summary)), calculating mean differences, t-statistics, degrees of freedom (df=5), and p-values.

### F2　内部效度　·　1

改用另一家族裁判检验同源评分能否解释排名，但子集也变了，排除力有限。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=16)　分页文本　原引保留

> Evaluation bias testing across different judge models. We conducted additional analyses using Claude-3 as the base model for ConstraintScore evaluation on a smaller test set (500 examples) and compared performance trends with our original set. The performance patterns remain remarkably consistent, with a Pearson correlation of 0.93 between model rankings on both sets. This strong correlation suggests minimal bias from using GPT-4o for both generation and evaluation.

### F3　构念效度　·　1

对人工评分误差和事实自洽抽查实施验证。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=7)　分页文本　本轮定位

> The MSE for C ONSTRAINT S CORE is 0.50, which is significantly lower than the Baseline’s MSE of 4.72. This result highlights that C ONSTRAINT S CORE outperforms the Baseline and aligns more closely with human judgment.

### F4　外部效度　·　1

跨模型家族与任务，排除近期推理模型的边界明确。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)　分页文本　本轮定位

> We evaluate LLMs on the test set (150 randomly sampled questions) of FAITH QA across every single category and difficulty due to monetary costs, while we encourage future research to leverage the extended version for enhanced evaluation.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=9)　分页文本　本轮定位

> Finally, we did not include any reasoning models (e.g., o1 series or deepseek-r1) due to their release date (there was only o1 three months ago, deepseek-r1 was not released until last month) and computational cost.

### G1　分析单位　·　1

约束到答复到任务聚合，检验按六个任务均值。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)　分页文本　本轮定位

> We report (1) Perfect, indicating the rate of perfect responses (no hallucinated responses, C ONSTRAINT S CORE = 10), and (2) C ONSTRAINT S CORES (CS), the average score of all responses to provide a quantitative perspective.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=17)　分页文本　本轮定位

> We conducted paired t-tests between all model pairs to statistically assess performance differences across our main result in Table 15. For each model pair, we compared both Perfect and CS across 6 diverse tasks (n=6, Fact QA, Creative Writing (Story), Creative Writing (Poem), Response Evaluation, Content Analysis (Relationship), Content Analysis (Summary)), calculating mean differences, t-statistics, degrees of freedom (df=5), and p-values.

### G5　研究者自由度　·　1

基线两次不合则再试，事实复核五次取一致，另改权重。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=15)　分页文本　本轮定位

> We performed a selfconsistency check for running 2 times. If the results do not match, rerun until the results match. The model setup follows Section 6, GPT-4o as the default model with temperature τ = 0 to generate and evaluate.

### J4　自我偏好　·　1

更换GPT-4o裁判后比较排名以查偏向自家生成，非直接自选率。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=16)　分页文本　原引保留

> Evaluation bias testing across different judge models. We conducted additional analyses using Claude-3 as the base model for ConstraintScore evaluation on a smaller test set (500 examples) and compared performance trends with our original set. The performance patterns remain remarkably consistent, with a Pearson correlation of 0.93 between model rankings on both sets. This strong correlation suggests minimal bias from using GPT-4o for both generation and evaluation.

### J8　解码采样与随机波动　·　1

给出温度、双次重试和五次独立核实，温度正文与附录不一。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=6)　分页文本　本轮定位

> For all baselines, we set the temperature τ = 0.3. For C ONSTRAINT S CORE, we use GPT-4o as the default model with temperature τ = 0.3 to generate and evaluate.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=15)　分页文本　本轮定位

> We performed a selfconsistency check for running 2 times. If the results do not match, rerun until the results match. The model setup follows Section 6, GPT-4o as the default model with temperature τ = 0 to generate and evaluate.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=15)　分页文本　本轮定位

> This check is performed five times independently, and the most consistent result is selected as the final output.

### J13　指令遵循　·　1

逐项检查要求完成与否并统计违反类别。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=4)　分页文本　原引保留

> 4.2 Intent Constraint Scoring Given the intent constraint set C(q) together with three subsets Cm (q), Ci (q), and Co (q), we evaluate the response’s adherence to intent constraints.

### J14　结构化输出与格式约束　·　1

模板指定分组、START和X/Y。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=20)　分页文本　原引保留

> levels - Calculate satisfaction ratio for each group - Format as ”[Priority Level]: X/Y” Output Format Final Listing: - Begin with ”START:” - List satisfaction ratios by priority groups - No additional content after the listing Table 7: Prompt Template for Intent Constraint Scoring.

### J19　评估可复现性与版本依赖　·　1

列多款日期快照，7B别称实际指向8B。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=14)　分页文本　本轮定位

> 7 gpt-4o-2024-05-13 Meta-Llama-3-70B-Instruct-Turbo 9 Meta-Llama-3-8B-Instruct-Turbo 10 claude-3-5-sonnet-20240620 11 claude-3-sonnet-20240229 12 Mistral-7B-Instruct-v0.3


## 未采纳的线索及排除依据

### J17　能力变化与指标阈值　·　0

大小版本对照及总体措辞，未拟合规模关系、阈值或追踪多尺度轨迹。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_105.pdf#page=7)　分页文本　本轮定位

> Table 4 illustrates this trend across models within the same family (e.g., GPT-4o vs GPT-4o-mini). Larger models consistently show a lower Factual Verifiable Hallucination Rate, which means it becomes more challenging to detect hallucinations through factual checks as model size grows—they tend to generate intent-hallucinated responses.

