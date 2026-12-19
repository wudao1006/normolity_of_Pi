# 平移薄层：只在最后做一次整数化

在[切比雪夫尖峰篇](pi-slab-peak.md)中，逐维精确化会反复消耗次数预算。这里改用
**固定盒子，允许薄层中心平移**的实插值，最后才取整数系数。目标仍是上游的
[`Slab.Detects`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Jets/SlabExact.lean#L190)。
以下是项目推导，待独立复核，未做 Lean 形式化。

## 1. 结论与参数

给定 $m\ge1$、$0<\delta\le1$，令

$$
\lambda=\delta/8,\quad L=\log(\mathrm e/\lambda),\quad
\rho=\frac{\lambda}{4096L},\quad B=64/\rho,\quad c=\rho^m.
$$

设 $D_i\ge B D_{i+1}$ 且 $D_m\ge B$。记

$$
S_R=\left\{x\in\mathbb Z^m: |x_i|\le R D_i,\quad
\left|\sum_i x_i/D_i\right|\le Rc\right\}.
$$

则存在在整个 $\mathbb Z^m$ 上取整数值的多项式 $g$，满足

$$
\begin{gathered}
g(0)\ne0,\quad g(x)=0\quad (x\in S_1\setminus\{0\}),\qquad
\deg_{x_i}g\le\delta D_i,\\
|g(x)|\le\exp\big(16(1+4^m)D_1\big)\qquad (x\in\mathbb Z^m,\ |x_i|\le D_i).
\end{gathered} \tag{1}
$$

因此**这个引理本身**的分离门槛 $B$ 与维数无关，且
$\log(1/c)=O(m\log(\mathrm e/\delta))$。高度常数和薄层宽度仍然依赖维数。

## 2. 对任意平移的薄层在实数上精确插值

记 $d_i=4D_i$，$h_r=\rho^r$。在任意连续的末 $r$ 个坐标中，从 1 开始重新编号。
固定整数盒 $|x_i|\le d_i/2$。对任意实数 $s$，取盒中的点集

$$
Y=\left\{x:\left|\sum_{i=1}^r x_i/d_i-s\right|\le h_r\right\}.
$$

**归纳命题。** 对每个 $z\in Y$，有实多项式在 $Y$ 上等于单点指示函数
$\mathbf1_{\{z\}}$，各坐标次数至多 $\lambda d_i$，在整个整数盒上模至多
$\exp(S/16)$，其中

$$
a=h_{r-1}/2,\qquad S=\lambda a d_1 .
$$

零维用常数 1 即可。对 $r\ge1$，由 $D_1\ge B^r$ 可得

$$
S\ge8192L\,64^r,\qquad \log |Y|\le r\log(5D_1)< S/100 \quad(Y\ne\varnothing).
\tag{2}
$$

第二个不等式只需在 $D_1=B^r$ 验证，因为 $\log(5x)/x$ 递减。
此时 $\log B\le8L$，$r\log(5B^r)\le10r^2 L$，得证。

### 2.1 给第一坐标准备一个实多项式

取不小于 $2/a$ 的最小奇数 $l$，令 $N=\lfloor S/4\rfloor$、
$j=\lfloor S/(1024L)\rfloor=\lfloor2h_r d_1\rfloor$，取

$$
W(x)=\prod_{q=1}^j(1-x^2/q^2)
\left(\frac{\sin(l\arcsin(x/d_1))}{l x/d_1}\right)^N .
$$

分式在原点按 1 取值。由于 $l$ 为奇数，用倍角公式展开并将偶次余弦换成
正弦的多项式，该分式为次数至多 $l-1$ 的实多项式。在 $|x|\le d_1$ 上，
它的模至多 $\min(1,ad_1/(2|x|))$，第一项用 $|\sin(lu)|\le l|\sin u|$。
所以 $W(0)=1$，$1\le |x|\le j$ 的整数点全部为零，且

$$
2j+N(l-1)\le 2S/(1024L)+(S/4)(2/a+1)\le \lambda d_1 .
$$

在 $j<|x|\le d_1$ 的整数点，前面乘积的模至多
$(\mathrm e|x|/j)^{2j}$，用 $j!\ge(j/\mathrm e)^j$ 即得。令
$u=\max(1,|x|/(ad_1))$。由 $j\le S/(1024L)$，

$$
2j\log(\mathrm ead_1/j)
\le\frac{2S}{1024L}\log(1024\mathrm e L/\lambda)\le S/64 .
$$

因此乘积的模至多 $\exp(S/64)u^{2j}$。当 $|x|\ge ad_1$ 时，后面分式的
$N$ 次幂至多 $(2u)^{-N}$，而 $N\ge S/5\ge2j$。故全盒有
$|W|\le\exp(S/64)$，远端 $|x|\ge ad_1$ 更有 $|W|\le\exp(-S/10)$。

### 2.2 先构造近似单位矩阵

对 $z=(z_1,z')\in Y$，在末 $r-1$ 个坐标取以 $\sum_{i>1} z_i/d_i$ 为中心、
半宽 $h_{r-1}$ 的薄层。按归纳假设取其在 $z'$ 处的单点插值多项式 $Q_{z'}$，
令

$$
P_z(x)=W(x_1-z_1)Q_{z'}(x').
$$

末坐标仍使用原来的盒子和同一个 $\lambda$。当 $r\ge2$，
$S_{\rm tail}/S=(d_2/d_1)/\rho\le1/64$；$r=1$ 时用 $Q=1$。
故 $P_z(z)=1$，且整个盒子上 $|P_z|\le\exp(S/64+S/1024)$。

对 $x\ne z$ 且 $x\in Y$，若 $|x_1-z_1|<ad_1$，则尾部层差至多
$2h_r+a\le h_{r-1}$。若尾部不同，$Q_{z'}(x')=0$；若尾部相同，
$0<|x_1-z_1|\le 2h_r d_1$，由 $W$ 的零点消除。其余情形用远端衰减，
得到 $|P_z(x)|\le\exp(-S/10+S/1024)\le\exp(-S/12)$。

因此矩阵 $(P_z(x))_{x,z\in Y}$ 与单位矩阵之差的最大列绝对和
至多 $|Y|\exp(-S/12)<1/2$。其逆的最大列绝对和小于 2（几何级数）。
以逆矩阵的列作系数组合 $P_z$，得到所需的精确插值多项式，全盒模至多
$2\exp(S/64+S/1024)\le\exp(S/16)$，次数不增加。归纳完成。

## 3. 一次整数化

取 $r=m,s=0$。$S_2$ 包含在上述 $Y$ 中，因为 $\sum_i x_i/d_i$ 的模至多 $c/2$。
故各坐标次数至多 $\lambda d_i=\delta D_i/2$ 的多项式在 $S_2$ 上可任意插值。
改用二项式基 $\prod_i\binom{x_i}{k_i}$，$0\le k_i\le\delta D_i/2$。
其求值矩阵是满行秩的整数矩阵，选出 $|S_2|$ 列组成可逆方阵 $A$。

在整个 $|x_i|\le2D_i$ 整数盒上，每个基函数的模至多
$2^{(5/2)\sum D_i}\le\exp(4D_1)$，负坐标仍用广义二项式系数。
由 (2)，$|S_2|\le\exp(4D_1)$。此外 $|S_2|\le4^m|S_1|$：
按逐坐标模 4 分组，组内选一点，把其余各点及它自己减去该点再除以 4，
便单射到 $S_1$。

保留 $A$ 中属于 $S_2\setminus S_1$ 的行。按上游
[`short_kernel`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Jets/SlabExact.lean#L137)
取 $H=4D_1,R=4^m$，存在非零整数核向量，各坐标模至多 $\exp(2HR)$。
对应的整数值多项式 $f$ 在外壳为零，在 $S_1$ 至少一点不为零（由 $A$ 可逆），
整个二倍盒上模至多 $\exp((2+2R)H)$。

取 $f$ 在 $S_2$ 的非零点中字典序最小和最大的 $u,v$，两者都属于 $S_1$。令
$g(x)=f(x+u)f(x+v)$。当 $x\in S_1$ 非零，两点 $x+u,x+v$ 仍在 $S_2$，
但至少有一个超出非零点的字典序范围，故 $g(x)=0$。又 $g(0)\ne0$。
次数和对数高度至多加倍，即得 (1)。这一步也见上游
[`finish`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Jets/SlabExact.lean#L197)。

## 4. 哪些损失不能全去掉？

* **宽度。** 若 $0<\delta<1$，任何统一满足 (1) 的宽度都必须有
  $c\le m\delta^m/(1-\delta^m)$。在整数盒 $0\le x_i\le D_i$ 中，
  把 $[0,m]$ 分成至多 $1+m/c$ 个长不超过 $c$ 的区间，按 $\sum x_i/D_i$ 分组。
  每组内任意两点之差都在 $S_1$。平移 $g$ 即得组内的单点插值函数，故每组
  至多有 $\prod_i(1+\lfloor\delta D_i\rfloor)$ 个点。将全部 $D_i$ 同比放大并取极限即得。
* **分离。** 取二维 $D_1=kD_2$，$k\ge B$ 为整数，$D_2$ 为大整数。
  $g(kt,-t)$ 在 $1\le|t|\le D_2$ 的整数处为零，在 0 处非零。
  因而 $2D_2\le\delta(k+1)D_2$。取 $k=\lceil B\rceil$，可见
  $B\ge2/\delta-2$。这里的充分门槛与必要下界只相差一个对数因子和常数。

**传回上游时的限制。** 按[尖峰篇第 3 节](pi-slab-peak.md)，`large_restriction`
还要支付 $1/c$ 和高度常数。若上下倾斜率为 $u\gg1/J$、固定 $v>0$，该步骤的
次数参数 $\delta_*\gg 1/(J(m+1))$，把本篇的 $\delta$ 取为 $\min(1,\delta_* u/v)$，
得到 $\log B_*,\log(1/b_*)=O(m\log(2mJ))$，不再是维数无关。
这不是对 [π 的完整样本排斥](pi-repeat-sample.md)的证明。
