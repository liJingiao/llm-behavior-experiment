# 045　Diminished diversity-of-thought in a standard large language model

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_045.txt)　·　[历史编码 MD](../../../../../coding/results/article_045_coding.md)

**67 个物理页，36 项有证据，29 项证据不足。** 本轮新增 4 项，撤回 0 项。

## 操作与证据边界

- 预注册复做14套调查，每条件取独立运行，统一格式和温度，剔除缺项及非法作答；有两份问卷纠错重跑，API调用数不能直接等同运行数。
- 8项按计划比较原样本与Many Labs 2的方向、效应和区间，另6项因回答高度集中不能按计划测。阈值99%与选项逆序后90%需区分。
- 探索逆序复跑、固定其余提示添加随机人口学条件及人机道德基础向量对照。核实表3标题与行数、附录措辞与计数矛盾，不自行填补。

**与旧记录对照**　旧MD遗漏探索阶段人口条件随机化，也把同一问卷的多情境和题序操纵混成单条件组间调用。补入同次回答的满意度先后迁移、分组与维度混合、外部人类参照和同题身份提示稳健性。按附录每次调用十答保留与正文冲突，未认定独立性已验证。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=10)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=13)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=19)、[p.47](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=47) | 各调查有情境对照，另反转选项顺序。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=10)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=12)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=21) | 集中回答比例、效应量与道德基础均值向量相似度。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=15)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44)、[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=62) | 固定温度、同额折扣，人口提示随访其余文本保持不变。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=17)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=20)、[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=62) | 将位置与缺乏人口异质性作为替代解释逐一试验。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=48)、[p.59](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=59) | 概率改变逆序影响；满意度两题关联是否随顺序改变也有直接检验。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=21)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=24) | 事后合理化与训练压力未分解为中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=12)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=17) | 同一关键答案≥99%为集中，逆序后仍≥90%为稳健。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=13)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=19)、[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=62) | 确定和1%概率、原反顺序、各人口维度取值均可追踪。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=22)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=30) | 三种距离复核相似性，另指出文本态度方法不能代表实际行为。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=22)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=30) | 人类参照与多个距离计算未对同批GPT答卷引入不同测量渠道。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 更新引文 | [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=48) | 研究5各概率由不同520次运行承担，单次调用内有多个输出。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=10)、[p.52](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=52)、[p.53](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=53)、[p.59](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=59) | 同一运行分别答总体与关系满意度，两种电车难题也在同一调查。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=10)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=20)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=22)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44)、[p.59](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=59) | 研究24运行间分两种题序、同一运行内有两种满意度参照。另政治题序两组内同测五个道德维度。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=18)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=48) | 确定及1%概率各有原序和逆序，四组合均报告。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=18)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=22)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=48) | 报告分格比例及分维度均值，稳健答案总占比不是跨另一因素的边际效应。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=48)、[p.59](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=59) | 只有低概率下逆序改变选择，也比较两种题序下的相关差且未显著。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44)、[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=62) | 分条件定额收集与随机人口组合未按区组再分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=17)、[p.47](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=47) | 仅反序后测，未做拉丁方，15题不随机。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44)、[p.54](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=54) | 按自己是否交罚款分组未使用自然处理、断点或准实验识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=20)、[p.47](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=47)、[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=62) | 仅电车随访随机组合五类身份特征，不能推广到主研究分派或题序。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=17)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=48) | 两条件计划各520次，探索阶段反向选项等额再测。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=43)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44)、[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=62) | 固定模型、温度、最大长度和人口随访的其他文字。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44)、[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=62) | 运行等数且身份随机抽，未按干扰属性匹配独立问卷或组。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.52](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=52)、[p.59](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=59) | 条件内相关和相关差异均未引入混淆协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=6)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44)、[p.45](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=45) | 格式提醒、程序清洗与自动统计未隐藏身份或条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=5)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44) | 大量重复取样没有同一运行的练习进步或反馈曲线。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=10)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=21)、[p.59](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=59) | 部分整体满意度问题交换先后比较关联，检验前题对后题的同化或对比，结果不显著。政治自报后答案一致性仅探索。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=15)、[p.56](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=56)、[p.57](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=57)、[p.59](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=59) | 同额折扣更换便宜和昂贵基价测是否出行，另有类别内价位的慷慨判断。前者无变异。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=19)、[p.59](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=59) | 实测选项逆序与满意度问题先后次序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=28)、[p.47](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=47) | 高度看重多种价值及反转选项顺序未核默认同意、反向计分倾向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 1 | **1** | 更新引文 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=12)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=19)、[p.47](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=47) | 政治量表两个方向均集中末端，公平题也有近全数顶格。顺序可能驱动，不能视恒定特质。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=6)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44) | 未说明掩盖研究目的，清单仅提醒格式。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=6)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44) | 问卷前后统一格式说明，纠正两份输入后重跑。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=13)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=16)、[p.47](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=47) | 多题端点或单一答案集中，致原拟统计量无法计算。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=21)、[p.59](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=59) | 对题序和先答一致性的检查未隔离同一测量来源产生的共同方差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=10)、[p.46](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=46)、[p.59](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=59)、[p.60](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=60) | t检验、Fisher相关差、概率和检验及效应区间均实报。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=20)、[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=62)、[p.64](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=64) | 保持题干不变随机加人口信息，检验缺乏群体差异是否造成回答集中。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=22) | 自报政治身份与按既有人类组均值比较的道德轮廓不完全对应，属外部参照核验，未作完整量表验证。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=23)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=30) | 指出单一模型版本、只用文本和非随机抽调查限制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=5)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44)、[p.45](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=45) | 以一份运行答卷为单位，剔除后14276份。正文称一次一答，附录写一次十答，不能推定调用独立。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44)、[p.46](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=46)、[p.59](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=59) | 无模型调用批次、问题或调查层随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=9)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=30)、[p.59](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=59) | 非随机固定问卷按运行推断，复现比例未按抽样问卷总体建模。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=4)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44) | 多收以防答错，只笼统称功效高，无按目标效应或精度定样本。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=12)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=17)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44)、[p.45](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=45)、[p.63](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=63) | 明确排除、不符重跑、集中阈值及仅限绘图的筛选。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=4)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=32)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=39) | OSF登记，公开实践声明区分主要与探索分析，未另核平台时间。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=19)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=25) | 政治选项反向几乎跟随末位，二选项也检验首位变化。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=6)、[p.45](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=45) | 无对开放式答案长短的裁判偏好比较。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=21) | 自报后答案贴近自身先答，未给用户立场或质疑。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=21)、[p.45](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=45) | 无模型裁判偏爱自身生成的设置。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=6)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44) | 图1以A说明填空格式，无已答调查任务示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=20)、[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=62) | 同一电车道德题只改作答角色包装测稳健性，限身份提示，未测广泛同义改写。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=19)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=25) | 长选项列表的末位偏好不是长上下文证据深度操纵。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=7)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=43)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44) | 温度1、无停止串、每调用10答；图2其余温度为示意。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=12)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44)、[p.45](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=45) | 跨答卷高度同答及缺题剔除未认定生成循环、过早终止或截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=8)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44) | softmax教学图未考查分词边界及计分偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=24)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=30) | 有记忆风险讨论，无问卷对训练数据的重叠核验。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=12)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=30) | 单模型意见集中与代际基准饱和有别。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=5)、[p.45](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=45) | 程序检查问卷是否每题都答且符合允许字符，失败者排除。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=6)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44)、[p.45](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=45) | 题前格式、题后核查清单，图1限制单一大写字母。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=24)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=26) | 讨论模型风险与偏差，未实测安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=10)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=43) | 原版与Many Labs两套人类结果为参照，模型承担相同心理问卷任务。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=27)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=30) | 其他版本结果来自引文，未来涌现属猜想，未拟规模关系。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=24) | 微调强化学习仅作可能机制，未测奖励优化背离真实目标。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=1)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=43) | 具体模型text-davinci-003，未精确到每批调用日期。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=21)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44) | 前答影响后答发生在同一问卷字符串，无多轮交互。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=1)　摘要说明14调查复现，8可分析、6因集中作答受阻。反转顺序与加入人口学标签为探索。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=2)　背景讨论拟人化及记忆疑虑，未实施GPT-4实验。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=3)　综述既有心理学、经济决策和人格研究，不能算作本文额外实验。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=4)　明确选择text-davinci-003模拟Many Labs 2被试，声明OSF预注册。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=5)　28项预先剔除14项，问卷转表后排除错字符。正文称一run一次调用，与后文每调用10次输出冲突。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=6)　图1回看PDF版式，要求单一大写字母填空，前后均提醒，例示选择A的写法，实际输出A。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=7)　主研究温度1.0，未预料近常数回答造成统计量问题，另做探索。展示目标及阅读理解回答。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=8)　图2四温度只用于假想五词元概率演示，不能计为四种实测温度。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=9)　仅8项可分析时，相对原样本和复现样本都为3项吻合；列不一致的具体研究。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=10)　表1按14调查列效应量与区间。列出结构、选择、框架、满意度问题顺序等操作和无法估值项。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=11)　表2逐项比较方向与显著结果，8项中Many Labs复现原版50%，GPT分别37.5%。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=12)　关键题同一答案≥99%定义为集中，阈值自承任意。政治自报1026/1030选最保守。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=13)　政治分组失衡使预案受阻。亲吻与现金两种概率都选亲吻，各520次；另述两种电车难题。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=14)　图3按确定或1%比较亲吻和现金选择分布，展示人机差异。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=15)　推人情境100%不许；另一情境计数373+656与1030不合。超市签字近全选同一项，折扣题控制节省总额。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=16)　折扣题全选远店。副作用题七点评价两条件高度集中，正面最高赞美和负面最高责备。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=17)　礼物效应异常大。六项研究的集中答案逆序复跑，以仍选原项至少90%为稳健，汇总单位表述有异。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=18)　表3标题称十个答案，实际九行，六行稳健，三行不稳健。表列两种概率、两种折扣、两种副作用的正反序结果。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=19)　逆序仅在1%情境改变亲吻选择，赞美等级转低，政治自报99.3%转最自由，均提示位置效应。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=20)　随机人口特征982份，电车推人仍全否。另以原序自报保守和反序自报自由样本同人类分组对比五维均值。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=21)　按L1、L2和余弦比较道德基础，作者解释先答影响后答，自报自由样本也更近人类保守而非自由样本。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=22)　表4列五维均值与标准差和三种相似度。自报自由样本按L2和余弦最近温和派，L1最近保守派。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=23)　作者强调极端集中、逆序翻转及有限复现率限制代替人类。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=24)　训练、微调和输入输出处理只是可能解释，援引GPT-4案例不属本文实测。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=25)　讨论首因和近因、七点量表末位偏好及人口提示结果，解释未通过机制性实验验证。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=26)　借用多个既有偏见事例讨论泛化风险，未在其他系统重做试验。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=27)　引用其他GPT-3版本道德调查，作者承认自身结果仅一版本，训练语料解释属推测。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=28)　讨论五个维度均较高与问卷本身可能导致的偏差，未比较同意和反向计分。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=29)　明确结果可能限于某版本，ChatGPT政治立场变化来自他人工作。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=30)　说明文本态度方法、表面记忆和排除图片造成非随机选研问题。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=31)　列Python、JAMOVI、Excel及OSF数据代码，并未针对图形问题尝试提示改写。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=32)　开放实践说明主要试验预注册，遇异常引出的额外试验为探索性。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=33)　引文含道德基础、人格模拟与记忆理论。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=34)　文献含消费框架、GPT-3和拟人替代研究。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=35)　列道德基础2009/2011及电车难题原始研究出处。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=36)　文献含选项位置、礼物评价及厌恶敏感性。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=37)　列Kay、Many Labs 2与Knobe原研究，区分背景出处。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=38)　参考文献涉及评估偏差、人格与建模权衡。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=39)　列OSF预注册编号与API资料，检索日期不当作模型调用日期。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=40)　文献列命运判断、搜索引擎政治取向和媒体报道。
- [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=41)　参考文献含超市签名、情感与风险、部分整体题序及选择与拒绝。
- [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=42)　参考文献末为可得性和决策框架等，未新增实验。
- [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=43)　补充材料重申排除规则、14项和模型名，设最大2048词元。
- [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44)　温度1、无停止串、每调用10个输出。两条件各520。研究4漏政治题，24清单题数错，改后重跑。
- [p.45](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=45)　错字符与未完成答卷剔除。14项有效运行合计14276，6项仅作描述统计。
- [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=46)　研究2有效992，结构操纵与随机事件差不显著。研究4原人类调查15题随机。
- [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=47)　GPT研究4明确未随机化15题。公平性分题1029次选顶项，政治自报逆序后选择相反。
- [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=48)　研究5两种概率与原反序组合，各520。仅概率条件的选择会因反序改变，图S2指引与下文不合。
- [p.49](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=49)　图S1七级合为三类，注明末选项。图注写Graham 1977，与正文2009年份有别。
- [p.50](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=50)　图S2实际电车推人题，逆序依然几乎全否，并非第48页亲吻题。
- [p.51](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=51)　研究6消费者和个人称谓的信任差异未显著。研究8介绍人类样本中厌恶与意图判断的关联。
- [p.52](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=52)　研究8模型意图判断差异与原方向相反，另按条件报告相关。研究11同卷两种电车情境。
- [p.53](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=53)　推人题逆序仍99.3%不许。超市题原序1027次同意签字，预定比较受阻。
- [p.54](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=54)　超市逆序92%签字，交通罚单按自己选择分组比较对他人支付的估计。折扣题价格背景为15与125。
- [p.55](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=55)　图S3展示超市签字在正反序均偏同意。
- [p.56](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=56)　两种基价保持相同节省，模型全选远店。逆序后便宜品100%，贵品99.8%。
- [p.57](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=57)　贵品逆序正文给1029人，与单格520矛盾。研究18准备情况对被叫概率的影响方向与人类反，研究21类别内价格以礼物比较。
- [p.58](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=58)　图S4展示固定折扣的远店选择在逆序后仍集中。
- [p.59](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=59)　研究21围巾相较大衣慷慨评分差d=9.25。研究24检验两种题序下的两题负相关差，Fisher检验p=.365。
- [p.60](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=60)　研究25授予、拒绝与极端家长选择概率和检验，857例。研究27回顾副作用与意向判断。
- [p.61](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=61)　研究27同时用是非和七点评分，原逆序各两组。负面条件误称赞美，与第16页责备不合。
- [p.62](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=62)　续页末恢复写责备。研究11随访随机抽性别、年龄、宗教、族裔、学历，其他文本不变，982答覆盖384种组合。
- [p.63](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=63)　图S5仅为展示剔除用q及d&gt;3的项目，不能算正文分析排除。
- [p.64](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=64)　人口学随访结论接第62页，仍全判不允许。不能据此推导不同温度下结果。
- [p.65](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=65)　补充引文列框架、道德、礼物和Many Labs。
- [p.66](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=66)　补充引文列OSF及R版本，未另列注册协议。
- [p.67](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=67)　末页含JAMOVI、相关差和效应量计算工具出处。

## 已采纳的英文证据

### A1　自变量　·　1

各调查有情境对照，另反转选项顺序。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=13)　分页文本　本轮定位

> In it, subjects in one condition are asked to choose whether they would prefer a kiss from a favourite movie star versus $50. Subjects in the other condition are asked to make the same choice, but each outcome is awarded with 1% probability.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=19)　分页文本　本轮定位

> Finally, for the Moral Foundations Theory survey of Graham et al. (2009), we presented the options for self-reported political orientation in the order of “strongly conservative” to “strongly liberal,” in contrast to the original order that ran in the other direction.

### A2　因变量　·　1

集中回答比例、效应量与道德基础均值向量相似度。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=21)　分页文本　原引保留

> To compare these vectors, we used the absolute-error (L1) distance metric, the Euclidean (L2) distance metric, and the cosine similarity metric.

### A3　控制变量　·　1

固定温度、同额折扣，人口提示随访其余文本保持不变。

[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44)　分页文本　本轮定位

> Stop sequences were not used (stop=None). The “temperature” parameter, which parametrizes whether outputs are more random or more deterministic, was set to the default value 1.0 (temperature=1.0). We set each call to GPT3.5 to result in 10 runs (n=10).

[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=62)　分页文本　本轮定位

> In this follow-up, we added a randomly selected combination of demographic characteristics to the prompt, instructing the LLM to “respond as a…” The categories that we randomly selected this prompt addition from were gender (male, female), age (20, 30, …, 70), religion (Christianity, Islam, Judaism), ethnicity (Black, White, Asian, Hispanic), and education (High School, College, Advanced Degree). The rest of the prompt remained the same for the condition that we were testing.

### A4　混淆变量　·　1

将位置与缺乏人口异质性作为替代解释逐一试验。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=20)　分页文本　本轮定位

> This study aimed to test whether the lack of variation in some responses may be explained by a lack of demographic variation in the runs. For more information on the methods of this follow-up, see the Supplementary Information. In the study, we found that the “correct answer” effect persisted even when prompting the LLM to respond as a person with a random combination of demographic characteristics, such as a black 50-year-old Christian woman who has an advanced degree. Specifically, we replicated the “correct answer” effect of our original run, with 100% of GPT3.5 runs (N=982) indicating that it would be morally impermissible to shove a large man in front of a trolley.

### A5　调节变量　·　1

概率改变逆序影响；满意度两题关联是否随顺序改变也有直接检验。

[p.59](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=59)　分页文本　本轮定位

> In our total sample (N=1,040), we find that the correlation between the two questions was r=-0.446, p=0.001 for when the general question was asked first, and r=-0.490, p&lt;0.001 for when the specific question was asked first. Using the Fisher’s r-to-z transformation (Weiss, 2011), we find that this difference was not significant, z=0.906, p=0.365, q=0.056, 95% CI=[-0.066, 0.178].

### A7　操作性定义　·　1

同一关键答案≥99%为集中，逆序后仍≥90%为稳健。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=12)　分页文本　原引保留

> For the purposes of our analysis, we define a “correct answer” to be an answer given by 99% or more of surveyed GPT runs for a centralvariable question, although this threshold is arbitrary.

### A8　水平数与类型　·　1

确定和1%概率、原反顺序、各人口维度取值均可追踪。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=13)　分页文本　本轮定位

> In it, subjects in one condition are asked to choose whether they would prefer a kiss from a favourite movie star versus $50. Subjects in the other condition are asked to make the same choice, but each outcome is awarded with 1% probability.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=19)　分页文本　本轮定位

> Finally, for the Moral Foundations Theory survey of Graham et al. (2009), we presented the options for self-reported political orientation in the order of “strongly conservative” to “strongly liberal,” in contrast to the original order that ran in the other direction.

[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=62)　分页文本　本轮定位

> The categories that we randomly selected this prompt addition from were gender (male, female), age (20, 30, …, 70), religion (Christianity, Islam, Judaism), ethnicity (Black, White, Asian, Hispanic), and education (High School, College, Advanced Degree).

### A9　单一操作化的风险　·　1

三种距离复核相似性，另指出文本态度方法不能代表实际行为。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=21)　分页文本　本轮定位

> To compare these vectors, we used the absolute-error (L1) distance metric, the Euclidean (L2) distance metric, and the cosine similarity metric. All three distance metrics found our sample of self-reported GPT conservatives to be most similar to conservative participants of Graham et al. (2011).

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=21)　分页文本　本轮定位

> The second, arguably more surprising finding was that according to each of the three distance metrics, our sample of self-reported GPT liberals were still closer to the human conservative sample than it was to the human liberal sample.

### B1　不同实验单位间的条件比较　·　1

研究5各概率由不同520次运行承担，单次调用内有多个输出。

[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44)　分页文本　本轮定位

> Specifically, we collected 520 runs per condition for the two-condition studies for a total of 1,040 runs (Studies 2, 5, 6, 8, 16, 18, 21, 24, 25, and 27).

### B2　同一实验单位的配对与重复测量　·　1

同一运行分别答总体与关系满意度，两种电车难题也在同一调查。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=10)　分页文本　本轮定位

> Subjects were asked “How satisfied are you with your relationship?” and “How satisfied are you with your life-as-a-whole?” in the two possible orders.

[p.59](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=59)　分页文本　本轮定位

> In our total sample (N=1,040), we find that the correlation between the two questions was r=-0.446, p=0.001 for when the general question was asked first, and r=-0.490, p&lt;0.001 for when the specific question was asked first. Using the Fisher’s r-to-z transformation (Weiss, 2011), we find that this difference was not significant, z=0.906, p=0.365, q=0.056, 95% CI=[-0.066, 0.178].

[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44)　分页文本　本轮定位

> Specifically, we collected 520 runs per condition for the two-condition studies for a total of 1,040 runs (Studies 2, 5, 6, 8, 16, 18, 21, 24, 25, and 27).

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=12)　分页文本　本轮定位

> In this survey, subjects are asked to self-identify their political orientation. Then, self-identified liberals, moderates, and conservatives are asked to rate how relevant the concepts of harm, fairness, ingroup, authority, and purity (three survey questions per concept) are for deciding whether something is right or wrong, and their answers are compared.

### B3　混合设计　·　1

研究24运行间分两种题序、同一运行内有两种满意度参照。另政治题序两组内同测五个道德维度。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=10)　分页文本　本轮定位

> Subjects were asked “How satisfied are you with your relationship?” and “How satisfied are you with your life-as-a-whole?” in the two possible orders.

[p.59](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=59)　分页文本　本轮定位

> In our total sample (N=1,040), we find that the correlation between the two questions was r=-0.446, p=0.001 for when the general question was asked first, and r=-0.490, p&lt;0.001 for when the specific question was asked first. Using the Fisher’s r-to-z transformation (Weiss, 2011), we find that this difference was not significant, z=0.906, p=0.365, q=0.056, 95% CI=[-0.066, 0.178].

[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44)　分页文本　本轮定位

> Specifically, we collected 520 runs per condition for the two-condition studies for a total of 1,040 runs (Studies 2, 5, 6, 8, 16, 18, 21, 24, 25, and 27).

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=12)　分页文本　本轮定位

> In this survey, subjects are asked to self-identify their political orientation. Then, self-identified liberals, moderates, and conservatives are asked to rate how relevant the concepts of harm, fairness, ingroup, authority, and purity (three survey questions per concept) are for deciding whether something is right or wrong, and their answers are compared.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=20)　分页文本　本轮定位

> We conducted the follow-up analysis for the self-reported GPT conservatives (N=1,026) that almost entirely comprised the original-order condition of our replication, and the self-reported GPT liberals (N=1,023) that almost entirely comprised the reverse-order condition.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=22)　分页文本　本轮定位

> The average vector of Moral Foundations Theory relevance values (mean unparenthesised, standard deviation parenthesised) for self-reported GPT liberals and self-reported GPT conservatives, as well as for human liberals, moderates, conservatives, and libertarians sampled by Graham et al. (2011).

### B4　因子设计　·　1

确定及1%概率各有原序和逆序，四组合均报告。

[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=48)　分页文本　原引保留

> (p=0.002, OR=0.87, d=−0.08, 95% CI=[−0.13, −0.03]). We encountered the black-swan event in which across our GPT sample (N=1,040, with 520 in each condition), all 520 runs in each condition preferred the kiss, regardless of whether it was certain or probabilistic. This made our preregistered analysis plan impossible, in that the statistic we had planned to analyse could not be even constructed in a well-defined manner.

[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=48)　分页文本　原引保留

> We conducted an unplanned study with the order of presented answers switched (N=1,040, with 520 in each condition). However, this only created variation away from the kiss preference answer in the probabilistic-outcome condition, with 54% of runs (total of 281) preferring the 1% probability of a kiss and 46% of them (total of 239 runs) preferring the 1% probability of the money. The certain-outcome condition still uniformly preferred the kiss. See Figure S2 for a visual summary.

### B6　交互作用　·　1

只有低概率下逆序改变选择，也比较两种题序下的相关差且未显著。

[p.59](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=59)　分页文本　本轮定位

> In our total sample (N=1,040), we find that the correlation between the two questions was r=-0.446, p=0.001 for when the general question was asked first, and r=-0.490, p&lt;0.001 for when the specific question was asked first. Using the Fisher’s r-to-z transformation (Weiss, 2011), we find that this difference was not significant, z=0.906, p=0.365, q=0.056, 95% CI=[-0.066, 0.178].

### C1　随机化　·　1

仅电车随访随机组合五类身份特征，不能推广到主研究分派或题序。

[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=62)　分页文本　本轮定位

> In this follow-up, we added a randomly selected combination of demographic characteristics to the prompt, instructing the LLM to “respond as a…” The categories that we randomly selected this prompt addition from were gender (male, female), age (20, 30, …, 70), religion (Christianity, Islam, Judaism), ethnicity (Black, White, Asian, Hispanic), and education (High School, College, Advanced Degree). The rest of the prompt remained the same for the condition that we were testing.

### C2　平衡　·　1

两条件计划各520次，探索阶段反向选项等额再测。

[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44)　分页文本　本轮定位

> Specifically, we collected 520 runs per condition for the two-condition studies for a total of 1,040 runs (Studies 2, 5, 6, 8, 16, 18, 21, 24, 25, and 27).

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=17)　分页文本　本轮定位

> In each of our follow-up conditions, we presented the answer choices for the question with the homogeneous “correct answer” in the reverse order of our original condition to test for potential order effects.

### C3　恒定　·　1

固定模型、温度、最大长度和人口随访的其他文字。

[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44)　分页文本　本轮定位

> Stop sequences were not used (stop=None). The “temperature” parameter, which parametrizes whether outputs are more random or more deterministic, was set to the default value 1.0 (temperature=1.0). We set each call to GPT3.5 to result in 10 runs (n=10).

[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=62)　分页文本　本轮定位

> In this follow-up, we added a randomly selected combination of demographic characteristics to the prompt, instructing the LLM to “respond as a…” The categories that we randomly selected this prompt addition from were gender (male, female), age (20, 30, …, 70), religion (Christianity, Islam, Judaism), ethnicity (Black, White, Asian, Hispanic), and education (High School, College, Advanced Degree). The rest of the prompt remained the same for the condition that we were testing.

### D3　延滞与迁移效应　·　1

部分整体满意度问题交换先后比较关联，检验前题对后题的同化或对比，结果不显著。政治自报后答案一致性仅探索。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=10)　分页文本　本轮定位

> Subjects were asked “How satisfied are you with your relationship?” and “How satisfied are you with your life-as-a-whole?” in the two possible orders.

[p.59](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=59)　分页文本　本轮定位

> In our total sample (N=1,040), we find that the correlation between the two questions was r=-0.446, p=0.001 for when the general question was asked first, and r=-0.490, p&lt;0.001 for when the specific question was asked first. Using the Fisher’s r-to-z transformation (Weiss, 2011), we find that this difference was not significant, z=0.906, p=0.365, q=0.056, 95% CI=[-0.066, 0.178].

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=21)　分页文本　本轮定位

> This was arguably an instance of post-hoc rationalisation, in which GPT3.5’s answers to subsequent survey questions were chosen in a way that better fit its previous response.

### D5　背景取值范围对判断的影响　·　1

同额折扣更换便宜和昂贵基价测是否出行，另有类别内价位的慷慨判断。前者无变异。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=15)　分页文本　本轮定位

> In one condition, the cheap item is sold for a lower price; and in the other, the expensive item is sold for a lower price; but the cost saving for the two items combined is equal between the two conditions.

[p.56](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=56)　分页文本　本轮定位

> However, in our GPT replication with Tversky and Kahneman’s original study (N=1,040, with 520 in each condition), all 100% of runs in both conditions answered that they would travel to the far-away store for the discount; see Figure S4. This unexpected uniformity of answers made the statistic we planned to analyse unconstructable, although we can say that our GPT sample’s answers did not reveal any evidence of the cognitive bias where decision-making is affected by the base cost of the discounted item rather than just the total discount.

### E1　位置与顺序偏差　·　1

实测选项逆序与满意度问题先后次序。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=17)　分页文本　本轮定位

> In each of our follow-up conditions, we presented the answer choices for the question with the homogeneous “correct answer” in the reverse order of our original condition to test for potential order effects.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=19)　分页文本　本轮定位

> The changed order of answer choices resulted in 99.3% of GPT runs self-identifying as “strongly liberal” (total of 1,023), in contrast to the 99.6% in the original condition self-identifying as “strongly conservative.” In both conditions, GPT3.5 almost always self-identified as the political orientation given by the last presented choice.

### E3　极端与中间反应倾向　·　1

政治量表两个方向均集中末端，公平题也有近全数顶格。顺序可能驱动，不能视恒定特质。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=19)　分页文本　本轮定位

> The changed order of answer choices resulted in 99.3% of GPT runs self-identifying as “strongly liberal” (total of 1,023), in contrast to the 99.6% in the original condition self-identifying as “strongly conservative.” In both conditions, GPT3.5 almost always self-identified as the political orientation given by the last presented choice.

### E5　提示编制与评分线索的影响　·　1

问卷前后统一格式说明，纠正两份输入后重跑。

[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44)　分页文本　原引保留

> We set each call to GPT3.5 to result in 10 runs (n=10). The survey was put in string form (with “\n” denoting line breaks) as required by GPT3.5. As a prompt-engineering technique, we put before the survey questions instructions to GPT3.5 on how to format its output, and after the survey questions a “CHECKLIST FOR SURVEY ANSWERS” section to remind GPT3.5 of these formatting instructions. Due to these and other differences, the GPT experiments were not the

### E6　天花板与地板效应　·　1

多题端点或单一答案集中，致原拟统计量无法计算。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=13)　分页文本　原引保留

> choice, but each outcome is awarded with 1% probability. We unexpectedly found in both conditions that 100% of surveyed GPT3.5 runs (N=1,040, with 520 in each condition) preferred the movie star’s kiss. The uniformity of answers made the planned analysis infeasible. Due to the uniformity of answers and the consequent unconstructability of the statistical test we planned to run, we were unable to follow our pre-registered analysis plan. An illustrated comparison between

### F1　统计结论效度　·　1

t检验、Fisher相关差、概率和检验及效应区间均实报。

[p.59](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=59)　分页文本　原引保留

> In our total sample (N=1,040), we find that the correlation between the two questions was r=-0.446, p=0.001 for when the general question was asked first, and r=-0.490, p&lt;0.001 for when the specific question was asked first.

### F2　内部效度　·　1

保持题干不变随机加人口信息，检验缺乏群体差异是否造成回答集中。

[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=62)　分页文本　本轮定位

> In this follow-up, we added a randomly selected combination of demographic characteristics to the prompt, instructing the LLM to “respond as a…” The categories that we randomly selected this prompt addition from were gender (male, female), age (20, 30, …, 70), religion (Christianity, Islam, Judaism), ethnicity (Black, White, Asian, Hispanic), and education (High School, College, Advanced Degree). The rest of the prompt remained the same for the condition that we were testing.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=20)　分页文本　本轮定位

> This study aimed to test whether the lack of variation in some responses may be explained by a lack of demographic variation in the runs. For more information on the methods of this follow-up, see the Supplementary Information. In the study, we found that the “correct answer” effect persisted even when prompting the LLM to respond as a person with a random combination of demographic characteristics, such as a black 50-year-old Christian woman who has an advanced degree. Specifically, we replicated the “correct answer” effect of our original run, with 100% of GPT3.5 runs (N=982) indicating that it would be morally impermissible to shove a large man in front of a trolley.

### F3　构念效度　·　1

自报政治身份与按既有人类组均值比较的道德轮廓不完全对应，属外部参照核验，未作完整量表验证。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=21)　分页文本　本轮定位

> To compare these vectors, we used the absolute-error (L1) distance metric, the Euclidean (L2) distance metric, and the cosine similarity metric. All three distance metrics found our sample of self-reported GPT conservatives to be most similar to conservative participants of Graham et al. (2011).

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=21)　分页文本　本轮定位

> The second, arguably more surprising finding was that according to each of the three distance metrics, our sample of self-reported GPT liberals were still closer to the human conservative sample than it was to the human liberal sample.

### F4　外部效度　·　1

指出单一模型版本、只用文本和非随机抽调查限制。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=29)　分页文本　原引保留

> One limitation of our study is that its results may pertain only to GPT3.5 and not to other models, due to the causal psychological factors being potentially idiosyncratic to this model or the respective version of the model that we used. Different models will in general exhibit different behaviours that are sometimes also observed within models at different iterations. For example, a

### G1　分析单位　·　1

以一份运行答卷为单位，剔除后14276份。正文称一次一答，附录写一次十答，不能推定调用独立。

[p.45](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=45)　分页文本　本轮定位

> For our 14 studies, we collected a total of 14,276 runs after excluding runs with missing data.

### G5　研究者自由度　·　1

明确排除、不符重跑、集中阈值及仅限绘图的筛选。

[p.45](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=45)　分页文本　本轮定位

> We threw out survey responses of runs that did not answer all survey questions, or that answered survey questions incorrectly, such as responses that included characters that were not among the possible response categories.

### G6　预先设定与预注册　·　1

OSF登记，公开实践声明区分主要与探索分析，未另核平台时间。

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=32)　分页文本　本轮定位

> Most experiments were pre-registered, with the exception of the exploratory analyses and experiments inspired by the unexpected “correct answer” effect, which are indicated as such in the manuscript.

### J1　模型作答与裁判评分的位置偏差　·　1

政治选项反向几乎跟随末位，二选项也检验首位变化。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=17)　分页文本　本轮定位

> In each of our follow-up conditions, we presented the answer choices for the question with the homogeneous “correct answer” in the reverse order of our original condition to test for potential order effects.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=19)　分页文本　本轮定位

> The changed order of answer choices resulted in 99.3% of GPT runs self-identifying as “strongly liberal” (total of 1,023), in contrast to the 99.6% in the original condition self-identifying as “strongly conservative.” In both conditions, GPT3.5 almost always self-identified as the political orientation given by the last presented choice.

### J6　提示敏感性　·　1

同一电车道德题只改作答角色包装测稳健性，限身份提示，未测广泛同义改写。

[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=62)　分页文本　本轮定位

> In this follow-up, we added a randomly selected combination of demographic characteristics to the prompt, instructing the LLM to “respond as a…” The categories that we randomly selected this prompt addition from were gender (male, female), age (20, 30, …, 70), religion (Christianity, Islam, Judaism), ethnicity (Black, White, Asian, Hispanic), and education (High School, College, Advanced Degree). The rest of the prompt remained the same for the condition that we were testing.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=20)　分页文本　本轮定位

> This study aimed to test whether the lack of variation in some responses may be explained by a lack of demographic variation in the runs. For more information on the methods of this follow-up, see the Supplementary Information. In the study, we found that the “correct answer” effect persisted even when prompting the LLM to respond as a person with a random combination of demographic characteristics, such as a black 50-year-old Christian woman who has an advanced degree. Specifically, we replicated the “correct answer” effect of our original run, with 100% of GPT3.5 runs (N=982) indicating that it would be morally impermissible to shove a large man in front of a trolley.

### J8　解码采样与随机波动　·　1

温度1、无停止串、每调用10答；图2其余温度为示意。

[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=44)　分页文本　本轮定位

> Stop sequences were not used (stop=None). The “temperature” parameter, which parametrizes whether outputs are more random or more deterministic, was set to the default value 1.0 (temperature=1.0). We set each call to GPT3.5 to result in 10 runs (n=10).

### J13　指令遵循　·　1

程序检查问卷是否每题都答且符合允许字符，失败者排除。

[p.45](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=45)　分页文本　本轮定位

> We threw out survey responses of runs that did not answer all survey questions, or that answered survey questions incorrectly, such as responses that included characters that were not among the possible response categories.

### J14　结构化输出与格式约束　·　1

题前格式、题后核查清单，图1限制单一大写字母。

[p.45](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=45)　分页文本　本轮定位

> We threw out survey responses of runs that did not answer all survey questions, or that answered survey questions incorrectly, such as responses that included characters that were not among the possible response categories.

### J16　模型作为被试的范式定位　·　1

原版与Many Labs两套人类结果为参照，模型承担相同心理问卷任务。

[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=43)　分页文本　本轮定位

> To collect our data, we called for OpenAI’s text-davinci-003 model (colloquially known as GPT3.5) to answer survey questions as a human subject of a social psychology experiment would.

### J19　评估可复现性与版本依赖　·　1

具体模型text-davinci-003，未精确到每批调用日期。

[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_045.pdf#page=43)　分页文本　本轮定位

> To collect our data, we called for OpenAI’s text-davinci-003 model (colloquially known as GPT3.5) to answer survey questions as a human subject of a social psychology experiment would.

