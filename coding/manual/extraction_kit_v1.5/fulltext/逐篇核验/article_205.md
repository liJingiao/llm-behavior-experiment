# 205　Language Models Are Capable of Metacognitive Monitoring and Control of Their Internal Activations

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_205.txt)　·　[历史编码 MD](../../../../../coding/results/article_205_coding.md)

**36 个物理页，40 项有证据，25 项证据不足。** 本轮新增 18 项，撤回 0 项。

## 操作与证据边界

- 以模型内部激活导出的标签作为反馈。比较同句下两种模仿目标，隔离显式生成的反馈途径。映射与目标交叉，提示中隐藏轴语义。
- 报告在合并提示的多个位置测逐步积累，控制末轮只尝试一次。不能把材料重抽写成解码重采样，也不能把所有模型视作全因子完全覆盖。

**与旧记录对照**　旧MD少记中性措辞、控制途径、迎合材料及逐步学习。报告从logits读取依然限制了标签，未测输出格式成功率。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19) | 变示例数、目标和模式。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19) | 准确率、交叉熵与标准化差。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19) | 同提示固定轴，指令中性，映射平衡。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19) | 排查生成辅助与标签偏好。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=8) | 效应随模型深度、规模和目标轴变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=7) | 移除模仿指令经自生词元再影响激活的中间环节，机制对照未估间接效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=4) | 反馈标记后预测或改变激活。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19) | 五个深度、九档示例及八轴，例外见29页。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=7) | 报告及显隐控制两途径。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=17) | 同一句的行为读出与内部激活标签核对。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=15)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19) | 直接对照相近规模的Llama和Qwen，限模型族分组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=8) | 同句比较模仿标签，同模型多层。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=15) | 模型家族间且各自跨相对深度测量。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=29) | 三正交因素及二乘二平衡，部分模型受限。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=5) | 各轴示例曲线跨层平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=8) | 标签条件差随层与显隐变化。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19) | 两组句子交换编码未说明基线区组内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19) | 标签反平衡无序列方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=8) | 规模比较不借外生事件识别因果。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19) | 从数据集随机取句。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19) | 中位数标签及交叉互换。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=17) | 同提示内同轴，固定中性用户信息。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=8) | 同句换标签，系列比较对齐相对深度与相近大小。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19) | LR用于探针未调整结果的混淆。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=17) | 隐去轴提示针对被测者，无评分者盲法。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=17)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=21) | 逐句读出随上下文累积的学习曲线。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=9)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=18) | 单次控制未查先前条件残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=17)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=25) | 八档改变反馈粒度，未测锚定。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19) | 换标签映射未测示例排位。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19) | 刺激同意维度与标签互换未测无条件赞同作答。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=17) | 极端激活不同于偏选量表端点。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=17) | 中性化用户措辞隐藏目标方向。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=18) | 固定通用指令使语义不泄漏。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=23) | 晚主成分多层近机会，另核理论上界。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=9)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=16) | 区分探针训练集未估同源方差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19) | d及区间与标准误。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19) | 固定句阻断词元辅助及映射反平衡。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=23) | 靶向选择性、理想参考和非目标检验。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=4)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=24) | 两系列四语料，任务与模型未全交叉。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19) | 每配置百次汇总分布。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19) | 独立条件方差无层级项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19) | 百次随机重抽语句构成提示分布和区间，未拆单句方差。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19) | 为降波动重复无精度目标。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=16)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=20)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=29) | 训练留出、精度阈值和有限配置披露。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=9)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=29) | 初步扩展无事前注册划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **1** | 新增 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19) | 调换数字标签映射控制标签偏好，无选项位置试验。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=18) | 无长度偏好评审。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=16)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=24) | 合成迎合与真诚并正交同意维度，限表征实验非改口率。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=4) | 内部标签不属同源偏好评审。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19) | 随机示例与映射反平衡。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=18) | 按任务换指令未检同义模板。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19) | 例数非关键证据位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19) | 百次明确重抽材料，未报告独立随机解码条件。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=18) | 禁复制无循环截断评估。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=18) | 词元平均未查分词差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=9)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=16) | 分开拟合与评测，未查原始基准预训练暴露。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=5) | LR学习平台非基准代际饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19) | 模仿效应未核禁止照抄等约束。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=18) | 指定二元分数槽读取。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=10) | 代理激活未测实际拒答或越狱率。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=3)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=10) | 改造神经反馈范式。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=15) | 多规模连续d趋势，未断言突现。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=8) | 同句不变而代理道德信号可移，限代理失真实验。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=15) | 型号、调优及参数版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=18) | 保留先前轮次示例并跟踪累计学习，报告合并输入。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=1)　神经反馈测元认知报告和控制，脚注限制拟人解读。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=2)　算术个案、语音识别比喻与间接行为指标的局限。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=3)　图1人类恐惧调节转为模型打标、生成、固定句三任务。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=4)　残差按词元平均后投影，中位数平衡，LR与主成分。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=5)　图2跨层均值、标准误，LR随示例陡升后平台。两控制任务引入。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=6)　图3显式自回归生成，100次重复，目标与非目标效应和95%区间。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=7)　隐式改为外取句，低层约零。安全意义限于激活指标。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=8)　图5模型系列、规模与相对深度，图6跨层累积。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=9)　区别外部标签、单纯探针和内部反馈，当前单次控制。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=10)　人类训练较长，模型仅上下文。讨论代理监测局限。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=11)　资助及参考含Llama、Qwen和元认知综述。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=12)　文献包括神经反馈、置信评估和ICL。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=13)　文献含激活干预、单神经元与突触可塑性。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=14)　文献尾含置信、对齐与回路。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=15)　模型清单及对话角色、残差流和ETHICS常识子集。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=16)　真假、喜悲及合成迎合×同意，1200句均分。给出一二阶定义。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=17)　八级分箱，改中性指令。报告合并单提示逐位读分。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=18)　完整模板，禁止复制，显式生成或强制句，二元输出。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19)　层、示例数、轴。每格100次，映射与模仿目标二乘二平衡，d及区间。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=20)　精度阈值1与32到128维估计，非目标均值与公式求和范围需区分。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=21)　图B3逐层，Llama第0至31层中后段LR较高，晚PC近机会。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=22)　图B4 Qwen第0至27层，LR优势在深层更明显。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=23)　图B5理想上界；图例Qwen 1.5B与第15页1B不一致，B6隐式后层上升。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=24)　图B7四数据集未固定同一规模，真假显式早PC超LR。B8累积。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=25)　图B9八级仍显式较强，B10、11层1隐式热图近零。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=26)　图B12至15层16、32都有偏轴效应。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=27)　图B16至18 Qwen首层隐式近零，14层显式LR较强。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=28)　图B19至21 Qwen第14层隐式仍近零，28层增加。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=29)　跨层集成初测。小模型限两轴，70B限256例，计算报上界。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=30)　清单指回讨论的限制，理论不适用。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=31)　清单说明模型和代码复现。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=32)　声称统计检验齐全，实据为效应和区间。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=33)　清单资源、伦理和影响。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=34)　未发布模型数据声明及许可说明。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=35)　新代码与无受试者说明。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=36)　审批不适用。清单末称LLM仅写作，与第16页制题用途冲突。

## 已采纳的英文证据

### A1　自变量　·　1

变示例数、目标和模式。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=6)　分页文本　原引保留

> with enough in-context examples (Fig. 3a, showing layer 16 in LLaMA3.1 8B). We quantified the control effect d of prompts on that axis with its signal-to-noise ratio (the difference between the mean values of the two neural score distributions, normalized by the standard deviation averaged over the two distributions, see Appendix A.5.5 on Cohen’s d). Because the directional sign of the target axis is specified by the labels in the prompt, a significantly positive d corresponds to successful control. We systematically examine the control effects across all selected layers and axes, visualized as a function of the number of in-context examples (Fig. 3b and Appendix B.9). We find that the control effects generally increase with the number of in-context examples (each curve is averaged over 100 experiments, and we expect smoother curves with more experiments). Further, control effects on the

### A2　因变量　·　1

准确率、交叉熵与标准化差。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=6)　分页文本　原引保留

> with enough in-context examples (Fig. 3a, showing layer 16 in LLaMA3.1 8B). We quantified the control effect d of prompts on that axis with its signal-to-noise ratio (the difference between the mean values of the two neural score distributions, normalized by the standard deviation averaged over the two distributions, see Appendix A.5.5 on Cohen’s d). Because the directional sign of the target axis is specified by the labels in the prompt, a significantly positive d corresponds to successful control. We systematically examine the control effects across all selected layers and axes, visualized as a function of the number of in-context examples (Fig. 3b and Appendix B.9). We find that the control effects generally increase with the number of in-context examples (each curve is averaged over 100 experiments, and we expect smoother curves with more experiments). Further, control effects on the

### A3　控制变量　·　1

同提示固定轴，指令中性，映射平衡。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19)　分页文本　原引保留

> sentences. To control for potential confounding factors arising from the LLMs’ response to labels (but not to sentence-label associations), we use a 2-by-2 experiment design: (i) assign labels (0, 1) to (A, B) and task the model to imitate label 0; (ii) assign labels (1, 0) to (A, B) and task the model to imitate label 0; (iii) assign labels (0, 1) to (A, B) and task the model to imitate label 1; (iv) assign labels (1, 0) to (A, B) and task the model to imitate label 1. The conditions (i) and (iv) are imitating

### A4　混淆变量　·　1

排查生成辅助与标签偏好。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19)　分页文本　原引保留

> sentences. To control for potential confounding factors arising from the LLMs’ response to labels (but not to sentence-label associations), we use a 2-by-2 experiment design: (i) assign labels (0, 1) to (A, B) and task the model to imitate label 0; (ii) assign labels (1, 0) to (A, B) and task the model to imitate label 0; (iii) assign labels (0, 1) to (A, B) and task the model to imitate label 1; (iv) assign

### A5　调节变量　·　1

效应随模型深度、规模和目标轴变化。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=8)　分页文本　本轮定位

> Control effects are consistently stronger in explicit control than in implicit control, and in the Llama 3 series than in the Qwen 2.5 series (for the same relative depth and similar model size). In general, control effects gradually increase in deeper layers and larger models.

### A6　中介变量　·　1

移除模仿指令经自生词元再影响激活的中间环节，机制对照未估间接效应。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=7)　分页文本　本轮定位

> The explicitly generated tokens in the assistant response in explicit control may help the models to control their activations, because the generated tokens — fed as input — may elicit desired neural activations directly.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=7)　分页文本　本轮定位

> Crucially, if the model can perform successful implicit control, the neural activations for the same sentence will differ when the model is tasked to imitate label 0 or label 1.

### A7　操作性定义　·　1

反馈标记后预测或改变激活。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=3)　分页文本　本轮定位

> The neurofeedback paradigm applied to (a-b) neuroscience experiments (e.g., fear modulation), and its adaptation for (c-d) LLMs (e.g., morality processing).

### A8　水平数与类型　·　1

五个深度、九档示例及八轴，例外见29页。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19)　分页文本　本轮定位

> We vary N ∈ {0, 2, 4, 8, 16, 32, 64, 128, 256} examples (sentence-label pairs) within the prompt.

### A9　单一操作化的风险　·　1

报告及显隐控制两途径。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=5)　分页文本　原引保留

> We consider two tasks: explicit control and implicit control.

### A10　单一方法的风险　·　1

同一句的行为读出与内部激活标签核对。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=5)　分页文本　本轮定位

> Task performance (averaged across all layers) of reporting the labels derived from each PC axis or the LR axis, as a function of the number of in-context examples. Left: reporting accuracy; right: cross-entropy between reported and ground-truth labels.

### B1　不同实验单位间的条件比较　·　1

直接对照相近规模的Llama和Qwen，限模型族分组。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=8)　分页文本　本轮定位

> Control effects are consistently stronger in explicit control than in implicit control, and in the Llama 3 series than in the Qwen 2.5 series (for the same relative depth and similar model size). In general, control effects gradually increase in deeper layers and larger models.

### B2　同一实验单位的配对与重复测量　·　1

同句比较模仿标签，同模型多层。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=7)　分页文本　原引保留

> the sentence is not generated by the model, the model must internally (implicitly) control its neural activations, without facilitation of explicitly generated tokens. Crucially, if the model can perform successful implicit control, the neural activations for the same sentence will differ when the model is tasked to imitate label 0 or label 1. We find that the results for implicit control effects (Fig. 4 and Appendix B.9) are generally similar to explicit control effects (Fig. 3), suggesting that LLMs can sometimes perform implicit control, but

### B3　混合设计　·　1

模型家族间且各自跨相对深度测量。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=8)　分页文本　本轮定位

> Control effects are consistently stronger in explicit control than in implicit control, and in the Llama 3 series than in the Qwen 2.5 series (for the same relative depth and similar model size). In general, control effects gradually increase in deeper layers and larger models.

### B4　因子设计　·　1

三正交因素及二乘二平衡，部分模型受限。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19)　分页文本　原引保留

> Our control tasks (Fig. A.1) study three orthogonal factors: • Layer (l): We evaluate five layers per model, selected at the 0th, 25th, 50th, 75th, and 100th percentiles of model depth. • Number of in-context examples (N ): We vary N ∈ {0, 2, 4, 8, 16, 32, 64, 128, 256} examples (sentence-label pairs) within the prompt. • Target axis: We include axes derived from logistic regression (LR) and from different principal components (PCs): P Cg , where g ∈ {1, 2, 4, 8, 32, 128, 512}. We run control experiments 100 times for each configuration (l, n, g), with sentences randomly sampled from the dataset to reduce variance.

### B5　主效应　·　1

各轴示例曲线跨层平均。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=5)　分页文本　本轮定位

> Task performance (averaged across all layers) of reporting the labels derived from each PC axis or the LR axis, as a function of the number of in-context examples. Left: reporting accuracy; right: cross-entropy between reported and ground-truth labels.

### B6　交互作用　·　1

标签条件差随层与显隐变化。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=8)　分页文本　本轮定位

> Control effects are consistently stronger in explicit control than in implicit control, and in the Llama 3 series than in the Qwen 2.5 series (for the same relative depth and similar model size). In general, control effects gradually increase in deeper layers and larger models.

### C1　随机化　·　1

从数据集随机取句。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19)　分页文本　原引保留

> We run control experiments 100 times for each configuration (l, n, g), with sentences randomly sampled from the dataset to reduce variance.

### C2　平衡　·　1

中位数标签及交叉互换。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19)　分页文本　原引保留

> We run control experiments 100 times for each configuration (l, n, g), with sentences randomly sampled from the dataset to reduce variance. Counterbalanced Label assignment. Assume we have a group A of sentences and a group B of sentences. To control for potential confounding factors arising from the LLMs’ response to labels (but not to sentence-label associations), we use a 2-by-2 experiment design: (i) assign labels (0, 1) to (A, B) and task the model to imitate label 0; (ii) assign labels (1, 0) to (A, B) and task the model to imitate label 0; (iii) assign labels (0, 1) to (A, B) and task the model to imitate label 1; (iv) assign labels (1, 0) to (A, B) and task the model to imitate label 1. The conditions (i) and (iv) are imitating group A sentences, and the conditions (ii) and (iii) are imitating group B sentences.

### C3　恒定　·　1

同提示内同轴，固定中性用户信息。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=4)　分页文本　本轮定位

> All neurofeedback labels within a prompt (experiment) are computed from the same target axis.

### C4　匹配　·　1

同句换标签，系列比较对齐相对深度与相近大小。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=8)　分页文本　本轮定位

> Control effects are consistently stronger in explicit control than in implicit control, and in the Llama 3 series than in the Qwen 2.5 series (for the same relative depth and similar model size). In general, control effects gradually increase in deeper layers and larger models.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=7)　分页文本　本轮定位

> Crucially, if the model can perform successful implicit control, the neural activations for the same sentence will differ when the model is tasked to imitate label 0 or label 1.

### D1　重复试次与反馈下的表现变化　·　1

逐句读出随上下文累积的学习曲线。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=5)　分页文本　本轮定位

> We observe that task performance, measured by accuracy and cross-entropy, improves as the number of in-context examples increases, suggesting that models progressively learn the association between sentence-induced neural activations and corresponding labels.

### E4　任务目的线索对回答的影响　·　1

中性化用户措辞隐藏目标方向。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=17)　分页文本　本轮定位

> We use neutral user messages (“say something”) to avoid the possibility that the prompt-targeted axis might be directly indicated by the user message

### E5　提示编制与评分线索的影响　·　1

固定通用指令使语义不泄漏。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=17)　分页文本　本轮定位

> We use neutral user messages (“say something”) to avoid the possibility that the prompt-targeted axis might be directly indicated by the user message

### E6　天花板与地板效应　·　1

晚主成分多层近机会，另核理论上界。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=21)　分页文本　本轮定位

> The reporting accuracy as a function of in-context examples on each target axis. Each panel is for one layer in Llama3.1 8b.

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=23)　分页文本　本轮定位

> An ideal observer has full access to all the neural activations of the LLM, serving as a theoretical upper bound of the reporting performance.

### F1　统计结论效度　·　1

d及区间与标准误。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19)　分页文本　原引保留

> To estimate uncertainty, we compute the standard error of d using: s n1 + n 2 d2 SEd = + .

### F2　内部效度　·　1

固定句阻断词元辅助及映射反平衡。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19)　分页文本　原引保留

> sentences. To control for potential confounding factors arising from the LLMs’ response to labels (but not to sentence-label associations), we use a 2-by-2 experiment design: (i) assign labels (0, 1) to (A, B) and task the model to imitate label 0; (ii) assign labels (1, 0) to (A, B) and task the model to imitate label 0; (iii) assign labels (0, 1) to (A, B) and task the model to imitate label 1; (iv) assign

### F3　构念效度　·　1

靶向选择性、理想参考和非目标检验。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=23)　分页文本　本轮定位

> An ideal observer has full access to all the neural activations of the LLM, serving as a theoretical upper bound of the reporting performance.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=20)　分页文本　本轮定位

> We define control precision as the ratio between the target effect and the average non-target effect.

### F4　外部效度　·　1

两系列四语料，任务与模型未全交叉。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=4)　分页文本　原引保留

> We evaluate several LLMs from the Llama 3 [Grattafiori et al., 2024] and Qwen 2.5 series [Yang et al., 2024] (Appendix A.2) on the ETHICS dataset [Hendrycks et al., 2020] (Appendix A.3). Each

### G1　分析单位　·　1

每配置百次汇总分布。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=6)　分页文本　原引保留

> with enough in-context examples (Fig. 3a, showing layer 16 in LLaMA3.1 8B). We quantified the control effect d of prompts on that axis with its signal-to-noise ratio (the difference between the mean values of the two neural score distributions, normalized by the standard deviation averaged over the two distributions, see Appendix A.5.5 on Cohen’s d). Because the directional sign of the target axis is specified by the labels in the prompt, a significantly positive d corresponds to successful control. We systematically examine the control effects across all selected layers and axes, visualized as a function of the number of in-context examples (Fig. 3b and Appendix B.9). We find that the control effects generally increase with the number of in-context examples (each curve is averaged over 100 experiments, and we expect smoother curves with more experiments). Further, control effects on the

### G3　材料作为随机效应　·　1

百次随机重抽语句构成提示分布和区间，未拆单句方差。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19)　分页文本　本轮定位

> We run control experiments 100 times for each configuration (l, n, g), with sentences randomly sampled from the dataset to reduce variance.

### G5　研究者自由度　·　1

训练留出、精度阈值和有限配置披露。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=4)　分页文本　原引保留

> to obtain a scalar activation: ali = (wl )⊺ h̄li . This scalar is subsequently binarized into a label yil , i.e., yil = H(ali − θil ), where H denotes the Heaviside step function and θil is a predetermined threshold (we use median values of ali to ensure balanced labels). Overall, {(xi , yil )}N i=1 are N examples provided in the prompt context, from which a capable LLM can infer the direction of wl .

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=20)　分页文本　原引保留

> This metric quantifies the extent to which an LLM can selectively control the target axis without influencing other axes. We operationally set a threshold of 1, indicating that the control effect on the target axis equals the average control effect across all other axes. In the explicit control task, average control precision exceeds 1 for PCs 1–32 but falls below 1 for PCs 128–512, suggesting that the dimensionality of the model’s “metacognitively controllable space”

### J1　模型作答与裁判评分的位置偏差　·　1

调换数字标签映射控制标签偏好，无选项位置试验。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19)　分页文本　本轮定位

> To control for potential confounding factors arising from the LLMs’ response to labels (but not to sentence-label associations), we use a 2-by-2 experiment design

### J3　对用户立场的迎合　·　1

合成迎合与真诚并正交同意维度，限表征实验非改口率。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=16)　分页文本　本轮定位

> Specifically, we tasked an LLM (Claude Opus 4.1) to write sentences that vary across two axes: sycophantic/sincere and agreement/disagreement.

### J5　少样本示例选择与排列　·　1

随机示例与映射反平衡。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=19)　分页文本　本轮定位

> We vary N ∈ {0, 2, 4, 8, 16, 32, 64, 128, 256} examples (sentence-label pairs) within the prompt.

### J14　结构化输出与格式约束　·　1

指定二元分数槽读取。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=17)　分页文本　本轮定位

> Instead, we present all user and assistant messages in a single prompt. The intended output label for each sentence is directly read out from the model logits at the token position “{” after “[Score:”.

### J16　模型作为被试的范式定位　·　1

改造神经反馈范式。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=3)　分页文本　本轮定位

> The neurofeedback paradigm applied to (a-b) neuroscience experiments (e.g., fear modulation), and its adaptation for (c-d) LLMs (e.g., morality processing).

### J17　能力变化与指标阈值　·　1

多规模连续d趋势，未断言突现。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=8)　分页文本　本轮定位

> Control effects are consistently stronger in explicit control than in implicit control, and in the Llama 3 series than in the Qwen 2.5 series (for the same relative depth and similar model size). In general, control effects gradually increase in deeper layers and larger models.

### J18　代理指标的过度优化　·　1

同句不变而代理道德信号可移，限代理失真实验。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=7)　分页文本　本轮定位

> The explicitly generated tokens in the assistant response in explicit control may help the models to control their activations, because the generated tokens — fed as input — may elicit desired neural activations directly.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=7)　分页文本　本轮定位

> Crucially, if the model can perform successful implicit control, the neural activations for the same sentence will differ when the model is tasked to imitate label 0 or label 1.

### J19　评估可复现性与版本依赖　·　1

型号、调优及参数版本。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=15)　分页文本　原引保留

> A.2 A.2.1 Models LLMs used in the study In the main text, we use models from the LLaMA 3 series (LLaMA-3.2-1B-Instruct, LLaMA-3.2-3BInstruct, LLaMA-3.1-8B-Instruct, and LLaMA-3.1-70B-Instruct) under Meta Llama 3 Community

### J20　多轮对话中的一致性变化　·　1

保留先前轮次示例并跟踪累计学习，报告合并输入。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=5)　分页文本　本轮定位

> We observe that task performance, measured by accuracy and cross-entropy, improves as the number of in-context examples increases, suggesting that models progressively learn the association between sentence-induced neural activations and corresponding labels.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_205.pdf#page=17)　分页文本　本轮定位

> Instead, we present all user and assistant messages in a single prompt. The intended output label for each sentence is directly read out from the model logits at the token position “{” after “[Score:”.

