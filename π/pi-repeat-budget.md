# 早期重复的定量化：从固定系统到 π 的重复下界

本文把[三维样本](pi-repeat-sample.md)中所有随 $J$ 变化的权重和倾斜率从最后一个
辅助张量命题中去掉。目标是在对数密度为 1 的长度 $k$ 上，把 π 的首次重复下界推进到
$k\sqrt{\log\log k}$ 的常数倍。[固定间隔篇](pi-repeat-pace.md)给出了条件 H 的
纸笔论证。**整条推导待独立复核，未在 Lean 中重放，不是上游已声明的定量定理。**
下文给出精确条件，避免将上游 Lean 的“最终成立”直接读成定量上界。

## 1. 一个固定对象

沿用样本篇，$C=2J$，$\kappa=1/(128J)$，下倾斜率 $a=1/(4J)$，上倾斜率 $A=100$。
所有地方权重绝对值小于 10，且同一个 $J$ 下只有 $128J+1$ 档。写

$$
P_\pi=\mathrm{diag}(1,1,\pi),\qquad
R=\begin{pmatrix}1&0&\pi\\0&1&-\pi\\0&0&\pi\end{pmatrix}.
$$

取 $K=\mathbb Q(\mathrm i)$，标准定向，标记无穷处和 2、5 上方全部地方。
用样本篇的具体直和与恒等投影，在
[`Swap.via_integral`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Swap/Jump.lean#L128)
取 $P=I,\ B=r_\infty^t,\ Z_v=(r_v^t)^{-1}$。复无穷处和有限处的有理换基
都是整数幺模矩阵，清分母因子可取 1，整数盒的放大因子取 3。于是
[`Descent.chart`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Descent/Engine.lean#L324)
只有如下数据，记为 $\mathcal H$：

* 高矩阵取 $R$，低矩阵在无穷标签取 $R$，在所有有限标签取 $P_\pi$。
  注意低矩阵不是有限处的实际测试矩阵；后者为单位阵。
* [`views`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Boost/Spec.lean#L42)
  只看自同构是否保持 $\mathrm i$ 及它诱导的无穷处。这里无穷处只有一个。

特别地，$\mathcal H$ 不含 $J$、位置、权重档、收敛分数、重复误差或精度。

## 2. 所需的单一条件

给正整数 $L$，置 $m=2^L,\ \lambda=2^{-L^2}$。见
[`Pace`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Core/Pace.lean#L21)
和 [`Runs`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Descent/Engine.lean#L310)。
`Runs` 指存在该源码定义的辅助张量和一组可连续执行 $L^8$ 步的多项式变换，
本文不更改其定义。

**条件 H。** 存在固定 $d\ge3$，对充分大的 $L$，可选一个整数
$T$，满足 $m^3\le\log T\le m^d$，使对**任意**一列正整数

$$
w_1\ge T^{10},\qquad w_{i+1}\ge T w_i,\qquad 1\le i<m,
$$

存在某个正整数 $Q$，使以下 `Pace` 满足 `Runs`，所用对象为 $\mathcal H$：

$$
N=Q\,T!\,T^{10}\prod_i w_i,\qquad D_i=N/w_i .
$$

也可只要求对文中会产生的那部分 $w_i$ 成立。好处是上面这一版完全不提 π 的数字。
若删去 $\log T$ 的上界，定性上游证明给出的“先 $L$ 足够大，再 $T$ 足够大”
足以得到其余条件。**上界才是新增要求。**

## 3. 为什么这个条件足够

以下以 OpenAI `math` 提交 `d8a83e95f2784780115951f4e26343f0de305676` 的局部证明为输入，
结合本项目[尖峰篇](pi-slab-peak.md)的替换引理。是对证明中具体不等式的纸笔重用，
并未在 Lean 中重放。特别是不用整套证明中隐含常数未知的最终量词替代下面的检查。

### 3.1 下降需要的维数

在 [`Walk.exists_drop`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Descent/Walk.lean#L144)
里，每个 $v=\mathrm{wt}-\kappa/2$ 满足 $|v|\le11$。可统一取

$$
t=\frac{\kappa}{32\cdot 11^2},\qquad \Delta=t\kappa/16.
$$

因为 $|tv|\le1/2$，$\log(1+tv)\ge tv-2t^2v^2\ge tv-\Delta$。
这正是证明中对所有坐标和地方同时要求的 `discount`，其余切线和求和步骤不动。
按 [`Walk.obstruction`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Descent/Walk.lean#L316)，
取整数 $d_0=\lfloor5/\Delta\rfloor+1$，则 $L\ge3d_0$ 就满足鸽巢分桶条件，
而 $L^8\Delta>5L^7$ 与总势能上界矛盾。
[`Signal.slack`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Descent/Signal.lean#L219)
还需 $L^8/2^L+\lambda L^5$ 小于固定正常数。故 $L\asymp J^2$ 足够。

### 3.2 从整数插值到高阶导数

在 [`Boost.Bounds`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Boost/Stage.lean#L33)
中可以对全部档固定同一个常数 $R_0$：矩阵及逆矩阵固定，有限处的校正矩阵和
标量都可取单位，权重一致有界。还要把 $R_0$ 取到至少为
[`JetEstimate` 的输出损失](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Jets/Global.lean#L229)。
这个损失只需 $A$、固定高矩阵及其逆的粗界，先于样本数和次数比例确定；
倾斜就在无穷处，无需再转移到另一处。

由 [`Local.detect`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Jets/Local.lean#L199)
和 [`large_restriction`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Jets/RestrictedOperator.lean#L399)
传入薄层插值的实际比例是

$$
\rho=\min\left(1,\frac{\kappa a}{16 R_0 A(m+1)}\right)\asymp\frac1{J^2m}.
$$

若薄层常数为 $c_m,C_m,B_m$，则可取

$$
c_*=\min(1,Ac_m/6),\qquad
B_*=\max\{B_m,B_m A/a,3/c_*,C_m A/(c_* a)\}.
$$

由尖峰篇式 (1)、(3)，$\log B_*,\log(1/c_*)=O(m^2+m\log(2J))$。
已按第 3.1 节取 $L\gg J^2$，故该上界为 $O(m^2)$。
注意插值盒长不是 `Pace` 的 $D_i$。令 $s_i=-\log|\mathrm{slope}_i|$，
则 $aw_i\le s_i\le Aw_i$，实际盒长 $\widetilde D_i=AG/s_i$。
在局部引理输入 $w_i\ge B_*,\ G\ge B_*w_i,\ w_j\ge B_*w_i$（$i<j$）下，

$$
\widetilde D_i\ge G/w_i\ge B_m,\qquad
\frac{\widetilde D_i}{\widetilde D_j}\ge\frac{aB_*}{A}\ge B_m,\qquad
\widetilde D_i\le\frac{AG}{aB_*}\le\frac{c_*G}{C_m}.
$$

因此插值输入的高度预算乘 $C_m$ 只得 $c_* G$，不会增大输出损失。
$3/c_*$ 是三维 `Local.detect` 另需的支撑数条件。
亦可用[平移薄层篇](pi-slab-interpolation.md)进一步改善；
本文不依赖那个加强。

### 3.3 样本与辅助变换不能共存

展开 [`Boost.eventually_ready`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Boost/Stage.lean#L468)
的条件，先要 $200R_0<m^7,\ \lambda\le\kappa/64$，再要

$$
T\ge\max\left\{B_*,\frac{L^{100}}{\lambda^3},
\frac{L^5m}{\lambda^3},\frac{B_*}{\lambda^2},
\frac{4L^{100}}{c_*\lambda^2},\frac{64R_0m^2}{\kappa\lambda^2}\right\}.
$$

因为源码的 `light` 等于 $N/T$，每一项都是把相应不等式两边的 $N$ 消掉。
右侧对数为 $O(m^2)$，所以 $\log T\ge m^3$ 足够。这些条件与 $Q$ 无关。
于是若上述 $m$ 个权重各有同一档的样本，则由
[`Ready.works`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Boost/Transfer.lean#L511)
得到 `Boost.Works`。再按
[`no_runs`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Descent/Engine.lean#L337)
用第 3.1 节的下降矛盾，排除 `Runs`。其中张量探针次数只有在 `Pace` 固定后才选，
`Boost.Works` 对该次数一致，所以不反向增大 $T$。

因此，**即使不采用条件 H**，也已将一批这样的样本转成对指定 `Pace` 的
`Runs` 不成立；条件 H 提供相反方向。

## 4. 条件 H 的数字后果

采用 H，取 $L=\lceil C_0 J^2\rceil$，其中固定 $C_0$ 足够大，使
$L\ge3d_0$ 并超过各项固定下界。则 $m=2^L$，$\log T\le m^d$。由上述矛盾，
同一档中不能有 $m$ 个满足间隔条件的样本。代入样本篇第 5 节，对某个固定 $C_1>0$ 有

$$
B(J)\ll J^4(\log(2J))^4+Jm\log(2JT)\ll \exp(C_1 J^2).
$$

记 $r_\pi(k)$ 为首次重复的第二起点，$p_\pi(k)$ 为整个小数展开的不同词数。
取 $J=\lfloor c\sqrt{\log\log X}\rfloor$，其中 $C_1 c^2<1/2$。
由[平面篇第 5 节](pi-repeat-planes.md)的调和权重换算，对充分大的 $X$，

$$
\sum_{\substack{3\le k\le X\\ r_\pi(k)\le(c/4)k\sqrt{\log\log k}}}\frac1k
\ll(\log X)^{1/2}.
$$

因为该求和条件蕴含 $r_\pi(k)\le Jk/2$。总调和权重约为 $\log X$，
故例外的对数密度为零。其余长度同时有
$p_\pi(k)\ge r_\pi(k)>(c/4)k\sqrt{\log\log k}$。
这不会定位最后一个坏尺度，也不推出指定十位词的出现。

## 5. 核对 H 时要分开两种门槛

上游 [`Descent.runs`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Descent/Main.lean#L361)
合并 `Ready`、`Seed` 和 `Bridge`。`Ready` 只需
$L^{20}/T\le\min(\lambda^3-\lambda^4,m^{20}-m^{10})$ 及固定的 $L$ 下界。
对其余部分，不能一律说“放大 $Q$ 就行”：

* **可以推给 $Q$。** 固定 $L,T,w$ 后，整除要求可加进 $Q$。若仅需
  $M=\lambda^{20}N$ 大于一个依赖 $L$ 和有限标签的常数，也可以如此。
  例如 [`ArcLeGate`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Loop/Proof.lean#L40)
  中曲线输入的非显式起效点只出现在这种要求中。
* **必须靠 $T$。** 比如 [`Schedule.probe_ok`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Loop/Parameters.lean#L83)
  要 $(V\,2^{1000L^{20}})^{c_0}\lceil N/T\rceil\le M$。
  固定环路常数 $c_0$ 且 $V\le2^m$ 时，取
  $T\ge2\lambda^{-20}(V\,2^{1000L^{20}})^{c_0}$ 足够。这一项符合预算，
  单靠增大 $Q$ 却无法保证。

完整的逐项核算见[固定间隔篇](pi-repeat-pace.md)，其中第 4 节特别检查有限代表的
对数高度乘以时钟次数后的成本。所取 $T=2^{2m^3}$ 不依赖数字位置。
