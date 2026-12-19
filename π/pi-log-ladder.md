# 用半角公式把对数的起始次数任意推后

[混合步长](pi-log-strides.md)在有限的单项式中把起始次数推到 39。这里改用多项式，
**任给整数 $g\ge4$ 都能构造起始次数至少为 $g$ 的 π 公式**。它只需要对整数开平方取整，
不用先读 π 的任何小数。改变 $g$ 时，公式也随之改变。

给定移位 $n\ge0$、误差要求 $h\ge0$（均为整数），本构造给出有理数 $R$，

$$
|10^n\pi-R|<10^{-h},\qquad
\operatorname{den}(R)\mid D=10^{M-n}\operatorname{lcm}(1,\ldots,\lfloor M/g\rfloor).
$$

取 $N=n+h+2$ 及 $g\asymp\sqrt{N\log N}$，则

$$
\log_{10}D=h+O(\sqrt{N\log N}).
$$

固定误差时，公分母的位数与 $n$ 之比趋于零。此处有意义的是**明确给出一套整数递推和公分母**。
仅说存在小分母近似，用小数舍入就能做到。下面不主张时间或空间纪录。

## 1. 把每次平分角度的误差都留下

令 $Q=10^g$，$y_0=Q$。当 $y=y_j>0$ 时，取

$$
v=y_{j+1}=\left\lfloor\frac{\sqrt{Q^4+Q^2y^2}-Q^2}{y}\right\rfloor
=\left\lfloor Q\tan\left(\tfrac12\arctan(y/Q)\right)\right\rfloor.
$$

由根式有 $0\le v<y/2$。第一次 $y_m=0$ 时停，$m\le\lfloor\log_2 Q\rfloor+1$。
写 $\theta_j=\arctan(y_j/Q)$、$\delta_j=\theta_j-2\theta_{j+1}$。
由反正切的导数不超过 1，$0\le\delta_j<2/Q$，而且

$$
\sum_{j=0}^{m-1}2^j\delta_j=\theta_0-2^m\theta_m=\pi/4 .
\tag{1}
$$

例如第一步若把 $\theta_1$ 向下取近似，损失的角度就放在 $\delta_0$ 里；
以后每一步也照做。这样 (1) 是精确等式。

用高斯整数写出每个小角。下式省略下标 $j$，

$$
A+iB=(Q+iy)(Q-iv)^2,\quad
A=Q(Q^2-v^2+2yv),\quad B=y(Q^2-v^2)-2Q^2v .
$$

其主辐角为 $\delta_j$。有 $Q^3\le A\le 3Q^3$。
由 $v$ 的取整，$2vQ^2\le y(Q^2-v^2)$，把 $v$ 换成 $v+1$ 后不等号反向且严格。
故 $0\le B<2Q^2+y(2v+1)\le3Q^2$，最后一步用 $2v<y\le Q$。

取 $s=\lfloor Q^4/A\rfloor$，则 $1\le s\le Q$。令

$$
U=Q^4-sA,\qquad V=sB,\qquad 0\le U,V<3Q^3 .
$$

把 $U/Q^4$ 和 $V/Q^4$ 的有限十进制展开分别用作 $P_j(x)$ 的实部、虚部系数。
逐位写出，保留前导零，指数就是小数位号。由于两个数都小于 $3/10^g$，

$$
P_j(x)=\sum_{k=g}^{4g}p_{j,k}x^k,\qquad
p_{j,k}\in\{0,\ldots,9\}+i\{0,\ldots,9\},\qquad
1-P_j(1/10)=s(A-iB)/Q^4 .
$$

于是 $-\Im\log(1-P_j(1/10))=\delta_j$。不需要对一整串乘积取主对数。

## 2. 系数、分母和纯整数递推

写

$$
F_j(x)=-\log(1-P_j(x))=\sum_{t\ge1}P_j(x)^t/t,\qquad
a_{j,k}=[x^k]F_j,\qquad b_k=4\sum_{j<m}2^j\Im a_{j,k}.
$$

下节证明在 $1/10$ 处绝对收敛，故 $\pi=\sum b_k10^{-k}$。
计算 $k$ 次系数只用 $t\le\lfloor k/g\rfloor$。记 $L_q=\operatorname{lcm}(1,\ldots,q)$，
空集取 1，则 $L_{\lfloor k/g\rfloor}a_{j,k}\in\mathbb Z[i]$。另一方面令
$u_{j,k}=k a_{j,k}$，由 $(1-P_j)xF'_j=xP'_j$ 得高斯整数递推

$$
u_{j,k}=k p_{j,k}+\sum_{d=g}^{4g} p_{j,d}u_{j,k-d}.
$$

约定超出范围的 $p$ 及非正下标的 $u$ 为零。每个多项式只需保存最近 $4g$ 项。
取 $M\ge n$、$L=L_{\lfloor M/g\rfloor}$，则

$$
R=10^n\sum_{k=1}^M b_k10^{-k},\qquad
D=10^{M-n}L,\qquad
DR=\sum_{k=1}^M (L b_k)10^{M-k}\in\mathbb Z .
\tag{2}
$$

程序对每个 $j$ 分别算 $L\Im u_{j,k}/k$，逐项验证整除。用从左到右的十倍累加、
模 $D$ 取余和加权合并求出 $r=DR\bmod D$，所以 $\{R\}=r/D$。

## 3. 显式截断界

令 $\ell=\lceil\log_{10}(36g)\rceil$，$\rho=10^{\ell/g}$。
有 $\ell\le3g/4$，可先检查 $4\le g\le7$，再每次将 $g$ 增加 4。
又因 $(g/(g-1))^g\le\exp(g/(g-1))<4\le10^\ell$，得 $1-\rho^{-1}\ge1/g$。
在半径 $\rho^{-1}$ 处有

$$
\sum_k |p_{j,k}|\rho^{-k}\le\frac{18\,10^{-\ell}}{1-\rho^{-1}}\le\frac12,
\qquad
\sum_{k\ge1}|a_{j,k}|\rho^{-k}\le\sum_{t\ge1}\frac{2^{-t}}t\le1 .
$$

因此各 $F_j$ 在 $1/10$ 处绝对收敛，且 $k>M$ 的尾项绝对值之和
至多 $(\rho/10)^{M+1}$。由 $\sum_{j<m}2^j<2Q$ 得

$$
|10^n\pi-R|<8\cdot10^{n+g}(\rho/10)^{M+1}<10^{-h},
\qquad
M=\left\lceil\frac{(n+g+h+2)g}{g-\ell}\right\rceil-1 .
\tag{3}
$$

按开头选 $g$，有 $M=n+h+O(\sqrt{N\log N})$，
$\log_{10} L\le(M/g)\log_{10}(M/g)=O(\sqrt{N\log N})$，得到公分母估计。
递推中 $|u_{j,k}|\le k\rho^k$，单个整数的十进制长度也是 $O(\sqrt{N\log N})$。
这不等于总存储量。直接算法至多用 $O(Mg^2)$ 次算术操作，整数运算有额外成本。

## 4. 怎样确定一个窗口

给定宽度 $w$，若 $[r/D-10^{-h},r/D+10^{-h}]$ 严格落在一个宽 $10^{-w}$ 的格内，
即可输出该格编号，左补零到 $w$ 位。落在格线附近时返回未定，可提高 $h$ 重算。
固定 $n,w$ 时，因 π 无理，到格线距离为正，最终一定能判定。这里没有给出
对所有位置统一有效的固定保护位数。

```bash
python3 -B π/pi-log-ladder.py
```

[脚本](pi-log-ladder.py)只用 Python 标准库。取 $w=10,h=15$，按小数第一位开始计数。

| $n$ | $g$ | 多项式数 | $M$ | $\lfloor M/g\rfloor$ | $D$ 位数 | 第 $n+1$ 位开始 |
| ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 0 | 4 | 12 | 83 | 20 | 92 | `1415926535` |
| 50 | 12 | 39 | 105 | 8 | 58 | `5820974944` |
| 761 | 50 | 165 | 899 | 17 | 146 | `9999998372` |
| 2000 | 85 | 282 | 2205 | 25 | 216 | `9465764078` |

脚本另用[独立 Machin 区间](pi-machin-certificate.py)复核四处实际小数。
对 $4\le g\le7$，把 $P_j^t/t$ 逐次相乘、分数相加到 $8g$ 次，核对递推。
这些是有限验证。式 (3) 解决给定位置的逼近问题，未证明预先指定的数字串一定有命中位置。
