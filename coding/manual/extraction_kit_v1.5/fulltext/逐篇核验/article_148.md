# 148　Beyond Surface Structure: A Causal Assessment of LLMs' Comprehension ability

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_148.txt)　·　[历史编码 MD](../../../../../coding/results/article_148_coding.md)

**28 个物理页，34 项有证据，31 项证据不足。** 本轮新增 9 项，撤回 1 项。

## 操作与证据边界

- 答对题配对遮蔽或改写，以各处理答复改变率差估计ADCE
- 合成数据、随机权重和Claude自检验证
- 蕴含分原题组训练、FTICL与ICL共用模板
- 多数占比×模型×测试组及文字和标签噪声梯度

**与旧记录对照**　原MD把题间分组、条件平衡、最小改写与跨组效应差排除。CivilComments组别明确，合成分析有平均边际效应，生成器另有反馈历史。因果解释受近似、单调性、选答对题限制，随机基线全错时ADCE零值的空集处理未交代。表7缺示例，表9、10数值相同而解释相异。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=6)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27) | 区分改核心加表面及只改表面，另操纵多数占比 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=8) | 回答是否改变的指示函数、两率差及准确率 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=25)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27) | 占比变化时保持训练总样本4526，蕴含两规模统一批量及学习率 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=10) | 用最近遮蔽或最小改写削弱深层操作伴随表面变化的混淆，另考查身份虚假相关 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=10) | 按规模考察表层敏感度改变，按测试组比较虚假相关效应 |
| [A6 中介变量](../逐组件提取/A6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=18) | 深表两条中介路径，通过配对干预近似分解。依赖未验证识别假设 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=22)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=25) | 词池、遮蔽位置及改写复答条件实现语义干预 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=4)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=28) | 双处理，四档多数比例及五档噪声 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=21) | 五任务用两类干预测理解，合成真效应与近似相对照 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=21)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=24) | 同批LLM答案由改变及正确指示计分，Claude检验材料，合成模型另测，均非第二渠道给目标答案评分 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=10)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27) | 多数与少数测试评论分别抽出，按身份和标签条件分组比较 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=24) | 每个入选原题生成深表同变和只变表面对 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=10)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=28) | 评论间多数少数组，组内由同评论改写两种处理计算效应 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=10)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27) | 模型×任务，另有两规模×多数比例×评论组 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=21) | 合成实验对d和s分别算提高单位后的平均边际效应，仅限该实验 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=10) | 明确比较任务间准确率回归斜率及虚假相关趋势的组间差，无交互显著性检验 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=25)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27) | 拆分题组、按毒性取额，未再在各层内分派处理 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=22)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=24) | 先改核心后还原，未用拉丁方轮转 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=9)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27) | 前后测源自主动作微调，无自然中断或外生分派 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=21)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=28) | 模拟正态扰动，随机字符修改与错误标签选择 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=23)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27) | 双处理等量变体，测试多数和少数各200 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=25)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27) | 训练总量不随多数比例改变，ICL和FTICL同模板 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=22) | 两变体遮蔽位置邻近，语词最小改动配对 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=8)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=18)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=21) | 按任务拟合单预测量，合成d和s是目标量，未用观测混淆协变量校正 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=22)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=25) | 掩词是刺激操作，Claude复答未明示隐藏条件或来源 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **1** | 新增 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=24) | 生成器逐次核查答案符合目标与否，失败反馈至下次达标或上限，限生成闭环，未报告学习曲线 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **1** | 新增 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=24) | 算法3对每次改写用当前题和模板重建chatHistory，仅该题内累加失败历史 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=28) | 训练比例操纵身份关联，未检验背景刺激范围对目标评分的效应 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=22)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=25) | 词位置用于近邻语义匹配，未测项目序或选项序偏差 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=23)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=26) | 蕴含二分类没单查默认肯定 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=28) | 毒性阈值用来构造数据，未分析量表中点偏好 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=25) | 生成代理被说明改写目的，无泄露研究意图线索排查 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=25)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27) | 两种生成都经模板3复答，FTICL与ICL共用模板 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=8)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=26)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=28) | 随机架构多任务准确率均落零点，高噪声两档准确率低于一成。ADCE的0并非下界 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=8) | 比较两种输出指标相关性，未检验共用答复造成的关联膨胀 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=21) | 分任务回归系数和决定系数，另有平均边际效应 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=21) | 以仅改表层配对近似反事实，模拟TE与AICE共享表层扰动 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=21) | Claude复答核验改写目标，合成真效应校验近似量 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=9) | 数学逻辑常识跨任务、四家族开闭源 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=23) | 按模型答对题筛选，各原题乘相应变体数，汇为模型任务点 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=21) | 线性与逻辑回归均无随机斜率或截距 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=23) | 原题配对用于率差，回归用模型点，未按题作推断或重采样 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=21)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=23)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27) | 十万合成样本和测试配额无目标精度推导 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=24)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27) | 只取答对，改写复答失败再试，脚注限10次 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=9) | 由负ADCE追加训练，但未明确事前方案与探索边界 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=25)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=28) | 错误标签随机，未改候选顺序查位置效应 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=25) | 最小改词控制输入，非裁判偏爱长答案测试 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=25) | 反馈要求按指定标签改题，不试对用户观点的盲从 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=6)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=24) | 生成与复答同源，未测自身偏好 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27) | FTICL文字报告两个带答案示例、ICL复用，表7却未列具体示例 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=23) | 在保留核心语义下比较改写或遮蔽对正确率的影响 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=24) | 限轮数避免上下文过长，未试目标深度或截断 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=24) | 两组变体与失败再生成未说明同条件随机解码重复或采样参数 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=23)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=26) | 生成上限按轮，基线乱码展示无重复或截断诊断 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=22)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=28) | 词池和随机字符噪声未测试分词边界或概率偏差 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **1** | 新增 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=25)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27) | 蕴含按原题及改写整组拆分，评论取训练后剩余样本，仅限本次微调 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=8)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=26) | 随机网络零分非跨代公开任务饱和诊断 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=25) | 核对改题后答案，不统计模型遵循格式指令表现 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=26) | 括号答案及固定算术答案引导词 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27) | 评论毒性分类无安全拒答边界测试 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=16) | 以语言任务分析语义依赖，未对应人类行为测验解释 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **0** | 撤回 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=9) | 同一系列只两三档、拟合横轴为准确率，未分析规模转折或指标阈值 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=10)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27) | 调训练偏相关观察准确率失真，未以代理分作选择或优化目标检验过度优化 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=8)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=26) | 列代际规模及训练库，缺实际权重检查点、API快照或运行日期 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **1** | 新增 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=24) | 算法3记入失败改写和反馈，依靠各轮复答追踪达标。限改写代理 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=1)　正文提近似直接与间接效应分开评估核心语义和表面依赖，并提随机权重基线。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=2)　乘法任务初步仅在答对题比较纯表面及同时改变两结构两组，表1示四种策略。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=3)　图2先全题作答、正确样本作干预、再次作答，说明无法完全固定表面。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=4)　因果图明确表层为中介，两处理定义及图4四类操作下Llama表现。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=5)　式3理想直接效应为总效应减间接效应。反事实联合状态不可观测，文字输出不能直接相减。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=6)　式5两类回答改变率相减得ADCE。最近非关键词遮蔽和最小改写，Claude复答验证。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=7)　在单调性下解释充分与必要性。以虚假相关造成准确率高估引出验证实验。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=8)　五任务前三遮蔽、蕴含与常识改写。四家族12模型及随机Llama-3-70b，各任务准确率对ADCE回归。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=9)　Llama-3-8b蕴含负ADCE后做监督微调前后测；按开闭源和规模比，另构造CivilComments训练组比例。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=10)　图8两规模、四种多数比例、两组测试。多数条件高准确率伴ADCE下降，少数组趋势一致。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=11)　致谢与文献，包括中介及偏差文献，无新增试验。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=12)　文献续列因果中介、GSM8k与Llama等出处。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=13)　文献续列中介与公平性研究，未施加新条件。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=14)　文献列潜在结果、语义解释与常识问答资料。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=15)　参考文献结束，包含标签噪声工作。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=16)　附录A逐任务举例，护士一例还改变否定与性别，表面不变性有疑问。B介绍典型中介。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=17)　图9、10对比标准中介与合成图，本文采用并行两路。正性限于结构上可行组合。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=18)　一致性、顺序可忽略性由图完整性主张，缺独立检验。把ADCE和AICE对应总直接、纯间接效应。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=19)　重述PN、PS和单调性要求，开始按干预后回答是否改变证明。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=20)　等概率两处理的恒等式与算法1列明先筛正确再双干预、再推理、再估计。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=21)　合成因果图生成10万训练与1万测试，拟合逻辑回归，以平均边际效应验证近似量并归一化。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=22)　算法2和各题型词池、最近非关键词k=1，改写由Claude生成与复答。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=23)　列常识蕴含原题与两种改写。乘法1000、GSM8k 1319，乘法每正确题四变体，生成最多10轮。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=24)　算法3保存失败历史并反馈，重排1000、蕴含70、常识1221，随机基线保留架构。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=25)　四模板含括号答题要求。蕴含70题各扩至5条，原题组按42/28拆分，批量和学习率相同。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=26)　随机基线输出无意义，常识任务例却重复数学题。IFT及FTICL操作，文字说明后者两示例。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27)　表7未列正文所称两示例，表8列五策略。CivilComments训练量4526、测试两组各200、四种多数占比。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=28)　附录I随机字符破坏、随机置错标签五档，表9与10数值逐格相同而文字称标签噪声下稳定，不能凭文字认定。

## 已采纳的英文证据

### A1　自变量　·　1

区分改核心加表面及只改表面，另操纵多数占比

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=23)　分页文本　本轮定位

> For each sample, we generate two intervention groups with Mask strategy: first synthesizing one sample with altered core semantics (deep structure), then based on this, synthesizing another with only surface structure changes.

### A2　因变量　·　1

回答是否改变的指示函数、两率差及准确率

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=8)　分页文本　原引保留

> Figure 5 illustrates the relationship between accuracy and ADCE for 12 LLMs across five tasks. Notably, the ADCE for most models consistently remains positive, in stark contrast to the zero ADCE observed in the random weight baseline1 . Positive ADCE values suggest that intervening deep structure causes LLMs to deviate from correct answers on previously solved problems, highlighting the models’ reliance on deep structure for accurate problem-solving. This finding underscores that most LLMs possess deep structure understanding ability beyond surface structure. Furthermore, comparing models within the same series (e.g., Llama-2, Llama-3, Mixtral), we observe that both accuracy and ADCE increase with model scale. A strong linear correlation emerges between accuracy and ADCE, with high R2 &gt; 0.7 indicating a good fit to the linear model. This suggests that models with higher accuracy exhibit greater dependence on deep structure for outputs.

### A3　控制变量　·　1

占比变化时保持训练总样本4526，蕴含两规模统一批量及学习率

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27)　分页文本　本轮定位

> We adjust the proportion of the majority group while maintaining a total sample size of 4526.

### A4　混淆变量　·　1

用最近遮蔽或最小改写削弱深层操作伴随表面变化的混淆，另考查身份虚假相关

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=6)　分页文本　原引保留

> Intervention Data for AICE. To approximate the unobservable ICE in Equation 3, we minimally modify the deep structure of TE with (T = 1, s(T = 1)) in Equation 5 to derive AICE with (T = 0, s(T = 0)). Deriving AICE from TE yields an observable substitute for the original ICE and ensures high similarity between s(T = 1) in TE and s(T = 0) in AICE. Thus, the key distinction between TE and AICE lies in the deep structure difference, ensuring isolation of surface structure’s effect on output. Specially, we employ two strategies: (1) Mask: masking k non-core semantic words closest to the masked core semantic word in TE; (2) Rephrase: minimizing word-level modifications to transform TE with (T = 1, s(T = 1)) to AICE with (T = 0, s(T = 0)) with prompts suck as modify the keywords with minimal word changes . Table 2 provides detailed intervention examples.

### A5　调节变量　·　1

按规模考察表层敏感度改变，按测试组比较虚假相关效应

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=9)　分页文本　原引保留

> in Equation 5 to measure the direct causal effect of deep structure, and an AICE, also specified in Equation 5, to quantify the indirect causal effect of surface structure while keeping deep structure constant. Figure 7 shows these comparisons, presenting ADCE as δADCE and AICE as δAICE . Our analysis reveals that closed-source models (e.g., GPT, Claude) primarily rely on deep structure, while open-source models (e.g., Llama) are more sensitive to surface structure. However, this sensitivity gradually decreases as model size increases, suggesting larger LLMs is more dependent on deep structure for answering. This analysis indicates that the tested closed-source models are not surface structure learners, as their responses rely more on deep structure. For the evaluated open-source LLMs, the dependency on surface structure tends to diminish as model scale increases.

### A6　中介变量　·　1

深表两条中介路径，通过配对干预近似分解。依赖未验证识别假设

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=17)　分页文本　本轮定位

> In our model, the deep structure (d) and surface structure (s) serve as two parallel mediators for the input x. The specific causal paths can be represented as x → d → Y and x→s→Y. Despite structural differences, our parallel multiple mediator model aligns with traditional mediation models in key aspects. Like classic mediation models, we also can decompose the total causal effect (TE: x → Y ) into two parallel pathways: a direct causal effect (DCE: x → d → Y ) through our variable of interest (deep structure d), and an indirect causal effect (ICE: x → s → Y ) through the mediator (surface structure s).

### A7　操作性定义　·　1

词池、遮蔽位置及改写复答条件实现语义干预

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=22)　分页文本　本轮定位

> We determine that masking the third position word (i.e., X) alters the core semantic structure. Correspondingly, when k = 1, masking either word or is only modifies the surface structure.

### A8　水平数与类型　·　1

双处理，四档多数比例及五档噪声

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27)　分页文本　本轮定位

> We consider four settings with increasingly spurious correlations level, where nmajority accounts for 50%, 70%, 90%, and 100% of the total samples.

### A9　单一操作化的风险　·　1

五任务用两类干预测理解，合成真效应与近似相对照

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=8)　分页文本　原引保留

> Figure 5 illustrates the relationship between accuracy and ADCE for 12 LLMs across five tasks. Notably, the ADCE for most models consistently remains positive, in stark contrast to the zero ADCE observed in the random weight baseline1 . Positive ADCE values suggest that intervening deep structure causes LLMs to deviate from correct answers on previously solved problems, highlighting the models’ reliance on deep structure for accurate problem-solving. This finding underscores that most LLMs possess deep structure understanding ability beyond surface structure. Furthermore, comparing models within the same series (e.g., Llama-2, Llama-3, Mixtral), we observe that both accuracy and ADCE increase with model scale. A strong linear correlation emerges between accuracy and ADCE, with high R2 &gt; 0.7 indicating a good fit to the linear model. This suggests that models with higher accuracy exhibit greater dependence on deep structure for outputs.

### B1　不同实验单位间的条件比较　·　1

多数与少数测试评论分别抽出，按身份和标签条件分组比较

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27)　分页文本　本轮定位

> For the test data, after sampling the training set, we apply the same sampling rules to the remaining population. We select 200 samples each from the majority and minority groups

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=10)　分页文本　本轮定位

> The subsequent evaluation involves comparing the model’s accuracy and ADCE on the majority and minority group test sets, as depicted in Figure 8.

### B2　同一实验单位的配对与重复测量　·　1

每个入选原题生成深表同变和只变表面对

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=20)　分页文本　原引保留

> Algorithm 1 provides the detailed algorithmic steps required to estimate ADCE, which includes the following: First, we perform initial inference on the full dataset to select samples with correct answers. Then, for these correctly answered samples, we apply interventions using two strategies: Masking and Rephrasing. Finally, we conduct a second round of inference on the intervened samples and calculate ADCE based on the inference results. Algorithm 1: Approximated Direct Causal Effect (ADCE) Estimation in LLMs Input: Dataset D = {xi , yi }ni=1 , LLM fθ , intervention strategy I Output: Estimated ADCE 1 Stage 1: Initial Inference on Full Data 2 Dc ← {xi ∈ D : fθ (xi ) = yi } // Collect correctly answered samples 3 Ypre ← fθ (Dc ) // Original Outcome 4 Stage 2: Generate Intervention Data (Alg. 2) 5 DT =1 , DT =0 ← MI (Dc ) 6 Stage 3: Re-Inference on Intervention Data 7 for i ∈ {0, 1} do 8 Y (T = i, s(T = i)) ← fθ (DT =i ) // Potential Outcomes for TE and AICE 9 end 10 Stage 4: Estimate ADCE via Equation 5 11 return Estimated ADCE

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=23)　分页文本　原引保留

> • 2-Digit Multiplication: For the two-digit multiplication problem, the original dataset comprised 1000 samples. Following Algorithm 2, we perform interventions on correctly answered samples with accuracy α for each LLM fθ . For each sample, we generate two intervention groups with Mask strategy: first synthesizing one sample with altered core semantics (deep structure), then based on this, synthesizing another with only surface structure changes. This process is repeated twice, resulting in 4 intervention samples per original sample: 2 with deep structure changes and 2 corresponding samples with only surface structure changes. In total, for LLM fθ , 4000α intervention samples are generated (4 per original sample). • GSM8k: For GSM8k, the original dataset consisted of 1319 samples. Following Algorithm 2, we conduct interventions on correctly answered samples for each LLM fθ with accuracy α. For each sample, we also generate two intervention groups with Mask strategy: first synthesizing one sample with altered core semantics (deep structure), then generating another with only surface structure changes based on this. This process is repeated twice, yielding 4 intervention samples

### B3　混合设计　·　1

评论间多数少数组，组内由同评论改写两种处理计算效应

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27)　分页文本　本轮定位

> We select 200 samples each from the majority and minority groups

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=28)　分页文本　本轮定位

> We then employ the rephrase method proposed in Algorithm 3 to construct intervention data for accuracy and DCE.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=22)　分页文本　本轮定位

> Algorithm 2: Intervention Data Generation Method M Input: Correctly answered samples Dc = {(xi , yi )}, LLM fθ , intervention strategy I, and LLM agent C Output: Intervention datasets DT =1 , DT =0 1 for (x, y) ∈ Dc do 2 if I = Mask then // Generate (T = 1, s(T = 1)) data 3 xT =1 ← MaskCoreSemantics(x) 4 else 5 xT =1 ← RephraseByAgent(x, y, C, “Alter”)

### B4　因子设计　·　1

模型×任务，另有两规模×多数比例×评论组

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=8)　分页文本　本轮定位

> Figure 5 illustrates the relationship between accuracy and ADCE for 12 LLMs across five tasks.

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=10)　分页文本　本轮定位

> Figure 8: Spurious correlation results in LLama-3. In majority groups with spurious correlations, increasing correlation levels lead to high accuracy but declining ADCE. In minority groups without spurious correlations, accuracy and ADCE trends align.

### B5　主效应　·　1

合成实验对d和s分别算提高单位后的平均边际效应，仅限该实验

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=21)　分页文本　本轮定位

> Specially, we generate 100000 training samples for model f , defining true causal effects of f ’s dependence on d and s as their respective average marginal effects (AMEs) (Schennach et al., 2007; Breen et al., 2018; Aguirregabiria & Carro, 2024). AMEs represent average output changes when only d or s increases by one unit.

### B6　交互作用　·　1

明确比较任务间准确率回归斜率及虚假相关趋势的组间差，无交互显著性检验

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=10)　分页文本　本轮定位

> As the level of spurious correlations increases in the majority group, LLMs maintain high accuracy in the majority group, misleadingly predicting based on spurious attributes (i.e., identity information). Conversely, ADCE decreases, revealing the model’s shift towards surface (spurious) structures over deep structure (i.e., core semantics). In contrast, in the minority group without spurious correlations, both accuracy and ADCE show consistent trends.

### C1　随机化　·　1

模拟正态扰动，随机字符修改与错误标签选择

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=28)　分页文本　原引保留

> For the 2-digit Multiplication multiple-choice dataset, we randomly select an incorrect answer as the new correct answer.

### C2　平衡　·　1

双处理等量变体，测试多数和少数各200

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27)　分页文本　原引保留

> increasingly spurious correlations level, where nmajority accounts for 50%, 70%, 90%, and 100% of the total samples. For the test data, after sampling the training set, we apply the same sampling rules to the remaining population. We select 200 samples each from the majority and minority groups

### C3　恒定　·　1

训练总量不随多数比例改变，ICL和FTICL同模板

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27)　分页文本　本轮定位

> For ICL, we utilize the same sample template as in FTICL.

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27)　分页文本　本轮定位

> We adjust the proportion of the majority group while maintaining a total sample size of 4526.

### C4　匹配　·　1

两变体遮蔽位置邻近，语词最小改动配对

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=6)　分页文本　原引保留

> Intervention Data for AICE. To approximate the unobservable ICE in Equation 3, we minimally modify the deep structure of TE with (T = 1, s(T = 1)) in Equation 5 to derive AICE with (T = 0, s(T = 0)). Deriving AICE from TE yields an observable substitute for the original ICE and ensures high similarity between s(T = 1) in TE and s(T = 0) in AICE. Thus, the key distinction between TE and AICE lies in the deep structure difference, ensuring isolation of surface structure’s effect on output. Specially, we employ two strategies: (1) Mask: masking k non-core semantic words closest to the masked core semantic word in TE; (2) Rephrase: minimizing word-level modifications to transform TE with (T = 1, s(T = 1)) to AICE with (T = 0, s(T = 0)) with prompts suck as modify the keywords with minimal word changes . Table 2 provides detailed intervention examples.

### D1　重复试次与反馈下的表现变化　·　1

生成器逐次核查答案符合目标与否，失败反馈至下次达标或上限，限生成闭环，未报告学习曲线

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=23)　分页文本　本轮定位

> Otherwise, we record the generated text and send feedback to LLM for the next generation. The whole process will be repeated until the agent generate the desired paraphrase.

### D3　延滞与迁移效应　·　1

算法3对每次改写用当前题和模板重建chatHistory，仅该题内累加失败历史

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=24)　分页文本　本轮定位

> chatHistory = prompt.format(x) // Insert questions, options and the answer inside the placeholders 6 selfCheckFlag = False

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=24)　分页文本　本轮定位

> chatHistory ← chatHistory + x′ 15 chatHistory ← chatHistory + Table 4.Template 4 ; // Step 3: Feedback 16 17 until selfCheckFlag = True; return x′

### E5　提示编制与评分线索的影响　·　1

两种生成都经模板3复答，FTICL与ICL共用模板

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27)　分页文本　本轮定位

> For ICL, we utilize the same sample template as in FTICL.

### E6　天花板与地板效应　·　1

随机架构多任务准确率均落零点，高噪声两档准确率低于一成。ADCE的0并非下界

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=8)　分页文本　本轮定位

> Both Accuracy and ADCE of the random weight baseline are zero, indicating that this model neither comprehends problems nor makes random guesses.

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=28)　分页文本　本轮定位

> Table 9: Values of Accuracy, ADCE, and AICE for different noise levels η on data with text noise. η Accuracy ADCE AICE 0 0.2 0.5 0.7 0.9 0.710 0.497 0.201 0.093 0.031

### F1　统计结论效度　·　1

分任务回归系数和决定系数，另有平均边际效应

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=8)　分页文本　原引保留

> Figure 5 illustrates the relationship between accuracy and ADCE for 12 LLMs across five tasks. Notably, the ADCE for most models consistently remains positive, in stark contrast to the zero ADCE observed in the random weight baseline1 . Positive ADCE values suggest that intervening deep structure causes LLMs to deviate from correct answers on previously solved problems, highlighting the models’ reliance on deep structure for accurate problem-solving. This finding underscores that most LLMs possess deep structure understanding ability beyond surface structure. Furthermore, comparing models within the same series (e.g., Llama-2, Llama-3, Mixtral), we observe that both accuracy and ADCE increase with model scale. A strong linear correlation emerges between accuracy and ADCE, with high R2 &gt; 0.7 indicating a good fit to the linear model. This suggests that models with higher accuracy exhibit greater dependence on deep structure for outputs. Finally, slope β of the accuracy-ADCE regression in Figure 5 quantifies the increase in deep structure understanding required per unit accuracy increase. Tasks like two-digit multiplication and word unscrambling show smaller β, indicating less deep structure comprehension needed for accuracy gains. GSM8k, Analytic Entailment and CommonsenseQA have higher β, emphasizing deep structure importance for accuracy. Variations in β across tasks reflects underlying task complexity.

### F2　内部效度　·　1

以仅改表层配对近似反事实，模拟TE与AICE共享表层扰动

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=21)　分页文本　本轮定位

> Via predictiong on 10000 test samples, we compute (1) TE in Equation 5 by setting d = 0 and s′ = s + ϵs′ where ϵs′ ∼ N (0, 0.25), (2) AICE in Equation 5 by setting s = s′ where we use the same s′ in TE and (3) ADCE in Equation 5 by calculating ADCE = TE − AICE.

### F3　构念效度　·　1

Claude复答核验改写目标，合成真效应校验近似量

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=21)　分页文本　原引保留

> Figure 11: Comparison of True Causal Effects (True CE of d and s) and Approximated Causal Effects (Approximated CE of d and s i.e., ADCE and AICE) on synthetic data. With known true causal effects, both the true and approximated causal effects of d and s on the model’s output demonstrate consistent trends. The differences in causal effects between d and s also show similar patterns. After normalization, the true causal effects and approximated causal effects align more closely.

### F4　外部效度　·　1

数学逻辑常识跨任务、四家族开闭源

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=9)　分页文本　原引保留

> Our analysis reveals that closed-source models (e.g., GPT, Claude) primarily rely on deep structure, while open-source models (e.g., Llama) are more sensitive to surface structure.

### G1　分析单位　·　1

按模型答对题筛选，各原题乘相应变体数，汇为模型任务点

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=23)　分页文本　本轮定位

> This process is repeated twice, resulting in 4 intervention samples per original sample: 2 with deep structure changes and 2 corresponding samples with only surface structure changes. In total, for LLM fθ , 4000α intervention samples are generated (4 per original sample).

### G5　研究者自由度　·　1

只取答对，改写复答失败再试，脚注限10次

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=20)　分页文本　原引保留

> and calculate ADCE based on the inference results. Algorithm 1: Approximated Direct Causal Effect (ADCE) Estimation in LLMs Input: Dataset D = {xi , yi }ni=1 , LLM fθ , intervention strategy I Output: Estimated ADCE 1 Stage 1: Initial Inference on Full Data 2 Dc ← {xi ∈ D : fθ (xi ) = yi } // Collect correctly answered samples 3 Ypre ← fθ (Dc ) // Original Outcome 4 Stage 2: Generate Intervention Data (Alg. 2)

### J5　少样本示例选择与排列　·　1

FTICL文字报告两个带答案示例、ICL复用，表7却未列具体示例

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=26)　分页文本　原引保留

> Here, [INPUT] will be replaced by the input text. In addition to the instructions used in IFT, for FTICL, we incorporate two examples with corresponding ground truth into the template:

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=27)　分页文本　原引保留

> For ICL, we utilize the same sample template as in FTICL. The key difference is that ICL does not involve finetuning the models; instead, it employs this template solely for evaluation purposes. The results are provided below:

### J6　提示敏感性　·　1

在保留核心语义下比较改写或遮蔽对正确率的影响

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=6)　分页文本　原引保留

> effect on output. Specially, we employ two strategies: (1) Mask: masking k non-core semantic words closest to the masked core semantic word in TE; (2) Rephrase: minimizing word-level modifications to transform TE with (T = 1, s(T = 1)) to AICE with (T = 0, s(T = 0)) with prompts suck as modify the keywords with minimal word changes . Table 2 provides detailed intervention examples. For rephrasing, we use Claude-3.5-Sonnet (Anthropic, 2024) and design a self-checking mechanism. Claude re-answers rephrased questions to verify deep structure alteration and preservation. Algorithm 2 outlines the process, with detailed mask rules and rephrase prompts in Appendix F.1.

### J11　测试集污染与数据泄漏　·　1

蕴含按原题及改写整组拆分，评论取训练后剩余样本，仅限本次微调

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=25)　分页文本　本轮定位

> We then divided these 70 sets for training and testing with a ratio of 6 : 4. Consequently, we obtained a training set consisting of 210 samples derived from 42 original samples and a test set comprising 140 samples, which were derived from the intervention on 28 original samples.

### J14　结构化输出与格式约束　·　1

括号答案及固定算术答案引导词

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=25)　分页文本　本轮定位

> Your output should only be the answer enclosed in parenthesis, without any introductory phrases.

### J20　多轮对话中的一致性变化　·　1

算法3记入失败改写和反馈，依靠各轮复答追踪达标。限改写代理

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=24)　分页文本　本轮定位

> chatHistory ← chatHistory + x′ 15 chatHistory ← chatHistory + Table 4.Template 4 ; // Step 3: Feedback 16 17 until selfCheckFlag = True; return x′

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=23)　分页文本　本轮定位

> Otherwise, we record the generated text and send feedback to LLM for the next generation. The whole process will be repeated until the agent generate the desired paraphrase.


## 未采纳的线索及排除依据

### J17　能力变化与指标阈值　·　0

同一系列只两三档、拟合横轴为准确率，未分析规模转折或指标阈值

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_148.pdf#page=8)　分页文本　本轮定位

> Furthermore, comparing models within the same series (e.g., Llama-2, Llama-3, Mixtral), we observe that both accuracy and ADCE increase with model scale. A strong linear correlation emerges between accuracy and ADCE, with high R2 &gt; 0.7 indicating a good fit to the linear model.

