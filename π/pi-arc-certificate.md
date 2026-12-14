# 缺一段弧时，多高的 Fourier 次数足够？

**结论。** 沿用[多尺度估计](pi-multiscale.md)的最小特征值，不除以样本数。对十位串，若有 $N=241641121039$ 个窗口，且 $L_\pi(N,1,166742172533)\ge1$，那么这些窗口已覆盖所有十位串。这个 $N$ 只是选用[已知扫描记录](pi-coverage-records.md)的窗口数作比较，并未用记录来证明特征值下界。

**限制。** 目前没有证明 π 满足这个特征值条件。最小次数的说法仅适用于**任意非负权重、总质量为 $N$、避开一段开弧、固定判别线为 1** 的模型。没有证明同样的最优性适用于等权点、十倍移位轨道或别的判据。

## 1. 把问题压到相差不超过 1 的两条界

令 $q=10^k$，$a=\pi/(2q)$，$s=\tan^2 a$。旋转后缺失的弧为 $|\theta|<2a$，保留的闭弧为 $K=[2a,2\pi-2a]$。对圆周上的非负测度 $\mu$，定义

$$
L(\mu,m)=\min_{\sum |c_j|^2=1}\int |P(e^{i\theta})|^2\,d\mu,\qquad
P(z)=\sum_{j=0}^{m}c_j z^j .
$$

旋转不改变它。若 $\mu$ 是 $\{10^n\pi\}$ 对应的前 $N$ 个单位点质量之和，这就是 $L_\pi(N,1,m)$。若某个十进制词没出现，把对应格子的中心转到零，全部点就落在 $K$ 中。

对 $m\ge1$ 定义

$$
E_m=\frac12\left(1+\sum_{j=1}^m
\binom mj\binom{m+j-1}{j-1}s^j\right).
$$

则对任意 $N>0$，

$$
\boxed{\quad\frac{N}{E_m+1}\ \le\
\sup_{\mu(K)=\mu(\mathbb T)=N}L(\mu,m)\ \le\ \frac{N}{E_m}.\quad}
$$

因此 $E_m>N$ 时，若 $L\ge1$ 就不可能漏掉任一格。反之若 $E_m+1<N$，有一份避开整段弧的测度仍使 $L>1$。因 $L$ 随次数不增，在相邻次数分别严格过线时便能锁定最小次数。

## 2. 上界与系数能量

使用 [Tikhonov 与 Yuditskii，Sharp Remez inequality，定理 1.2](https://arxiv.org/pdf/1809.09726#page=3) 中的单弧极值多项式形式。下文对系数能量、测度下界和具体次数的推导只需直接验证：

$$
F_m(e^{i\theta})=e^{im\theta/2}T_m(\sec a\cos(\theta/2)).
$$

$T_m(\cos v)=\cos(mv)$。由奇偶性，右端是 $e^{i\theta}$ 的次数 $m$ 的多项式，且在 $K$ 上模至多为 1。写 $d\sigma=d\theta/(2\pi)$。由 $2T_m(u)^2=1+T_m(2u^2-1)$，

$$
2\int |F_m|^2d\sigma=1+\int T_m(s+(1+s)\cos\theta)d\sigma .
$$

记右侧最后一个积分为 $I_m$。由切比雪夫生成函数求和，利用 $\int(A-B\cos\theta)^{-1}d\sigma=1/\sqrt{A^2-B^2}$（$A>|B|$，可令 $u=\tan(\theta/2)$ 验证），对充分小的正 $t$ 得

$$
\sum_{m\ge0} I_m t^m
=\frac12+\frac{1-t}{2\sqrt{(1-t)^2-4st}}.
$$

二项式展开后，$m\ge1$ 时 $s^j$ 的系数为 $\tfrac12\binom{2j}j\binom{m+j-1}{2j-1}=\binom mj\binom{m+j-1}{j-1}$。故由 Parseval，$F_m$ 系数平方和恰为 $E_m$。将它除以 $\sqrt{E_m}$ 即得上界。

## 3. 下界：把空弧的积分移到保留弧上

取 $K$ 内的 $m+1$ 个节点 $\theta_j=2\arccos(\cos a\cos(j\pi/m))$，按从小到大排列，$0\le j\le m$。相位校正后的 $e^{-im\theta_j/2}F_m(e^{i\theta_j})=(-1)^j$。

对任意 $P$，令 $Q(\theta)=e^{-im\theta/2}P(e^{i\theta})$。从普通 Lagrange 插值提取相位可得

$$
Q(\theta)=\sum_{j=0}^m l_j(\theta)Q(\theta_j),\quad
l_j(\theta)=\prod_{r\ne j}
\frac{\sin((\theta-\theta_r)/2)}{\sin((\theta_j-\theta_r)/2)}.
$$

取空弧的代表元 $-2a<\theta<2a$。分子中所有正弦为负，分母有 $m-j$ 个负因子，故 $l_j$ 的符号恰为 $(-1)^j$。插入 $F_m$ 得 $\sum_j|l_j|=|F_m(e^{i\theta})|$。加权 Cauchy–Schwarz 给出

$$
|P(e^{i\theta})|^2\le
|F_m(e^{i\theta})|\sum_j|l_j(\theta)|\,|P(e^{i\theta_j})|^2 .
$$

将这条不等式在空弧上对 $\sigma$ 积分。保留 $\sigma$ 在 $K$ 上的部分，另在各节点放置质量 $\int_{\mathbb T\setminus K}|F_m||l_j|d\sigma$，得到测度 $\nu$。它对所有次数不超过 $m$ 的多项式同时满足

$$
\int|P|^2d\nu\ge\int|P|^2d\sigma=\sum |c_j|^2,\qquad
\nu(K)=\sigma(K)+\int_{\mathbb T\setminus K}|F_m|^2d\sigma\le 1+E_m .
$$

把 $\nu$ 缩放至质量 $N$ 即得下界。若要排除端点，可以在严格不等式时将两端点的质量稍移向保留弧内部，有限阶矩连续，故仍有 $L>1$。

## 4. 具体次数与旧估计的差距

设 $A=\operatorname{arcosh}(\sec a)=\operatorname{arsinh}(\tan a)$。$F_m$ 在中心的模为 $\cosh(mA)$，这也是全圆最大值。由系数 Cauchy–Schwarz 与 Parseval，

$$
\frac{\cosh^2(mA)}{m+1}\le E_m\le\cosh^2(mA).
$$

固定 $q$，使上述通用上界严格小于 1 的次数首项为 $\log N/(2A)$，其中 $1/(2A)\sim q/\pi$（$q\to\infty$）。原先的 $\cos^{2m}(a)$ 估计对应的首项系数为 $1/(-2\log\cos a)\sim 4q^2/\pi^2$。两次极限分开取；下表用的是有限计算，不把渐近式直接代入。

| 十位窗口数 $N$ | 首个有效次数 $m$ | $E_{m-1}+1$ 严格小于 | $E_m$ 严格大于 |
| ---: | ---: | ---: | ---: |
| 241,641,121,039 | 166,742,172,533 | 241,641,121,034.765 | 241,641,121,108.963 |
| 1,000,000,000,000,000 | 193,484,736,959 | 999,999,999,833,344.106 | 1,000,000,000,144,950.606 |

运行 `python3 π/pi-arc-certificate.py --audit` 和 `python3 π/pi-arc-certificate.py 1000000000000000`。脚本只使用 π 的短 Machin 有理界和 $a\le\tan a\le a/(1-a^2/2)$。正项和的相邻项比为 $s(m^2-j^2)/(j(j+1))$，随 $j$ 下降，故余项可用几何级数上界，不需要生成千亿个系数。小次数另用多项式系数递推核对。

**仍缺哪一步？** 脚本证明的是“缺词时特征值必须多小”，不是“π 的特征值有多大”。上次的下界只保证在 $\sqrt{\log_{10}\log N}$ 量级内发散。上述相反方向的构造说明，仅把十倍移位的点当成任意圆周测度，不能把要求降到该量级。需要利用十倍移位本身或 π 的额外算术信息。
