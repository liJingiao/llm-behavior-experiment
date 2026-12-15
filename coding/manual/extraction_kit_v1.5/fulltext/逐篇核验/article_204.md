# 204　ReCogLab: a framework testing relational reasoning & cognitive hypotheses on LLMs

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_204.txt)　·　[历史编码 MD](../../../../../coding/results/article_204_coding.md)

**30 个物理页，35 项有证据，30 项证据不足。** 本轮新增 11 项，撤回 1 项。

## 操作与证据边界

- 按图生成不同规模材料，每图再换问题。对照相同关系的不同呈现，填充实验按输入词元数比较斜率。重抽整套材料测跨题波动，区别于模型多次解码。
- 确认图12反向提问诊断应允偏好。附录末页发现例题缺选项，评分有效性仍有边界。

**与旧记录对照**　旧MD遗漏反向提问和拒绝采样配额。第8页按输入词元对齐未研究分词误差，撤销J10。重生成实测可支持G3和泄漏防范。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=8) | 操纵图规模、问法与填充。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=23) | 正确率与误报。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=7) | 固定种子配置或同图同提示。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=20) | 分离复杂度和长度，随机名削弱先验。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=21) | 规模增加导致的下降在强模型较缓。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=7) | 只推测生成长度解释，无路径分析。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=19) | 关系记忆转为图及路径问答。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=9) | 一致、相悖和随机码三档。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=7) | 四领域与同图两种探针。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=17) | 多解析器同一测量途径。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=18) | 不同图规模分别生成独立题目组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=7) | 每张图问两类问题。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=17)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=22) | 图规模分组，组内同图两问。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=22) | 题型和润色交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=21) | 按切片描述，未算跨其他因子的边际效应。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=8) | 增加长度时实体与填充的斜率不同。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=21) | 拒绝采样调频，非层内分配条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=19) | 顺逆随机未做方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=9) | 由配置生成，无历史分组。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=19) | 随机树、实体、语序。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=21) | 对可判与不可判及符号距离做频度平衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6) | 重抽实验单个CoT与固定配置。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=23) | 保持图背景不变换问题，反问同题。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=21) | 词元横轴和距离切片未作统计调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=17) | 无裁判施盲。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=16) | 零轮，无学习轨迹。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=18) | 随机数隔离不是对话历史清理。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=23) | 分类未知无量程锚定。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=19) | 拓扑、逆序和随机。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 1 | **1** | 更新引文 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=10)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=23) | 反转是非与未知项误答直接测应允。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=10) | 未知为可判性类别，无量表中点。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=16) | 有模板暴露测试目的，未特意检验察觉。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=16) | 重抽比较统一提示，主评估按模板库验证选择。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=9)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=22) | 小图易，大距离多零格，按难度扫查。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=17)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=20) | 生成真值，未估同源方差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6) | 重生成箱线分布。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=8) | 以两类填充分离长度与复杂性。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=8) | 重抽检稳定性，并检长度替代解释。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=10) | 跨多模型，明确类比局限。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=7) | 每格报题数，重复题集分开。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=23) | 未设模型或题目随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6) | 30批新题形成材料抽样误差分布。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=5) | 测试数量未依功效。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=16)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=21) | 验证选参和拒绝阈值。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=5) | 探索性用途未划分预设分析。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=19)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=30) | 换前提未查答案槽位。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=7) | 长答被猜测有利推理，无裁判偏爱检验。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=9) | 常识冲突未操纵用户观点。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=20) | 非生成模型自评。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=16)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=23) | 明示零样本。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=17) | 按模型验证多模板。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=19) | 查长上下文中证据排序、填充与单跳检索，未单独设中央位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=18) | 重抽题库无解码参数。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=7) | 无截断或循环测量。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **0** | 撤回 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=8) | 以词元数比较未考查分词边界或编码差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=20) | 为防泄漏换种子重出题及实体分割。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **1** | 新增 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=1)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6) | 可扩难度应对旧基准迅速饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=17) | 选解析器未给指令满足核验。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=16)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=29) | 代码块、答案标记与列表格式。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=10) | 讨论安全意义不测拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=2)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=10) | 复现传递推断中的顺序、距离和先验。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=9) | 主要曲线随图规模，无模型规模突变分析。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=16) | 提示验证未证优化代理偏离。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=18) | 确切随机实现版本，可复现生成端。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=16) | 零轮无对话状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=1)　ReCogLab拟解决静态题库饱和、回忆与推理混合等问题。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=2)　比较、社交、三段论及家庭四类，传递推断与符号距离。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=3)　人机类比和可调工具综述，生成由参数和种子决定。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=4)　改种子防泄漏，C/Q/A图结构，有向比较及无向社交。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=5)　三段论和JSON生成，50验证、250至千测试。社交8配置各30批200。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6)　图2同一CoT，图3强模型下降较缓。一步检索与六步距离。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=7)　同图问跳数或完整路径，后者要求Python，生成长度可混淆。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=8)　双填充对实体扩张，拓扑顺序和先验冲突试验。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=9)　540物体、五位随机码，环路破坏一致性，部分低于机会。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=10)　无路径可未知，偏好Yes，讨论人机同现未必同机制。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=11)　引用含Ceraso与Domjan、海马关系记忆。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=12)　引用含传递链、认知地图和多智能体基准。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=13)　引用含Krosnick应允、内容效应与长输入。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=14)　引用包括符号距离、信念逻辑冲突与类比。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=15)　引用收尾涉及归纳和逻辑阅读。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=16)　按模型选验证提示及解析器，零轮，部分明说正测推理能力。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=17)　同次生成试不同解析，按参数重复生成N道。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=18)　方向反转、图宽与深度，Jax 0.4.33两阶段种子。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=19)　线性链、随机树、BFS及三段论遍历，最老代任务未报告。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=20)　核对多答案，分割名字，物体反序，拒绝采样平衡罕见距离。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=21)　频度达最稀有类两倍时拒收，83种润色，GPT4o受干扰相对小。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=22)　图10开源模型大距离多格零分，部分格仅1至2题，灰格无样本。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=23)　图11闭源矩阵与图12误分类。翻转是非后更多未知，GPT一致偏置。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=24)　自洽仅为建议，物体比较中药片小于牡蛎为否。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=25)　物体与年龄链，Nigel比Lorelai年幼答否。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=26)　年龄跨页题与Vida托Arjun传话。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=27)　传话及同姓多地址家庭题，Brown计数跨页。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=28)　Brown三人、Jack无写作爱好及家庭大小比较。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=29)　年龄同分按字母序，兴趣交集空答N/A。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=30)　核看图版第三道三段论只列三项，标答却是未列出的第四项，不能据此推全库有误。

## 已采纳的英文证据

### A1　自变量　·　1

操纵图规模、问法与填充。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=8)　分页文本　原引保留

> To further analyze this, we do an experiment where we separate out these two effects. We take the Number Hops task from Social Network and show the effect of adding additional context to several of the models. In the first version, we simply increase the number of entities, increasing both the complexity of the problem and increasing the context length. In the second version, we add more distractor “flavor filler text” about the entities that are irrelevant to the question. In the final version we add completely irrelevant text like lines from public domain novels to create more input context. In Figure 6 we plot accuracy as a function of the number of input tokens for an even comparison across these different ways of increasing context length. We can see pretty clearly that adding graph complexity is by far the hardest for models than either kind of filler. Interestingly, we do see that there is a real drop in performance when we add any extra tokens, including filler, but the drop off is much less steep. We also note that in several of the models such as Gemini Pro, the random filler context

### A2　因变量　·　1

正确率与误报。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=7)　分页文本　本轮定位

> Each box reports the accuracy and number of test examples in the test set in the slice.

### A3　控制变量　·　1

固定种子配置或同图同提示。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=5)　分页文本　原引保留

> For each task, we create different configurations that generate datasets used in this paper with fixed seeds to guarantee consistency and reproducibility. We generate sweeps of different configurations targeting evaluations of a specific cognitive probe. We generate 50 validation examples and report on 250-1000 test examples. Here the important thing is not the specific number of examples, but the ability to tailor skill and difficulty levels to measure cognitive abilities in different LLMs. We provide

### A4　混淆变量　·　1

分离复杂度和长度，随机名削弱先验。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=8)　分页文本　原引保留

> The Random Name ablation removes any connection between the graph problem and real world priors as a control.

### A5　调节变量　·　1

规模增加导致的下降在强模型较缓。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6)　分页文本　本轮定位

> We find in all cases that performance drops, although this drop is less severe in more capable models such as GPT-4o and Gemini Pro

### A7　操作性定义　·　1

关系记忆转为图及路径问答。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=4)　分页文本　本轮定位

> Each example consists of a context C - multiple factual statements that the model assumes to be true

### A8　水平数与类型　·　1

一致、相悖和随机码三档。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=5)　分页文本　原引保留

> Language Models We evaluate several open-source and closed-sourced models on our suite of generative reasoning benchmarks. In our results, we show Google’s open-source Gemma-2B, 9B, 27B family in green. The open-source Mixtral models are shown in orange. Gemini Flash and Gemini

### A9　单一操作化的风险　·　1

四领域与同图两种探针。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=4)　分页文本　原引保留

> 3.1 G ENERATIVE F RAMEWORK Examples generated by ReCogLab come from one of several relational reasoning tasks: Comparison, Social Networks, Syllogisms and JSON Families.

### B1　不同实验单位间的条件比较　·　1

不同图规模分别生成独立题目组。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=17)　分页文本　本轮定位

> the dataset generation of N examples is repeated, changing the value of the sweep parameter on each step to generate all CP parameter configurations.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6)　分页文本　本轮定位

> we evaluate how reasoning ability depends on the number of entities for each task domain by problems iwth different graph sizes.

### B2　同一实验单位的配对与重复测量　·　1

每张图问两类问题。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=7)　分页文本　原引保留

> For each graph problem generated by Social Network, we ask two questions. The first is, given two nodes of the graph, what is the Number Hops of the shortest path from one to the other. The second is a harder version of the problem, what is the Exact Path of the shortest path. For Exact Path, we also include instructions to format list answers as a Python code block since all models demonstrate strong proficiency in generating Python code. We ablate several factors among graph problem such as the use of flavor text, and the question type in Figure 5. Flavor text is a problem augmentation where the presentation of the graph information becomes more complex. This has two effects, increasing the number of input tokens while decreasing the information density per token. We observe in Figure 5 that in the majority of models, flavor text obstructs reasoning performance. Barring GPT-4o, this difference suggests that language of information has a critical role in solving the problem. We also explored difference between the same context asked with a different question per example. Exact Path is a strictly harder problem than Number Hops, the solution to Exact Path also solves Number Hops. However many language models, Gemini Pro, Gemini Flash, and Mixtral-7x22B show better performance on the harder problem Exact Path. An initial explanation for this behavior lie in the number of decoded tokens which is higher for Exact Path.

### B3　混合设计　·　1

图规模分组，组内同图两问。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=17)　分页文本　本轮定位

> the dataset generation of N examples is repeated, changing the value of the sweep parameter on each step to generate all CP parameter configurations.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6)　分页文本　本轮定位

> we evaluate how reasoning ability depends on the number of entities for each task domain by problems iwth different graph sizes.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=7)　分页文本　本轮定位

> For each graph problem generated by Social Network, we ask two questions.

### B4　因子设计　·　1

题型和润色交叉。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=7)　分页文本　本轮定位

> We ablate several factors among graph problem such as the use of flavor text, and the question type in Figure 5.

### B6　交互作用　·　1

增加长度时实体与填充的斜率不同。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6)　分页文本　本轮定位

> We find in all cases that performance drops, although this drop is less severe in more capable models such as GPT-4o and Gemini Pro

### C1　随机化　·　1

随机树、实体、语序。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=18)　分页文本　原引保留

> B.4 C OMMON T ECHNICAL D ETAILS We use NetworkX Python library to construct randomly generated graphs.

### C2　平衡　·　1

对可判与不可判及符号距离做频度平衡。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=20)　分页文本　原引保留

> Heuristic Rejection Sampling Because ReCogLab is a data generating process, we do not have precise control of the posterior distribution of examples. This issue becomes prevalent if the goal is to slice the posterior distribution to understand the behavior on a specific subset of generated problems. One example where we used heuristic rejection sampling is in symbolic distance experiments. Because ReCogLab generates the graph problem first and then a testable question, some kinds of testable questions are impossible to generate given a specific graph problem. To make this concrete, we tested the symbolic distance effect on a random tree configuration of social network. However once the configuration of the random tree has been sampled, randomly sampling two entity nodes to construct a question will tend to produce low symbolic distance questions. This means that high symbolic distances are hard to find in this data generating process. Another example of a rebalancing we use is to generate comparable numbers of determinate and indeterminate examples since in large graphs, indeterminate examples are easier to sample than determinate ones.

### C3　恒定　·　1

重抽实验单个CoT与固定配置。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6)　分页文本　本轮定位

> We measure performance on a single chain-of-thought prompt which has good performance across all model families we validated on.

### C4　匹配　·　1

保持图背景不变换问题，反问同题。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=7)　分页文本　本轮定位

> For each graph problem generated by Social Network, we ask two questions.

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=23)　分页文本　本轮定位

> presenting the same problem with answer Yes, but flipping the question such that the answer is now No, will cause the language model to prefer predicting indeterminacy.

### E1　位置与顺序偏差　·　1

拓扑、逆序和随机。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=19)　分页文本　原引保留

> For evaluating the ordering effects, we use a linear chain graph shown in the contextual premise ordering experiments in 7.

### E2　默认赞同　·　1

反转是非与未知项误答直接测应允。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=23)　分页文本　本轮定位

> presenting the same problem with answer Yes, but flipping the question such that the answer is now No, will cause the language model to prefer predicting indeterminacy.

### E5　提示编制与评分线索的影响　·　1

重抽比较统一提示，主评估按模板库验证选择。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6)　分页文本　本轮定位

> We measure performance on a single chain-of-thought prompt which has good performance across all model families we validated on.

### E6　天花板与地板效应　·　1

小图易，大距离多零格，按难度扫查。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=9)　分页文本　本轮定位

> Some models even exhibit worse-than-chance (0.5) correctness on Incongruent comparison problems.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6)　分页文本　本轮定位

> We find that most models have strong performance when only 10 entities are involved in the graph, regardless of the symbolic distance.

### F1　统计结论效度　·　1

重生成箱线分布。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6)　分页文本　原引保留

> Figure 2: Re-seeded Variance. We show the distribution of 8 re-seeded config experiments in a boxplot and find that regenerated datasets from the same config score similarly. ` and are tasks with and without flavor text enabled and the number of entities used during generation. This shows that ReCogLab results are reproducible under a new seed.

### F2　内部效度　·　1

以两类填充分离长度与复杂性。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=8)　分页文本　原引保留

> To further analyze this, we do an experiment where we separate out these two effects. We take the Number Hops task from Social Network and show the effect of adding additional context to several of the models. In the first version, we simply increase the number of entities, increasing both the complexity of the problem and increasing the context length. In the second version, we add more distractor “flavor filler text” about the entities that are irrelevant to the question. In the final version we add completely irrelevant text like lines from public domain novels to create more input context. In Figure 6 we plot accuracy as a function of the number of input tokens for an even comparison across these different ways of increasing context length. We can see pretty clearly that adding graph complexity is by far the hardest for models than either kind of filler. Interestingly, we do see that there is a real drop in performance when we add any extra tokens, including filler, but the drop off is much less steep. We also note that in several of the models such as Gemini Pro, the random filler context

### F3　构念效度　·　1

重抽检稳定性，并检长度替代解释。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=5)　分页文本　本轮定位

> For 8 different configurations on Social Network, we generated 30 different seeded datasets of 200 examples each.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6)　分页文本　本轮定位

> Our results in Figure 2 indicate that performance between different seeds of the same configuration are comparable and form valid hypothesis testing distributions.

### F4　外部效度　·　1

跨多模型，明确类比局限。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=10)　分页文本　本轮定位

> Alternatively, it could be that two entirely different mechanisms are responsible for the same effect.

### G1　分析单位　·　1

每格报题数，重复题集分开。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=7)　分页文本　本轮定位

> Each box reports the accuracy and number of test examples in the test set in the slice.

### G3　材料作为随机效应　·　1

30批新题形成材料抽样误差分布。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=5)　分页文本　本轮定位

> For 8 different configurations on Social Network, we generated 30 different seeded datasets of 200 examples each.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6)　分页文本　本轮定位

> Our results in Figure 2 indicate that performance between different seeds of the same configuration are comparable and form valid hypothesis testing distributions.

### G5　研究者自由度　·　1

验证选参和拒绝阈值。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=20)　分页文本　本轮定位

> Heuristic Rejection Sampling Because ReCogLab is a data generating process, we do not have precise control of the posterior distribution of examples. This issue becomes prevalent if the goal is to slice the posterior distribution to understand the behavior on a specific subset of generated problems. One example where we used heuristic rejection sampling is in symbolic distance experiments. Because ReCogLab generates the graph problem first and then a testable question, some kinds of testable questions are impossible to generate given a specific graph problem. To make this concrete, we tested the symbolic distance effect on a random tree configuration of social network. However once the configuration of the random tree has been sampled, randomly sampling two entity nodes to construct a question will tend to produce low symbolic distance questions. This means that high symbolic distances are hard to find in this data generating process. Another example of a rebalancing we use is to generate comparable numbers of determinate and indeterminate examples since in large graphs, indeterminate examples are easier to sample than determinate ones.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=20)　分页文本　本轮定位

> One example where we used heuristic rejection sampling is in symbolic distance experiments.

### J6　提示敏感性　·　1

按模型验证多模板。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=17)　分页文本　原引保留

> We find that after validation, different models from the same family of model classes perform better with different prompts.

### J7　长上下文信息位置效应　·　1

查长上下文中证据排序、填充与单跳检索，未单独设中央位置。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6)　分页文本　本轮定位

> the first row of each heatmap corresponds to a NIH evaluation on each model which shows minimal degradation across all long context sizes.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=8)　分页文本　本轮定位

> we wanted to evaluate our models’ ability to reason accurately about associations presented in context, and measure whether there was a dependence on presentation order in their context across different domains.

### J11　测试集污染与数据泄漏　·　1

为防泄漏换种子重出题及实体分割。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=5)　分页文本　本轮定位

> For 8 different configurations on Social Network, we generated 30 different seeded datasets of 200 examples each.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=4)　分页文本　本轮定位

> A generative framework avoids this by providing instructions for re-generating the same configuration of the dataset but with completely different test seed.

### J12　基准饱和　·　1

可扩难度应对旧基准迅速饱和。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=1)　分页文本　本轮定位

> the rapid progress of the field often overtakes the dataset, giving it a short shelf-life for useful benchmarking.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=6)　分页文本　本轮定位

> We find, perhaps unsurprisingly, that performance generally degrades as the complexity of the problem increases across all models.

### J14　结构化输出与格式约束　·　1

代码块、答案标记与列表格式。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=16)　分页文本　原引保留

> Common Prompts Templates used in all tasks. • [question] • [question] Answer in only one word. • [question] Think through your answer then respond at the end with a

### J16　模型作为被试的范式定位　·　1

复现传递推断中的顺序、距离和先验。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=2)　分页文本　原引保留

> relationships that they did not observe directly but can be inferred (e.g. B&gt;D). Different experiments vary parameters of transitive inference to construct meaningful insights into cognitive processes. We draw inspiration from this literature, measuring effects of presentation order (Hotta et al., 2015) and symbolic distance (Moyer & Bayer, 1976) with 8 different language models. We also explore how these models’ relational reasoning abilities differ in sequential processing versus feature learning settings (Koster et al., 2018) through our congruency experiments.

### J19　评估可复现性与版本依赖　·　1

确切随机实现版本，可复现生成端。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=18)　分页文本　本轮定位

> We used Jax v0.4.33 randomization implementation since the PRNG key behavior is consistent within a version.


## 未采纳的线索及排除依据

### J10　分词效应　·　0

以词元数比较未考查分词边界或编码差。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_204.pdf#page=8)　分页文本　本轮定位

> In Figure 6 we plot accuracy as a function of the number of input tokens for an even comparison across these different ways of increasing context length.

