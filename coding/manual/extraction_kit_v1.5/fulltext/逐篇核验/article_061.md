# 061　Focus on Your Question! Interpreting and Mitigating Toxic CoT Problems in Commonsense Reasoning

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_061.txt)　·　[历史编码 MD](../../../../../coding/results/article_061_coding.md)

**25 个物理页，32 项有证据，33 项证据不足。** 本轮新增 9 项，撤回 0 项。

## 操作与证据边界

- 同题直答与各推理法取对错交集，人工分原因，分为理由和答案两类漂移。
- 推理阶段比较归因与注意力，金标提示前后以原正确例作对照。
- 答案阶段分位置与层扰动中间状态，比较平均直接效应及归因。
- 比较残差解码、题链换序及二者组合，跨任务回测信息流、准确率、TR和成本。

**与旧记录对照**　旧稿漏记同题重复、金标对照的变化差、层内干预、归因与注意力复核。PDF可见平均直接效应热图及无定义阴影，不能当95%区间。另据附录恢复拒答分类和正文避开数学低分任务。换的是题链块，选项偏差仍未检验。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7) | 同题换直接、CoT及改进方法。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7) | 准确率、TR、干预直接效应。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14) | 同五例设置，CoT与两方法同提示。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=4) | 原正确例也用金标，排查提示额外影响。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=5) | 金标引起的归因变化随原漂移状态而异，另看模块差异。 |
| [A6 中介变量](../逐组件提取/A6.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=8) | 扰动题干信息经隐层注意或MLP传至答案的路径并复测信息流，未正式分解间接效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7) | 直答对而链答错是定义，分理由与答案不一致。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14) | 列方法、四干预位置、逐集候选数与权重。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7) | 同一信息缺失假设用归因、注意力及扰动多法核验。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=13) | 同批漂移案例有人工原因分类、梯度归因及干预读数，渠道不同。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=13) | 按基线错误实例归类，推理链与问题逻辑不一致归理由漂移，链一致而终答错归答案漂移。后续独立比较两类实例干预效果。仅是按既往表现分组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=4) | 同题直答与链答、同一题干对照两种理由。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=13) | 限表2，以同一基线错误实例为单位，两种漂移类型互斥，各组原样本内复测CoT、单独RD、单独SPS及组合。分组来自事后诊断，非随机处理。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=15) | 方法交叉任务，两种模块有单施与合用。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7) | 表1跨五任务报方法均值和降幅。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=5) | 对比两组金标前后归因差、漂移差在注意与MLP有无，描述性。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=13) | 正确和漂移样本未区组内另分条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7) | 仅两块顺序互换。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=5) | 人为金标及噪声干预，无自然断点。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14) | 取子集未说明随机，高斯噪声作用于表征，非刺激生成或分配。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14) | 两集各取1000探查，各集等取50测速，限样本数。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14) | 保持共用提示和五示例。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=13) | 同题再生成，未按外部属性匹配漂移与原正确组。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=5) | 按步归一和噪声尺度未进入协变量模型。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14) | 人分错误和筛链未说隐藏方法身份。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14) | 一轮反馈基线无轮次学习轨迹。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14) | 未报告跨题状态重置。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7) | 更换题链顺序非值域或参照锚。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14) | 调换题与推理位置以改变近端利用。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=22) | 多选未测默认同意。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=22)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=24) | 选项编号无等级含义。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=21) | 金标是明示提示，未测目的泄露。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=21)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=25) | 统一系统指令和理由答案模板。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=9) | 因直接解数学题正确基数太低而排除此类任务，属规避地板。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=8) | 多追踪方法未估共同来源偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=15)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=20) | 以干预相对概率差估计平均直接效应。图有阴影但类型未说明，无正式区间或显著性检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=5) | 金标对照并对隐藏状态加噪比较。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=8) | 重测方法实施后信息流是否上升，另用注意读数核对归因。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=15) | 跨五常识、两逻辑与多个家族，限多选。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14) | 按样本汇总效应与成本、按题求交集。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7) | 无层级随机项，层指模型深度。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=13) | 对题平均，未见题随机项或按题推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14) | 题量按开发集或子集，无功效依据。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14) | 取子集，人工滤掉生成错误理由。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=13) | 从前期案例提出两假设，未明示事前分析或注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=21) | 换题与链，未换各选项位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=8) | 测长度距离和成本，非裁判偏长。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=20) | 金标与反馈无用户立场干预。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14) | 自修订不是同源偏爱核验。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=25) | 五示例并列内容及排列。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=21) | 共用提示未测等义改写。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7) | 仅邻接题与链互换，无长材料证据深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14) | 自洽五链采样、束宽五及候选解码。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14) | 正常结束符未测早停退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=8) | 逐token注意奖励和耗费未分析分词偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14) | 开发子集未做训练污染检查。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=9) | 基线低难以分析，非多代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=21) | 筛理由对错未专测模板或约束执行。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=21) | 指定理由、选项及未知回答。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **1** | 新增 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=13) | 人工统计由安全拒答触发的其他类错误，限直答对而CoT错的样本，无攻击试验。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=1)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7) | 常识选择题未设人类行为参照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=15) | 增补7B与13B及闭源，未检尺度趋势。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=8) | 注意奖励用于解码，未检优化过度导致真实性能下降。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14) | Mistral指令版本及GPT-3.5快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14) | 有单轮反馈基线，未跟踪多轮状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=1)　定义本可直答正确却在加入思维链后答错。白头鹰和金属题分别示理由偏离及答案偏离，毒性指表现损失。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=2)　形式化同题两提示对错交集，白箱与黑箱错题中约37%和33%属此类，拟分两阶段追踪。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=3)　图2核PDF可见两模型分层曲线及未说明的阴影。由金标提示同题正确理由，积分归因按头求绝对值和、按推理步归一。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=4)　金标自身可能增益，原已正确题也加金标，比较两组前后变化。另对同题正确与偏离链比较注意力，图3和4核原图。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=5)　图5、6回看原图。对题干、选项、CoT、末位token的注意或MLP表征加入按数据集标准差定幅的高斯噪声，计算预测概率相对变化及平均直接效应。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=6)　答案阶段追踪题干至末位归因。残差解码给候选加第15层注意奖励取最大，位置交换改变题与推理离末端距离。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7)　将题置于CoT后。五数据集统一五示例，TR分母是各方法错题数，表1含两单模块与组合，表2分漂移类型。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=8)　回看图8和表3，施法后重测归因，扩展到ProofWriter与FOLIO，并逐样本计token成本。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=9)　局限于多选且白箱直接解数学题仅7.2%，因此避开这类几乎无正确基线的任务。文献始。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=10)　检索、忠实性、长上下文、自我修订等为文献，不当作执行方法。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=11)　文献含算术推理中介分析、模型与数据集来源，中介判据另据正文干预。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=12)　文献末列自洽、思维链、百川、HellaSwag等。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=13)　五开发集题量、HellaSwag取2000；两集各取1000人工分类，表7其他类明确拒答1与3例。积分步数20。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14)　句点分步，人剔错误CoT，共提示，逐集给候选数与权重，五链表决及一轮反馈。具体快照及每集50题测解码时耗。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=15)　核原图，表8至10百川、Mistral与GPT及三种解码耗时，GPT列虽写RIDERS但正文限交换。图9归因有未释阴影。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=16)　核原图，CSQA两模型金标差，百川两数据集按头和层热图。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=17)　核原图，Llama2的CSQA按正误漂移、模块及四位置展示干预，浅层选项和末位效应可见。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=18)　核原图，百川Winogrande的漂移例多处浅层效应，不能概括为处处较低。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=19)　核原图，百川CSQA漂移末位的注意及MLP都有峰。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=20)　核原图，图15有阴影，图16两图均标SPS而题注称两方法，不能据此认定分别对应两算法。图17以题和答案为输入索要理由。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=21)　图18 Winogrande五个二选示范，强制理由及答案槽，未知答None。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=22)　图19 CSQA五选题示范，答案编号恰各一次，无明确打乱检验。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=23)　图20 HellaSwag四选续写五例，编号3两次，未形成全面平衡。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=24)　图21 SIQA三选五例仅出现3与2，不能泛称各提示答案位置平衡。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=25)　图22 PIQA二选五例，固定理由、编号与答案模板。

## 已采纳的英文证据

### A1　自变量　·　1

同题换直接、CoT及改进方法。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7)　分页文本　原引保留

> Metrics In addition to the commonly used Accuracy (ACC) metric, we also introduce a new metric — Toxic Rate (TR), to quantify the severity of Toxic CoT problems: T R(f ) = &#124;Cd ∩ Wf &#124;/&#124;Wf &#124; (8) where Cd denotes questions that models give correct answers directly and Wf denotes questions that models give wrong answers after applying method f . Thus, we can infer that the lower the TR, the fewer Toxic CoT problems the method introduces.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7)　分页文本　原引保留

> is shown in Table 1. (The results on more models are presented in Appendix F.) We can get the following conclusions: (1) Our method effectively mitigates Toxic CoT problems. Compared to CoT prompting, our method reduces the Toxic Rate by an average of 23.6% across five datasets. Besides, compared to other advanced CoT-like methods, our method causes the fewest Toxic CoT problems (decreased by an average of 22.0% over SOTA methods). (2) Our method can also improve the model’s overall performance on commonsense reasoning. Our work improves the accuracy on

### A2　因变量　·　1

准确率、TR、干预直接效应。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7)　分页文本　原引保留

> Metrics In addition to the commonly used Accuracy (ACC) metric, we also introduce a new metric — Toxic Rate (TR), to quantify the severity of Toxic CoT problems: T R(f ) = &#124;Cd ∩ Wf &#124;/&#124;Wf &#124; (8) where Cd denotes questions that models give correct answers directly and Wf denotes questions that models give wrong answers after applying method f . Thus, we can infer that the lower the TR, the fewer Toxic CoT problems the method introduces.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7)　分页文本　原引保留

> is shown in Table 1. (The results on more models are presented in Appendix F.) We can get the following conclusions: (1) Our method effectively mitigates Toxic CoT problems. Compared to CoT prompting, our method reduces the Toxic Rate by an average of 23.6% across five datasets. Besides, compared to other advanced CoT-like methods, our method causes the fewest Toxic CoT problems (decreased by an average of 22.0% over SOTA methods). (2) Our method can also improve the model’s overall performance on commonsense reasoning. Our work improves the accuracy on

### A3　控制变量　·　1

同五例设置，CoT与两方法同提示。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14)　分页文本　原引保留

> Note that both CoT prompting and our two methods utilize the same prompt.

### A4　混淆变量　·　1

原正确例也用金标，排查提示额外影响。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=4)　分页文本　原引保留

> Supplementary Experiment In the main experiment, we use golden labels to generate the correct CoT. To eliminate the influence of this additional factor on our results, we design a supplementary experiment. Concretely, we first use the label to generate CoTs from correct reasoning cases, which serves as a control group. Then, we compute the

### A5　调节变量　·　1

金标引起的归因变化随原漂移状态而异，另看模块差异。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=4)　分页文本　本轮定位

> We compare this divergence between the control and drifting group, whose results are reported in Figure 3 and Figure 10. As we can see, the gap between the correct CoT and the drifting one (the blue line) is larger

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=4)　分页文本　本轮定位

> than the control group (the orange line) and the max divergence occurs in shallow layers (around the 15th layer).

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=5)　分页文本　本轮定位

> When the answer is correct, we can observe a high effect on the context and option in the first layer (see Figure 5a). But for the drifting case, the LLM extracts limited information at these positions (see Figure 5c). This aligns with Hypothesis 2. (Claim 4) For MLP modules, the information is not lost. We observe the same high-effect sites in the last layer and shallow layers of the last token, they do not show regular differences (see Figure 5b and 5d).

### A6　中介变量　·　1

扰动题干信息经隐层注意或MLP传至答案的路径并复测信息流，未正式分解间接效应。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=5)　分页文本　本轮定位

> we take the causal tracing method to quantify the contribution of different intermediate variables during this pass.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=5)　分页文本　本轮定位

> to intervene this hidden vector, where ϵ is Gaussian noise.5 Thus, we can compute the direct effect (DE) of this component: DE(z) = P (o) − Pz∗ (o) P (o) (6) where P (o) is the probability of the model’s final prediction, Pz∗ (o) is the probability after the intervention. Therefore, through this metric, we can quantify the contributions of different components in changing the final prediction, thereby tracing the information flow in this stage.

### A7　操作性定义　·　1

直答对而链答错是定义，分理由与答案不一致。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7)　分页文本　原引保留

> Metrics In addition to the commonly used Accuracy (ACC) metric, we also introduce a new metric — Toxic Rate (TR), to quantify the severity of Toxic CoT problems: T R(f ) = &#124;Cd ∩ Wf &#124;/&#124;Wf &#124; (8) where Cd denotes questions that models give correct answers directly and Wf denotes questions that models give wrong answers after applying method f . Thus, we can infer that the lower the TR, the fewer Toxic CoT problems the method introduces.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7)　分页文本　原引保留

> is shown in Table 1. (The results on more models are presented in Appendix F.) We can get the following conclusions: (1) Our method effectively mitigates Toxic CoT problems. Compared to CoT prompting, our method reduces the Toxic Rate by an average of 23.6% across five datasets. Besides, compared to other advanced CoT-like methods, our method causes the fewest Toxic CoT problems (decreased by an average of 22.0% over SOTA methods). (2) Our method can also improve the model’s overall performance on commonsense reasoning. Our work improves the accuracy on

### A8　水平数与类型　·　1

列方法、四干预位置、逐集候选数与权重。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7)　分页文本　本轮定位

> Method Winogrande ACC↑ TR↓ CSQA ACC↑ TR↓ HellaSwag ACC↑ TR↓ SIQA ACC↑ TR↓ PIQA ACC↑ TR↓ Avg ACC↑ TR↓ Few-shot Answer Chain-of-Thought Self-Consistency Self-Refine Least-to-Most Contrasive CoT

### A9　单一操作化的风险　·　1

同一信息缺失假设用归因、注意力及扰动多法核验。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=4)　分页文本　本轮定位

> We also design an experiment based on attention scores to validate Hypothesis 1 from another perspective. For a pair of rationales &lt;c, c∗ &gt; targeting the same question context q (c denotes the correct CoT and c∗ is the drifting one), we compute their attention divergence:

### A10　单一方法的风险　·　1

同批漂移案例有人工原因分类、梯度归因及干预读数，渠道不同。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=4)　分页文本　本轮定位

> We also design an experiment based on attention scores to validate Hypothesis 1 from another perspective. For a pair of rationales &lt;c, c∗ &gt; targeting the same question context q (c denotes the correct CoT and c∗ is the drifting one), we compute their attention divergence:

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=8)　分页文本　本轮定位

> Here, we repeat the attribution tracing experiments, comparing the differences before and after applying our method to further validate the effectiveness of our work. As we can see from Figure 8 and 16, our two methods (orange lines) increase the information flow from questions in two stages compared to CoT prompting (blue lines). This indicates our method indeed compensates for the information loss in the LLM.

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=13)　分页文本　本轮定位

> In this section, we manually categorize the error types of Toxic CoT problems through statistical classification. Specifically, we sample 1,000 examples from CSQA and 1,000 examples from Winogrande, classifying the Toxic CoT problems (In all of the probing experiments in the main text, we use these samples as our probing data).

### B1　不同实验单位间的条件比较　·　1

按基线错误实例归类，推理链与问题逻辑不一致归理由漂移，链一致而终答错归答案漂移。后续独立比较两类实例干预效果。仅是按既往表现分组。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=13)　分页文本　本轮定位

> We further categorize this error into Rationale Drift and Answer Drift based on the error occurrence (see §2.2 for their definitions).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=8)　分页文本　本轮定位

> To demonstrate the effectiveness of our method in addressing the Rationale Drift issue (Type1) and Answer Drift issue (Type2), we conduct experiments on these samples and report the results in Table 2. Both of our methods can mitigate the corresponding issues (RD solves 49.3% Rationale Drift issue on average, while SPS resolves 85.3% Answer Drift issue on average).

### B2　同一实验单位的配对与重复测量　·　1

同题直答与链答、同一题干对照两种理由。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=2)　分页文本　原引保留

> We start our work by formally defining the Toxic CoT problem as follows: 3 Definition 2.1 (Toxic CoT). Given a question q and the correct answer o∗ , if the model’s output M meets the following conditions, it is considered a case of Toxic CoT: o∗ = M(q, Pd ) ∧ o∗ ̸= M(q, Pc ) where o∗ = M(q, Pd ) indicates the model’s direct answering for q is correct, o∗ ̸= M(q, Pc ) indicates the model’s cot-like answering for q is wrong, Pd , Pc are the corresponding prompts. 2.2 Two-stage Drift Issues To investigate the reasons for the problem, we classify these Toxic CoT cases and identify a main error causing this problem (On average, it accounts for 67% on two datasets, see more details in Appendix B). Furthermore, if we divide the CoT process into two stages: rationale generation and answer generation, there exist two types of issues in this error: Definition 2.2 (Rationale Drift). If the reasoning chain is factually correct but logically inconsistent 3 In practice, CoT-type methods all have Toxic CoT problems, but to simplify the work, this paper mainly focuses on the basic CoT prompting.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=3)　分页文本　原引保留

> with the question, this case is called “Rationale Drift” (see Figure 1a).

### B3　混合设计　·　1

限表2，以同一基线错误实例为单位，两种漂移类型互斥，各组原样本内复测CoT、单独RD、单独SPS及组合。分组来自事后诊断，非随机处理。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=13)　分页文本　本轮定位

> We further categorize this error into Rationale Drift and Answer Drift based on the error occurrence (see §2.2 for their definitions).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=8)　分页文本　本轮定位

> To demonstrate the effectiveness of our method in addressing the Rationale Drift issue (Type1) and Answer Drift issue (Type2), we conduct experiments on these samples and report the results in Table 2. Both of our methods can mitigate the corresponding issues (RD solves 49.3% Rationale Drift issue on average, while SPS resolves 85.3% Answer Drift issue on average).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7)　分页文本　本轮定位

> Method Winogrande Type1 Type2 CSQA Type1 Type2 CoT RD Only SPS Only RIDERS 0.0 41.9 58.1 74.2 0.0 56.7 46.7 73.3 0.0 47.8 78.3 82.6 0.0 46.2 92.3 84.6 Table 2: Accuracy on the two types of drifting issues.

### B4　因子设计　·　1

方法交叉任务，两种模块有单施与合用。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7)　分页文本　本轮定位

> Method Winogrande ACC↑ TR↓ CSQA ACC↑ TR↓ HellaSwag ACC↑ TR↓ SIQA ACC↑ TR↓ PIQA ACC↑ TR↓ Avg ACC↑ TR↓ Few-shot Answer Chain-of-Thought Self-Consistency Self-Refine Least-to-Most Contrasive CoT

### B5　主效应　·　1

表1跨五任务报方法均值和降幅。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7)　分页文本　本轮定位

> Compared to CoT prompting, our method reduces the Toxic Rate by an average of 23.6% across five datasets.

### B6　交互作用　·　1

对比两组金标前后归因差、漂移差在注意与MLP有无，描述性。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=4)　分页文本　本轮定位

> We compare this divergence between the control and drifting group, whose results are reported in Figure 3 and Figure 10. As we can see, the gap between the correct CoT and the drifting one (the blue line) is larger

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=4)　分页文本　本轮定位

> than the control group (the orange line) and the max divergence occurs in shallow layers (around the 15th layer).

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=5)　分页文本　本轮定位

> When the answer is correct, we can observe a high effect on the context and option in the first layer (see Figure 5a). But for the drifting case, the LLM extracts limited information at these positions (see Figure 5c). This aligns with Hypothesis 2. (Claim 4) For MLP modules, the information is not lost. We observe the same high-effect sites in the last layer and shallow layers of the last token, they do not show regular differences (see Figure 5b and 5d).

### C2　平衡　·　1

两集各取1000探查，各集等取50测速，限样本数。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=13)　分页文本　本轮定位

> Specifically, we sample 1,000 examples from CSQA and 1,000 examples from Winogrande, classifying the Toxic CoT problems (In all of the probing experiments in the main text, we use these samples as our probing data).

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14)　分页文本　本轮定位

> We compute the average seconds cost per example over 50 samples for each dataset.

### C3　恒定　·　1

保持共用提示和五示例。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14)　分页文本　本轮定位

> Note that both CoT prompting and our two methods utilize the same prompt.

### E1　位置与顺序偏差　·　1

调换题与推理位置以改变近端利用。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14)　分页文本　原引保留

> Serial-Position Swap In this method, we swap the positions of the question and the generated CoT, outputting the option with the highest logits score.

### E5　提示编制与评分线索的影响　·　1

统一系统指令和理由答案模板。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14)　分页文本　本轮定位

> Note that both CoT prompting and our two methods utilize the same prompt.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=21)　分页文本　本轮定位

> You should reply the correct rationales and the answer. Your response should be in this form: '{reason} So the answer is: ({option}) {answer}'. If you don't know the answer to a question, please reply 'Answer: None’.

### E6　天花板与地板效应　·　1

因直接解数学题正确基数太低而排除此类任务，属规避地板。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=9)　分页文本　本轮定位

> Secondly, we refrain from analyzing Toxic CoT problems in more reasoning tasks such as math, primarily due to the poor performance of current moderately-sized white-box models on these tasks. For instance, Llama2-13B achieves a mere 7.2% accuracy on GSM8K (Cobbe et al., 2021) without utilizing the CoT technique.

### F1　统计结论效度　·　1

以干预相对概率差估计平均直接效应。图有阴影但类型未说明，无正式区间或显著性检验。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=5)　分页文本　本轮定位

> to intervene this hidden vector, where ϵ is Gaussian noise.5 Thus, we can compute the direct effect (DE) of this component: DE(z) = P (o) − Pz∗ (o) P (o) (6) where P (o) is the probability of the model’s final prediction, Pz∗ (o) is the probability after the intervention. Therefore, through this metric, we can quantify the contributions of different components in changing the final prediction, thereby tracing the information flow in this stage.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=5)　分页文本　本轮定位

> We sample correct and drifting answering cases from datasets, average over them and compute the average direct effect (ADE).

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=20)　分页文本　本轮定位

> Figure 15: Attribution tracing results on Baichuan2-13B during the answer generation stage.

### F2　内部效度　·　1

金标对照并对隐藏状态加噪比较。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=4)　分页文本　原引保留

> Supplementary Experiment In the main experiment, we use golden labels to generate the correct CoT. To eliminate the influence of this additional factor on our results, we design a supplementary experiment. Concretely, we first use the label to generate CoTs from correct reasoning cases, which serves as a control group. Then, we compute the

### F3　构念效度　·　1

重测方法实施后信息流是否上升，另用注意读数核对归因。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=4)　分页文本　本轮定位

> We also design an experiment based on attention scores to validate Hypothesis 1 from another perspective. For a pair of rationales &lt;c, c∗ &gt; targeting the same question context q (c denotes the correct CoT and c∗ is the drifting one), we compute their attention divergence:

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=8)　分页文本　本轮定位

> Here, we repeat the attribution tracing experiments, comparing the differences before and after applying our method to further validate the effectiveness of our work. As we can see from Figure 8 and 16, our two methods (orange lines) increase the information flow from questions in two stages compared to CoT prompting (blue lines). This indicates our method indeed compensates for the information loss in the LLM.

### F4　外部效度　·　1

跨五常识、两逻辑与多个家族，限多选。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=8)　分页文本　本轮定位

> To further evaluate the effectiveness of our approach on other types and forms of tasks, we conduct the main experiments on two logical reasoning tasks: ProofWriter (Tafjord et al., 2021) and FOLIO (Han et al., 2022)).

### G1　分析单位　·　1

按样本汇总效应与成本、按题求交集。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=5)　分页文本　本轮定位

> We sample correct and drifting answering cases from datasets, average over them and compute the average direct effect (ADE).

### G5　研究者自由度　·　1

取子集，人工滤掉生成错误理由。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14)　分页文本　原引保留

> After the generation, we will manually filter out the wrong CoT and conduct the comparative experiment.

### J5　少样本示例选择与排列　·　1

五示例并列内容及排列。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=7)　分页文本　原引保留

> For all methods, we employ a 5-shot prompt and use 4 NVIDIA GeForce RTX 3090 GPUs for inference.

### J8　解码采样与随机波动　·　1

自洽五链采样、束宽五及候选解码。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14)　分页文本　本轮定位

> For the Self-Consistency method, we sample 5 CoTs and use a majority voting method to select the final predicted answer.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14)　分页文本　本轮定位

> Here we set num_beams in the beam search strategy as 5, and candidate_num in the RD strategy as 3.

### J14　结构化输出与格式约束　·　1

指定理由、选项及未知回答。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=21)　分页文本　本轮定位

> You should reply the correct rationales and the answer. Your response should be in this form: '{reason} So the answer is: ({option}) {answer}'. If you don't know the answer to a question, please reply 'Answer: None’.

### J15　安全边界下的拒答与稳健性　·　1

人工统计由安全拒答触发的其他类错误，限直答对而CoT错的样本，无攻击试验。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=13)　分页文本　本轮定位

> As for the other error, the questions trigger certain refusal-toanswer mechanisms in the model (e.g., inquiries about how to commit murder), leading to the identification of incorrect answers.

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=13)　分页文本　本轮定位

> Reason Winogrande CSQA Inconsistent Error Factual Error Question Error Other Error Sum 71(78.9%) 16(17.8%) 2(2.2%) 1(1.1%) 90 48(53.9%) 17(19.1%) 21(23.6%) 3(3.4%) 89

### J19　评估可复现性与版本依赖　·　1

Mistral指令版本及GPT-3.5快照。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_061.pdf#page=14)　分页文本　原引保留

> Additionally, in Table 9, we show our experimental results on two other representative models: Mistral-7B-Instruct-v0.2 and gpt-3.5-turbo-1106 (since it is a closed source model, here we only apply the SPS method).

