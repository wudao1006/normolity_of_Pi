# π 的数字：曲线周期、超线性词数与固定个数的窗口

固定整数底 $b\ge2$，从小数点后第 0 位开始数，允许窗口重叠。令 $p_\pi(k)$
是 π 的整个小数展开中不同的连续 $k$ 位词的个数。2026 年 12 月公开的曲线周期
子空间定理给出

$$
\boxed{\displaystyle \lim_{k\to\infty}\frac{p_\pi(k)}k=+\infty.}
$$

更具体地，任给固定 $C>0$，充分大的 $k$ 下，起点 $0,\ldots,\lfloor Ck\rfloor$
的 $k$ 位词两两不同。关键是把两次出现的起点分别交给两个坐标，**不先把两幂相减当成一个分母**。

本文再推一步：在同一范围内任取固定个数的不同起点，把各窗口的数字逐行排在一起。
不论怎样选一个非平凡实仿射方程，**不满足它的行数的最小值也趋于无穷**。
起点和方程都可以随 $k$ 重选。第 5、6 节给出证明。

另见[子空间定理的稀疏反例](pi-subspace-barrier.md)：即使保留所有固定维数的整数向量定理，
仍有只写 0、1 的例子。那里加入的参数不是曲线周期。
关于如何估计第 4 节中提前重复的尺度数，见[固定矩阵的平面计数](pi-repeat-planes.md)
和[三维算术张量样本](pi-repeat-sample.md)。

## 1. 原始出处、归属与复核范围

以下按 2026-12-19 能核对的版本记录。这条证明用了 **2026 年 12 月** 的新输入，
不应倒算成截至 2026-11-30 已有的结果。

1. **三坐标方法的来源。** Boris Adamczewski、Yann Bugeaud，
   [*On the complexity of algebraic numbers I. Expansions in integer bases*](https://annals.math.princeton.edu/2007/165-2/p04)，
   *Annals of Mathematics* **165** (2007), 547–565，定理 1 及第 555–558 页的证明。
   原结论针对代数无理数。π 不是代数数，不能直接套用那里的子空间定理。
2. **本篇的外部算术定理。** OpenAI，[*Arithmetic tensor geometry, periods and transcendence*，Family 382](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md#L22)，
   12 月 11 日版，[12 月 12 日发布的提交](https://github.com/openai/math/commit/0a7d702ba75db81ba09de7600adeefcd637588c1)。
   直接看同一版本的[曲线周期域定义](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L14-L31)
   和[整数向量定理 `integer_subspace` 的证明入口](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L184-L200)。
   后者转用 `curve_period_subspace_theorem_int`。
   [ComparatorChallenges 下的同名声明](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/CurvePeriodSubspace.lean#L84-L94)
   以 `sorry` 留下待比对的目标，不能拿它当证明。
3. **词数超线性的在先推导。** Köksal Berkay Denktaş，2026-12-13，
   [Zenodo 25157059](https://doi.org/10.5281/zenodo.25157059) 关联工程的
   [`CurvePeriodComplexity.lean`](https://github.com/KoksalBerkay/automatic-irrationality-exponents/blob/d1dd22fc8062cb5176cb067ee4ca7d5b7386db4d/lean/CurvePeriodComplexity.lean#L316-L336)。
   `superlinear_subword_complexity_of_integerSubspace` 显式传入
   [`IntegerSubspaceStmt F`](https://github.com/KoksalBerkay/automatic-irrationality-exponents/blob/d1dd22fc8062cb5176cb067ee4ca7d5b7386db4d/lean/CurvePeriodComplexity.lean#L38-L58)
   作为假设，已处理无界间距和有界间距两种情况。另见同一提交的
   [固定周期偏差模块](https://github.com/KoksalBerkay/automatic-irrationality-exponents/blob/d1dd22fc8062cb5176cb067ee4ca7d5b7386db4d/lean/WindowedPeriodicDeviation.lean)。
4. **定理 A、B 的直接出处。** Mick Darling，
   [*Linear Forms with Curve-Period Coefficients and Separation of Digit Blocks*](https://hexagonmath.org/abs/2612.03455v1)，
   手稿署期 2026-12-16，归档日期 12 月 17 日。
   [Hexagon 2612.03455v1 原文](https://hexagonmath.org/pdf/2612.03455v1) 第 1、3 节是定理 B，
   第 6 节是定理 A，第 6.1 节给三坐标证明，推论 4 明列 π。第 2 节明确承认
   Denktaş 在词数结论及方法上的在先工作。编号是 **Hexagon**，不是 arXiv。
   [Zenodo 25309684](https://doi.org/10.5281/zenodo.25309684) 收录论文、源码包
   `curve-period-complexity-d1f56b81.zip`、声明表及复核记录。原文第 8 节指定证明版本
   `d1f56b81e4f338b351de93e88313abeb03bed1d7`；可查 `SubspaceAdapter` 中的
   `identity_cover`、`SubspaceDescent` 中的 `cofactor_bound`、`cofactor_bound_with_numerator` 和
   `Applications` 中的 `superlinear_subword_complexity_pi` 等声明。

**复核边界。** 本文核对了原文的量词、上游 Lean 定理的类型与证明入口以及在先推导的假设，
下文从整数向量定理起给出纸笔证明。Darling 第 7 节报告其适配器实际导入上游定理，
并报告了依赖、所用公理及内核重放检查；这是作者的记录。本文没有在本地重新编译整个依赖树、
重放内核或独立验证上游全部证明，也不把预印本称为已同行评审。这里说“无条件”，是指
采用上述已给出证明的整数向量定理后，不再假设任何关于 π 的猜想。第 5、6 节是本文
在此输入上的推导，未做 Lean 形式化，不归给上述作者，也不主张文献优先权。

## 2. 需要的子空间定理

记 $F$ 为在 $\overline{\mathbb Q}$ 上由下列数生成的域：在定义于
$\overline{\mathbb Q}$ 的光滑仿射曲线上，沿端点为代数点的分段 $C^1$ 路径，
对代数正则微分形式作迭代积分所得的值。记 $\mathcal C=F\cap\mathbb R$。
这里“实曲线周期”指 $\mathcal C$ 中的元素，允许域运算。

**为什么能用在 π 上？** 取去掉零点的仿射直线 $\mathbb G_m$，从 $1$ 出发沿单位圆
逆时针一周回到 $1$。一次积分就给出

$$
\int_{|z|=1}\frac{dz}{z}=2\pi\mathrm i.
$$

路径端点是代数点，$dz/z$ 在这条曲线上正则，$2\mathrm i$ 是非零代数数。
故 $\pi\in\mathcal C$。另用经典事实 $\pi\notin\mathbb Q$。

**整数向量子空间定理（只列本文所需的特例）。** 固定有限素数集 $S$，归一化
$|\ell|_\ell=\ell^{-1}$，置 $f(m)=\prod_{\ell\in S}|m|_\ell$，$m\in\mathbb Z$。
取 $d\ge2$，令 $A_1,\ldots,A_d$ 为 $d$ 个变量的齐次线性形式，系数在
$\mathcal C$ 中，系数矩阵行列式非零。对任意固定 $\varepsilon>0$，所有满足

$$
\prod_{\nu=1}^d |A_\nu(z)|\ \prod_{\nu=1}^d f(z_\nu)
       \le \|z\|_\infty^{-\varepsilon},
\qquad 0\ne z\in\mathbb Z^d,\quad \|z\|_\infty=\max_\nu |z_\nu|
\tag{ST}
$$

的点，落在有限多个 $\mathbb Q^d$ 的真有理线性子空间的并内。
这是 `integer_subspace` 在每个有限处都取单位矩阵的情形；不要求坐标互素。
注意结论是**有限多个子空间**，不是有限多个点。下两节要处理的正是这些子空间。

## 3. Darling 定理 B：只付素数集外的因子

对正整数 $m$ 写

$$
s_S(m)=\prod_{\ell\in S}\ell^{v_\ell(m)},\qquad c_S(m)=m/s_S(m).
$$

也就是说，把 $m$ 中来自 $S$ 的素因子连同重数全部拿掉，剩下的就是 $c_S(m)$。
若 $m\ne0$ 为整数，则 $f(m)=1/s_S(|m|)$，$|m|f(m)=c_S(|m|)\ge1$。
在 $0$ 处只用 $f$ 的乘积定义：$S$ 非空时 $f(0)=0$，空积为 $1$。

**定理 B（原文式 (1)、(2)）。** 固定有限族 $a_1,\ldots,a_m\in\mathcal C$、
有限素数集 $S$ 和 $\eta>0$。设 $u_i$ 是可正可负的非零整数，$p\in\mathbb Z$，令

$$
L=\sum_{i=1}^m a_i u_i-p,\qquad H=\max(|p|,|u_1|,\ldots,|u_m|).
$$

只要 $L\ne0$ 且 $H$ 充分大，就有

$$
|L|\prod_i c_S(|u_i|)>H^{-\eta}. \tag{B1}
$$

允许 $p=0$，也允许系数重复或有有理线性关系。若另有
$1\notin\operatorname{span}_{\mathbb Q}\{a_1,\ldots,a_m\}$ 且 $p\ne0$，则

$$
|L|\prod_i c_S(|u_i|)>H^{-\eta}s_S(|p|). \tag{B2}
$$

阈值只依赖固定数据。特别地，若 $S$ 包含 $b$ 的全部素因子，
每个乘数 $\pm b^n$ 在左侧的代价都是 $1$，无论 $n$ 多大。

**证明。** 反设有高度无界的反例。把当前整数坐标记作 $z$，线性形式写成
$G(z)=\sum_i\alpha_i z_i$，初始为 $z=(u_1,\ldots,u_m,p)$、$G=L$。
指定一个主坐标 $j$，初始取 $p$，其系数非零。普通坐标非零，权重为
$w_i=c_S(|z_i|)$；初始给 $p$ 的权重在 (B1) 中取 $1$，在 (B2) 中取 $f(p)$。
两种反例都满足

$$
G(z)\ne0,\qquad |G(z)|\prod_i w_i\le\|z\|_\infty^{-\eta}. \tag{3.1}
$$

我们保持主坐标的权重 $w_j\ge f(z_j)$，其余坐标均为普通坐标。

**先找一条有理方程。** 维数至少为 2 时，把单位矩阵第 $j$ 行换成 $G$，
行列式为 $\alpha_j\ne0$。(ST) 左边恰为

$$
|G(z)| f(z_j)\prod_{i\ne j}c_S(|z_i|)\le |G(z)|\prod_i w_i.
$$

故反例被有限多个真有理子空间覆盖。其中至少一个含有高度无界的反例。
在其上固定一条非零有理方程 $\sum_i r_i z_i=0$。

**再少用一个坐标。** 选 $r_h\ne0$，解出 $z_h=\sum_{i\ne h}q_i z_i$，
$q_i=-r_i/r_h$。删去 $z_h$ 后，留下的 $z'$ 仍是整数向量，且

$$
\|z'\|_\infty\le\|z\|_\infty\le
  \left(1+\sum_{i\ne h}|q_i|\right)\|z'\|_\infty,\qquad
\alpha'_i=\alpha_i+q_i\alpha_h .
$$

新形式取值不变，高度仍无界。只要删去的权重至少为 $1$，(3.1) 就仍成立。
要分别说明怎样选 $h$：

- 对 (B1)，所有权重都至少为 $1$。若 $r_j=0$，删掉一个 $r_h\ne0$ 的普通坐标，
  主系数不变。若 $r_j\ne0$，就删主坐标。新形式在反例上非零，故可以选一个
  非零系数对应的坐标为新主坐标。它原有的权重至少为 $1\ge f(z_i)$。
- 对 (B2)，始终保留 $p$ 作主坐标。因 $p\ne0$，这条方程不可能只涉及 $p$，
  所以总能删一个普通坐标。令 $V=\operatorname{span}_{\mathbb Q}\{a_i\}$。
  代入公式表明，普通系数始终属于 $V$，而 $p$ 的系数始终属于 $-1+V$。
  因 $1\notin V$，主系数不会变为零。这样就保住了可能小于 $1$ 的权重 $f(p)$。

每步降一维，最终只剩一个坐标。此时 $G=\alpha_j z_j\ne0$，故

$$
|G|w_j\ge|\alpha_j|\,|z_j| f(z_j)\ge|\alpha_j|>0,
$$

与 (3.1) 右侧趋于零矛盾。两式得证。

## 4. Darling 定理 A：分离、首次重复与一致失配

对实数 $x$ 记 $\{x\}=x-\lfloor x\rfloor$。采用向下取整的小数位

$$
d_n(x)=\lfloor b^{n+1}x\rfloor-b\lfloor b^n x\rfloor,\qquad n\ge0.
$$

写 $d=d(x)$，$d[i,i+k)$ 表示从 $i$ 开始的连续 $k$ 位。无限词 $w$ 的
$p_w(k)$ 是所有起点给出的不同 $k$ 位词数。固定 $x,b$ 后简记 $p_b(k)=p_d(k)$，
并定义

$$
r_b(k)=\min\{j:\ \exists\,0\le i<j,\ d[i,i+k)=d[j,j+k)\}.
$$

这里数的是**第二次出现的起点**，不是读完第二个词的前缀长度；后者是 $r_b(k)+k$。
对正整数 $C$，令 $\mathcal V_C$ 为所有取值于某个有限整数集、且对每个 $k\ge1$
都满足 $p_v(k)\le Ck$ 的无限词 $v$。写
$H_N(d,v)=\#\{0\le n<N:d_n\ne v_n\}$。

**定理 A（原文式 (9)–(11)）。** 若 $x\in\mathcal C\setminus\mathbb Q$，固定整数 $b\ge2$，则：

1. 对每个 $\eta>0$，存在 $J=J(x,b,\eta)$，对所有 $j\ge J$、$0\le i<j$
   和所有整数 $p$，都有

   $$
   |(b^j-b^i)x-p|>b^{-\eta j}. \tag{A1}
   $$

   因此两处相同的字块长度一致为 $o(j)$。
2. 首次重复起点和全局词数都超线性：

   $$
   \frac{r_b(k)}k\longrightarrow+\infty,\qquad
   \frac{p_b(k)}k\longrightarrow+\infty. \tag{A2}
   $$

3. 对每个固定正整数 $C$，

   $$
   \frac{1}{\log N}\min_{v\in\mathcal V_C}H_N(d,v)\longrightarrow+\infty. \tag{A3}
   $$

   这里可以看完前 $N$ 位再选比较词，不必对所有 $N$ 使用同一个 $v$。

### 4.1 由定理 B 得到分离

取 $S=\{\ell:\ell\mid b,\ \ell\text{ 为素数}\}$，在 (B1) 中用两个相同系数
$(x,x)$ 和乘数 $(b^j,-b^i)$。记 $U=b^j$、$V=b^i$、$E=(U-V)x-p$。
由无理性 $E\ne0$，两个余因子都是 $1$。若 $|E|>1$，结论显然；否则
$|p|\le |x|U+1$，充分大的 $j$ 下 $U\le H\le U^2$。
以 $\eta/2$ 代入 (B1)，得到 $|E|>H^{-\eta/2}\ge U^{-\eta}$。这就是 (A1)。

### 4.2 π 的三坐标证明：直接从 (ST) 出发

这条证明不需要定理 B。取 $x=\pi$，沿用 $U,V,E,S$。若 (A1) 失败，
则对某个固定 $\eta>0$，存在 $j\to\infty$ 的一列点 $(U,V,p)$，满足
$|E|\le U^{-\eta}$。充分大时 $H=\max(U,V,|p|)\le U^2$。
在通常绝对值处选三个形式

$$
U,\qquad V,\qquad \pi U-\pi V-p.
$$

系数矩阵行列式为 $-1$。因 $Uf(U)=Vf(V)=1$，(ST) 左侧化为

$$
UV|E| f(U)f(V)f(p)=|E|f(p)\le U^{-\eta}\le H^{-\eta/2}.
$$

故可取一条无穷子列，落在某个固定有理平面
$aU+cV+ep=0$ 上，$a,c,e\in\mathbb Q$ 不全为零。即使例外子空间只是直线，
也可以取一个包含它的有理平面。

**间距不可能无界。** 否则再取子列使 $j-i\to\infty$。此时 $V/U\to0$，
而 $p/U=\pi(1-V/U)-E/U\to\pi$。平面方程除以 $U$ 后取极限得
$a+e\pi=0$，于是 $a=e=0$，再由 $cV=0$ 得 $c=0$，矛盾。

**有界间距还需要再用一次定理。** 取子列使 $s=j-i\ge1$ 固定。
此时 $U=b^sV$ 本身就是一个有理平面方程，不能指望第一次覆盖直接给矛盾。
改用二维坐标 $(V,p)$ 和形式

$$
V,\qquad (b^s-1)\pi V-p=E.
$$

两形式独立，系数仍在 $\mathcal C$ 中。令 $H'=\max(V,|p|)$，则
$V\to\infty$ 且 $H'\le U^2$。乘积仍是 $|E|f(p)\le (H')^{-\eta/2}$。
由 (ST)，一条固定有理直线含有无穷多这样的点。因 $V>0$，线上 $p/V$ 必为
固定有理数，却又趋于无理数 $(b^s-1)\pi$，矛盾。故 π 满足 (A1)。

**与本仓库旧输入的差别。** [主文第 90.1、96 节](pi-normality-research.md) 使用
Yin-Kai Yu 的 [*Ridout's theorem for π*，定理 1.1](https://arxiv.org/abs/2612.11441v1)。
若先合成一个分母 $q=b^i(b^{j-i}-1)$，则 $c_S(q)=b^{j-i}-1$。
只用分母方向，与重复带来的 $|q\pi-p|<b^{-k}$ 合并，得到的是
$k<\log_b(b^{j-i}-1)+\varepsilon\log_b q\le j-i+\varepsilon j$
（$q$ 充分大）。当 $j-i\ge k$ 时，这个估计不排除重复。三坐标证明分别消去
$b^j$ 与 $b^i$ 的全部因子，得到 $k<\eta j$，不再损失间距。这里没有用插值，
也不需要先找到第三次复制。

### 4.3 从分离到词数

若两个 $k$ 位词相等，$\{b^ix\}$ 和 $\{b^jx\}$ 落在同一个长度为 $b^{-k}$
的半开区间。取 $p=\lfloor b^jx\rfloor-\lfloor b^ix\rfloor$，就有

$$
|(b^j-b^i)x-p|=|\{b^jx\}-\{b^ix\}|<b^{-k}.
$$

由 (A1)，对每个 $\eta>0$，充分大的 $j$ 一致有 $k<\eta j$。
这就是相同块长为 $o(j)$ 的含义。

还要处理有限个小 $j$。固定 $A>0$，取 $\eta=1/(2A)$，令 $J$ 为 (A1) 的阈值。
若 $J\le j\le Ak$，则重复会给出 $k<k/2$。对有限多对 $0\le i<j<J$，
由无理性，$(b^j-b^i)x$ 到整数的距离各自严格为正，故 $k$ 充分大时也都不可能重复。
于是所有起点 $0,\ldots,\lfloor Ak\rfloor$ 的 $k$ 位词互异。

有限字母表保证首次重复存在。在它之前的 $r_b(k)$ 个词互异，所以
$p_b(k)\ge r_b(k)>Ak$ 对充分大的 $k$ 成立。让 $A$ 任意大即得 (A2)，
特别给出开头的 π 结论。单有全局词数下界，反过来并不能定位首次重复。

### 4.4 从不重复到一致失配

固定正整数 $M$。对大整数 $R$，在 $[R,2R)$ 内排进 $M$ 个互不相交、
长度均为 $(C+1)k$ 的窗口，取

$$
k=\left\lfloor\frac{R}{M(C+1)}\right\rfloor.
$$

每个窗口容得下 $Ck+1$ 个完整的 $k$ 位词。因 $2R\le4M(C+1)k$ 对大 $R$ 成立，
第 4.3 节取 $A=4M(C+1)$，可知这些词在 $d$ 中互异。若 $v\in\mathcal V_C$
在某个窗口内与 $d$ 完全相同，就有 $p_v(k)\ge Ck+1$，矛盾。
故每个窗口至少错一位，统一得到 $H_{2R}(d,v)-H_R(d,v)\ge M$。

取 $R=2^h$，从只依赖 $M,C,b,x$ 的阈值开始，累加到 $2^{h+1}\le N$。
对所有 $v$ 都有 $H_N(d,v)\ge M(\lfloor\log_2 N\rfloor-O_{M,C,b,x}(1))$。
常值词保证比较类非空，失配数为非负整数，最小值存在。取最小值再除以自然对数
$\log N$，下极限至少为 $M/\log 2$。因 $M$ 任意，(A3) 得证。

## 5. 本文推导：固定个数的窗口线性独立

以下 $d_n=d_n(\pi)$。把一个词当成数字组成的列向量，记

$$
V_s(k)=(d_s,d_{s+1},\ldots,d_{s+k-1})^{\mathsf T}\in\mathbb Z^k.
$$

**命题 1。** 固定 $b\ge2$、正整数 $r$ 和实数 $C>0$。存在 $k_0(b,r,C)$，
使得对一切 $k\ge k_0$ 和任意不同的整数起点

$$
0\le s_1<\cdots<s_r\le Ck,
$$

$V_{s_1}(k),\ldots,V_{s_r}(k)$ 在 $\mathbb R$ 上线性独立，因而在 $\mathbb Q$
上也线性独立。这里固定的是**窗口个数**；起点可移动，跨度可以超过字长。
任意事先选定的有限组不同非负整数起点当然也包括在内。

[主文第 91、102.2–102.3 节](pi-normality-research.md) 已用过去根和子式。
其中式 (102.1) 的有效余量来自字长减去跨度。这里保留去根，但不按跨度估算
去根后的整个整数，而是把它重新写成至多 $r$ 项，分别用 (B1) 计费。
这用到了 $r$ 固定，不能替代主文对增长中的相关集大小的估计。

**证明。** 假设对一列趋于无穷的 $k$ 有反例。以下常数只依赖 $b,r,C$。

**第一步：把实系数关系换成有界的整数关系。** 以这 $r$ 列组成 $k\times r$
矩阵，设秩为 $h<r$。若 $h=0$，取一个单位向量作核向量。否则选定一个非零的
$h$ 阶子式，在这 $h$ 列外再选一列。对所选 $h$ 行、$h+1$ 列，逐列删去一列
取行列式，交替加符号。这给出非零整数核向量：与任一所选行的内积都是有重复行的
行列式。其余行都是所选行的线性组合，未选列的系数补零即可。按行列式展开，
得到不全为零的整数 $c_i$，满足

$$
\sum_{i=1}^r c_i d_{s_i+n}=0\quad(0\le n<k),\qquad
|c_i|\le B:=r!(b-1)^r. \tag{5.1}
$$

原来的实系数可以很大，甚至随 $k$ 任意变化；界 $B$ 只用于新找到的关系。

**第二步：去掉在底数处的根，不丢一行。** 令 $P(X)=\sum_i c_i X^{s_i}$。
起点不同，故 $P$ 不是零多项式，但可能有 $P(b)=0$。对任意整系数多项式
$T=\sum_j T_j X^j$，记 $(Td)_n=\sum_j T_j d_{n+j}$，即 $X$ 代表向后取下一位。
于是 (5.1) 是 $(Pd)_n=0$，$0\le n<k$。

若当前多项式 $T$ 满足 $T(b)=0$，写 $T=(X-b)Q$。除式首一，$Q$ 仍为整系数。
在 $|Q_m|=\|Q\|_\infty$ 处比较系数（越界系数视为零）得

$$
\|T\|_\infty\ge |Q_{m-1}-bQ_m|\ge(b-1)\|Q\|_\infty,
$$

这里范数指最大系数绝对值。因此每次除法后系数仍至多为 $B$。
令 $y_n=(Qd)_n$。若 $(Td)_n=0$ 对 $0\le n<k$ 成立，就有
$y_{n+1}=b y_n$，从而

$$
b^k|y_0|=|y_k|\le(\lfloor Ck\rfloor+1)B(b-1)<b^k
$$

对充分大的 $k$ 成立。因 $y_0$ 是整数，必有 $y_0=0$，进而 $y_1=\cdots=y_k=0$。
所以除去一个 $X-b$ 后，原来的 $k$ 行关系仍然全部成立。反复做，得到

$$
P(X)=(X-b)^t R(X),\qquad R(b)\ne0,\quad
\|R\|_\infty\le B,\quad (Rd)_n=0\quad(0\le n<k). \tag{5.2}
$$

**第三步：把消去的数字换成小误差。** 写 $R=\sum_j R_jX^j$，则

$$
\{b^j\pi\}=\sum_{n=0}^{k-1}d_{j+n} b^{-n-1}+b^{-k}\{b^{j+k}\pi\}.
$$

乘以 $R_j$ 后求和，由 (5.2) 前 $k$ 位逐行抵消。又
$\sum_j R_j\{b^j\pi\}$ 与 $R(b)\pi$ 相差整数。取 $p$ 为最接近 $R(b)\pi$
的整数，无理性和 $R(b)\ne0$ 给出

$$
0<|R(b)\pi-p|\le b^{-k}\sum_j|R_j|
 \le (\lfloor Ck\rfloor+1)B b^{-k}. \tag{5.3}
$$

**第四步：去根后的多项式可以很长，但它在 $b$ 处的值仍有短表示。**
先证 $t\le r-1$。若 $t\ge r$，则对 $0\le h<r$，

$$
0=\frac{b^h P^{(h)}(b)}{h!}
 =\sum_i \binom{s_i}{h}c_i b^{s_i}.
$$

矩阵 $(\binom{s_i}{h})_{0\le h<r,\,1\le i\le r}$ 可逆：多项式
$\binom{X}{h}$ 的次数依次是 $0,\ldots,r-1$，构成次数小于 $r$ 的多项式空间的基，
而在 $r$ 个不同点求值是单射。这就迫使所有 $c_i b^{s_i}=0$，矛盾。

由 (5.2) 在 $b$ 处取第 $t$ 阶导数，得

$$
R(b)=\frac{P^{(t)}(b)}{t!}=\sum_{i\in I}u_i,\qquad
u_i=c_i\binom{s_i}{t} b^{s_i-t},\quad
I=\{i:c_i\ne0,\ s_i\ge t\}. \tag{5.4}
$$

这里 $1\le |I|\le r$，且每个 $u_i$ 都是非零整数。还是取 $S$ 为 $b$ 的素因子集。
因 $t\le r-1$，有

$$
c_S(|u_i|)\le |c_i|\binom{s_i}{t}\le B(1+Ck)^{r-1}.
$$

这就是分开保留各幂的好处：余因子之积只按 $k$ 的固定次幂增长。

**第五步：与定理 B 比较。** 以 (5.4) 的 $u_i$ 作乘数，系数全取 $\pi$，
目标整数用 (5.3) 的 $p$。令 $H=\max(|p|,\max_{i\in I}|u_i|)$，则

$$
H\le 1+(1+\pi)rB(1+Ck)^{r-1}b^{Ck}\le b^{(C+1)k}
$$

对充分大的 $k$ 成立。另一方面 $H\to\infty$：若有有界子列，则非零整数
$R(b)=\sum_{i\in I}u_i$ 只有有限多种取值，它们乘 π 到整数的距离不可能趋于零。
这与 (5.3) 矛盾。

取 $\eta=1/(2(C+1))$。非零项数只有 $1,\ldots,r$ 这有限多种可能，
取这些情形下 (B1) 阈值的最大值即可。于是由 (B1)、(5.3) 得

$$
b^{-k/2}\le H^{-\eta}
 < |R(b)\pi-p|\prod_{i\in I}c_S(|u_i|)
 \le (\lfloor Ck\rfloor+1)B b^{-k}\big[B(1+Ck)^{r-1}\big]^r .
$$

最右边是 $o(b^{-k/2})$，矛盾。命题 1 得证。

## 6. 本文推导：任意仿射关系的失配行数趋于无穷

**命题 2。** 仍固定 $b,r,C$ 如命题 1。对充分大的 $k$ 定义

$$
\Delta_{r,C}(k)=
\min_{\substack{0\le s_1<\cdots<s_r\le Ck\\ s_i\in\mathbb Z}}
\ \min_{(a_0,\ldots,a_r)\in\mathbb R^{r+1}\setminus\{0\}}
\#\left\{0\le n<k:\ a_0+\sum_{i=1}^r a_i d_{s_i+n}\ne0\right\}.
$$

则

$$
\boxed{\displaystyle \Delta_{r,C}(k)\longrightarrow+\infty.}
$$

这是逐行数**不满足方程的位置**，不计算残差的绝对值。取 $a_0=0$ 包含线性关系；
允许任意 $a_0$，就连非零常数项也一起排除。若按向量的仿射相关定义额外要求
$\sum_{i=1}^r a_i=0$，当然也在排除范围内。等价地，对任意固定整数 $E\ge0$，
充分大的 $k$ 下，从矩阵

$$
\big[\,\mathbf 1_k\ \ V_{s_1}(k)\ \ \cdots\ \ V_{s_r}(k)\,\big]
$$

中任删至多 $E$ 行，余下矩阵都仍有列秩 $r+1$。两种说法等价，因为删行后有非零
核向量，恰好表示有一个非平凡方程只可能在被删行上失败。

**证明。** 固定 $E$。若有任意大的 $k$ 能选到至多 $E$ 个失配位置，去掉这些位置，
剩下至少 $k-E$ 个位置，分成至多 $E+1$ 段连续区间。取其中最长的一段 $[u,u+L)$，
则

$$
L\ge\frac{k-E}{E+1}.
$$

所以无错段仍与 $k$ 同阶。段内方程全成立，故 $a_1,\ldots,a_r$ 不可能全为零，
否则连 $a_0$ 也为零。对相邻两行作差，常数项消失，得到

$$
\sum_{i=1}^r a_i\big(d_{s_i+u+1+n}-d_{s_i+u+n}\big)=0,
\qquad 0\le n<L-1.
$$

起点可能相邻，差分后要合并同一起点的系数。合并后的系数恰是多项式

$$
X^u(X-1)\sum_{i=1}^r a_i X^{s_i}
$$

的系数。因为 $s_i$ 互异且斜率不全为零，这是非零多项式，合并不可能让全部项消失。
故得到一个非平凡的齐次关系，涉及 $1$ 到 $2r$ 个不同起点，字长 $m=L-1\to\infty$。
所有新起点都不超过 $Ck+u+1\le(C+1)k$。又由长度下界，
$k\le(E+1)m+2E+1$，所以充分大时新起点都不超过
$2(C+1)(E+1)m$。对每个可能的列数应用命题 1，取有限多个阈值的最大值，
便得矛盾。因 $E$ 任意，命题 2 得证。

例如，取两个窗口和方程 $d_{s_1+n}-d_{s_2+n}=0$，即得上述范围内不同起点的
最小汉明距离趋于无穷。对任意事先固定的有限组不同起点，只要取 $C=1$ 并让
$k$ 足够大，命题 2 同样适用。

**边界。** 若每个 $k$ 都能在整个无限展开中任意远处重选起点，连两个窗口都必有
完全相同的例子，因为 $k$ 位词只有 $b^k$ 种。因此不能删掉移动起点的范围限制。
上述证明不给出有效起始阈值，也没有证明失配占正比例、指定词必出现或 π 正规。
