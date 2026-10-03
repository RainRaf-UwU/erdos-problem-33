# Erdős 问题 33：幂加法补集研究

本仓库保存关于平方及一般幂加法补集的研究论文、完整证明和计算记录。
当前版本整合先前两轮平方研究，以及所有固定整数 $r\ge2$ 的稀疏扰动推广。

**本文未解决 Erdős 问题 33。** 已证明结论、有限计算证据与未解决问题在正文中分别说明。

## 阅读与下载

| 内容 | 入口 |
| --- | --- |
| 22 页论文 PDF | [幂加法补集的稀疏扰动、碰撞集中与平方模稳定性](research/erdos33_paper.pdf) |
| 可编辑论文源文 | [Markdown / TeX 公式源文](research/erdos33_paper.md) |
| 离线 HTML | [下载后在浏览器打开](research/erdos33_paper.html) |
| 完整研究包 | [下载 ZIP](https://github.com/RainRaf-UwU/erdos-problem-33/raw/refs/heads/main/archives/erdos33_paper_bundle.zip) |
| 详细复现说明 | [研究包 README](research/README.md) |

论文版本为 **2026-10-03 研究草稿**，包含 15 节正文、两个附录、11 条参考文献，
并附英文摘要和英文主定理陈述。

## 主要结果

设 $S_r=\{m^r:m\in\mathbb N_0\}$，$D_r(A)=\limsup_{x\to\infty}A(x)/x^{1-1/r}$。
对每个固定 $r\ge2$，存在只依赖 $r$ 的集合 $B\subseteq\mathbb N$，满足

$$
B(x)=o(x^{1-1/r}),\qquad D_r(A\cup B)=D_r(A).
$$

加入 $B$ 后，新增的一阶表示总数为 $o(X)$，却可在选择的尺度上制造任意预指定的
表示重数和任意大的线性归一化高重数碰撞尾部，并使该尾部占总碰撞的比例趋于一。
完整量词、递归条件、端点估计与证明见论文第 2–5 节。

其他整合结果包括：

- 一般无限加项集合与任意趋于无穷归一化尺度的单点扰动原理。
- 平方模等差块产生超过 $X$ 乘每个固定对数幂的碰撞质量。
- 平方覆盖的前缀预算归约与分数覆盖原始、对偶证书。
- 根重数模线性规划、缺类密度惩罚、奇模数刚性及定量模稳定性。
- 近临界平方补集的峰值控制、受限平方碰撞集中和图论尾部界。
- 独立随机补集模型的严格障碍与有限计算证书。

在有限临界密度类中，平方碰撞的最优幂指数为一。
高次幂的精确最优指数、平方的最优次幂放大因子，以及通往 Erdős 33 的线性盈余桥接仍未确定。
论文没有把外部上界构造归为自身成果，也没有声称完成 Lean 编译或首创性认证。

## 材料结构

```text
research/
  erdos33_paper.pdf            完整论文
  erdos33_paper.md             可编辑源文
  erdos33_paper.html           自包含离线 HTML
  proof_reports/              三轮研究报告快照
  checks/                     有限核对脚本及结果
  prior_research/              旧研究 ZIP、证书和汇总记录
  rendering/                  排版及 PDF 检查程序
  MANIFEST.csv                研究包文件的 SHA-256
archives/
  erdos33_paper_bundle.zip     完整研究包原始归档
```

`research/` 按研究包原始字节展开，保留其文件清单；
先前的完整数据及计算程序也保存在 `prior_research/` 的两个原始 ZIP 中。
旧报告是历史快照，整合后的结论以当前论文为准。

## 复现有限核对

从仓库根目录运行：

```bash
python research/checks/check_finite_lemmas.py
```

该脚本只需要 Python 标准库，检查根区间端点、平方区间尾部下界、
小模等差块碰撞恒等式、零平方边界例子和有理数指数。
有限检查不替代渐近定理的证明。
PDF 排版复现与此前计算的依赖说明见 [研究包 README](research/README.md)。

## English

This repository contains a 22-page research draft on sparse perturbations of additive complements
of powers, together with earlier square-complement results, proofs, finite checks and reproducible
research archives. The principal theorem applies to every fixed integer $r\ge2$.
An English abstract and a full English theorem statement are included in the paper.
Erdős Problem 33 and the stated sharpness gaps remain unresolved.

Problem reference: [Erdős Problems #33](https://www.erdosproblems.com/33).
