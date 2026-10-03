# Erdős Problem 33：本轮研究报告

研究日期：2026-10-01。本文取自然数为正整数；允许平方项为 0。若采用包含 0 的自然数约定，加入 0 即可，密度常数不变。

**结论：没有解决 Problem 33，也没有证明不受限制的全局端点改进。** 本轮得到一组完整可验证的结构结果：保留平方根重数的模 LP 可以严格 lift 到无限基；缺少奇素数剩余类会产生明确的密度惩罚；临界密度要求在每个固定奇模数上等分布。另外，给出处理 limsup 的准确有限优化归约、分数覆盖的显式证书，以及普通模覆盖路线的障碍。

“本轮证明”表示本文提供证明，不等于已经确认文献首创性。针对剩余类结构定理的定向检索未找到相同表述；有限群贪心覆盖和分数覆盖的主项属于经典方法的推论，不作为新常数改进宣传。

## 1. Problem status

### 已核对的范围

\[
\frac4\pi\le C\le\frac{13\sqrt2}{4},
\qquad 1.2732395\ldots\le C\le4.5961941\ldots.
\]

下界是经典结果。右端来自 2026-09-07 论坛上的公开构造；它不是本轮发现，也不是本文声称的已发表定理。已逐步检查其纸面覆盖论证和分段计数，并另行验证了前 2,000,000 个正整数。数值检查只辅助审查，不能代替纸面证明。

- [Erdős, *Problems and results in additive number theory* (1956), pp.127–137，尤其 p.134](https://www.renyi.hu/~p_erdos/1956-17.pdf)：原始问题和有限上密度的分块构造。
- [Erdős Problems #33](https://www.erdosproblems.com/33)：仍标记 OPEN。网页正文列出的 van Doorn 上界为 \(2\phi^{5/2}\)，论坛出现了较新的上界。
- [Cilleruelo, *The additive completion of kth-powers* (1993)](https://matematicas.uam.es/~franciscojavier.cilleruelo/Papers/cuad.pdf)：已读作者提供的全文，证明有限覆盖的 \(4/\pi\) 下界，因而也得到无限基的 liminf 下界。证明强调序列增长规律，未使用平方数特有的算术结构。
- [Habsieger, *On the additive completion of polynomial sets* (1995)](https://www.sciencedirect.com/science/article/pii/S0022314X85710396)：已核对出版摘要，给出同一常数的多项式推广。Balasubramanian–Ramana (2001), *Additive complements of the squares*, C.R. Math. Acad. Sci. Soc. R. Can. 23, 6–11，也独立得到该下界；本轮未取得其全文，归属由后续原始研究论文的文献回顾交叉核对。
- [van Doorn 的构造](https://github.com/Woett/Mathematical-shorts/blob/main/The%20smallest%20set%20such%20that%20every%20positive%20integer%20is%20the%20sum%20of%20a%20square%20and%20an%20element%20from%20this%20set.pdf)：已读全文，优化 Erdős 的区间块构造得到 \(2\phi^{5/2}\approx6.66\)。
- [2026-09 的 \(13\sqrt2/4\) 构造和形式化仓库](https://github.com/LeanMeanBean/erdos-33)：已读三页纸面证明。以 \(q=3^k\) 为尺度，在约 \([q^2/4,9q^2/4)\) 上使用密度分别为 \(3/q,2/q,1/q\) 的三个同余带。利用模 \(3^k\) 的单位平方根及其相邻 lift 覆盖整数；三个带的计数函数最大值给出右端常数。本轮没有运行 Lean 编译器。
- [Chen–Fang (2017)](https://www.sciencedirect.com/science/article/pii/S0022314X17302020)：核对摘要及后续引用，排除 \(a_n=\lfloor\pi^2n^2/16\rfloor\) 这种具体候选，并得到重复表示盈余的 \(N^{1/4}\log N\) 下界。
- [Ding (2020)](https://numdam.org/articles/10.5802/crmath.107/)；[Ding–Sun–Wang–Xia (2026)](https://www.sciencedirect.com/science/article/abs/pii/S0012365X25003711)：分别研究 Green 问题的次主项及盈余；后者证明充分大 \(N\) 时盈余至少 \(0.193\sqrt N\)。这些结果没有提高 \(C\) 的主项下界。
- [Ding–Krause–Sándor–Sun–Zhang, arXiv:2512.15407v6 (2026-07-09)](https://arxiv.org/html/2512.15407v6)：已读最新版全文。最新平方数结论是盈余 \(\gg_A N^{3/4}/\sqrt{T(N)}=N^{3/4-o(1)}\)，其中 \(T(N)=\max_{h\le N}d(h)\)。最新版仍将“平均恰好覆盖”和 Green 问题列为问题，并证明二者等价。搜索引擎仍显示的 v1 “线性盈余、排除临界密度”不能作为现状引用。

### 相关工作与瓶颈

[Lorentz (1954)](https://doi.org/10.1090/S0002-9939-1954-0063389-3) 的一般补集定理给出 \(B(N)\ll\sum_{k\le N}\log A(k)/A(k)\)，用于平方数得到 \(O(\sqrt N\log N)\)。其原文的贪心论证已通过论文扫描文本阅读。去掉此对数因子需要利用额外结构。

[Ruzsa (2001), *Additive completion of lacunary sequences*](https://doi.org/10.1007/s004930100025) 的幂二补集说明某些稀疏集合可以具有渐近最优补集，但不自动适用于平方数；关于平方数“平均恰好覆盖”的问题仍相关。[Ruzsa (2017), *Exact additive complements*](https://academic.oup.com/qjmath/article-abstract/68/1/227/2290848) 的乘积意义 exactness 与本问题的平均表示 exactness 应区分。本轮核对了这些论文的摘要和被引用的精确问题，未取得 2001 论文全文。

[Erdős–Rényi 随机伪幂模型及其后续工作](https://arxiv.org/abs/1407.5291) 是概率背景；[Deshouillers–Hennecart–Landreau (1998)](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/85/1/110132/sums-of-powers-an-arithmetic-refinement-to-the-probabilistic-model-of-erdos-and-renyi) 强调保留算术信息的重要性。不能把随机伪平方的加法性质当作真实平方的覆盖定理。

普通模版本与 Cayley 图的支配数有关：素数 \(p\equiv1\pmod4\) 对应 Paley 图的闭邻域覆盖；\(p\equiv3\pmod4\) 对应定向版本。[有限素数平方剩余的随机覆盖已有 \(O(\log p)\) 结果](https://csikvarip.web.elte.hu/csikvari1001.pdf)。因此普通模覆盖不是新的平方根级障碍。

目前能排除 \(C<4/\pi\)，能排除上述某些具体候选；没有依据排除 \(C=4/\pi\)，也没有依据认定它可达到。即使排除每个单独的基达到一个常数，也不自动排除 infimum 等于该常数。

## 2. Reformulations

1. **整数 set cover。** \(M_{m,a}=1\) 当且仅当 \(m-a\) 是非负平方。有限问题为 \(\min\sum x_a\)，约束 \(Mx\ge\mathbf1\)，\(x_a\in\{0,1\}\)。相同矩阵定义二部图支配问题。
2. **分数覆盖与加权对偶。** 放松为 \(x_a\ge0\)；对偶为 \(y_m\ge0\)，\(M^Ty\le\mathbf1\)。本轮给出主项准确的显式证书，见第 4 节。
3. **平方根重数的模卷积。** 定义 \(R_q(s)=\#\{u\bmod q:u^2=s\}\)。保留 \(R_q\) 而非仅其支撑 \(Q_q\)，可把模 LP lift 为无限密度约束。
4. **同时控制所有前缀的有限整数优化。** 普通 \(f(N)\) 不保留前缀预算。下面的双极限恰好等于 \(C\)，消除了随 \(N\) 更换最优集合的问题。

定义
\[
H_K(N)=\min_{B\subseteq[1,N],\ [1,N]\subseteq B+S}
\max\left(0,\max_{1\le m\le N}\frac{|B\cap[1,m]|-K}{\sqrt m}\right).
\]
则 **PROVED**：
\[
\boxed{C=\lim_{K\to\infty}\lim_{N\to\infty}H_K(N).}\tag{2.1}
\]

证明：固定 \(K\)，截断任何更长区间的覆盖集合仍覆盖较短区间，所以 \(H_K(N)\) 单调不减。记其极限为 \(h_K\)。已有有限上密度的基保证 \(h_K<\infty\)：其全部前缀比值的上确界有限。每个长度 \(N\) 都有覆盖且所有前缀满足 \(|B\cap[1,m]|\le K+h_K\sqrt m\)。把这些二进制前缀组成有限分支树；限制一个覆盖前缀仍是覆盖前缀。树每层非空，König 引理给出无限路径，得到同一个无限基 \(A\)，且所有前缀预算成立。因此 \(C\le h_K\)。

反之，给定有限 \(D(A)\) 和 \(c>D(A)\)，由 limsup 定义，对充分大 \(m\) 有 \(A(m)\le c\sqrt m\)。用一个有限整数 \(K\) 吸收小 \(m\) 的偏差，则对所有 \(m\) 有 \(A(m)\le K+c\sqrt m\)，所以 \(h_K\le c\)。先令 \(c\downarrow D(A)\)，再对 \(A\) 取 infimum，得到反向不等式。\(h_K\) 单调不增，故双极限存在。

**极限顺序不能交换。** 固定 \(N\) 后取 \(K\ge N\)，就有 \(H_K(N)=0\)；反向双极限为 0，而 \(C\ge4/\pi\)。

## 3. Main new result

以下是本轮最强的结构引理，标记 **PROVED**。不声称已认证首创性；没有声称改进无限制的 \(C\) 的端点。

设
\[
A_b(x)=\#\{a\in A:a\le x,\ a\equiv b\pmod p\},\qquad
D_b=\limsup_{x\to\infty}\frac{A_b(x)}{\sqrt x}.
\]
对每个奇素数 \(p\)、每个剩余类 \(b\)，任何平方加法基满足
\[
\boxed{D(A)+\frac{p}{p-1}D_b\ \ge\ \frac{4p}{\pi(p-1)}.}\tag{3.1}
\]

因此，若某个剩余类只有 \(o(\sqrt x)\) 个元素，则
\[
D(A)\ge\frac{4p}{\pi(p-1)}.
\]
例如模 3 缺少一个类给出 \(6/\pi\)，模 5 给出 \(5/\pi\)。假如 \(D(A)\le4/\pi+\varepsilon\)，则每个模 \(p\) 类必须满足
\[
D_b\ge\frac4{\pi p}-\frac{p-1}{p}\varepsilon.
\]
这一个不等式涉及各自的 limsup，不能改写成逐点下界。

更一般地，定义有限 LP
\[
\Lambda(q,B)=\min\left\{\sum_{b\in B}z_b:
z_b\ge0,\quad\sum_{b\in B}R_q(r-b)z_b\ge1\ (r\bmod q)\right\}.
\]
若 \(A\) 在 \(B\) 之外的元素总数为 \(o(\sqrt x)\)，则
\[
\boxed{D(A)\ge\frac4\pi\Lambda(q,B).}\tag{3.2}
\]
该 LP 有限值的充要条件是 \(B+Q_q=\mathbb Z/q\mathbb Z\)。

对奇素数，单一缺类的 LP 可以精确求值：
\[
\boxed{\Lambda(p,\mathbb F_p\setminus\{b\})=\frac p{p-1}.}\tag{3.3}
\]
这个等号是有限 LP 的等号，**不意味着存在无限基达到 (3.2) 的下界**。

另有 **PROVED，条件式结构结论**：如果某个基真的满足 \(D(A)=4/\pi\)，则对每个固定奇数 \(q\) 和每个 \(b\bmod q\)，
\[
\boxed{A_b(x)\sim\frac4{\pi q}\sqrt x.}\tag{3.4}
\]
此结论将临界候选缩小为在所有固定奇模数上等分布的基；不预设这种基存在。

## 4. Proof

### 4.1 从无限覆盖到模 LP

设 \(D=D(A)<\infty\)，否则各下界自动成立。令 \(\beta=\sqrt\pi/2\)，对 \(t>0\) 定义
\[
F_b(t)=\sum_{a\in A,\ a\equiv b\bmod q}e^{-ta},\quad
z_b(t)=\beta\sqrt t\,F_b(t),\quad s(t)=\sum_bz_b(t).
\]
Stieltjes 分部积分给出
\[
\sum_{a\in A}e^{-ta}=t\int_0^\infty A(x)e^{-tx}\,dx.
\]
任取 \(\epsilon>0\)，充分大 \(x\) 时 \(A(x)\le(D+\epsilon)\sqrt x\)。有限初段贡献乘 \(\sqrt t\) 后趋于 0，因此
\[
\limsup_{t\downarrow0}s(t)
\le\beta D\Gamma(3/2)=\frac\pi4D.\tag{4.1}
\]
同理 \(\limsup z_b(t)\le\pi D_b/4\)。注意这里只使用 limsup。

平方根所在的各个模 \(q\) 等差数列可与积分比较，得到
\[
\Theta_u(t):=\sum_{n\ge0,\ n^2\equiv u\bmod q}e^{-tn^2}
=\frac{\beta R_q(u)}{q\sqrt t}+O_q(1).\tag{4.2}
\]
误差说明：对每个 \(v\bmod q\)，函数 \(e^{-tx^2}\) 单调不增，\(\sum_{j\ge0}e^{-t(v+jq)^2}=q^{-1}\int_0^\infty e^{-tx^2}dx+O(1)\)，然后对所有满足 \(v^2=u\) 的类相加。\(q\) 在极限中固定。

因为覆盖每个整数，所以对每个 \(r\bmod q\)，
\[
\sum_bF_b(t)\Theta_{r-b}(t)
=\sum_{m\equiv r\bmod q}r_A(m)e^{-tm}
\ge\sum_{m\ge1,\ m\equiv r\bmod q}e^{-tm}
=\frac1{qt}+O_q(1).
\]
乘以 \(qt\)，利用 \(F_b=O(t^{-1/2})\)，得到
\[
\sum_bR_q(r-b)z_b(t)\ge1-o(1).\tag{4.3}
\]
若只要求充分大整数被覆盖，有限例外仅给出 \(O(t)\)，结论相同。加入平方 0 的贡献也不影响极限。

若 \(A\) 在 \(B\) 之外只有 \(o(\sqrt x)\) 个元素，相同分部积分说明这些类的 \(z_b(t)=o(1)\)。删掉这些分量后，(4.3) 仍为 \(1-o(1)\)。用 \(1-o(1)\) 缩放，就得到 \(\Lambda(q,B)\) 的精确可行向量。因此
\[
s(t)\ge(1-o(1))\Lambda(q,B).
\]
与 (4.1) 合并证明 (3.2)。

### 4.2 奇素数卷积的显式逆

令 \(\chi\) 为模 \(p\) 的二次特征，约定 \(\chi(0)=0\)。则
\[
R_p(u)=1+\chi(u).
\]
循环卷积有
\[
(\chi*\chi)(u)=\chi(-1)(p\,1_{u=0}-1).\tag{4.4}
\]
\(u=0\) 时直接求和；\(u\ne0\) 时代换 \(x=uv\)，归约到 \(\sum_v\chi(v(1-v))=-\chi(-1)\)。后一个式子可直接数方程 \(y^2=v^2-v\)：变成 \((2v-1-2y)(2v-1+2y)=1\)，由非零第一因子任意选择，共 \(p-1\) 组解。因此 \(\sum_v\chi(v^2-v)=-1\)。这证明 (4.4)。

令
\[
T_p(u)=\frac1{p^2}+\frac{\chi(-1)\chi(u)}p.
\]
由 \(\sum\chi=0\) 和 (4.4) 得 \(R_p*T_p=\delta_0\)。因此卷积矩阵的逆为
\[
(R^{-1})_{b,r}=\frac1{p^2}+\frac{\chi(-1)\chi(b-r)}p,
\qquad \min_{b,r}(R^{-1})_{b,r}=-\frac{p-1}{p^2}.\tag{4.5}
\]

先考虑精确可行向量 \(z\ge0\)，令 \(Rz=\mathbf1+e\)，\(e\ge0\)，\(s=\sum z_b\)。因为每列和为 \(p\)，有 \(\sum e_r=p(s-1)\)。由 (4.5)，
\[
z_b\ge\frac1p-\frac{p-1}{p^2}\sum e_r
=1-\frac{p-1}{p}s.
\]
故
\[
z_b+\frac{p-1}{p}s\ge1.\tag{4.6}
\]
对 (4.3) 的近似可行向量，令 \(\delta(t)\downarrow0\) 使 \(Rz(t)\ge(1-\delta(t))\mathbf1\)，再除以 \(1-\delta(t)\)，可得到 (4.6) 右侧为 \(1-o(1)\) 的版本。这处理了误差和带负号的逆矩阵，不能直接忽略它们。

结合 (4.1) 及其单类版本，
\[
1\le\frac\pi4\left(D_b+\frac{p-1}{p}D\right),
\]
即 (3.1)。

### 4.3 有限 LP 的精确最优值

若 \(z_b=0\)，(4.6) 给出 \(s\ge p/(p-1)\)。为了证明能达到，选择 \(r_0\) 使 \(\chi(-1)\chi(b-r_0)=-1\)，定义
\[
z_j=\frac1p+\frac p{p-1}(R^{-1})_{j,r_0}.
\]
该向量的分量只有 \(0,1/(p-1),2/(p-1)\) 三种，故非负，且 \(z_b=0\)。另外
\[
Rz=\mathbf1+\frac p{p-1}\mathbf e_{r_0}\ge\mathbf1,
\qquad\sum_jz_j=1+\frac1{p-1}=\frac p{p-1}.
\]
这给出原始可行证书与匹配下界，证明 (3.3)。

### 4.4 CRT 可以放大哪些约束

当 \((q_1,q_2)=1\)，CRT 下根数核为张量积 \(R_{q_1q_2}=R_{q_1}\otimes R_{q_2}\)。对矩形支撑 \(B_1\times B_2\)，
\[
\Lambda(q_1q_2,B_1\times B_2)=\Lambda(q_1,B_1)\Lambda(q_2,B_2).
\]
上界由两个最优原始向量的张量积得到；下界由对偶 \(y\ge0,R^Ty\le\mathbf1\) 的最优向量张量积得到。有限 LP 强对偶适用。

所以，若对有限个不同奇素数 \(p\)，基在每个指定剩余类上均只有 \(o(\sqrt x)\) 个元素，则
\[
D(A)\ge\frac4\pi\prod_p\frac p{p-1}.
\]
每次只对有限个固定模数取极限，没有把不断增长的模数放进未经控制的误差项。

### 4.5 临界密度的奇模数刚性

假设 \(D=4/\pi\)。由 (4.1) 及将 (4.3) 对所有类求和，有 \(s(t)\to1\)。每个 \((Rz)_r\ge1-o(1)\)，且其总和趋于 \(q\)，于是 \(Rz(t)\to\mathbf1\)。

奇数 \(q\) 时，卷积矩阵可逆。其特征值为完全平方 Gauss 和
\[
G(h;q)=\sum_{u\bmod q}e^{2\pi ihu^2/q}.
\]
因为 2 可逆，代换 \(v=x-y,w=x+y\) 可得
\[
|G(h;q)|^2=\sum_{v,w\bmod q}e^{2\pi ihvw/q}=q\gcd(h,q)>0.
\]
所以 \(z_b(t)\to1/q\)，即
\[
F_b(t)\sim\frac2{q\sqrt\pi}\,t^{-1/2}.\tag{4.7}
\]

下面给出必要的 Tauberian 步骤，避免把平滑极限直接当作计数极限。定义测度 \(\mu_X=X^{-1/2}\sum_{a\in A_b}\delta_{a/X}\)。局部质量由 \(A(x)=O(\sqrt x)\) 一致控制，任一 \(X_j\to\infty\) 有局部弱收敛子列。对任何 \(u>0\)，(4.7) 给出
\[
\int e^{-uy}\,d\mu_X(y)\longrightarrow\frac2{q\sqrt\pi}\,u^{-1/2}.
\]
尾部由 \(\mu_X([0,y])\ll\sqrt y+X^{-1/2}\) 及分部积分一致控制，故可在子列弱极限中保留该 Laplace 变换。Laplace 变换唯一性说明极限测度必为 \(\frac2{\pi q}y^{-1/2}\,dy\)。每个子列具有同一极限，且此测度在 1 处无原子，因此
\[
\frac{A_b(X)}{\sqrt X}=\mu_X([0,1])\longrightarrow\frac4{\pi q}.
\]
这证明 (3.4)。

### 4.6 分数覆盖已经准确达到经典主项

记有限分数 LP 最优值为 \(f_{\rm frac}(N)\)。本轮显式证书证明
\[
f_{\rm frac}(N)=\frac4\pi\sqrt N+O(N^{1/4}).\tag{4.8}
\]
其主项符合经典 \(4/\pi\) 下界，不是端点改进。

**对偶证书。** 任取 \(H>0\)，令 \(w_m=(N-m+H)^{-1/2}\)。对 \(d=N-a\)，函数 \((d+H-x^2)^{-1/2}\) 递增，因而
\[
\sum_{n^2\le d}w_{a+n^2}
\le\int_0^{\sqrt d}\frac{dx}{\sqrt{d+H-x^2}}+H^{-1/2}
\le\frac\pi2+H^{-1/2}.
\]
另一方面，代换 \(j=N-m\)，递减函数的和大于相应积分，所以
\[
\sum_{m=1}^Nw_m\ge2(\sqrt{N+H}-\sqrt H).
\]
于是
\[
f_{\rm frac}(N)\ge\frac{2(\sqrt{N+H}-\sqrt H)}{\pi/2+H^{-1/2}}.
\]
取 \(H=\sqrt N\)，得到 \(\frac4\pi\sqrt N-O(N^{1/4})\)。

**原始证书。** 对所有正整数 \(a\)，设
\[
x_a=\min\left(1,\frac2{\pi\sqrt a}+\frac{\sqrt2}{a^{3/4}}\right).
\]
给定 \(m\)，令 \(L=\lfloor\sqrt{m-1}\rfloor=\lceil\sqrt m\rceil-1\)，故 \(L\ge\sqrt m-1\)。递增函数的和大于积分，得到
\[
\sum_{n=0}^L(m-n^2)^{-1/2}\ge\arcsin(L/\sqrt m)
\ge\frac\pi2-\frac\pi{\sqrt2}m^{-1/4}.
\]
最后一个不等式来自 \(1-\cos\theta=2\sin^2(\theta/2)\ge2\theta^2/\pi^2\)，\(0\le\theta\le\pi/2\)。此外
\[
\sum_{n=0}^L(m-n^2)^{-3/4}\ge(L+1)m^{-3/4}\ge m^{-1/4}.
\]
未截断的权重之和至少
\[
\frac2\pi\left(\frac\pi2-\frac\pi{\sqrt2}m^{-1/4}\right)+\sqrt2m^{-1/4}=1.
\]
若某个权重超过 1，将它截成 1 已经单独覆盖此约束；若没有超过 1 的项，约束不变。因此 \(\sum_{n^2<m}x_{m-n^2}\ge1\)。且
\[
\sum_{a\le N}x_a\le\frac4\pi\sqrt N+4\sqrt2N^{1/4}+O(1).
\]
这证明 (4.8)，并给出了同一个无限分数覆盖，而不是不同的有限解。

### 4.7 普通模覆盖数没有平方根尺度障碍

令 \(h=|Q_q|\)。未覆盖集合为 \(U\) 时，各个平移与 \(U\) 的交集大小之和为 \(h|U|\)。故有平移覆盖至少 \(h|U|/q\) 个点。贪心 \(\lceil(q/h)\log q\rceil+1\) 步后覆盖全部群，得到
\[
g(q)\le\left\lceil\frac q{|Q_q|}\log q\right\rceil+1.\tag{4.9}
\]
令 \(\omega(q)\) 为不同素因子数。单位群平方映射的核大小不超过 \(2^{\omega(q)+1}\)：奇素数幂最多两个单位平方根，2 的幂最多四个。因此
\[
|Q_q|\ge\frac{\varphi(q)}{2^{\omega(q)+1}}.
\]
若 \(p_1<\cdots<p_w\) 为不同素因子，\(p_i\ge i+1\)，所以
\[
\frac{\varphi(q)}q\ge\prod_{i=1}^w\frac i{i+1}=\frac1{w+1},
\qquad q\ge(w+1)!.
\]
后者推出 \(w=O(\log q/\log\log q)\)。代回 (4.9)，有
\[
g(q)\le2^{w+1}(w+1)\log q+2=q^{o(1)},
\qquad\boxed{g(q)/\sqrt q\to0.}
\]
这是标准有限覆盖方法在本问题上的推论。故用户提出的沿增长模数取 \(\limsup g(q_j)/\sqrt{q_j}\) 只能给出 0。固定小模数的 \(g(q)/\sqrt q\) 也不能直接作为 \(C\) 的下界：\(A\) 的全体模投影可能由任意大的元素提供，不能误换成 \(A\cap[1,q]\)。

### 4.8 可严格确定的素数幂族

普通模覆盖的数值模式中，以下结果可以证明，而无需假定数值趋势：
\[
g(3^k)=3\quad(k\ge2),\qquad g(5^k)=3\quad(k\ge2).
\]
模 \(3^k\) 取 \(B=\{0,1,2\}\)，每个 \(m\) 都有一个 \(b\in B\) 使 \(m-b\equiv1\pmod3\)。单位平方根由 Hensel 引理提升到所有 \(3^k\)。下界来自模 9 的投影：\(Q_9=\{0,1,4,7\}\)，两个平移至多覆盖八点。模 \(5^k\) 同样取 \(B=\{0,1,2\}\)；其与模 5 的非零平方 \(\{1,4\}\) 之和覆盖全部五类，单位平方根可提升。模 25 有十个单位平方及 0，两个平移至多覆盖二十二点，因此下界为 3。

另有 \(g(2^k)=8\) 对所有 \(k\ge5\) 成立。上界取 \(B=\{0,\ldots,7\}\)：每个 \(m-b\equiv1\pmod8\) 的奇数都是模 \(2^k\) 的平方。后一事实可用二进制提升证明：从模 8 的根出发，根加 \(2^{j-1}\) 会使其平方在模 \(2^{j+1}\) 下翻转第 \(j\) 位，故可逐级提升。下界由投影到模 32 及第 5 节的独立完整穷举证书 \(g(32)=8\) 得到。因此这个二幂族的下界使用了有限计算证明，另外两个族的证明不依赖求解器。它们不提供 \(C\) 的正下界，也不声称首创性。

## 5. Verification

### 证明审查

- 覆盖约束始终是每个整数至少一次；平滑后仍对每个剩余类分别成立。
- (3.1) 明确保留 limsup；没有把不同类的 limsup 相加当成总密度的极限。
- (3.4) 经过独立 Tauberian 步骤才得到普通计数的极限。
- 所有模渐近式均固定 \(q\)；没有偷偷让 \(q\) 与 \(N\) 同时增长。
- (2.1) 用同一个有限分支树建立无限基，且说明了极限顺序。
- 有限 LP 等号只表示松弛模型可达到；不声称整数无限基可达到。
- 精确有理运算检查了 \(p=3,5,7,\ldots,43\) 的逆矩阵及单缺类 LP 证书，均无反例。
- 显式无限分数覆盖另外检查前 1,000,000 个约束；覆盖质量及结果保存于 JSON。

### 计算实验

对全部 \(1\le q\le512\) 建立并求解整数模型：148 个求解器返回最优状态，其余明确保留上下界。不能把这些未完成的实例叫作精确最优值。每个保存的可行集均重新检查覆盖条件。部分有限模数还用独立 bitset 穷举核查：\(q=8,9,16,25,32\)，其中模 32 检查了所有含 0 的 736,281 个七元素候选。

选取区间样本的结果：

| N | 下界 | 可行上界 | 上界 / sqrt(N) | 最优性 |
|---:|---:|---:|---:|---|
|16|6|6|1.500000|求解器完成|
|25|7|7|1.400000|求解器完成|
|36|9|9|1.500000|求解器完成|
|49|11|11|1.571429|求解器完成|
|64|13|13|1.625000|求解器完成|
|81|15|15|1.666667|求解器完成|
|100|17|17|1.700000|求解器完成|
|121|18|18|1.636364|求解器完成|
|144|20|20|1.666667|求解器完成|
|169|20|22|1.692308|有缺口|
|256|23|29|1.812500|有缺口|
|400|27|38|1.900000|有缺口|
|576|32|45|1.875000|有缺口|
|784|37|53|1.892857|有缺口|
|1024|43|62|1.937500|有缺口|

最大的精确区间样本 \(N=144\) 有一个最优集合
\[
\{1,3,5,7,8,9,10,11,12,13,14,15,16,17,19,21,23,90,116,118\}.
\]
其中 17 个元素位于 \([1,23]\)，间距 1 出现十次、间距 2 出现七次，另有 67 和 26 两个长间距。模 3 分布为 \((6,7,7)\)，模 4 为 \((4,6,4,6)\)，模 3 最大非平凡 Fourier 系数为 0.05。这只是一个最优解的形状，未证明所有最优解相同或自相似。

**COMPUTATIONAL EVIDENCE**：较小有限最优解倾向于早期集中，不足以支持一个具体的无限常数猜想。任何有限区间均有平凡 \(2\sqrt N+O(1)\) 上界：选 \([1,2\lfloor\sqrt{N-1}\rfloor+1]\)。这一构造随 \(N\) 改变，不能给出 \(C\le2\)。

计算程序、完整集合、残余上下界、LP 对偶权重、gap/residue/Fourier 数据均附在输出目录；最终图表只把最优状态的点画成“最优”。求解器最优性依赖数值 MILP 工具，独立穷举的五个模数则不依赖其浮点最优性判断。

## 6. Comparison with literature

本轮**没有严格推进已知全局端点**。贡献是显式的剩余类惩罚、可 lift 的根重数 LP、临界奇模数刚性，以及正确的有限前缀归约。这些结果排除了一批受模限制的候选，并说明普通模覆盖和分数 LP 在哪里失去信息。

\(4/\pi\) 主项、Lorentz 贪心方法、有限素数的对数覆盖、CRT 和 Gauss 和均有经典背景。不能将它们的本轮重推当作新发现。剩余类惩罚的当前表述未在所读文献中出现，但仍需要更全面的专业文献审查才能确认首创性。

## 7. Remaining bottleneck

设 \(R_A(N)=\sum_{m\le N}r_A(m)\)，\(E_A(N)=R_A(N)-N\)。
一阶容量给出
\[
N\le R_A(N)=\sum_{a\le N}(\lfloor\sqrt{N-a}\rfloor+1).
\]
若 \(D(A)=D<\infty\)，分部积分严格推出
\[
\limsup_{N\to\infty}\frac{R_A(N)}N\le\frac\pi4D.\tag{7.1}
\]
证明：\(\sum_{a\le N}\sqrt{N-a}=\frac12\int_0^N A(x)(N-x)^{-1/2}dx\)，用 \(A(x)\le(D+\epsilon)\sqrt x\) 及 \(\int_0^1\sqrt{u/(1-u)}du=\pi/2\) 即得；取整误差 \(O(A(N))=O(\sqrt N)\)。

平方差因式分解确实约束两平移的交集，但
\[
P_A(N):=\sum_{m\le N}\binom{r_A(m)}2
\]
不能直接下界 \(E_A(N)\)：当表示集中在少量高重数点上时，\(P_A\) 很大而 \(E_A\) 小。正确的 Cauchy–Schwarz 为 \((\sum r)^2\le N\sum r^2\)。例如对完整覆盖向量 \((3,1,\ldots,1)\)，碰撞对为 3，盈余只有 2，已经否定 “盈余至少碰撞对” 的通用步骤。

最新版 \(N^{3/4-o(1)}\) 盈余仍为 \(o(N)\)，不能在 (7.1) 中产生正的主项提升。真正缺的是：在临界附近的整数基中，排除把必要碰撞压缩到稀少高重数点上的机制。

## 8. Next attack

下一条明确值得攻击的引理是：存在绝对 \(\eta,\delta>0\)，使每个满足 \(D(A)\le4/\pi+\eta\) 的整数平方基都有
\[
\limsup_{N\to\infty}\frac{E_A(N)}N\ge\delta.
\tag{8.1}
\]
它只要求处理近临界类，并可同时加入本轮的奇模数等分布／定量缺类限制。

**CONDITIONAL**：若 (8.1) 成立，则由 (7.1)
\[
C\ge\min\left\{\frac4\pi+\eta,\frac4\pi(1+\delta)\right\}>\frac4\pi.
\]
逻辑是：密度超过近临界阈值的基已有第一项下界；其余基由线性盈余得到第二项下界。没有任何一步假设 infimum 被某个基达到。

另一条具体构造路线是直接求解 (2.1) 的前缀预算可行性，而不是普通 \(f(N)\)。欲证明 \(C\le c\)，足以找到一个固定 \(K\)，使所有有限长度均有满足 \(A(m)\le K+c\sqrt m\) 的整数覆盖前缀；König 引理随后完成无限 lift。

## 附录：独立随机模型的严格障碍

令事件 \(a\in A\) 独立，概率 \(p_a=\min(1,c/\sqrt a)\)，其中 \(c>0\) 固定。令 \(U(N)\) 为前 \(N\) 个未覆盖整数数目。则
\[
\mathbb E[U(N)]\sim e^{-c\pi/2}N,
\qquad
\limsup_{N\to\infty}\frac{U(N)}N\ge e^{-c\pi/2}\quad\text{几乎必然}.
\]

证明：取 \(0<\alpha<1/2\)。排除小于 \(N^{1/2}\) 的 \(m\)，及 \(m-\lfloor\sqrt{m-1}\rfloor^2<N^\alpha\) 的 \(m\)。后者每个平方间隙至多 \(N^\alpha\) 个，总共 \(O(N^{1/2+\alpha})=o(N)\)。对其余 \(m\)，所有候选 \(a=m-n^2\ge N^\alpha\)。单调积分比较给出一致的
\[
\sum_{n^2<m}(m-n^2)^{-1/2}=\pi/2+o(1).
\]
误差下侧为 \(O(m^{-1/4})\)，上侧的端点误差为 \(O(N^{-\alpha/2})\)。因此 \(\sum p_{m-n^2}\to c\pi/2\)，且 \(\sum p_{m-n^2}^2\le(\max p)\sum p=o(1)\)。独立性给出未覆盖概率 \(\prod(1-p)=e^{-c\pi/2}+o(1)\)，平均后证明期望公式。

随机变量 \(F=\limsup U(N)/N\) 不受有限多个入选事件的改变影响：每次改变只影响一个平方平移，前 \(N\) 个点至多改变 \(O(\sqrt N)\) 个。因此 \(F\) 是尾部随机变量，由 Kolmogorov 0–1 律几乎处处等于一个常数。对有界随机变量使用反向 Fatou 得 \(\mathbb E F\ge\limsup\mathbb E[U(N)/N]=e^{-c\pi/2}\)，证明结论。

这严格说明固定 \(c/\sqrt a\) 的独立模型无法产生覆盖全部大整数的基；按每个漏点分别补点会损失线性数量。它没有排除更精细的相关随机方法或有组织的 alteration。

## 可复现说明

- Python 3；依赖 numpy、scipy、highspy、sympy；图表额外依赖 matplotlib。
- 在包含 `outputs/` 的目录运行 `python outputs/compute.py interval --limit 30`，得到有限区间 MILP 及分数 LP。
- `python outputs/compute.py mod --start 1 --end 320 --limit 2` 等命令运行模整数覆盖；每次输出带起止范围的 JSONL。
- `refine.py` 给大区间问题提供已有／贪心初始可行解。
- `verify.py` 独立穷举五个模数，以精确有理数验证素数卷积逆和 LP 证书，并检查外部上界构造。
- `modular_weighted.py` 枚举小模数的最小支撑并比较根重数 LP。
- `modular_covers.json` 和 `interval_covers.json` 是整理后的完整可行集合和状态；CSV 是便于阅读的摘要。原始求解记录保留供审查。

本轮的证明推进与计算证据分别标注。最终常数仍未确定。
