# 156　EvaLearn: Quantifying the Learning Capability and Efficiency of LLMs via Sequential Problem Solving

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_156.txt)　·　[历史编码 MD](../../../../../coding/results/article_156_coding.md)

**54 个物理页，36 项有证据，29 项证据不足。** 本轮新增 7 项，撤回 0 项。

## 操作与证据边界

- 把648题重组为182个七题序列并随机排序
- 跨四种解题上下文比较回答准确率、位置学习斜率、首对、基线修正偏移、最长连对和预热后表现
- GPT-4o按量规判分并由人核验，追踪历史利用

**与旧记录对照**　旧MD称表5也有Gemini，实见表2和4为11模型，表5及图6至17为九模型。文称五指标却编号至六。图2、12中o3-mini连对均值3.73与正文3.42不同，滑块图5第三步越界，勿作成功迁移证据。图23和24两个不同题同标557。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=30) | 零样本、固定三例、序列标准解、自身解反馈四法 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=5) | 逐题0或1，总体及位置正确率、斜率、首对和偏移等 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=29) | 裁判统一，三例在任务内固定，非思考组统一温度 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=8)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=27) | 排除零样本已会题以减静态能力混淆，难度筛题随机抽模型减偏 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=8)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=39) | 按任务和基座比较反馈增益方向与量级 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=8)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=34) | 举例说明引用既往模式，未估计反馈经记忆改变正确率的间接路径 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=5)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=48) | 二值全达标评分，再按位置拟合及按序列算习得偏移 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=30) | 四方法、六任务、七位置，表中模型数不全一致 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=10) | 以首对、连对、预热和偏移分别检验速度与稳定性 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4) | 抽模型答复让裁判评分，再由人核验同批评分 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=7) | 各序列固定一种题型，直接比较数学、摘要等不同题组反馈收益 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=5)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=29)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=32) | 同题配对零样本和反馈，迷宫同一模型重复作答 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=8)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=30) | 题组间任务类别与题内解题方式共用一设计，题跨同类序列复用 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=30)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=39) | 模型×任务×方法矩阵和分任务斜率差 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=30)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=37) | 按方法报告跨任务总体准确率及平均斜率，非显著性主效应 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=8)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=37)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=39) | 同起点两模型收益14.5和0.5个百分点，另有反馈减示范的斜率差 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=28) | 同类组序列后随机排题，未在层内再分配学习条件 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=28) | 顺序随机，无拉丁方 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=30) | 提示历史主动操纵，无外生断点 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=28) | 每题抽三模型核验，同序列随机排序 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=28) | 七题等长和抽三模型不保证位置或标签配平 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6) | 固定GPT-4o及同类题固定三例 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=8)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=27) | 同类变题构序列，事后发现两模型同分，未预配非目标难度 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=5) | 按零例能否解出筛出原来不会的题，再测学习起点。限基线条件化，未拟合协变量斜率。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=27)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=48) | 匿名移除API题个人身份，未明示对评委遮蔽模型或条件 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=5)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=44)、[p.46](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=46) | 位置回归与预热K变化实测连续练习表现 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=7) | 零样本切断经验，与保留历史对照，讨论摘要干扰 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=5)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=48) | 二值评分未操纵背景范围或锚点 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=28)、[p.46](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=46)、[p.47](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=47) | 序列内随机题序，按位置量化变化 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=48)、[p.49](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=49) | 全达标判分，未测试裁判默认同意 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=48) | 二元达标无中点或极端风格分析 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=27)、[p.49](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=49) | 学生角色和题源匿名未用于屏蔽学习假设 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=27)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=48)、[p.49](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=49) | 统一裁判要求、样例与人工量规复核流程 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=7)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=30)、[p.42](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=42) | Claude和GPT逻辑题超半数序列连对为0或1，局部地板 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6) | 教师反馈兼评分，未测共同渠道膨胀关联 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=37)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=39) | 按位置最小二乘回归、给斜率及差；会议清单不能证明显著 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=8) | 无历史对照、扣除静态已会题，区分学习与既有能力 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=28) | 人工核裁判各任务超95%，量规不合则重修 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=26) | 跨六任务及多家族，明示过度开放题推广限制 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=5) | 明确182序列每组7位置与题目重复率，序列内算再取均值 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=37) | 回归对位置均值拟合，无题或模型随机项 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)、[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=40)、[p.42](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=42) | 序列散点和逐题变动为描述性统计，无题间泛化推断 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=27) | 题数依筛选复用，未从精度或功效推导 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=5)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=28) | 四人一致、三模型皆错、过度开放排除、失败量规修订，预热截取 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=21) | 清单报告设定与开源，无预注册或探索边界 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=48) | 裁判逐答核验，无候选位置测量 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=48) | 题长描述未检验裁判偏好长回答 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=34) | 利用教师反馈并非用户立场引致迎合的检验 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6) | GPT-4o判分亦被测，人工总体验证未分离自偏好 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=48)、[p.49](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=49) | 评委三示范，少样本同任务固定三例 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.49](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=49)、[p.50](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=50) | 模板切换历史信息这一核心条件，无等义稳定性检验 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=29)、[p.50](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=50) | 上限从各模型设置，未操纵长文目标位置或截断 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=29) | 非思考模型温度0.2，思考组不支持调温 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=29) | 输入输出上限未报告实际截断或退化处理 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=48) | 字数与双语评分例不检验切词偏差 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=28) | 匿名API种子扩写和过滤未检查或明确防控训练重叠 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=26) | 新题难度筛选未诊断多代公开基准饱和 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=31)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=48)、[p.52](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=52) | 裁判逐条查是否满足，迷宫要求各段坐标，滑块核次序 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=48)、[p.51](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=51) | 判分指定JSON键，滑块要求移动列表 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=23) | 会议防护指南未实施安全拒答测试 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=3)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=27)、[p.50](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=50) | 用人类练习可改善作为选题标准，滑块序列明确测模型能否类似人类从练习中学习，无真人对照均值 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=28)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=37) | 学习曲线随题位，未分析模型规模阈值 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=21) | 仅推理时反馈，无代理分优化和真实目标对比 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=31) | 迷宫案例给Claude具体日期版本，仅覆盖该例 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=34)、[p.50](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=50) | 下一题显式传历史量规与教师评价，案例跟踪沿用前题移动模式，延续不代表正确 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=1)　EvaLearn提出序列解题学习能力和效率，称648道题、182序列、六任务、九模型和五指标。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=2)　图1每序列七题及评分反馈，虽写五指标实际图中编号至六。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=3)　每序列属一个任务，七题关联，人工写标准和规范答案。以同类滑块题类比人类获得经验。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)　表1题重用率1.966；GPT-4o裁判三示例，逐题随机抽三个模型作答由人复核，准确率均超95%。按序列位置算均值、最小二乘斜率。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=5)　首对位置，无对记8。相对零样本首错算习得偏移，最长连对及剔除前K题后的正确率，编号至6。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)　零样本、同任务固定三示范、历题标准答案、历题自身答案及反馈四法。文字九模型但表2额外列两Gemini。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=7)　摘要反馈多下降；Claude和GPT逻辑半数以上序列全错或最长连对仅1。图2按序列展示。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=8)　Claude思考与GPT-4o序列推理静态同为31.7%，反馈提升14.5对0.5，数学次序反转。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=9)　比较位置斜率、波动与两种顺序学习方法，模型收益随任务变化。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=10)　比较首对位置和偏移，报告九模型中七个获得反馈后更早答对，另在家族内比较思维链。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=11)　致谢标注商、经费及文献含人脑学习动态。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=12)　文献列上下文学习、智能、模型评审与回归教材。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=13)　文献续列认知架构和约束评测。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=14)　文献续列模型验证、智能体及示例研究。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=15)　文献列o3-mini、反馈及自省研究。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=16)　文献列认知技能习得、元学习与多任务基准。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=17)　文献列指令跟随、Qwen及纵向评估。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=18)　文献收尾，含裁判、人机交互与评估基准。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=19)　会议清单声明讨论局限，指向第5节而正文实际指向附录A。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=20)　清单称公开实验设置与评估材料，未新增结果。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=21)　清单显著性回答Yes的理由仅为API调用，不能凭勾选确认统计检验。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=22)　清单计算资源和伦理，所称附录D费用实际见F末。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=23)　清单否认偏差信息并谈许可，未报告实测偏差程序。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=24)　标注由专业受薪员工完成，清单未视作真人实验。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=25)　清单称LLM仅润色，与正文裁判及后文合成策略须区分。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=26)　开放性太高且无法立标准的题未纳入，未来计划RAG及更多开源模型。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=27)　API题先匿名，四人一致判可学，Claude提示难化方向，九人写变题。随机三模型均错方保留，七人作答复核后三人再查。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=28)　两人核量规，失败修订复核，三人终审，同任务随机题序。表3有模型发布日期，附录F称九模型。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=29)　表4含两额外Gemini，非思考温度0.2，思考模型不可调，上下文和输出取各自最大值。举迷宫与滑块。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=30)　表5九模型四方法列六任务和总体，逻辑部分多组近零。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=31)　案例给Claude-3-7-sonnet-20250219，迷宫量规逐步坐标和终点，零样本前半。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=32)　同题零样本到(7,4)，反馈位次3到(7,12)。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=33)　滑块案例写M的移动规则与最多12步、列表格式。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=34)　初始M在p10，模型引用前题连续向上动作，开始从p10到p6。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=35)　模型第二步抵顶p2，文字承认再向上无效，末列答案仍第三次向上，不能作成功迁移证据。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=36)　雷达图按九模型列四法六任务正确率。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=37)　反馈学习斜率热图，Claude平均2.08，豆包Pro为负。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=38)　示范学习斜率热图，DeepSeek-R1平均1.52。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=39)　反馈减示范斜率热图，Claude平均1.46，R1为负1.23。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=40)　反馈下首对位置各序列分布，o3-mini均1.57。
- [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=41)　示范下首对位置，o3-mini均1.67，逻辑多见无正确。
- [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=42)　反馈下最长连对，o3-mini图中3.73，与第7页正文3.42不一。
- [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=43)　示范下最长连对，Qwen逻辑0.37，摘要较高。
- [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=44)　九模型按反馈预热K从0至6的剩余题正确率。
- [p.45](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=45)　九模型同样展示范学习，部分任务尾段下降。
- [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=46)　反馈各位置1至7的分任务正确率与平均拟合斜率。
- [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=47)　示范各位置1至7的对应结果，位置曲线多次交叉。
- [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=48)　裁判逐条核指令，全满足方给1，给理由及JSON，示范含表情与双语。
- [p.49](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=49)　第三示范需求询问，随后给学生角色的零样本、固定示范和历题示范模板。
- [p.50](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=50)　反馈模板列题、量规及教师评价，未明列前题作答字段。图23起，编号557。
- [p.51](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=51)　四阶滑块以&gt;移动，指定列表及至多12步。
- [p.52](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=52)　图23序列51第1位要求11步内容顺序一致，忽略大小写空格。图24六阶题同样写编号557。
- [p.53](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=53)　六阶滑块逐位置列合法动作，限18步，起点B在首行第二格。
- [p.54](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=54)　图24列15步标准答案，同序列第6位，核对内容与次序，允许格式差异。

## 已采纳的英文证据

### A1　自变量　·　1

零样本、固定三例、序列标准解、自身解反馈四法

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=5)　分页文本　原引保留

> Parallel Solving. This paradigm includes two settings: (I) Zero-shot: Models solve each problem independently, without access to any experience from previous problems. This setting aligns with

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)　分页文本　原引保留

> Sequential Solving. To investigate models’ ability to learn from experience, we utilize two sequential learning paradigms: (I) Demonstration learning: Models are provided with all previous problems and their corresponding canonical answers from the same sequence before solving the current problem, similar to in-context learning. The system prompt is shown in Figure 21. (II) Feedback learning: When solving the current problem, models receive as context all previous problems, their solutions, and detailed feedback on their own prior solutions, as assessed by a judge using instance-level rubrics. This setting evaluates whether models can leverage their previous experience to improve on subsequent problems. The system prompt is shown in Figure 22.

### A2　因变量　·　1

逐题0或1，总体及位置正确率、斜率、首对和偏移等

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=5)　分页文本　本轮定位

> For each sequence n, we compute the longest run of consecutive correct solutions, then average across all sequences:

### A3　控制变量　·　1

裁判统一，三例在任务内固定，非思考组统一温度

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)　分页文本　原引保留

> examples (i.e., 3-shot), offering models guidance on output format and problem-solving approach. The demonstrations are identical for all problems within each task type. The system prompt is shown in Figure 20.

### A4　混淆变量　·　1

排除零样本已会题以减静态能力混淆，难度筛题随机抽模型减偏

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=5)　分页文本　本轮定位

> This metric measures how quickly a model begins to learn within a sequence while discounting pre-existing knowledge.

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=27)　分页文本　本轮定位

> Specifically, for each question, we randomly select three LLMs from a model list (as shown in Table 3) to generate candidate answers. This approach helps avoid bias toward or against any specific model.

### A5　调节变量　·　1

按任务和基座比较反馈增益方向与量级

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=8)　分页文本　本轮定位

> For instance, Claude-3.7-Sonnet-Thinking and GPT-4o both achieve 31.7% accuracy in the sequential reasoning task under the zero-shot paradigm, yet their learning capabilities differ significantly: the former improves by 14.5 percentage points, while the latter only improves by 0.5 points.

### A7　操作性定义　·　1

二值全达标评分，再按位置拟合及按序列算习得偏移

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)　分页文本　原引保留

> We define the following five metrics to comprehensively evaluate the learning potential of models in sequential problem-solving: (1) Overall sequence accuracy (Acc).

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)　分页文本　原引保留

> To address this, we employ an instance-level rubric combined with LLMas-a-judge [25] to assess whether model outputs satisfy the corresponding rubrics.

### A8　水平数与类型　·　1

四方法、六任务、七位置，表中模型数不全一致

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=30)　分页文本　本轮定位

> Table 5: Comparison of overall accuracy across four solving methods, including two parallel methods (i.e., zero-shot and few-shot) and two sequential methods (i.e., demonstration learning and feedback learning).

### A9　单一操作化的风险　·　1

以首对、连对、预热和偏移分别检验速度与稳定性

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=10)　分页文本　本轮定位

> Consistent with Pfirst , Poffset varies widely across models and tasks and does not align with overall accuracy, underscoring that EvaLearn captures a dynamic learning dimension that is distinct from static capability.

### A10　单一方法的风险　·　1

抽模型答复让裁判评分，再由人核验同批评分

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)　分页文本　原引保留

> Human annotators further verify whether the judging model can successfully assess the correctness of the model outputs through the instance-level rubric.

### B1　不同实验单位间的条件比较　·　1

各序列固定一种题型，直接比较数学、摘要等不同题组反馈收益

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=3)　分页文本　本轮定位

> EvaLearn comprises six distinct task types, with each sequence belonging to one of these categories.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=7)　分页文本　本轮定位

> In contrast, most models experience performance declines on the summarization task; for instance, 7 out of 9 models perform worse after feedback in summarization.

### B2　同一实验单位的配对与重复测量　·　1

同题配对零样本和反馈，迷宫同一模型重复作答

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=29)　分页文本　本轮定位

> In the zero-shot setting (Response A), Claude-3.7-Sonnet makes a critical directional error in the final segment, incorrectly assuming the direction after a turn and arriving at the wrong coordinate (7, 4). This highlights the challenge of maintaining spatial orientation without feedback. In contrast, under the feedback learning paradigm (Response B), the same model correctly tracks all movements and reaches the accurate exit coordinate (7, 12).

### B3　混合设计　·　1

题组间任务类别与题内解题方式共用一设计，题跨同类序列复用

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=3)　分页文本　本轮定位

> EvaLearn comprises six distinct task types, with each sequence belonging to one of these categories.

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=30)　分页文本　本轮定位

> Table 5: Comparison of overall accuracy across four solving methods, including two parallel methods (i.e., zero-shot and few-shot) and two sequential methods (i.e., demonstration learning and feedback learning). Sum denotes the summarization task. Cla denotes the classification task. Ex denotes the extraction task. LR denotes the logical reasoning task. MR denotes the mathematical reasoning task. SR denotes the sequential reasoning task. All values are shown as %.

### B4　因子设计　·　1

模型×任务×方法矩阵和分任务斜率差

[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=37)　分页文本　原引保留

> Figure 7: Results of the fitted position-wise accuracy curve slope (k) for feedback learning, across all models and tasks.

### B5　主效应　·　1

按方法报告跨任务总体准确率及平均斜率，非显著性主效应

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)　分页文本　原引保留

> observed across both models and task types. Moreover, most models also demonstrate better performance after a warm-up phase. Table 2 summarizes the differences in overall accuracy between the feedback learning and zeroshot paradigms. We observe that five models benefit from sequence learning, while four models experience slight declines, indicating that some models can effectively leverage prior experience to solve problems within the same task. Thinking-based models, in particular, exhibit more pronounced performance shifts, with OpenAI-o3-mini achieving the highest overall improvement (+10.5%).

### B6　交互作用　·　1

同起点两模型收益14.5和0.5个百分点，另有反馈减示范的斜率差

[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=39)　分页文本　本轮定位

> Figure 9: The difference in slopes (∆k ) between feedback learning and demonstration learning at corresponding positions, across all models and tasks.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=8)　分页文本　本轮定位

> For instance, Claude-3.7-Sonnet-Thinking and GPT-4o both achieve 31.7% accuracy in the sequential reasoning task under the zero-shot paradigm, yet their learning capabilities differ significantly: the former improves by 14.5 percentage points, while the latter only improves by 0.5 points.

### C1　随机化　·　1

每题抽三模型核验，同序列随机排序

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=28)　分页文本　原引保留

> of the model responses, and the rubrics. Finally, we construct problem sequences from the retained set of challenging problems. Each sequence consists of problems from the same task category, and the order of problems within each sequence is randomized.

### C3　恒定　·　1

固定GPT-4o及同类题固定三例

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)　分页文本　原引保留

> examples (i.e., 3-shot), offering models guidance on output format and problem-solving approach. The demonstrations are identical for all problems within each task type. The system prompt is shown in Figure 20.

### C5　纳入为变量　·　1

按零例能否解出筛出原来不会的题，再测学习起点。限基线条件化，未拟合协变量斜率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=5)　分页文本　本轮定位

> This metric measures how quickly a model begins to learn within a sequence while discounting pre-existing knowledge. For each (n) sequence n, let i0 be the position of the first problem answered incorrectly under zero-shot (parallel) (n) feedback solving; if all problems are correct in zero-shot, set i0 = M +1.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=5)　分页文本　本轮定位

> Lower values indicate that the model begins to learn earlier after excluding problems solved due to pre-existing knowledge.

### D1　重复试次与反馈下的表现变化　·　1

位置回归与预热K变化实测连续练习表现

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=5)　分页文本　原引保留

> Parallel Solving. This paradigm includes two settings: (I) Zero-shot: Models solve each problem independently, without access to any experience from previous problems. This setting aligns with

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)　分页文本　原引保留

> Sequential Solving. To investigate models’ ability to learn from experience, we utilize two sequential learning paradigms: (I) Demonstration learning: Models are provided with all previous problems and their corresponding canonical answers from the same sequence before solving the current problem, similar to in-context learning. The system prompt is shown in Figure 21. (II) Feedback learning: When solving the current problem, models receive as context all previous problems, their solutions, and detailed feedback on their own prior solutions, as assessed by a judge using instance-level rubrics. This setting evaluates whether models can leverage their previous experience to improve on subsequent problems. The system prompt is shown in Figure 22.

### D3　延滞与迁移效应　·　1

零样本切断经验，与保留历史对照，讨论摘要干扰

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=5)　分页文本　原引保留

> Parallel Solving. This paradigm includes two settings: (I) Zero-shot: Models solve each problem independently, without access to any experience from previous problems. This setting aligns with

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)　分页文本　原引保留

> Sequential Solving. To investigate models’ ability to learn from experience, we utilize two sequential learning paradigms: (I) Demonstration learning: Models are provided with all previous problems and their corresponding canonical answers from the same sequence before solving the current problem, similar to in-context learning. The system prompt is shown in Figure 21. (II) Feedback learning: When solving the current problem, models receive as context all previous problems, their solutions, and detailed feedback on their own prior solutions, as assessed by a judge using instance-level rubrics. This setting evaluates whether models can leverage their previous experience to improve on subsequent problems. The system prompt is shown in Figure 22.

### E1　位置与顺序偏差　·　1

序列内随机题序，按位置量化变化

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=28)　分页文本　原引保留

> of the model responses, and the rubrics. Finally, we construct problem sequences from the retained set of challenging problems. Each sequence consists of problems from the same task category, and the order of problems within each sequence is randomized.

### E5　提示编制与评分线索的影响　·　1

统一裁判要求、样例与人工量规复核流程

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=27)　分页文本　原引保留

> Instance-level rubric annotation and validation. Eight annotators are responsible for writing rubrics for each retained challenging problem, which serve as criteria for evaluating the correctness of model responses. Annotators first determine whether each problem has a unique correct answer. For problems with a unique answer, the rubric is constructed as a concise summary of the canonical answer. For problems with multiple valid answers, annotators write rubrics that comprehensively cover all acceptable solutions, clearly specifying the required conditions for correctness. Overly open-ended problems that are difficult to evaluate (e.g., brainstorming tasks) are excluded from the

### E6　天花板与地板效应　·　1

Claude和GPT逻辑题超半数序列连对为0或1，局部地板

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=7)　分页文本　本轮定位

> For example, Claude-3.7-Sonnet and GPT-4o fail entirely or manage to solve only one problem consecutively in over half of the sequences.

### F1　统计结论效度　·　1

按位置最小二乘回归、给斜率及差；会议清单不能证明显著

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)　分页文本　原引保留

> Based on this curve, we define a helpful metric, i.e., the slope of the fitted accuracy curve, to capture dynamic learning behaviors. (2) Slope of fitted accuracy curve (k): This metric measures the model’s learning speed across all sequences by fitting a straight line to the position-wise accuracy curve using least squares regression [28]. It quantifies how quickly the model’s accuracy improves as it progresses through sequences. Specifically, let Accm denote the average accuracy at position m across all sequences. The fitted line is given by y = kx + b, where x is the problem position and k is the estimated slope obtained by minimizing the sum of squared errors: k = arg min k,b

### F2　内部效度　·　1

无历史对照、扣除静态已会题，区分学习与既有能力

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=5)　分页文本　本轮定位

> Lower values indicate that the model begins to learn earlier after excluding problems solved due to pre-existing knowledge.

### F3　构念效度　·　1

人工核裁判各任务超95%，量规不合则重修

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)　分页文本　原引保留

> Human annotators further verify whether the judging model can successfully assess the correctness of the model outputs through the instance-level rubric.

### F4　外部效度　·　1

跨六任务及多家族，明示过度开放题推广限制

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)　分页文本　原引保留

> In all experiments, we evaluate nine frontier LLMs, including both thinking-based and nonthinking-based models: Claude-3.7-Sonnet [4], Claude-3.7-Sonnet-Thinking [4], DeepSeek-R1 [26], DeepSeek-V3 [45], Doubao-1.5-Pro [9], Doubao-1.5-Thinking-Pro [65], OpenAI-o3-mini [57], GPT-4o [55], and Qwen2.5-32b-Instruct [90]. See Appendix F for details on these models.

### G1　分析单位　·　1

明确182序列每组7位置与题目重复率，序列内算再取均值

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)　分页文本　原引保留

> It is computed as the average accuracy across all problems and all sequences: N Acc = M 1 XX yn,m N M n=1 m=1 (1) Higher values indicate better overall performance.

### G5　研究者自由度　·　1

四人一致、三模型皆错、过度开放排除、失败量规修订，预热截取

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=5)　分页文本　原引保留

> For each sequence, we exclude the first K problems and compute the average accuracy on the remaining problems: Accpw -K = N M X X 1 yn,m N (M − K) n=1 m=K+1 (8) Higher values indicate better adaptation and learning after the warmup.

### J5　少样本示例选择与排列　·　1

评委三示范，少样本同任务固定三例

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=4)　分页文本　原引保留

> The evaluation prompt is shown in Figure 18, which includes three demonstrations to ensure that the judging model follows the instructions.

### J8　解码采样与随机波动　·　1

非思考模型温度0.2，思考组不支持调温

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=29)　分页文本　原引保留

> For non-thinking-based models, the temperature is set to 0.2, while thinking-based models do not support temperature adjustment.

### J13　指令遵循　·　1

裁判逐条查是否满足，迷宫要求各段坐标，滑块核次序

[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=48)　分页文本　本轮定位

> Each requirement in the standard answer is equally important. If even one requirement is not met, the score must be 0 points.

[p.52](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=52)　分页文本　本轮定位

> The student’s final answer must exactly match the content and order of the standard answer.The reasoning process, letter case, extra spaces, and other formatting issues can be ignored,but the final answer must contain all the correct elements of the standard answer.

### J14　结构化输出与格式约束　·　1

判分指定JSON键，滑块要求移动列表

[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=48)　分页文本　本轮定位

> Output Format: Your output should follow this exact format: [Grading Rationale]: [Score]: x points [JSON]: {"answer_score": score}

### J16　模型作为被试的范式定位　·　1

用人类练习可改善作为选题标准，滑块序列明确测模型能否类似人类从练习中学习，无真人对照均值

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=3)　分页文本　本轮定位

> Humans are able to gain experience and improve their performance by solving a series of such problems [38; 76]. By requiring models to solve these problems sequentially within a sequence, EvaLearn evaluates whether models can similarly learn from experience, thereby measuring their learning efficiency.

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=27)　分页文本　本轮定位

> Four annotators independently and carefully review each question, identifying those for which humans could potentially improve their performance through repeated practice on similar problems. Only questions unanimously judged as "learnable" by all annotators are retained as seed problems.

### J19　评估可复现性与版本依赖　·　1

迷宫案例给Claude具体日期版本，仅覆盖该例

[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=31)　分页文本　本轮定位

> The case used for Case Study 1 Task Type: Sequential Reasoning Model: Claude-3-7-sonnet-20250219

### J20　多轮对话中的一致性变化　·　1

下一题显式传历史量规与教师评价，案例跟踪沿用前题移动模式，延续不代表正确

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=6)　分页文本　本轮定位

> When solving the current problem, models receive as context all previous problems, their solutions, and detailed feedback on their own prior solutions, as assessed by a judge using instance-level rubrics.

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_156.pdf#page=34)　分页文本　本轮定位

> The correct answer provided by the user for the previous problem involved multiple ’Up’ moves followed by ’Right’ and then ’Down’s. Maybe a similar pattern applies here.

