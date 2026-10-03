# Sparse perturbations of complements of powers

日期：2026-10-01。本文把用户粘贴的文本作为任务，把 ZIP 中的报告作为待核对的研究资料。数学证明不以附件中的 PROVED 标签为依据。

**结论状态。** 主扰动定理及下面的线性归一化高重数尾部定理均为 **PROVED**。平方的最优幂指数为 1；对 r≥3，本文没有确定精确的最优碰撞指数，也没有确定平方的最优次幂因子。因而“已解决所有 r 的精确最优阶”不能作为本文结论。以下严格区分已证构造、普遍上界与尚未解决的极值问题。

## 1. Main theorem

约定 N={1,2,…}，N₀={0,1,…}，所有计数区间均取整数点。固定整数 r≥2，记
\[
p=1-1/r,\quad S_r=\{m^r:m\in\mathbb N_0\},\quad
R_{C,r}(n)=\#\{(c,m)\in C\times\mathbb N_0:c+m^r=n\}.
\]
对 X≥1 定义
\[
P_{C,r}(X)=\sum_{1\le n\le X}\binom{R_{C,r}(n)}2,
\qquad Q_{C,r}(X;T)=\sum_{\substack{1\le n\le X\\R_{C,r}(n)\ge T}}\binom{R_{C,r}(n)}2.
\]
T 可以是实数；表示数始终是非负整数。定义
\[
D_r(C)=\limsup_{x\to\infty}C(x)/x^p\in[0,+\infty].
\]
本文的 additive complement 指“覆盖全部充分大的正整数”。若要求覆盖全部正整数，可以向原补集加入有限个漏掉的整数，因为 0∈S_r。有限修改不影响本文的归一化极限。两种约定下，下述保覆盖结论均成立。

**定理 1（零成本扰动与高重数尾部，PROVED）。** 对每个固定 r≥2、每个集合 A⊆N、任意正整数序列 (k_j)、任意正实数序列 (T_j)、任意非负有限实数序列 (L_j)，存在与 A 无关的 B⊆N，以及严格递增的整数序列 N_j、X_j，满足 N_j≤X_j→∞，且
\[
B(x)=o(x^p)\quad(x\to\infty),\qquad
R_{B,r}(N_j)\ge k_j,
\tag{1.1}
\]
\[
Q_{B,r}(X_j;T_j)\ge L_jX_j.
\tag{1.2}
\]
同一个 B 对每个 A 都满足
\[
D_r(A\cup B)=D_r(A),\quad
\sum_{n\le X}\big(R_{A\cup B,r}(n)-R_{A,r}(n)\big)=o(X)
\quad(X\to\infty),
\tag{1.3}
\]
以及
\[
\frac{Q_{A\cup B,r}(X_j;T_j)}{P_{A\cup B,r}(X_j)}\longrightarrow1
\quad(j\to\infty).
\tag{1.4}
\]
所有分母在这些尺度上为正。若 A 是 S_r 的 additive complement，A∪B 仍是 additive complement。这里不假设 D_r(A) 有限；(1.4) 也不需要该假设。

当 r≥3 时，还可以对同一构造保证，令
\[
\gamma_r=(1-1/r)(1+2/r)=1+1/r-2/r^2,
\]
有
\[
\liminf_{j\to\infty}\frac{\log Q_{B,r}(X_j;T_j)}{\log X_j}\ge\gamma_r.
\tag{1.5}
\]
因此对每个固定 α<γ_r，从某个 j 开始 Q_{B,r}(X_j;T_j)≥X_j^α。此处没有声称 α=γ_r 的带固定正系数下界。

实际上 B 可以只依赖 r：先固定 B，然后对每个预指定的三元序列 (k_j,T_j,L_j) 选择目标位置子序列。证明见第 2 节末。

当 r=2 时，也可以选择 B 和这些目标，使对每个固定 c>0，Q_{B,2}(X_j;T_j)/(X_j(log X_j)^c)→∞。这一平方特有加强的证明在第 3 节。

序列无需趋于无穷；要求 k_j、T_j、L_j→∞ 的候选定理是本定理的特例。尤其 Candidate A、B、C 全部成立，而且 C 可加强为 Q≥L_jX_j。

## 2. Formal proof

### 引理 2.1：归一化密度稳定性

设 g:[1,∞)→(0,∞)，A,B⊆N，且 B(x)/g(x)→0。则
\[
\limsup A(x)/g(x)=\limsup (A\cup B)(x)/g(x)
\]
在扩展实数意义下成立。

**证明。** 逐点有
\[
0\le (A\cup B)(x)/g(x)-A(x)/g(x)\le B(x)/g(x).
\]
左侧首先给出“≥”。若左端原集合的 limsup 为 +∞，这个不等式已经给出相等。若其为有限数 d，对任意 ε>0，存在 x₀，使所有 x≥x₀ 均有 A(x)/g(x)≤d+ε 且 B(x)/g(x)≤ε。于是新集合的 limsup≤d+2ε。令 ε↓0 得到“≤”。证毕。

### 引理 2.2：保覆盖与一阶计数

对任意 A⊆C⊆N，有 R_{A,r}(n)≤R_{C,r}(n)。因此 A+S_r 覆盖的每个整数也由 C+S_r 覆盖。若 C=A∪B，则对每个整数 X≥1，
\[
0\le\sum_{n\le X}(R_{C,r}(n)-R_{A,r}(n))
\le B(X)(\lfloor X^{1/r}\rfloor+1).
\tag{2.1}
\]
**证明。** 原表示仍属于新集合。新增的表示必须使用 c∈C\A⊆B；每个 c≤X 至多配上 floor(X^{1/r})+1 个根 m。计数这些有序对得到 (2.1)。若 B(X)=o(X^p)，右侧除以 X 趋于 0，因为 p+1/r=1。证毕。

### 引理 2.3：抽象分块计数控制

设有限非空集合 G_j⊆[u_j,v_j]∩N，u_j→∞，v_j<u_{j+1}。记 K_j=|G_j|、S_j=Σ_{i≤j}K_i。设 g(x)>0，并对所有 x≥u_j 有 g(x)≥j²S_j。则 G=∪G_j 满足 G(x)/g(x)→0。

**证明。** 对每个 x≥u_1，唯一选择 j 使 u_j≤x<u_{j+1}。后面的块无元素≤x，故 G(x)≤S_j，进而 G(x)/g(x)≤j⁻²。因 u_j→∞，当 x→∞ 时该 j→∞。这处理全部实数 x，包括一个新块尚未全部出现的区间。证毕。

### 引理 2.4：单点窄块的显式递归

固定 r≥2，任意正整数序列 (k_j)。设 S_j=Σ_{i≤j}k_i，N₀=0，定义
\[
N_j=\left\lceil\max\{4N_{j-1}+2,\ 2j^2k_j^r,\ 2(j^2S_j)^{1/p}\}\right\rceil,
\quad G_j=\{N_j-m^r:1\le m\le k_j\}.
\tag{2.2}
\]
则 G=∪G_j 满足 G(x)=o(x^p)，且 R_{G,r}(N_j)≥k_j。

**证明。** 最大值的三项均为有限实数，因此递归对每个 j 有定义。m↦m^r 严格递增，所以每块有 k_j 个不同元素。令 u_j=N_j-k_j^r，则
\[
u_j\ge N_j/2\ge2N_{j-1}+1>N_{j-1},\qquad
G_j\subseteq[u_j,N_j-1].
\]
于是块元素为正，不同块分离，u_j→∞。若 u_j≤x<u_{j+1}，则
\[
G(x)\le S_j,\qquad
\frac{G(x)}{x^p}\le\frac{S_j}{(N_j/2)^p}\le j^{-2}.
\tag{2.3}
\]
每个 m 给出 N_j=(N_j-m^r)+m^r，所以至少有 k_j 个表示。同时 k_j^r/N_j≤1/(2j²)→0，给出所需窄窗口。r=2 时 (2.2) 正是以平方根尺度计数的窄块证明；唯一依赖幂函数的步骤是严格递增性和最大的 s 值 k_j^r。证毕。

引理 2.4 已单独证明用户给出的论文级 Candidate B。下面的构造加强为许多目标点上的总尾部质量。

### 引理 2.5：平方区间块的尾部下界

令 a≥1、K≥2 为整数，G=[a+1,a+K]∩N，T>0，U=max(2,ceil T)。若 K≥128U²，并且 X≥a+K²/(64U²)，则
\[
Q_{G,2}(X;T)\ge\frac{K^2}{256}\log\frac{K}{64U^2}.
\tag{2.4}
\]

**证明。** 设 H=floor(K²/(64U²))；K≥128U² 给出 H≥K。对每个整数 K≤t≤H，目标 n=a+t 的根恰好满足
\[
t-K\le m^2\le t-1.
\]
实根区间的长度为
\[
\ell=\sqrt{t-1}-\sqrt{t-K}
=\frac{K-1}{\sqrt{t-1}+\sqrt{t-K}}
\ge\frac{K}{4\sqrt t}.
\]
任意长度为 ℓ 的闭区间至少包含 ℓ−1 个整数。由 t≤K²/(64U²)，有 K/(4√t)≥2U≥4，故
\[
R_{G,2}(a+t)\ge K/(4\sqrt t)-1\ge K/(8\sqrt t)\ge U.
\]
对整数 R≥2，binom(R,2)≥R²/4。因此该目标贡献至少 K²/(256t)。所有这些目标≤X。最后
\[
\sum_{t=K}^H\frac1t\ge\int_K^{H+1}\frac{du}{u}
=\log\frac{H+1}{K}>\log\frac{K}{64U^2}.
\]
相加得到 (2.4)。证毕。

### 引理 2.6：一般幂的多目标区间块

令 r≥2，a,H≥1 为整数，G=[a+1,a+2H^r]∩N。对每个整数
\[
n\in[a+H^r+1,a+2H^r]
\]
和每个 m=0,…,H，b=n−m^r 均在 G 中。因此如果 T≤H+1、X≥a+2H^r，则
\[
Q_{G,r}(X;T)\ge H^r\binom{H+1}{2}\ge\tfrac12H^{r+2}.
\tag{2.5}
\]
**证明。** n−m^r≥a+1，n−m^r≤a+2H^r；不同根给出不同表示。目标区间有 H^r 个整数。逐点相加即得结论。证毕。

### 引理 2.7：很大的总尾部迫使尾部比例趋于 1

设 X 是正整数，R(1),…,R(X) 是任意非负整数，T>0，U=max(2,ceil T)。记
\[
E=\sum R(n),\quad P=\sum\binom{R(n)}2,
\quad H=\sum_{R(n)\ge T}\binom{R(n)}2.
\]
若 H≥X，则 P>0，且
\[
1-H/P\le U\sqrt{X/H}.
\tag{2.6}
\]

**证明。** 低于 T 的点均有 binom(R,2)≤UR/2，故 P−H≤UE/2。Cauchy–Schwarz 给出
\[
P=\tfrac12(\sum R(n)^2-E)\ge E^2/(2X)-E/2.
\]
若 E≤2√(HX)，则 (P−H)/P≤(UE/2)/H≤U√(X/H)。若 E>2√(HX)≥2X，则 P≥E²/(4X)，故 (P−H)/P≤2UX/E<U√(X/H)。这两种情况穷尽 E 的可能值。证毕。

### 定理 1 的构造：r=2

设 U_j=max(2,k_j,ceil T_j)，F_j=max(1,L_j,j⁴U_j²)。令 S₀=0。依次定义
\[
K_j=\left\lceil\max\{2,S_{j-1},128U_j^2,\ 64U_j^2\exp(4096j^2F_j)\}\right\rceil,
\quad S_j=S_{j-1}+K_j,
\]
\[
a_j=j^2S_j^2,\quad X_j=4a_j,\quad
B_j=[a_j+1,a_j+K_j]\cap\mathbb N,\quad
N_j=a_j+K_j.
\tag{2.7}
\]
这些量逐项有限，递归无限进行。K_j≥S_{j-1} 给出 S_j≤2K_j。又
\[
a_{j+1}-a_j\ge((j+1)^2-j^2)S_j^2=(2j+1)S_j^2>K_j,
\]
所以块分离，N_j、X_j 严格递增且趋于∞。若 a_j+1≤x<a_{j+1}+1，则
\[
\frac{B(x)}{\sqrt x}\le\frac{S_j}{\sqrt{a_j}}=1/j\longrightarrow0.
\tag{2.8}
\]
在 n=N_j，根 m=0,…,floor√(K_j−1) 均有效；K_j≥128U_j² 保证其个数≥k_j。

引理 2.5 的目标≤a_j+K_j²/(64U_j²)≤a_j+K_j²≤2a_j≤X_j。递归还给出 log(K_j/(64U_j²))≥4096j²F_j，所以
\[
Q_{B,2}(X_j;T_j)\ge Q_{B_j,2}(X_j;T_j)
\ge16j^2F_jK_j^2\ge F_jX_j,
\tag{2.9}
\]
最后一步使用 X_j=4j²S_j²≤16j²K_j²。

### 定理 1 的构造：r≥3

记 p=1−1/r，d=1+2/r，γ=pd>1，c_r=2^{−(r+3+d)}；U_j、F_j 同上。设 X₀=2、S₀=0。对每个 j，取满足下列全部条件的最小整数 e_j≥1，置 X=2^{e_j}：
\[
X\ge4X_{j-1},\quad X\ge j^j,\quad
S_{j-1}\le X^p/j^2,\quad X^p/j^2\le X/2,
\tag{2.10}
\]
\[
Z:=\left(X^p/(2j^2)\right)^{1/r}\ge2U_j,
\qquad c_rj^{-2d}X^{\gamma-1}\ge F_j.
\tag{2.11}
\]
定义 X_j=X、H_j=floor Z、K_j=2H_j^r、S_j=S_{j-1}+K_j，以及
\[
a_j=X_j/2,\quad B_j=[a_j+1,a_j+K_j]\cap\mathbb N,
\quad N_j=a_j+H_j^r+1.
\tag{2.12}
\]
**递归可行性。** 前面步骤产生的 S_{j-1}、X_{j-1} 是有限数。对固定 j，X→∞ 时 X^p→∞、X^{p-1}→0、Z→∞、X^{γ−1}→∞，因为 p>0、p<1、γ>1。因此所有条件最终同时成立；最小 e_j 存在。

**位置、分离与计数。** K_j≤X_j^p/j²≤X_j/2，故块全部位于 [X_j/2+1,X_j]。下一个块的起点≥2X_j+1，保证分离、N_j 递增及趋于∞。若 a_j+1≤x<a_{j+1}+1，则
\[
B(x)\le S_j\le2X_j^p/j^2,\qquad
\frac{B(x)}{x^p}\le2^{p+1}/j^2\longrightarrow0.
\tag{2.13}
\]
由 Z≥2U_j，有 H_j≥Z/2≥U_j。引理 2.6 给出 N_j 的重数≥H_j+1≥k_j，并在 H_j^r 个目标点上给出
\[
Q_{B,r}(X_j;T_j)\ge\tfrac12H_j^{r+2}
\ge c_rj^{-2d}X_j^\gamma\ge F_jX_j.
\tag{2.14}
\]
X_j≥j^j 意味着 log j/log X_j→0。对 (2.14) 取对数并除以 log X_j，得到 (1.5)。

**完成定理证明。** 两种构造都满足 B(x)=o(x^p)、R_B(N_j)≥k_j 和 Q_B(X_j;T_j)≥F_jX_j。表示数的单调性给出相同的 A∪B 下界。引理 2.7 与 F_j≥j⁴U_j² 给出
\[
1-\frac{Q_{A\cup B,r}(X_j;T_j)}{P_{A\cup B,r}(X_j)}\le j^{-2}.
\]
引理 2.1 取 g=x^p 给出密度相等；引理 2.2 给出保覆盖与新增一阶表示 o(X)。所有结论均已证明。

**统一选择 B 的加强。** 先在上述构造中固定 k_ℓ=T_ℓ=L_ℓ=ℓ，得到只依赖 r 的 B、原目标 N_ℓ 与 X_ℓ。对任意新的预指定三元序列，递归令
\[
\ell_j=\max\{\ell_{j-1}+1,j,k_j,\lceil T_j\rceil,\lceil L_j\rceil\},\quad \ell_0=0,
\]
并取新目标 N_j=N_{ℓ_j}、X_j=X_{ℓ_j}。因为 k_j,T_j,L_j≤ℓ_j，峰值与尾部下界转移；阈值降低给出 Q(X_{ℓ_j};T_j)≥Q(X_{ℓ_j};ℓ_j)，故比例仍趋于 1。γ_r 的对数下界也沿子序列保持。这证明 B 无需依赖预指定序列。

## 3. Collision-tail corollary

**推论 3.1（PROVED）。** 每个固定 r≥2 的任意补集 A，都允许一个零临界密度扰动，使任意预指定的 T_j→∞、L_j→∞ 满足
\[
Q_{A\cup B,r}(X_j;T_j)/X_j\ge L_j,
\quad Q_{A\cup B,r}(X_j;T_j)/P_{A\cup B,r}(X_j)\to1.
\]
固定阈值 T 时，Q(X;T) 随 X 不减；由沿 X_j 的无界下界，可得 Q(X;T)→∞。同时 limsup Q(X;T)/X=∞。这里后一结论是 limsup，未声称在块间巨大空隙内比例也趋于∞。

**推论 3.2（有界重数检测量保持，PROVED）。** 固定整数 M≥2，令
\[
\phi_M(t)=\begin{cases}\binom t2,&2\le t\le M,\\0,&\text{otherwise},\end{cases}
\quad P^{\le M}_{C,r}(X)=\sum_{n\le X}\phi_M(R_{C,r}(n)).
\]
则任何 B(x)=o(x^p) 都满足
\[
|P^{\le M}_{A\cup B,r}(X)-P^{\le M}_{A,r}(X)|=o(X).
\]
**证明。** 若整数 t≥s，函数值差的绝对值≤binom(M,2)(t−s)：t=s 时为 0；t>s 时差≤binom(M,2)，而 t−s≥1。对每个目标应用该不等式，相加并使用 (2.1)。因此超大的二阶高尾部与新增 o(X) 个一阶表示兼容；这些扰动不自动反驳由覆盖强制的有界重数下界。

### 平方特有的进一步加强：超过每个固定对数幂

**定理 3.3（PROVED）。** 存在 B(x)=o(√x)，使对任意预指定 T_j→∞，可以选择 X_j→∞ 满足，对每个固定 c>0，
\[
Q_{B,2}(X_j;T_j)/(X_j(\log X_j)^c)\to\infty.
\tag{3.1}
\]
因此区间块的对数增强不是全局最优。

**有限构造与证明。** 令 p_i 为依次递增的奇素数，h≥16，q=∏_{i≤h}p_i，K=floor(q/h²)，a=qK，X=3qK。令
\[
G=\{a+qt:0\le t<K\},\quad M=\lfloor\sqrt{qK}/4\rfloor,
\quad I=\{M,M+1,\ldots,2M-1\}.
\]
要求 q/h²≥2、√(qK)≥8，并要求 M≥2V，其中 V 是模 q 的平方剩余类数量。中国剩余定理给出
\[
V=\prod_{i\le h}(p_i+1)/2\le q(2/3)^h.
\tag{3.2}
\]
每个奇素数的非零平方类数量为 (p_i−1)/2，这是因为非零根恰成 ± 对；再加零平方类即得 (p_i+1)/2。

将 I 的根按平方剩余类计数为 z_u。Σz_u=M，Cauchy–Schwarz 给出同余平方的不同根对数量
\[
\sum_u\binom{z_u}{2}\ge\tfrac12(M^2/V-M)\ge M^2/(4V).
\]
每一对 m_1>m_2 满足 Δ=(m_1²−m_2²)/q 是正整数，且 Δ≤4M²/q≤K/4。于是 G 中至少 K−Δ≥3K/4 对元素满足 b_1+m_1²=b_2+m_2²；全部输出≤a+q(K−1)+4M²≤(9/4)qK<X。不同的根对与元素对产生不同的无序表示对，所以
\[
P_{G,2}(X)\ge3KM^2/(16V).
\]
M≥√(qK)/8，因此
\[
P_{G,2}(X)/X\ge K/(1024V)
\ge(3/2)^h/(2048h^2).
\tag{3.3}
\]
对 U=max(2,ceil T)，低重数碰撞≤XU²/2，故
\[
Q_{G,2}(X;T)/X\ge(3/2)^h/(2048h^2)-U^2/2.
\tag{3.4}
\]
所要求的 M≥2V 最终成立：K≥q/(2h²) 给出 M≥q/(8√2h)，而 V≤q(2/3)^h。

**无限拼接。** 对第 j 步取满足以下条件的最小整数 h_j>h_{j-1}，h_j≥max(16,j)：上述有限构造条件全部成立；a_j>X_{j-1}；之前的元素总数≤K_j；以及 (3.4) 的右侧≥j(\log X_j)^j+j⁴U_j²。所有条件可实现。为验证最后一点，Bertrand 定理反复给出 p_i≤3·2^i，从而 log q=O(h²)、log X=O(h²)；指数 (3/2)^h 超过 h 的每个固定幂。这里 j 固定以后才选择 h_j。前两项的可行性由 q/h²→∞ 和 a=qK→∞ 给出。

若 a_j≤x<a_{j+1}，则 B(x)≤2K_j，而
\[
B(x)/\sqrt x\le2K_j/\sqrt{q_jK_j}\le2/h_j\to0.
\]
任意固定 c，当 j>c 且 log X_j≥1 时，(3.4) 给出 Q/(X_j(log X_j)^c)≥j(log X_j)^{j−c}→∞。这证明 (3.1)。新增一阶表示仍为 o(X)，密度仍保持。

上面的递归暂时使用给定 T_j。为得到定理所述的统一 B，先令 T_ℓ=ℓ，构造一次 B。对任意后来指定的 T_j，递归选择 ℓ_j≥max(ℓ_{j-1}+1,j,ceil T_j)，并取 X_j=X_{ℓ_j}。阈值单调性与 ℓ_j→∞ 保证同一个 B 仍满足每个固定 c 的 (3.1)。

为同时满足定理 1 的全部要求，再令 ℓ_j≥max(k_j,ceil L_j)。每个原块的 Q_{G_ℓ,2}(X_ℓ;ℓ)>0，故至少有一个目标的 R_{G_ℓ,2}≥ℓ；取这样的最小目标为 N_ℓ。它位于 [a_ℓ,X_ℓ]，而 a_{ℓ+1}>X_ℓ，所以这些 N_ℓ 严格递增。递归给出的 Q/X≥ℓ⁴U_ℓ²，使引理 2.7 仍给出对任意 A 的尾部比例趋于 1。该统一平方 B 因而兼顾预指定峰值、线性放大、全部固定对数幂的加强和保密度结论。

该构造的根都≥M，其平方≥M²≥qK/64=X/192。所有输出≥a=X/3。因此在附件的平方限制 m²≥X/(2K₀)、n≥X/K₀ 中，只要 K₀≥96，它也适用。这说明附件的“大平方项”机制也允许平方特有的更强版本；本文没有把一般 r 的区间块误称为同一个受限表示定理。

## 4. Exponent analysis

### 4.1 窄块、单点与多目标是不同问题

窄块规定 k^r=o(N)，所以单点贡献 k²=o(N^{2/r})。r=2 时额外的 k=o(N^p) 是同一尺度；r>2 时 N^{1/r} 比 N^p 小，根数量限制更强。这个比较仅限制窄单点块，不能推出总碰撞质量的全局上界。

不要求窗口相对宽度趋于 0 时，r>2 可以在单点达到常数倍 N^{1/r} 个新表示且仍零成本。具体地选 N_j=(2h_j)^r，G_j={N_j−m^r:0≤m<h_j}。块位于 [(1−2^{-r})N_j,N_j]。递归取最小 h_j≥max(k_j,j)，使 N_j/2>N_{j-1}、之前块的总大小≤N_j^p/j² 且 h_j/N_j^p≤1/j²。最后一项可行，因为 h/(2h)^{r−1}→0 对 r>2 成立。任意 x 在两个块起点之间的归一化计数≤2^{p+1}/j²。此处 h_j^r/N_j=2^{-r}，并不趋于 0。

对任意集合 C，逐点根上界为
\[
R_{C,r}(N)\le\lfloor(N-1)^{1/r}\rfloor+1.
\]
纯扰动还满足 R_{B,r}(N)≤B(N)。所以 r=2 的零成本峰值必须 o(√N)，而 r>2 的 N^{1/r} 峰值可以达到。这是严格的单点相变。

### 4.2 普遍的初等碰撞上界

**引理 4.1（PROVED）。** 对 C⊆N、X≥1，有
\[
P_{C,r}(X)\le\binom{C(X)}2\,\max_{1\le h\le X}\tau(h),
\tag{4.1}
\]
\[
P_{C,r}(X)\le\tfrac12C(X)(\lfloor X^{1/r}\rfloor+1)^2.
\tag{4.2}
\]
**证明。** 固定 b_1<b_2，碰撞要求 m_1>m_2、m_1^r−m_2^r=b_2−b_1=h。令 v=m_1−m_2，则
\[
h=v(m_1^{r-1}+m_1^{r-2}m_2+\cdots+m_2^{r-1}).
\]
因此 v 是 h 的正因子。固定 v 时，(m+v)^r−m^r 对非负整数 m 严格递增：其二项式展开含正系数的 m 项。因此每个 v 至多有一个根对。对元素对求和得到 (4.1)。每个表示数≤floor(X^{1/r})+1，且总表示数≤C(X)(floor(X^{1/r})+1)；使用 binom(R,2)≤R(floor(X^{1/r})+1)/2 得到 (4.2)。证毕。

这里 τ(h)=h^{o(1)} 可以不用外部定理证明。给定 ε>0，对素数 ℓ≥2^{1/ε} 有 a+1≤2^a≤ℓ^{εa}。对有限多个更小的素数，C_ℓ=sup_{a≥0}(a+1)ℓ^{−εa}<∞。将 h 的素因数分解逐项相乘，即得 τ(h)≤C_εh^ε。

若 C(X)=O(X^p)，(4.1)–(4.2) 给出
\[
P_{C,r}(X)=O_\varepsilon(X^{\delta_r+\varepsilon}),
\quad\delta_r=\min(2-2/r,1+1/r).
\tag{4.3}
\]
这适用于纯扰动 B，以及 D_r(A)<∞ 时的 A∪B。它是本文逐行证明的初等上界，不称为文献中的最佳上界。

| r | 临界尺度 | 窄单点碰撞 | 多目标已证指数 γ_r | 初等上界指数 δ_r |
|---|---|---|---|---|
| 2 | X^{1/2} | o(X) | 1，且 Q/X 可任意放大 | 1，允许次幂因子 |
| 3 | X^{2/3} | o(X^{2/3}) | 10/9 | 4/3 |
| r≥4 | X^{1−1/r} | o(X^{2/r}) | 1+1/r−2/r² | 1+1/r |

在 r=3 的递归中，块长 K≈X^{2/3}/j²，根尺度 H≈X^{2/9}/j^{2/3}，多目标尾部≥c j^{−10/3}X^{10/9}。X 可以任意大地选择，所有位置、成本与阈值条件同时成立。

**补充上界（调用经典 Hua 引理）。** 主扰动定理不使用这个外部输入。Hua 引理的所需版本为：固定 r≥3、t=2^{r−1}，对每个 ε>0，
\[
\int_0^1\left|\sum_{m=0}^H e(\alpha m^r)\right|^{2t}\,d\alpha
\ll_{r,\varepsilon}H^{2t-r+\varepsilon},\quad H\ge1,
\]
其中 e(z)=exp(2πiz)。[Brüdern–Wooley 原论文第一页式 (1)](https://www.math.purdue.edu/~twooley/publ/2002%20huasae.pdf) 的单方程情形陈述此经典引理；原文使用 |m|≤H，正交性把矩写成整数解计数，限制到非负根只会减少计数。

给出从这一标准输入推出碰撞上界的完整步骤。令 K=C(X)、H=floor X^{1/r}；K=0 时结论为零，否则定义
\[
F(\alpha)=\sum_{c\in C,c\le X}e(c\alpha),\qquad
G(\alpha)=\sum_{m=0}^He(m^r\alpha).
\]
正交性使 ∫|F|²|G|² 等于这些有限加项的全部有序碰撞四元组数量，所以至少为 2P_{C,r}(X)。Hölder 指数 t/(t−1)、t 给出
\[
2P_{C,r}(X)\le
\left(\int_0^1|F|^{2t/(t-1)}\right)^{(t-1)/t}
\left(\int_0^1|G|^{2t}\right)^{1/t}.
\]
|F|≤K、∫|F|²=K，故第一因子≤K^{1+1/t}；Hua 输入控制第二因子。重命名任意小 ε 后，得到
\[
P_{C,r}(X)\ll_{r,\varepsilon}K^{1+1/t}H^{2-r/t+\varepsilon}.
\tag{4.4}
\]
因此 C(X)=O(X^p) 时，有
\[
P_{C,r}(X)\ll_{r,\varepsilon}X^{\lambda_r+\varepsilon},
\qquad\lambda_r=1+\frac1r-\frac1{r2^{r-1}}.
\tag{4.5}
\]
特别地 λ₃=5/4、λ₄=39/32。它改进了上表的初等上界，但仍没有与构造 γ_r 匹配，本文也不称它为最优或 best-known。

### 4.3 五个命题的准确分类

| 用户命题 | 已证范围与必要限定 |
|---|---|
| 1：最大重数趋于∞ | 所有固定 r≥2。最大值随 X 不减，沿 N_j 无界，因此全 X 的最大值趋于∞。 |
| 2：固定阈值尾部无界 | 所有固定 r≥2；实际有 limsup Q(X;T)/X=∞。 |
| 3：达到 X^α | 纯 B 或任意输入 A 的统一保证：r=2 可达到 α=1；r≥3 同一个构造达到每个 α<γ_r。精确最优 α 对 r≥3 未确定。有限 D 的上界排除 α>λ_r；初等方法已有较弱的 α>δ_r 排除。 |
| 4：尾部占固定正比例 | 所有 r≥2；任意 A；任意 T_j；沿 X_j 比例实际上趋于 1。未声称全尺度极限。 |
| 5：破坏每个 o(X^β) 估计 | “每个 β”是 FALSE AS STATED，必须规定类。对零成本扰动或有限 D 类，r=2 可以破坏 β≤1；β>1 不能。r≥3 对每个输入的扰动保证可破坏 β<γ_r；有限 D 类的 uniform 小 o 估计甚至在 β=γ_r 也失败，见下文；β>λ_r 不能由此类产生；其余范围未确定。 |

这里的“uniform estimate”暂指对类内每个固定集合都适用的共同阶断言，开始生效的门槛可以依赖集合。如果要求真正的 sup_A 统一性，则有限 D 条件本身不能控制任意长的有限初段：向一个补集加入 [1,X] 保持 D，却使所有 n≤X 的表示数达到根数量上界。因此对任意非空、允许有限修改的固定密度类，sup_A P_A(X) 已经是 X^{1+2/r} 阶。这和每个固定有限 D 集合的 (4.3)、(4.5) 不矛盾，后两式的最终生效门槛依赖该集合。

最后一行的“不能”指有限 D 类的每个集合都受 (4.3) 或 (4.5) 控制，并非只说本构造失败。若忽略密度限制而问整个补集类，A=N 已经有
\[
P_{\mathbb N,r}(X)\sim\frac{1}{2(1+2/r)}X^{1+2/r}.
\]
证明是将 R(n)=floor((n−1)^{1/r})+1 代入求和，用积分夹逼求和 n^{2/r}，其 O(n^{1/r}+1) 误差的总和是 o(X^{1+2/r})。固定阈值只删除有限多个目标。因此整个无密度限制的类中最大可能幂指数是 1+2/r；这不是扰动制造能力的 sharpness。

有限 D 的补集类确实非空。一个显式例子：对每个 j≥1，令 b_j=2^{j-1}，取 A 为整数区间 [b_j,b_j+ceil(r·2^{(j+1)p})] 的并。若 2^j≤n<2^{j+1}，设 t=(n−b_j)^{1/r}、m=floor t，则
\[
0\le n-b_j-m^r=(t-m)\sum_{i=0}^{r-1}t^{r-1-i}m^i<rt^{r-1}<r2^{(j+1)p}.
\]
所以 n−m^r 属于该区间。加入有限个小整数即覆盖所有正整数。对 x≥1，只有 b_j≤x 的块贡献；若 J 是其中最大索引，块长总和≤C_r2^{Jp}+O(J)=O(x^p)，因为 2^{J-1}≤x。因此 A(x)=O(x^p)。

这个例子的区间也给出有限 D 类在端点 β=γ_r 的 uniform 反例。令 X=2^j、a=b_j=X/2，K=ceil(r·2^{(j+1)p})，H=floor((K/2)^{1/r})。充分大 j 时 a+2H^r≤X；A 包含 [a+1,a+2H^r]。引理 2.6 给出对任意固定 T，Q_{A,r}(X;T)≥c_r'X^{γ_r}，其中 c_r'>0。故“每个有限 D 补集均满足 Q=o(X^{γ_r})”为假。这个存在性反例与“对每个既定 A 仅用零成本扰动达到端点”是不同量词；后者仍未在 r≥3 证明。

## 5. Sharpness

### 5.1 密度保持的成本条件

o(x^p) 是对所有输入 A 保持 D_r 的自然充分条件；O(x^p) 不够。若 C_λ={ceil((n/λ)^{1/p}):n≥1}，去掉有限个重复后有 C_λ(x)∼λx^p，因为相邻的未取整项之差最终大于 1。取 A=∅ 得 D_r(A)=0、D_r(A∪C_λ)=λ。甚至在补集类中，取上一节有限 D 的 A，再取 λ>D_r(A)，则 D_r(A∪C_λ)≥λ>D_r(A)。

这不表示每个保持密度的 B 都必须是 o：例如 B⊆A 时无论其计数如何，A∪B=A。最优性必须保留“对所有输入统一充分”这一量词。

### 5.2 任意预指定的小预算

对于单点重数，远强于 o(x^p) 的条件也可实现。若给定 L(x)>0 且 h(x)=x^p/L(x)→∞，则第 6 节的通用定理取 g=h 给出 B(x)=o(h(x))，从而最终 B(x)=O(x^p/L(x))，同时保持任意预指定重数 k_j。

条件 h(x)→∞ 是无限 B 满足 B(x)=O(h(x)) 的必要条件：若有无限多个 x→∞ 使 h(x)≤C，则该子序列上 B(x) 有界，和 B 无限矛盾。因此“任意 L→∞”如果不要求 x^p/L→∞，其表述过强；L=x^p 时已失败。

不能把这个任意预算结论直接移给超线性碰撞质量。令 τ_*(x)=max_{1≤n≤floor x}τ(n)，在 x≥3 取
\[
L(x)=\sqrt{\tau_*(x)}\log x.
\]
由 τ_*=x^{o(1)}，此 L=x^{o(1)}、L→∞，且 √x/L→∞。但若平方纯扰动满足 B(x)=O(√x/L(x))，(4.1) 给出
\[
P_{B,2}(X)=O(X/(\log X)^2)=o(X).
\]
所以连次幂增长的某些 L 也阻止平方纯扰动制造线性归一化无界尾部。这里没有声称原 A 的既有碰撞也消失。

### 5.3 k_j 的增长与 N_j 的最小尺度

k_j 关于索引 j 的增长速度可任意预指定；定理自由选择位置 N_j。不能同时无条件预指定任意小的 N_j。若纯 B 在 N 有 k 个表示，则
\[
k\le\lfloor(N-1)^{1/r}\rfloor+1,\quad k\le B(N).
\]
因此沿 k→∞ 的位置必须 N≥(k−1)^r+1、k=o(N^p)。r=2 给出 N/k²→∞。r>2 则可以有 N≍k^r：第 4.1 节实现的是实际新增重数 k=h_j 与 N_j=(2h_j)^r。这不表示任意给定的缓慢序列 k_j 都能在互不相交的块构造中逐项满足 N_j≍k_j^r，因为那里的递归可能选 h_j≫k_j。

对互不相交、下端点≥cN_j 的给定块，若前 j 个块全部计入 N_j，则 B(N_j)≥Σ_{i≤j}k_i，故必要条件 Σ_{i≤j}k_i=o(N_j^p)。在本文有序分离的块构造中，后面的块也都大于 N_j，才可把这个不等式写成等式。递归 (2.2) 是明确的充分条件，而不是最小位置的精确公式。不同块允许共享元素时，累积 Σk_i 不再是普遍必要条件；本文没有混用这两种情形。

### 5.4 元素数 k 不能单独控制碰撞数

即使 r=2、|G|=2，也没有只依赖 |G| 的碰撞上界。取 G={1,1+d}，d 为奇正整数。每个分解 d=uv、u<v 给出
\[
m_1=(u+v)/2,\quad m_2=(v-u)/2,
\quad1+m_1^2=1+d+m_2^2.
\]
若 d 非平方，因子对数量为 τ(d)/2；若 d 为平方，还包含 u=v 的 m_2=0 配对，故允许零平方时总数量为 (τ(d)+1)/2。选择 X 大于全部输出即可计入所有碰撞。取 d 为越来越多奇素数的乘积，τ(d)→∞，而元素数恒为 2。

所以“|G|=k 则总碰撞≤O(k²)”是 FALSE AS STATED；甚至“是否超过 k^{2+δ}”在不限制最大元素/截止 X 时不是一个有意义的固定 k 极值问题。有效上界需要包含差值大小或 X，如 (4.1)。

### 5.5 真正未解决的 sharpness

平方：最优幂指数 1 已匹配；定理 3.3 排除把区间块的 log 因子称为全局最优。本文未求出最优次幂因子。

r≥3：本文的 γ_r 是可实现下界，不是已证最大值。(4.3) 是初等上界，调用 Hua 引理的 (4.5) 已进一步改进它；两者都不称为 best-known。没有完成构造下界与全体集合上界的匹配。精确最大指数、纯零成本扰动的临界端点及某些 uniform 小 o 估计的失败范围仍未确定。这是剩余数学问题，而非把候选 A–C 标为有条件的理由：A–C 与定理 1 已无条件证明。

所有 r 的极限都是“先固定 r，再令 x 或 j→∞”。p、c_r、递归阈值及平方/高次幂分支均依赖 r。本文没有给出 r→∞ 的统一速率。

## 6. General sparse-sequence extension

**定理 6.1（一般固定加项集合，PROVED）。** 设 S⊆N₀ 是无限集合，按严格递增顺序写成 s_1<s_2<…；设 g:[1,∞)→(0,∞)，g(x)→∞。对任意正整数序列 (k_j)，存在 B⊆N 与严格递增 N_j→∞，使
\[
B(x)=o(g(x)),\qquad R_{B,S}(N_j)\ge k_j.
\]
对每个 A⊆N，同时保持 limsup A(x)/g(x)，并保持 A 对固定 S 的全部或最终覆盖。

**完整递归与证明。** 记 K_j=Σ_{i≤j}k_i，H_j=s_{k_j}。取 q_j 为使所有实数 x≥q_j 都满足 g(x)≥j²K_j 的最小正整数。g→∞ 保证 q_j 存在。设 N₀=0，定义
\[
u_j=\max\{N_{j-1}+1,\ jH_j+1,\ q_j\},\quad
N_j=u_j+H_j,\quad G_j=\{N_j-s_i:1\le i\le k_j\}.
\]
每个量有限；G_j 的 k_j 个元素互异，且位于 [u_j,N_j]。因 u_j>N_{j-1}，块分离。若 u_j≤x<u_{j+1}，则 B(x)≤K_j 且 g(x)≥j²K_j，故比值≤j⁻²→0。每个 s_i 给出 N_j 的一个表示。还可得到 H_j/N_j≤1/j，但这一窄度并非定理必要条件。密度稳定性应用引理 2.1；保覆盖是逐表示的包含关系。证毕。

因此不需要 S(x)∼x^θ，更不需要差分因子结构。若 S(x)≍x^θ、0<θ<1，取 g=x^{1−θ} 即得题设的自然尺度版本。其自然性来自任意补集 A 的 A(x)S(x)≥floor x−O(1)，从而 A(x)≳x^{1−θ}。这只说明必要计数尺度，不保证某个具体 S 有相同尺度的补集。

如果只知道 s_n→∞，还需 s_n 是互异项或改用集合的严格递增枚举；重复项不能当成不同的 (a,s) 表示。θ=1 时尺度为常数，B(x)=o(1) 强制 B=∅，所以不能得到任意新重数。高重数的通用定理需要 g→∞。

一般 S 的“任意高单点重数”已经证明；本文不把任意 S 的总高尾部质量等同于幂函数区间块、也不把平方的模算术加强推广给任意 S。

## 7. Counterexample audit

| 攻击点 | 证明中实际使用的检查 |
|---|---|
| 块重叠 | (2.2) 的下一最小元素>N_{j−1}；平方 (2.7) 有 a_{j+1}−a_j>K_j；高次幂 (2.10) 保证下一起点>2X_j。 |
| 正性 | 窄块元素≥N_j/2≥1；区间块从 a_j+1 开始；通用块从 u_j≥1 开始。 |
| 重复 | m↦m^r 单射、s_i 严格递增；区间是集合；跨块分离。与 A 重叠不减 R_B 下界。 |
| limsup 与 +∞ | 引理 2.1 单独处理有限 d 与 +∞。 |
| 任意实数 x | 用实际最小块元素之间的区间控制计数，未只看目标 N_j 或 X_j。 |
| 预指定 k_j | 递归仅使用已知有限 k_j，并给出每步存在性；无需对 k_j 加速率限制。 |
| 非整数阈值 | U_j≥ceil T_j；实际表示数为整数。 |
| 零平方 | 表示函数从 m=0 开始。所有方程、上界与反例均按此约定；不可沿用正平方的配对数。 |
| 覆盖保持 | 引理 2.2。零密度 B 不必单独覆盖任何长区间。 |
| 任意大 L_j | 位置允许自由选取；未声称在预指定的小 X_j 上达到任意 L_j。 |
| 比例结论 | 引理 2.7 无需有限 D；只沿所构造的 X_j。 |
| 证明与数值 | 有限枚举仅检查端点、碰撞恒等式与有限下界；不代替任一渐近证明。 |

附件中平方 AP 的高重数尾部论证与本证明相容。本文的主区间构造针对用户定义的无根下限 Q；定理 3.3 则另外验证了大平方项限制。没有机械替换附件中的二进制平方根层为 r 次根层。

## 8. Literature comparison

先建立上述证明，再进行定向检索；检索日期为 2026-10-01。查询覆盖 additive complements of r-th powers、representation functions of additive complements、sparse perturbations/modifications of additive bases、essential/nonessential subsets、prescribed representation functions、zero-density modifications，以及幂集合的 mixed additive energy。这里的负面检索结论只针对检索范围。

1. Javier Cilleruelo, *The additive completion of k-th powers*, Journal of Number Theory 44 (1993), 237–243, DOI 10.1006/jnth.1993.1049。研究幂补集的临界覆盖密度下界；不等同于本文对任意原补集的零成本追加和高尾部变换。[出版方原文页面](https://www.sciencedirect.com/science/article/pii/S0022314X83710498)

2. Yuchen Ding, Ben Krause, Csaba Sándor, Yu-Chen Sun, Zihan Zhang, *Cross representations of additive complements of r-th powers*, arXiv:2512.15407v6，2026-07-09。Theorem 1 对 S(x)∼c_rx^{1/r} 给出一阶表示盈余下界；Theorem 2 利用平方算术得到更强平方盈余。它们是由覆盖推出的强制结论，本文是保持一阶 o(X) 变化而放大二阶尾部的变换。在所读正文中未找到等价扰动定理。[完整 v6 正文](https://arxiv.org/html/2512.15407v6)

3. Melvyn B. Nathanson, *Every function is the representation function of an additive basis for the integers*, Portugaliae Mathematica 62 (2005), 55–72。允许在 Z 上构造指定 hA 表示函数的稀疏基；双方加项一起变化，允许负数。本文固定 S，并扩大给定 A，保持一个预定临界归一化密度；不能把两个结论互相直接套用。[作者预印本](https://arxiv.org/abs/math/0302091)

4. Javier Cilleruelo and Melvyn B. Nathanson, *Dense sets of integers with prescribed representation functions*, arXiv:0708.2853（2007）。其构造使用稀疏追加来实现指定表示函数，是方法上很近的先例；对象是 Z 中同一集合的 h 重和，不是固定 S_r 的补集扰动，也没有本文的零临界成本高尾部质量结论。[原论文](https://arxiv.org/abs/0708.2853)

5. Peter Hegarty, *Essentialities in additive bases*, Proceedings of the American Mathematical Society 137 (2009), 1657–1661，DOI 10.1090/S0002-9939-08-09732-3。研究删除子集后的基性质与 essentialities；操作与本文的追加不同，不能据此认定本文已知或首创。[作者预印本](https://arxiv.org/abs/0802.2928)

6. Paul Pollack, *The maximal size of the k-fold divisor function for very large k*, Journal of the Ramanujan Mathematical Society 35(4) (2020)。引言回顾 Wigert 的除数函数最大阶，可用于更精细的次幂上界；本文核心证明只用已在第 4 节证明的 τ(n)≪_εn^ε。[作者论文 PDF](https://pollack.uga.edu/largedk3.pdf)

7. Jörg Brüdern and Trevor D. Wooley, *Hua's lemma and simultaneous diagonal equations*, Bulletin of the London Mathematical Society 34 (2002), 279–283，DOI 10.1112/S002460930100889X。第 4 节的补充上界使用其第一页式 (1) 所陈述的经典 Hua 引理，并完整写出从矩估计到混合碰撞上界的 Hölder 推导。[作者论文 PDF](https://www.math.purdue.edu/~twooley/publ/2002%20huasae.pdf)

**No equivalent result was located in the literature searched.**

这不是“首次证明”的认证。尤其一般平移块原理十分基本，而稀疏追加方法已有上述先例；即使没检到逐字等价定理，也不能把它们的思想声称为全新。本文没有找到解决 r≥3 精确最优碰撞指数的等价结果；这仅表示本次检索与证明没有完成该问题，不是对整个文献作不存在性断言。

## 9. Publication-ready theorem statement

**Theorem (zero-cost perturbations of complements of powers).**
Let r≥2 be a fixed integer, put p=1−1/r, and let S_r={m^r:m∈N₀}. For C⊆N define
\[
R_{C,r}(n)=\#\{(c,m)\in C\times\mathbb N_0:c+m^r=n\},\quad
D_r(C)=\limsup_{x\to\infty}\frac{C(x)}{x^p},
\]
\[
P_{C,r}(X)=\sum_{1\le n\le X}\binom{R_{C,r}(n)}2,
\quad Q_{C,r}(X;T)=\sum_{\substack{1\le n\le X\\R_{C,r}(n)\ge T}}\binom{R_{C,r}(n)}2.
\]
Given any sequences of positive integers k_j, positive real numbers T_j, and nonnegative finite real numbers L_j, there exist a set B⊆N and strictly increasing integer sequences N_j≤X_j tending to infinity such that
\[
B(x)=o(x^p),\qquad R_{B,r}(N_j)\ge k_j,
\qquad Q_{B,r}(X_j;T_j)\ge L_jX_j.
\]
The set B can be chosen independently of A. For every A⊆N, writing A'=A∪B, one has
\[
D_r(A')=D_r(A),\qquad
\sum_{n\le X}\big(R_{A',r}(n)-R_{A,r}(n)\big)=o(X),
\qquad \frac{Q_{A',r}(X_j;T_j)}{P_{A',r}(X_j)}\longrightarrow1.
\]
The equality of normalized upper densities is understood in [0,+∞]. If A is an asymptotic additive complement of S_r, then so is A'. The same assertion holds for complements covering every positive integer.

In fact, B may be chosen to depend only on r: after B has been fixed, suitable target subsequences can be selected for every prescribed triple (k_j,T_j,L_j).

For r≥3, the construction may additionally be chosen so that
\[
\liminf_{j\to\infty}\frac{\log Q_{B,r}(X_j;T_j)}{\log X_j}
\ge\left(1-\frac1r\right)\left(1+\frac2r\right).
\]
No assertion of optimality for this exponent is made.

For r=2, B and the target subsequences may instead be chosen so that, for every fixed c>0,
\[
\frac{Q_{B,2}(X_j;T_j)}{X_j(\log X_j)^c}\longrightarrow\infty,
\]
while retaining all the preceding conclusions. The optimal square power exponent is 1; no optimality claim is made for its subpower amplification.

**General perturbation principle.** Let S⊆N₀ be infinite and let g:[1,∞)→(0,∞) satisfy g(x)→∞. For every prescribed sequence of positive integers k_j, there are B⊆N and N_j→∞ such that B(x)=o(g(x)) and R_{B,S}(N_j)≥k_j for every j. For every A⊆N, adjoining B preserves limsup A(x)/g(x) and preserves the property of being an asymptotic additive complement of S.
