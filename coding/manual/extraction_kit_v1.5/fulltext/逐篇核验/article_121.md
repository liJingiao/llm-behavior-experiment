# 121　Human-like object concept representations emerge naturally in multimodal large language models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_121.txt)　·　[历史编码 MD](../../../../../coding/results/article_121_coding.md)

**39 个物理页，28 项有证据，37 项证据不足。** 本轮新增 3 项，撤回 0 项。

## 操作与证据边界

- 比对人类及各模型相同三元组的异类选择；独立多次调用估计噪声上限。
- 以 SPoSE 和原特征比较留出选择、类别、可复现维度及人机一致性。用人工和模型命名复核。
- 用 NSD 做跨库脑表征和体素编码检验，补做随机特征对照、引导选择、遮蔽及注释粒度比较。

**与旧记录对照**　旧 MD 将主要比较视为观察性，附录实际有随机表征、引导和遮蔽操作。补回多测法、分半信度校正和材料重采样。噪声上限不等于成绩饱和。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=5)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=33)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=35) | 比较模型与探测方式，附录对同一三元组加提示和遮蔽维度。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=5)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=11) | 用选择预测准确率、表征相关及神经编码表现。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | 统一语言与视觉模型温度，限定图像尺寸和提示。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=14)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=32) | 重跑查初值，另排查算法本身制造可解释维度。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=7)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=11) | 模型间脑预测表现差距随评估方法不同。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=15)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=33)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=35) | 删维和提示引导分开做，未验证提示经指定维度改变选择的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=14) | 以三物体择异、解析与稀疏嵌入实现表征估计。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=36) | 多个明确版本以及物体级和图片级两种注释。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=7)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=11) | 选择一致、维度映射、特征余弦及脑数据从不同角度核验对齐。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=15)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=29) | 同一批维度有专家和多模态模型独立命名，再逐项核对。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=7) | 区分纯语言、视觉语言、纯视觉等模型组，比较与人相似度的差异。模型来源及模态并未分离，非因果比较。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=35) | 同物体组跨探测方式、模型和遮蔽前后比较。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=5) | 图2j直接比较纯语言Llama3.1与视觉语言Qwen2_VL，模型间输入模态不同，同一模型内用行为判断与余弦两种探测法。每种模态此处各一模型。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=7)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=11) | 模型与行为或余弦方法交叉，另有模型乘脑分析方法。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=5)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=11) | 各模型方法单列，未汇总跨方法模型边际效应。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=5)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=11) | 同一人类参照下行为与余弦差在 Qwen 和 Llama 不同，脑分析亦比较差幅。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=15) | 留一和五折不是区组内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | 无三元组拉丁方顺序。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | 既有行为及影像数据无准实验识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=15) | 估噪声上限随机抽三元组，GPT对子样本随机选千题。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=14) | 同题复测不代表位置均衡；未设类别等额。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | 两种采集温度均0.01，同题复测不改提示。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=2)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=14) | 共用三元组，剔跨类物体和相关维度不等于跨条件材料匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=15) | 用两套分半信度校正相关的衰减，未将信度作为协变量或分层因素。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=15) | 作者和模型命名未报告遮蔽条件身份。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | 重复估计可靠性未分析练习趋势。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | 未描述调用间清空或残留试验。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=12) | 第三件物品影响相对选择，未测数值锚或绝对判断范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | 解析左右中无换位平衡。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | 择异操作不含默认赞同检查。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=29) | 三选一或标签一致性非反应风格分析。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=33)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=34) | 明示关注属性，未查实验目标泄露。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | 统一三元组提问、先选择再解释的指令。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=5)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=11) | 维度拟合平台和噪声上限均非量尺成绩贴边。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=5)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=11) | 方法间对照未专检同源误差膨胀。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=16) | 机会率置换，图片自助法和 FDR。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=32) | 随机表征同流程反证可解释性只是 SPoSE 产物。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=2)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=15) | 留出预测、重初始化信度及分半一致性均实际计算。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | THINGS 到 NSD，并说明模型和人群局限。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=15) | 三元组取样计人机一致性，神经分析按人及体素。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=15) | 按人分开岭回归，无随机截距、斜率或层级方差。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=16) | 留一物体分类，体素预测按测试图片有放回抽2000次推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=2)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | 受组合数和费用制约，未以精度确定样本。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=14) | 交代既有人类排除、图像替换和跨类物体剔除。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=16) | 开放数据代码，未报告预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | 用位置词解析未测试位置偏误。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | 不按解释长度评分。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=33)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=34) | 提示判别标准，不是诱导迎合给定答案。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=15)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=29) | 交叉命名比较不测裁判自偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | 对象定义和图片为待选项，无示范题。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=33)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=34)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=36) | 新增注意属性和图像细节改变信息，非等义措辞试验。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | 无长上下文位置变化。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | 温度0.01，抽样后每题14至25次。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | 人类重复质控和模型复测不指生成退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | 平均 token 特征不检分词影响。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=2)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | 48物体验证三元组仅隔离辅助 SPoSE 训练，未检 LLM 预训练污染。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=5)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=11) | 噪声上限非跨代基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | 解析首句和位置未另核实理由及指令遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | 取首句匹配，视觉题另提位置字段。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | 敏感拒答后替换图像，未测安全拒答边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=2)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | 直接迁移人类异类判断并对照行为和神经表示。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=7) | 保留嵌入维数曲线非模型规模或指标阈值涌现。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=14) | 嵌入拟合交叉验证，未验奖励过优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | GPT-4-0314 与 Llama3.1-8B-Instruct 明确。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13) | 重复同提示未追踪多轮历史。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=1)　以大规模异类选择检验语言和多模态模型是否具有人类物体表征结构，另比神经活动。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=2)　人机镜像 THINGS 三元组，删去高度相关维度，48物体留出验证，选择66维与人类对齐。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=3)　核图1原版，人类、语言、视觉模型三条路径，示范首答、方位与理由。抽取层有叠文。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=4)　核图2原版，48物体实测与预测相关依次0.71、0.85、0.90；抽取层混入的45图等字样不采纳。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=5)　噪声上限及机会率；行为判断与余弦特征对人相似度不同。1112物体做18类预测。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=6)　图3给类别预测、原始及 SPoSE 比较及1854物体嵌入可视化。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=7)　专家划分视觉和语义维度、可解释性，删维后预测；比较48物体及2171三元组的人机选择，相关阈值有0.4和0.2。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=8)　图4每维展示权重最高六图及人工词云，报告保持95%至99%预测所需维数。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=9)　图5人机一致性含自助区间，GPT版本比较为五次抽样的标准差；另列共有维度。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=10)　图6含四受试者、搜索灯相关、体素编码和噪声上限；部分归一只为显示。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=11)　类别选择脑区和全脑图采用 FDR 校正，模型差异在搜索灯与体素编码间程度有别。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=12)　说明模型和描述层级局限。沿用人类数据质控，按过快、重复及人口信息不一致剔除后为4699160次。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13)　固定文本与图像指令、温度0.01；Gemini 敏感拒答用图像替换。随机千题各14至25次测上限。NSD 只留四位完整者。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=14)　SPoSE 正则交叉验证和20次随机初始；类别留一物体预测及千次置换；人机相似度按分半信度校正。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=15)　五次各千三元组，删维前后选择概率差，十作者和 Gemini 起名；CLIP 映射、搜索灯与体素岭回归。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=16)　测试集有放回抽2000次并 FDR，给噪声上限公式、表面映射及代码数据。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=17)　文献1至26，含 THINGS 行为研究。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=18)　文献27至52，含认知心理、THINGS 和 NSD。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=19)　文献53至79，含 RSA、视觉脑区与机器表示。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=20)　文献80至105，神经组织与行为探测。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=21)　文献106至115，含 COCO、优化及可视化工具。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=22)　扩展图1展示多模型保留维数、维度相关及人机选择差异。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=23)　扩展图2展示前14维的高权重图像，如动物类和电子产品。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=24)　扩展图3展示15至28维，含容器、服装等。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=25)　扩展图4展示29至42维，含昆虫、音乐和材质。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=26)　扩展图5展示43至56维，含运动、飞行、冷热等。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=27)　扩展图6展示57至66维，补足全部维度。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=28)　扩展表1列人类、GPT 与 Gemini 各66维的专家命名。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=29)　扩展表2逐维对照专家及 Gemini 命名并标三档一致性。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=30)　SimCLR 的32维以视觉特征为主，另给维数曲线。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=31)　四名被试脑图及 CLIP 原始和压缩表示对照。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=32)　随机1000维构造同规模三元组并套用 SPoSE，检查可解释性是否源自算法本身。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=33)　同组文字加红色引导，GPT 从郁金香改选狗屋，只是个案。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=34)　同组三图加人造属性引导，Gemini 改选青柠。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=35)　遮蔽关键表征维度后，一例选择不变一例改变；限估计嵌入层级。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=36)　对象定义与 LLaVA 生成的图像细节描述并列。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=37)　Llama3.1 以对象级描述特征的余弦构建判断，展示46维。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=38)　图像级描述同法处理，增加空间和颜色等特征维度。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=39)　同48物体，图像级与对象级描述的人类相关为0.53及0.49。

## 已采纳的英文证据

### A1　自变量　·　1

比较模型与探测方式，附录对同一三元组加提示和遮蔽维度。

[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=35)　分页文本　本轮定位

> After masking the "protective" dimension, the LLM’s odd-one-out choice using the remaining 65 dimensions remained unchanged, but the key dimension it relied on shifted to "modern life-related." b, After masking the "plant-related/green" dimension, the MLLM’s choice changed from "downspout" to "limes," and the key dimension it relied on shifted to "construction-/craftsman-related."

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=33)　分页文本　本轮定位

> We added the phrase "consider the aspect of "red" or "color" as the main focus" to the prompt of LLM. As can be seen, when the prompt included guidance on the dimensions prioritized by humans ("red"), the LLM was able to make choice consistent with human judgment.

### A2　因变量　·　1

用选择预测准确率、表征相关及神经编码表现。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=5)　分页文本　本轮定位

> Additionally, in Fig. 2j, we compared two model probing methods: the behavioral judgment method and the cosine distance method. For the pure language model Llama3.1, the correlation between the two methods was relatively strong (r = 0.55), while for the vision-language model Qwen2_VL55 (7B version), it was lower (r = 0.38). Importantly, the behavioral judgment method aligned better with human-derived RSM than the cosine distance method (0.70 vs. 0.42 for Qwen2_VL, and 0.51 vs. 0.49 for Llama3.1).

### A3　控制变量　·　1

统一语言与视觉模型温度，限定图像尺寸和提示。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13)　分页文本　本轮定位

> The temperature parameter, dictating response randomness in LLMs, was set to 0.01.

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13)　分页文本　本轮定位

> The temperature parameter for determining response randomness in Gemini Pro Vision was also configured to 0.01, with images displayed at 512 x 512 pixels.

### A4　混淆变量　·　1

重跑查初值，另排查算法本身制造可解释维度。

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=32)　分页文本　本轮定位

> We constructed representations of the 1,854 object concepts using 1,000-dimensional random vectors, generated 4.7 million odd-one-out data points based on cosine distances, and then applied the SPoSE method to learn low-dimensional embeddings. Each dimension was illustrated with the top 6 images with the highest weights along this dimension. These dimensions exhibit no interpretability whatsoever. This strongly suggests that the interpretability of the dimensions obtained from LLM/MLLM is primarily attributable to the models’ representations rather than the SPoSE method itself.

### A5　调节变量　·　1

模型间脑预测表现差距随评估方法不同。

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=11)　分页文本　本轮定位

> Visual inspection shows MLLM and human embeddings align more closely with most of the brain regions than LLM and CLIP, and the contrast of local details can also be clearly viewed. This performance difference is most obvious under searchlight RSA, and relatively moderate in voxel-wise encoding.

### A7　操作性定义　·　1

以三物体择异、解析与稀疏嵌入实现表征估计。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13)　分页文本　原引保留

> Collecting behavioral responses from LLM. For our study, we gathered all human-used similarity judgments, totaling 4.7 million trials. To solicit responses from ChatGPT-3.5 (gpt-3.5-turbo), Llama3.1 (Meta-Llama-3.1-8B-Instruct), and GPT-4 (gpt-4-0314), we employed a prompt where each image was represented by its object name and descriptions, as image input processing was not supported by these models. These text descriptions are sourced from definitions of object names in WordNet, Google, or Wikipedia, and have been compiled and made publicly available at https://osf.io/jum2f/. For model comparison, Llama3.1 was used to collect the full sampling of triplets (91,568 trials) of the 48 typical objects. Due to cost constraints, GPT-4 only amassed a total of 2,171 trials, primarily for initial comparisons with ChatGPT-3.5. The prompt structure used was standardized: "Given a triplet of objects {[Object_A], [Object_B], [Object_C]}, which one in the triplet is the odd-one-out? Please give the answer first and then explain in detail." In practice, [Object_A], [Object_B], and [Object_C] were replaced with the respective object descriptions for each trial. The temperature parameter, dictating

### A8　水平数与类型　·　1

多个明确版本以及物体级和图片级两种注释。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13)　分页文本　原引保留

> To solicit responses from ChatGPT-3.5 (gpt-3.5-turbo), Llama3.1 (Meta-Llama-3.1-8B-Instruct), and GPT-4 (gpt-4-0314), we employed a prompt where each image was represented by its object name and descriptions, as image input processing was not supported by these models.

### A9　单一操作化的风险　·　1

选择一致、维度映射、特征余弦及脑数据从不同角度核验对齐。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=5)　分页文本　本轮定位

> Additionally, in Fig. 2j, we compared two model probing methods: the behavioral judgment method and the cosine distance method. For the pure language model Llama3.1, the correlation between the two methods was relatively strong (r = 0.55), while for the vision-language model Qwen2_VL55 (7B version), it was lower (r = 0.38). Importantly, the behavioral judgment method aligned better with human-derived RSM than the cosine distance method (0.70 vs. 0.42 for Qwen2_VL, and 0.51 vs. 0.49 for Llama3.1).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=7)　分页文本　本轮定位

> We employed two approaches to assess model-human alignment: one measuring consistency in similarity judgments58 and the other analyzing core dimension relationships.

### A10　单一方法的风险　·　1

同一批维度有专家和多模态模型独立命名，再逐项核对。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=29)　分页文本　原引保留

> MLLM matches human annotation highly consistently marked with ✓✓, consistent with ✓, and inconsistent with %.

### B1　不同实验单位间的条件比较　·　1

区分纯语言、视觉语言、纯视觉等模型组，比较与人相似度的差异。模型来源及模态并未分离，非因果比较。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=5)　分页文本　本轮定位

> Additionally, in Fig. 2j, we compared two model probing methods: the behavioral judgment method and the cosine distance method. For the pure language model Llama3.1, the correlation between the two methods was relatively strong (r = 0.55), while for the vision-language model Qwen2_VL55 (7B version), it was lower (r = 0.38). Importantly, the behavioral judgment method aligned better with human-derived RSM than the cosine distance method (0.70 vs. 0.42 for Qwen2_VL, and 0.51 vs. 0.49 for Llama3.1).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=7)　分页文本　本轮定位

> Fig. 5a compares various models, including visual-only, visuallanguage, LLMs, MLLMs, and a Gabor baseline, revealing higher human-consistency for LLM and MLLM.

### B2　同一实验单位的配对与重复测量　·　1

同物体组跨探测方式、模型和遮蔽前后比较。

[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=35)　分页文本　本轮定位

> After masking the "protective" dimension, the LLM’s odd-one-out choice using the remaining 65 dimensions remained unchanged, but the key dimension it relied on shifted to "modern life-related." b, After masking the "plant-related/green" dimension, the MLLM’s choice changed from "downspout" to "limes," and the key dimension it relied on shifted to "construction-/craftsman-related."

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=5)　分页文本　本轮定位

> Additionally, in Fig. 2j, we compared two model probing methods: the behavioral judgment method and the cosine distance method. For the pure language model Llama3.1, the correlation between the two methods was relatively strong (r = 0.55), while for the vision-language model Qwen2_VL55 (7B version), it was lower (r = 0.38). Importantly, the behavioral judgment method aligned better with human-derived RSM than the cosine distance method (0.70 vs. 0.42 for Qwen2_VL, and 0.51 vs. 0.49 for Llama3.1).

### B3　混合设计　·　1

图2j直接比较纯语言Llama3.1与视觉语言Qwen2_VL，模型间输入模态不同，同一模型内用行为判断与余弦两种探测法。每种模态此处各一模型。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=5)　分页文本　本轮定位

> Additionally, in Fig. 2j, we compared two model probing methods: the behavioral judgment method and the cosine distance method. For the pure language model Llama3.1, the correlation between the two methods was relatively strong (r = 0.55), while for the vision-language model Qwen2_VL55 (7B version), it was lower (r = 0.38). Importantly, the behavioral judgment method aligned better with human-derived RSM than the cosine distance method (0.70 vs. 0.42 for Qwen2_VL, and 0.51 vs. 0.49 for Llama3.1).

### B4　因子设计　·　1

模型与行为或余弦方法交叉，另有模型乘脑分析方法。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=5)　分页文本　本轮定位

> Additionally, in Fig. 2j, we compared two model probing methods: the behavioral judgment method and the cosine distance method. For the pure language model Llama3.1, the correlation between the two methods was relatively strong (r = 0.55), while for the vision-language model Qwen2_VL55 (7B version), it was lower (r = 0.38). Importantly, the behavioral judgment method aligned better with human-derived RSM than the cosine distance method (0.70 vs. 0.42 for Qwen2_VL, and 0.51 vs. 0.49 for Llama3.1).

### B6　交互作用　·　1

同一人类参照下行为与余弦差在 Qwen 和 Llama 不同，脑分析亦比较差幅。

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=11)　分页文本　本轮定位

> Visual inspection shows MLLM and human embeddings align more closely with most of the brain regions than LLM and CLIP, and the contrast of local details can also be clearly viewed. This performance difference is most obvious under searchlight RSA, and relatively moderate in voxel-wise encoding.

### C1　随机化　·　1

估噪声上限随机抽三元组，GPT对子样本随机选千题。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=15)　分页文本　原引保留

> We conducted a total of 5 comparisons, each based on randomly selecting 1,000 samples from these 2,171 samples, and finally reported the average result.

### C3　恒定　·　1

两种采集温度均0.01，同题复测不改提示。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13)　分页文本　本轮定位

> The temperature parameter, dictating response randomness in LLMs, was set to 0.01.

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13)　分页文本　本轮定位

> The temperature parameter for determining response randomness in Gemini Pro Vision was also configured to 0.01, with images displayed at 512 x 512 pixels.

### E5　提示编制与评分线索的影响　·　1

统一三元组提问、先选择再解释的指令。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13)　分页文本　原引保留

> Collecting behavioral responses from LLM. For our study, we gathered all human-used similarity judgments, totaling 4.7 million trials. To solicit responses from ChatGPT-3.5 (gpt-3.5-turbo), Llama3.1 (Meta-Llama-3.1-8B-Instruct), and GPT-4 (gpt-4-0314), we employed a prompt where each image was represented by its object name and descriptions, as image input processing was not supported by these models. These text descriptions are sourced from definitions of object names in WordNet, Google, or Wikipedia, and have been compiled and made publicly available at https://osf.io/jum2f/. For model comparison, Llama3.1 was used to collect the full sampling of triplets (91,568 trials) of the 48 typical objects. Due to cost constraints, GPT-4 only amassed a total of 2,171 trials, primarily for initial comparisons with ChatGPT-3.5. The prompt structure used was standardized: "Given a triplet of objects {[Object_A], [Object_B], [Object_C]}, which one in the triplet is the odd-one-out? Please give the answer first and then explain in detail." In practice, [Object_A], [Object_B], and [Object_C] were replaced with the respective object descriptions for each trial. The temperature parameter, dictating

### F1　统计结论效度　·　1

机会率置换，图片自助法和 FDR。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=16)　分页文本　本轮定位

> To ascertain the statistical significance of our predictions, we conducted a bootstrapping procedure, resampling the test dataset with replacement 2,000 times, and subsequently calculated the False Discovery Rate (FDR) adjusted P-values.

### F2　内部效度　·　1

随机表征同流程反证可解释性只是 SPoSE 产物。

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=32)　分页文本　本轮定位

> We constructed representations of the 1,854 object concepts using 1,000-dimensional random vectors, generated 4.7 million odd-one-out data points based on cosine distances, and then applied the SPoSE method to learn low-dimensional embeddings. Each dimension was illustrated with the top 6 images with the highest weights along this dimension. These dimensions exhibit no interpretability whatsoever. This strongly suggests that the interpretability of the dimensions obtained from LLM/MLLM is primarily attributable to the models’ representations rather than the SPoSE method itself.

### F3　构念效度　·　1

留出预测、重初始化信度及分半一致性均实际计算。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=14)　分页文本　本轮定位

> To assess the stability of the 66-dimensional embedding, we conducted 20 model runs with distinct random initializations. Evaluating each original dimension against all dimensions in the 20 reference embeddings, we identified the best-matching dimension based on the highest correlation. Consistent with previous research16 , a Fisher z-transform was applied to these correlations, averaged across the 20 reference embeddings, and then reversed to obtain a mean reliability value for each dimension across all 20 embeddings.

### F4　外部效度　·　1

THINGS 到 NSD，并说明模型和人群局限。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13)　分页文本　原引保留

> To solicit responses from ChatGPT-3.5 (gpt-3.5-turbo), Llama3.1 (Meta-Llama-3.1-8B-Instruct), and GPT-4 (gpt-4-0314), we employed a prompt where each image was represented by its object name and descriptions, as image input processing was not supported by these models.

### G1　分析单位　·　1

三元组取样计人机一致性，神经分析按人及体素。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=15)　分页文本　原引保留

> Comparison between ChatGPT-3.5 and GPT-4 was conducted directly based on their choice consistency with human on a specific set of 2,171 triplets. We conducted a total of 5 comparisons, each based on randomly selecting 1,000 samples from these 2,171 samples, and finally reported the average result.

### G3　材料作为随机效应　·　1

留一物体分类，体素预测按测试图片有放回抽2000次推断。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=16)　分页文本　本轮定位

> To ascertain the statistical significance of our predictions, we conducted a bootstrapping procedure, resampling the test dataset with replacement 2,000 times, and subsequently calculated the False Discovery Rate (FDR) adjusted P-values.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=15)　分页文本　本轮定位

> For each subject in the NSD, we built a ridge regression model to predict the fMRI response to each test image per voxel. The images of the training set are subject-specific, but the images of the test set are shared (that is, shared_1k).

### G5　研究者自由度　·　1

交代既有人类排除、图像替换和跨类物体剔除。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13)　分页文本　本轮定位

> In some trials, the Gemini Pro Vision model refused to respond because it believed that the given images contained some unknown sensitive information. In this case, we applied a method akin to image replacement to address the issue.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=14)　分页文本　本轮定位

> Objects falling into multiple categories were excluded from the analysis, resulting in the removal of 9 categories.

### J8　解码采样与随机波动　·　1

温度0.01，抽样后每题14至25次。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13)　分页文本　原引保留

> and [Object_C] were replaced with the respective object descriptions for each trial. The temperature parameter, dictating response randomness in LLMs, was set to 0.01. Because of the well-structured nature of the model’s responses, we parsed the model choice from the first sentence of their response using string matching. To assess the upper limit of predictability

### J14　结构化输出与格式约束　·　1

取首句匹配，视觉题另提位置字段。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13)　分页文本　本轮定位

> Since the model’s responses are well structured, we extracted the keyword about the position of the object in its answers (e.g., "left," "middle," or "right") to determine the model’s choice.

### J16　模型作为被试的范式定位　·　1

直接迁移人类异类判断并对照行为和神经表示。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=2)　分页文本　原引保留

> To compare LLMs’ mental representations with humans, we adopted the triplet odd-one-out task, effective for modeling human mental dimensions10, 16, 17, 38, 51 (Figs.

### J19　评估可复现性与版本依赖　·　1

GPT-4-0314 与 Llama3.1-8B-Instruct 明确。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=13)　分页文本　原引保留

> To solicit responses from ChatGPT-3.5 (gpt-3.5-turbo), Llama3.1 (Meta-Llama-3.1-8B-Instruct), and GPT-4 (gpt-4-0314), we employed a prompt where each image was represented by its object name and descriptions, as image input processing was not supported by these models.


## 未采纳的线索及排除依据

### C5　纳入为变量　·　0

用两套分半信度校正相关的衰减，未将信度作为协变量或分层因素。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=14)　分页文本　本轮定位

> To estimate human consistency, following previous work58 , we computed the Pearson correlation on the behavioral RSMs from the model (m) and the human (h) and we then divide that raw Pearson correlation by the geometric mean of the split-half internal

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_121.pdf#page=15)　分页文本　本轮定位

> reliability measured for each system as follows: ρ̃(m, h) = q ρ(RSMm , RSMh ) ρ(RSMmhal f1 , RSMmhal f2 )ρ(RSMhhal f1 , RSMhhal f2 ) , (2)

