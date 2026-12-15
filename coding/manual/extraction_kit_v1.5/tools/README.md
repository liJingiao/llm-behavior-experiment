# 243 篇全文核验版的复算与校验

在项目根目录执行。使用 Python 3.10 以上版本和 Poppler 的 pdftotext。论文 PDF、版面文本和历史研究记录均为只读输入。下列命令会在临时目录生成普通分页文本和复算结果。

```sh
KIT="$PWD/coding/manual/extraction_kit_v1.5"
RUN="$(mktemp -d)"
python3 -B "$KIT/tools/pdf_text.py" "$PWD" "$RUN/plain"
python3 -B "$KIT/tools/check.py" "$PWD" "$RUN/plain"
python3 -B "$KIT/tools/validate.py" "$KIT/data/example.json" "$KIT/data/example.txt"
python3 -B "$KIT/fulltext/verify_bundle.py"
python3 -B "$KIT/tools/build.py" "$PWD" "$RUN/rebuilt" "$RUN/plain"
```

构建程序自动运行校验，输出 01 至 08、首页、数据、逐项英文原句、全文档案副本及检索页。复算目录不包含维护脚本。校验需要 [原论文目录](../../../../literature/selected_no_model_adjustment/)，独立压缩包中仅收录核验资料和提取工具。在仓库外可离线检索和运行档案内部校验，回看原 PDF 时须保留仓库相对路径。

## 数据来源与口径

- [核验档案](../fulltext/核验档案.jsonl)记录每篇的全文判定、页码、原句和理由。fulltext.py 读取全部 243 篇及其 65 项。缺失项会使构建失败。重建复现已记录的审读，不能替代重新阅读或独立盲评。
- [分页映射](../fulltext/10_分页映射.csv)将旧版分隔符形成的文本页映射到 6,697 个 PDF 物理页。页码从 1 开始。若提取器或论文版本变化，请先比对 [文本摘要](../data/source_hashes.json) 和档案中的源文件摘要，重新定位差异页。图像转写单独标记。
- [逐项记录](../data/evidence_audit_243x65.jsonl)中 present 仅为整数 0 或 1，previous 取自上一版矩阵。round4 对应指定的 12,098 项，early_zero 对应早期 9,914 个零值，上一版的 9,428 个零值按 previous 筛选。三组有重叠。核查上下文和未采纳线索不能计入正项。
- [表达记录](../data/expressions_243.jsonl)每个正项一行。quote 为主引文，support 为补充引文。全部英文证据按引文展开见[原句表](../fulltext/08_按组件索引英文原句.csv)。examples.json 只控制 03 和 06 中的展示实例。signal 和检索词仅供定位。
- r4_context.jsonl.gz 和 paper_sources_r4.json 留存历史引文、元数据及追溯字段。screen.py、supplement.py、locate.py、round4.py、旧批次 votes 文件等保留供历史追溯。当前构建不执行旧流程来判定标签。旧调用传入的两个额外路径不会参与判定。

## 检查边界

check.py 与 verify_audit.py 检查二元矩阵、原文位置、来源、旧值流转、控制项、校准子集、方法表、检索页及正负测试。档案校验另见 [verify_bundle.py](../fulltext/verify_bundle.py)。校验通过表示文件间一致且引文可定位。语义争议仍需回看上下文。训练集回归结果不能估算测试集准确率。

以下命令单独核对协作者更新和冻结版本，只用于确认研究口径。评估材料不进入本轮训练表、词表和权重。

```sh
python3 -B "$KIT/tools/check_evaluation.py" "$PWD"
```
