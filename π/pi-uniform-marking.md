# 把双向换基推广到任意进制与余因子

**这是本项目的纸笔推导，待独立复核。** 它依赖[两次贪心换基](pi-greedy-interpolation.md)
第 2 节对 OpenAI 插值证明的修改，不是 Darling、Yu 或 OpenAI 声明的结果。
不采用该修改时，[高频词篇](pi-frequent-words.md)的较弱结论仍然独立成立。

## 1. 要数的不是词，而是可能出错的尺度

给整数底 $b\ge2$、实数 $0\le\delta\le1$、整数 $h\ge32$。若有
$p\in\mathbb Z$ 和整数 $c\ge1,n\ge0$ 满足

$$
q=c b^n,\qquad c\le q^\delta,\qquad
b^{2^j}\le q\le b^{3\cdot2^j},\qquad
|\pi-p/q|\le q^{-1-\delta-1/h},
\tag{1}
$$

则标记 $j\ge0$。允许未既约分数，不要求 $b,c$ 互素。主张如下：

$$
\boxed{\#\{j:\text{有 (1) 的见证}\}\ll h^2(\log h)^2.} \tag{2}
$$

隐常数不依赖 $b,\delta,h$。这是**先固定同一个** $b,\delta,h$，再数所有尺度。
没有对所有底或所有 $\delta$ 的并集作此断言。原有外部输入在 $h$ 为二次幂时
给出 $O(h^4(\log h)^3)$；见[高频词篇第 2.1 节](pi-frequent-words.md)。

以下对数无下标时为自然对数。

## 2. 让余因子的代价在同一子式里消掉

取 $J=8h$，$t=1/J$。沿用[换基篇第 3 节](pi-greedy-interpolation.md)的
$m,\theta,\sigma,R,A,B,C,K,w_0,v_0,F,\eta,a$，特别是

$$
m=1000J^2\lceil\log J\rceil,\quad
\theta=1-2t,\quad a=(1-t-t^2)(1-t^2),\quad
R=\frac{4m(m+2)}{\sigma\theta},\quad\sigma=1/(100m).
$$

只把逼近指数改为 $\nu=1+\delta+8t$。我们证明：$J$ 充分大时，
不可能同时有 $m$ 个满足 (1) 的见证（尺度可不同），使

$$
w_i=\lceil\log q_i\rceil>R w_{i-1},\qquad 1\le i\le m .
\tag{3}
$$

由 $q_i\ge2$ 和 (1) 得 $p_i>0$，每个坐标的插值中心互异。
固定所有数据，按[上游插值源码](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/build/sections/interpolation.tex#L72)
的横向重数引理和换基篇第 2 节，在充分大可整除的次数 $H$ 选取
[Yu 预印本](https://arxiv.org/pdf/2612.11441)式 (2.5) 的非零满行子式 $\Delta_H$。
下文只改分母行展开，**不**对变化的底数逐个选择素因子集合的紧致子列。

### 2.1 用非零排列项匹配行与列

令 $Q_i=\log q_i$、$\tau=1-\delta$。在 Yu 式 (3.1) 清分母后的高斯整数矩阵中，
式 (3.3) 用标签 $(j',k,\lambda)$ 展开每个分母行。对行列式展开中的一个非零项，
记第 $\rho$ 行分到的标签的末分量为 $\lambda_\rho$。定义两个向量

$$
D=\sum_{\text{列 }\sigma}\alpha_\sigma-\sum_{\text{行 }\rho}\beta_\rho,\qquad
E=\sum_\rho(\lambda_\rho-\beta_\rho).
$$

关键观察是**逐坐标**都有

$$
D\ge E\ge0 . \tag{4}
$$

第一，非零的行系数要求 $\lambda_\rho\ge\beta_\rho$。第二，标签向量组成的行列式非零，
故至少有一个排列项非零。把每行配给这个排列指定的列 $\sigma(\rho)$。根据 Yu 第 3.2 节
分母标签向量的定义，该分量非零必须有 $\alpha_{\sigma(\rho)}\ge\lambda_\rho$。
对全部行求和即得 (4)。不需要所有展开项共用一个排列。

每个非零项都含整数因子 $b^{n\cdot E}$，因为系数含
$\prod_\rho q^{\lambda_\rho-\beta_\rho}$，且截断对数的分母已经由 $D_H$ 清除。
选使 $n\cdot E$ 最小的非零项，则整个非零行列式仍被这个幂整除。
这只用到公共底数，不要求它是素数。撤销列和行的缩放，由
$n_i\log b\ge\tau Q_i$、$Q_i\le w_i$ 和 $D-\tau E\ge0$ 得

$$
\begin{aligned}
\log|\Delta_H|+M\log D_H
&\ge (n\cdot E)\log b-Q\cdot D\\
&\ge-Q\cdot(D-\tau E)\ge-w\cdot(D-\tau E).
\end{aligned}
$$

这里 $M$ 是行数。将 $Q_i$ 向上取整的误差方向恰好有利，不需要截短 $n_i$。

### 2.2 下界和上界必须保留同一个行平均

记 $u=\sum_\rho w\cdot\beta_\rho/(MH)\in[0,\theta]$。

在行列式展开中重复使用同一标签会使该项为零。低权标签 $w\cdot\lambda\le AH$
至多 $K(1+\lfloor H/w_0\rfloor)N_A(H)$ 个，除以 $M$ 后趋于
$2(m+1)KA^m<\eta/2$，见换基篇第 3 节。其余至少 $(1-\eta)M$ 个标签的权重大于 $AH$；
每列有 $w\cdot\alpha_\sigma\le H$。所以

$$
w\cdot E\ge MH(a-u),\qquad w\cdot D\le MH(1-u).
$$

代入上式，得

$$
\frac{\log|\Delta_H|}{MH}
\ge -1+\tau a+\delta u-E_{\rm ar},\qquad E_{\rm ar}=\frac{\log D_H}{H}. \tag{5}
$$

解析侧用 Yu 命题 2.3（允许 $\nu>0$）与换基篇的体积估计，有

$$
\frac{\log|\Delta_H|}{MH}
\le\max\{-3/2,-\nu(a-u)\}+E_{\rm an}+o_H(1). \tag{6}
$$

由于 $1\le\nu\le3$，两侧误差之和仍由换基篇相同的式子控制：

$$
E_{\rm ar}+E_{\rm an}
\ll\frac1F+\frac{1+Fm}{v_0}+\frac K{w_0}+
\frac{1+\log K}{\min_i w_i}=o_{J\to\infty}(t^2).
$$

先选充分大的 $J$，再固定见证，最后让 $H$ 增大。这里不需要 $o_H(1)$ 对所有底数一致。

式 (5) 的主项至少 $-1$，已经大于 $-3/2$。与另一项之差恰为

$$
\begin{aligned}
-1+(1-\delta)a+\delta u+(1+\delta+8t)(a-u)
&=-1+a+(1+8t)(a-u)\\
&\ge 4t^2-14t^3+10t^4+8t^5>3t^2 .
\end{aligned}
$$

不等式用 $u\le\theta$。这就是保留 $\delta u$ 的原因；若在 (5) 先把它丢掉，
则任意余因子的结论不会从这个论证得出。计入误差仍矛盾，证明 (3) 的排斥。

## 3. 换成尺度数

先去掉 $2^j\log2\le Rw_0$ 的尺度，共
$O(\log(Rw_0))=O(J\log J)$ 个。每个剩余标记只取一个见证，满足

$$
2^j\log b\le w\le 4\cdot 2^j\log b .
$$

选最小的剩余标记 $j$，删去从它开始的 $\lceil\log_2(8R)\rceil$ 个连续指数，
反复进行。下次选到的权重至少是前一次的 $2R$ 倍。由第 2 节不能选满 $m$ 次。
故总数为

$$
O(J\log J+m\log(8R))=O(h^2(\log h)^2).
$$

若 $h$ 不够大，将它增至固定的充分大整数只会放宽 (1)，调整绝对常数即得 (2)。

## 4. 对 π 数字的后果

置 $T(x)=(\log x)^{3/2}/\log\log x$。对 $X=N/R_0$ 充分大，取
$Y=\lfloor\log_2 X\rfloor$，$h$ 为不超过 $c\sqrt Y/\log Y$ 的最大二次幂。
若同时需避开至多 65 个预先给定的 $\delta$，取绝对常数 $c>0$ 足够小，
由 (2) 损失至多 $Y/4$ 个尺度。满足 $hR_0\le 2^j$ 且 $2^{j+1}\le N$
的好尺度至少 $Y/2$ 个，每个可取 $h/8$ 个不交小段，合计 $\gg T(X)$。
这是对[高频词篇式 (5)](pi-frequent-words.md)和[多弧篇式 (5)](pi-many-arcs.md)
的同一替换。其后各段的局部证明不变。

* 任意整数底，任取 $t_0\le k$ 种长 $k$ 的词，在前 $N$ 位中的表外次数为
  $\gg(k+1-t_0)T(N/k)$，只需 $N/k$ 充分大，常数和阈值均不依赖底数。
  固定底和 $k$ 时，出现次数第 $k+1$ 名至少为 $\gg_{b,k}T(N)$。
  例如十进制第 11 高频十位串，但不能指定它是哪一个。
* 取 $k=t_0=1$ 时，每个好段含至少两个数字，因此至少一次相邻变位。
  二进制中 `01` 和 `10` 的次数相差至多 1，故各自 $\gg T(N)$。
* 对 $1\le t_0<k$ 段长 $b^{-k}$ 的任意圆弧，表外次数
  $\gg(k-t_0)T(N/k)$；一段弧时为 $\gg kT(N/k)$，包括 $k=1$。
  此处按多弧篇计前 $N$ 个起点，不能据此保证进入指定小弧。
* [预测篇](pi-prediction.md)记号下，取 $R_0=\lceil B\sqrt X\rceil$，其中此处
  $X=N/B$。因 $\log(N/R_0)\sim(\log X)/2$，按预测篇第 3 节定量预印本界
  的同一配对证明，得 $\mathcal L\gg(\log X)^{5/2}/\log\log X$，只要求 $B=o(N)$。
* [平面篇第 6 节](pi-repeat-planes.md)按几何数列求和，跳跃分支改为
  $O(J^2(\log(2J))^2)$；[三维样本篇第 2 节](pi-repeat-sample.md)两种情形
  合计改为 $O(J^2(\log(2J))^3)$。这仍然没有处理三维样本本身的数量。

上述结论都依赖第 2 节使用的插值修改。`python3 π/pi-greedy-interpolation-audit.py`
只做有限的线性代数、行列配对、参数与相消恒等式检查，不验证代数几何满射或预印本的所有证明。
