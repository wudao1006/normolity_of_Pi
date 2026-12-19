# 两次贪心换基：直接限制 π 的同相程度

[级数切点](pi-log-bands-higher.md)的对角频率就是 $e(h10^n\pi)$，
其中 $e(x)=\exp(2\pi i x)$。这一篇直接研究它，不再移动切点。
在[主文第 110 至 112 节](pi-normality-research.md)的插值路线中，
把一次换基改成两组基的逐位比较，所需相邻权重比从
$\exp(O(m\log m))$ 降到 $O(m^3)$。

**复核状态。** 下文是基于两份预印本的项目推导，不是原作者声明的定理，
尚未经独立审阅或形式化验证。只使用最终的 Ridout 不等式并不够。
所用原文为：

- [OpenAI，分离权重插值的证明源码](https://github.com/openai/math/blob/main/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/build/sections/interpolation.tex)，
  尤其是 `geom:multiplicity-comparison`、`geom:curve-bound` 和从曲线不等式到满射的部分。
- [Yin-Kai Yu，Ridout's theorem for π](https://arxiv.org/pdf/2612.11441)，
  第 2、3 节。只需分母方向，不需抽取分子素因子。

后续[任意底数的标记计数](pi-uniform-marking.md)保留同一个行平均，允许分母只有
一部分来自指定进制，并把这个加强推广到变化字长的高频词。

## 1. 对 π 的结论

所有无下标的对数均为自然对数。记

$$
T(N)=\frac{(\log N)^{3/2}}{\log\log N},\qquad
b_r=\frac{24^{-2r}10^{-r(r+1)}}{r+1}.
$$

对固定 $0<\alpha<1$，充分大的 $N$，整数 $1\le h\le10^{N^\alpha}$、
$1\le r\le N^\alpha$，本推导给出

$$
\min_{\sum_{j=0}^r|c_j|^2=1}\sum_{n<N}
\left|\sum_{j=0}^r c_j e(jh10^n\pi)\right|^2
\gg_\alpha b_r T(N),\qquad n=0,\ldots,N-1.
\tag{1}
$$

因此取 $r=1$，由二阶 Gram 矩阵的两个特征值，

$$
N-\max_{1\le h\le10^{N^\alpha}}\left|\sum_{n<N}e(h10^n\pi)\right|
\gg_\alpha T(N).
\tag{2}
$$

前 $N$ 位中相邻数字发生变化的次数也 $\gg T(N)$。对任意固定
$0<\gamma<\sqrt{3/2}$，(1) 左边一致趋于无穷的次数范围可取

$$
r\le(\sqrt{3/2}-\gamma)\sqrt{\log_{10}\log N}.
$$

这是因为 $\log_{10} T(N)=(3/2+o(1))\log_{10}\log N$。
相比之下，[仅使用双侧逼近不等式](pi-multiscale.md)时根号前的常数
不能超过 1。这里的额外输入是排除**成组**出现的好逼近。

## 2. 为什么每一位都能贡献增益

**线性代数引理。** 有序向量列 $u_0,\ldots,u_m$ 秩为 $k>0$。
假设删掉任意一个向量都不降低秩。从小到大扫描，每次保留能增秩的向量，
得到指标 $b_1<\cdots<b_k$。再从大到小做一次，结果仍按递增顺序写成
$a_1<\cdots<a_k$。则

$$
a_j>b_j\quad(1\le j\le k).
\tag{3}
$$

证明：严格小于 $b_j$ 的前缀秩为 $j-1$。去掉 $u_{b_j}$ 后总秩仍为 $k$，
故严格大于 $b_j$ 的后缀秩至少为 $k-j+1$。逆向扫描在该后缀就已选够
$k-j+1$ 个向量，得到 (3)。允许出现零向量和重复向量。特别地
$a_1>0$，两组基的指标可以重叠，无须做到互不相交。

**应用到插值。** 沿用 OpenAI 源码的权重 $W,V$，假设
$v_i=w_i/\theta$ 对 $i>0$ 成立，$v_0\le w_0/\theta$，
且满足原文 `geom:sigma` 的三条体积条件。记

$$
L_0=m+2,\qquad R=\frac{4mL_0}{\sigma\theta}.
$$

只要求 $w_i>R w_{i-1}$，$1\le i\le m$。以下替代原文
`geom:separation` 的两次使用，**不声称**新的条件蕴含该式。
原文在反设曲线不等式失败后，用嵌套导数零点集得到余维 $k$ 的持久分支。
此处直接保留横向重数引理中实际的 $k$，不对 $k$ 取最大值：

$$
\prod_{i\in A}w_i\le 2k!(L_0/\sigma)^k\prod_{i\in B}v_i
\tag{4}
$$

对每个坐标法基 $A$ 和每个标架法基 $B$ 成立。法基指向量在环境切空间
模分支切空间的商中成基，在共同的一般光滑点取值。

在 $Y\ne0$ 中，标架为 $D_0=Y\partial_Y+\sum_{i>0}\partial_{X_i}$，
$D_i=\partial_{X_i}$（$i>0$）。若每个标架向量都能删去而不降秩，
对标架在法空间的像应用 (3)。逆向基 $A$ 不用 0 号，故也正是坐标法基；
正向基 $B$ 是标架法基。于是

$$
\frac{\prod_{i\in A}w_i}{\prod_{i\in B}v_i}
\ge\theta^k\prod_{j=1}^k\frac{w_{a_j}}{w_{b_j}}
>(\theta R)^k>2k!(L_0/\sigma)^k ,
$$

与 (4) 矛盾，最后用 $k\le m$。因此存在某个所有标架法基都要用的指标。
若是 0 号，分支切空间包含于 $\ker dY$；若是正指标 $i$，
则包含于 $\ker(dX_i-dY/Y)$。两种情况都迫使 $Y$ 为常数：
后一种正是原文的留数论证，非恒定 $Y$ 限制到合适的代数曲线上，
$dY/Y$ 在零极点有非零留数，而 $dX_i$ 的留数恒为零。
故反设中的曲线落在 $Y=1$ 纤维。

在此纤维中原文重新构造持久分支，法空间只有正指标，标架和坐标相同。
若没有必选指标，则再用 (3)、(4) 矛盾。因此某个 $X_i$ 恒定，
按各坐标中心互异，曲线至多经过一个中心。取曲线上另一非恒定坐标
$X_l$，比较 $X_l-c_{jl}$ 的零极点总阶，得
$\deg_W C\ge\theta^{-1}\sum h_P>(1+\sigma)\sum h_P$，矛盾。
纤维维数为 1 时按原文直接排除即可。剩下从 `geom:curve-bound` 到
充分大可整除次数的满射沿用原文，不再使用权重分离。

## 3. 有限组排斥所需的参数

重列参数以便独立检查。取充分大的整数 $J$，令

$$
\begin{gathered}
t=1/J,\quad m=1000J^2\lceil\log J\rceil,\quad
\theta=1-2t,\quad \sigma=1/(100m),\\
A=1-t-t^2,\quad B=1-t-3t^2/4,\quad C=1+t+3t^2/2,\\
K=\lfloor C^m\rfloor,\quad w_0=B^{-m},\quad
v_0=2K\theta^m w_0,\quad F=J^4,\quad
\eta=t^2,\quad a=A(1-\eta),\quad\nu=1+8t.
\end{gathered}
$$

令 $R$ 如第 2 节。不存在 $m$ 对正整数 $p_i,q_i$ 同时满足

$$
w_i=\lceil\log q_i\rceil>R w_{i-1},\quad
10^{b_i}\mid q_i,\quad b_i\log10\ge(1-t^2)w_i,\quad
|\pi-p_i/q_i|\le q_i^{-\nu}
\tag{5}
$$

其中 $b_i$ 是非负整数，不要求分数既约。

**体积与误差。** $B/A,C\theta/B,1/(CB),1/(CA)$ 分别为
$1+c t^2+O(t^3)$，$c$ 依次为 $1/4,1/4,1/4,1/2$。
故四者的 $m$ 次幂最终都超过 $J^{100}$。$K\theta^m\to0$，
$K(w_0/v_0)\theta^m=1/2$，故 $v_0\le w_0/\theta$，并有
$(1+3\sigma)^{m+1}K(w_0/v_0)\theta^m<1$、
$(1+3\sigma)^mK\theta^m<1$ 和 $(1+\sigma)\theta<1$。
由第 2 节，Yu 式 (2.5) 的矩阵在充分大且可整除的次数 $H$ 有非零满行子式。
这里先固定 $J$ 和所有逼近对，再令 $H$ 趋于无穷，绝不需要满射起点对 $J$ 一致。

**同一子式的上下界。** 沿用 Yu 的行数 $M$、低权计数 $N_A(H)$、
$N_{\rm den}(H)$、行平均 $u=\bar w_H\le\theta$。
由引理 2.2，固定参数取 $H\to\infty$，

$$
\frac{\eta^2 M}{H N_A(H)}\to\frac{\eta^2}{2(m+1)}(B/A)^m,\qquad
\frac{N_{\rm den}(H)}M\to2(m+1)KA^m .
$$

前者乘 $(\log 2)/4$ 最终大于 2，后者小于 $\eta/2$。
只用命题 2.3 和命题 3.3 证明中的分母展开。两边误差之和（不含
对固定参数随 $H$ 消失的项）为

$$
O\left(\frac{\nu}{F}+\frac{1+Fm}{v_0}+
\frac K{w_0}+\frac{1+\nu+\log K}{\min_i w_i}\right)=o(t^2).
$$

确实 $v_0\ge(C\theta/B)^m$，$K/w_0\le(CB)^m$，
$\min w_i>w_0=B^{-m}$。命题 2.3 给出的 $\log|\Delta_H|/(MH)$
上界主项不超过 $\max(-3/2,-\nu(a-u))$。

算术侧不直接套用要求两类低权计数的命题 3.3。用式 (3.3) 的分母行展开，
令 $E(\lambda)=\sum b_i\lambda_i$。清分母后标签 $\lambda\ge\beta$
的行系数含 $10^{E(\lambda)-E(\beta)}$，因为截断对数的分母已经由
$D_H$ 清掉。标签重复的行列式为零；至多 $\eta M$ 个低权标签有
$w\cdot\lambda\le AH$。其他标签满足 $E(\lambda)\log10>(1-t^2)AH$，
而行扣除 $E(\beta)\log10\le w\cdot\beta$。故非零清分母行列式
的归一化对数至少为 $(1-t^2)a-u$。逆缩放的主项为 $-1+u$：
列扣除至多 1，行返还至少 $u-\theta/\min_i w_i$，另扣
$\log D_H/H\le4(\log2)Fm/v_0$。下界主项为 $-1+(1-t^2)a$。
它大于 $-1$，且与第二个解析上界之差至少为

$$
(1-t^2)a-1+\nu(a-\theta)
=3t^2-13t^3+12t^4+7t^5-t^6>2t^2 .
$$

因此即使计入两边误差也矛盾，得到 (5) 的排斥。注意分子侧未作任何假设。

## 4. 把好段加起来

固定 $\alpha<\beta<1$，取
$J=\lfloor c\sqrt{\log N}/\log\log N\rfloor$，其中 $c>0$ 足够小，
只依赖 $\beta$。新权重比满足

$$
R=O(m^3),\qquad m\log(3R)=O(J^2(\log J)^2)=O(c^2\log N),
\qquad \log(Rw_0)=O(J\log J)=o(\log N).
$$

从 $s_0=\lceil N^\beta\rceil$ 起，递推
$L_i=\lceil12s_i/J\rceil$，$s_{i+1}=s_i+L_i+r+1$，
只取 $s_{i+1}\le N$ 的完整段。因为 $r\le N^\alpha$，
相邻起点的对数差在 $[6/J,14/J]$，完整段数 $\gg_\beta J\log N$。

固定 $h,r$，以 $z_n=\{h10^n\pi\}$ 为圆上点。如果某段存在
$1\le l\le r$，使该段找不到 $l+1$ 个两两圆周距离至少
$10^{-l}/12$ 的点，称该段坏。则前 $L_i+1$ 个起点的连续
$l+1$ 点均不合格，按[多尺度估计第 2 节](pi-multiscale.md)的相邻有理点
拼接（在引用 Ridout 前停下）得到

$$
q=d h10^{s_i},\qquad 1\le d<10^l,\qquad
\|q\pi\|<10^{-L_i}/12 .
$$

不必对 $l$ 作并集估计，每个坏段任选一个见证。取最近整数为 $p$。
因 $\lceil\log q\rceil/(s_i\log10)=1+O(N^{\alpha-\beta})$，
可取 $b_i=s_i$ 满足 (5) 的整除比例，且 $L_i\log10\ge(8/J)\log q$。
首权重也大于 $Rw_0$。按起点递增贪心选坏段，每选一次删掉到该起点
$3R$ 倍以内的其余后续坏段。被选中的权重比大于 $R$，故不足 $m$ 个。
每次含自身至多删去 $1+J\log(3R)/6$ 个坏段。取 $c$ 足够小，
总删去数小于完整段的一半。此结论对每对 $h,r$ 一致，不要求它们共用好段。

每个好段由[多尺度估计第 3 节](pi-multiscale.md)的最远点选取和
Lagrange 插值贡献至少 $b_r$，合并得到 (1)。取 $h=r=1$ 时，
若段内所用各起点的接下来四位都各自相同，则每个相邻点对的距离
至多 $9\cdot10^{-4}$。更直接地，若从第 $s_i+1$ 到第 $s_{i+1}+3$
位都不变化，则该段所有点都在同一 $d/9$ 的 $10^{-4}$ 邻域，
不可能是好段。每次变化只被常数个扩展段计入，末尾越界至多损失一段。
故变化次数也有同阶下界。

## 5. 仍然缺什么

(2) 等价于平均相位的模至多 $1-\Omega_\alpha(T(N)/N)$。
这个上界仍然趋于 1。它限制了相位全部挤在一起的程度，却没有证明
能进入指定小弧。主文第 107 至 108 节的十位覆盖判据还远未达到。
