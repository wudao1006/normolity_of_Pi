# π 的贪心反正切展开中，非零项数超过任意常数倍的对数

从 $\theta_0=\pi/4$ 开始，依次从余角中尽量多减 $\alpha_m=\arctan(10^{-m})$。
记减去的次数为 $c_m$。前 35 项是 `78772026480165814563681903765771805`。
这些是[反正切展开](pi-normality-research.md)的权重，和 π 的普通小数位不同。

**本篇推导的结论。** 记 $D(N)=\#\{m\le N:c_m>0\}$。则

$$
\boxed{\displaystyle\lim_{N\to\infty}\frac{D(N)}{\log N}=+\infty .}
\tag{1}
$$

[研究笔记第 17 节](pi-normality-research.md)已用整数性给出
$D(N)\ge\lfloor\log_{10}N\rfloor+1$。这里排除在任何无穷子列上只有 $O(\log N)$ 项。
更一般地，证明适用于任意固定上界 $C$ 及满足

$$
c_m\in\{0,\ldots,C\},\qquad \sum_{m\ge1}c_m\arctan(10^{-m})=\pi/4
\tag{2}
$$

的展开。这里 $\log$ 表示自然对数，换底不影响 (1)。

(1) 没有给出开始超过指定常数倍的有效阈值，也没有给出正密度。
例如数量级 $(\log N)^2$ 仍符合 (1)，且非零比例趋零。
因此[有界权重判据](pi-atan-shadow.md)在 π 上的两种可能仍未分开。
以下是项目中的纸笔推导，未形式化或同行评审。

## 1. 思路和外部输入

若非零项太少，可找到越来越大的截断位置，使前缀的整数表示不太大，
而后续很少几个非零项就能把精度推得远高于它的高度。
对同一个短尾部的等式同时乘许多十进制幂。用实数、2 进和 5 进三个绝对值一起估计，
这些幂的大小正好抵消。子空间定理迫使前缀余角的正切恰好是有限多个幂的固定有理函数。
之后不再用子空间定理。把不同尺度分开比较，会推出一个稀疏无穷乘积是有理函数。
最后用整数等差数列和范德蒙德行列式排除这种有理性。

用到的算术定理是经典的 $S$ 进子空间定理，见 Adamczewski 与 Bugeaud，
[*On the complexity of algebraic numbers I*，第 555 页 Theorem E](https://annals.math.princeton.edu/wp-content/uploads/annals-v165-n2-p04.pdf#page=9)，
*Annals of Mathematics* 165 (2007)。这里只取 $K=\mathbb Q$，
$S=\{\infty,2,5\}$。对固定维数 $d\ge2$，每处固定一组满秩有理线性形式
$L_{1,v},\ldots,L_{d,v}$。以 $\|\cdot\|_v$ 记实处欧氏范数或有限处最大范数，
$H(\mathbf z)=\prod_{\text{所有处 }v}\|\mathbf z\|_v$。对固定 $0<\varepsilon<1$，
满足

$$
\prod_{v\in S}\prod_{\nu=1}^d
\frac{|L_{\nu,v}(\mathbf z)|_v}{\|\mathbf z\|_v}
\le H(\mathbf z)^{-d-\varepsilon},\qquad 0\ne\mathbf z\in\mathbb Q^d
\tag{3}
$$

的向量落在有限多个真有理子空间中。这里所有线性形式的系数都是有理数，
无需假设关于 π 的任何逼近猜想，也无需用曲线周期版本。

## 2. 找到一串合适的截断位置

对贪心规则，$c_1=7$，以后由 $\alpha_{m-1}<10\alpha_m$ 得 $0\le c_m\le9$，
剩余角小于 $\alpha_m$，所以 (2) 成立。对任意满足 (2) 的展开，置

$$
S(x)=\sum_{m\le x}mc_m,\qquad
A+iB=(1+i)\prod_{m\le x}(10^m-i)^{c_m}.
$$

若只有有限个非零项，取完之后余角为零，应有 $B=0$。
但右边模 10 是 $(1+i)(-i)^{\sum_{m\le x}c_m}$，两个分量都等于 $\pm1$ 模 10，
矛盾。故始终有正的余角。写 $m_1<m_2<\cdots$ 为 $x$ 之后非零项的位置，记
$\theta=\sum_{m>x} c_m\alpha_m$。有

$$
\arg(A+iB)=\theta,\quad
\theta\asymp_C10^{-m_1},\quad
|A+iB|\asymp_C10^{S(x)},\quad
A\asymp_C10^{S(x)},\quad B\asymp_C10^{S(x)-m_1}.
\tag{4}
$$

第二个估计来自首项和几何级数，第三个估计用
$\prod_{m\ge1}(1+10^{-2m})^{C/2}<\infty$。
$B$ 是正整数。在截断 $x$ 及以后的每个 $m_j$ 处使用这一点，得

$$
m_{j+1}\le S(x)+\sum_{l=1}^j c_{m_l}m_l+O_C(1)\qquad(j\ge0).
\tag{5}
$$

反设沿 $N\to\infty$ 的一个子列有 $D(N)\le C_0\log N$。只对 $m\le N$ 求和，令

$$
U_N(x)=\sum_{m\le N} c_m\exp\bigl(-|\log m-\log x|/2\bigr).
$$

每项的指数核对 $\log x$ 在整条实线上的积分为 4。
故有 $x\in[N^{1/4},N^{1/2}]$ 使 $U_N(x)\le L:=1+16CC_0$。
在这些截断处，

$$
S(x)\le Lx,\qquad m_j\ge (j/L)^2 x\quad(m_j\le N).
$$

第一式用 $m/x\le\sqrt{m/x}$。第二式中前 $j$ 个未来项各贡献至少 $\sqrt{x/m_j}$。
对每个固定 $j$，由 (5) 归纳有 $m_j=O_{j,C,L}(x)$，因此最终 $m_j\le N$。

沿这些截断再作一次对角选择，使以下条件同时成立。

* 每个固定 $j$ 的 $c_{m_j}$ 最终是一个固定正整数 $a_j$。
* $m_j/x$ 收敛到 $\rho_j$，其中 $\rho_j\ge\max(1,(j/L)^2)$。
* 各 $m_j$ 的任一固定有限整系数组合，要么最终是常数，要么趋于 $+\infty$ 或 $-\infty$。

只有可数多个要求，最后一条用整数序列的离散性。
以后所有固定有限下标的等式，均指沿所选子列最终成立，各等式的起始点可以不同。

## 3. 同一个高斯乘积的平移

固定 $K$ 足够大使 $(K+1)^2/L^2>4L+2$，从而 $m_{K+1}>(4L+1)x$。
将序列 $m_1,\ldots,m_K$ 生成的加法群模去最终为常数的序列。
这个有限生成群无挠，因为整数序列的非零整数倍最终为常数时，原序列也最终为常数。
取自由基，选基的整数序列代表 $e_1,\ldots,e_r$，均为前 $K$ 项的固定整数线性组合。
有 $r\ge1$。记 $e=(e_1,\ldots,e_r)$，

$$
m_j=d_j+v_j\cdot e,\qquad v_j\in\mathbb Z^r,\quad d_j\in\mathbb Z,\quad
b_j=10^{-d_j},\quad 1\le j\le K.
\tag{6}
$$

写 $Y=(10^{-e_1},\ldots,10^{-e_r})$，$Y^v=10^{-v\cdot e}$。
对变量 $Z=(Z_1,\ldots,Z_r)$ 定义 Laurent 多项式（允许负整数次幂）

$$
U(Z)+iV(Z)=\prod_{j=1}^K (1+i b_j Z^{v_j})^{a_j}
\quad(U,V\text{ 的系数为有理数}).
$$

$e_h=O(x)$ 且 $e/x$ 有极限，因而可用线性函数
$\lambda(v)=\lim (v\cdot e)/x$ 给单项式赋权。
所有 $v_j$ 的权重是 $\rho_j\ge1$。故 $U$ 的常数项为 1，$V$ 无常数项，
其余单项式的权重严格为正。
在 $Z=Y$ 处，$U+iV$ 的辐角恰是余角的前 $K$ 项，模有界，故

$$
0<\Delta=B U(Y)-A V(Y)\ll_{C,K} 10^{S(x)-m_{K+1}} .
\tag{7}
$$

取一个**固定**的大盒 $T=[-J,J]^r\cap\mathbb Z^r$。若 $v$ 加上 $U,V$ 中任一单项式的指数
仍在 $T$，称它为内点。因平移集合有限，能取 $J$ 使内点数 $t$ 至少为
$q=|T|$ 的一半。取 $D=\max_{v\in T}(v\cdot e)$，用下列 $2q$ 个整数作坐标：

$$
\mathbf z=\bigl(10^{D-v\cdot e}A,\ 10^{D-v\cdot e}B\bigr)_{v\in T}.
$$

2 和 5 两处取坐标形式。在实处，对每个内点 $v$，将它的第二个坐标形式换为
$10^{D-v\cdot e}\Delta$。具体说，若 $U=\sum U_s Z^s,\ V=\sum V_s Z^s$，
该线性形式是 $\sum_s (U_s z_{v+s,2}-V_s z_{v+s,1})$，系数固定。
按 $\lambda$ 递增排列，这是对角元为 1 的三角变换。

对同一个向量取三处乘积。正好有 $|10|_\infty|10|_2|10|_5=1$，且 $A,B$ 在两素数处均为单位。
于是未归一化的乘积为

$$
A^q B^{q-t}\Delta^t
\ll 10^{2qS(x)-(q-t)m_1-t m_{K+1}}\le10^{-qx/2}.
\tag{8}
$$

另外，$\mathbf z$ 为整数向量，故
$H(\mathbf z)\le\prod_{v\in S}\|\mathbf z\|_v\le\|\mathbf z\|_\infty\le10^{C_T x}$
（此处 $\|\cdot\|_\infty$ 指实处欧氏范数）。取 $0<\varepsilon<\min(1,q/(2C_T))$，
由 (8) 即得 (3)。没有要求坐标互素。

取一个包含无穷多次取值的真子空间，再取其上的非零有理线性方程，得到

$$
A P_0(Y)+B Q_0(Y)=0
\tag{9}
$$

且 $P_0,Q_0$ 为固定的有理系数 Laurent 多项式，不同时为零。
任意两个不同指数 $v,w$ 的 $(v-w)\cdot e$ 都趋于正或负无穷，
因为它不能最终为常数。故每个固定非零 Laurent 多项式在 $Y$ 处都有唯一的渐近主项，
最终不为零。由 (9)，$P_0,Q_0$ 各自非零。特别地，

$$
\frac{A+iB}{A-iB}=\frac{P(Y)}{Q(Y)},\qquad
P=Q_0-iP_0,\quad Q=Q_0+iP_0 .
\tag{10}
$$

这是沿进一步无限子列的精确等式。

## 4. 从沿子列的等式到形式级数

设 $R(z)=(1+iz)/(1-iz)$。对实数 $z$ 有 $R(z)=\exp(2i\arctan z)$，因此

$$
\frac{P(Y)}{Q(Y)}=\prod_{j\ge1}R(10^{-m_j})^{c_{m_j}} .
\tag{11}
$$

**先证明 (6) 对每个固定的 $j$ 都成立，基 $e$ 不再增加。**
设已到 $h\ge K$，将 (11) 除以前 $h$ 个因子再减 1。
沿子列充分远处，所得量是一个固定有理函数在 $Y$ 处的值，
因为这有限多个 $c_{m_j}$ 已经稳定。它的绝对值为

$$
2\sin\left(\sum_{j>h}c_{m_j}\alpha_{m_j}\right)
\asymp_C 10^{-m_{h+1}} .
\tag{12}
$$

故分子非零。对分子分母各取第 3 节所述的唯一主项，相除可知
(12) 也与 $10^{-v\cdot e}$ 同阶，其中 $v$ 为某个固定整数向量。
于是 $m_{h+1}-v\cdot e=O(1)$，由对角选择，它最终为常数。
这样得到了 $v_{h+1},d_{h+1}$，且 $\lambda(v_{h+1})=\rho_{h+1}$。归纳完毕。

**再证明形式恒等式。** 令

$$
G(Z)=\prod_{j\ge1} R(b_j Z^{v_j})^{a_j}.
$$

分母各按常数项 1 展开。任意给定实数 $T$，权重不超过 $T$ 的项只涉及有限次运算，
因为 $\lambda(v_j)=\rho_j\ge1$ 且 $\rho_j\to\infty$。
可在这种局部有限的形式级数中做加法和乘法。这里不把整个 $G$ 代入 $Y$，
也不要求所有 $c_{m_j}$ 从同一个截断位置开始同时稳定。

对非零 Laurent 多项式 $F$ 令 $\nu(F)$ 为其单项式的最小权重，$\nu(0)=+\infty$。
由主项比较，

$$
\lim\frac{-\log_{10}|F(Y)|}{x}=\nu(F).
$$

即使几个单项式的极限权重相同，两两之比的模也趋于零或无穷，因此不会互相抵消。
令

$$
N_h=\prod_{j\le h}(1+i b_j Z^{v_j})^{a_j},\qquad
D_h=\prod_{j\le h}(1-i b_j Z^{v_j})^{a_j}.
$$

固定 $h$，则 $D_h(Y)\to1$、$N_h(Y)\to1$。由 (11)、(12) 得

$$
|(Q N_h-P D_h)(Y)|\ll |Q(Y)|10^{-m_{h+1}},
\qquad
\nu(Q N_h-P D_h)\ge\nu(Q)+\rho_{h+1}.
$$

$D_h^{-1}$ 的常数项是 1，其他项的权重严格为正。乘上它不会产生更低的权重。
让 $h\to\infty$，每个固定权重以下的系数最终完全相同，便有

$$
\boxed{QG=P.} \tag{13}
$$

## 5. 为什么能同时把全部指数变成正整数

不能只照顾前几项。要找到一个整数向量 $w$，使 $n_j=w\cdot v_j$ 对每个 $j$ 都足够大。
先从 (13) 推出控制所有坐标的不等式。

写 $s=\nu(Q)$，用 $Q[t],P[t]$ 表示原多项式里权重为 $s+t$ 的部分，
$G[t]$ 表示 $G$ 中权重为 $t$ 的部分。没有的部分取零。
由 $G[0]=1$，有 $P[0]=Q[0]\ne0$，负指标部分都为零。对 $t>0$，

$$
Q[0]G[t]=P[t]-\sum_{d>0}Q[d]G[t-d].
\tag{14}
$$

对任一带符号坐标函数 $f(v)=\pm v_l$，记
$M_f(F)=\max\{f(v):Z^v\text{ 在 }F\text{ 中系数非零}\}$，$M_f(0)=-\infty$。
非零 Laurent 多项式满足 $M_f(FH)=M_f(F)+M_f(H)$，因为最高 $f$ 值部分的乘积非零。
取一个 $H\ge1$ 使对所有 $f$ 和所有 $d>0$ 都有

$$
\max(M_f(P[d]),M_f(Q[d]))\le M_f(Q[0])+Hd .
$$

只需满足有限多个约束。按 $G$ 中实际出现的权重递增归纳，这些权重在有界区间内只有有限个。
(14) 右侧每项的最大 $f$ 值不超过 $M_f(Q[0])+Ht$，故 $M_f(G[t])\le Ht$。
对所有坐标及其负数一起使用，$G$ 的每个指数都在下列对加法封闭的集合中：

$$
\mathcal C=\{v:\|v\|_\infty\le H\lambda(v)\}.
$$

每个 $v_j$ 也在 $\mathcal C$ 中。按不同的权重 $t=\rho_j$ 递增归纳。
来自更低权重因子的所有乘积的指数已在 $\mathcal C$ 中，权重恰为 $t$ 的新因子只贡献

$$
2i\sum_{\rho_j=t}a_j b_j Z^{v_j}.
$$

相同指数的系数同号相加，若有指数在 $\mathcal C$ 外，它必在 $G[t]$ 中出现，矛盾。

现在可以**固定子列上足够远的一次**，用这次的 $e$ 作整数向量 $w$，相应的 $x$ 记为 $x_*$。
因为 $e/x$ 逐坐标趋于 $\lambda$ 的系数向量，可保证
$\|w/x_*-\lambda\|_1<1/(2H)$。对整个 $\mathcal C$ 同时有
$w\cdot v\ge x_*\lambda(v)/2$。又可要求 $P,Q$ 中有限多个不同指数在 $w$ 下仍互异，
因为相应的指数差与 $e$ 的点积趋于正或负无穷。

作代换 $Z^v\mapsto z^{w\cdot v}$。在 $v_j$ 生成的加法半群及其有限个平移上，
新次数有上界就使原权重有上界，所以每个新系数仅需有限项运算。由 (13) 得

$$
F(z)=\prod_{j\ge1}R(b_j z^{n_j})^{a_j}\in\mathbb C(z),\qquad
n_j=w\cdot v_j\ge \frac{x_*}{2L^2}j^2,\qquad F(0)=1 .
\tag{15}
$$

这里 $n_j$ 是正整数，可以重复，也无须递增。

## 6. 稀疏无穷乘积不可能有理

以下单独证明，只要 $a_j$ 是正整数、$b_j>0$、$n_j\gg j^2$ 是正整数，
(15) 中的无穷乘积就不可能是有理函数。全程使用形式运算，$b_j$ 可以无界。

若它是有理函数，将零点和极点按重数列出，合计为 $D$ 个。分解为一次因子后，

$$
\frac{zF'(z)}{F(z)}=\sum_{n\ge1}u_n z^n,\qquad
u_n=\sum_{l=1}^D\varepsilon_l\gamma_l^n,\quad
\varepsilon_l\in\{-1,1\},\quad\gamma_l\ne0.
$$

这里 $\gamma_l$ 为零点或极点的倒数。另一方面，
$zR'(z)/R(z)=2iz/(1+z^2)$。记 $\chi_4(k)$ 在偶数处为零，奇数处为 $(-1)^{(k-1)/2}$。
逐因子计算给出

$$
u_n=2i\sum_{n_j\mid n}n_j a_j\chi_4(n/n_j)b_j^{n/n_j}.
\tag{16}
$$

### 6.1 选一段只看得到指定除数的下标

固定任意正整数 $V$。令 $\beta_j=b_j^{1/n_j}>0$，
$\mathcal B_V=\{\beta_j:n_j\mid V\}$，并令

$$
A_\beta(V)=\sum_{\substack{n_j\mid V\\ \beta_j=\beta}}
n_j a_j\chi_4(V/n_j).
$$

先定所需长度 $R_*=\max(1,D+|\mathcal B_V|)$，再选步长。
令 $h_j=n_j/\gcd(n_j,V)$，则 $n_j\mid Vt$ 当且仅当 $h_j\mid t$。
因 $h_j\ge n_j/V\gg_V j^2$，可取 $J_*$ 使 $\sum_{j>J_*}1/h_j<1/(2R_*)$。
令 $M$ 是前 $J_*$ 个 $h_j$ 的最小公倍数，考虑 $t_k=1+4Mk$。

称 $k$ 好，若没有 $h_j>1$ 整除 $t_k$。前 $J_*$ 个 $h_j>1$ 都不可能整除它。
其余 $h_j>1$ 若与 $4M$ 不互素也不可能，否则仅排除模 $h_j$ 的一个剩余类。
所以 $1\le k\le X$ 中坏点数至多为

$$
\sum_{\substack{j>J_*\\1<h_j\le1+4MX}}\left(\frac{X}{h_j}+1\right)
\le\frac{X}{2R_*}+O_{V,M}(\sqrt X).
$$

这里显式计入每个剩余类的取整误差。若每段连续 $R_*$ 个整数都有坏点，
前 $X$ 个整数至少有 $\lfloor X/R_*\rfloor$ 个坏点，矛盾。
因此存在连续 $R_*$ 个好下标。只需要这个长度，步长允许依赖 $V,R_*$。

### 6.2 比较有限个指数函数

在这段好下标上，$n_j\mid Vt_k$ 等价于 $n_j\mid V$，且 $t_k\equiv1\pmod4$。
由 (16) 同时得到

$$
\sum_{l=1}^D \varepsilon_l\gamma_l^V(\gamma_l^{4MV})^k
=2i\sum_{\beta\in\mathcal B_V} A_\beta(V)\beta^V(\beta^{4MV})^k.
\tag{17}
$$

将相同底数合并后至多有 $R_*$ 个不同的非零底数。
连续 $R_*$ 个等式足以通过范德蒙德矩阵的可逆性判定每个底数的系数相等。
因为 $\beta$ 为正实数，不同 $\beta$ 的底数仍不同。因此

$$
2i A_\beta(V)\beta^V
=\sum_{\gamma_l^{4MV}=\beta^{4MV}}\varepsilon_l\gamma_l^V.
$$

右边每个 $\gamma_l$ 的模都是 $\beta$，且不同 $\beta$ 的下标互不相交。故

$$
\sum_{\beta>0}|A_\beta(V)|\le D/2 \quad\text{对每个正整数 } V.
\tag{18}
$$

### 6.3 反演

令 $B(m)=m\sum_{j:n_j=m}a_j$，$A_*(V)=\sum_\beta A_\beta(V)$。
则 $A_*(V)=\sum_{m\mid V} B(m)\chi_4(V/m)$。
利用 $\chi_4$ 的完全乘法性与 Möbius 反演，

$$
B(m)=\sum_{d\mid m}\mu(d)\chi_4(d)A_*(m/d)
\le \frac D2\,\tau(m)\le D\sqrt m ,
$$

其中 $\tau$ 是正因子个数。只要 $m=n_j$ 出现过，就有 $B(m)\ge m$。
因此每个 $n_j\le D^2$，与 (15) 的二次下界矛盾。
这排除了第 2 节的反设，证得 (1)。

单独看本节，还可把二次下界放宽为 $\sum_j1/n_j<\infty$。
此时 $\sum_j1/h_j<\infty$，且 $\#\{j:h_j\le X\}=o(X)$，
因为对每个固定 $J$，该数量除以 $X$ 至多是 $J/X+\sum_{j>J}1/h_j$。
第 6.1 节的取整误差改成 $o(X)$ 即可。

## 7. 有限复核

```bash
python3 -B π/pi-atan-support.py
```

[脚本](pi-atan-support.py)先用 [Machin 公式的区间算法](pi-atan-shadow-audit.py)
重算前 64 个贪心权重，再用高斯整数核对余角符号、模 10 性质和 285 个尾部乘积。
对一个同时有重复指数和重复底数的有限乘积，直接展开分子、分母，
交叉相乘核对对数导数公式至 256 次，并检查整除筛选与反演。
这些有限检查不验证子空间定理、子列选择或无穷极限。
