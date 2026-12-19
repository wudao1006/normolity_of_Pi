# π 的高频词：前 k 名之外还有多少次出现？

在 π 的前 $N$ 位小数里滑动一个长 $k$ 的窗口。看完所有数字后，可以挑出最常见的
$k$ 种词。**有多少个起点读到的词仍不在这张表里？**

记

$$
F(x)=\frac{(\log x)^{5/4}}{(\log\log x)^{3/4}}\qquad(x>e),
$$

其中 $\log$ 是自然对数。本文由 Darling 的定量预印本推出：

* **总逃离次数。** 有绝对常数 $c>0,X_0>e$，对所有整数底 $b\ge2$、整数
  $1\le k\le N$，只要 $N/k\ge X_0$，任取 $t\le k$ 种长 $k$ 的词，表外出现次数至少为
  $c(k+1-t)F(N/k)$。特别地，允许 $k=o(N)$，也允许每次重新选底和词表。
  若底数固定，再结合定性分离，则任意字长删去前 $k$ 名后仍有
  $\min\{(N-2k+1)_+,c'F(N)\}$ 次以上；这里 $x_+=\max(x,0)$。
* **第 $k+1$ 高频。** 固定 $b,k$ 后，按出现次数排序，第 $k+1$ 名也至少出现
  $\gg_{b,k}F(N)$ 次。第 4 节还给出随 $k$ 变化的界，比把总数均分给 $b^k-k$ 种词更强。
* **可以点名的词。** 二进制的 `01` 和 `10` 在前 $N$ 位中各出现 $\gg F(N)$ 次。
* **轨道不能过于集中。** 对每个固定底 $b$，极端区间差异度满足
  $N(1-D_N)\gg_b(\log N)^{9/4}/(\log\log N)^{3/4}$。这是对 $1-D_N$ 的下界，
  不表示 $D_N$ 趋于零。

以下先列明外部输入，再证明这四条。$\gg$ 表示左侧至少为右侧的一个正常数倍；
下标表示允许常数依赖的参数。无下标时常数是绝对的。

**另一个待复核的版本。** 若采用[双向换基的统一标记推导](pi-uniform-marking.md)，
总逃离、第 $k+1$ 高频和两个二进制词的渐近下界中，可把 $F(x)$ 提高到
$(\log x)^{3/2}/\log\log x$。本文保持原有证明，不依赖这一步。

## 1. 记号、出处与复核边界

小数位从 $0$ 起，区间左闭右开。记

$$
d_n=\lfloor b^{n+1}\pi\rfloor-b\lfloor b^n\pi\rfloor,\qquad
W_n(k)=d_n d_{n+1}\cdots d_{n+k-1}.
$$

只计完整落在前 $N$ 位中的词，允许重叠。写 $\mathcal A_b=\{0,\ldots,b-1\}$，对
$w\in\mathcal A_b^k$ 和词表 $\mathcal S\subseteq\mathcal A_b^k$ 定义

$$
\begin{aligned}
A_w(N)&=\#\{0\le n\le N-k:W_n(k)=w\},\\
E_b(N,k;\mathcal S)&=\#\{0\le n\le N-k:W_n(k)\notin\mathcal S\}\\
&=N-k+1-\sum_{w\in\mathcal S}A_w(N).
\end{aligned}
$$

把全部 $b^k$ 个次数（包括零）降序排列为 $A_{(1)}(N),\ldots,A_{(b^k)}(N)$。
并列时任意排。$b^k\ge k+1$，所以第 $k+1$ 名总有定义。

**外部输入。** Mick Darling，[*A Uniform Lower Bound for Digit Changes of π in Every Integer Base*](https://hexagonmath.org/abs/2612.03143v1)，
手稿署期 2026-12-16。[Hexagon v1 原文](https://hexagonmath.org/pdf/2612.03143v1)第 2 节定理 C
排除一组尺度分离的好逼近；第 5 节命题 3 和式 (8) 控制有例外的尺度数；
第 1、6 节定理 D 给出相邻变位数的统一下界，推论 4 包括两个二进制单数字。
本文的主要输入是**命题 3 和式 (8)**。仅从总变位次数多，不能推断数字没有在两位之间周期性交替。

这篇采用 OAI017 插值证明的定量改造，与[曲线周期一文](pi-curve-periods.md)中基于
Family 382 的 Darling 定理 A、B 是两篇论文、两种输入。不能把定性子空间定理的
例外阈值当成对变化指数一致的定量估计。[主文第 110–112 节](pi-normality-research.md)
也讨论过换基和坏尺度计数；本文直接引用 Darling 的公开定量结果。

**源码定位。** [Zenodo 25309332](https://doi.org/10.5281/zenodo.25309332) 收录手稿、复核说明和
`pi-exchange-lean-ebcafab.zip`。原文第 10、11 节列出的证明快照是
`ebcafabfddff246feddae47d693f0f80ad5c7ef1`；Zenodo 关联的
[GitHub 发布提交](https://github.com/DollhouseMCP/pi-exchange-complexity/tree/32ca4913ccfd96603b6c83b9509111036f181c5b)
是 `32ca4913ccfd96603b6c83b9509111036f181c5b`。下列入口全部固定到后者，声明在 `PiExchange` 命名空间：

* [参数与尺度](https://github.com/DollhouseMCP/pi-exchange-complexity/blob/32ca4913ccfd96603b6c83b9509111036f181c5b/PiExchangeComplexity/Scales.lean#L12-L19)、
  [例外逼近 `Exceptional`](https://github.com/DollhouseMCP/pi-exchange-complexity/blob/32ca4913ccfd96603b6c83b9509111036f181c5b/PiExchangeComplexity/Tuples.lean#L8-L12)、
  [标记 `Marked`](https://github.com/DollhouseMCP/pi-exchange-complexity/blob/32ca4913ccfd96603b6c83b9509111036f181c5b/PiExchangeComplexity/Marking.lean#L45-L47)。
* [定理 C 与 `piMarkingBound`](https://github.com/DollhouseMCP/pi-exchange-complexity/blob/32ca4913ccfd96603b6c83b9509111036f181c5b/PiExchangeComplexity/Conclusions.lean#L12-L31)、
  [式 (8) 的 `loss_bound`](https://github.com/DollhouseMCP/pi-exchange-complexity/blob/32ca4913ccfd96603b6c83b9509111036f181c5b/PiExchangeComplexity/Growth.lean#L50-L55)。
  [中间引理 `markingBound`](https://github.com/DollhouseMCP/pi-exchange-complexity/blob/32ca4913ccfd96603b6c83b9509111036f181c5b/PiExchangeComplexity/Marking.lean#L70-L78)
  以 `Exclusion` 为前提，公开入口 `piMarkingBound` 已传入 `tupleExclusion`，不再要求读者另作此假设。
* [变位的定义](https://github.com/DollhouseMCP/pi-exchange-complexity/blob/32ca4913ccfd96603b6c83b9509111036f181c5b/PiExchangeComplexity/DigitCounts.lean#L8-L16)、
  [函数 `F`](https://github.com/DollhouseMCP/pi-exchange-complexity/blob/32ca4913ccfd96603b6c83b9509111036f181c5b/PiExchangeComplexity/Optimize.lean#L8-L11)、
  [定理 D 和单数字推论](https://github.com/DollhouseMCP/pi-exchange-complexity/blob/32ca4913ccfd96603b6c83b9509111036f181c5b/PiExchangeComplexity/Conclusions.lean#L33-L55)。
  `theoremD` 是先取一个常数，再对充分大的 $N$ 同时遍历所有整数底 $b\ge2$。

**复核与归属。** 截至 2026-12-19，本文按预印本和公开源码引用，核对了上列定义、量词及证明入口。
归档压缩包的 SHA-256 为 `380261876e6aeeb317044c219abbc527bc5694605ef5f60574a8165380b54624`，
与 Zenodo 的 `SHA256SUMS` 一致。对包内 `PiExchangeComplexity/` 下的 21 个 Lean 文件
逐一计算 Git blob 标识，均与上述 GitHub 提交的同名文件一致。这不是对整个依赖树的核验，
也没有在本地重编 Lean 或重放作者的内核检查。下文从没有例外逼近的尺度排除短间距复制，
再推导变化字长的词表逃离、高频排序、两个有向变位和差异度界，都是本项目的纸笔推论，
不是原文列出的 Lean 定理，未做形式化，也不主张文献优先权。

## 2. 一个好尺度能保证什么？

### 2.1 原文的尺度计数

固定整数 $a\ge5$，令 $h=2^a$、$u=1/h$。固定整数底 $b\ge2$ 及实数
$0\le\delta\le1$。原文式 (4) 称 $(p,q)\in\mathbb Z\times\mathbb N$ 为例外，如果

$$
q=c b^n\ge2,\qquad n\ge0,\quad 1\le c\le q^\delta,\qquad
\left|\pi-\frac pq\right|\le q^{-(1+\delta+u)}, \tag{1}
$$

其中 $n,c$ 为整数。不要求 $p/q$ 已约分，也不要求 $c$ 与 $b$ 互素。
给定 $j\ge0$，记 $P=2^j$。若有这样的例外满足

$$
b^P\le q\le b^{3P}, \tag{2}
$$

则称 $j$ 为坏尺度。由命题 3 和式 (8)，任意有限范围内的坏尺度个数至多

$$
B(a)=100\cdot409600^2\,(a+6)^3 h^4. \tag{3}
$$

原文还把所有 $j<\ell$ 标记了，标记总数至多 $m\ell\le B(a)$。
我们只数满足 (1)、(2) 的那一部分，所以可直接用 (3)。这里每次计数都要共用同一组
$a,b,\delta$。以下统一取 $\delta=u$，不对不同间距另加例外集。

### 2.2 把相邻变位改成短间距复制

**引理 1。** 若 $j$ 不是坏尺度且 $j\ge a$，令 $r=P/h=2^{j-a}$。
在任意整数起点 $P\le n<2P$，任意整数间距 $1\le s\le r$，都有

$$
W_n(6r)\ne W_{n+s}(6r).
$$

**证明。** 若相等，两处移位后的小数部分在同一长度 $b^{-6r}$ 的半开区间内。
取

$$
q=b^n(b^s-1),\qquad
p=\lfloor b^{n+s}\pi\rfloor-\lfloor b^n\pi\rfloor .
$$

于是 $|q\pi-p|<b^{-6r}$。因 $n\ge P$ 且 $n+s\le 3P$，有 (2)。更重要的是

$$
1\le b^s-1\le b^r\le q^{1/h},\qquad q^{2/h}\le b^{6r}.
$$

故 $|\pi-p/q|<q^{-(1+2/h)}$，这正满足 $\delta=u$ 时的 (1)，矛盾。
这里间距虽可变，但余因子 $b^s-1$ 始终在同一预算之内。

### 2.3 一小段里至少有 k+1 种词

把 $[P,2P)$ 恰好切成 $h/8$ 个互不相交的长 $8r$ 的数字段，称为小段。

**引理 2。** 在引理 1 的每个小段中，对所有整数 $1\le k\le r$，
完整落在该段内的长 $k$ 词至少有 $k+1$ 种。

**证明。** 设小段从 $v$ 开始，$M=8r-k+1$。对每个 $0\le l\le k$，
只用**同一批**起点 $v,\ldots,v+M-1$ 数长 $l$ 的词，种数记为 $p_l$。
空词算一种。截掉末位给出满射，故 $1=p_0\le p_1\le\cdots\le p_k$。

若 $p_k\le k$，存在 $l<k$ 使 $p_l=p_{l+1}$。满射此时是双射：
在这批起点上，相同的长 $l$ 词必有相同的下一位。前 $k+1$ 个起点中必有
$v+i,v+j'$ 读出同一长 $l$ 词，其中 $0\le i<j'\le k$。
向右同步移动一步，两个长 $l$ 词仍相同；只要两起点都未离开这批位置，就能继续。
因此从这两处开始至少有 $M-j'$ 位逐位相同。若 $l=0$，双射直接说明所有起点
读出的第一位相同，结论也成立。

现在 $M-j'\ge8r-2k+1\ge6r+1$，而间距 $j'-i\le k\le r$，与引理 1 矛盾。
这一步用的是有限段内的确定延拓，不假设无限展开本身周期。

## 3. 变化字长的总逃离次数

**先给有限式。** 取任意整数 $R\ge1$，只选满足 $hR\le 2^j$ 且 $2^{j+1}\le N$
的尺度。这样 $r\ge R$，且整段数字都已读到。
由 (3) 和引理 2，前 $N$ 位里至少可取

$$
Q_a(N,R)=\frac h8
\left(\lfloor\log_2 N\rfloor-\lceil\log_2(hR)\rceil-B(a)\right)_+
\tag{4}
$$

个不相交的小段。每段长度至少 $8R$，并且**同一批段**对所有 $1\le k\le R$
都各含至少 $k+1$ 种长 $k$ 词。这里 $a$ 在整次计数中固定。

**优化参数。** 存在绝对常数 $c_0>0,X_0>e$，只要 $X=N/R\ge X_0$，
就可使

$$
Q_a(N,R)\ge c_0 F(N/R). \tag{5}
$$

确实，置 $J=\lfloor\log_2 X\rfloor$，取满足 $4B(a)\le J$ 的最大整数 $a\ge5$。
$X$ 充分大时这样的 $a$ 存在。由 $h^4\le J$ 知 $a=O(\log J)$。另一方面，

$$
J<4B(a+1)=64\cdot100\cdot409600^2\,(a+7)^3h^4,
$$

故 $h\gg J^{1/4}/(\log J)^{3/4}$。式 (4) 括号内至少为
$J-a-1-B(a)\ge J/2$，最后一步只要求 $J$ 充分大。因此
$Q_a(N,R)\gg hJ\gg F(X)$。整个选参只看 $N/R$，不看底数或词表。

**定理 1（总逃离）。** 对 $N/k\ge X_0$ 和任意含 $t\le k$ 种长 $k$ 词的表
$\mathcal S$，有

$$
\boxed{\displaystyle E_b(N,k;\mathcal S)\ge c_0(k+1-t)F(N/k).} \tag{6}
$$

证明：在 (5) 中取 $R=k$。每段至少有 $k+1-t$ 种表外词，每种在段内取一个起点。
不同段的起点不重合，故可以相加。段间允许反复使用同一个词，因为这里数的是**出现次数**。
对任意 $a\ge5$，把右边的 $c_0 F(N/k)$ 换为 $Q_a(N,k)$ 也成立。

特别地，选最常见的 $t$ 种词，便得到排序后的尾和

$$
N-k+1-\sum_{i=1}^t A_{(i)}(N)
=\sum_{i=t+1}^{b^k}A_{(i)}(N)
\ge c_0(k+1-t)F(N/k). \tag{7}
$$

例如固定 $0<\varepsilon<1$，若 $k\le N^{1-\varepsilon}$，则
$F(N/k)\gg_\varepsilon F(N)$。删去前 $k$ 名仍留下 $\gg_\varepsilon F(N)$ 次；
只删前 $\lfloor k/2\rfloor$ 名则至少留下 $\gg_\varepsilon kF(N)$ 次。
更接近 $N$ 的次线性字长也能用 (6)，但一般要保留 $F(N/k)$。

### 3.1 只看词的短前缀

当 $k$ 接近 $N$ 而词表很小时，(6) 的比值可能不够大。令 $M=N-k+1$ 为实际起点数。
任取整数 $1\le l\le k$，记 $\mathcal S_l$ 为表内词的长 $l$ 前缀集合，
$t_l=|\mathcal S_l|$。若 $t_l\le l$ 且 $(M+l-1)/l\ge X_0$，则

$$
E_b(N,k;\mathcal S)\ge E_b(M+l-1,l;\mathcal S_l)
\ge c_0(l+1-t_l)F\left(1+\frac{M-1}{l}\right).
$$

两边恰好使用同一批 $M$ 个起点；短前缀不在表内，长词也一定不在。第二步用 (6)。
仍对所有底数一致。例如 $1\le t\le k/2$ 时取 $l=2t$，只要 $M/t$ 充分大，
就有 $E_b(N,k;\mathcal S)\gg tF(M/t)$，即使 $k/N$ 趋于 $1$ 也适用。
对单个指定词，取 $l=1$ 即得至少 $c_0 F(M)$ 次不等于它。

### 3.2 固定底时，覆盖全部字长

这里**额外**使用[曲线周期一文第 4.3 节](pi-curve-periods.md)的定性分离，因而不再声称
起始阈值对底数一致。存在绝对常数 $c_1>0$，对每个固定 $b$，充分大的 $N$ 下，
同时对全部 $1\le k\le N$ 和 $t=|\mathcal S|\le k$ 有

$$
\boxed{\displaystyle E_b(N,k;\mathcal S)
\ge\min\{(N-k+1-t)_+,\ c_1 F(N)\}.} \tag{7a}
$$

* 若 $k\le\sqrt N$，则 $F(N/k)\ge 2^{-5/4}F(N)$，直接用 (6)。
* 若 $k>\sqrt N$，定性分离保证起点 $0,\ldots,3k$ 的长 $k$ 词两两不同，
  因为此时 $k$ 已统一超过只依赖 $b$ 的阈值。只取其中前 $\min(M,3k+1)$ 个起点，
  表内至多有 $t$ 个。若 $M\le3k+1$，得到 $(M-t)_+$；若 $M>3k+1$，
  则至少有 $3k+1-t\ge2k+1>\sqrt N$ 个表外起点，而 $F(N)=o(\sqrt N)$。

所以删去前 $k$ 名时可将 (7a) 的第一项写成 $(N-2k+1)_+$。
特别地，固定底下任意 $k=o(N)$ 都至少留下 $\gg F(N)$ 次。截断项不可随意去掉：
当 $M\le k$，所有见过的词本来就能列入一张至多 $k$ 种词的表。

## 4. 第 k+1 名究竟出现多少次？

取 $t=k$，由 (7) 和表外各词都不超过第 $k+1$ 名，立即有

$$
A_{(k+1)}(N)\ge \frac{c_0 F(N/k)}{b^k-k}\qquad(N/k\ge X_0). \tag{8}
$$

固定 $b,k$ 时这已给出 $\gg_{b,k}F(N)$。若 $k$ 也变化，可以利用相邻窗口只移动一位：
**从前 $k$ 名走到表外，跨界时遇到的表外词最多只有 $2bk$ 种。**

**定理 2（相邻窗口给出的排序界）。** 对任意整数 $R\ge k$ 且 $N/R\ge X_0$，

$$
\boxed{\displaystyle
A_{(k+1)}(N)\ge
\frac{c_0 F(N/R)}{2bk+(b^k-k)/(7R)}.} \tag{9}
$$

**证明。** 令 $\mathcal S$ 由前 $k$ 名组成，记 $T=A_{(k+1)}(N)$。按 (5) 取小段，
每段至少有一个表外起点。把这些段分成两类：

1. **表内外都有。** 只看完整落在该段内的长 $k$ 窗口。起点连续，所以必有两个相邻
   起点分居表内外。选其中的表外起点。它的词是由某个表内词删首位添末位，或删末位
   添首位所得。候选表外词至多 $2bk$ 种，每种总共至多出现 $T$ 次。各段选出的起点不同，
   故这类段至多 $2bkT$ 个。
2. **全部在表外。** 每段至少贡献 $8R-k+1\ge7R$ 个表外起点。全局表外起点至多
   $(b^k-k)T$ 个，故这类段至多 $(b^k-k)T/(7R)$ 个。

两类之和至少为 $c_0 F(N/R)$，得到 (9)。这里第二类不能省略：
某段可能根本没有前 $k$ 名，因而找不到跨界的一步。

例如取 $R=b^{k-1}$（因 $2^{k-1}\ge k$），得到绝对常数形式

$$
A_{(k+1)}(N)\gg \frac{F(N/b^{k-1})}{bk}
\qquad(N/b^{k-1}\ge X_0). \tag{10}
$$

因此固定 $0<\varepsilon<1$，当 $b^{k-1}\le N^{1-\varepsilon}$ 且 $N$ 充分大时，
$A_{(k+1)}(N)\gg_\varepsilon F(N)/(bk)$。固定底 $b$ 时，即使
$k$ 增长到 $1+(1-\varepsilon)\log_b N$，这个次数下界仍一致趋于无穷，因为
$F(N)/\log N\to\infty$。注意 (6) 的适用范围比这个逐词结论更宽。

**固定词的量词。** 固定 $b,k$。存在同一组 $k+1$ 种不同的词 $\mathcal T$ 和一列
$N_j\to\infty$，使

$$
\min_{w\in\mathcal T}A_w(N_j)\gg_{b,k} F(N_j).
$$

因为前 $k+1$ 名组成的集合只有有限多种可能，沿无穷子列可固定下来。特别地，至少
$k+1$ 种词各自无限次出现。单就这个种数而言，无理性已经足够：若无限次出现的长 $k$ 词
至多有 $k$ 种，删掉其余各词的最后一次出现及此前所有数字，尾部就只剩至多 $k$ 种词。
对尾部所有起点用引理 2 的确定延拓论证，一对相同的短词将永远同步，迫使展开最终周期。
这里增加的是**出现次数的量级和对变化字长的控制**，不是把无限复现的种数提高到超线性。
若预先指定一整张十位词表，见[哪些词表能被强制命中](pi-target-families.md)的充要判据。

## 5. 可以点名的二进制词

令 $V_b(N)=\#\{0\le n<N-1:d_n\ne d_{n+1}\}$。Darling 定理 D 给出
$V_b(N)\ge c_D F(N)$，其中 $c_D>0$ 和充分大的 $N$ 的阈值都不依赖底数。
在二进制中有两个精确等式：

$$
\begin{aligned}
A_{01}(N)+A_{10}(N)&=V_2(N),\\
A_{01}(N)-A_{10}(N)&=\sum_{n=0}^{N-2}(d_{n+1}-d_n)=d_{N-1}-d_0 .
\end{aligned}
$$

第二式的绝对值至多为 $1$，故

$$
\boxed{\displaystyle
\min(A_{01}(N),A_{10}(N))\ge \frac{V_2(N)-1}{2}\gg F(N).} \tag{11}
$$

这次是两个事先指定的词，对**每个**充分大的 $N$ 同时成立。原文推论 4 已计数
单个 `0` 和 `1`；式 (11) 是由定理 D 得到的有向变位推论。一般底数的相邻变位
有多种不同去向，不能照此把总数分给每一对指定数字。

### 5.1 一个预先指定的二进制区间

还能得到

$$
\min(A_{001},A_{100})+\min(A_{011},A_{110})\gg F(N).
$$

取 $R=2$。每个好小段中都至少有一处相距两位的数字不同，否则整段有周期 2，
违反引理 1。把这两个位置及中间一位读出，恰是上式四种词之一，所以四者总次数
$\gg F(N)$。另一方面，沿数字流分别数进出状态 `00` 与 `11` 的次数，
有 $|A_{001}-A_{100}|\le1$ 和 $|A_{011}-A_{110}|\le1$，故得到上式。
特别地，选择 `011` 和 `100` 可得

$$
\#\{0\le n<N:\{2^n\pi\}\in[3/8,5/8)\}\gg F(N).
$$

这是对 π 的指定区间命中下界，未证明两种三位词各自有此下界。对任意底的自由弧，
另见[多弧推导](pi-many-arcs.md)。

## 6. 距离最大差异度还有多远？

令 $y_n=\{b^n\pi\}$。按 Christopher Anderson 的预印本
[*A sharp lower bound for the gap from maximal discrepancy of radix orbits, with applications to π and log 2*](https://github.com/eldernos/MathematicsResearch/blob/6095145945ee934514d03f12cd804d9fd313f0d9/papers/public-2612/radix-discrepancy-gap/paper.pdf)
（2026-12-11，版本 1.0）第 1 节，取**极端区间差异度**

$$
D_N=\sup_{0\le a<c\le1}
\left|\frac{\#\{0\le n<N:y_n\in[a,c)\}}N-(c-a)\right|.
$$

它不是只取左端点为零的星差异度。该文定理 1 对固定底 $b$ 要求
$z=(b-1)x$ 满足：对每个 $\eta>0$，存在 $c_\eta>0$，对充分大的整数 $p$
和全部 $M\in\mathbb Z$，有 $|z-M/b^p|\ge c_\eta b^{-(1+\eta)p}$。
定理 2 对 π 等数得到 $N(1-D_N)/(\log N)^2\to\infty$。下面沿用其第 3 页的
圆弧计数恒等式，改用 (6) 给 π 一个更具体的速率，不需要把该文的渐近结论当作输入。

**定理 3。** 对每个整数 $k\ge2$ 且 $N/k\ge X_0$，

$$
N(1-D_N)\ge
\min\left\{Nb^{-k},\ c_0(k-1)F(N/k)\right\}. \tag{12}
$$

**证明。** 把 $[0,1)$ 看作圆周，允许左闭右开的弧 $I$ 跨过 $0$。
记 $M_N(I)=\#\{0\le n<N:y_n\notin I\}$，弧长为 $|I|$。取补弧会把
“落入比例减弧长”的符号反转，因此对普通区间取绝对值上确界，等于对所有圆弧
取有符号的上确界。于是

$$
N(1-D_N)=\inf_I\big(N|I|+M_N(I)\big).
$$

若 $|I|>b^{-k}$，第一项已超过 $Nb^{-k}$。否则，将圆周等分为 $b^k$ 个
长 $b^{-k}$ 的半开区间，$I$ 至多碰到两个，即使跨过 $0$ 也一样。
每个等分区间对应一个长 $k$ 词：$y_n$ 所在区间的编号是
$\lfloor b^k y_n\rfloor$，恰为 $W_n(k)$ 按 $b$ 进制读成的整数（保留前导零）。
取碰到的至多两个词作表。表外的每个起点一定在弧外，故

$$
M_N(I)\ge E_b(N,k;\mathcal S)\ge c_0(k-1)F(N/k).
$$

左边数 $N$ 个轨道点，右边只用了 $0\le n\le N-k$，少算末尾不影响下界。
对所有弧取下确界即得 (12)。

固定底 $b$，取 $k=\lfloor(\log_b N)/2\rfloor$。充分大时 $k\ge2$，
$Nb^{-k}\ge\sqrt N$，$k-1\asymp_b\log N$，且
$\log(N/k)\sim\log N$，从而 $F(N/k)\sim F(N)$。因 $(\log N)F(N)=o(\sqrt N)$，
式 (12) 给出本项目的加强：

$$
\boxed{\displaystyle
N(1-D_N)\gg_b\frac{(\log N)^{9/4}}{(\log\log N)^{3/4}}.} \tag{13}
$$

除以 $(\log N)^2$ 后，余下的 $(\log N)^{1/4}/(\log\log N)^{3/4}$ 确实趋于无穷。
这个与 Anderson 的比较只针对 π；本文没有为其定理 1 的全部输入证明相同速率。

## 7. 结论的边界

* (6) 数的是表外**起点**，不是表外**词种**。它允许许多起点反复读到同一个词。
  (9) 中前 $k+1$ 名可以随 $N$ 改变；固定子列上的下界不能直接换成同一批词在所有
  充分大前缀上的下界。
* (11) 没有点名二进制的 `00`、`11`。上述论证也没有证明任意指定十进制数字无限次
  出现、任意指定十进制词必出现，或任何指定词具有正的下极限频率。
* (13) 的右侧是 $o(N)$，仍允许 $D_N\to1$。它限制轨道集中在很短一段弧里的程度，
  不能推出轨道命中每个指定区间，更不是 π 正规性的证明。
* (4) 是带参数的有限下界，取正部后可能为零。预印本对单数字变位给出的数值阈值
  不能直接移用到本文各式，也不能据此给出十进制十位词集齐的位置。
