# 用莱布尼茨和替换长前缀，直接跳到末段

给定位置 $n$，把[半角公式](pi-log-ladder.md)的取整规则稍加改变。
取 $g$ 与 $n^{2/3}$ 同阶，$H=\lfloor n/g\rfloor$，定义

$$
G_H=4\sum_{t=1}^H\frac{\Im(i^t)}t
=4\left(1-\frac13+\frac15-\cdots\right)
$$

（只取分母不超过 $H$ 的项）。下面给出一套随 $n,g$ 变化的有理系数 $b_k$，满足

$$
\pi=\sum_{k\ge1} b_k10^{-k},\qquad
10^n\sum_{k=1}^n b_k10^{-k}\equiv 10^n G_H\pmod1 .
\tag{1}
$$

因此，$10^n\pi$ 的小数部分可由一个短莱布尼茨和及 $k>n$ 的末段系数算出。
(1) 的前缀替换**完全精确**。放大 $G_H$ 本身会有巨大误差，必须同时保留末段。
这里的系数编号和 π 的小数位号是两回事。

## 1. 把同余条件放进每次取整

令 $K=\operatorname{lcm}(1,\ldots,H)$，$Q=10^g$，$\ell=\lceil\log_{10}(38gK)\rceil$。
取整数 $n>0,\ g\ge4$，满足 $4\ell\le3g$，因而 $K<Q/6$。
用[上篇第 1 节](pi-log-ladder.md)的 $y_0=Q$。从 $y=y_j>0$ 出发，

$$
v=y_{j+1}=K\left\lfloor\frac{\sqrt{Q^4+Q^2 y^2}-Q^2}{Ky}\right\rfloor,\qquad
A+iB=(Q+iy)(Q-iv)^2 .
$$

这次向下取到 $K$ 的倍数。仍有 $0\le v<y/2$，角度和按原式精确消去，
且 $v\le(\sqrt2-1)Q<5Q/12$。仍有 $Q^3\le A\le3Q^3$，把 $v$ 换成 $v+K$
时超过精确半角，故

$$
0\le B<K(2Q^2+y(2v+K))\le3KQ^2 .
$$

选 $s$ 为不超过 $Q^4/A$ 且满足 $s\equiv Q\pmod K$ 的最大整数，必为正。
令 $U=Q^4-sA,\ V=sB$，则 $0\le U,V<3KQ^3$。
由于 $K\mid v$，有 $A\equiv Q^3$、$B\equiv yQ^2\pmod K$。
第一步 $y=Q$，以后 $K\mid y$。故 $K\mid U$，且

$$
V\equiv
\begin{cases}
Q^4 & j=0,\\
0 & j>0
\end{cases}
\pmod K .
$$

第一步取 $c=Q\bmod K$，以后取 $c=0$。把 $U/K$ 和 $(V-cQ^3)/K$ 的整数十进制位
按 $Q^4$ 缩放，分别写成多项式的实部和虚部，负数用绝对值的数字统一加负号。
两个整数的绝对值都小于 $3Q^3$，故得到的 $W_j$ 只含 $g$ 至 $4g$ 次项。
取 $P_j=K W_j+i c x^g$。这样同时有

$$
1-P_j(1/10)=s(A-iB)/Q^4,\qquad
P_0\equiv iQx^g,\quad P_{j>0}\equiv0\pmod K .
\tag{2}
$$

系数的模至多 $19K$。按上篇定义 $F_j=-\log(1-P_j)$，
$b_k=4\sum_j2^j\Im[x^k]F_j$。上篇的绝对收敛证明把 18 换成 $19K$ 即可。
所以角度望远镜求和给出 (1) 的第一式。若 $h\ge0$ 是整数，取

$$
M=\left\lceil\frac{(n+g+h+2)g}{g-\ell}\right\rceil-1,\qquad
R=10^n\sum_{k=1}^M b_k10^{-k},
$$

仍有 $|10^n\pi-R|<10^{-h}$。

## 2. 为什么只剩一个短和

到第 $n$ 次为止，$F_j$ 只需 $P_j^t/t$ 中 $1\le t\le H$ 的项。
由 (2)，把 $P_j$ 换成相应的 $iQx^g$ 或 0 后，每个 $t$ 次幂的系数之差都是
$K$ 的倍数。$t\mid K$，故再除以 $t$ 后，差仍在 $\mathbb Z[i]$ 中。
乘 $10^{n-k}$ 后仍为高斯整数。取虚部并加权，唯一留下的项是

$$
4\sum_{t\le H}\frac{\Im(i^t)Q^t}{t}\,10^{n-gt}=10^nG_H.
$$

这证明 (1)。令 $L=\operatorname{lcm}(1,\ldots,\lfloor M/g\rfloor)$，
$D=10^{M-n}L$，有纯整数公式

$$
DR\equiv (LG_H)\,10^M+\sum_{k=n+1}^M(Lb_k)10^{M-k}\pmod D .
\tag{3}
$$

$10^M$ 用模幂求出。按 $g\asymp n^{2/3}$、固定 $h$，由 $\log K=O(H)$
（切比雪夫估计即足够），有 $\ell=O(n^{1/3})$，故参数限制最终自动满足，
$M-n=O(n^{2/3})$，$H=O(n^{1/3})$。这里多付出了公分母位数，
换取跳过一大段系数的能力。

## 3. 直接算末段

零多项式直接贡献零。对单个非零 $P=a+ib$，令 $u_k=k\Im[x^k]\bigl(-\log(1-P)\bigr)$，则

$$
\sum_{k\ge1}u_k x^{k-1}=
\frac{(1-a)b'+a'b}{(1-a)^2+b^2}=\frac{B_1(x)}{B_2(x)}.
$$

$d=\deg B_2\le8g$，$\deg B_1<d$，$B_2(0)=1$。反序多项式
$C=x^d B_2(1/x)$ 首一，$J=x^{d-1}B_1(1/x)$。
记 $w=M-n$，$s_0=d+w-1$，用整系数多项式除法、模幂得到

$$
S=\left\lfloor\frac{x^{s_0}J}{C}\right\rfloor_{\rm poly}
=\sum_{k=1}^{s_0}u_k x^{s_0-k},\qquad
X=x^n\bmod C.
$$

因为 $J/C=\sum_{k\ge1}u_k x^{-k}$，乘以 $x^n-X$ 以后为多项式，故
$u_{n+r}=\sum_{a=0}^{d-1}[x^a]X\cdot u_{a+r}$。于是

$$
u_{n+r}=[x^{s_0-r}]\,(SX),\qquad 1\le r\le w .
$$

这一步用一个多项式乘积同时算出整个末段。每个多项式只需生成至多
$8g+w-1=O(n^{2/3})$ 个初值，随后用模幂跳转。多项式数量为 $O(g)$，
运算还涉及大整数。这个结论没有给出总运行时间次线性的保证。

## 4. 核验

```bash
uv run --no-project --with python-flint python -B π/pi-log-jump.py
```

[程序](pi-log-jump.py)使用 python-flint 的整数多项式，核验版本为 0.9.0。
下表取 $h=15$。先以 (3) 算出余数并检查误差区间严格位于同一十位格子，
另用 [Machin 区间](pi-machin-certificate.py)复核。

| $n$ | $g$ | $H$ | $M$ | 多项式数 | 最大初值数 | 跳过的下标数 | 从第 $n+1$ 位开始 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 32 | 12 | 2 | 81 | 38 | 144 | 0 | `2884197169` |
| 120 | 20 | 6 | 209 | 60 | 242 | 0 | `0938446095` |
| 761 | 54 | 14 | 998 | 160 | 662 | 99 | `9999998372` |
| 2000 | 103 | 19 | 2399 | 314 | 1216 | 784 | `9465764078` |

前三例另跑完整递推，逐项核对跳转值、前缀替换和最终余数。末例的主计算不生成
下标 1217 至 2000 的系数。该例用十个非零的莱布尼茨分数替代长前缀。
到这里仍需指定 $n$，没有证明每个十位串都有可行的 $n$。
