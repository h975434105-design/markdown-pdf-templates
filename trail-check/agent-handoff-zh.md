# AI 整理完 Markdown 报告，怎样查出少了一行或一张图？

假设你让编程助手把 20 天的步道计数整理成一份附表和一份图文周报。交付时拿到 3 页附表、1 页周报，第一页和最后一页看起来都对。还有哪些地方值得查？

这份练习用的是虚构数据。它把容易混在一起的两步拆开检查。先核对助手写出的 Markdown 和原始记录，再核对导出的 PDF 和 Markdown。这样发现问题时，才能知道应该改原稿、补附件还是排查导出。

## 先给助手明确的交付约定

下载仓库，保留一份只读的 [原始表格](trail-audit.md)，另建工作目录给助手使用。只用这些公开练习文件就能复现。可以把下面这段交给能读写文件的助手。

> 请从 trail-audit.md 整理一份 Markdown 附表和一份第一周的图文周报。附表保留原有记录编号、顺序及四列数据，每个编号恰好出现一次，不要把编号重新生成。周报只汇总 5 月 1 日到 7 日，列出三个站点各自的计数和合计。图表保存为 images/counts.png，以相对路径插入 field-kit.md。将这份周报和图片目录打成 field-kit.zip。不要修改原始文件。如果无法生成图片或压缩包，请明确列出缺失项。

助手没法写文件也可以继续。仓库已经提供[配好图片的示例包](field-kit.zip)。所有参考输出均为可控样本，不代表某个模型的准确率。

## 先做一道能被算错的检查

每条记录包含日期、站点和通过次数。第一周每天有 3 条，共 21 条。按站点独立加总应得 Alder 338、Birch 335、Cedar 332，总计 1,005 次。这里统计的是通过次数，一个人往返可以计两次，不能写成有 1,005 位访客。

只有总数还不够。例如，把第 23 行替换成第 24 行的副本，整表还是 60 行，首尾编号也没有变化。在仓库根目录运行下面这段 Python，观察最先错位的编号。它只改内存里的副本。

```python
from pathlib import Path

rows = Path("trail-check/trail-audit.md").read_text(encoding="utf-8-sig").splitlines()
source = [line for line in rows if line.startswith("| TR-")]
assert len(source) == 60
candidate = source.copy()
candidate[22] = candidate[23]
assert len(candidate) == len(source)
for i, (expected, received) in enumerate(zip(source, candidate), 1):
    if expected != received:
        print(i, expected.split("|")[1].strip(), received.split("|")[1].strip())
        break
```

预期打印 `23 TR-023 TR-024`。实用时，把 candidate 换成从助手产物提取的记录。若允许助手调整格式，先统一空格和日期写法，再按编号比对列值。

## 再区分正常换页和真实缺失

打开[长表格示例](https://branchpaper.com/markdown-to-pdf#case-trail)，保留 Clean，选择 Pages，分别下载 A4 和 Letter 版。两份都是 3 页，TR-023 从第 1 页移到了第 2 页，TR-050 从第 2 页移到了第 3 页。两个版本中 60 条记录的顺序和值都相同。换过页的只有 23、24、48、49、50、51 六条。

接着在两个新标签页里打开 [Markdown to PDF](https://branchpaper.com/markdown-to-pdf)，一边只选 [field-kit.md](field-kit.md)，另一边选 [field-kit.zip](field-kit.zip)。前者会提示找不到图片，并保留替代文字。两份文件都只有一页，也都能搜到 1005，但只有完整包的导出包含柱状图。

| 要核对什么 | 参考文件 | 通过条件 |
| --- | --- | --- |
| 记录是否完整 | [A4 附表](trail-audit-a4.pdf) 与 [Letter 附表](trail-audit-letter.pdf) | 按顺序逐条比对，续页有表头 |
| 图片是否随文件交付 | [缺图对照](md-alone-a4.pdf) 与 [带图周报](field-kit-a4.pdf) | 一份只有替代文字，一份嵌入 1 张本地图 |
| 纸张改变的影响 | [Letter 周报](field-kit-letter.pdf) | 三个站点标签和条形都能看清 |

![三个站点一周的通过次数](images/counts.png)

## 哪些步骤可以自动化？

在虚拟环境装好 PyMuPDF，运行 `python trail-check/check.py`。这份[脚本](check.py)会逐条核对五份参考 PDF 的相关内容，包括表头、行号、列值、数字和图像数量。它针对给定样本和版式。如果采用自己的报告，请相应修改预期值。只数图片无法判断图表是否画反，最后仍要目测标签、柱长和裁切。

BranchPaper 团队撰写，AI 辅助整理，2026 年 12 月 31 日。转换器在浏览器内处理用户选择的文件，本例不需要调用 AI，单份 PDF 下载免费免登录。批量思维导图为独立付费功能。
