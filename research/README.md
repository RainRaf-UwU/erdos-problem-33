# 论文与研究材料包

论文：幂加法补集的稀疏扰动、碰撞集中与平方模稳定性。
版本：2026-10-03，研究论文草稿，22 页，中文正文及英文摘要、英文主定理。

## 阅读入口

- `erdos33_paper.pdf`：完整论文，15 节正文、两个附录、11 条参考文献。
- `erdos33_paper.md`：可编辑源文，数学公式保留为 TeX 记法。
- `erdos33_paper.html`：内嵌公式排版程序与字体的离线 HTML，可直接浏览。
- `proof_reports/`：三轮研究报告的原始快照。
- `prior_research/`：此前两个原始研究 ZIP 及主要证书、汇总记录。
- `checks/`：本轮有限核对脚本、结果与 PDF 检查记录。
- `rendering/`：实际使用的排版程序的可移植路径版本、KaTeX 包与排版检查程序。
- `MANIFEST.csv`：除清单自身外，各文件的字节数和 SHA-256。

## 研究范围

论文整合一般幂的零成本扰动、平方模等差块、模稳定性、分数覆盖、奇模数刚性、
近临界峰值、受限平方碰撞、图论尾部、随机模型障碍和有限计算。
正文明确列出假设、固定参数与极限，保留未匹配的高次幂指数和未解决的桥接问题。
本文未解决 Erdős 问题 33；没有运行 Lean 或其他证明助手；没有认证文献首创性。
外部的 13√2/4 上界注明来源，没有归为本研究的新结果。
旧研究 ZIP 按原始字节保存；其中的论文与计算是历史快照，整合后的表述以本论文为准。
MILP 的求解器状态和残余上下界保留，有限计算与独立穷举的证据层级在附录 A 区分。

## 数学有限核对

运行 `python checks/check_finite_lemmas.py`（仅需 Python 标准库）。
结果写入 `checks/finite_lemma_checks.json`。这些有限核对不认证渐近定理；完整证明在论文中。
先前的计算脚本和数据在两个原始 ZIP 中，运行前请阅读其 README。

## 排版复现

本次采用 KaTeX 0.19.0、marked 17.0.5、Playwright 1.62.1 和 Windows Edge 的 PDF 打印。
正文与公式保留可缩放显示；A4，页边距上/左/右 22 mm、下 21 mm。
当前机器正文中文字体为宋体；其他机器的字体或浏览器版本可能改变分页。

若要重新生成：在 `rendering` 下解包 `katex.tgz`，得到 `package/dist`；
在同一目录准备上述 Node 依赖，然后从包根目录运行 `node rendering/build_paper.cjs`。
可以用 `PAPER_NODE_MODULES` 指定 Node 依赖目录，用 `PAPER_BROWSER` 指定 Chromium/Edge 可执行文件。
Node 应支持 require() 加载 marked 的 ES 模块；本机捆绑 Node 已实际通过。
无需 TeX 安装。HTML 直接浏览不需要安装这些依赖。

PDF 检查使用 Python 的 pypdf、pdfplumber、Pillow 和 Poppler。
可用 `pdftoppm -r 85 -png erdos33_paper.pdf rendering/pages/page` 先生成页面图像，
再运行 `python rendering/qa_paper.py` 检查并生成联系表；`rendering/pages` 应先创建。

## 已完成的验证

全部 22 页均已渲染检查；784 个行内公式、
130 个展示公式解析通过，未发现页边裁切。
本轮有限数学核对已重跑通过。原始 ZIP 和最终 ZIP 均进行 CRC 检查。
