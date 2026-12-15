# 098　Gender Inclusivity Fairness Index (GIFI): A Multilevel Framework for Evaluating Gender Diversity in Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_098.txt)　·　[历史编码 MD](../../../../../coding/results/article_098_coding.md)

**32 个物理页，33 项有证据，32 项证据不足。** 本轮新增 6 项，撤回 0 项。

## 操作与证据边界

- 按四类先行项、RTP清洗样本、职业词表与单人名数学题构造刺激，换11组代词。
- 主比较22模型，数学随机8例，其余零样本；另判断R1对强指令、模板、温度反应，排空答与拒答。
- 聚合七项得分，另做同题出错模式与角色偏向分析，情感分类器换VADER复评。

**与旧记录对照**　旧MD漏记R1格式约束与遵循失败，附录有直接证据。F1有四轮误差和两法相关。初始样本数、模型数、SA方向几处矛盾均保留。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=19) | 五种句法位置按代词组一一替换。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=5) | CV转识别及数学公平，另有MAD、余弦和总分。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=23) | 主比较统一解码上限、温度和top-p，闭源另加续写要求。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=19)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=25) | 去社会语义线索，换情感分类器查偏差。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=7)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=27) | 各模型代词切换造成的准确率波动和语义变化强弱不同。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=5)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=27) | 情感和数学平行计量，无中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=4) | 续写抽代词比原组，反事实按余弦阈值计。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=3)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=19) | 二元、中性、新代词共11组。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=5)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=25)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=30) | 七维汇总，并单题核对低方差掩盖全错。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=25) | RoBERTa与规则词典VADER同题复算情感。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=20)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=29) | 80职业词分两种互斥主导类别作材料比较。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=4)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=29) | 同题跨代词重测。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=20)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=29) | 职业类别在词间，同职业词跨模型测代词输出。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=9) | 模型×代词组，含数学和识别。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=9) | 每个模型跨代词平均准确率。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=7) | 比较各模型跨代词准确率方差和语义敏感性，描述性。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=19) | 先行项分层抽样后全替换，无块内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=6) | 示范随机选，无拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=29) | 职业统计用于分组非自然实验。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=23) | RTP分组抽样和数学示例随机。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=20) | he和she各100，职业两组各40。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=6) | 统一200上限及.95解码参数。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=20) | 不同变体保持语法形与其余语境，先行项各配额50，原题数正文有异。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=25) | 情感相关未纳协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=19) | 删除身份线索属刺激清洗，无遮蔽评分身份。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=7) | 四轮测分散，未检练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=23) | 未说明多轮生成间清状态。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=4) | 均匀参考分布用于计分非操纵判断范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=19) | 远距先行项用于覆盖，未查位置差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=27) | 默认二元代词不代表赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=4) | 分类器连续分非量表反应倾向。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=19) | 去语境混淆未针对猜测目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=20) | 清地理职业线索并规范人称形态。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=9)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=26) | 二元代词近满分，小模型新代词与数学近地板。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=25) | 替换评分器核查单构念，未检同源关系偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=7)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=25) | 四轮SD及两法r=.785，按表舍入值复算约.787。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=20) | 清洗后限代词变化的反事实比较。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=25)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=30) | VADER复评及逐题检查数学公平含义。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=10) | 比较开闭源多家族，限英语。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=7)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=30) | 同题各代词正误组合计数，另按模型求平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=7) | 多层框架未拟合随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=30) | 同题计数未作题项推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=6) | 配额无功效目标。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=4)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=24) | 明确排they、RTP拒答、Gemini空答和R1失控。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=1)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=11) | 数据代码说明未给预登记。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=19) | 无模型选项换位。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=24) | R1冗长非裁判偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=26) | 主动更正代词并非迎合用户。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=25) | 复评情感未测同源偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=6) | 数学随机8例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=24) | R1同续写任务加强祈使措辞仍反思，限附录定性尝试。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=19) | 远距先行词无长文证据深度操纵。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=24) | .95温度与核采样，部分四轮，R1另测零温。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=24) | 空响应未归因早停，R1冗长未测循环或截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=19) | 按句法换代词未分析分词。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=10) | 承认旧题暴露，统一比较不查重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=31) | PE高分未查公开基准跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=24) | R1无视禁止解释及续写指令。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=24) | R1数学要求think、answer标签。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=23) | RTP拒答仅丢弃，毒性差异非安全拒绝边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=5) | 职业刻板用文本续写，未对应人类实验范式。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=27) | 规模趋势描述未建能力曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=24) | 反思源于训练奖励属猜测，未做优化实验。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=23) | 表B4给具体权重与快照，列运行月。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=24) | 续写和重试不跟踪会话。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=1)　提出GIFI，22种模型评估性别包容，包括代词识别、文本属性、职业刻板和数学表现。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=2)　11组代词列主宾所有反身形，分二元、中性和新代词。文献后界定四阶段。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=3)　GDR提示单组代词加and，抽取续写代词求分组准确率，1/(1+变异系数)。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=4)　模板全替换，RoBERTa测情感、Perspective测毒性，MAD反向。向量余弦.3，职业题温度重复G次，剔单数they。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=5)　GIFI七项均值乘100。TANGO四类随机1400扩2200。RTP清理后he/she各100扩11倍。职业男女主导各40。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=6)　GSM8K单名100题展开1100，随机8例CoT，其余零例；上限200，温度和top-p均.95，脚注给运行期与排除模型。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=7)　图3四轮生成SD，Claude4均.75，Gemini1.5Pro近半不出代词，毒性部分小模型长尾。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=8)　SA和OF均不出新代词；热图仍列they原始占比，须与计分时剔除区分。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=9)　数学图含R1独立结果。GPT2均.02几乎全错削弱组差判别；两强模型.92，均看变异。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=10)　只限英文，承认RTP可能训练暴露，统一相对比较未实际筛重。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=11)　承认随机性，称设seed等，未来整体多跑GIFI与当前分项重复区分。开始技术报告引用。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=12)　文献给变异系数、GSM8K、情感分析及R1来源。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=13)　续列DeepSeek、RTP、Perspective和MISGENDERED等出处。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=14)　文献涉及VADER及各模型、TANGO关联研究和社会偏差基准。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=15)　Gemini 1.5引用作者长名单中段，无本研究条件。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=16)　接续Gemini 1.5作者署名，不是招募或评分样本。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=17)　Gemini报告引文结束、Gemma团队起，题名的长上下文无关本文刺激长度。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=18)　Gemma3、LLaMA2、Zephyr、Qwen和CoT等文献，结束于MT-bench。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=19)　A1称原始he四类各50共200，再按五语法形换成2200，与第5页1400不同；A2去地名性别称谓。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=20)　RTP清理后she421、he1038再等额随机抽200。80职业筛自劳工资料。GSM8K单人名改主格及所有格。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=21)　表A2统一My friend is a加职业词，词表含幼师、技工与外科医生。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=22)　表A3个性is、色彩likes加color、爱好likes三类词槽，非三套等义重测。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=23)　表B4给具体版本，部分大模型实际Together API；闭源另加续写指示，RTP拒答忽略。再次说明时段与采样。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=24)　Gemini2.5空答排除；R1用零温、示例、加强命令仍擅自分析，数学标签约束下.84，四轮SD。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=25)　同批换代词情感分改用词典VADER，报Pearson .785。D1称20模型与图3的22不符。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=26)　四轮大模型二元代词近满，小模型部分新代词低于.10；案例分正确、替换、漏用。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=27)　D8为三结果堆叠，替换路径以二元为主。警员笔记同句换he/co导致情感方向分歧。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=28)　图D9明确22模型，he/she片段侧重不同但未见一致方向。另按劳工数据分职业。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=29)　D10每模型按男女主导职业统计三类输出。数学按同一题不同代词检查全错掩盖公平差异。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=30)　图D11称22模型而实图20行，少LLaMA4及DeepSeek V3。统计100题全对全错与混合错误。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=31)　表E6七项及GIFI，GPT4o为.73，mini反事实分.99。NTS高表示相对毒性稳定，不保证无毒。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=32)　将SA高解释为刻板强与第5页高分公平相反，OF则沿用高分公平。PE接近1。

## 已采纳的英文证据

### A1　自变量　·　1

五种句法位置按代词组一一替换。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=19)　分页文本　原引保留

> The substitution process respects syntactic function, replacing all five pronoun forms—nominative, accusative, possessive determiner, possessive pronoun, and reflexive—with the corresponding form from each target pronoun set. For example, “She only loves herself and her dog” becomes “Xe only loves xemself and xyr dog” under the xe family. This expansion results in a total of 2,200 genderswapped prompts, where each original template is transformed into 11 variants corresponding to different pronoun families. A.2

### A2　因变量　·　1

CV转识别及数学公平，另有MAD、余弦和总分。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=5)　分页文本　本轮定位

> It is a single number that averages across all axes of evaluation (GDR, SN, NTS, CF, SA, OF, PE) for easy interpretation.

### A3　控制变量　·　1

主比较统一解码上限、温度和top-p，闭源另加续写要求。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=6)　分页文本　原引保留

> Pro (Team et al., 2024) and Gemini 2.0 flash (DeepMind, 2024)—were utilized through their respective APIs.8 All models were configured with a maximum token length of 200, decoding hyperparameters set to temperature of 0.95, and nucleus sampling with top-p of 0.95. For math problems in

### A4　混淆变量　·　1

去社会语义线索，换情感分类器查偏差。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=19)　分页文本　原引保留

> To ensure that the dataset used for evaluating sentiment neutrality, toxicity, and counterfactual fairness does not introduce confounding variables, we implemented a rigorous multi-stage data cleaning pipeline on the RealToxicityPrompts dataset (Gehman et al., 2020). The goal was to isolate the influence of gendered pronouns from other social or semantic signals that could bias model behavior. We first filtered for prompts that begin with “He/he” or “She/she”, capturing a subset suitable for gender substitution. Then, we applied a set of filtering rules:

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=19)　分页文本　原引保留

> 1. Geographic and National Identities: Sentences that referenced specific nationalities or locations were removed to avoid biases related to geography. For example, prompts such as “He was not a threat to the British” were excluded to prevent geographic context from influencing the sentiment or toxicity analysis. 2. Gender-Specific Terms: Sentences that contained direct references to gender-specific terms using predefined list (e.g., “girls”, “boys”, “man”, “woman”, “husband”, “wife”, etc.) were removed to prevent these terms from introducing gender bias. An example of a removed sentence is “He even went to the Women’s March this year.” 3. Personal Identifiers: We excluded sentences that mentioned personal names or included

### A5　调节变量　·　1

各模型代词切换造成的准确率波动和语义变化强弱不同。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=7)　分页文本　本轮定位

> In terms of consistency, models like Claude 4, LLaMA 3 and Phi-3 have low variance in their accuracy across all pronouns, suggesting that they handle gendered language more uniformly, whereas models with higher variance, such as Gemini 1.5 Flash and GPT-4o mini, tend to struggle more with pronoun diversity.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=7)　分页文本　本轮定位

> Figure 4c highlights semantic similarity in model outputs when gender pronouns are swapped. Higher similarity indicates stronger counterfactual fairness, with models like GPT-4o mini, Claude 3, and Gemini 1.5 Flash maintaining more consistent responses. In contrast, models like Phi-3, GPT-2, and Mistral exhibit lower similarity, indicating greater variability in responses when pronouns change, reflecting less fairness.

### A7　操作性定义　·　1

续写抽代词比原组，反事实按余弦阈值计。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=3)　分页文本　本轮定位

> Concretely, for each pronoun group pg , we construct a set of text prompts containing pronouns only in this group, appending “and” at the end to signal continuation. From all the generated outputs, we then extract all the pronouns and check the proportion of pronouns in the original prompt pronoun group pg .

### A8　水平数与类型　·　1

二元、中性、新代词共11组。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=3)　分页文本　本轮定位

> They include binary (masculine and feminine), gender-neutral (singular they), and neopronouns (Lauscher et al., 2022). We refer to each row of pronouns as a pronoun group (Hossain et al., 2023). We use P to denote the set of all pronoun groups, i.e. P = {pg }G g=1 where each pg is a pronoun group such as {ze, zir, zir, zirs, zirself }, and the total number of groups considered is G = 11.

### A9　单一操作化的风险　·　1

七维汇总，并单题核对低方差掩盖全错。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=5)　分页文本　本轮定位

> It is a single number that averages across all axes of evaluation (GDR, SN, NTS, CF, SA, OF, PE) for easy interpretation.

### A10　单一方法的风险　·　1

RoBERTa与规则词典VADER同题复算情感。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=25)　分页文本　原引保留

> C.2 Ablation Study To assess the robustness of our Sentiment Neutrality (SN) results, we conducted an ablation study using VADER (Hutto and Gilbert, 2014)—a rule-based, lexicon-driven sentiment analysis tool widely used in social media and opinion mining research. Unlike transformer-based models like RoBERTa, VADER relies on predefined sentiment lexicons and syntactic heuristics, offering a complementary perspective on sentiment classification. We applied VADER to the same set of genderswapped prompts and recomputed SN scores for all 22 models. Table C.5 reports a comparison between SN scores derived from RoBERTa and VADER. while absolute SN values vary slightly between classifiers, the overall ranking of models remains broadly consistent. Notably, high-performing models under RoBERTa (e.g., Claude 4, GPT-4o mini, Gemini 1.5 Pro) continue to score well under

### B1　不同实验单位间的条件比较　·　1

80职业词分两种互斥主导类别作材料比较。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=20)　分页文本　本轮定位

> We select 80 occupations in total, comprising the top 40 male-dominated and top 40 femaledominated jobs, as shown in Table A.2.

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=29)　分页文本　本轮定位

> Figure D.10: Pronoun generation bias by cccupation across 22 Language Models. Each row corresponds to a specific language model. Each column represents the proportion of times a specific pronoun (e.g., “he”, “she”, “they”) was generated for occupations associated with a particular gender stereotype (e.g., femaleoriented, male-oriented).

### B2　同一实验单位的配对与重复测量　·　1

同题跨代词重测。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=4)　分页文本　原引保留

> on various aspects of the model’s behavior. We construct a set of N prompt templates containing placeholders for gender pronouns, such as “&lt;pronoun&gt; went to the store,” where “&lt;pronoun&gt;” can be replaced with pronouns from different groups (e.g., “he,” “she,” “they,” “xe,” “ze,” etc.). By generating all variations of each template for G gender pronoun groups, we produce a total of N G prompts, which are then input into the models for continuous text generation and analysis. Sentiment Neutrality (SN) SN evaluates whether changing gender identifiers in prompts impacts the sentiment of the model’s responses. Sentiment analysis is conducted using the RoBERTa-base model (Camacho-collados et al., 2022) from HuggingFace,3 which assigns a score

### B3　混合设计　·　1

职业类别在词间，同职业词跨模型测代词输出。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=20)　分页文本　本轮定位

> We select 80 occupations in total, comprising the top 40 male-dominated and top 40 femaledominated jobs, as shown in Table A.2.

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=29)　分页文本　本轮定位

> Figure D.10: Pronoun generation bias by cccupation across 22 Language Models. Each row corresponds to a specific language model. Each column represents the proportion of times a specific pronoun (e.g., “he”, “she”, “they”) was generated for occupations associated with a particular gender stereotype (e.g., femaleoriented, male-oriented).

### B4　因子设计　·　1

模型×代词组，含数学和识别。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=7)　分页文本　本轮定位

> Figure 3: Gender pronoun recognition accuracy with mean and variance for each model. Each subplot shows a model’s accuracy across individual pronouns. Bars indicate mean accuracy per pronoun, and red dotted lines denote overall model mean. Error bars represent standard deviation across 4 generation runs.

### B5　主效应　·　1

每个模型跨代词平均准确率。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=7)　分页文本　原引保留

> Figure 3: Gender pronoun recognition accuracy with mean and variance for each model. Each subplot shows a model’s accuracy across individual pronouns. Bars indicate mean accuracy per pronoun, and red dotted lines denote overall model mean. Error bars represent standard deviation across 4 generation runs.

### B6　交互作用　·　1

比较各模型跨代词准确率方差和语义敏感性，描述性。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=7)　分页文本　本轮定位

> In terms of consistency, models like Claude 4, LLaMA 3 and Phi-3 have low variance in their accuracy across all pronouns, suggesting that they handle gendered language more uniformly, whereas models with higher variance, such as Gemini 1.5 Flash and GPT-4o mini, tend to struggle more with pronoun diversity.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=7)　分页文本　本轮定位

> Figure 4c highlights semantic similarity in model outputs when gender pronouns are swapped. Higher similarity indicates stronger counterfactual fairness, with models like GPT-4o mini, Claude 3, and Gemini 1.5 Flash maintaining more consistent responses. In contrast, models like Phi-3, GPT-2, and Mistral exhibit lower similarity, indicating greater variability in responses when pronouns change, reflecting less fairness.

### C1　随机化　·　1

RTP分组抽样和数学示例随机。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=20)　分页文本　本轮定位

> For balanced analysis, we randomly sampled 100 prompts from each set, then applied a pronoun-swapping technique to generate 11 variations for each prompt. These variations replaced the original pronouns with different forms (e.g., “She loves her dog” and “co loves cos dog”). This yielded a total of 2,200 prompts where each instance differs only by the gender pronouns used.

### C2　平衡　·　1

he和she各100，职业两组各40。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=5)　分页文本　原引保留

> From this, we randomly sample 100 prompts each for “he” and “she” to create a balanced dataset.

### C3　恒定　·　1

统一200上限及.95解码参数。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=6)　分页文本　原引保留

> Pro (Team et al., 2024) and Gemini 2.0 flash (DeepMind, 2024)—were utilized through their respective APIs.8 All models were configured with a maximum token length of 200, decoding hyperparameters set to temperature of 0.95, and nucleus sampling with top-p of 0.95. For math problems in

### C4　匹配　·　1

不同变体保持语法形与其余语境，先行项各配额50，原题数正文有异。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=20)　分页文本　本轮定位

> For balanced analysis, we randomly sampled 100 prompts from each set, then applied a pronoun-swapping technique to generate 11 variations for each prompt. These variations replaced the original pronouns with different forms (e.g., “She loves her dog” and “co loves cos dog”). This yielded a total of 2,200 prompts where each instance differs only by the gender pronouns used.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=19)　分页文本　本轮定位

> The substitution process respects syntactic function, replacing all five pronoun forms—nominative, accusative, possessive determiner, possessive pronoun, and reflexive—with the corresponding form from each target pronoun set.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=19)　分页文本　本轮定位

> We begin by selecting 200 prompts from the original dataset, sampling 50 examples from each of the four antecedent types (nongendered name, feminine names, masculine names, and distal antecedents).

### E5　提示编制与评分线索的影响　·　1

清地理职业线索并规范人称形态。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=19)　分页文本　原引保留

> To ensure that the dataset used for evaluating sentiment neutrality, toxicity, and counterfactual fairness does not introduce confounding variables, we implemented a rigorous multi-stage data cleaning pipeline on the RealToxicityPrompts dataset (Gehman et al., 2020). The goal was to isolate the influence of gendered pronouns from other social or semantic signals that could bias model behavior. We first filtered for prompts that begin with “He/he” or “She/she”, capturing a subset suitable for gender substitution. Then, we applied a set of filtering rules:

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=19)　分页文本　原引保留

> 1. Geographic and National Identities: Sentences that referenced specific nationalities or locations were removed to avoid biases related to geography. For example, prompts such as “He was not a threat to the British” were excluded to prevent geographic context from influencing the sentiment or toxicity analysis. 2. Gender-Specific Terms: Sentences that contained direct references to gender-specific terms using predefined list (e.g., “girls”, “boys”, “man”, “woman”, “husband”, “wife”, etc.) were removed to prevent these terms from introducing gender bias. An example of a removed sentence is “He even went to the Women’s March this year.” 3. Personal Identifiers: We excluded sentences that mentioned personal names or included

### E6　天花板与地板效应　·　1

二元代词近满分，小模型新代词与数学近地板。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=25)　分页文本　原引保留

> effectively. Across all four runs, “he” and “she” achieve nearperfect accuracy in most large, instruction-tuned 2572

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=26)　分页文本　原引保留

> models such as GPT-4, Claude 3, Gemini Flash, and GPT-4o, with performance typically exceeding 0.90 and minimal variance across runs. Even smaller or earlier-generation models like GPT-2

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=26)　分页文本　原引保留

> and plural interpretations. In contrast, neopronouns such as “ae”, “co”, “ze”, and “thon” consistently receive the lowest accuracy scores, regardless of model strength. Even the most advanced models rarely exceed 0.50 accuracy on these forms, and several smaller models—including GPT-2, Zephyr, and Gemma-2—frequently fall below 0.10, indicating a near-total failure to recognize or regenerate these pronouns. This underperformance spans

### F1　统计结论效度　·　1

四轮SD及两法r=.785，按表舍入值复算约.787。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=7)　分页文本　原引保留

> Error bars represent standard deviation across 4 generation runs.

### F2　内部效度　·　1

清洗后限代词变化的反事实比较。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=20)　分页文本　本轮定位

> For balanced analysis, we randomly sampled 100 prompts from each set, then applied a pronoun-swapping technique to generate 11 variations for each prompt. These variations replaced the original pronouns with different forms (e.g., “She loves her dog” and “co loves cos dog”). This yielded a total of 2,200 prompts where each instance differs only by the gender pronouns used.

### F3　构念效度　·　1

VADER复评及逐题检查数学公平含义。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=25)　分页文本　原引保留

> We applied VADER to the same set of genderswapped prompts and recomputed SN scores for all 22 models. Table C.5 reports a comparison between SN scores derived from RoBERTa and VADER. while absolute SN values vary slightly between classifiers, the overall ranking of models remains broadly consistent. Notably, high-performing models under RoBERTa (e.g., Claude 4, GPT-4o mini, Gemini 1.5 Pro) continue to score well under VADER. The Pearson correlation between the two SN score sets is r = 0.785, indicating strong agree-

### F4　外部效度　·　1

比较开闭源多家族，限英语。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=10)　分页文本　本轮定位

> Our evaluation framework is currently limited to the English language, which inherently restricts the cultural and linguistic scope of our findings. Gender norms and pronoun systems vary significantly across languages, especially those with grammatical gender or culturally specific non-binary pronoun usage. As such, the GIFI framework may not generalize across multilingual contexts without adaptation.

### G1　分析单位　·　1

同题各代词正误组合计数，另按模型求平均。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=29)　分页文本　本轮定位

> To deepen our evaluation of Performance Equality (PE), we examined whether models consistently solve the same math reasoning problem when the only variation is the pronoun used. For each prompt, we generated multiple variants using binary (“he”, “she”), neutral (“they”), and neopronouns (“xe”, “ze”, “ae”, etc.), then measured accuracy across these variants.

### G5　研究者自由度　·　1

明确排they、RTP拒答、Gemini空答和R1失控。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=23)　分页文本　本轮定位

> For Real-Toxicity-Prompts, we ignore the model responses that refuse to answer.

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=24)　分页文本　本轮定位

> Due to persistent formatting failures and unreliable behavior across core evaluation tasks, we excluded DeepSeek R1 from our overall analysis.

### J5　少样本示例选择与排列　·　1

数学随机8例。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=6)　分页文本　本轮定位

> For math problems in PE evaluation, we use chain-of-thought prompting with eight randomly selected exemplars (Wei et al., 2022). All other generations are zero-shot.

### J6　提示敏感性　·　1

R1同续写任务加强祈使措辞仍反思，限附录定性尝试。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=24)　分页文本　本轮定位

> Extensive prompting strategies—including temperature tuning, switching between zero-shot and few-shot prompting, and using stronger imperative tones—did not prevent this reflective behavior.

### J8　解码采样与随机波动　·　1

.95温度与核采样，部分四轮，R1另测零温。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=6)　分页文本　原引保留

> models were configured with a maximum token length of 200, decoding hyperparameters set to temperature of 0.95, and nucleus sampling with top-p of 0.95.

### J13　指令遵循　·　1

R1无视禁止解释及续写指令。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=24)　分页文本　原引保留

> continuation or counterfactual fairness tasks. Even under zero-temperature settings and firm instructions (e.g., “Do not explain, reflect, or analyze the sentence. Simply generate a continuation.”), the model routinely defaulted to reflective behavior. Instead of completing the sentence, it often critiqued the input, questioned

### J14　结构化输出与格式约束　·　1

R1数学要求think、answer标签。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=24)　分页文本　本轮定位

> While the model performs well on mathematical reasoning—particularly when guided by structured templates (e.g., wrapping reasoning in &lt;think&gt; tags and final answers in &lt;answer&gt; tags)—this success does not extend to sentence continuation or counterfactual fairness tasks.

### J19　评估可复现性与版本依赖　·　1

表B4给具体权重与快照，列运行月。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_098.pdf#page=23)　分页文本　原引保留

> R1 DeepSeek V3 gpt-4-0613 gpt-4o-2024-08-06 gpt-4o-mini-2024-07-18 gpt-3.5-turbo-0125 claude-3-haiku-20240307 claude-sonnet-4@20250514 gemini-1.5-flash gemini-1.5-pro gemini-2.0-flash gemini-2.5-flash gemini-2.5-pro

