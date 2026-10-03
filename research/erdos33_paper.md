# 幂加法补集的稀疏扰动、<br>碰撞集中与平方模稳定性

<div class="subtitle">Sparse perturbations, collision concentration and modular stability of additive complements of powers</div>
<div class="byline">研究论文草稿 · 2026 年 10 月 3 日</div>

**摘要.** 对固定整数 $r\ge2$，记 $S_r=\{m^r:m\ge0\}$。本文证明存在仅依赖 $r$ 的集合 $B\subseteq\mathbb N$，满足 $B(x)=o(x^{1-1/r})$，使任意给定补集 $A$ 在加入 $B$ 后保持临界归一化上密度，新增一阶表示总数为 $o(X)$，却可沿所选尺度制造任意预指定的表示重数和任意大的线性归一化高重数碰撞尾部；该尾部在总碰撞中所占比例还可趋于 $1$。对一般无限加项集合及任意趋于无穷的归一化尺度，给出相应的单点扰动原理。平方情形的模等差块进一步使碰撞质量超过 $X$ 乘每个固定对数幂，同时仍可限制平方项为 $X$ 的固定正比例。本文亦整合先前的平方研究：前缀预算的紧致性归约、分数覆盖的显式原始与对偶证书、保留根重数的模线性规划、缺类密度惩罚、奇模数临界刚性、近临界逐点模稳定性及统一峰值控制，并给出受限碰撞的二进制集中构造与图论尾部界。在有限临界密度类中，平方碰撞的最优幂指数为 $1$；高次幂的精确最优指数及平方的最优次幂因子仍未确定。本文未解决 Erdős 问题 33，也未证明近临界补集的统一线性表示盈余。

**关键词.** 加法补集；幂序列；表示函数；稀疏扰动；碰撞尾部；模卷积；分数覆盖。

**Abstract.** We construct universal sparse perturbations of additive complements of powers which preserve critical normalized upper density and change the first representation moment by $o(X)$, while producing arbitrarily large normalized collision tails. Along selected scales, the high-multiplicity tail accounts for a proportion tending to one of all pair collisions. We also establish a general fixed-summand perturbation principle and integrate quantitative modular stability, fractional-cover certificates and restricted square-collision results from the preceding research. In the class of finite critical normalized upper density, the optimal square collision power exponent is one; the precise higher-power exponent and the optimal square subpower amplification remain undetermined.

<div class="toc"></div>

## 1. 引言与研究范围

设 $\mathbb N=\{1,2,\ldots\}$、$\mathbb N_0=\{0,1,\ldots\}$。若集合 $A\subseteq\mathbb N$ 满足 $A+S_r$ 包含所有充分大的正整数，称 $A$ 为 $S_r$ 的渐近加法补集。定义
\[
A(x)=|A\cap[1,x]|,\qquad
D_r(A)=\limsup_{x\to\infty}\frac{A(x)}{x^{1-1/r}}.
\]
所有区间计数均取整数点。固定 $r$ 后才令 $x\to\infty$；本文不主张关于 $r\to\infty$ 的统一误差估计。

平方问题的核心常数为
\[
\mathcal C=\inf\{D_2(A):A\text{ 是 }S_2\text{ 的渐近加法补集}\}.
\]
本文沿用先前研究记录中已核对的界
\[
\frac4\pi\le\mathcal C\le\frac{13\sqrt2}{4}.
\]
左端是经典容量下界 [1,2]，命题 2.1 将给出证明；右端来自外部构造 [10]，本文不主张它是最新或最优上界。Erdős 问题 33 要求确定 $\mathcal C$ [1,3]。表示函数的一阶盈余是相关但不同的量；Ding 等的固定版本论文 [4] 给出幂补集的一阶盈余下界，在平方情形得到 $X^{3/4-o(1)}$ 级的结果。这仍是次线性尺度，不能直接推出 $\mathcal C>4/\pi$。

本文讨论的基本区别是一阶表示质量与二阶碰撞质量。许多必要碰撞可能集中在少数高重数点上。把总碰撞下界直接转换为线性一阶盈余，需要额外的反集中信息。下面的扰动定理表明：在保持临界密度、模归一化计数和一阶主项的情况下，高重数尾部本身可以任意放大。因此，某些试图统一忽略高重数尾部的辅助估计不能成立。

研究内容来自三组已有证明与计算记录：有限覆盖和模结构研究、平方受限碰撞研究、以及向全部整数幂的扰动推广。本文统一记号并重写为论文结构。文献中的经典结论与本文给出证明的结构结论分别注明。有限计算只用于检验明确公式和有限实例，不作为渐近结论的证明。结果的首创性尚未认证。

由于 $0\in S_r$，最终覆盖可通过加入有限个漏掉的正整数改为全部覆盖。有限修改不改变 $D_r$，也不影响本文使用的覆盖归约。除有限覆盖模型外，默认采用最终覆盖。

## 2. 表示函数、容量与主要结论

对 $C\subseteq\mathbb N$，定义
\[
R_{C,r}(n)=\#\{(c,m)\in C\times\mathbb N_0:c+m^r=n\},
\]
\[
\mathcal R_{C,r}(X)=\sum_{1\le n\le X}R_{C,r}(n),\qquad
E_{C,r}(X)=\mathcal R_{C,r}(X)-\lfloor X\rfloor,
\]
\[
P_{C,r}(X)=\sum_{1\le n\le X}\binom{R_{C,r}(n)}2,
\quad
Q_{C,r}(X;T)=\sum_{\substack{1\le n\le X\\R_{C,r}(n)\ge T}}
\binom{R_{C,r}(n)}2.
\]
$T>0$ 可以为实数。$E$ 是一阶盈余，$P$ 是全部无序表示对，$Q$ 是高重数尾部。对最终补集，$E(X)\ge-O(1)$。

**命题 2.1（容量上界）.** 固定 $r\ge2$，令 $\alpha=1/r$、$p=1-\alpha$。若 $D_r(C)=D<\infty$，则
\[
\limsup_{X\to\infty}\frac{\mathcal R_{C,r}(X)}X
\le D\,\Gamma(2-\alpha)\Gamma(1+\alpha).
\tag{2.1}
\]
特别地，平方补集满足
\[
\limsup_{X\to\infty}\frac{E_{C,2}(X)}X\le\frac\pi4D_2(C)-1.
\tag{2.2}
\]

*证明.* 精确计数给出
\[
\mathcal R_{C,r}(X)=\sum_{c\le X}
\bigl(\lfloor(X-c)^\alpha\rfloor+1\bigr)
=\sum_{c\le X}(X-c)^\alpha+O(C(X)).
\]
逐项积分或 Stieltjes 分部积分给出
\[
\sum_{c\le X}(X-c)^\alpha
=\alpha\int_0^X C(t)(X-t)^{\alpha-1}\,dt.
\]
任取 $\varepsilon>0$，在所有充分大的 $t$ 上有 $C(t)\le(D+\varepsilon)t^p$。固定初段对上述积分的贡献为 $o(X)$，且 $C(X)=O(X^p)=o(X)$。于是除以 $X$ 后的上极限至多
\[
(D+\varepsilon)\alpha\int_0^1u^p(1-u)^{\alpha-1}\,du
=(D+\varepsilon)\Gamma(p+1)\Gamma(\alpha+1).
\]
令 $\varepsilon\downarrow0$ 得 (2.1)。$\alpha=1/2$ 时乘积为 $\pi/4$，得 (2.2)。$\square$

**定理 2.2（统一零成本扰动）.** 对每个固定整数 $r\ge2$，存在只依赖 $r$ 的 $B\subseteq\mathbb N$，满足 $B(x)=o(x^{1-1/r})$。对每个 $A\subseteq\mathbb N$ 和任意预指定序列
\[
k_j\in\mathbb N,\quad T_j>0,\quad0\le L_j<\infty,
\]
可选择严格递增的整数序列 $N_j\le X_j\to\infty$，使
\[
R_{B,r}(N_j)\ge k_j,\qquad Q_{B,r}(X_j;T_j)\ge L_jX_j.
\tag{2.3}
\]
令 $A'=A\cup B$，则
\[
D_r(A')=D_r(A),\quad
\mathcal R_{A',r}(X)-\mathcal R_{A,r}(X)=o(X),
\tag{2.4}
\]
\[
\frac{Q_{A',r}(X_j;T_j)}{P_{A',r}(X_j)}\longrightarrow1.
\tag{2.5}
\]
密度等式在 $[0,+\infty]$ 中理解，(2.5) 无需有限密度假设。如果 $A$ 是补集，$A'$ 仍是补集。

当 $r\ge3$ 时，可另外保证
\[
\liminf_{j\to\infty}\frac{\log Q_{B,r}(X_j;T_j)}{\log X_j}
\ge\gamma_r:=\left(1-\frac1r\right)\left(1+\frac2r\right).
\tag{2.6}
\]
当 $r=2$ 时，可选择 $B$ 和目标使对每个固定 $c>0$ 都有
\[
\frac{Q_{B,2}(X_j;T_j)}{X_j(\log X_j)^c}\longrightarrow\infty.
\tag{2.7}
\]
定理的基本构造在第 4 节证明，平方加强在第 5 节证明。

## 3. 一般加项集合的扰动原理

**引理 3.1（密度稳定性）.** 若 $g:[1,\infty)\to(0,\infty)$ 且 $B(x)/g(x)\to0$，则对任意 $A\subseteq\mathbb N$，
\[
\limsup_{x\to\infty}\frac{(A\cup B)(x)}{g(x)}
=\limsup_{x\to\infty}\frac{A(x)}{g(x)}.
\]

*证明.* 逐点有
\[
0\le\frac{(A\cup B)(x)-A(x)}{g(x)}\le\frac{B(x)}{g(x)}.
\]
原 limsup 为 $+\infty$ 时，由左侧单调性即可得等式。若其为有限数 $d$，给定 $\varepsilon>0$，最终同时有 $A(x)/g(x)\le d+\varepsilon$、$B(x)/g(x)\le\varepsilon$，故新 limsup 至多 $d+2\varepsilon$。令 $\varepsilon\downarrow0$，并结合反向不等式。$\square$

**定理 3.2（一般固定加项集合）.** 设 $S\subseteq\mathbb N_0$ 为无限集合，$g(x)>0$ 且 $g(x)\to\infty$。对任意正整数序列 $(k_j)$，存在 $B\subseteq\mathbb N$ 和严格递增的 $N_j\to\infty$，使
\[
B(x)=o(g(x)),\qquad R_{B,S}(N_j)\ge k_j,
\]
其中 $R_{B,S}(n)=\#\{(b,s)\in B\times S:b+s=n\}$。加入 $B$ 保持每个原集合按 $g$ 归一化的上密度，并保持对 $S$ 的最终或全部覆盖。

*证明.* 将 $S$ 严格递增枚举为 $s_1<s_2<\cdots$，令 $K_j=\sum_{i\le j}k_i$、$H_j=s_{k_j}$。令 $q_j$ 为使所有实数 $x\ge q_j$ 均有 $g(x)\ge j^2K_j$ 的最小正整数；$g\to\infty$ 保证其存在。设 $N_0=0$，递归定义
\[
u_j=\max\{N_{j-1}+1,jH_j+1,q_j\},\qquad N_j=u_j+H_j,
\]
\[
G_j=\{N_j-s_i:1\le i\le k_j\},\qquad B=\bigcup_jG_j.
\]
每块有 $k_j$ 个不同的正元素，全部位于 $[u_j,N_j]$，而下一起点 $u_{j+1}>N_j$。因此递归逐项可行且块分离。若 $u_j\le x<u_{j+1}$，则
\[
B(x)\le K_j,\qquad B(x)/g(x)\le j^{-2}.
\]
当 $x\to\infty$ 时相应 $j\to\infty$，得到全部尺度的 $o(g(x))$。每个 $s_i$ 给出 $N_j$ 的一个表示。密度应用引理 3.1；原表示在并集中保持，因此覆盖保持。$\square$

此定理不使用差分因式分解，甚至不需要 $S(x)$ 的幂律。如果 $S(x)\asymp x^\theta$、$0<\theta<1$，取 $g=x^{1-\theta}$ 即得到相应尺度。该尺度的自然性来自 $A(x)S(x)\ge\lfloor x\rfloor-O(1)$。这只是补集的必要计数尺度，不保证每个具体 $S$ 有同阶补集。若 $g$ 为常数，$B(x)=o(g(x))$ 强制 $B=\varnothing$，所以 $g\to\infty$ 不能省略。

## 4. 幂补集主定理的完整构造

### 4.1 保覆盖、一阶质量与分块控制

若 $A\subseteq A'=A\cup B$，则 $R_{A',r}(n)\ge R_{A,r}(n)$，并且
\[
0\le\mathcal R_{A',r}(X)-\mathcal R_{A,r}(X)
\le B(X)(\lfloor X^{1/r}\rfloor+1).
\tag{4.1}
\]
因为每个新增表示使用一个 $b\in B\setminus A$，而每个 $b\le X$ 至多配上右端所示数量的根。故 $B(X)=o(X^{1-1/r})$ 自动给出新增一阶质量 $o(X)$。

下面反复使用实际块起点控制任意 $x$。若非空有限块 $G_j\subseteq[u_j,v_j]$ 满足 $v_j<u_{j+1}$，并记 $K_j=|G_j|$、$S_j=\sum_{i\le j}K_i$，那么对 $u_j\le x<u_{j+1}$ 有 $B(x)\le S_j$。因此只要在块的真实起点而非目标点建立 $S_j/u_j^p\to0$，即可得到 $B(x)=o(x^p)$。

### 4.2 任意重数的窄单点块

**引理 4.1.** 固定 $r\ge2$、$p=1-1/r$。给定 $(k_j)$，设 $S_j=\sum_{i\le j}k_i$、$N_0=0$，定义
\[
N_j=\left\lceil\max\{4N_{j-1}+2,\ 2j^2k_j^r,\ 2(j^2S_j)^{1/p}\}\right\rceil,
\]
\[
G_j=\{N_j-m^r:1\le m\le k_j\}.
\]
则 $G=\bigcup_jG_j$ 满足 $G(x)=o(x^p)$、$R_{G,r}(N_j)\ge k_j$，且块宽与目标之比趋于零。

*证明.* 每步最大值有限，递归有定义。严格递增的 $m^r$ 保证块内互异。令 $u_j=N_j-k_j^r$，则
\[
u_j\ge N_j/2\ge2N_{j-1}+1>N_{j-1},\qquad G_j\subseteq[u_j,N_j-1].
\]
所以元素为正、块分离、起点趋于无穷。对 $u_j\le x<u_{j+1}$，
\[
\frac{G(x)}{x^p}\le\frac{S_j}{(N_j/2)^p}\le j^{-2}\to0.
\]
每个 $m$ 给出 $N_j=(N_j-m^r)+m^r$。另外 $k_j^r/N_j\le1/(2j^2)\to0$。$\square$

### 4.3 多目标区间块与尾部比例

**引理 4.2.** 若 $G=[a+1,a+2H^r]\cap\mathbb N$，其中 $a,H\ge1$ 为整数，则在 $H^r$ 个目标
\[
n\in[a+H^r+1,a+2H^r]
\]
上，所有 $m=0,\ldots,H$ 都给出有效表示。因此 $T\le H+1$、$X\ge a+2H^r$ 时，
\[
Q_{G,r}(X;T)\ge H^r\binom{H+1}{2}\ge\tfrac12H^{r+2}.
\tag{4.2}
\]

*证明.* $a+1\le n-m^r\le a+2H^r$，不同根给出不同表示。目标数为 $H^r$，逐点相加。$\square$

**引理 4.3.** 对任意非负整数向量 $R(1),\ldots,R(X)$，令 $P=\sum\binom{R(n)}2$、$H=\sum_{R(n)\ge T}\binom{R(n)}2$、$U=\max(2,\lceil T\rceil)$。若 $H\ge X$，则
\[
1-H/P\le U\sqrt{X/H}.
\tag{4.3}
\]

*证明.* 记 $E=\sum R(n)$。低重数贡献至多 $UE/2$，而 Cauchy--Schwarz 给出 $P\ge E^2/(2X)-E/2$。若 $E\le2\sqrt{HX}$，用 $P\ge H$ 得 $(P-H)/P\le U\sqrt{X/H}$。若 $E>2\sqrt{HX}\ge2X$，则 $P\ge E^2/(4X)$，从而 $(P-H)/P\le2UX/E<U\sqrt{X/H}$。$\square$

### 4.4 平方区间块

**引理 4.4.** 设 $G=[a+1,a+K]$、$U=\max(2,\lceil T\rceil)$、$K\ge128U^2$。若 $X\ge a+K^2/(64U^2)$，则
\[
Q_{G,2}(X;T)\ge\frac{K^2}{256}\log\frac{K}{64U^2}.
\tag{4.4}
\]

*证明.* 令 $H=\lfloor K^2/(64U^2)\rfloor\ge K$。对整数 $K\le t\le H$，目标 $a+t$ 的根区间为 $[\sqrt{t-K},\sqrt{t-1}]$，长度至少 $K/(4\sqrt t)$。闭区间包含的整数数至少为其长度减一。由 $K/(4\sqrt t)\ge2U\ge4$，
\[
R_{G,2}(a+t)\ge\frac{K}{4\sqrt t}-1\ge\frac K{8\sqrt t}\ge U.
\]
对整数 $R\ge2$ 有 $\binom R2\ge R^2/4$，故每点贡献至少 $K^2/(256t)$。最后
\[
\sum_{t=K}^H\frac1t\ge\int_K^{H+1}\frac{du}{u}
>\log\frac{K}{64U^2}.
\]
这些目标均不超过 $X$，得结论。$\square$

给定序列，置 $U_j=\max(2,k_j,\lceil T_j\rceil)$、$F_j=\max(1,L_j,j^4U_j^2)$、$S_0=0$。定义
\[
K_j=\left\lceil\max\{2,S_{j-1},128U_j^2,
64U_j^2e^{4096j^2F_j}\}\right\rceil,\quad S_j=S_{j-1}+K_j,
\]
\[
a_j=j^2S_j^2,\quad B_j=[a_j+1,a_j+K_j],
\quad N_j=a_j+K_j,\quad X_j=4a_j.
\tag{4.5}
\]
这些量逐项有限，$S_j\le2K_j$。又 $a_{j+1}-a_j\ge(2j+1)S_j^2>K_j$，故块分离。对真实块起点之间的每个 $x$，有 $B(x)/\sqrt x\le1/j\to0$。在 $N_j$ 的重数至少为 $\lfloor\sqrt{K_j-1}\rfloor+1\ge k_j$。引理 4.4 中所有目标均不超过 $X_j$，并给出
\[
Q_{B,2}(X_j;T_j)\ge16j^2F_jK_j^2\ge F_jX_j.
\tag{4.6}
\]
最后一步使用 $X_j=4j^2S_j^2\le16j^2K_j^2$。

### 4.5 高次幂区间块

固定 $r\ge3$，令 $p=1-1/r$、$d=1+2/r$、$\gamma=pd>1$、$c_r=2^{-(r+3+d)}$。$U_j,F_j$ 同上。令 $X_0=2,S_0=0$。第 $j$ 步取满足以下全部条件的最小整数 $e_j\ge1$，并置 $X=2^{e_j}$：
\[
X\ge4X_{j-1},\quad X\ge j^j,\quad S_{j-1}\le X^p/j^2,
\quad X^p/j^2\le X/2,
\]
\[
Z:=\left(\frac{X^p}{2j^2}\right)^{1/r}\ge2U_j,
\qquad c_rj^{-2d}X^{\gamma-1}\ge F_j.
\tag{4.7}
\]
定义 $X_j=X$、$H_j=\lfloor Z\rfloor$、$K_j=2H_j^r$、$S_j=S_{j-1}+K_j$，以及
\[
a_j=X_j/2,\qquad B_j=[a_j+1,a_j+K_j],\qquad
N_j=a_j+H_j^r+1.
\]
对固定 $j$，所有先前量有限；$X^p,Z,X^{\gamma-1}$ 趋于无穷，而 $X^{p-1}$ 趋于零，所以 (4.7) 最终同时成立，最小 $e_j$ 存在。每块位于 $[X_j/2+1,X_j]$，下一起点超过 $2X_j$。对 $a_j+1\le x<a_{j+1}+1$，
\[
\frac{B(x)}{x^p}\le\frac{2X_j^p/j^2}{(X_j/2)^p}
=2^{p+1}j^{-2}\to0.
\]
由 $H_j\ge Z/2\ge U_j$ 和引理 4.2，
\[
R_{B,r}(N_j)\ge k_j,\qquad
Q_{B,r}(X_j;T_j)\ge\tfrac12H_j^{r+2}
\ge c_rj^{-2d}X_j^\gamma\ge F_jX_j.
\tag{4.8}
\]
又 $\log j/\log X_j\to0$，对 (4.8) 取对数得到 (2.6)。

### 4.6 完成主定理与统一量词

两种构造都给出 $B=o(x^p)$、预指定峰值与 $Q\ge F_jX_j$。并集的表示数不减，所以同样的尾部下界适用于 $A\cup B$。引理 4.3 给出
\[
1-\frac{Q_{A\cup B,r}(X_j;T_j)}{P_{A\cup B,r}(X_j)}\le j^{-2}.
\]
引理 3.1 和 (4.1) 给出密度与一阶质量保持，覆盖由包含关系保持。

为使 $B$ 只依赖 $r$，先固定原构造的 $k_\ell=T_\ell=L_\ell=\ell$。对任意新序列，递归选择
\[
\ell_j=\max\{\ell_{j-1}+1,j,k_j,\lceil T_j\rceil,\lceil L_j\rceil\},
\qquad\ell_0=0,
\]
并沿原来的 $N_{\ell_j},X_{\ell_j}$ 取子序列。降低阈值使 $Q(X_{\ell_j};T_j)\ge Q(X_{\ell_j};\ell_j)$，所有重数、质量与比例结论转移。指数下界沿子序列保持。平方更强的 (2.7) 在下一节证明。$\square$

## 5. 平方的模等差块与超对数放大

令 $p_i$ 为递增的奇素数，$h\ge16$，置
\[
q=\prod_{i\le h}p_i,\quad K=\lfloor q/h^2\rfloor,\quad
a=qK,\quad X=3qK,
\]
\[
G=\{a+qt:0\le t<K\},\quad
M=\lfloor\sqrt{qK}/4\rfloor,\quad I=\{M,\ldots,2M-1\}.
\]
令 $V$ 为模 $q$ 的平方剩余类数量。由中国剩余定理和奇素数平方根的 $\pm$ 配对，
\[
V=\prod_{i\le h}\frac{p_i+1}{2}\le q(2/3)^h.
\tag{5.1}
\]
要求 $q/h^2\ge2$、$\sqrt{qK}\ge8$、$M\ge2V$；这些条件在充分大的 $h$ 时成立，因为 $K\ge q/(2h^2)$、$M\ge q/(8\sqrt2h)$。

把 $I$ 中的根按平方剩余类计为 $z_u$，则 $\sum z_u=M$，而
\[
\sum_u\binom{z_u}{2}\ge\tfrac12(M^2/V-M)\ge M^2/(4V).
\]
每一对 $m_1>m_2$ 满足正整数 $\Delta=(m_1^2-m_2^2)/q\le4M^2/q\le K/4$。它与 $G$ 中至少 $K-\Delta\ge3K/4$ 对元素组成碰撞。输出不超过
\[
a+q(K-1)+4M^2\le(9/4)qK<X.
\]
不同根对和元素对产生不同的无序表示对：从表示对可恢复两个根与两个元素。因此
\[
\frac{P_{G,2}(X)}X\ge\frac K{1024V}
\ge\frac{(3/2)^h}{2048h^2}.
\tag{5.2}
\]
对 $U=\max(2,\lceil T\rceil)$，低于阈值的每点碰撞至多 $U^2/2$，故
\[
\frac{Q_{G,2}(X;T)}X\ge\frac{(3/2)^h}{2048h^2}-\frac{U^2}2.
\tag{5.3}
\]

给定 $(T_j)$，第 $j$ 步取满足有限块条件的最小 $h_j>h_{j-1}$、$h_j\ge\max(16,j)$，并要求 $a_j>X_{j-1}$、先前元素总数不超过 $K_j$、(5.3) 的右侧至少为
\[
j(\log X_j)^j+j^4U_j^2.
\]
递归可无限进行。事实上，Bertrand 定理反复给出 $p_i\le3\cdot2^i$，故 $\log X=O(h^2)$，而 $(3/2)^h$ 超过固定 $j$ 对应的每个多项式；$K,a\to\infty$ 保证其余条件。对 $a_j\le x<a_{j+1}$，
\[
B(x)/\sqrt x\le2K_j/\sqrt{q_jK_j}\le2/h_j\to0.
\]
对每个固定 $c>0$，最终 $j>c$，于是 $Q/(X_j(\log X_j)^c)\ge j(\log X_j)^{j-c}\to\infty$。

再先令 $T_\ell=\ell$ 固定此 $B$，对任意新的 $k_j,T_j,L_j$ 选择 $\ell_j\ge\max(\ell_{j-1}+1,j,k_j,\lceil T_j\rceil,\lceil L_j\rceil)$。每个原块有 $Q_{G_\ell,2}(X_\ell;\ell)>0$，取满足 $R_{G_\ell,2}\ge\ell$ 的最小目标为 $N_\ell$。它位于 $[a_\ell,X_\ell]$，因此目标严格递增。引理 4.3 仍给出任意 $A$ 的比例结论。这完成 (2.7) 并保留主定理全部结论。

所有这里使用的根至少为 $M$，所以平方项至少为 $M^2\ge qK/64=X/192$，输出至少为 $a=X/3$。因此对固定 $K_0\ge96$，此构造也适用于限制 $m^2\ge X/(2K_0)$、目标 $n\ge X/K_0$ 的平方表示。这一点将它与第 11 节的先前受限碰撞研究联系起来。

## 6. 碰撞上界、指数与成本的尖锐性

### 6.1 差分计数与 Hua 上界

**命题 6.1.** 对任意 $C\subseteq\mathbb N$，
\[
P_{C,r}(X)\le\binom{C(X)}2\tau_*(X),\qquad
P_{C,r}(X)\le\tfrac12C(X)(\lfloor X^{1/r}\rfloor+1)^2,
\tag{6.1}
\]
其中 $\tau_*(X)=\max_{1\le n\le X}\tau(n)$。

*证明.* 固定 $b_1<b_2$，碰撞要求 $m_1>m_2$ 且 $m_1^r-m_2^r=b_2-b_1=d$。$v=m_1-m_2$ 是 $d$ 的正因子，因为
\[
m_1^r-m_2^r=(m_1-m_2)
(m_1^{r-1}+m_1^{r-2}m_2+\cdots+m_2^{r-1}).
\]
固定 $v$ 时，$(m+v)^r-m^r$ 在 $m\ge0$ 上严格递增，故每个因子至多一个根对。对元素对相加得到第一式。第二式由根数量上界和总表示数上界得到。$\square$

对每个 $\varepsilon>0$，$\tau(n)\ll_\varepsilon n^\varepsilon$ 可作初等证明：当素数 $\ell\ge2^{1/\varepsilon}$ 时，$a+1\le2^a\le\ell^{\varepsilon a}$；对有限多个更小素数，用有限常数 $\sup_{a\ge0}(a+1)\ell^{-\varepsilon a}$ 控制。逐素数相乘即可。

对 $r\ge3$，还可调用经典 Hua 引理 [5]。令 $t=2^{r-1}$，$F(\alpha)=\sum_{c\in C,c\le X}e(c\alpha)$，$G(\alpha)=\sum_{m=0}^{H}e(m^r\alpha)$，$H=\lfloor X^{1/r}\rfloor$、$K=C(X)$。正交性及 Hölder 给出
\[
2P_{C,r}(X)\le\int_0^1|F|^2|G|^2
\le\left(\int|F|^{2t/(t-1)}\right)^{(t-1)/t}
\left(\int|G|^{2t}\right)^{1/t}.
\]
$|F|\le K$、$\int|F|^2=K$ 控制第一因子为 $K^{1+1/t}$。Hua 输入为 $\int|G|^{2t}\ll_{r,\varepsilon}H^{2t-r+\varepsilon}$；[5] 的单方程情形陈述该引理，原文允许有符号根，限制到非负根只减少整数解计数。因此
\[
P_{C,r}(X)\ll_{r,\varepsilon}K^{1+1/t}H^{2-r/t+\varepsilon}.
\tag{6.2}
\]
当 $C(X)=O(X^{1-1/r})$ 时，得到指数上界
\[
\lambda_r=1+\frac1r-\frac1{r2^{r-1}}.
\]
主扰动定理不依赖 Hua 引理。本文不称 (6.2) 为最优或文献中的最佳上界。

| 情形 | 可制造的碰撞幂指数 | 本文采用的上界指数 |
|---|---|---|
| $r=2$ | $1$，并超过每个固定对数幂 | $1$ |
| $r=3$ | 每个 $\alpha<10/9$ | $5/4$ |
| $r=4$ | 每个 $\alpha<9/8$ | $39/32$ |
| $r\ge5$ | 每个 $\alpha<1+1/r-2/r^2$ | $1+1/r-1/(r2^{r-1})$ |

在有限临界密度类中，平方最大幂指数为 $1$，因为 (6.1) 排除每个大于 $1$ 的固定指数，而第 5 节达到 $X$ 以上任意固定对数幂。高次幂的构造指数与上界没有匹配；特别是不能把 $10/9$ 或 $9/8$ 声称为最优值。

### 6.2 单点相变、预算与位置

窄块的 $k^r=o(N)$ 只给出单点贡献 $k^2=o(N^{2/r})$。对所有集合，$R_{C,r}(N)\le\lfloor(N-1)^{1/r}\rfloor+1$；对纯扰动还满足 $R_{B,r}(N)\le B(N)$。因此平方零成本峰值必须为 $o(\sqrt N)$。对 $r>2$，却可零成本达到常数倍 $N^{1/r}$：取 $N_j=(2h_j)^r$、$G_j=\{N_j-m^r:0\le m<h_j\}$，递归选最小 $h_j\ge\max(k_j,j)$，使
\[
N_j/2>N_{j-1},\qquad \sum_{i<j}h_i\le N_j^{1-1/r}/j^2,
\qquad h_j/N_j^{1-1/r}\le j^{-2}.
\]
最后条件可行，因为 $h/(2h)^{r-1}\to0$。块起点至少为 $N_j/2$，故任意 $x$ 的密度比至多 $2^{p+1}/j^2$。这里实际重数 $h_j$ 与 $N_j$ 满足 $N_j\asymp h_j^r$；不表示任意缓慢的预指定 $k_j$ 都可在分离块构造中满足 $N_j\asymp k_j^r$。

$o(x^p)$ 是对所有输入统一保持 $D_r$ 的自然充分条件，$O(x^p)$ 不够。集合 $C_\mu=\{\lceil(n/\mu)^{1/p}\rceil:n\ge1\}$ 去掉有限个重复后有 $C_\mu(x)\sim\mu x^p$。取 $A=\varnothing$ 即改变密度；在有限密度补集类中取 $\mu>D_r(A)$ 同样改变密度。但某个特定 $B\subseteq A$ 无论多大都不改变并集，因此不能把充分条件误称为逐集合必要条件。

若给定 $L(x)>0$ 且 $h(x)=x^p/L(x)\to\infty$，定理 3.2 取 $g=h$ 可使 $B=o(h)$，并制造预指定单点重数。$h\to\infty$ 是无限 $B$ 满足 $B=O(h)$ 的必要条件；否则沿 $h$ 有界的无穷子序列，$B$ 的计数也有界。

这个任意预算结论不扩展为任意超线性碰撞质量。平方取 $L(x)=\sqrt{\tau_*(x)}\log x=x^{o(1)}$。尽管 $\sqrt x/L(x)\to\infty$，若 $B(x)=O(\sqrt x/L(x))$，(6.1) 给出 $P_{B,2}(X)=O(X/(\log X)^2)=o(X)$。

仅用 $|B|$ 不能限制碰撞总数。取 $B=\{1,1+d\}$，$d$ 为奇数；每个因子对 $d=uv$、$u\le v$ 给出 $m_1=(u+v)/2$、$m_2=(v-u)/2$ 的平方碰撞。足够大的截止下，碰撞数为非平方 $d$ 的 $\tau(d)/2$，平方 $d$ 的 $(\tau(d)+1)/2$；后者计入零平方。$|B|=2$ 而该数可任意大。因此有效极值上界必须包含差值大小或截止 $X$。

### 6.3 不同量词下的 uniform 估计

对每个固定输入的零成本扰动，平方可破坏 $Q=o(X^\beta)$ 的所有 $\beta\le1$；有限密度时 $\beta>1$ 不可能。高次幂可以破坏每个 $\beta<\gamma_r$；有限密度时 (6.2) 排除 $\beta>\lambda_r$。中间区间以及纯扰动的端点没有确定。

整个有限密度补集类在 $\beta=\gamma_r$ 的共同小 $o$ 断言也有反例。令 $b_j=2^{j-1}$，取 $A$ 为区间 $[b_j,b_j+\lceil r2^{(j+1)p}\rceil]$ 的并。对 $2^j\le n<2^{j+1}$，设 $t=(n-b_j)^{1/r}$、$m=\lfloor t\rfloor$，则
\[
0\le n-b_j-m^r=(t-m)\sum_{i=0}^{r-1}t^{r-1-i}m^i<r2^{(j+1)p}.
\]
所以覆盖成立，且块长的几何级数给出 $A(x)=O(x^p)$。在 $X=2^j$，该块含有引理 4.2 所需的长区间，所以对任意固定 $T$，$Q_{A,r}(X;T)\ge c_r'X^{\gamma_r}$，其中 $c_r'>0$。这是类中存在性反例，不是对每个输入的端点扰动保证。

若把“uniform”解释为每个 $X$ 上真正的 $\sup_A$，有限密度类允许任意长的有限修改；加入 $[1,X]$ 保持 $D_r$，却使前 $X$ 的表示数达到根数上界。因此这样的上确界已有 $X^{1+2/r}$ 阶。对不限制密度的补集类，$A=\mathbb N$ 也满足
\[
P_{\mathbb N,r}(X)\sim\frac{X^{1+2/r}}{2(1+2/r)}.
\]
这些量词与每个固定有限密度集合的最终上界不能混用。

## 7. 平方覆盖的前缀归约与分数证书

### 7.1 保留所有前缀的有限归约

记 $S=S_2$。对整数 $K\ge0,N\ge1$，定义
\[
H_K(N)=\min_{\substack{B\subseteq[1,N]\\{}[1,N]\subseteq B+S}}
\max\left(0,\max_{1\le m\le N}\frac{B(m)-K}{\sqrt m}\right).
\]
**命题 7.1.**
\[
\mathcal C=\lim_{K\to\infty}\lim_{N\to\infty}H_K(N).
\tag{7.1}
\]

*证明.* 固定 $K$，较长覆盖的截断仍覆盖较短区间，所以 $H_K(N)$ 不减；令极限为 $h_K$。第 6.3 节的显式补集有有限密度，其所有前缀比值上确界有限，故 $h_K<\infty$。每个长度都有覆盖前缀，满足 $B(m)\le K+h_K\sqrt m$。把这些二进制前缀组成有限分支树；截断保持覆盖与预算，树每层非空。König 引理给出同一个无限集合 $A$，覆盖全部整数且满足所有预算。因此 $\mathcal C\le h_K$。

反之，任取有限密度补集 $A$ 并先修补有限漏点。对 $c>D_2(A)$，最终 $A(m)\le c\sqrt m$；用一个有限整数 $K$ 吸收其余偏差，得到所有 $m$ 的 $A(m)\le K+c\sqrt m$。故 $h_K\le c$。令 $c\downarrow D_2(A)$，再对 $A$ 取下确界。$h_K$ 关于 $K$ 不增，得 (7.1)。$\square$

极限顺序不能交换：固定 $N$，取 $K\ge N$ 即有 $H_K(N)=0$。普通有限覆盖最小数不控制前缀预算，因此其 $2\sqrt N+O(1)$ 上界不推出 $\mathcal C\le2$。

### 7.2 分数覆盖的准确主项

令 $f_{\rm frac}(N)$ 为矩阵 $M_{m,a}=1_{m-a\in S}$ 的覆盖线性规划最优值：原始变量 $x_a\ge0$、$Mx\ge\mathbf1$，对偶变量 $y_m\ge0$、$M^Ty\le\mathbf1$。

**命题 7.2.**
\[
f_{\rm frac}(N)=\frac4\pi\sqrt N+O(N^{1/4}).
\tag{7.2}
\]

*对偶证明.* 对 $H>0$，取 $w_m=(N-m+H)^{-1/2}$。每列 $a$ 的权重和满足
\[
\sum_{n^2\le N-a}w_{a+n^2}
\le\int_0^{\sqrt{N-a}}\frac{dx}{\sqrt{N-a+H-x^2}}+H^{-1/2}
\le\pi/2+H^{-1/2}.
\]
因为被积函数递增，除最后一项外可由右侧单位区间的积分控制。另一方面，递减函数的和控制积分，故 $\sum_{m=1}^Nw_m\ge2(\sqrt{N+H}-\sqrt H)$。缩放 $w$ 使其列和至多一，得到
\[
f_{\rm frac}(N)\ge
\frac{2(\sqrt{N+H}-\sqrt H)}{\pi/2+H^{-1/2}}.
\]
取 $H=\sqrt N$，得所需下界。

*原始证明.* 对全部 $a\ge1$ 定义同一个无限权重
\[
x_a=\min\left(1,\frac2{\pi\sqrt a}+\frac{\sqrt2}{a^{3/4}}\right).
\]
给定 $m$，令 $L=\lfloor\sqrt{m-1}\rfloor\ge\sqrt m-1$。积分比较给出
\[
\sum_{n=0}^L(m-n^2)^{-1/2}\ge\arcsin(L/\sqrt m)
\ge\pi/2-(\pi/\sqrt2)m^{-1/4},
\]
最后一步使用 $1-\cos\theta\ge2\theta^2/\pi^2$，$0\le\theta\le\pi/2$。又
\[
\sum_{n=0}^L(m-n^2)^{-3/4}\ge(L+1)m^{-3/4}\ge m^{-1/4}.
\]
未截断权重之和至少为一。若某项大于一，截断后该项已单独覆盖；否则没有变化。所以所有约束满足。其前缀总权重不超过 $(4/\pi)\sqrt N+4\sqrt2N^{1/4}+O(1)$。$\square$

主项是经典 $4/\pi$，不是整数补集的端点改进。原始证书是同一个无限分数覆盖，而不是随截止变化的有限解。

## 8. 根重数模线性规划与奇模数刚性

### 8.1 从无限补集到保根重数的有限模型

对模 $q$ 定义 $R_q(u)=\#\{v\bmod q:v^2=u\}$、$Q_q=\{u:R_q(u)>0\}$。对支撑 $B\subseteq\mathbb Z/q\mathbb Z$ 定义
\[
\Lambda(q,B)=\min\left\{\sum_{b\in B}z_b:z_b\ge0,
\ \sum_{b\in B}R_q(u-b)z_b\ge1\ (u\bmod q)\right\}.
\]
其有限可行性的充要条件是 $B+Q_q$ 覆盖全群。

**命题 8.1.** 若平方补集 $A$ 在 $B$ 之外仅有 $o(\sqrt x)$ 个元素，则
\[
D_2(A)\ge\frac4\pi\Lambda(q,B).
\tag{8.1}
\]

*证明.* 若密度无穷，下界成立。否则令 $\beta=\sqrt\pi/2$，
\[
F_b(t)=\sum_{a\in A,a\equiv b(q)}e^{-ta},\quad
z_b(t)=\beta\sqrt t F_b(t),\quad s(t)=\sum_bz_b(t).
\]
分部积分与 limsup 的最终上包络给出
\[
\limsup_{t\downarrow0}s(t)\le\frac\pi4D_2(A),\qquad
\limsup z_b(t)\le\frac\pi4D_b,
\tag{8.2}
\]
其中 $D_b=\limsup A_b(x)/\sqrt x$。固定 $q$，对根等差数列作积分比较，得到
\[
\Theta_u(t):=\sum_{m\ge0,m^2\equiv u(q)}e^{-tm^2}
=\frac{\beta R_q(u)}{q\sqrt t}+O_q(1).
\]
每个单调递减根等差列与其积分的差为 $O(1)$；相加得到该式。最终覆盖使每个目标类满足
\[
\sum_bF_b(t)\Theta_{u-b}(t)\ge1/(qt)+O_q(1).
\]
乘 $qt$，使用 $F_b=O(t^{-1/2})$，得到 $R_q*z(t)\ge(1-o(1))\mathbf1$。支撑外的 $o(\sqrt x)$ 计数经同一积分也给出 $z_b=o(1)$。删掉这些分量并以 $1-o(1)$ 缩放，就得到有限 LP 的可行向量。与 (8.2) 合并得 (8.1)。$\square$

### 8.2 奇素数逆核、缺类惩罚与 CRT

对奇素数 $p$，令 $\chi$ 为二次特征，$\chi(0)=0$。循环卷积满足
\[
R_p=1+\chi,\qquad \chi*\chi=\chi(-1)(p\delta_0-1).
\]
后一个恒等式在零点直接计算；在非零点作变量缩放，再数方程 $y^2=v^2-v$。它等价于 $(2v-1-2y)(2v-1+2y)=1$，有 $p-1$ 个解，故 $\sum_v\chi(v^2-v)=-1$。因此
\[
T_p(u)=p^{-2}+\chi(-1)\chi(u)/p,
\qquad R_p*T_p=\delta_0.
\tag{8.3}
\]
最小、最大值分别为 $-(p-1)/p^2$、$(p+1)/p^2$。

若 $z\ge0$、$R_p*z=\mathbf1+e$、$e\ge0$，令 $s=\sum z$。各列和为 $p$，所以 $\sum e=p(s-1)$。应用逆核的最小值得
\[
z_b+\frac{p-1}{p}s\ge1.
\]
对第 8.1 节近似可行向量先缩放误差，再应用该不等式与 (8.2)，得到
\[
D_2(A)+\frac p{p-1}D_b\ge\frac{4p}{\pi(p-1)}.
\tag{8.4}
\]
尤其一个类仅有 $o(\sqrt x)$ 元素时，$D_2(A)\ge4p/(\pi(p-1))$。

有限 LP 的单缺类值精确为
\[
\Lambda(p,\mathbb F_p\setminus\{b\})=p/(p-1).
\tag{8.5}
\]
下界来自 $z_b=0$。选 $u_0$ 使 $T_p(b-u_0)=-(p-1)/p^2$，令
\[
z_j=1/p+\frac p{p-1}T_p(j-u_0).
\]
分量只取 $0,1/(p-1),2/(p-1)$，指定类为零，卷积为 $\mathbf1+(p/(p-1))\mathbf e_{u_0}$，总和为 $p/(p-1)$。这给出匹配的原始证书；不表示无限整数补集能达到该下界。

互素模数的根核为张量积。对矩形支撑，有限 LP 强对偶及原始、对偶向量的张量积给出 $\Lambda(q_1q_2,B_1\times B_2)=\Lambda(q_1,B_1)\Lambda(q_2,B_2)$。因此有限多个不同奇素数各缺一个归一化零密度类时，
\[
D_2(A)\ge\frac4\pi\prod_p\frac p{p-1}.
\]
所有极限中的模数固定，没有将增长模数放进未经控制的误差。

### 8.3 临界密度的所有奇模数刚性

**命题 8.2（条件式结构结论）.** 若某平方补集满足 $D_2(A)=4/\pi$，则对每个固定奇数 $q$ 和每个类 $b$，
\[
A_b(x)\sim\frac4{\pi q}\sqrt x.
\tag{8.6}
\]
该命题不假设这种补集存在。

*证明.* 将近似覆盖约束对全部类求和，结合 (8.2)，得到 $s(t)\to1$，从而 $R_q*z(t)\to\mathbf1$。奇模数卷积矩阵的特征值为完整 Gauss 和 $G(h;q)=\sum_ve(hv^2/q)$。因 $2$ 可逆，变量变换 $v=x-y,w=x+y$ 给出
\[
|G(h;q)|^2=\sum_{v,w}e(hvw/q)=q\gcd(h,q)>0.
\]
所以矩阵可逆，$z_b(t)\to1/q$，即 $F_b(t)\sim2(q\sqrt\pi)^{-1}t^{-1/2}$。

为把平滑极限转为普通计数，定义 $\mu_X=X^{-1/2}\sum_{a\in A_b}\delta_{a/X}$。$A(x)=O(\sqrt x)$ 给出局部质量的一致界，故任意子序列有局部弱收敛子列。对每个 $u>0$，其 Laplace 变换趋于 $2(q\sqrt\pi)^{-1}u^{-1/2}$。尾部由 $\mu_X([0,y])\ll\sqrt y+X^{-1/2}$ 和分部积分一致控制，因此弱极限保留该变换。Laplace 变换唯一性使极限测度为 $2(\pi q)^{-1}y^{-1/2}dy$。该测度在 $1$ 无原子；所有子列极限相同，故 $A_b(X)/\sqrt X\to4/(\pi q)$。$\square$

## 9. 有限定量模稳定性与近临界峰值

### 9.1 有限覆盖的统一误差

**定理 9.1.** 设 $A_N\subseteq[1,N]$ 覆盖全部 $[1,N]$，允许零平方。令
\[
y_b=\frac\pi{4\sqrt N}|A_N\cap(b\bmod q)|,\qquad s=\sum_by_b.
\]
则对每个整数 $q\ge1$，
\[
R_q*y\ge(1-\Delta_q(N))\mathbf1,
\quad\Delta_q(N)=\left(1+\frac2\pi\right)\sqrt q\,N^{-1/4}
+\frac{\sqrt q}{2}N^{-3/4}.
\tag{9.1}
\]

*证明.* 取 $H>0$、$w(m)=(N-m+H)^{-1/2}$。在每个目标类，递增函数的右端矩形控制积分，剩余长度小于 $q$ 的尾段至多为 $qH^{-1/2}$，所以
\[
\sum_{1\le m\le N,m\equiv u(q)}w(m)
\ge\frac2q(\sqrt{N+H}-\sqrt H)-H^{-1/2}.
\]
若该类为空则 $N<q$，右侧非正，仍成立。固定 $a$、$d=N-a$，根类的递增函数比较给出
\[
\sum_{m^2\le d,m\equiv v(q)}(d+H-m^2)^{-1/2}
\le\frac1q\int_0^{\sqrt d}\frac{dt}{\sqrt{d+H-t^2}}+H^{-1/2}
\le\frac\pi{2q}+H^{-1/2}.
\]
除最后一项外，每项由右侧长度 $q$ 的积分控制。覆盖使目标重量不超过全部表示列重量，于是
\[
(R_q*y)_u\ge
\frac{(\sqrt{N+H}-\sqrt H)/\sqrt N-q/(2\sqrt{NH})}
{1+2q/(\pi\sqrt H)}.
\]
取 $H=q\sqrt N$，用 $\sqrt{1+H/N}\ge1$ 和 $(1-a)/(1+v)\ge1-a-v$，$a,v\ge0$，得到 (9.1)。$\square$

### 9.2 奇素数逐点及比例区间包络

应用逆核 (8.3)，令 $e=R_p*y-(1-\Delta)\mathbf1\ge0$。由 $\sum e=p(s-1+\Delta)$，得到
\[
\frac1p-\frac{p-1}{p}(s-1)-\Delta
\le y_b\le\frac1p+\frac{p+1}{p}(s-1)+\Delta.
\]
若 $D_2(A)\le4/\pi+\eta$，先有限修补漏点再对 $A\cap[1,N]$ 应用该式，得到
\[
\liminf_{x\to\infty}\frac{A_b(x)}{\sqrt x}
\ge\frac4{\pi p}-\frac{p-1}{p}\eta,
\quad
\limsup_{x\to\infty}\frac{A_b(x)}{\sqrt x}
\le\frac4{\pi p}+\frac{p+1}{p}\eta.
\tag{9.2}
\]
修补只改变有限个类计数，不影响极限。这是真正逐点的最终包络，不是仅对各自 limsup 的约束 (8.4)。

对固定 $0\le u<v$，差分给出
\[
\begin{aligned}
\liminf\frac{A_b(vN)-A_b(uN)}{\sqrt N}
&\ge\frac4{\pi p}(\sqrt v-\sqrt u)
-\frac\eta p\bigl((p-1)\sqrt v+(p+1)\sqrt u\bigr),\\
\limsup\frac{A_b(vN)-A_b(uN)}{\sqrt N}
&\le\frac4{\pi p}(\sqrt v-\sqrt u)
+\frac\eta p\bigl((p+1)\sqrt v+(p-1)\sqrt u\bigr).
\end{aligned}
\tag{9.3}
\]
这只涉及固定比例区间，不主张短区间间距正则。

### 9.3 与集合无关的近临界峰值控制

**定理 9.2.** 对任意 $\varepsilon>0$，存在只依赖 $\varepsilon$ 的 $\eta_\varepsilon>0$，使每个平方渐近加法补集 $A$ 满足
\[
D_2(A)\le4/\pi+\eta_\varepsilon
\ \Longrightarrow\ 
\limsup_{N\to\infty}\frac{\max_{n\le N}R_{A,2}(n)}{\sqrt N}\le\varepsilon.
\tag{9.4}
\]

*证明.* 取固定平方自由奇数 $q=\prod p$，令 $h_q=|Q_q|=\prod(p+1)/2$、$L_q=\prod(1+1/p)$。CRT 下的逆核是各 $T_p$ 的张量积，其最大值及最大绝对值均为 $L_q/q$。应用 (9.1) 与非负误差向量，
\[
y_b\le(1-\Delta)/q+L_q(s-1+\Delta),\qquad
\limsup A_b(x)/\sqrt x\le4/(\pi q)+L_q\eta.
\]
表示所用的 $a$ 必须属于 $n-Q_q$ 的类，因此
\[
\limsup_N\frac{\max_{n\le N}R_{A,2}(n)}{\sqrt N}
\le\frac4\pi\frac{h_q}q+h_qL_q\eta.
\]
固定有限类的最终包络可同时使用，有限多个小目标的峰值归一化后消失。各因子 $(p+1)/(2p)\le2/3$，所以可选 $q$ 使第一项小于 $\varepsilon/2$，再取 $\eta_\varepsilon=\varepsilon/(2h_qL_q)$。$\square$

该定理控制的是 $\sqrt N$ 尺度上的小峰值，不把表示数降到固定常数；最终生效门槛可以依赖 $A$。

## 10. 普通模覆盖路线的局限

令 $g(q)$ 为最少需要多少个 $Q_q$ 的平移才能覆盖 $\mathbb Z/q\mathbb Z$。如果未覆盖集合为 $U$，全部平移与 $U$ 的交集大小之和为 $|Q_q||U|$，故至少有一个平移覆盖 $|Q_q||U|/q$ 个元素。迭代贪心得
\[
g(q)\le\left\lceil\frac q{|Q_q|}\log q\right\rceil+1.
\tag{10.1}
\]
令 $\omega(q)=w$。单位平方映射的核在奇素数幂上最多两个元素，在二幂上最多四个，故
\[
|Q_q|\ge\frac{\varphi(q)}{2^{w+1}}.
\]
若不同素因子为 $p_1<\cdots<p_w$，则 $p_i\ge i+1$，于是 $\varphi(q)/q\ge1/(w+1)$、$q\ge(w+1)!$。阶乘的增长给出 $w=O(\log q/\log\log q)$，因此
\[
g(q)\le2^{w+1}(w+1)\log q+2=q^{o(1)},\qquad
g(q)/\sqrt q\to0.
\tag{10.2}
\]
所以普通模覆盖数不产生平方根级的密度障碍。还不能把全体 $A$ 的模投影误换成 $A\cap[1,q]$，因为某个类的代表可能只在很大的位置出现。

部分素数幂族可以严格求值。对 $k\ge2$，
\[
g(3^k)=3,\qquad g(5^k)=3.
\]
上界均取平移集 $\{0,1,2\}$。模三每个目标可减成单位平方类一，模五非零平方类 $\{1,4\}$ 加这三个平移覆盖全部类；单位平方根可由非零导数的逐级提升得到全部素数幂。下界分别投影到模九的四个平方类，以及模二十五的十一个平方类，两次平移不足以覆盖。

对 $k\ge5$，$g(2^k)=8$ 的上界取 $\{0,\ldots,7\}$，因为每个 $1\pmod8$ 的奇数可逐级提升为二幂模平方。下界使用投影到模三十二及附录 A 中的独立穷举证书 $g(32)=8$。前两个族不依赖求解器；二幂族的下界明确使用有限计算证明。它们不提供新的 $\mathcal C$ 下界。

## 11. 先前的受限平方集中构造

本节保留先前研究中的二进制构造及明确常数，以展示集中障碍在大平方项限制下仍然存在。固定
\[
K_0=\lfloor e^{128}\rfloor+1,\quad I_N=[N/K_0,N]\cap\mathbb Z,
\]
\[
R_A^*(n;N)=\#\{(a,m)\in A\times\mathbb N_0:
a+m^2=n,\ m^2\ge N/(2K_0)\}.
\]
除根项下界外不加其他限制；当 $n\le N$ 时，自动 $a\le(1-1/(2K_0))N$。

**定理 11.1.** 存在同一个 $B\subseteq\mathbb N$、$B(x)=o(\sqrt x)$，对每个平方补集 $A$，$A'=A\cup B$ 保持密度且新增一阶表示为 $o(N)$。对任意固定整数 $M\ge2$，
\[
\limsup_{N\to\infty}\frac1N
\sum_{\substack{n\in I_N\\R_{A'}^*(n;N)>M}}
\binom{R_{A'}^*(n;N)}2=\infty.
\tag{11.1}
\]
其一个明确有限块下界如下。对 $j\ge64$，令
\[
d=2^{2j},\quad N_j=d^4=2^{8j},\quad k_j=\lfloor d^2/j^{1/4}\rfloor,
\]
\[
G_j=\{N_j/4+dt:0\le t<k_j\},\quad
J_j=[N_j/2,3N_j/4]\cap\mathbb Z.
\]
则
\[
\sum_{\substack{n\in J_j\\R_{G_j}^*(n;N_j)>N_j^{1/16}}}
\binom{R_{G_j}^*(n;N_j)}2\ge N_j\sqrt j/6400.
\tag{11.2}
\]

*证明.* 省略 $N_j$ 的下标，令 $a_0=N/4$、$W=d(k_j-1)$。对 $j\ge64$，
\[
\frac{d^3}{2j^{1/4}}\le W\le\frac{d^3}{j^{1/4}}\le N/8.
\]
给定 $n\in J_j$，设 $u=n-a_0\in[N/4,N/2]$。表示恰好对应
\[
m^2\equiv u\pmod d,\qquad\sqrt{u-W}\le m\le\sqrt u.
\tag{11.3}
\]
所有平方项位于 $[N/8,N/2]$，所以满足受限定义。根区间长度
\[
\ell=\frac W{\sqrt u+\sqrt{u-W}},\qquad
\frac d{5j^{1/4}}\le\ell\le\frac{2d}{j^{1/4}}.
\tag{11.4}
\]
这些界分别来自分母的上界 $\sqrt2d^2$ 与下界 $d^2/\sqrt2$。

对 $0\le v\le j-2$ 考虑彼此不交的类
\[
u\equiv2^{2v}\pmod{2^{2v+3}}.
\]
它们有二进制赋值 $2v$，奇数部分为 $1\pmod8$。模 $2^{2j-2v}$ 该奇数部分有四个平方根；所以 (11.3) 的全部根组成四个不同等差列，公差为 $P=d/2^v$。四根事实可直接验证：对 $l\ge3$，奇根的 $(x-1)(x+1)\equiv0\pmod{2^l}$ 迫使 $x\equiv\pm1\pmod{2^{l-1}}$，给出恰四个核元素。平方像包含于 $1\pmod8$ 的单位类，二者大小均为 $2^{l-3}$，故平方像恰是这些类，每类四根。

闭区间中每个根等差列至少有 $\ell/P-1$ 个点。置 $z=2^v/j^{1/4}$；当 $z\ge10$ 时，
\[
R_{G_j}^*(n;N)\ge4(z/5-1)\ge(2/5)z\ge4,
\quad\binom{R_{G_j}^*(n;N)}2\ge\frac{4^v}{25\sqrt j}.
\]
在 $J_j$ 中，该类的整数数至少为
\[
\frac N{32\cdot4^v}-1\ge\frac N{64\cdot4^v}.
\]
所以每层贡献至少 $N/(1600\sqrt j)$。令 $H=N^{1/16}=2^{j/2}$，
\[
v_1=\left\lceil\log_2\bigl((5/2)(H+1)j^{1/4}\bigr)\right\rceil.
\]
对 $j\ge64$，$v_1\le j/2+(1/4)\log_2j+3\le3j/4-1$；最后一个差值在六十四成立并随 $j$ 增大。因此 $v_1,\ldots,j-2$ 至少有 $j/4$ 层，每层重数大于 $H$，相加得 (11.2)。

令 $B=\bigcup_{j\ge64}G_j$。每块位于 $[N_j/4,3N_j/8]$，下一块起点为 $N_{j+1}/4=64N_j$。对 $N_j/4\le x<N_{j+1}/4$，
\[
B(x)\le\sum_{i=64}^j\frac{2^{4i}}{i^{1/4}}
\le\frac{2\cdot2^{4j}}{j^{1/4}},\qquad B(x)/\sqrt x\le4/j^{1/4}\to0.
\]
后一和式由向后相邻项比至多 $1/8$ 的几何级数控制。密度、一阶质量和覆盖由第 3--4 节得到。(11.2) 随 $j$ 增长超过每个固定阈值，并且除以 $N_j$ 的下界趋于无穷，证明 (11.1)。$\square$

同一有限块还有峰值上界
\[
\max_{n\in J_j}R_{G_j}^*(n;N_j)\le2N_j^{1/8}/j^{1/4}+4.
\tag{11.5}
\]
对 $v\le j-2$，四个等差列给出上界 $4(\ell/P+1)\le8z+4$；$v=j-1$ 时至多两个公差 $2^{j+1}$ 的列；$u\equiv0\pmod d$ 时一个公差 $2^j$ 的列。利用 (11.4)，这三种情况均满足 (11.5)，其他类无根。因此集中不是由 $N^{1/4}$ 级的峰值造成。

第 5 节的新模等差构造进一步给出超过每个固定对数幂的放大，并保留大平方项限制；本节的价值是保留先前局部窗口 $J_j$ 上的完全显式常数和层结构。

## 12. 图论尾部界与中等重数障碍

### 12.1 二部图中的极高尾部

考虑平方补集的受限表示图：左侧为 $I_N$，右侧为 $Y_N=A\cap[1,(1-1/(2K_0))N]$，边表示 $n=a+m^2$ 且平方项符合限制。令 $k=|Y_N|$、$H_N=\max_{n\in I_N}R_A^*(n;N)$、$T(N)=\tau_*(N)$。两个不同左顶点有共同右邻点时，
\[
|n-n'|=|m-m'|(m+m'),
\]
所以共同邻点不超过 $T(N)$：根差是目标差的正因子，固定该因子唯一确定根和与右邻点。

若 $k=0$，尾部为零。否则令高左顶点满足 $R_A^*>2\sqrt{kT(N)}$，其点数为 $h$、总边数为 $I$。右侧高点诱导度为 $e_a$。共同邻点计数与 Cauchy--Schwarz 给出
\[
I^2/k-I\le2\sum_a\binom{e_a}{2}\le T(N)h^2,
\qquad h<I/(2\sqrt{kT(N)}).
\]
当 $I>0$ 时，这推出 $I<4k/3$，于是
\[
\sum_{R_A^*>2\sqrt{kT(N)}}\binom{R_A^*}{2}
\le(H_N/2)I\le\tfrac23H_Nk.
\tag{12.1}
\]
这重现了 [4] 所用图论尾部机制。近临界峰值定理可以使右侧小于任意指定的 $\varepsilon N$，代价是相应密度窗口缩小；但阈值仍是增长尺度，而非固定重数。

### 12.2 中等重数不能统一忽略

对第 11 节的 $A'=A\cup B$，若 $D_2(A')<\infty$，取 $D_1>D_2(A')$，最终 $H_N,k\le D_1\sqrt N$。由 (12.1) 极高尾部至多 $(2/3)D_1^2N$。从 (11.2) 扣掉这个线性上界，得到
\[
\limsup_{N\to\infty}\frac1N
\sum_{\substack{n\in I_N\\N^{1/16}<R_{A'}^*(n;N)\le2\sqrt{|Y_N|T(N)}}}
\binom{R_{A'}^*(n;N)}2=\infty.
\tag{12.2}
\]
因此，即便剔除图论可控制的极高重数尾部，增长的中等重数仍可承载任意大的线性归一化碰撞量。

### 12.3 固定有界重数检测量保持

固定整数 $M\ge2$，令 $\phi_M(t)=\binom t2$ 当 $2\le t\le M$，否则为零。若整数 $t\ge s$，则
\[
|\phi_M(t)-\phi_M(s)|\le\binom M2(t-s).
\]
当 $t=s$ 两侧为零；当 $t>s$，左侧至多 $\binom M2$，而 $t-s\ge1$。对受限或非受限表示逐点相加，再用新增一阶质量 $o(N)$，得到
\[
\left|\sum\phi_M(R_{A'}^*)-\sum\phi_M(R_A^*)\right|=o(N).
\tag{12.3}
\]
所有固定模类的归一化计数也保持，因为每类新增元素不超过 $B(x)=o(\sqrt x)$。这说明扰动破坏高尾部估计，却不构成强制有界重数碰撞下界的反例。

## 13. 独立随机模型的严格障碍

先前研究还考察了最直接的随机候选。令事件 $a\in A$ 相互独立，概率为 $p_a=\min(1,c/\sqrt a)$，其中固定 $c>0$。记 $U(N)$ 为前 $N$ 个未覆盖正整数数。

**命题 13.1.**
\[
\mathbb E U(N)\sim e^{-c\pi/2}N,\qquad
\limsup_{N\to\infty}U(N)/N\ge e^{-c\pi/2}\quad\text{几乎必然}.
\tag{13.1}
\]

*证明.* 固定 $0<\alpha<1/2$，删除目标 $m<N^{1/2}$，以及 $m-\lfloor\sqrt{m-1}\rfloor^2<N^\alpha$ 的目标。每个平方间隙至多删除 $N^\alpha$ 个，故被删目标共 $O(N^{1/2+\alpha})=o(N)$。对其余目标，所有候选 $a=m-n^2\ge N^\alpha$。根和积分比较一致地给出
\[
\sum_{n^2<m}(m-n^2)^{-1/2}=\pi/2+o(1).
\]
下侧误差为 $O(m^{-1/4})$；上侧的端点误差为 $O(N^{-\alpha/2})$。因此候选概率和趋于 $c\pi/2$，平方和由最大概率乘概率和控制为 $o(1)$。独立性与 $\log(1-u)=-u+O(u^2)$ 给出未覆盖概率 $e^{-c\pi/2}+o(1)$，平均得期望式。

随机变量 $F=\limsup U(N)/N$ 不受有限个入选事件改变影响，因为每改一个元素只影响前 $N$ 中 $O(\sqrt N)$ 个平方平移点。它是尾部随机变量；Kolmogorov 零一律使其几乎处处为同一个常数。由有界变量的反向 Fatou，$\mathbb EF\ge\limsup\mathbb E[U(N)/N]=e^{-c\pi/2}$，得第二式。$\square$

因此固定 $c/\sqrt a$ 的独立模型无法产生最终补集。该结论不排除相关随机方法或有组织的补漏；也不表示每个漏点都必须加入一个新元素。

## 14. 对 Erdős 33 的含义与仍缺的桥接

本文没有证明 $\mathcal C>4/\pi$，没有排除某补集满足 $D_2(A)=4/\pi$，更没有把“不存在取得某端点的单个集合”误当作“下确界大于端点”。

近临界统一线性盈余目标是：存在 $\eta,\delta>0$，使每个平方补集 $D_2(A)\le4/\pi+\eta$ 均满足
\[
\limsup_{N\to\infty}E_{A,2}(N)/N\ge\delta.
\tag{14.1}
\]
若成立，容量上界 (2.2) 推出
\[
\mathcal C\ge\min\{4/\pi+\eta,(4/\pi)(1+\delta)\}>4/\pi.
\tag{14.2}
\]
这个推论是条件式，(14.1) 本文未证明。

一个更具体的目标是：存在固定 $M,\kappa,\eta>0$，使同一近临界类满足
\[
\limsup_N\frac1N\sum_{n\in I_N}\phi_M(R_A^*(n;N))\ge\kappa.
\tag{14.3}
\]
对整数 $2\le t\le M$，$\binom t2\le(M/2)(t-1)$。若 $A$ 只有有限个漏点，$\sum(R_A-1)_+=E_{A,2}(N)+O(1)$，所以 (14.3) 蕴含 (14.1)，可取 $\delta=2\kappa/M$。但总二阶碰撞下界加“固定高尾部可忽略”的路径已被第 11--12 节阻断；必须从覆盖本身提取由 (12.3) 保持的有界重数贡献。

在高次幂方面，仍待确定 $\gamma_r$ 与 $\lambda_r$ 之间的精确碰撞极值，并处理纯零成本扰动的端点。平方方面，超过每个固定对数幂不是最优次幂因子的完整答案。一般 $S$ 的单点扰动不自动给出幂序列的总质量或平方模算术加强。

## 15. 文献比较与结果归属

经典加法完成常数见 Cilleruelo [2]；一般补集贪心方法见 Lorentz [6]；幂补集一阶盈余背景见 [4]。本文的分数主项、有限群贪心覆盖、CRT、Gauss 和以及 Hua 引理均有经典来源，不作为新的端点改进。

指定表示函数的研究 [7,8] 使用新构造的整数集合，并允许在 $\mathbb Z$ 上改变同一集合的多重和。尤其 [8] 的稀疏追加方法与本文相近。但本文固定加项集合、扩大任意输入补集，并同时控制原临界密度、一阶变化与二阶高尾部；这些量词和目标不同。Essentialities 研究 [9] 主要讨论删除子集后的基性质，不是本论文的追加变换。

本次研究的定向检索日期为 2026 年 10 月 1 日；查询包括幂加法补集、表示函数、稀疏扰动、essential/nonessential subsets、指定表示函数及零密度修改。在所检索文献中没有定位到等价的综合扰动定理。准确表述为：**No equivalent result was located in the literature searched.** 这不是首创性认证，也不是断言整个文献不存在相关结论。

更早研究记录讨论过公开仓库 [10] 的 $13\sqrt2/4$ 平方补集上界构造，并保留了前两百万个整数的覆盖核对。该构造在尺度 $q=3^k$ 的约 $[q^2/4,9q^2/4)$ 区间使用三个同余带，密度分别为 $3/q,2/q,1/q$；单位平方根及相邻提升提供覆盖，三个带的前缀计数最大值给出上界常数。其完整外部证明由 [10] 提供。本文不将这一外部构造归为自身成果，不把有限核对称为 Lean 编译认证，也不把截至先前检索日期的网页状态当作对当前全部文献的穷尽判断。本文的扰动定理与该外部上界无关。

## 附录 A. 有限计算记录、证据层级与复现

先前全部 $1\le q\le512$ 的模覆盖模型共有 148 个实例被求解器报告为最优；其余保留上下界。可行覆盖集均另行核对。对 $q=8,9,16,25,32$ 使用独立 bitset 穷举，其中模三十二检查了全部含零的 736,281 个七元素候选，得到 $g(32)=8$ 的有限证书。这里“求解器完成”与“独立完整穷举”是不同证据层级。

部分区间样本的保存结果如下；上下界有缺口的实例不称为精确最优值。

| $N$ | 保存下界 | 可行上界 | 上界$/\sqrt N$ | 状态 |
|---|---|---|---|---|
| $16$ | $6$ | $6$ | $1.500000$ | 求解器完成 |
| $25$ | $7$ | $7$ | $1.400000$ | 求解器完成 |
| $36$ | $9$ | $9$ | $1.500000$ | 求解器完成 |
| $49$ | $11$ | $11$ | $1.571429$ | 求解器完成 |
| $64$ | $13$ | $13$ | $1.625000$ | 求解器完成 |
| $81$ | $15$ | $15$ | $1.666667$ | 求解器完成 |
| $100$ | $17$ | $17$ | $1.700000$ | 求解器完成 |
| $121$ | $18$ | $18$ | $1.636364$ | 求解器完成 |
| $144$ | $20$ | $20$ | $1.666667$ | 求解器完成 |
| $169$ | $20$ | $22$ | $1.692308$ | 有缺口 |
| $256$ | $23$ | $29$ | $1.812500$ | 有缺口 |
| $400$ | $27$ | $38$ | $1.900000$ | 有缺口 |
| $576$ | $32$ | $45$ | $1.875000$ | 有缺口 |
| $784$ | $37$ | $53$ | $1.892857$ | 有缺口 |
| $1024$ | $43$ | $62$ | $1.937500$ | 有缺口 |

保存的 $N=144$ 最优集合为
\[
\{1,3,5,7,8,9,10,11,12,13,14,15,16,17,19,21,23,90,116,118\}.
\]
其中十七个元素位于 $[1,23]$，模三分布为 $(6,7,7)$。这只是一个有限最优解的形状，不能推断所有最优解或某无限补集具有同样结构。

有限模稳定性保存了 12,000 组目标等差列端点、12,000 组表示列端点及 162 组有限覆盖与模数组合的核对。分数原始证书另外检查前一百万个约束。原平方二进制块的 $j=2,3$ 样本分别在 $N=65,536$、$16,777,216$ 精确枚举；它们不在定理 $j\ge64$ 的范围内，只核对端点和程序，不能验证渐近定理。

本轮保存的标准库脚本又核对了 430 次一般幂根区间端点、三个平方区间尾部下界、三个小模等差块的碰撞恒等式以及五个含零平方的二元素例子。指数以有理数核对，特别为 $\gamma_3=10/9$、$\gamma_4=9/8$。

随附研究包保留论文源文、PDF、原研究报告、原始研究 ZIP、当前有限核对脚本与结果，以及先前的汇总记录。原始数值 MILP 输出保留求解状态和残余上下界。论文证明不依赖重跑优化器，也未把“论文中有证明”“程序通过检查”或“文献首创性认证”混为一谈。

## 附录 B. 英文主定理陈述

**Theorem (universal zero-cost perturbations).** For every fixed integer $r\ge2$, there exists a set $B\subseteq\mathbb N$, depending only on $r$, with $B(x)=o(x^{1-1/r})$. For every $A\subseteq\mathbb N$ and any prescribed sequences of positive integers $k_j$, positive real numbers $T_j$, and nonnegative finite real numbers $L_j$, one can choose strictly increasing integer sequences $N_j\le X_j$ tending to infinity such that
\[
R_{B,r}(N_j)\ge k_j,\qquad Q_{B,r}(X_j;T_j)\ge L_jX_j.
\]
Writing $A'=A\cup B$, one has
\[
D_r(A')=D_r(A),\quad
\mathcal R_{A',r}(X)-\mathcal R_{A,r}(X)=o(X),\quad
\frac{Q_{A',r}(X_j;T_j)}{P_{A',r}(X_j)}\to1.
\]
The density equality is understood in the extended nonnegative real numbers. If $A$ is an asymptotic additive complement of $S_r$, so is $A'$. For $r\ge3$, the construction can additionally satisfy
\[
\liminf_{j\to\infty}\frac{\log Q_{B,r}(X_j;T_j)}{\log X_j}
\ge\left(1-\frac1r\right)\left(1+\frac2r\right).
\]
For $r=2$, $B$ can be chosen so that, for every fixed $c>0$,
\[
\frac{Q_{B,2}(X_j;T_j)}{X_j(\log X_j)^c}\longrightarrow\infty.
\]
No optimality assertion is made for the higher-power exponent or the square subpower factor.

## 参考文献

[1] P. Erdős. *Problems and results in additive number theory*. Colloque sur la théorie des nombres, Bruxelles, 1955, 127--137 (1956). [原始论文](https://www.renyi.hu/~p_erdos/1956-17.pdf).

[2] J. Cilleruelo. *The additive completion of kth-powers*. Journal of Number Theory 44 (1993), 237--243. DOI: 10.1006/jnth.1993.1049. [作者论文](https://matematicas.uam.es/~franciscojavier.cilleruelo/Papers/cuad.pdf).

[3] Erdős Problems. *Problem 33*. [问题页面](https://www.erdosproblems.com/33). 研究记录的检索日期：2026-10-01。

[4] Y. Ding, B. Krause, C. Sándor, Y.-C. Sun, Z. Zhang. *Cross representations of additive complements of r-th powers*. arXiv:2512.15407v6, 2026-07-09. [固定版本全文](https://arxiv.org/html/2512.15407v6).

[5] J. Brüdern, T. D. Wooley. *Hua's lemma and simultaneous diagonal equations*. Bulletin of the London Mathematical Society 34 (2002), 279--283. DOI: 10.1112/S002460930100889X. [作者论文](https://www.math.purdue.edu/~twooley/publ/2002%20huasae.pdf).

[6] G. G. Lorentz. *On a problem of additive number theory*. Proceedings of the American Mathematical Society 5 (1954), 838--841. DOI: 10.1090/S0002-9939-1954-0063389-3.

[7] M. B. Nathanson. *Every function is the representation function of an additive basis for the integers*. Portugaliae Mathematica 62 (2005), 55--72. [预印本](https://arxiv.org/abs/math/0302091).

[8] J. Cilleruelo, M. B. Nathanson. *Dense sets of integers with prescribed representation functions*. arXiv:0708.2853 (2007). [预印本](https://arxiv.org/abs/0708.2853).

[9] P. Hegarty. *Essentialities in additive bases*. Proceedings of the American Mathematical Society 137 (2009), 1657--1661. DOI: 10.1090/S0002-9939-08-09732-3. [预印本](https://arxiv.org/abs/0802.2928).

[10] LeanMeanBean. *erdos-33*. 公开构造与形式化研究仓库；本文仅记录先前纸面审查与有限覆盖核对，未运行 Lean 编译。 [仓库](https://github.com/LeanMeanBean/erdos-33).

[11] P. Pollack. *The maximal size of the k-fold divisor function for very large k*. Journal of the Ramanujan Mathematical Society 35 (2020), 341--345. [作者论文](https://pollack.uga.edu/largedk3.pdf).
