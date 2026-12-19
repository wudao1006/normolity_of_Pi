# 用切比雪夫多项式压低算术张量插值的尺度损失

在[π 重复的三维样本](pi-repeat-sample.md)里，单个样本已经能明确写出。
难处是多大的间隔才足以排除一批样本。这里改进其中一项：需要一个**整数值**函数，
使它在薄层内除了原点以外全是零，且次数和大小都可控。

本文是对 OpenAI 证明中一个局部引理的纸笔改造，不是上游已声明的定量定理，未在 Lean 中重放。
核心是先用切比雪夫多项式控制远端，再在二项式基中舍入。对 $m$ 个变量、
次数比例 $0<\rho\le1$，下文得到薄层宽度 $c_m$、分离门槛 $B_m$ 满足

$$
\boxed{\displaystyle
\log(1/c_m),\ \log B_m=O\big(m^2+m\log(1/\rho)\big).} \tag{1}
$$

这是插值步骤的界，**还不是 π 的坏尺度数界**。以下 $\log$ 为自然对数。
另见[平移薄层](pi-slab-interpolation.md)：允许薄层中心平移，最后只做一次整数化，
可进一步使本步骤的分离门槛不依赖维数。

## 1. 一维整数值尖峰

对 $0<\alpha,\delta\le1$，置

$$
p=\alpha\delta,\qquad l=\lceil\log_2(1/p)\rceil,\qquad
c=\frac{p}{256(1+l)},\qquad \varepsilon=\frac p{12}.
$$

对任意实数 $D\ge64/p$，存在整数值多项式 $f$，满足

$$
\begin{aligned}
&f(0)\ne0,\qquad \deg f\le\delta D,\\
&|f(z)|\le\exp(28D) &&(|z|\le D),\\
&f(z)=0 &&(0<|z|\le cD),\\
&|f(z)|\le |f(0)|\exp(-\varepsilon D) &&(\alpha D\le|z|\le D).
\end{aligned} \tag{2}
$$

这里 $z\in\mathbb Z$，不要求幂基系数为整数。多项式的普通次数上界也给出相同的
有限差分次数上界，正是 [`Slab.Degree`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Jets/SlabPeak.lean#L24)
与 [`peak`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Jets/SlabPeak.lean#L254)
所需的条件。这里只用 $\alpha\le1$，后文递归中总有 $\alpha\le1/2$。

### 1.1 先压低远端

令 $n=\lfloor\delta D/4\rfloor$，取第一类切比雪夫多项式 $T_n$。置

$$
y(x)=\frac{1+\alpha^2/4-2(x/D)^2}{1-\alpha^2/4},\qquad
P(x)=\frac{T_n(y(x))}{T_n(y(0))}.
$$

由 $T_n(\cos u)=\cos(nu)$、$T_n(\cosh u)=\cosh(nu)$，
当 $|x|\le D$ 时 $-1\le y(x)\le y(0)$，故 $|P(x)|\le1$ 且 $P(0)=1$。
对 $\alpha D\le|x|\le D$ 更有 $|y(x)|\le1$。因

$$
\operatorname{arcosh}(y(0))=\log\frac{1+\alpha/2}{1-\alpha/2}\ge\alpha,
\qquad n\ge\delta D/5,
$$

得到远端 $|P(x)|\le2\exp(-pD/5)$。

### 1.2 取整不能破坏衰减

令 $S=2^{\lceil12D\rceil}$，唯一展开

$$
S P(x)=\sum_{k=0}^{2n}a_k\binom{x}{k},\qquad
Q(x)=\sum_{k=0}^{2n}\left\lfloor a_k+\tfrac12\right\rfloor\binom{x}{k}.
$$

对所有整数 $z$，包括负数，$\binom zk$ 都是整数，故 $Q$ 为整数值多项式。
因 $a_0=S$，有 $Q(0)=S$。若 $|z|\le D$，则
$|\binom zk|\le2^{D+k}$，负整数时用 $|\binom{-u}k|=\binom{u+k-1}k$。
所以 $|Q(z)-SP(z)|\le(2n+1)2^{D+2n}\le\exp(3D)$。
由 $\exp(8D)\le S\le\exp(9D)$，整个区间上 $|Q|\le2S$，远端则有

$$
|Q(z)|/S\le2\exp(-pD/5)+\exp(-5D)\le\exp(-pD/6).
$$

最后一步用 $pD\ge64$。若在普通幂基内逐项舍入，误差中可能出现 $D^{2n}$，
这里的二项式基避免了这个损失。

### 1.3 再强制中心附近精确为零

取 $j=\lfloor cD\rfloor$，

$$
f(x)=Q(x)\binom{j+x}{j}\binom{j-x}{j}.
$$

乘子在 0 处为 1，在 $1\le|z|\le j$ 为零。次数 $2n+2j\le\delta D$。
若 $j=0$，乘子恒为 1。否则在 $|z|\le D$ 内，两因子的模各自至多
$(2\mathrm eD/j)^j$，故乘子模至多

$$
\exp\!\big(2cD\log(2\mathrm e/c)\big)\le\exp(pD/16).
$$

这里 $x\log(2\mathrm eD/x)$ 在 $0<x\le D$ 上递增，且
$\log(512\mathrm e)+\log(1/p)+\log(1+l)\le8(1+l)$。
因 $1/6-1/16>1/12$，远端衰减仍足够，全区间也显然满足 (2)。

## 2. 代入多维精确插值

给 $D_1\ge\cdots\ge D_m>0$，盒内取 $z\in\mathbb Z^m$，$|z_i|\le D_i$。
薄层是 $|\sum_i z_i/D_i|\le c_m$。所需函数在原点非零、其余薄层点全为零，
每个坐标的差分次数至多 $\rho D_i$，全盒模至多 $\exp(C_m T)$，其中 $T\ge D_1$。
条件是 $D_m\ge B_m$，且相邻长度比至少 $B_m$。

沿用 [`SlabExact.combine`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Jets/SlabExact.lean#L310)
及 [`detector`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Jets/SlabExact.lean#L426)
的归纳，替换 `peak`，并将点数门槛显式化。该组合引理用低一维的精确函数和一维尖峰先获得近似分离，
再借助整数线性方程及平移得到精确的零。这里将组合引理作为外部输入。

初值 $c_0=C_0=B_0=1$。第 $d$ 维调用低一维、比例 $\rho/8$ 的结果，
记其常数为 $\beta,C',B'$。归纳保留 $0<\beta\le1$，
在 (2) 中取 $\alpha=\beta/2,\ \delta=\rho/8$，故

$$
p=\beta\rho/16,\qquad \varepsilon=p/12,\qquad
c_d=\min(c,\beta/2)=\frac{p}{256(1+\lceil\log_2(1/p)\rceil)} .
$$

以下值足够：

$$
\begin{aligned}
C_d&=(4+4\cdot4^d)(112+\varepsilon),\\
B_d&=\max\{B',64/p,(4d/\varepsilon)^2,4C'/\varepsilon\}.
\end{aligned} \tag{3}
$$

逐项说明：低一维的长度为 $4D_2,\ldots,4D_d$，可用 $B'$。
一维尖峰在 $4D_1$ 上使用，故 $64/p$ 足够。若 $x\ge(4d/\varepsilon)^2$，
则 $d\log(4x+1)\le d\log(5x)<4d\sqrt x\le\varepsilon x$，
满足 `combine` 所需的严格点数界。最后 $d\ge2$ 时 $4D_2\le\varepsilon D_1/C'$
（$d=1$ 时无此条件），故低一维
的高度预算可取 $\exp(\varepsilon D_1)$。一维和低一维的次数预算都恰好为
$(\rho/8)\cdot4D_i=\rho D_i/2$，余下一半交给精确化。

**追踪常数。** 固定顶层的 $m,\rho$，从底向上第 $d$ 步使用
$\rho_d=\rho/8^{m-d}$，令 $H=m+1+\log(1/\rho)$，$f_d=\log(1/c_d)$。
于是 $s_d=\log(1/p)=f_{d-1}+\log(16/\rho_d)\le f_{d-1}+3H$，且

$$
f_d=s_d+\log256+\log(1+\lceil s_d/\log 2\rceil).
$$

归纳得 $f_d\le32dH$：若 $f_{d-1}\le32(d-1)H$，则 $s_d\le32H^2$，
最后两项之和至多 $\log256+\log(2+47H^2)<29H$。由 (3)，
$\log C_d=O(d+1)$，$\log B_d$ 只取此前最大值与 $O(mH)$ 中的较大者。
这证明 (1)。对照原 `peak` 直接展开，原宽度含有 $\beta^4$ 的因子；
这里仅损失一次 $\beta$ 和一个对数。

## 3. 对三维样本的意义

在 [`large_restriction`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Jets/RestrictedOperator.lean#L399)
中，设上下倾斜率为 $u,v$、次数预算为 $\delta$。它以
$\rho=\min(1,\delta u/v)$ 调用 (1)，然后取

$$
b_*=\min(1,vc_m/6),\qquad
B_*=\max\{B_m,B_m v/u,1/b_*, C_m v/(b_*u)\}.
$$

若 $v$ 固定，$u\gg1/J$ 且 $\delta\gg 1/(J(m+1))$，就有
$\log B_*,\log(1/b_*)=O(m^2+m\log(2J))$。这一步无需把 $m$ 放进更深一层指数。
但其他步骤仍需各自给出参数界，不能直接把 $B_*$ 当成[样本篇第 5 节](pi-repeat-sample.md)的 $T$。

运行 `python3 π/pi-slab-peak.py` 检查一维有理参数的有限实例，包含负整数、端点、
精确零和非整数的 $D$。脚本不是对多维组合引理或整个上游证明的验证。
