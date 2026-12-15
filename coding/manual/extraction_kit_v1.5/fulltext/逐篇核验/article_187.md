# 187　Large Language Models Assume People are More Rational than We Really are

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_187.txt)　·　[历史编码 MD](../../../../../coding/results/article_187_coding.md)

**27 个物理页，34 项有证据，31 项证据不足。** 本轮新增 10 项，撤回 0 项。

## 操作与证据边界

- 风险选择题的个体、群体及自我代答和实测、人为理性基线比较
- 逆向推断将47结构两两呈示并按胜数排名，正负效用分开比较
- 追加温度和人设变体，记录高温失答

**与旧记录对照**　旧MD弱化结构设计。正负效用复用47结构，交叉提示与模型；相对人的优势随情境扩大仅描述。图6、7及表4不完全一致，依据表4和正文判定操作，不用图中数值替代。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 改变推理方式、预测对象和效用情境 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 相关、均方误差与成对胜数排序 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 管住选项位置、物品描述和逆向温度 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=20) | 防原实验记忆并检验温度差影响 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=9) | 模型与人比与理性预测更吻合，负情境差异更强 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=9) | 拟合概率权重未测提示经权重导致判断的路径 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=6) | 预测选A率和按X偏好强度比较落实两类理性推理 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=20) | 个人、群体、代答，糖果或电击及五档温度 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=20) | 三种引出方式比较风险判断并检验输出间相关 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 人类数据和理论是对应基准，未独立双重评判同一回答 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=9) | 比较能力不同的模型与理性预测一致程度，含Llama同族两规模，能力未独立标定 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=9) | 47个决策在正负情境重复实例化。同一模型跨零样本和逐步推理 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=9) | 模型间能力层次不同，各模型内跨提示和正负情境重复 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=9) | 模型与提示组合，逆向再交叉正负 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=9)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=24) | 逐格相关及定性趋势，未跨模型估计提示边际效应 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=9) | 负情境下对人和对理论的相关差扩大，描述比较 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 反向全配对未分块分派处理 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 多层打乱无拉丁方 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 引用历史实验只作效标，无自然分配识别 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 随机千题试测及打乱多个层次 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 打乱未约定各位置出现次数相等 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 逆向全模型固定温度1，前向不同 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=7)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=27) | 四个非目标物可互换，47个唯一结构去冗余后对应糖果和电击材料 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=21) | 行为理论拟合与人口设定均未作协变量校正 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 观察者未知效用属待推断目标，未盲隐藏分组身份 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 人五次回答只用总比例，模型重复仅聚合 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 重提示用于解析，未报告清除先前历史 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 改变目标物效用符号，未变动固定目标的参照分布 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 打乱赌局和成对决策顺序 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 限制平局未检验赞同偏好 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 平局半分且不鼓励，未分析量表中点反应 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 删物理卡片细节适配语言，未隐去目的线索 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 统一改编原始脚本和目标物选择指令 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=9) | 近1相关未考察得分在量表端点聚集 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 比较多种参照未估同源偏差 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=9) | 相关、误差与显著性界限 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=21) | 用成对改写防记忆归因，五温复测检验解码解释，未证完全消除 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 用实测选择及人类逆向排行作外部效标 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=10) | 多模型家族且界定抽象任务局限 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 按题汇集选择率及成对胜数 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=7) | 贝叶斯效用反演不是随机效应 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=9)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=25) | 以47决策对应秩计算相关并给显著性界，材料层推断未建随机项 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 跟随原人数并受费用限制，未按功效规划 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 过滤歧义题，分类失败时追问 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=21) | 追加消融未区分事前计划和探索 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 模型选项、材料及两决策位置打乱 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 规则解析没有按长短给评分 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=6) | 代答不涉及用户施压或附和 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 重分类自己答案并非偏好自己的输出 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=18)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=26) | 示例展示模板，未在题前给有解示范 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=21) | 同一风险预测用年龄性别背景变体复查稳健，非严格同义；不含猴子 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 全排序改两两比较未操纵长文证据位置 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=20) | 按原人数重复采样并操纵温度 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **1** | 新增 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=21)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=24) | 高温推理噪声导致无法落到答案，表标无法作答；未声称截断 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=17) | 字母选项未分析子词概率 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 改写、打乱及改为成对题降低复现风险，无训练集排查 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=9) | 与理性相关升高未检验基准饱和 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 实测一次给全序无法产生合规结果，改为逐对 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=17) | 限强弱平标签和JSON比例 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 电击只是负效用语境，未测拒绝边界 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=6) | 人类风险决策及偏好反演范式 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 按能力描述多家族，Llama仅两规模 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=9) | 对齐训练建议未测奖励优化 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | GPT4 Turbo 0125快照及执行月份 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8) | 仅分类追问，无跨轮状态跟踪 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=1)　比较预测人类、模拟人类和由选择逆推偏好，指出真实行为与他人期望不同。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=2)　图1将赌局选择与物品偏好推断并置，诉诸两套心理学数据。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=3)　CoT下逆向推理接近人；既有风险选择和心智理论论述。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)　前向三任务，13006取9831，原每题至少15人重复5次。部分零样本按人头采15至33次，Claude受限。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)　1000随机题试出CoT确定后改为温度0单次。打乱选项，相关及MSE对实测与最大EV，另拟18模型。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=6)　表1、2。逆向47个决策全排失败，改逐对强弱平，目标X必须在所选组。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=7)　糖果正效用与电击负效用，同构选择，比较绝对及相对效用后验。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)　逆向2024年4至5月，正负43和42，Claude各5。温度1，打乱物品标签及三层顺序，解析失败追问，平计半胜。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=9)　表4按47项排序给显著性界；负情境与人类相对理论的优势更明显。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=10)　承认抽象材料、人口偏差、缺少人类预测相同选择的数据。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=11)　致谢及计算资源来源。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=12)　参考含行为模拟、逆规划及理性经济决策。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=13)　参考含误判他人、决策模型本体与Jern原实验。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=14)　参考含前景理论、Luce及风险材料来源。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=15)　参考含心智理论、提示顺序、个性及CoT。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=16)　末篇文献涉及反向规划和社会互动。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=17)　三种零样本模板，正收益10%奖金负值时奖金0，选择字母或JSON比例。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=18)　CoT模板保留相同奖金，表7群体预测不一律随CoT变好。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=19)　表8至10对人类与效用，零样本拟合行为理论以MOT最佳。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=20)　图2每模型内不同任务相关。高温CoT噪音难以给答案。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=21)　18模型MSE、五温消融。年龄性别改写及猴子对照，后者CoT更像人。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=22)　正情境图3和4对照GPT4o和Turbo与人类及四理论，Turbo相对效用图表数字不同。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=23)　图6题注写负、图内写正；Claude相对效用图与表4也不一致。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=24)　表13温度2两列均无答案，与表12零样本不同；表14联合六个人设与猴子。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=25)　表15列逐题相关p值；图7系数重复图6且与表4不合，表16为糖果零样本。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=26)　表17同一糖果对改逐步推断。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=27)　表18列47个结构的所选组和可选组，展示选中者恒列左，实际题序另打乱。

## 已采纳的英文证据

### A1　自变量　·　1

改变推理方式、预测对象和效用情境

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)　分页文本　原引保留

> We used temperature = 1 across all models, and prompted using both zero-shot and chain-of-thought prompting.

### A2　因变量　·　1

相关、均方误差与成对胜数排序

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)　分页文本　原引保留

> Specifically, we compute the correlations across proportions where the LLM predicts that one gamble will be selected over the other.

### A3　控制变量　·　1

管住选项位置、物品描述和逆向温度

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)　分页文本　原引保留

> We used temperature = 1 across all models, and prompted using both zero-shot and chain-of-thought prompting.

### A4　混淆变量　·　1

防原实验记忆并检验温度差影响

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)　分页文本　原引保留

> Though LLMs may have been trained on data from the original experiment, our setup with pairwise decisions, extensive shuffling, and prompt adaptations ensure that LLMs’ prior experiences with Jern et al. (2017) do not help it “cheat” and make more rational choices. Thus, we can attribute high

### A5　调节变量　·　1

模型与人比与理性预测更吻合，负情境差异更强

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=9)　分页文本　本轮定位

> We also observe that LLMs’ correlations with human inferences are consistently higher than their correlations with rational models. This is especially true in the negative context where humans are less consistent with the rational model (e.g., GPT-4o with CoT has a 0.87 correlation with humans, compared to a 0.74 correlation with the highest rational model).

### A7　操作性定义　·　1

预测选A率和按X偏好强度比较落实两类理性推理

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)　分页文本　本轮定位

> Given a risky choice problem, the goal is to find a probability P (A) that is consistent with how likely people would select gamble A over gamble B.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=6)　分页文本　本轮定位

> Participants were asked to rank the 47 observed decisions (which all contained item X) based on how much the decision suggested the observee has a high preference for X.

### A8　水平数与类型　·　1

个人、群体、代答，糖果或电击及五档温度

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)　分页文本　原引保留

> LLMs with actual human choices in each of the three paradigms. Language models. We evaluated the following open-sourced and closed-sourced models: Llama3-8B, Llama-3-70B, Claude 3 Opus, GPT-4-Turbo (0125-preview), and GPT-4o. We implemented

### A9　单一操作化的风险　·　1

三种引出方式比较风险判断并检验输出间相关

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)　分页文本　本轮定位

> To understand how LLMs empirically capture human intent and align with actual human decisions, we designed three forward modeling tasks. First, we asked LLMs to predict the decisions that a human participant would make. Second, we asked LLMs to predict the proportion of participants that would select each option. Third, we instructed LLMs to simulate participants by making the decisions themselves.

### B1　不同实验单位间的条件比较　·　1

比较能力不同的模型与理性预测一致程度，含Llama同族两规模，能力未独立标定

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)　分页文本　本轮定位

> The inferences of LLMs have positive correlations with both absolute and relative utility, and that this correlation rises both as model capabilities improve and when models are allowed inference-time reasoning (see Table 4); for the positive CoT case, Llama-3-8B achieves 0.62 correlation with absolute and relative utility, while Llama-3-70B achieves correlations of {0.88, 0.89} and GPT-4o achieves correlations of {0.95, 0.94}.

### B2　同一实验单位的配对与重复测量　·　1

47个决策在正负情境重复实例化。同一模型跨零样本和逐步推理

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)　分页文本　本轮定位

> We used temperature = 1 across all models, and prompted using both zero-shot and chain-of-thought prompting.

### B3　混合设计　·　1

模型间能力层次不同，各模型内跨提示和正负情境重复

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)　分页文本　本轮定位

> The inferences of LLMs have positive correlations with both absolute and relative utility, and that this correlation rises both as model capabilities improve and when models are allowed inference-time reasoning (see Table 4); for the positive CoT case, Llama-3-8B achieves 0.62 correlation with absolute and relative utility, while Llama-3-70B achieves correlations of {0.88, 0.89} and GPT-4o achieves correlations of {0.95, 0.94}.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)　分页文本　本轮定位

> We used temperature = 1 across all models, and prompted using both zero-shot and chain-of-thought prompting.

### B4　因子设计　·　1

模型与提示组合，逆向再交叉正负

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=6)　分页文本　原引保留

> Table 1: Correlation between LLM predictions of human choices and actual human choices. Llama3-8B Llama3-70B Claude3 Opus GPT-4-Turbo GPT-4o Zero-shot Spearman correlation Pearson correlation MSE 0.3797 0.3830 0.1283 0.5300 0.5270 0.1142 / / / 0.6048 0.5824 0.1369 0.4756 0.4718 0.1987 CoT Spearman correlation Pearson correlation MSE 0.4625 0.4611 0.1966 0.6156 0.6112 0.1633 0.5755 0.5750 0.1713 0.6393 0.6326 0.1595 0.6113 0.6164 0.1638

### B6　交互作用　·　1

负情境下对人和对理论的相关差扩大，描述比较

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=9)　分页文本　本轮定位

> We also observe that LLMs’ correlations with human inferences are consistently higher than their correlations with rational models. This is especially true in the negative context where humans are less consistent with the rational model (e.g., GPT-4o with CoT has a 0.87 correlation with humans, compared to a 0.74 correlation with the highest rational model).

### C1　随机化　·　1

随机千题试测及打乱多个层次

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)　分页文本　原引保留

> To minimize any positional biases (Wang et al., 2023), we shuffled the order of the options presented in the prompt.

### C3　恒定　·　1

逆向全模型固定温度1，前向不同

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)　分页文本　原引保留

> We used temperature = 1 across all models, and prompted using both zero-shot and chain-of-thought prompting.

### C4　匹配　·　1

四个非目标物可互换，47个唯一结构去冗余后对应糖果和电击材料

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=7)　分页文本　本轮定位

> The 47 decisions were structurally unique, yielding coverage over all major decision types within this space. A full list of decisions is in Appendix H. Decisions were instantiated within two contexts: one where all items are assumed to have a positive value (candies), and one with negative values (electric shocks).

### E1　位置与顺序偏差　·　1

打乱赌局和成对决策顺序

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)　分页文本　原引保留

> We also shuffled the order that decisions appear in the pair, shuffled the order of options within the decisions, and shuffled the order of items within each option.

### E5　提示编制与评分线索的影响　·　1

统一改编原始脚本和目标物选择指令

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)　分页文本　本轮定位

> We constructed prompts based on the original scripts and text instructions given to participants in the human experiment, adapted to pairwise comparisons instead of ranking 47 decisions at once.

### F1　统计结论效度　·　1

相关、误差与显著性界限

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=9)　分页文本　原引保留

> Correlation coefficients with absolute value ≥ .3 are statistically significant at α = .05, and ≥ .47 at α = .001.

### F2　内部效度　·　1

用成对改写防记忆归因，五温复测检验解码解释，未证完全消除

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=20)　分页文本　本轮定位

> To further validate the robustness of our findings, we test the forward modeling experiment using GPT-4o with temperatures 0.0, 0.5, 1.0, 1.5, and 2.0 for both zero-shot and CoT conditions, and compute spearman correlation with both human and max expected value, shown in Tables 12 and 13.

### F3　构念效度　·　1

用实测选择及人类逆向排行作外部效标

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=9)　分页文本　原引保留

> We also observe that LLMs’ correlations with human inferences are consistently higher than their correlations with rational models.

### F4　外部效度　·　1

多模型家族且界定抽象任务局限

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)　分页文本　原引保留

> LLMs with actual human choices in each of the three paradigms. Language models. We evaluated the following open-sourced and closed-sourced models: Llama3-8B, Llama-3-70B, Claude 3 Opus, GPT-4-Turbo (0125-preview), and GPT-4o. We implemented

### G1　分析单位　·　1

按题汇集选择率及成对胜数

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)　分页文本　本轮定位

> After we have results for all 47 2 pairwise comparisons, we aggregate them into a ranking ordered by the number of pairwise wins (ties are considered 0.5).

### G3　材料作为随机效应　·　1

以47决策对应秩计算相关并给显著性界，材料层推断未建随机项

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)　分页文本　本轮定位

> We compare LLMs’ outputs against data collected from people performing the original task of ranking the 47 decisions, conducted by Jern et al. (2017).

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=9)　分页文本　本轮定位

> Correlation coefficients with absolute value ≥ .3 are statistically significant at α = .05, and ≥ .47 at α = .001.

### G5　研究者自由度　·　1

过滤歧义题，分类失败时追问

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=4)　分页文本　本轮定位

> Our analyses used a subset of 9,831 problems that were not “ambiguous” (where probabilities were not shown) or lacked feedback.

### J1　模型作答与裁判评分的位置偏差　·　1

模型选项、材料及两决策位置打乱

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)　分页文本　原引保留

> dataset (i.e., the idea of choosing between gambling options) before providing each option’s probabilities and associated rewards in dollars. Finally, we asked what the participant(s) would choose (for predicting decisions) or what “you” would choose (when simulating humans). To minimize any positional biases (Wang et al., 2023), we shuffled the order of the options presented in the prompt.

### J6　提示敏感性　·　1

同一风险预测用年龄性别背景变体复查稳健，非严格同义；不含猴子

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=5)　分页文本　原引保留

> We also conducted an ablation where we assigned demographic profiles to the decision maker to show that our results are consistent across prompt variations (see Appendix E.2).

### J8　解码采样与随机波动　·　1

按原人数重复采样并操纵温度

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)　分页文本　原引保留

> We used temperature = 1 across all models, and prompted using both zero-shot and chain-of-thought prompting.

### J9　生成重复与文本退化　·　1

高温推理噪声导致无法落到答案，表标无法作答；未声称截断

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=20)　分页文本　本轮定位

> We find that varying temperature does not substantially alter our findings other than when conducting CoT with high temperatures, where models become unable to circle back to an answer due to noisy outputs.

### J11　测试集污染与数据泄漏　·　1

改写、打乱及改为成对题降低复现风险，无训练集排查

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)　分页文本　原引保留

> Though LLMs may have been trained on data from the original experiment, our setup with pairwise decisions, extensive shuffling, and prompt adaptations ensure that LLMs’ prior experiences with Jern et al. (2017) do not help it “cheat” and make more rational choices. Thus, we can attribute high

### J13　指令遵循　·　1

实测一次给全序无法产生合规结果，改为逐对

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=6)　分页文本　本轮定位

> We found that GPT-4 Turbo could not provide a valid output ranking 47 choices at once.

### J14　结构化输出与格式约束　·　1

限强弱平标签和JSON比例

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=6)　分页文本　本轮定位

> Pairwise outputs were limited to {stronger, weaker, tie}, and were aggregated across decisions to form a ranking.

### J16　模型作为被试的范式定位　·　1

人类风险决策及偏好反演范式

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=2)　分页文本　原引保留

> a large dataset of over 13,000 risky decisions (Bourgin et al., 2019), while in the latter we compare the inferences drawn by LLMs and by humans over a set of 47 observations (Jern et al., 2017).

### J19　评估可复现性与版本依赖　·　1

GPT4 Turbo 0125快照及执行月份

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_187.pdf#page=8)　分页文本　本轮定位

> We ran our LLM experiments on Llama-3-8B, Llama-3-70B, Claude 3 Opus, GPT-4-Turbo (0125-preview), and GPT-4o. Experiments were conducted in April and May of 2024.

