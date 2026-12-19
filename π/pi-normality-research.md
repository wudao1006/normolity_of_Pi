# π 的正规性：一次可核查的深入尝试

**关于固定十位问题的补注：** [公开扫描记录及其推论](pi-coverage-records.md)已给出 π 小数部分的十位全覆盖结果。本稿中尚未完成的是不靠大规模扫描的理论证明，以及不限制长度的全覆盖问题。

## 1. 把问题改写成动力系统

只考虑 π 的小数部分。设十进制数字串 `s` 的长度为 `k`，把它看作整数
`a`（允许前导零），并定义区间

\[
I_s=\left[\frac{a}{10^k},\frac{a+1}{10^k}\right).
\]

`s` 从 π 的小数点后第 `n+1` 位开始出现，当且仅当

\[
\{10^n\pi\}\in I_s.
\]

因此有三个逐渐增强的问题：

1. π 是否包含每个有限数字串？等价于轨道
   \(\{10^n\pi\}\) 在 \([0,1)\) 中稠密。
2. π 是否十进制正规？等价于该轨道均匀分布。
3. π 的数字是否还满足独立随机序列的更强统计规律？这比正规性更强。

原始问题只需要第 1 项，未必需要完整正规性，但第 1 项目前也没有证明。

## 2. 无条件结果一：数字块复杂度至少线性增长

令 \(p_\pi(k)\) 表示 π 的十进制展开中出现过的不同 `k` 位块数量。
Morse-Hedlund 定理说明：如果某个无限单词满足

\[
p(k)\le k
\]

对某个 `k` 成立，那么它最终周期循环。π 是无理数，其十进制展开不会最终
周期循环，所以

\[
\boxed{p_\pi(k)\ge k+1\qquad(k\ge1).}
\]

这是严格结论，但距离“所有 \(10^k\) 种块都出现”仍然极远。

## 3. 无条件结果二：固定数字块不能重复得过分长

Zeilberger 和 Zudilin 给出的可靠上界是

\[
\mu(\pi)\le M=7.103205334137\ldots,
\]

其中 \(\mu(\pi)\) 是 π 的无理数度。

固定一个长度为 `l` 的数字块 `W`。假设在前 `n` 位之后，`W` 连续重复
了 \(r_n\) 次。构造有理数 \(y_n\)：它的前 `n` 位与 π 相同，之后永远
周期重复 `W`。那么 π 和 \(y_n\) 至少共享前 \(n+r_nl\) 位，因此

\[
|\pi-y_n|\le 10^{-(n+r_nl)}.
\]

另一方面，\(y_n\) 的分母可以取为不超过

\[
10^n(10^l-1)<10^{n+l}.
\]

由无理数度的定义，对任意 \(\varepsilon>0\)，充分大的分母满足

\[
|\pi-p/q|\ge q^{-(M+\varepsilon)}.
\]

合并两边可得，对于固定 `W` 的、起点不断趋向无穷的重复段，

\[
n+r_nl\le (M+\varepsilon)(n+l),
\]

从而

\[
\boxed{\limsup_{n\to\infty}\frac{r_nl}{n}
\le M-1=6.103205334137\ldots.}
\]

特别地，任何单个数字的连续游程长度 `L`，相对于其前面已有的 `n` 位，
都不能无穷多次超过约 \(6.1032n\)。这个结论很弱，但它确实排除了极端的
超长周期结构，而且是无条件的。

前一千万位的最长同数字游程只有 `3333333`，从第 710,100 位开始；上述
定理在这个位置只会给出约 433 万位的宽松上限，所以计算结果远未接近理论
边界。

## 4. 无条件结果三：所有数字串都会出现在某个 2^m π 中

Furstenberg 的拓扑动力系统定理有如下推论：若整数 `a,b` 乘法独立，即不
存在正整数 `u,v` 使 \(a^u=b^v\)，且 `x` 是无理数，那么

\[
\{a^n b^m x\bmod1:n,m\ge0\}
\]

在 \([0,1)\) 中稠密。

取 \(a=10\)、\(b=2\)、\(x=\pi\)。因为 10 和 2 乘法独立，得到

\[
\{10^n2^m\pi\bmod1:n,m\ge0\}
\]

稠密。因此对任意有限十进制串 `s`，总存在 `m,n`，使

\[
\{10^n(2^m\pi)\}\in I_s.
\]

也就是说：

\[
\boxed{\text{每个有限十进制串，都出现在某个 }2^m\pi\text{ 的十进制展开中。}}
\]

把轨道起点替换成 \(10^N2^M\pi\) 后仍然是无理数，所以还能令 `m,n`
同时任意大；因此这样的出现有无穷多组位置和倍数。

这与原问题只差一个关键限制：原问题要求 `m=0`。Furstenberg 定理允许
`m` 自由变化，目前没有办法把二维稠密轨道压到对角线或固定直线 `m=0`。

### 4.1 尝试把 `m` 固定为零，为什么失败

记 π 的十进制轨道闭包为

\[
E_\pi=\overline{\{10^n\pi\bmod1:n\ge0\}}.
\]

它是闭集，并在乘 10 映射下不变。若能额外证明

\[
2E_\pi\subseteq E_\pi,
\]

那么它就同时在乘 10 和乘 2 下不变。Furstenberg 定理加上 π 的无理性会立刻
推出 \(E_\pi=[0,1)\)，从而证明 π 包含所有有限十进制串。因此一个非常具体
的充分条件是：

\[
\boxed{\text{证明 π 的十进制轨道闭包在乘 2 后仍留在自身中。}}
\]

事实上还可以只检查一个点。若

\[
\{2\pi\}\in E_\pi,
\]

那么对任意 \(y=\lim_j\{10^{n_j}\pi\}\in E_\pi\)，由连续性和映射可交换性，

\[
\{2y\}=\lim_j\{10^{n_j}(2\pi)\}\in E_\pi.
\]

所以 \(2E_\pi\subseteq E_\pi\)，再用 Furstenberg 定理即可。因此对无理数 π，
下面两件事等价：

\[
\boxed{
\begin{aligned}
&\text{π 包含每个有限十进制串};\\
&\liminf_{n\to\infty}\|(10^n-2)\pi\|=0.
\end{aligned}}
\]

这里 \(\|x\|\) 表示 `x` 到最近整数的距离。正向蕴含来自轨道稠密，反向蕴含
来自上述乘 2 不变性和 Furstenberg 定理。这把“所有数字串”压缩成了一个
单一的丢番图逼近目标，但目前仍不知道怎样证明该下极限为零。

本地生成前 3500 万位后，找到了

\[
n=32{,}911{,}428,
\]

此时 π 从下一位开始出现 `283185307`，与
\(\{2\pi\}=0.283185307179\ldots\) 的前九位相同。因此已经计算验证

\[
\|(10^{32{,}911{,}428}-2)\pi\|<10^{-9}.
\]

这只是一个有限的九位近似，不能证明下极限为零，但它直接对应上述等价判据，
比一般的数字频率统计更贴近需要证明的命题。

逐级搜索 \(\{2\pi\}\) 的前缀得到：

| 前缀长度 | 前缀 | 在 π 中首次出现的位置 |
| ---: | --- | ---: |
| 1 | `2` | 6 |
| 2 | `28` | 33 |
| 3 | `283` | 1,090 |
| 4 | `2831` | 12,596 |
| 5 | `28318` | 12,596 |
| 6 | `283185` | 482,884 |
| 7 | `2831853` | 19,477,250 |
| 8 | `28318530` | 32,911,429 |
| 9 | `283185307` | 32,911,429 |

十位前缀 `2831853071` 在公开搜索库的前 20 亿位中尚未出现。随机模型下其
首次出现位置的期望约为 \(10^{10}\)，在前 20 亿位内仍未出现的概率约为
\(e^{-0.2}\approx81.9\%\)，所以这同样不构成异常。

这个下极限并不是所有无理数甚至所有超越数都自动满足的。考虑刘维尔型数

\[
x=\sum_{j=1}^{\infty}10^{-j!}.
\]

它的十进制数字只含 `0` 和 `1`，且是超越数。所有 \(\{10^nx\}\) 的极限点
仍只含 `0/1`，因而都不超过 \(0.111\ldots=1/9\)。但 \(2x\) 的小数数字只含
`0/2`，并且 \(\{2x\}>1/5\)。所以 \(\{2x\}\notin E_x\)，相应的单点回归
下极限不会为零。这给出了“无理性或超越性本身不足”的显式反例。

但利用映射可交换性只能得到

\[
2E_\pi
=\overline{\{10^n(2\pi)\bmod1:n\ge0\}}
=E_{2\pi},
\]

没有理由自动满足 \(E_{2\pi}\subseteq E_\pi\)。对一般无理数这项包含关系是
错误的，必须使用 π 的特殊算术结构，而现有的 π 公式没有提供这种轨道闭包
关系。

另一个诱人的论证是：Furstenberg 已证明

\[
\overline{\bigcup_{m\ge0}2^mE_\pi}=[0,1),
\]

能否由鸽巢原理或 Baire 定理推出某个固定 \(2^mE_\pi\) 已经等于整个区间？
不能。可数个无处稠密闭集的并完全可以是稠密集；稠密不等于覆盖，所以
Baire 定理在这里不给出所需结论。

测度平均也有相同缺口。设 \(\mu\) 是 π 的十进制经验测度的一个极限点，
它在乘 10 下不变。再平均

\[
\nu_M=\frac1M\sum_{m=0}^{M-1}(\times2^m)_*\mu.
\]

\(\nu_M\) 的极限点会同时在乘 10 和乘 2 下不变。但即使最终证明这个平均
测度是 Lebesgue 测度，也不能反推出最初的 \(\mu\) 已经是 Lebesgue 测度。
平均后的均匀性可能来自不同的非均匀测度互相补偿。

不过，测度刚性给出了一个可用的充分条件。设 π 和 \(2\pi\) 在十进制移位
下的经验测度都收敛到同一个测度 \(\mu\)，即对每个连续函数 `f`，

\[
\lim_{N\to\infty}\frac1N\sum_{n<N}f(10^n\pi)
=
\lim_{N\to\infty}\frac1N\sum_{n<N}f(10^n2\pi)
=\int f\,d\mu.
\]

那么 \(\mu\) 不仅在乘 10 下不变，也在乘 2 下不变。如果再能证明 \(\mu\)
遍历且对乘 10 映射具有正熵，Rudolph-Johnson 型测度刚性定理会推出

\[
\mu=\text{Lebesgue 测度},
\]

也就证明 π 十进制正规。于是正规性有一个比直接处理所有 Weyl 和更结构化的
充分条件：

\[
\boxed{\text{π 与 }2\pi\text{ 具有同一遍历正熵十进制极限测度。}}
\]

目前“极限测度存在”“两者相同”“正熵”三项都没有对 π 证明。

## 5. BBP 路线：十六进制下的具体未解递推

Bailey 和 Crandall 从 BBP 公式得到与 π 对应的递推

\[
x_0=0,
\]

\[
x_n=\left\{16x_{n-1}+
\frac{120n^2-89n+16}
{512n^4-1024n^3+712n^2-206n+21}\right\}.
\]

扰动项也可写成标准 BBP 部分分式

\[
\frac4{8n-7}-\frac2{8n-4}-\frac1{8n-3}-\frac1{8n-2}
=\frac{15}{64n^2}+O(n^{-3}).
\]

如果能证明 \((x_n)\) 均匀分布，就能证明 π 在十六进制下正规，从而也在
二进制下正规。Bailey-Crandall 的 Hypothesis A 猜测：这种有理函数扰动
产生的轨道，要么具有有限吸引子，要么均匀分布。π 的无理性排除了有限
吸引子，于是该猜测一旦对上述具体递推成立，就得到十六进制正规性。

真正的障碍是：扰动趋于零只能保证任何轨道极限测度在映射
\(T(x)=16x\bmod1\) 下不变。这个映射除 Lebesgue 均匀测度和有限周期测度
之外，还有大量无限支撑的奇异不变测度。必须利用扰动项的特殊有理函数
结构排除这些测度，目前没有已知方法。

Lagarias 指出，若允许一般的趋零扰动，类似的“有限吸引子或均匀分布”
二分法并不成立；所以证明不能只依靠动力系统外形，全部难点都落在这个
特定有理函数的算术结构上。

此外，即使这条路线成功，也只得到基数 16、2、4、8 等乘法相关基数下的
正规性，并不能推出十进制正规性。基数 2 和 10 乘法独立，存在二进制正规
但十进制不正规的数。

## 6. 十进制 Weyl 路线的准确缺失引理

由 Weyl 判别法，π 十进制正规等价于：对每个非零整数 `h`，

\[
S_h(N)=\sum_{n=0}^{N-1}e^{2\pi i h10^n\pi}=o(N).
\]

平凡估计只有 \(|S_h(N)|\le N\)。只要能证明任意固定 \(\delta>0\) 下的

\[
|S_h(N)|=O_h(N^{1-\delta}),
\]

就足以解决问题，但目前连任何能趋于零的平均消去都无法对特定点 π 建立。

对几乎所有实数 `x`，概率论和遍历论能够证明对应指数和有消去；这些证明
会丢弃一个零测集，却无法确认 π 不在该零测集中。

## 7. 为什么超越性几乎帮不上忙

假设某个数字（例如 `9`）从未出现。所有只使用其余九个数字的实数组成一个
不可数集合，而代数数只有可数多个，所以其中仍有不可数多个超越数。更一般
地，避免任意固定有限数字块的数也形成不可数集合，其中包含大量超越数。

因此“π 是超越数”与“π 不会漏掉某个数字块”之间没有逻辑桥梁。无理性只
排除最终周期；无理数度只排除过强的有理逼近；两者都不能给出正确的数字频率。

这里甚至不能指望把 π 的无理数度上界改进到最优值 2 后解决问题。考虑
只允许十进制数字 0/1 的自相似 Cantor 集

\[
C_{01}=\left\{\sum_{n\ge1}\frac{\varepsilon_n}{10^n}:
\varepsilon_n\in\{0,1\}\right\}.
\]

自相似测度的丢番图“极值性”定理说明，对这个 Cantor 集的自然 Bernoulli
测度几乎处处都有

\[
\mu(x)=2.
\]

但这些数全部永久缺少数字 2 到 9，也缺少绝大多数有限数字串。因此

\[
\boxed{\mu(x)=2\ \text{本身也完全不能推出数字稠密性。}}
\]

这比第 4 节的 Liouville 型反例更强：失败并不是因为反例拥有异常好的有理
逼近；即使无理数度已经和几乎所有实数一样最优，十进制轨道仍可落在一个
很小的 Cantor 集中。

## 8. 三千五百万位计算实验

`pi-normality-probe.js` 使用 Chudnovsky 公式和大整数生成 π，并分析前
3500 万位。结果包括：

- 单数字最大偏差约为 \(1.21\sigma\)；
- 相邻数字相关系数为 `0.000189`；
- 所有六位数字串均已出现；
- 最少的六位串 `909718` 出现 8 次，最多的 `873649` 出现 67 次，期望约
  35 次；考虑一百万重比较后没有形成可信异常；
- 最长同数字游程为九个连续的 `7`，从第 24,658,601 位开始；
- \(\{2\pi\}\) 的九位前缀 `283185307` 从第 32,911,429 位开始出现。

没有发现可延续为反证的异常。公开研究已经对至少 22.4 万亿位十进制数字
做过更大规模的短块统计，同样与正规性假设一致。

运行方法：

```powershell
node .\pi-normality-probe.js 35000000
```

## 9. 被排除的连分数模运算方案

取 π 的连分数收敛分数 \(p_j/q_j\)。它满足

\[
\left|\pi-\frac{p_j}{q_j}\right|<\frac1{q_j^2}.
\]

对任意整数 `n`，把目标回归量拆成两部分：

\[
\begin{aligned}
\|(10^n-2)\pi\|
&\le
\left\|(10^n-2)\frac{p_j}{q_j}\right\|
+(10^n-2)\left|\pi-\frac{p_j}{q_j}\right|\\
&<
\frac{|(10^n-2)p_j\bmod q_j|_*}{q_j}
+\frac{10^n}{q_j^2}.
\end{aligned}
\]

这里 \(|r\bmod q|_*\) 表示 `r` 到最近的 `q` 的整数倍的距离。

固定 \(\varepsilon>0\)，只考虑

\[
1\le n\le(2-\varepsilon)\log_{10}q_j.
\]

那么第二项自动满足

\[
\frac{10^n}{q_j^2}\le q_j^{-\varepsilon}\longrightarrow0.
\]

表面上看，似乎只剩一个纯有限模运算问题：证明对无限多个 π 的收敛分母
\(q_j\)，在最开始的约 \(2\log_{10}q_j\) 个幂中，至少有一个满足

\[
\frac{|(10^n-2)p_j\bmod q_j|_*}{q_j}\longrightarrow0.
\]

一旦这个模回归条件成立，当然就有

\[
\liminf_n\|(10^n-2)\pi\|=0,
\]

再由第 4 节的 Furstenberg 归约，π 就包含每个有限十进制串。

但进一步检查表明，这不是一个独立的新结构。对任何固定 `n`，当
\(p_j/q_j\to\pi\) 时，

\[
\left\|(10^n-2)\frac{p_j}{q_j}\right\|
\longrightarrow
\|(10^n-2)\pi\|.
\]

因此所谓“模回归”只是把原来的实数回归量编码进越来越大的分母。随着
\(q_j\) 增大，允许检查的 `n` 范围逐渐扩大；模运算纪录只会在原序列
\(\|(10^n-2)\pi\|\) 出现新纪录时改善。它并没有把 π 的未知数字行为变成
一个可独立控制的模幂问题。

我用前 1500 个连分数收敛分数验证了这一点：模回归值会长时间精确停留在
同一个旧 `n` 产生的纪录上，而不是像独立随机剩余那样随分母自动改善。
所以这条路线是循环论证，不能作为证明方案，已从有效路线中排除。

## 10. 十进制 Machin 型 BBP 路线已被严格排除

Borwein、Borwein 和 Galway 对一大类最自然的 BBP 公式给出了不可能性
定理。对不是完全幂的整数 `b>2`，他们把 `b` 进制 Machin 型 BBP
反正切公式定义为有限的有理线性组合

\[
\operatorname{Im}\log(1-i b^{-m})=-\arctan(b^{-m}).
\]

他们的定理 7 证明：

\[
\boxed{\text{当 }b>2\text{ 时，π 不存在这种 }b\text{ 进制 Machin 型 BBP 公式。}}
\]

特别取 `b=10`，得到 π 不存在十进制 Machin 型 BBP 反正切公式。这不是
“暂时没有搜到”，而是严格的不可能性结果。

证明的核心很清楚。若存在公式，清除有理系数的分母后会有

\[
\pi=\frac1n\sum_{m=1}^{M}n_m\operatorname{Im}\log(b^m-i),
\qquad n_M\ne0.
\]

于是 Gaussian 整数中必有

\[
\prod_{m=1}^{M}(b^m-i)^{n_m}\in\mathbb Q^\times.
\]

Bang-Zsigmondy 定理保证 \(b^{4M}-1\) 有一个原始素因子。它在
\(\mathbb Z[i]\) 中分裂后，恰有一个 Gaussian 素因子出现在最高层
\(b^M-i\) 中，却不会出现在任何较低层 \(b^m-i\) 中；因此上式左边
对这个素因子的赋值非零，而任何有理数的相应“斜赋值”为零，矛盾。

这个结论封死了“把传统 Machin 反正切恒等式改造成十进制逐位公式”的
最直接方案，但它**没有**排除所有可能的十进制 BBP 公式。一般 BBP 公式

\[
\sum_{k\ge0}\frac{p(k)}{q(k)}10^{-k}
\]

是否能表示 π，仍无完整的不可能性定理；目前也没有已知的此类公式。

## 11. 两条新的递推路线为何仍未越过原问题

### 11.1 十进制 spigot / 线性分式递推

Gibbons 从 π 的广义连分式构造了严格的无界 spigot 算法。它把 π 写成
一串整数系数线性分式变换的无限复合；当前矩阵把一个已证明包含剩余值的
区间映到一个小区间。当这个小区间完全落入同一个十进制单位格时，就输出
下一位，再左乘

\[
\begin{pmatrix}10&-10d\\0&1\end{pmatrix}
\]

去掉已经输出的数字 `d`。

这给出了真正与十进制相容、无需预先指定长度的精确递推，但它仍不能提供
数字块分布。输出 `n` 位之后，递推所夹住的量正是

\[
\{10^n\pi\}.
\]

所以证明某个块以后会输出，仍然就是证明这个重标度区间进入对应的十进制
柱集。矩阵算法把 π 的数值定义转换成可靠的顺序输出器，却没有产生一个
可以独立证明混合或遍历的紧致自治系统。它适合计算，不是正规性证明。

### 11.2 非稀疏的“普遍稠密”乘数

Katz 对 Furstenberg 定理的推广说明：若两个整数序列的相邻项比都趋于
`1`，再乘一个任意无界整数序列，则三参数乘法轨道对每个无理数都稠密。
Hardy-Littlewood 的定理也说明非恒定整系数多项式值是普遍稠密乘数。

这些定理依靠的正是“非稀疏性”，不能用于 \(10^n\)。事实上

\[
\{(10^n-2)x\}=\{10^nx-2x\}
\]

只是 \(\{10^nx\}\) 的固定平移，所以序列 \(10^n-2\) 对某个无理数是否
稠密，与该数的十进制移位轨道是否稠密完全等价。只含 `0/1` 且避开某个
数字块的显式无理数立即给出反例。因此，不能用普遍稠密序列的定理绕过
这个特定的稀疏轨道。

### 11.3 用 Euler 指数化也只会换坐标

令

\[
z=e^{2\pi^2 i}.
\]

第 4 节的单点回归条件等价于

\[
\liminf_n\|(10^n-2)\pi\|=0
\quad\Longleftrightarrow\quad
z^{10^{n_j}}\longrightarrow z^2
\]

对某个子序列成立。这把问题写成单位圆上映射 \(w\mapsto w^{10}\) 的
回归问题，但仍是同一条轨道。更糟的是，现有 Lindemann-Weierstrass 或
Gelfond-Schneider 定理不能控制 \(e^{2\pi^2 i}\)：指数不是非零代数数，
所以常用的指数超越性定理在这里没有入口。Euler 恒等式没有把问题降到
已知的代数数幂分布。

### 11.4 缺数字分母只给出“多项相加”的回归

Iyer 在 2025 年证明，可以用分母在 `b` 进制中只含 `0/1` 的有理数对任意
实数作非平凡逼近。取 `b=10`、目标数为 π，可得到某些

\[
q=\sum_j\varepsilon_j10^j,qquad \varepsilon_j\in\{0,1\},
\]

使 \(\|q\pi\|\) 很小。换成十进制轨道语言，就是

\[
\left\|\sum_j\varepsilon_j(10^j\pi)\right\|\longrightarrow0.
\]

这是许多个轨道点的**加法回归**，而第 4 节需要的是单个轨道点满足
\(10^n\pi\to2\pi\)。该定理不控制 `q` 中数字 `1` 的个数，也没有把
多项和拆成某一项的机制；即使增长中的和集包含零，也不能推出
\(2\pi\in E_\pi\)。因此它提供了新的加法结构，但没有跨过“多项和到
单条轨道”的缺口。

## 12. 本次尝试得到的无限十进制 Machin 展开

有限的十进制 Machin 型 BBP 公式虽然被第 10 节排除，但可以构造一个
不读取 π 小数位、完全由有理数递推产生的**无限**十进制 Machin 展开。
这里不主张文献优先权，只把它作为本次研究中得到并已核查的候选结构。

令初始余角的正切为

\[
r_0=1=\tan(\pi/4).
\]

依次处理 `m=1,2,3,...`。在第 `m` 层令 \(u_m=10^{-m}\)，只要当前
\(r\ge u_m\)，就执行

\[
r\longmapsto \frac{r-u_m}{1+r u_m}
\]

并把计数器 \(c_m\) 加一；当 \(r<u_m\) 时进入下一层。由于正切减法公式，
每次更新都精确地从当前余角中减去 \(\arctan(10^{-m})\)。所有状态始终
是有理数，所以这个算法不需要预先知道 π 的任何数字。

第 `m` 层结束后余角小于 \(\arctan(10^{-m})\)，故余角趋于零，得到严格
恒等式

\[
\boxed{
\frac{\pi}{4}=\sum_{m=1}^{\infty}c_m\arctan(10^{-m}).
}
\]

而且系数真的都是十进制数字。记 \(\alpha_m=\arctan(10^{-m})\)。进入
第 `m` 层时，余角小于 \(\alpha_{m-1}\)，并且

\[
\alpha_{m-1}=\arctan(10\cdot10^{-m})
<10\arctan(10^{-m})=10\alpha_m.
\]

因此一层最多减去 9 次，即

\[
\boxed{c_m\in\{0,1,\ldots,9\}.}
\]

前 35 个系数为

```text
78772026480165814563681903765771805
```

精确有理递推的复现实现在 `pi-decimal-machin.js`：

```powershell
node .\pi-decimal-machin.js 35
```

把反正切展开后还得到一个真正以 10 的幂组织的双重级数：

\[
\frac{\pi}{4}
=\sum_{m\ge1}c_m\sum_{k\ge0}
\frac{(-1)^k}{2k+1}10^{-(2k+1)m}.
\]

这个构造比普通 spigot 多了一点新结构。若令 \(\theta_m\) 为第 `m` 层结束
后的余角，并令 \(x_m=\theta_m/\alpha_m\in[0,1)\)，则

\[
c_{m+1}=\left\lfloor\beta_{m+1}x_m\right\rfloor,
\qquad
x_{m+1}=\{\beta_{m+1}x_m\},
\]

其中

\[
\beta_{m+1}=\frac{\alpha_m}{\alpha_{m+1}}
=10+O(10^{-2m}).
\]

所以它是一个以指数速度逼近十进制移位的非自治动力系统，而不是逐位扫描
π。不过目前仍缺少关键定理：趋近于 10 的乘数本身不能保证单条轨道稠密；
必须利用这里特定的反正切比值，证明该有理 Möbius 递推具有足够的混合性。
此外，\(c_m\) 是新展开的系数，不是 π 的普通十进制数字；即使先证明
\((c_m)\) 正规，还需要控制反正切高次项造成的跨尺度进位，才能转回原问题。

这条路线目前没有循环使用 π 的十进制展开，因而保留为有效候选，而不是
已经完成的证明。

### 12.1 特殊系数序列的零段不能超过二次长度

上述 π 对应的系数序列还能得到一个无条件的间隙界。第 `n` 层结束后的
有理正切可以写成 \(r_n=p_n/q_n>0\)，其中 `p_n,q_n` 互素。未约分的
Gaussian 整数表示为

\[
Z_n=(1+i)\prod_{m=1}^{n}(10^m-i)^{c_m}=A_n+iB_n,
\qquad r_n=\frac{B_n}{A_n}.
\]

若

\[
c_{n+1}=c_{n+2}=\cdots=c_{n+L}=0,
\]

那么这 `L` 层没有执行任何角度扣除，所以同一个余量必须满足

\[
0<r_n<10^{-(n+L)}.
\]

由 \(p_n\ge1\) 得 \(q_n>10^{n+L}\)。另一方面，\(q_n\le|Z_n|\)，且
\(c_m\le9\)，所以

\[
\begin{aligned}
\log_{10}q_n
&\le \frac12\log_{10}2
+\frac12\sum_{m=1}^{n}c_m\log_{10}(10^{2m}+1)\\
&<\frac92 n(n+1)+0.18.
\end{aligned}
\]

合并即得

\[
\boxed{L<\frac92n^2+\frac72n+0.18.}
\]

这里 \(r_n\ne0\) 使用了第 10 节的有限十进制 Machin 公式不可能性；若
某一步余角变成零，系数从此全零，就会得到被排除的有限公式。

这个二次界远不足以推出系数正规，更不能直接推出 π 的普通十进制正规；
但它是该新展开第一个不依赖数值实验的复杂性约束。

尝试用 Bang-Zsigmondy 原始素因子把这个二次界压成线性也遇到方向性的
障碍。最高层 \(10^m-i\) 的原始 Gaussian 素因子确实不会被较低层或其
共轭因子完全约掉，因此它能给约分后 \(q_n\) 的**下界**。然而上面的零段
证明需要的是 \(q_n\) 的**上界**；现有乘积范数给出
\(\log q_n=O(n^2)\)，而原始素因子只会证明分母不能太小，无法把这个
上界降为 \(O(n)\)。所以同一套 Zsigmondy 赋值论证不能产生线性间隙界。

### 12.2 渐近十进制动力外形本身仍然不够

对 `m>=1`，前述非自治乘数满足

\[
9<\beta_{m+1}=\frac{\arctan(10^{-m})}
{\arctan(10^{-(m+1)})}<10.
\]

右侧来自 \(\arctan x/x\) 严格递减；左侧可令
\(u=10^{-(m+1)}\le10^{-2}\)，再用
\(\arctan(10u)>10u-(10u)^3/3>9u>9\arctan u\)。

因此只凭这一组 \(\beta_m\) 的外形，仍不能保证轨道稠密。事实上，任取
一个只含 `0/1` 的无限序列 \((d_j)\)，Cantor 级数

\[
x=\sum_{j\ge1}\frac{d_j}{\beta_2\beta_3\cdots\beta_{j+1}}
\]

在递推 \(x\mapsto\{\beta_{m+1}x\}\) 下会依次输出这些 `d_j`。因为所有
\(\beta_m>9\)，首个不同数字的贡献大于后面全部 `0/1` 尾项之和，所以
不同序列给出不同的 `x`。于是存在不可数多个这样的轨道，其中除可数多个
外都是无理起点，却永远不输出数字 `2` 到 `9`。

所以任何有效证明都不能只说“\(\beta_m\to10\) 且误差可求和”；它必须
使用 π 对应轨道来自初始 Gaussian 整数 \(1+i\) 以及逐层有理 Möbius
约分的特殊算术结构。

## 13. G-函数给出的具体 Padé 攻击点

Fischler 和 Rivoal 证明了一个与本问题非常接近的定理。若 `F` 是具有有理
Taylor 系数的非有理 G-函数，且有理评价点 `a/b` 足够接近零，那么对于
任意 \(\varepsilon>0\)，充分大的 `m` 满足

\[
\left|F(a/b)-\frac{n}{b^m}\right|
\ge b^{-m(1+\varepsilon)}
\qquad(n\in\mathbb Z).
\]

它把一般无理数度中的指数约 `2` 降到了固定底数分母下几乎最优的 `1`。
因此还能推出：只要把评价分母取得足够大，这类 G-函数值的 `b` 进制展开
中，从第 `n` 位开始的固定周期块，其长度相对于 `n` 的上极限可以压到任意
预先指定的小常数；论文给出了有效版本。

π 确实可以放进这个框架：

\[
F(z)=6\arcsin(5z),\qquad F(1/10)=\pi.
\]

这里 `F` 是一个有理系数 G-函数，评价分母也恰好是十进制的 10。问题是
现成通用定理要求 `b` 相对于 `F` 的系数增长、微分方程和奇点数据足够大；
其证明中的通用下限远大于 10，所以不能直接代入得到 π 的结论。把函数
改写成

\[
F_s(z)=6\arcsin(10^s z/2),\qquad F_s(10^{-s})=\pi
\]

也不能自动解决，因为函数的最近奇点和系数高度会按同一尺度恶化。

对原论文的后续引用进行核查后，相关的新工作主要是一般超几何函数的显式
Padé 逼近和无理数度估计；它们仍要求评价参数相对于分母、高度数据足够大，
没有把固定小底数情形推进到 \(F(1/10)=\pi\)。因此目前没有可直接套用的
2023--2026 年改进。

不过这留下了一个不循环、目标明确的技术问题：针对单个函数
\(6\arcsin(5z)\) 和单个点 \(z=1/10\)，重新优化 Fischler-Rivoal 的
非对角 Padé 构造。如果能对每个 \(\varepsilon>0\) 都把相应阈值压到
10，就会严格证明

\[
\left|\pi-\frac{n}{10^m}\right|
\ge 10^{-m(1+\varepsilon)}
\]

对充分大的 `m` 成立，从而把第 3 节约 \(6.1032n\) 的局部周期长度上界
改进为 \(o(n)\)。这仍不足以证明每个数字串出现，但会是目前对 π 十进制
结构的实质性无条件推进。

## 14. 当前最现实的研究目标

1. 先攻击比正规性弱的“数字稠密性”：证明 \(\{10^n\pi\}\) 稠密即可回答
   “每个有限数字串是否存在”。
2. 对 BBP 的具体十六进制递推证明轨道不存在奇异无限极限测度。这仍不会解决
   十进制问题，但会是重大突破。
3. 寻找 π 在与 2 乘法独立的基数中的第二个算术动力结构。若能得到同时不变
   测度，可尝试利用 Furstenberg/Rudolph-Johnson 型测度刚性结果。
4. 继续分析第 12 节的有理 Möbius 递推，重点利用 Gaussian 整数约分和
   原始素因子，而不是只利用 \(\beta_m\to10\) 的动力外形。
5. 针对 \(F(z)=6\arcsin(5z)\)、\(z=1/10\) 优化非对角 Padé 估计，先争取
   改进 π 的十进制受限逼近指数和局部周期长度界。

## 15. 有效 Furstenberg 定理给出的定量部分结果

Bourgain、Lindenstrauss、Michel 和 Venkatesh 已经证明了 Furstenberg
稠密定理的有效版本。若 `a,b` 乘法独立，且实数 `x` 满足某个有限的
Diophantine 型下界

\[
\left|x-\frac pq\right|\ge q^{-K},
\]

那么存在只依赖于 `a,b` 的有效常数 \(\kappa>0\)，使得充分大的 `N` 有

\[
\{a^s b^t x:0\le s,t\le N\}
\quad\text{是}\quad
(\log\log N)^{-\kappa}\text{-稠密的}.
\]

π 的有限无理数度保证它满足所需的 Diophantine 下界。因此取
`a=10,b=2`，无条件得到

\[
\boxed{\{10^t2^s\pi:0\le s,t\le N\}
\text{ 以有效速度 }(\log\log N)^{-\kappa}\text{ 变稠密}.}
\]

所以每个固定十进制词不但出现在某个 \(2^s\pi\) 中，而且原则上能给出
一个巨大但有效的 `s,t` 上界。若词长为 `k`，直接反演论文中的速度只会
给出双重指数以上量级的上界，并无计算价值。

这仍不能回答 π 本身。关键问题不是联合轨道是否有效稠密，而是能否把
额外指数 `s` 固定为零。这个缺口不能仅靠改善 π 的无理数度补上：第 4 节
所述十进制 `0/1` Cantor 集中存在无理数度恰为 2 的数 `x`。对非零这样的
`x`，所有 \(\{10^n x\}\) 都留在只含 `0/1` 的闭集 `K` 中，而 `2x` 的首个
非零位是 `2`，所以 `2x\notin K` 且

\[
\inf_n\|(10^n-2)x\|>0.
\]

同一个 `x` 却完全满足上述有效 Furstenberg 定理。因此下面这组信息合在
一起仍然逻辑上不够：

1. 有限无理数度；
2. \(\times10,\times2\) 联合轨道的有效稠密；
3. 一般的熵或覆盖数估计。

Gayfulin--Moshchevitin 2023 年给出了较初等的有效证明以及非齐次版本，
但得到的分母仍是 \(a^u b^v\)，同样没有抽取出纯粹的 \(10^n\)。

## 16. `10^n-2` 的 S-unit 平移路线为何方向不对

目标

\[
\liminf_n\|(10^n-2)\pi\|=0
\]

是一个**存在任意好上逼近**的问题。线性形式、定量 Lindemann 和通常的
超越性测度能提供的则是

\[
|(10^n-2)\pi-m|>\exp(-Cn)
\]

一类**下界**。即使把 \(10^n-2\) 的低描述复杂度完全利用起来，这种下界
也只会排除过分好的逼近，不能制造一次回返。

上节的 `0/1` Cantor 反例还说明，分母本身具有 `S-unit 减常数` 的形式也
不够：存在无理数度为 2 的 `x`，对同一序列 \(10^n-2\) 反而有一致正下界。
所以若继续攻击这一式子，必须加入 π 独有的平均消去、模分布或第二个算术
递推；单独加强超越性下界没有正确的逻辑方向。

## 17. 十进制 Machin 递推的新算术约束

令

\[
\alpha_m=\arctan(10^{-m}),\qquad
\theta_n=\frac\pi4-\sum_{m\le n}c_m\alpha_m,
\]

则贪心构造给出

\[
0<\theta_n<\alpha_n<10^{-n}.
\]

这里的严格正性可以不用第 10 节的完整 BBP 排除定理。设

\[
U_n=\prod_{m\le n}(10^m+i)^{c_m},\qquad
V_n=\prod_{m\le n}(10^m-i)^{c_m}.
\]

若 \(\theta_n=0\)，就有 \(U_n=iV_n\)。模 5 后，若
\(S_n=\sum_{m\le n}c_m\)，则

\[
U_n\equiv i^{S_n},\qquad
iV_n\equiv i(-i)^{S_n}\pmod 5,
\]

这会要求 \(1=i(-1)^{S_n}\pmod5\)，不可能。因此余角永远不会在有限步
变成零。

还可得到一个精确的加权复杂度下界。因为

\[
\frac{U_n}{V_n}=i e^{-2i\theta_n},
\]

且非零高斯整数 \(U_n-iV_n\) 恰好含一个因子 `1+i`，所以

\[
\sqrt2\le |U_n-iV_n|
<2\cdot10^{-n}|V_n|.
\]

另一方面

\[
\log_{10}|V_n|
=\sum_{m\le n}mc_m
+\frac12\sum_{m\le n}c_m\log_{10}(1+10^{-2m}),
\]

而第二项小于 `0.0198`。于是整数性给出

\[
\boxed{\sum_{m=1}^{n}m c_m\ge n\qquad(n\ge1).}
\]

它立刻推出两个无条件结论：

\[
c_{n+1}=\cdots=c_{n+L}=0
\quad\Longrightarrow\quad
L\le \sum_{m\le n}mc_m-n,
\]

以及前 `N` 个系数中非零项至少有

\[
\boxed{\lfloor\log_{10}N\rfloor+1}
\]

个。后一个结论令非零位置为 \(r_1<r_2<\cdots\)，再由
\(r_{j+1}-1\le9\sum_{h\le j}r_h\) 归纳得到 \(r_{j+1}\le10^j\)。

这个递推还把一个长度约 `2n` 的未来系数问题化成了有限模轨道。写

\[
Z_n=(1+i)\prod_{m\le n}(10^m-i)^{c_m}=A_n+iB_n,
\qquad r_n=\frac{B_n}{A_n}=\tan\theta_n,
\]

并令

\[
y_n=\sum_{j\ge1}c_{n+j}10^{-j}=0.c_{n+1}c_{n+2}\ldots .
\]

由 \(0<x-\arctan x<x^3/3\) 可直接估计为

\[
\boxed{|y_n-10^n r_n|<\frac13\,10^{-2n}.}
\]

同时 `A_n,B_n` 模 2 都为奇数，模 5 都为单位，所以把 \(r_n=p_n/q_n\)
约分后有

\[
(q_n,10)=1.
\]

又因 \(0<p_n/q_n<10^{-n}\)，必有 \(q_n>10^n\)。所以 10 在模
\(q_n\) 下的乘法阶还满足无条件下界

\[
\boxed{\operatorname{ord}_{q_n}(10)>n.}
\]

否则 \(q_n\mid 10^h-1\) 对某个 \(h\le n\) 成立，会与
\(q_n>10^n>10^h-1\) 矛盾。

这里还有一个同时连接实十进制与 10-adic 展开的精确公式。令

\[
h_n=\operatorname{ord}_{q_n}(10),\qquad
D_n=\frac{p_n(10^{h_n}-1)}{q_n}.
\]

则 \(D_n\) 用前导零补成 `h_n` 位后，正是 \(r_n=p_n/q_n\) 的循环节：

\[
r_n=0.\overline{D_n}.
\]

因为 \(r_n<10^{-n}\)，这个循环节的前 `n` 位全为零。另一方面，对任意
`k<=n`，记 \(S_{k,n}=\sum_{m=k}^n c_m\)。由

\[
Z_n\equiv Z_{k-1}(-i)^{S_{k,n}}\pmod{10^k}
\]

以及所有实部、虚部都是模 10 的单位，得到

\[
r_n\equiv
\begin{cases}
r_{k-1},&S_{k,n}\equiv0\pmod2,\\
-r_{k-1}^{-1},&S_{k,n}\equiv1\pmod2
\end{cases}
\pmod{10^k}.
\]

而 \(r_n=D_n/(10^{h_n}-1)\equiv-D_n\pmod{10^k}\)，故循环节的末
`k` 位被前 `k-1` 层状态和一个奇偶位完全决定：

\[
\boxed{
D_n\equiv
\begin{cases}
-r_{k-1},&S_{k,n}\text{ 为偶数},\\
r_{k-1}^{-1},&S_{k,n}\text{ 为奇数}
\end{cases}
\pmod{10^k}.}
\]

特别地，循环节最后一位必为 `9`（总和为偶数）或 `1`（总和为奇数）。
所以每个有理余角的循环节都有一种“两端锁定”结构：开头至少 `n` 个零，
结尾则由早期高斯状态确定。这给短模轨道问题增加了此前没有利用的
10-adic 约束；目前缺少的是把这种末端约束传到循环节中部的定理。

因此 \(10^nr_n\) 的十进制展开是纯周期的，未来约 `2n` 个 \(c_m\) 由
有限模轨道

\[
10^j p_n\pmod{q_n}
\]

以误差 \(O(10^{j-2n})\) 控制。这不是数值扫描，而是一个新的有限算术
目标：若能利用高斯因子 \(10^m-i\) 的原始素因子证明这些模轨道在
`j<=2n` 内穿过所有固定十进制柱集，就能先证明系数序列包含所有有限词。

目前的精确障碍是：虽然 \(q_n\) 与 10 互素，但现有论证还不能控制
`10` 在模 \(q_n\) 下的乘法阶，也不能排除该有理轨道贴近十进制柱集边界。
此外，即使系数序列完成，还需要处理第 12 节双重级数的进位，才能转回 π
的普通十进制数字。

## 18. 用 q-指数排除一族周期尾部

余角还有无穷乘积表示

\[
\frac{1+ir_n}{1-ir_n}
=\prod_{m>n}
\left(\frac{1+i10^{-m}}{1-i10^{-m}}\right)^{c_m}
\in\mathbb Q(i).
\]

这可以严格排除一族非零周期尾部。定义 `Q>1` 时的 q-指数

\[
E_Q(z)=\sum_{j\ge0}\frac{z^j}{(Q-1)(Q^2-1)\cdots(Q^j-1)}
=\prod_{j\ge1}(1+zQ^{-j}).
\]

假设从某处开始，系数以周期 `h` 重复，而且每个周期恰有一个系数为
`1`，其余全为 `0`。若这些 `1` 出现在

\[
M,M+h,M+2h,\ldots,
\]

则取 \(Q=10^h\)、\(\alpha=i10^{h-M}\)，上面的余角乘积变成

\[
\frac{E_Q(\alpha)}{E_Q(-\alpha)}.
\]

但 Amou--Matala-aho--Väänänen 的 q-差分 Siegel--Shidlovskii 定理
（其 Corollary 5.2，取小参数 \(q=Q^{-1}\)、多项式
\(a(z)=1-z\)、数域 \(\mathbb Q(i)\)）给出

\[
1,E_Q(\alpha),E_Q(-\alpha)
\quad\text{在 }\mathbb Q(i)\text{ 上线性无关},
\]

因为 \(\alpha/(-\alpha)=-1\) 不是 \(Q\) 的整数次幂。于是该比值不可能
属于 \(\mathbb Q(i)\)，与 \(r_n\in\mathbb Q\) 矛盾。故

这里的参数对应是直接的：

\[
\frac{q^{j(j+1)/2}}{(1-q)(1-q^2)\cdots(1-q^j)}
=\frac1{(Q-1)(Q^2-1)\cdots(Q^j-1)},
\qquad q=Q^{-1}.
\]

所以该推论所处理的函数确实就是上面定义的 \(E_Q\)，不是形式相似的
另一种 q-指数。

\[
\boxed{(c_m)\text{ 不可能最终变成“每周期一个 1，其余为 0”}.}
\]

特别地，它不可能最终恒等于 `1`；第 17 节已经用模 5 排除了最终恒等于
`0`。

对一般周期词，乘积会成为若干

\[
E_{10^h}(\alpha_j)/E_{10^h}(-\alpha_j)
\]

的幂与乘积。更精确地，若周期为
\((d_1,\ldots,d_h)\)，令 \(Q=10^h\)，并把周期起点吸收到代数数
\(\alpha_j\in\mathbb Q(i)^*\) 中，则余角必满足

\[
\boxed{
\prod_{j=1}^{h}
\left(\frac{E_Q(\alpha_j)}{E_Q(-\alpha_j)}\right)^{d_j}
\in\mathbb Q(i).}
\]

相应函数

\[
F_{\boldsymbol d}(z)=
\prod_{j=1}^{h}
\left(\frac{E_Q(\alpha_jz)}{E_Q(-\alpha_jz)}\right)^{d_j}
\]

满足显式的一阶 q-差分方程（这里 \(q=Q^{-1}\)）：

\[
\frac{F_{\boldsymbol d}(qz)}{F_{\boldsymbol d}(z)}
=\prod_{j=1}^{h}
\left(\frac{1-\alpha_jqz}{1+\alpha_jqz}\right)^{d_j}.
\]

所以“排除全部最终周期”已经精确化为：证明每个非零指数向量
\(\boldsymbol d\) 对应的 \(F_{\boldsymbol d}(1)\notin\mathbb Q(i)\)。当
\(\boldsymbol d\) 只有一个坐标为 `1` 时，线性无关定理正好够用；一旦有
多个因子或指数大于 `1`，所需的是这些 q-指数值的乘法或代数无关，而不是
线性无关。

现有定理主要给线性无关，尚不能排除这种乘积是代数数。
Krattenthaler--Rochev--Väänänen--Zudilin 明确指出，一般 q-指数值的
**超越性**本身仍是开放问题，已知的主要是无理性、非二次性和线性无关。
所以 q-乘积路线确实使用了特殊算术结构，但目前只能排除上述稀疏周期族，
还不能排除全部最终周期尾部。

还检查了把这些乘积改写成模单位的可能性。若

\[
R_a=\frac{(-iq^a;q)_\infty}{(iq^a;q)_\infty},
\]

Siegel 函数的乘积公式确实给出（差一个代数根单位）

\[
\frac{g_{(a,3/4)}(\tau)}{g_{(a,1/4)}(\tau)}
\asymp \frac{R_a}{R_{1-a}},
\qquad q=e^{2\pi i\tau}.
\]

因此反对称的**有符号**指数可以化成模单位；结合
Barré-Sirieix--Diaz--Gramain--Philibert 对 Mahler--Manin 猜想的证明，
代数 `q` 处的非恒定模函数值不能是代数数。

但实际周期数字 \(d_j\ge0\) 给出的是 \(R_a^{d_a}R_{1-a}^{d_{1-a}}\)，
其中还含无法由 Siegel 比值消掉的对称部分 \(R_aR_{1-a}\)。改变尾部起点
只会乘上有限个代数因子，并不会产生第二个独立的指数关系。因此模函数
超越性也不能单独排除一般非负周期词；它只重新证明或扩展某些反对称的
有符号情形，而这些不是本递推实际产生的数字模式。

## 19. 参考资料

- D. H. Bailey, R. E. Crandall, *On the Random Character of Fundamental
  Constant Expansions*, Experimental Mathematics 10 (2001),
  DOI: `10.1080/10586458.2001.10504441`.
- J. C. Lagarias, *On the Normality of Arithmetical Constants*,
  arXiv:`math/0101055`, DOI: `10.1080/10586458.2001.10504456`.
- H. Furstenberg, *Disjointness in Ergodic Theory, Minimal Sets, and a
  Problem in Diophantine Approximation*, Mathematical Systems Theory 1
  (1967), 1-49.
- D. J. Rudolph, *×2 and ×3 Invariant Measures and Entropy*, Ergodic
  Theory and Dynamical Systems 10 (1990), 395-406; together with later
  extensions by A. S. A. Johnson to multiplicatively independent maps.
- D. Zeilberger, W. Zudilin, *The Irrationality Measure of Pi is at most
  7.103205334137...*, arXiv:`1912.06345`, Moscow Journal of Combinatorics
  and Number Theory 9 (2020), 407-419.
- P. Trueb, *Digit Statistics of the First 22.4 Trillion Decimal Digits of Pi*,
  arXiv:`1612.00489`.
- J. M. Borwein, D. Borwein, W. F. Galway, *Finding and Excluding b-ary
  Machin-Type Individual Digit Formulae*, Canadian Journal of Mathematics 56
  (2004), 897-925, DOI: `10.4153/CJM-2004-041-2`.
- J. Gibbons, *Unbounded Spigot Algorithms for the Digits of Pi*, American
  Mathematical Monthly 113 (2006), 318-328.
- A. Katz, *Generalizations of Furstenberg's Diophantine Result*,
  arXiv:`1607.00670`.
- D. Kleinbock, E. Lindenstrauss, B. Weiss, *On Fractal Measures and
  Diophantine Approximation*, Selecta Mathematica 10 (2004), 479-523,
  DOI: `10.1007/s00029-004-0388-3`.
- S. Fischler, T. Rivoal, *Rational Approximation to Values of G-functions,
  and Their Expansions in Integer Bases*, arXiv:`1512.06534`.
- M. Kawashima, A. Poels, *Padé Approximation for a Class of Hypergeometric
  Functions and Parametric Geometry of Numbers*, Journal of Number Theory 243
  (2023), 646-687, arXiv:`2202.10782`.
- S. Iyer, *Rational Approximation with Digit-Restricted Denominators*,
  Quarterly Journal of Mathematics 76 (2025), 381-394,
  DOI: `10.1093/qmath/haaf007`.
- J. Bourgain, E. Lindenstrauss, P. Michel, A. Venkatesh,
  *Some Effective Results for ×a ×b*, Ergodic Theory and Dynamical Systems
  29 (2009), 1705-1722, DOI: `10.1017/S0143385708000898`.
- D. Gayfulin, N. Moshchevitin, *On Furstenberg's Diophantine Result*,
  arXiv:`2301.08212` (2023).
- M. Amou, T. Matala-aho, K. Väänänen,
  *On Siegel-Shidlovskii's Theory for q-Difference Equations*,
  Acta Arithmetica 127 (2007), 309-335,
  DOI: `10.4064/aa127-4-2`.
- C. Krattenthaler, I. Rochev, K. Väänänen, W. Zudilin,
  *On the Non-Quadraticity of Values of the q-Exponential Function and
  Related q-Series*, Acta Arithmetica 136 (2009), 243-269,
  arXiv:`0812.2921`, DOI: `10.4064/aa136-3-4`.
- K. Barré-Sirieix, G. Diaz, F. Gramain, G. Philibert,
  *Une preuve de la conjecture de Mahler-Manin*, Inventiones Mathematicae
  124 (1996), 1-9, DOI: `10.1007/s002220050044`.

## 20. 新核查与高斯约分结构

### 20.1 2022 年的所谓新 BBP 公式没有给出十进制位提取

核查了 Wu--Chen--Zhu, *New BBP-Type Formulae for pi Derived from New
Forms of Taylor Expansions of Inverse Tangent Function* (Mathematics 10
(2022), 290, DOI: `10.3390/math10030290`) 的全部公式。文中与 pi 有关的
整数底数公式使用的是 `16`、`-4` 和 `-8`；另一个收敛较快的公式把
P-函数的“底数”推广成了有理数 `-27/64`。后者并不支持通常意义下的
单个位提取。

因此这篇文章没有十进制 BBP 公式，也没有绕过 Borwein--Borwein--Galway
对十进制 Machin 型位提取公式的排除结果。这里“BBP-type”的用法比
通常的整数底数位提取定义更宽，不能据标题推断它与 pi 的十进制数字
分布有关。

### 20.2 把整个周期乘积看成一个函数，仍不能直接套现有定理

对周期词 \(\boldsymbol d\) 定义的整体函数满足

\[
 P_+(z)F_{\boldsymbol d}(qz)=P_-(z)F_{\boldsymbol d}(z),
\]

其中 \(P_+,P_-\) 是显式多项式。这个观察本来有希望避开“分别证明多个
q-指数值乘法独立”的困难：若有一个定理能从
\(1,F_{\boldsymbol d}(z)\) 在函数域上线性无关推出
\(1,F_{\boldsymbol d}(1)\) 在线性意义下无关，就能直接排除有理高斯值。

但逐条核对 Amou--Matala-aho--Väänänen 的定理后，确认其算术值定理
要求的系统是

\[
 z^s y(qz)=a(z)Cy(z)+b(z),\qquad \deg a\le s,
\]

而上面的方程在 \(y(qz)\) 前有一般多项式 \(P_+(z)\)，不能通过已经允许
的变换化成该形式。论文前半部分的一般 q-Shidlovskii 引理只给函数层面
的非消失，不自动给代数点处的值定理。

Rochev 2011 年关于广义 q-级数的线性无关定理也不覆盖这个乘积：它处理
的系数分母是

\[
 \prod_{k=1}^n P(k,q^k)/Q(k),
\]

而即使单个比值
\((-\alpha q;q)_\infty/(\alpha q;q)_\infty\) 的相邻系数比也含有
\((q^{n-1}+1)/(q^n-1)\)，不能放进其中只允许 \(Q(k)\) 的形式。

所以“把乘积先合并再用线性无关”是一个真实的潜在改进方向，但现有
定理的系数条件正好卡住了它，当前不能写成证明。

### 20.3 所有高斯约分素数都有短的十进制模阶

令

\[
 Z_n=(1+i)\prod_{m=1}^n(10^m-i)^{c_m}=A_n+iB_n,
 \qquad g_n=\gcd(A_n,B_n),
\]

并令约分后的余角为

\[
 r_n=\frac{p_n}{q_n}=\frac{B_n/g_n}{A_n/g_n}.
\]

可以完全刻画哪些素数能够进入 \(g_n\)。首先，\(A_n,B_n\) 始终是奇数：
初始状态是 `(1,1)`，而乘以 \(10^m-i\) 在模 2 下只交换两个坐标。因此
\(g_n\) 是奇数。

若奇素数 \(p\mid g_n\)，则 \(p\equiv1\pmod4\)。事实上，若
\(p\equiv3\pmod4\)，则 \(p\) 在 \(\mathbb Z[i]\) 中不可约；它若整除
\(Z_n\)，便必须整除某个 \(10^m-i\)，但这要求它同时整除实部
\(10^m\) 和虚部 `-1`，不可能。

现在设 \(p\equiv1\pmod4\)，在 \(\mathbb Z_p\) 中选取
\(s_p^2=-1\)。两个共轭高斯素因子分别对应 \(i\mapsto s_p\) 和
\(i\mapsto-s_p\)。逐个计算高斯赋值得到精确公式

\[
 \boxed{
 v_p(g_n)=
 \min\left\{
 \sum_{m=1}^n c_m v_p(10^m-s_p),
 \sum_{m=1}^n c_m v_p(10^m+s_p)
 \right\}.}
\]

因而 \(p\mid g_n\) 当且仅当在已选的非零位置中存在两个不同位置
\(m,k\le n\)，使得

\[
 10^m\equiv s_p\pmod p,
 \qquad
 10^k\equiv-s_p\pmod p.
\]

消去 \(s_p\) 后得到

\[
 10^{|m-k|}\equiv-1\pmod p.
\]

所以每个被实部、虚部共同约掉的素数都满足

\[
 \boxed{
 \operatorname{ord}_p(10)\le2|m-k|\le2(n-1).}
\]

等价地，所有约分素数都来自较短的负循环因子：

\[
 \boxed{
 \operatorname{rad}(g_n)\mid
 \prod_{d=1}^{n-1}(10^d+1).}
\]

这个结论解释了精确递推中出现的大公因子。例如 `101` 来自位置差 `2`
（\(10^2\equiv-1\pmod{101}\)），`9901` 来自位置差 `6`，而
`73,137` 来自位置差 `4`。

此外有精确范数恒等式

\[
 \boxed{
 p_n^2+q_n^2=
 \frac{2\prod_{m=1}^n(10^{2m}+1)^{c_m}}{g_n^2}.}
\]

因此，高模阶的高斯素因子不会在约分中消失。当前剩余的关键困难是：
这类素因子无条件地进入 \(p_n^2+q_n^2\)，却未必整除整数分母 \(q_n\)
本身，所以还不能直接把它转化为 \(\operatorname{ord}_{q_n}(10)\) 的更强
下界。下一步应寻找能把“范数中的高阶素因子”推到实部 \(q_n\) 的额外
相位信息。

### 20.4 可显式抽出的高斯循环因子，以及更强的零段上界

上一小节的逐素数公式还可以组合成一个完全显式的整除式。因为
\(i=\zeta_{4d}^d\)，圆分多项式 \(\Phi_{4d}(X)\) 在
\(\mathbb Z[i][X]\) 中分成两个共轭因子

\[
 \Phi_{4d}(X)=\Psi_d(X)\overline{\Psi_d(X)},
\]

其中可以把 \(\Psi_d\) 定义为：其根是满足
\(\zeta^d=i\) 的本原 \(4d\) 次单位根。

若 \(m=dr\) 且 \(r\) 为奇数，则

\[
 \begin{aligned}
 r&\equiv1\pmod4
 &&\Longrightarrow& \Psi_d(X)&\mid X^m-i,\\
 r&\equiv3\pmod4
 &&\Longrightarrow& \overline{\Psi_d(X)}&\mid X^m-i.
 \end{aligned}
\]

对每个 \(d\le n\) 定义两个相位计数

\[
 C_d^+(n)=\sum_{\substack{r\ge1\\r\equiv1\ (4)\\dr\le n}}c_{dr},
 \qquad
 C_d^-(n)=\sum_{\substack{r\ge1\\r\equiv3\ (4)\\dr\le n}}c_{dr},
\]

以及

\[
 \mathcal G_n=
 \prod_{d=1}^n
 \Phi_{4d}(10)^{\min(C_d^+(n),C_d^-(n))}.
\]

在高斯乘积中，\(\Psi_d(10)\) 至少出现 \(C_d^+\) 次，它的共轭至少出现
\(C_d^-\) 次。因此每一对都贡献一个有理整数
\(\Phi_{4d}(10)=\Psi_d(10)\overline{\Psi_d(10)}\)，从而

\[
 \boxed{\mathcal G_n\mid g_n.}
\]

这个整除式不要求不同圆分值彼此互素；即使不同
\(\Phi_{4d}(10)\) 共享素因子，高斯乘积中的相应赋值也会相加，所以乘积
整除关系仍然成立。

令

\[
 S_n=\sum_{m=1}^n mc_m.
\]

由范数公式有一个与 \(n\) 无关的绝对常数

\[
 C_*=\sqrt2\prod_{m\ge1}(1+10^{-2m})^{9/2}<\infty
\]

使得

\[
 q_n=\frac{|A_n|}{g_n}
 \le \frac{|Z_n|}{\mathcal G_n}
 \le \frac{C_*10^{S_n}}{\mathcal G_n}.
\]

另一方面，\(0<p_n/q_n<10^{-n}\) 给出 \(q_n>10^n\)。合并可得新的
无条件组合约束

\[
 \boxed{
 \sum_{d=1}^n
 \min(C_d^+(n),C_d^-(n))\log_{10}\Phi_{4d}(10)
 <S_n-n+\log_{10}C_* .}
\]

它比 \(S_n\ge n\) 更精细：在指标集合中，任何同时占据
`1 mod 4` 与 `3 mod 4` 倍数相位的模式都会造成可计算的高斯约分，而这些
约分必须由更大的原始高度补偿。

特别地，若

\[
 c_{n+1}=\cdots=c_{n+L}=0,
\]

则这段时间内有理状态 \(p_n/q_n\) 不变，但余角已经小于
\(10^{-(n+L)}\)，所以 \(q_n>10^{n+L}\)。于是旧的零段估计可以严格化为

\[
 \boxed{
 L<S_n-n-
 \sum_{d=1}^n
 \min(C_d^+(n),C_d^-(n))\log_{10}\Phi_{4d}(10)
 +\log_{10}C_* .}
\]

这仍不足以证明任意词出现，但它第一次把“哪些非零位置能够互相约掉”
直接纳入零段长度上界，而不再只使用粗糙的总高度 \(S_n\)。

### 20.5 排除一族几何级数型稀疏尾部

上面的组合不等式可以立即排除一类不是周期型的无限稀疏模式。

设 \(\ell\equiv3\pmod4\) 是任意素数。假设存在 \(J_0\)，使得从某处起

\[
 c_{\ell^j}=1\quad(j\ge J_0),
 \qquad
 c_m=0\quad
 (m\text{ 充分大且 }m\ne\ell^j).
\]

取 \(n=\ell^J\)。有限前缀只贡献 \(O(1)\)，所以

\[
 S_n=\sum_{j=J_0}^J\ell^j+O(1)
 =\frac{\ell}{\ell-1}n+O(1).
\]

现在只在上一小节的 \(\mathcal G_n\) 中保留
\(d=\ell^a\)（\(J_0\le a\le J\)）这些因子。因为
\(\ell\equiv-1\pmod4\)，商

\[
 \frac{\ell^j}{\ell^a}=\ell^{j-a}
\]

随 \(j-a\) 的奇偶性在 `1 mod 4` 和 `3 mod 4` 之间交替。因此

\[
 \min(C_{\ell^a}^+(n),C_{\ell^a}^-(n))
 =\left\lfloor\frac{J-a+1}{2}\right\rfloor.
\]

又因为 \(\ell\) 为奇素数，\(a\ge1\) 时

\[
 \deg\Phi_{4\ell^a}=\varphi(4\ell^a)
 =2(\ell-1)\ell^{a-1},
\]

而圆分多项式的显式形式给出

\[
 \log_{10}\Phi_{4\ell^a}(10)
 =2(\ell-1)\ell^{a-1}
 +O(10^{-2\ell^{a-1}}).
\]

对有限几何级数求和便得到

\[
 \log_{10}\mathcal G_n
 \ge
 \frac{2\ell}{\ell^2-1}n+O(J).
\]

所以

\[
 S_n-\log_{10}\mathcal G_n
 \le
 \frac{\ell}{\ell+1}n+O(J).
\]

但第 20.4 节已经无条件证明

\[
 S_n-\log_{10}\mathcal G_n>n-O(1).
\]

由于 \(\ell/(\ell+1)<1\) 且 \(J=O(\log n)\)，两式在充分大的
\(J\) 下矛盾。因此

\[
 \boxed{
 \text{对每个素数 }\ell\equiv3\pmod4,
 \ (c_m)\text{ 不可能最终只在 }m=\ell^j\text{ 处等于 1。}}
\]

例如已经严格排除了

```text
c_m = 1  当 m=1,3,9,27,81,...；其余充分大的 m 上 c_m=0
```

以及把 `3` 换成 `7,11,19,...` 的全部同类模式。这个结论与第 18 节排除
周期尾部的 q-指数方法独立；它处理的是几何级数型非周期稀疏尾部。

同一个计算还允许固定倍率。若 \((M,\ell)=1\)，并假设尾部只在
\(m=M\ell^j\) 处取值 `1`，则取 \(d=M\ell^a\) 后有

\[
 \deg\Phi_{4M\ell^a}
 =\varphi(4M)(\ell-1)\ell^{a-1}.
\]

于是

\[
 S_n-\log_{10}\mathcal G_n
 \le
 \left(
 \frac{\ell}{\ell-1}
 -\frac{\varphi(4M)\ell}{M(\ell^2-1)}
 \right)n+O(\log n),
 \qquad n=M\ell^J.
\]

右侧一次项的系数小于 `1` 当且仅当

\[
 \frac{\varphi(4M)}M>1+\frac1\ell.
\]

因此还有更一般的严格排除式

\[
 \boxed{
 (M,\ell)=1,\quad \ell\equiv3\pmod4,\quad
 \frac{\varphi(4M)}M>1+\frac1\ell
 \Longrightarrow
 c_m\text{ 不可能最终只在 }m=M\ell^j\text{ 处等于 1}.}
\]

特别地，\(M\) 为任意 `2` 的幂时 \(\varphi(4M)/M=2\)，条件总成立。

### 20.6 几何支撑上的 `1` 连续段有统一上界

第 20.5 节的论证还有一个局部版本。仍设

\[
 (M,\ell)=1,\qquad \ell\equiv3\pmod4,qquad
 \frac{\varphi(4M)}M>1+\frac1\ell,
\]

并假设所有充分大的非零系数位置都包含在

\[
 M,M\ell,M\ell^2,\ldots
\]

这条几何链中。令 \(a_j=c_{M\ell^j}\)。则 \((a_j)\) 中数字 `1` 的连续段
长度有一个统一上界。

事实上，假设在某个很大的 \(J\) 处存在长度为 \(L\) 的块

\[
 a_{J-L+1}=\cdots=a_J=1.
\]

取 \(n=M\ell^J\)。块以前的系数至多为 `9`，所以除去固定前缀后

\[
 \frac{S_n}{n}
 \le
 \sum_{t=0}^{L-1}\ell^{-t}
 +9\sum_{t=L}^{\infty}\ell^{-t}+o(1).
\]

只使用这个 `1` 块本身产生的圆分因子，就有

\[
 \frac{\log_{10}\mathcal G_n}{n}
 \ge
 \frac{\varphi(4M)(\ell-1)}{M\ell}
 \sum_{t=0}^{L-1}
 \left\lfloor\frac{t+1}{2}\right\rfloor\ell^{-t}
 +o(1).
\]

当 \(L\to\infty\) 时，两式之差趋于

\[
 \frac{\ell}{\ell-1}
 -\frac{\varphi(4M)\ell}{M(\ell^2-1)},
\]

而假设正好保证这个极限严格小于 `1`。因此存在只依赖于
\(M,\ell\) 的 \(L_0\)，使得 \(L\ge L_0\) 时

\[
 S_n-\log_{10}\mathcal G_n<n-O(1),
\]

与第 20.4 节的无条件下界矛盾。故

\[
 \boxed{
 \text{若尾部支撑在 }M\ell^j\text{ 上，则 }(c_{M\ell^j})
 \text{ 中不存在任意长的连续 `1` 块}.}
\]

这比只排除“最终恒为 `1`”更强：即使链上还夹杂 `0,2,\ldots,9`，数字
`1` 的连续块长度仍必须全局有界。

新增参考：

- X. Wu, Z. Chen, Y. Zhu, *New BBP-Type Formulae for pi Derived from
  New Forms of Taylor Expansions of Inverse Tangent Function*, Mathematics
  10 (2022), 290, DOI: `10.3390/math10030290`.
- I. Rochev, *Linear Independence Measures for Values of Certain q-Series*,
  arXiv:`1102.2014`; Izvestiya: Mathematics 75 (2011), 179-221.

## 21. Mahler 方法排除几何链上的全部最终周期尾部

第 20.5 节的圆分论证只排除了
\(\ell\equiv3\pmod4\) 时、几何链上的固定数字 `1`。实际上，几何指数
\(M\ell^j\) 正好适合经典 Mahler 方法，可以一次处理任意
\(\ell\ge2\) 和任意固定数字 \(d\in\{1,\ldots,9\}\)。

定义

\[
 R(z)=\frac{1+iz}{1-iz},
 \qquad
 F_{\ell,d}(z)=\prod_{j\ge0}R(z^{\ell^j})^d.
\]

这个乘积在单位圆内解析，系数属于 \(\mathbb Q(i)\)，并满足一阶 Mahler
方程

\[
 \boxed{
 F_{\ell,d}(z)=R(z)^dF_{\ell,d}(z^\ell).}
\]

先证明它不可能是有理函数。反设
\(F_{\ell,d}\in\mathbb C(z)^*\)，对任意 \(a\in\mathbb C^*\) 记
\(v_a\) 为它在 \(a\) 处的零极点阶。由函数方程得到

\[
 v_a(F_{\ell,d})=
 d\,\mathbf1_{a=i}-d\,\mathbf1_{a=-i}
 +v_{a^\ell}(F_{\ell,d}).
\]

对 \(b=i\) 或 \(-i\)，可以对任意大的 \(k\) 选择互不相同的
\(\ell^k\) 次原像 \(a_k\)，使其中间正向轨道在到达 \(b\) 前不经过
\(\{i,-i\}\)。沿轨道迭代上式便有

\[
 v_{a_k}(F_{\ell,d})=v_b(F_{\ell,d}).
\]

有理函数只有有限多个零极点，所以

\[
 v_i(F_{\ell,d})=v_{-i}(F_{\ell,d})=0.
\]

若 \(\ell\) 为奇数，\(i^\ell,-i^\ell\in\{i,-i\}\)，把 \(a=i\) 代回
赋值递推立即得到 `0=d`。若 \(\ell\) 为偶数，则
\(i^\ell=(-i)^\ell=s\in\{1,-1\}\)，分别取 \(a=i,-i\) 得到

\[
 0=d+v_s(F_{\ell,d}),
 \qquad
 0=-d+v_s(F_{\ell,d}),
\]

仍然矛盾。因此 \(F_{\ell,d}\) 不是有理函数。Mahler 函数的
“有理或超越”二分定理随即给出

\[
 F_{\ell,d}(z)\text{ 在 }\overline{\mathbb Q}(z)\text{ 上超越}.
\]

现在取任意代数数 \(\alpha\)，满足 \(0<|\alpha|<1\)。只要所有
\(\alpha^{\ell^j}\) 都不碰系数 \(R(z)^{\pm d}\) 的零极点，Mahler 特殊值
定理便给出

\[
 \boxed{F_{\ell,d}(\alpha)\text{ 是超越数}.}
\]

对本问题，\(\alpha=10^{-M\ell^{J_0}}\) 是正有理数，迭代轨道始终在
`(0,1)` 内，当然不会碰到 \(\pm i\)。

因此，若 Machin 系数从某处起满足

\[
 c_{M\ell^j}=d\quad(j\ge J_0),
 \qquad
 c_m=0\quad
 (m\text{ 充分大且 }m\ne M\ell^j),
\]

那么相应余角乘积一方面必须属于 \(\mathbb Q(i)\)，另一方面等于

\[
 F_{\ell,d}(10^{-M\ell^{J_0}}),
\]

却由 Mahler 定理必为超越数，矛盾。故得到严格结论

\[
 \boxed{
 \begin{gathered}
 M\ge1,\quad \ell\ge2,\quad d\in\{1,\ldots,9\};\\
 (c_m)\text{ 不可能最终只在 }m=M\ell^j\text{ 处恒等于 }d.
 \end{gathered}}
\]

这严格包含第 20.5 节的排除族：不再要求
\(\ell\equiv3\pmod4\)，也不再限制非零数字为 `1`。第 20.5 节仍提供了
一个不依赖 Mahler 特殊值定理的初等高斯证明，并额外导出了零段长度的
定量约束。

### 21.1 几何链上的任意非零周期词也被排除

固定数字还可以推广成沿指数 \(j\) 的任意周期词。设

\[
 \boldsymbol d=(d_0,\ldots,d_{h-1})\in\{0,\ldots,9\}^h
\]

不是全零词，并定义

\[
 F_{\ell,\boldsymbol d}(z)=
 \prod_{j\ge0}R(z^{\ell^j})^{d_{j\bmod h}}.
\]

令 \(L=\ell^h\)。按每 `h` 层分组得到一阶 Mahler 方程

\[
 \boxed{
 F_{\ell,\boldsymbol d}(z)=
 A_{\boldsymbol d}(z)F_{\ell,\boldsymbol d}(z^L),
 \qquad
 A_{\boldsymbol d}(z)=
 \prod_{r=0}^{h-1}R(z^{\ell^r})^{d_r}.}
\]

仍需排除 \(F_{\ell,\boldsymbol d}\) 是有理函数的可能。对
\(a\in\mathbb C^*\) 定义它的“相位层数”

\[
 \lambda(a)=\min\{r\ge0:a^{\ell^r}\in\{i,-i\}\},
\]

若不存在这样的 \(r\)，就令 \(\lambda(a)=\infty\)。
\(A_{\boldsymbol d}\) 的全部零极点都满足 \(\lambda(a)<h\)。

反设 \(F_{\ell,\boldsymbol d}\) 是有理函数，并记
\(x_a=v_a(F_{\ell,\boldsymbol d})\)。函数方程给出除子递推

\[
 v_a(A_{\boldsymbol d})=x_a-x_{a^L}.
\]

若 \(\lambda(a)<\infty\) 且 \(x_a\ne0\)，可以逐层选择
\(L\) 次原像

\[
 \cdots\longmapsto a_2\longmapsto a_1\longmapsto a,
 \qquad
 \lambda(a_k)=\lambda(a)+kh.
\]

这些点全在 \(A_{\boldsymbol d}\) 的零极点集合之外，所以递推迫使

\[
 x_{a_k}=x_a\ne0
\]

对所有 \(k\) 成立。这会给有理函数制造无穷多个零极点，矛盾。因此

\[
 \boxed{x_a=0\quad\text{只要 }\lambda(a)<\infty.}
\]

取最大的 \(r_0<h\)，使 \(d_{r_0}>0\)，并选一个首次在第 \(r_0\) 层
到达 \(i\) 的点 \(a\)，以及首次到达 \(-i\) 的点 \(a'\)。由于
\(r_0\) 最大，二者在 \(A_{\boldsymbol d}\) 中的阶分别恰为
\(+d_{r_0}\) 和 \(-d_{r_0}\)，而刚才已经证明
\(x_a=x_{a'}=0\)。

若 \(\ell\) 为奇数，\(a^L\in\{i,-i\}\)，其 \(x\)-值也为零，于是

\[
 d_{r_0}=x_a-x_{a^L}=0,
\]

矛盾。若 \(\ell\) 为偶数，则

\[
 a^L=(a')^L=s\in\{1,-1\},
\]

从零点和极点分别得到

\[
 d_{r_0}=-x_s,
 \qquad
 -d_{r_0}=-x_s,
\]

仍然矛盾。故 \(F_{\ell,\boldsymbol d}\) 不是有理函数，进而是超越
Mahler 函数；在任意正代数点 \(0<\alpha<1\) 的值都是超越数。

最终得到更强的严格结论：

\[
 \boxed{
 \begin{gathered}
 M\ge1,\quad\ell\ge2,\quad
 \boldsymbol d\in\{0,\ldots,9\}^h\setminus\{\boldsymbol0\};\\
 \text{Machin 系数不可能在充分大处只支撑于 }M\ell^j,\\
 \text{并满足 }c_{M\ell^j}=d_{j\bmod h}.
 \end{gathered}}
\]

也就是说，任意有限非零数字词沿一条几何链无限周期重复、链外全零的
尾部，全部被 Mahler 方法排除。

新增参考：

- J. P. Bell, M. Coons, E. Rowland, *The Rational-Transcendental
  Dichotomy of Mahler Functions*, Journal of Integer Sequences 16 (2013),
  Article 13.2.10, arXiv:`1210.2070`.
- B. Adamczewski, C. Faverjon, *Méthode de Mahler: relations linéaires,
  transcendance et applications aux nombres automatiques*, Proceedings of
  the London Mathematical Society 115 (2017), 55-90,
  arXiv:`1508.07158`, DOI: `10.1112/plms.12038`.
- K. Nishioka, *Mahler Functions and Transcendence*, Lecture Notes in
  Mathematics 1631, Springer, 1996.

### 21.2 实轴绕圈引理：有限多条同倍率几何链全部排除

第 21.1 节用单位根除子证明非有理性。其实这里有一个更短、并且直接覆盖
有限多条几何链的办法，也避开了“逐层选择原像”所需的技术检查。

固定整数 \(L\ge2\)，取有限多个正整数 \(M_1,\ldots,M_t\) 和非负整数
\(a_1,\ldots,a_t\)，并假设并非所有 \(a_s\) 都是零。令

\[
A(z)=\prod_{s=1}^tR(z^{M_s})^{a_s},
\qquad
F(z)=\prod_{j\ge0}A(z^{L^j}).
\]

在单位圆内乘积局部一致收敛，并满足

\[
F(z)=A(z)F(z^L).
\]

对实数 \(0<x<1\)，利用

\[
R(x)=\exp(2i\arctan x)
\]

可写成

\[
F(x)=\exp(2iH(x)),
\qquad
H(x)=\sum_{j\ge0}\sum_{s=1}^t
a_s\arctan(x^{M_sL^j}).
\]

这个级数在任意紧子区间 \(0<x\le r<1\) 上一致收敛，所以 \(H\) 连续；
每个非零项都严格递增，所以 \(H\) 严格递增。又由单调收敛定理，

\[
\lim_{x\uparrow1}H(x)
=\sum_{j\ge0}\sum_{s=1}^t a_s\frac\pi4
=+\infty.
\]

因此可以选取两列 \(x_n,y_n\uparrow1\)，使

\[
H(x_n)=n\pi,
\qquad
H(y_n)=n\pi+\frac\pi2.
\]

于是 \(F(x_n)=1\)，而 \(F(y_n)=-1\)，所以 \(F(x)\) 在 \(x\uparrow1\)
时没有极限。另一方面，若 \(F\) 是有理函数，则因为

\[
|F(x)|=1\qquad(0<x<1),
\]

它在 \(z=1\) 不可能有极点，约去可能的公因子后必有有限极限，矛盾。
故

\[
\boxed{F(z)\notin\mathbb C(z).}
\]

由于 \(F\) 是 \(L\)-Mahler 函数，Nishioka 的有理/超越二分定理进一步给出

\[
F(z)\text{ 在 }\overline{\mathbb Q}(z)\text{ 上超越}.
\]

若 \(0<\alpha<1\) 是代数数，则一维系统

\[
F(z)=A(z)F(z^L)
\]

在轨道 \(\alpha,\alpha^L,\alpha^{L^2},\ldots\) 上是正则的：
\(A\) 及 \(A^{-1}\) 的零极点都来自 \(z^{M_s}=\pm i\)，正实轨道不会碰到
这些点。Nishioka 的正则点特殊值定理于是严格给出

\[
\boxed{F(\alpha)\text{ 是超越数}.}
\]

现在把它用于 Machin 系数。若除去有限前缀后，尾部能写成

\[
c_m=\sum_{s=1}^t\sum_{j\ge J}
a_s\mathbf1_{m=M_sL^j},
\]

其中右侧始终不超过 `9`，那么尾部余角乘积就是

\[
\prod_mR(10^{-m})^{c_m}
=F(10^{-L^J}),
\]

因而是超越数。但完整乘积等于

\[
\prod_{m\ge1}R(10^{-m})^{c_m}=i,
\]

有限前缀属于 \(\mathbb Q(i)\)，所以尾部又必须是代数数，矛盾。故

\[
\boxed{
\begin{gathered}
\text{Machin 系数的尾部不可能是有限多个非零模板}\\
\text{在同一倍率 }L\text{ 下反复放大的叠加。}
\end{gathered}}
\]

特别地，取 \(L=\ell^h\)，把每条链一个周期内的全部非零位置放进有限
模板，就得到：对任意固定 \(\ell\ge2\)，有限多条
\(M_s\ell^j\) 几何链上各自任意最终周期的数字模式，只要链外最终全零，
都不可能成为 Machin 系数尾部。这严格加强了第 21.1 节的单链结论。

这份证明还核实了特殊值定理的使用条件。所用系统矩阵是一维的
\([A(z)]\in\mathrm{GL}_1(\overline{\mathbb Q}(z))\)，而正代数轨道不碰
\(A\) 或 \(A^{-1}\) 的极点；因此这里确实是 Nishioka 定理意义下的正则点。

### 21.3 多倍率纯性：任意有限个几何尾部全部排除

第 21.2 节还可以借助 Adamczewski--Faverjon 的多变量 Mahler 纯性定理，
去掉“所有几何链具有同一倍率”的限制。

先考虑有限多个尾部乘积

\[
F_s(z)=\prod_{j\ge0}A_s(z^{q_s^j}),
\qquad q_s\ge2,
\]

其中每个 \(A_s\) 都是有限个 \(R(z^M)\) 的非负整数次幂之积，并且
\(A_s\ne1\)。第 21.2 节的实轴绕圈引理逐个给出

\[
F_s(z)\notin\mathbb C(z).
\]

每个 \(F_s\) 又是 \(q_s\)-Mahler 函数，所以由有理/超越二分定理及正则点
特殊值定理，

\[
F_s(1/10)\text{ 是超越数}.
\]

在倍率集合上定义等价关系

\[
q\sim q'
\quad\Longleftrightarrow\quad
q^u=(q')^v\text{ 对某些 }u,v\ge1.
\]

同一个等价类中的所有整数倍率都是某个共同整数 \(r\ge2\) 的幂。事实上，
把各整数的素因子指数写成向量，幂相等正好意味着这些向量在
\(\mathbb Q\) 上共线；取同一直线上的本原非负整数向量即可得到共同底数
\(r\)。

对一个等价类，写 \(q_s=r^{u_s}\)。兼顾各条链的最终周期后，取一个共同
指数 \(U\)，使所有相关倍率都是 \(r^U\) 的分层子序列。按指数剩余类分拆，
整个等价类的乘积便可重新写成

\[
G(z)=\prod_{j\ge0}B(z^{(r^U)^j}),
\]

其中 \(B\) 仍是有限个 \(R(z^M)\) 的非负整数次幂之积。故第 21.2 节再次
给出

\[
G(1/10)\text{ 是超越数}.
\]

不同等价类所对应的共同 Mahler 倍率 \(L_1,\ldots,L_v\) 两两乘法无关。
Adamczewski--Faverjon 的“独立变换纯性定理”说明：若
\(G_\nu\) 是 \(L_\nu\)-Mahler 函数，\(L_\nu\) 两两乘法无关，并且这些函数
在代数点处有定义，那么

\[
G_1(1/10),\ldots,G_v(1/10)
\]

要么其中一个属于系数数域，要么它们在
\(\overline{\mathbb Q}\) 上代数独立。这里每一个值已由上一段证明为超越数，
所以第一种情形不可能，因而它们代数独立。特别地，

\[
\prod_{\nu=1}^vG_\nu(1/10)
\]

是超越数。

另一方面，若 Machin 系数除去有限前缀后只支撑在有限多条

\[
M_s q_s^j\qquad(q_s\ge2)
\]

上，并且每条链上的数字关于 \(j\) 最终周期，那么尾部余角乘积恰是上述
有限个 \(G_\nu(1/10)\) 的乘积。完整乘积等于 \(i\)，有限前缀属于
\(\mathbb Q(i)\)，所以这个尾部乘积必须是代数数，与纯性定理矛盾。于是

\[
\boxed{
\begin{gathered}
\text{Machin 系数不可能在充分大处只落在任意有限多条}\\
M_s q_s^j\text{ 上，并在每条链上呈现任意最终周期数字模式。}
\end{gathered}}
\]

这里的倍率 \(q_s\) 无须相同，也无须两两乘法无关；乘法相关的倍率先归并，
乘法无关的组再由纯性定理分离。这严格包含第 21.2 节以及此前的全部几何链
排除结论。

新增参考：

- B. Adamczewski, C. Faverjon, *Mahler's Method in Several Variables and
  Finite Automata*, arXiv:2012.08283, Theorem 1.1(ii) and the
  “Purity--Independent transformations” theorem.

### 21.4 任意无限支撑都会产生自然边界

实轴绕圈论证其实不依赖几何支撑。对任意

\[
c_m\in\{0,\ldots,9\}
\]

且有无穷多个非零项的序列，定义

\[
\mathcal P_{\boldsymbol c}(z)
=\prod_{m\ge1}R(z^m)^{c_m}.
\]

因为 \(\log R(w)=O(w)\) 在 \(w=0\) 附近成立，所以该乘积在单位圆内局部
一致收敛并且没有零点。对 \(0<x<1\)，

\[
\mathcal P_{\boldsymbol c}(x)
=\exp\left(2i\sum_{m\ge1}c_m\arctan(x^m)\right).
\]

括号内的相位连续、严格递增，并由单调收敛定理在 \(x\uparrow1\) 时趋于
\(+\infty\)。因此 \(\mathcal P_{\boldsymbol c}(x)\) 没有径向极限，特别地
\(z=1\) 是奇点，函数在原点的 Taylor 级数收敛半径恰为 1。

还有一个整数系数结构。由

\[
R(z)=1+2\sum_{k\ge1}i^kz^k
\]

可知

\[
\mathcal P_{\boldsymbol c}(z)\in\mathbb Z[i][[z]].
\]

逐系数复共轭满足

\[
\overline{\mathcal P_{\boldsymbol c}}(z)
=\mathcal P_{\boldsymbol c}(z)^{-1},
\]

所以

\[
U(z)=\mathcal P_{\boldsymbol c}(z)
     +\mathcal P_{\boldsymbol c}(z)^{-1},
\qquad
V(z)=\frac{\mathcal P_{\boldsymbol c}(z)
     -\mathcal P_{\boldsymbol c}(z)^{-1}}{i}
\]

都属于 \(\mathbb Z[[z]]\)。如果 \(U,V\) 都是有理函数，那么
\(\mathcal P_{\boldsymbol c}=(U+iV)/2\) 也是有理函数，与实轴绕圈矛盾。
故 \(U,V\) 中至少一个不是有理函数。这个非有理的整数系数级数不可能有
大于 1 的收敛半径，否则 Cauchy 估计会迫使其整数系数最终全为零；因此
其收敛半径正好为 1。

Pólya--Carlson 定理于是说明这个非有理的 \(U\) 或 \(V\) 以整个单位圆为
自然边界。如果 \(\mathcal P_{\boldsymbol c}\) 能亚纯延拓穿过单位圆上的某段
圆弧，就可缩短圆弧以避开其有限个零极点；在那里
\(\mathcal P_{\boldsymbol c}^{-1}\)、\(U\)、\(V\) 也都解析延拓，矛盾。故

\[
\boxed{
\mathcal P_{\boldsymbol c}(z)
\text{ 以单位圆为亚纯自然边界，并在 }\mathbb C(z)\text{ 上超越}.}
\]

这对实际 Machin 系数无条件成立，因为第 17 节已证明其非零项有无穷多个。
它没有单独证明

\[
\mathcal P_{\boldsymbol c}(1/10)=i
\]

不可能；一个超越函数当然可能在特殊代数点取代数值。它的作用是把剩余问题
精确隔离出来：只要再从系数结构导出一个在 \(1/10\) 正则的 Mahler 型函数
方程，函数超越性便可由特殊值定理传递到该点并立即产生矛盾。

特别地，对实际 Machin 系数已经可以记录如下抽象排除式：

\[
\boxed{
\text{对任意 }L\ge2,\quad
\mathcal P_{\boldsymbol c}(z)
\text{ 不可能属于一个在 }z=1/10\text{ 正则的 }L\text{-Mahler 系统}.}
\]

否则自然边界结论先保证
\(\mathcal P_{\boldsymbol c}\) 是超越 Mahler 函数，Nishioka 正则点定理再迫使
\(\mathcal P_{\boldsymbol c}(1/10)\) 超越；但实际恒等式给出该值等于 \(i\)。
第 21.2--21.3 节的具体几何链定理，正是这个抽象排除式的一批显式实例。

## 22. 反正切权重中的精确进位模板

为了理解 Machin 系数与普通十进制之间的进位，可以先问一个局部问题：
把单个权重

\[
\alpha_n=\arctan(10^{-n})
\]

用后续权重 \(\alpha_{n+1},\alpha_{n+2},\ldots\) 按同一个贪心规则展开，会
得到什么数字？

记这串数字为 \(b_j^{(n)}\)，即

\[
\alpha_n=\sum_{j\ge1}b_j^{(n)}\alpha_{n+j},
\qquad b_j^{(n)}\in\{0,\ldots,9\}.
\]

令 \(x=10^{-n}\)。先对任意 \(L\le2n\) 使用
\(\arctan t<t\) 和 \(\arctan x>x-x^3/3\)，得到

\[
9\sum_{j=1}^{L}\alpha_{n+j}
<9\sum_{j=1}^{2n}x10^{-j}
=x-x^3
<\alpha_n.
\]

所以前 \(2n\) 次都还能完整减去九个下一层权重：

\[
b_1^{(n)}=\cdots=b_{2n}^{(n)}=9.
\]

减去这些项后的余角为

\[
\rho_n=\alpha_n-9\sum_{j=1}^{2n}\alpha_{n+j}.
\]

利用交错级数界

\[
t-\frac{t^3}{3}<\arctan t
<t-\frac{t^3}{3}+\frac{t^5}{5}
\qquad(0<t\le1/10),
\]

下界直接给出

\[
\rho_n>\frac23x^3
>6\arctan(x^3/10)=6\alpha_{3n+1}.
\]

另一方面，

\[
\begin{aligned}
\rho_n
&<\frac23x^3+\frac{x^5}{5}
  +3x^3\sum_{j=1}^{2n}10^{-3j}\\
&<\left(\frac23+\frac1{500}+\frac1{333}\right)x^3
<7\arctan(x^3/10).
\end{aligned}
\]

因此下一位严格等于 6。也就是说，

\[
\boxed{
b_1^{(n)}\cdots b_{2n+1}^{(n)}
=\underbrace{99\cdots99}_{2n\text{ 个}}6.}
\]

这个 6 后面还有稳定模板。由反正切级数逐项计算，

\[
\frac{\rho_n}{\alpha_{3n}}
\longrightarrow
\frac23+\frac1{333}
=\frac{223}{333}
=0.\overline{669}.
\]

同时，对每个固定 \(j\)，

\[
\frac{\alpha_{3n+j-1}}{\alpha_{3n+j}}\longrightarrow10.
\]

而 \(223/333\) 的十进制移位轨道是周期的，并且不碰任何数字分界点。
所以贪心取整在一个固定长度内对充分大的 \(n\) 稳定。严格地说，对每个固定
\(K\)，存在 \(n_0(K)\)，使得 \(n\ge n_0(K)\) 时，

\[
\boxed{
b_{2n+1}^{(n)}\cdots b_{2n+K}^{(n)}
\text{ 等于 }0.\overline{669}\text{ 的前 }K\text{ 位}.}
\]

还可以把“固定 \(K\)”加强到线性长度。上面的级数计算实际给出

\[
\left|
\frac{\rho_n}{\alpha_{3n}}-\frac{223}{333}
\right|=O(10^{-2n}),
\]

而从第 \(3n\) 层开始的乘数与 10 的差只有 \(O(10^{-6n})\)。误差经过
\(k\) 次移位至多放大为 \(O(10^{k-2n})\)。另一方面，
\(223/333\) 的三个循环状态是

\[
\frac{223}{333},\qquad\frac{232}{333},\qquad\frac{322}{333},
\]

它们与十进制取整边界的距离有统一正下界。因此存在绝对常数 \(C\)，使所有
充分大的 \(n\) 都满足

\[
\boxed{
b_{2n+1}^{(n)}\cdots b_{4n-C}^{(n)}
\text{ 与周期词 }669669\cdots\text{ 完全一致}.}
\]

也就是说，尺度 \(n\) 的一个单位不仅先产生 \(2n\) 个 9，随后还会产生
长度 \(2n-O(1)\) 的确定周期块 669。

这给实际 Machin 系数一个立即可用的限制。第 \(n\) 层结束后的余角
\(\theta_n\) 严格小于 \(\alpha_n\)，而二者随后都按同一组权重做贪心展开。
因此若实际尾部的前 \(2n\) 位全为 9，下一位至多为 6：

\[
\boxed{
c_{n+1}=\cdots=c_{3n}=9
\quad\Longrightarrow\quad
c_{3n+1}\le6.}
\]

特别地，

\[
\boxed{\text{从位置 }n+1\text{ 开始的连续 9 段长度不超过 }2n.}
\]

这是一族此前没有记录的无条件禁块。它仍只约束辅助 Machin 系数，不直接
约束 \(\pi\) 的普通十进制数字；但它揭示了两种展开之间第一个精确的分层
进位模板：尺度 \(n\) 的一个单位先在尺度 \(3n\) 前产生 \(2n\) 个 9，
随后出现由三次项决定的周期 669，更高的五次、七次项只在更远尺度继续
修正。

## 23. 进位修正是一个维数恰为 \(1/3\) 的同步 Cantor 编码

令

\[
\delta_m=10^{-m}-\arctan(10^{-m})>0,
\qquad
\Delta(\boldsymbol c)=\sum_{m\ge1}c_m\delta_m.
\]

于是辅助十进制数

\[
C(\boldsymbol c)=\sum_{m\ge1}c_m10^{-m}
\]

与反正切值之间有精确关系

\[
\sum_{m\ge1}c_m\arctan(10^{-m})
=C(\boldsymbol c)-\Delta(\boldsymbol c).
\]

对实际 Machin 系数，这就是

\[
\boxed{\frac{\pi}{4}=C(\boldsymbol c)-\Delta(\boldsymbol c).}
\]

交错级数立即给出

\[
\frac13\,10^{-3m}-\frac15\,10^{-5m}
<\delta_m
<\frac13\,10^{-3m}.
\]

因此，若只保留前 \(M\) 个系数，

\[
\Delta_M=\sum_{m\le M}c_m\delta_m,
\]

则尾部满足统一估计

\[
\boxed{
0<\Delta(\boldsymbol c)-\Delta_M
<9\sum_{m>M}\frac13\,10^{-3m}
=\frac1{333}\,10^{-3M}.}
\]

换言之，修正数的前约 \(3M\) 位只需要前 \(M\) 个 Machin 系数。等价地，
若

\[
K_M=\sum_{m\le M}c_m\arctan(10^{-m}),
\qquad
y_M=\sum_{j\ge1}c_{M+j}10^{-j},
\]

那么

\[
\boxed{
0<
\left(K_M+10^{-M}y_M\right)-\frac{\pi}{4}
<\frac1{333}\,10^{-3M}.}
\]

这把“反正切展开接近普通十进制”精确到三倍尺度，而不只是
\(\beta_m\to10\) 的定性说法。

这个编码还有强分离性。设两串数字 \(\boldsymbol a,\boldsymbol b\) 首次在
第 \(m\) 位不同。首项差至少为 \(\delta_m\)，而所有更晚位的最大抵消量为

\[
9\sum_{k>m}\delta_k
<\frac1{333}\,10^{-3m}.
\]

又因 \(10^{-m}\le1/10\)，

\[
\delta_m>
\left(\frac13-\frac1{500}\right)10^{-3m}.
\]

所以可取绝对常数得到

\[
\boxed{
\frac14\,10^{-3m}
<
|\Delta(\boldsymbol a)-\Delta(\boldsymbol b)|
<
4\,10^{-3m}.}
\]

特别地，\(\Delta\) 对数字序列是单射；在通常的符号距离
\(d(\boldsymbol a,\boldsymbol b)=10^{-m}\) 下，它与距离的三次方双边可比。
因此所有可能修正数组成的集合

\[
\mathcal K_\Delta=
\left\{
\sum_{m\ge1}a_m\delta_m:
a_m\in\{0,\ldots,9\}
\right\}
\]

是一个非自治但强分离的 Cantor 集，并且覆盖数与质量分布估计同时给出

\[
\boxed{
\dim_H\mathcal K_\Delta
=\overline{\dim}_B\mathcal K_\Delta
=\frac{\log10}{\log1000}
=\frac13.}
\]

所以普通十进制并不是被一个同等信息量的未知数任意扰动，而是

\[
\text{辅助十进制 }C
\quad-\quad
\text{一个信息尺度压缩三倍的同步修正 }\Delta.
\]

不过，维数 \(1/3\) 本身还不能推出数字稠密性。原因是这里需要研究的是单个
同步编码对

\[
C(\boldsymbol c)-\Delta(\boldsymbol c)
\]

的作用，而不是两个独立集合的典型差。一个低维、但与
\(\boldsymbol c\) 完全相关的进位流，原则上仍能系统地改变某些数字块。
因此下一步必须利用这种同步关系或高斯有理状态；单独引用“小修正”或
“低维修正”仍然不够。

### 23.1 正确的熵不等式，以及静态维数为何仍然不够

令 \(T(x)=10x\bmod1\)。对

\[
C=C(\boldsymbol c),\qquad
\Delta=\Delta(\boldsymbol c),\qquad
\frac{\pi}{4}=C-\Delta,
\]

取任意一列共同经验测度

\[
\frac1N\sum_{n<N}\delta_{(T^nC,T^n\Delta)}
\]

的弱极限 \(\nu\)。记它的两个边缘为 \(\mu_C,\mu_\Delta\)，并记差映射
\((x,y)\mapsto x-y\) 的推前为 \(\mu_{\pi/4}\)。线性变换

\[
(x,y)\longmapsto(x-y,y)
\]

是二维环面的自同构，并与 \(T\times T\) 交换。由因子熵单调性和连接熵的
次可加性，

\[
\begin{aligned}
h_\nu(T\times T)
&\ge h_{\mu_C}(T),\\
h_\nu(T\times T)
&\le h_{\mu_{\pi/4}}(T)+h_{\mu_\Delta}(T).
\end{aligned}
\]

所以得到严格桥梁

\[
\boxed{
h_{\mu_{\pi/4}}(T)
\ge h_{\mu_C}(T)-h_{\mu_\Delta}(T).}
\]

若能证明修正轨道总满足

\[
h_{\mu_\Delta}(T)\le\frac13\log10,
\]

那么任何熵大于 \((1/3)\log10\) 的辅助系数轨道都会迫使
\(\pi\) 的十进制极限测度具有正熵。这会把问题推进到 Rudolph--Johnson
型刚性定理附近。

但第 23 节的静态维数结论不能推出这个动态熵界。原因是
\(\mathcal K_\Delta\) 只描述数值集合本身，而单个低维集合中的点仍可能有
很复杂的十进制移位轨道。这里障碍尤其具体：写

\[
\Delta
=\sum_{m\le M}c_m\delta_m
 +\sum_{m>M}c_m\delta_m.
\]

第二项确实只含三倍压缩后的新信息，但第一项是有限个固定数

\[
\delta_m=10^{-m}-\arctan(10^{-m})
\]

之和。对 \(n\ge m\)，有理项 \(10^{n-m}\) 在模 1 后消失，因此
\(T^n\delta_m\) 的轨道问题就是

\[
\{-10^n\arctan(10^{-m})\}.
\]

即使最简单的 \(\arctan(1/10)\)，目前也不知道它的十进制轨道是否具有
正熵、是否稠密，甚至是否包含每个有限数字词。有限前缀因而可能携带未知的
全部动态熵，不能从 \(\dim_H\mathcal K_\Delta=1/3\) 中删掉。

所以“信息尺度压缩三倍”给出了精确的静态结构，却没有自动给出动态熵压缩。
要继续使用这条熵不等式，必须另外控制有限高斯对数

\[
\sum_{m\le M}c_m\arctan(10^{-m})
\]

的十进制轨道；而这已经包含“代数数的对数是否数字稠密”这一现阶段同样
未知的问题。

## 24. Möbius--反正切反演给出的精确代数旋转取位法

前面的障碍说明，直接研究有限个高斯对数的十进制轨道仍然过难。不过可以
反过来构造一个与十进制单位 \(10^{-N}\) 极高阶接近、同时指数仍为代数数的
角度。这样能把普通十进制前缀转成一个完全代数的越界问题。

令 \(\chi_4\) 为模 4 的非平凡实特征：

\[
\chi_4(r)=(-1)^{(r-1)/2}\qquad(r\text{ 为奇数}).
\]

由

\[
\arctan z
=\sum_{\substack{n\ge1\\n\ {\rm odd}}}
\frac{\chi_4(n)}n z^n
\]

和 Möbius 反演，可以得到解析恒等式

\[
\boxed{
z=
\sum_{\substack{r\ge1\\r\ {\rm odd}}}
\frac{\mu(r)\chi_4(r)}r\arctan(z^r)
\qquad(|z|<1).}
\]

证明只需比较 \(z^n\) 的系数。因为 \(\chi_4(n)/n\) 在奇数上完全乘法，
该系数为

\[
\frac{\chi_4(n)}n\sum_{r\mid n}\mu(r),
\]

所以 \(n=1\) 时等于 1，其余全部为 0。绝对收敛允许交换求和。

取前四个非零项，定义

\[
w(z)=
\arctan z
+\frac13\arctan(z^3)
-\frac15\arctan(z^5)
+\frac17\arctan(z^7).
\]

由于 \(r=9\) 的 Möbius 系数为零，而下一个非零项是
\(r=11\)，有

\[
z-w(z)
=\frac1{11}\arctan(z^{11})
+O(z^{13}).
\]

对 \(0<z\le1/10\) 直接估计尾和即可得到

\[
\boxed{0<z-w(z)<\frac1{10}z^{11}.}
\]

现在令

\[
x_N=10^{-N},\qquad w_N=w(x_N),
\]

并定义整数

\[
D_N=
\max\left\{
0\le k\le10^N:
\tan(k w_N)<1
\right\}.
\]

这个定义不需要读取 \(\pi\) 的十进制数字。事实上，

\[
105w_N=
105\arctan x_N
+35\arctan(x_N^3)
-21\arctan(x_N^5)
+15\arctan(x_N^7),
\]

所以

\[
\exp(210i w_N)
=R(x_N)^{105}R(x_N^3)^{35}
 R(x_N^5)^{-21}R(x_N^7)^{15}
\in\mathbb Q(i).
\]

因此 \(e^{2iw_N}\)、\(\tan(k w_N)\) 都是代数数。又因为
\(0<w_N<x_N\)，对 \(0\le k\le10^N\) 有

\[
0\le k w_N<1<\frac\pi2.
\]

在这个区间上正切严格递增，故 \(D_N\) 可以只用代数数的实序比较来精确
确定。有限 Machin 公式不可能性保证不会出现
\(\tan(k w_N)=1\) 的边界等号。

下面证明 \(D_N\) 最终就是 \(\pi/4\) 的普通十进制前缀。记

\[
X_N=\frac{\pi}{4x_N}=10^N\frac\pi4,
\qquad
Y_N=\frac{\pi}{4w_N}.
\]

由 \(0<x_N-w_N<x_N^{11}/10\) 可得

\[
0<Y_N-X_N<x_N^9
\]

对充分大的 \(N\) 成立。并且由正切的单调性，

\[
D_N=\lfloor Y_N\rfloor.
\]

如果 \(\lfloor X_N\rfloor\ne\lfloor Y_N\rfloor\)，就存在整数 \(a\) 满足

\[
0<a-X_N<x_N^9.
\]

乘回 \(x_N=10^{-N}\) 后得到

\[
\left|\frac\pi4-\frac{a}{10^N}\right|
<10^{-10N}.
\]

但 \(\pi/4\) 的无理数度与 \(\pi\) 相同，而目前已知

\[
\mu(\pi)<7.104<10.
\]

所以这种指数 10 的十进制有理逼近对充分大的 \(N\) 不可能出现。最终得到

\[
\boxed{
D_N=
\left\lfloor10^N\frac\pi4\right\rfloor
\qquad(N\text{ 充分大}).}
\]

这是一种严格的、非数值猜测式的取位归约：\(\pi/4\) 的前 \(N\) 位等于
一个显式代数数 \(e^{2iw_N}\) 的微小旋转首次越过角度 \(\pi/4\) 之前的
步数。所有比较都能转成固定次数的代数数运算；无理数度只负责排除最终可能
出现的一位进位歧义。

它仍没有证明每个有限词都会出现，因为这还要求控制

\[
D_{N+k}-10^kD_N
\]

在 \(0,\ldots,10^k-1\) 中的取值。新收益在于，这个普通十进制块问题已经被
转换成一族显式高斯代数旋转的越界时间差，而不再含未知的反正切进位尾项。
下一步可以直接研究这些代数旋转之间随 \(N\mapsto N+1\) 的关系。

### 24.1 相邻精度之间的纯代数数字递推

上面的构造还能直接给出下一位。由展开式

\[
w(z)=z-\frac1{11}z^{11}+O(z^{13})
\]

可得

\[
\eta_N:=10w_{N+1}-w_N
=\frac{1-10^{-10}}{11}x_N^{11}
+O(x_N^{13})>0
\]

对充分大的 \(N\) 成立。

定义越界前的余角

\[
\rho_N=\frac\pi4-D_Nw_N.
\]

因为 \(D_N=\lfloor\pi/(4w_N)\rfloor\)，有

\[
0<\rho_N<w_N.
\]

而且它虽然含有 \(\pi\)，其复指数却是显式代数数：

\[
\boxed{
e^{2i\rho_N}
=i\,e^{-2iD_Nw_N}
\in\overline{\mathbb Q}.}
\]

记 \(\pi/4\) 的下一位为

\[
d_{N+1}=D_{N+1}-10D_N\in\{0,\ldots,9\}.
\]

对任意 \(j\in\{0,\ldots,9\}\)，

\[
\begin{aligned}
(10D_N+j)w_{N+1}<\frac\pi4
&\Longleftrightarrow
D_N(w_N+\eta_N)+jw_{N+1}<D_Nw_N+\rho_N\\
&\Longleftrightarrow
D_N\eta_N+jw_{N+1}<\rho_N.
\end{aligned}
\]

因此得到精确递推

\[
\boxed{
d_{N+1}
=\max\left\{
0\le j\le9:
D_N\eta_N+jw_{N+1}<\rho_N
\right\}.}
\]

这里出现的每个角都有代数复指数：

\[
e^{2iw_N}\in\overline{\mathbb Q},\qquad
e^{2i\eta_N}
=e^{20iw_{N+1}}e^{-2iw_N}\in\overline{\mathbb Q},\qquad
e^{2i\rho_N}\in\overline{\mathbb Q}.
\]

并且所有待比较的角都落在一个已知的小区间内，所以可以通过正切的单调性
把比较转成代数实数的符号判定。由此，充分大位置后的普通十进制数字满足
一个不再调用 \(\pi\) 数值近似的纯代数递推。

对长度 \(k\) 的数字块，迭代后得到

\[
D_{N+k}-10^kD_N,
\]

它完全由这组随 \(N\) 缩放的代数旋转状态决定。当前尚缺的正是一个统一
分布定理：证明这些状态产生的越界时间差遍历
\(0,\ldots,10^k-1\)。但与原始问题相比，未知对象已经从 \(\pi\) 的实数
小数轨道换成了明确给出的代数数幂与符号比较。

还可以把递推压成一个乘法余角状态。令

\[
\zeta_N=e^{2iw_N},\qquad
u_N=e^{2i\rho_N}=i\zeta_N^{-D_N},\qquad
q_N=\frac{\zeta_{N+1}^{10}}{\zeta_N}=e^{2i\eta_N}.
\]

则

\[
\boxed{
u_{N+1}
=u_Nq_N^{-D_N}\zeta_{N+1}^{-d_{N+1}}.}
\]

数字 \(d_{N+1}\) 正是唯一使新状态满足

\[
0<\arg u_{N+1}<2w_{N+1}
\]

的 \(0,\ldots,9\) 中的整数。并且

\[
\zeta_N^{105}\in\mathbb Q(i),
\]

所以所有旋转数的代数次数都有与 \(N\) 无关的统一上界。这个有界次数的
代数乘法 cocycle，是后续尝试原始素因子或模素理想方法时最具体的对象。

### 24.2 不同精度的旋转数具有无限乘法秩

上述旋转并没有落入某个有限生成的乘法群。事实上，令

\[
A_N=\zeta_N^{105}
=R(10^{-N})^{105}
 R(10^{-3N})^{35}
 R(10^{-5N})^{-21}
 R(10^{-7N})^{15}
\in\mathbb Q(i).
\]

对每个 \(N\ge1\)，Bang--Zsigmondy 定理给
\(10^{28N}-1\) 一个原始素因子 \(p_N\)，满足

\[
\operatorname{ord}_{p_N}(10)=28N.
\]

特别地 \(p_N\equiv1\pmod4\)，所以它在 \(\mathbb Z[i]\) 中分裂。选择一个
高斯素因子 \(\mathfrak p_N\)，使模 \(\mathfrak p_N\) 时

\[
10^{7N}=i.
\]

于是 \(\mathfrak p_N\) 出现在

\[
R(10^{-7N})
=\frac{10^{7N}+i}{10^{7N}-i}
\]

的分母中，并在 \(A_N\) 中具有非零赋值。

另一方面，若 \(M<N\) 且 \(r\in\{1,3,5,7\}\)，那么

\[
4rM<28N.
\]

如果同一个 \(\mathfrak p_N\) 出现在
\(R(10^{-rM})\) 中，就会有
\(10^{rM}=\pm i\pmod{\mathfrak p_N}\)，从而

\[
\operatorname{ord}_{p_N}(10)\mid4rM,
\]

与其阶等于 \(28N\) 矛盾。因此

\[
v_{\mathfrak p_N}(A_M)=0\quad(M<N),
\qquad
v_{\mathfrak p_N}(A_N)\ne0.
\]

在任意有限乘法关系中取最大的下标，使用这个新赋值便得到该下标的指数必须
为零，再向下归纳。因此

\[
\boxed{A_1,A_2,A_3,\ldots\text{ 在 }\mathbb Q(i)^\times
\text{ 中乘法独立}.}
\]

若 \(\prod_N\zeta_N^{e_N}=1\)，两边取 105 次幂就得到 \(A_N\) 之间的关系，
所以还有

\[
\boxed{\zeta_1,\zeta_2,\zeta_3,\ldots
\text{ 也是乘法独立的代数数}.}
\]

由 Kronecker 定理，任取有限多个不同的 \(N_1,\ldots,N_s\)，共同幂轨道

\[
k\longmapsto
(\zeta_{N_1}^k,\ldots,\zeta_{N_s}^k)
\]

在相应的单位环面中稠密。这个结论尚不能直接控制各自不同的首次越界时间
\(D_{N_j}\)，但它严格排除了“这些代数旋转暗中来自同一个有限秩周期结构”
的可能性。

### 24.3 乘法独立本身不能控制首次越界数字

上一节的乘法独立性很强，但还不能被误当成越界时间的随机性。事实上可以
构造一个直接反例模板。

任取整数序列 \(H_N\)，只要求

\[
a10^N\le H_N\le b10^N
\]

对某些固定 \(0<a<b<1\) 成立。考虑开区间

\[
I_N=
\left(
\frac{\pi}{4(H_N+1)},
\frac{\pi}{4H_N}
\right).
\]

因为有理数在实数中稠密，可以选 \(t_N\in\mathbb Q_{>0}\)，使

\[
\arctan t_N\in I_N.
\]

令

\[
\xi_N=R(t_N)=\frac{1+it_N}{1-it_N}\in\mathbb Q(i).
\]

则 \(\xi_N=e^{2i\arctan t_N}\) 的代数次数至多 2，而且
\(\arctan t_N\asymp10^{-N}\)。区间的定义严格给出

\[
H_N\arctan t_N<\frac\pi4
<(H_N+1)\arctan t_N,
\]

所以

\[
\boxed{
H_N=
\max\{k:\tan(k\arctan t_N)<1\}.}
\]

因此首次越界时间的十进制数字可以事先任意指定。

还可以同时强制这些 \(\xi_N\) 乘法独立。递归地选取一个此前未使用的高斯
素数 \(\mathfrak p_N\)。在由 \(I_N\) 对应的窄角锥中，格
\(\mathfrak p_N\mathbb Z[i]\) 含有无穷多个格点 \(B+iA\)。取其中一个并令
\(t_N=A/B\)，就使 \(\mathfrak p_N\) 出现在

\[
\xi_N=\frac{B+iA}{B-iA}
\]

的赋值中，而不出现在此前的旋转数中。逐个使用新赋值便得到乘法独立性。
用基本格点计数还可把 \(A,B\) 取到
\(\exp(O(N))\) 的高度范围内，因为角锥宽度为 \(10^{-2N+O(1)}\)。

所以以下性质合在一起仍然不够：

\[
\begin{gathered}
\deg\xi_N=O(1),\qquad
h(\xi_N)=O(N),\qquad
\arg\xi_N\asymp10^{-N},\\
\xi_1,\xi_2,\ldots\text{ 乘法独立}.
\end{gathered}
\]

它们允许任意预设的首次越界数字。第 24 节若要真正推进，必须使用特殊公式

\[
w_N=w(10^{-N})
\]

在相邻 \(N\) 之间给出的解析关系，而不能只调用 Kronecker 定理或一般代数
独立性。

### 24.4 更简单的纯有理版本：截断 \(\tan z\)

Möbius--反正切反演保留了漂亮的高斯因子分解，但若目标只是精确恢复普通
十进制前缀，还可以把构造进一步简化到纯有理运算。

取 \(\tan z\) 的 9 次 Taylor 截断

\[
P(z)=
z+\frac{z^3}{3}
+\frac{2z^5}{15}
+\frac{17z^7}{315}
+\frac{62z^9}{2835},
\]

并令

\[
v(z)=\arctan P(z).
\]

\(\tan z\) 的 Taylor 系数全为正，所以 \(P(z)<\tan z\) 对 \(z>0\) 成立。
在复圆 \(|z|=1\) 上，用

\[
|\sin z|\le\sinh1,\qquad
|\cos z|\ge2-\cosh1
\]

作 Cauchy 估计，可把 11 次以后的 Taylor 尾统一界为

\[
0<\tan z-P(z)<3z^{11}
\qquad(0<z\le1/10).
\]

由于反正切导数小于 1，

\[
\boxed{0<z-v(z)<3z^{11}.}
\]

现在令

\[
x_N=10^{-N},\qquad
t_N=P(x_N)\in\mathbb Q,\qquad
v_N=\arctan t_N,
\]

并定义

\[
E_N=
\max\left\{
0\le k\le10^N:
\tan(kv_N)<1
\right\}.
\]

这里的每次比较都是纯有理比较。事实上，从
\(\tan v_N=t_N\in\mathbb Q\) 出发，反复使用

\[
\tan((k+1)v_N)
=\frac{\tan(kv_N)+t_N}
{1-t_N\tan(kv_N)}
\]

便得到 \(\tan(kv_N)\in\mathbb Q\)。而 \(0<v_N<x_N\)，所以
\(kv_N<1<\pi/2\) 对 \(k\le10^N\) 成立，正切没有分支歧义。

边界等号也不可能发生。若
\(\tan(kv_N)=1\)，则

\[
R(t_N)^k=i.
\]

这会使 \(R(t_N)\in\mathbb Q(i)\) 成为单位根；但
\(\mathbb Q(i)\) 中的单位根只有
\(\pm1,\pm i\)，与 \(0<t_N<1/10\) 矛盾。

记

\[
X_N=\frac{\pi}{4x_N},\qquad
Z_N=\frac{\pi}{4v_N}.
\]

由 \(0<x_N-v_N<3x_N^{11}\) 得

\[
0<Z_N-X_N=O(x_N^9),
\]

并且

\[
E_N=\lfloor Z_N\rfloor.
\]

若 \(\lfloor X_N\rfloor\ne\lfloor Z_N\rfloor\)，就会有某个整数 \(a\)
满足

\[
\left|\frac\pi4-\frac{a}{10^N}\right|
=O(10^{-10N}).
\]

这仍与 \(\mu(\pi)<7.104\) 矛盾。因此

\[
\boxed{
E_N=
\left\lfloor10^N\frac\pi4\right\rfloor
\qquad(N\text{ 充分大}).}
\]

所以 π 的充分长十进制前缀可以严格地由以下数据产生：

\[
t_N=P(10^{-N})\in\mathbb Q,
\]

以及纯有理的多角正切递推，找出首次满足
\(\tan(k\arctan t_N)\ge1\) 的 \(k\)。第 24 节的 Möbius 版本适合原始
素因子分析；本节版本则把“精确取位”本身降到了有理整数算术。

相邻精度也有纯有理余角状态。令

\[
\sigma_N=\frac\pi4-E_Nv_N.
\]

则

\[
\tan\sigma_N
=\frac{1-\tan(E_Nv_N)}
{1+\tan(E_Nv_N)}
\in\mathbb Q.
\]

因此下一位同样可以通过有限次有理 Möbius 变换决定。剩余困难不是取位
是否精确，而是证明这些明确的有理状态所产生的数字块最终遍历全部
\(10^k\) 种可能。

### 24.5 最小阶版本：\([4/4]\) Padé 逼近已经足够

上一节使用 9 次 Taylor 多项式得到误差 \(O(z^{11})\)。利用 π 当前的
无理数度上界，其实只需误差 \(O(z^9)\)，因为最终会产生指数 8 的有理
逼近，而

\[
8>7.103205334137\ldots.
\]

取 \(e^z\) 的对角 Padé 逼近

\[
\frac{P_4(z)}{P_4(-z)}
=e^z+O(z^9),
\]

其中

\[
P_4(z)=
1+\frac z2+\frac{3z^2}{28}
+\frac{z^3}{84}+\frac{z^4}{1680}.
\]

代入 \(z=2ix\)，令

\[
H(x)=P_4(2ix)
=1-\frac37x^2+\frac1{105}x^4
+i\left(x-\frac2{21}x^3\right).
\]

对正的小 \(x\)，写

\[
\frac{H(x)}{\overline{H(x)}}=e^{2iv(x)},
\qquad 0<v(x)<\frac\pi2.
\]

Padé 余项给出

\[
\boxed{v(x)=x+O(x^9).}
\]

并且

\[
\tan v(x)
=\frac{x-\frac2{21}x^3}
{1-\frac37x^2+\frac1{105}x^4}
\in\mathbb Q
\]

只要 \(x\in\mathbb Q\)。

令

\[
x_N=10^{-N},\qquad v_N=v(x_N),
\]

以及

\[
F_N=
\max\left\{
0\le k\le10^N:
\tan(kv_N)<1
\right\}.
\]

完全照第 24.4 节的论证，

\[
\frac{\pi}{4v_N}
-\frac{\pi}{4x_N}
=O(x_N^7).
\]

如果两个整数部分不同，就会产生

\[
\left|\frac\pi4-\frac a{10^N}\right|
=O(10^{-8N})
\]

的有理逼近，与 \(\mu(\pi)<8\) 矛盾。因此

\[
\boxed{
F_N=
\left\lfloor10^N\frac\pi4\right\rfloor
\qquad(N\text{ 充分大}).}
\]

这个版本只涉及四次多项式。把分母清掉并令 \(X=10^N\)，可取显式高斯整数

\[
\boxed{
G_N=
\left(105X^4-45X^2+1\right)
+i\left(105X^3-10X\right).}
\]

因为

\[
\frac{G_N}{\overline{G_N}}=e^{2iv_N},
\]

\(\tan(kv_N)\) 可由 \(G_N^k\) 的实部、虚部作纯整数比较。于是充分长的
π 十进制前缀被归约为：

\[
\boxed{
\text{求最末一个 }k\le10^N
\text{，使 }G_N^k/\overline{G_N}^k
\text{ 的辐角小于 }\pi/2.}
\]

其中边界 \(\pi/2\) 对应高斯方向 \(i\)，仍只需比较整数实部与虚部。
相较于第 24 节最初的 105 次根旋转，这个 Padé 版本的次数、系数和数域都
降到了最低限度，并把下一阶段的算术对象明确为四次高斯多项式值
\(G(10^N)\)。

### 24.6 同一个高斯幂同时编码阿基米德越界与 10-adic 数字

令 \(X=10^N\)。第 24.5 节的高斯整数还可写成

\[
G_N
=1-10iX-45X^2+105iX^3+105X^4.
\]

因此

\[
G_N\equiv1-10iX\pmod{X^2\mathbb Z[i]}.
\]

对任意整数 \(k\)，二项式展开给出

\[
\boxed{
G_N^k\equiv1-10ikX
\pmod{X^2\mathbb Z[i]}.}
\]

现在取实际越界指数

\[
D_N=\left\lfloor10^N\frac\pi4\right\rfloor
\]

并写

\[
G_N^{D_N}=U_N+iV_N.
\]

一方面，阿基米德角度满足

\[
0<D_Nv_N<\frac\pi4<(D_N+1)v_N,
\]

所以 \(G_N^{D_N}\) 位于第一象限对角线下方：

\[
\boxed{0<V_N<U_N.}
\]

另一方面，10-adic 同余给出

\[
U_N\equiv1\pmod{X^2},
\qquad
V_N\equiv-10D_NX\pmod{X^2}.
\]

因为 \(X=10^N\)，可除去 \(10X=10^{N+1}\)，得到

\[
\boxed{
-\frac{V_N}{10^{N+1}}
\equiv D_N
\pmod{10^{N-1}}.}
\]

特别地，对每个固定 \(k\) 和所有充分大的 \(N>k\)，

\[
\boxed{
D_N\bmod10^k
=
\left(
-\frac{\operatorname{Im}(G_N^{D_N})}{10^{N+1}}
\right)\bmod10^k.}
\]

左边正是 \(\pi/4\) 在第 \(N-k+1,\ldots,N\) 位的长度 \(k\) 数字块。
这已经给出原问题的一个充分条件。还可以作一个简单缩放，使同余直接编码
\(\pi\) 而不是 \(\pi/4\)。

具体地，把第 24.5 节的输入改成

\[
z_N=\frac{10^{-N}}4,
\]

并令

\[
\widehat v_N=v(z_N),\qquad
\widehat D_N=
\max\left\{
0\le k\le4\cdot10^N:
\tan(k\widehat v_N)<1
\right\}.
\]

因为

\[
\frac{\pi}{4z_N}=10^N\pi
\]

且 \(\widehat v_N-z_N=O(z_N^9)\)，同一个无理数度论证给出

\[
\boxed{
\widehat D_N=\lfloor10^N\pi\rfloor
\qquad(N\text{ 充分大}).}
\]

令 \(X=10^N\)、\(Y=4X\)，并定义

\[
\widehat G_N=
\left(105Y^4-45Y^2+1\right)
+i\left(105Y^3-10Y\right).
\]

若

\[
\widehat G_N^{\widehat D_N}
=\widehat U_N+i\widehat V_N,
\]

则阿基米德条件仍为

\[
0<\widehat V_N<\widehat U_N.
\]

而

\[
\widehat G_N
\equiv1-40iX\pmod{16X^2\mathbb Z[i]}
\]

给出

\[
\widehat V_N
\equiv-40\widehat D_NX\pmod{16X^2}.
\]

除以 \(40X\) 后，

\[
\boxed{
-\frac{\widehat V_N}{40\cdot10^N}
\equiv\widehat D_N
\pmod{4\cdot10^{N-1}}.}
\]

因此对每个固定 \(k<N\)，

\[
\boxed{
\lfloor10^N\pi\rfloor\bmod10^k
=
\left(
-\frac{\operatorname{Im}
(\widehat G_N^{\lfloor10^N\pi\rfloor})}
{40\cdot10^N}
\right)\bmod10^k.}
\]

这正是 π 在第 \(N-k+1,\ldots,N\) 位的长度 \(k\) 数字块。于是原问题得到
一个完全显式的等价目标：对每个
\(a\in\{0,\ldots,10^k-1\}\)，寻找某个 \(N\)，使同时满足

\[
\begin{cases}
0<\operatorname{Im}(\widehat G_N^{\widehat D_N})
 <\operatorname{Re}(\widehat G_N^{\widehat D_N}),\\[2mm]
-\operatorname{Im}(\widehat G_N^{\widehat D_N})/(40\cdot10^N)
\equiv a\pmod{10^k}.
\end{cases}
\]

第一行是实嵌入中的首次越界条件，第二行是同一个高斯幂在
\(2\)-adic 与 \(5\)-adic 方向的精确数字同余。这样，普通十进制块不再只是
一个实数小数问题，而被放进了同一代数整数的阿基米德/非阿基米德联合状态。

目前仍缺少一个强逼近或遍历定理，保证这些联合状态的第二个坐标遍历全部
模 \(10^k\) 剩余类；但这是第一次得到直接作用于 π 普通数字块、而不是辅助
Machin 系数的高斯同余公式。

## 25. 一个更直接的判据：Furstenberg 乘子只要降到次线性即可

第 4 节已经知道，所有数

\[
2^m\pi\qquad(m\ge0)
\]

的十进制词合在一起包含每个有限词。这里可以定量问：为了补齐所有长度
\(L\) 的词，最大需要用到多大的 \(m\)？

对任意无理数 \(x\)，定义 \(M_x(L)\) 为最小非负整数 \(M\)，使

\[
x,2x,\ldots,2^Mx
\]

的全部十进制展开合在一起包含所有 \(10^L\) 个长度 \(L\) 的词。
Furstenberg 定理保证 \(M_x(L)<\infty\)。

下面证明一个严格的次线性判据：

\[
\boxed{
\{10^nx\}\text{ 稠密}
\quad\Longleftrightarrow\quad
\liminf_{L\to\infty}\frac{M_x(L)}L=0.}
\]

正向是显然的：若 \(x\) 自己包含所有词，则 \(M_x(L)=0\)。

反过来，设 \(x\) 的十进制轨道闭包 \(X\) 是真子集。于是存在一个有限词
\(W\) 不在 \(X\) 中。令 \(Y_W\) 为禁止 \(W\) 的有限型子移位，则

\[
X\subseteq Y_W,
\]

并且存在常数 \(C>0\)、\(\lambda<10\)，使其长度 \(n\) 语言复杂度满足

\[
p_X(n)\le p_{Y_W}(n)\le C\lambda^n.
\]

现在固定 \(q=2^m\)，并令

\[
s=\lceil\log_{10}q\rceil.
\]

一个长度 \(L+s\) 的十进制柱区间在乘 \(q\) 后长度不超过 \(10^{-L}\)，
所以其像至多穿过常数个长度 \(L\) 的柱区间。因此 \(qx\) 的轨道闭包中
出现的长度 \(L\) 词数量至多为

\[
3p_X(L+s)
\le3C\lambda^{L+\lceil m\log_{10}2\rceil}.
\]

把 \(0\le m\le M\) 的语言合并，词数至多

\[
3C(M+1)\lambda^{L+M\log_{10}2+1}.
\]

因为 \(\lambda<10\)，可以选一个只依赖于禁词 \(W\) 的
\(\gamma_W>0\)，使

\[
\lambda^{1+\gamma_W\log_{10}2}<10.
\]

于是当 \(M\le\gamma_WL\) 且 \(L\) 充分大时，上面的总词数严格小于
\(10^L\)。所以

\[
\boxed{
x\text{ 漏掉某个有限词}
\quad\Longrightarrow\quad
M_x(L)>\gamma_WL
\text{ 对所有充分大的 }L\text{ 成立}.}
\]

这就证明了次线性判据。对 π 而言，原问题现在可以替换为：

\[
\boxed{\text{证明 }M_\pi(L)=o(L)\text{，甚至只需沿一个子序列成立}.}
\]

这个目标比要求直接固定 \(m=0\) 弱得多，但仍足以迫使 π 自己的轨道闭包
等于整个圆。

### 25.1 现有效 Furstenberg 速率离次线性仍然极远

Bourgain--Lindenstrauss--Michel--Venkatesh 的有效定理适用于具有有限
无理数度的数，因此适用于 π。其 Theorem 1.8 给出：存在
\(\kappa>0\)，使

\[
\{10^s2^t\pi:s,t\le N\}
\]

是

\[
(\log\log N)^{-\kappa}
\]

稠密的。

若要保证命中每个长度 \(L\) 的十进制柱区间，需要该尺度小于
\(10^{-L}\)。这要求

\[
\log\log N>10^{L/\kappa},
\]

即现有上界至少呈现

\[
N>\exp\!\left(\exp(10^{cL})\right)
\]

这一级别的增长。它当然推出 \(M_\pi(L)\) 有限，却离所需的
\(o(L)\) 相差多个指数层。

因此有效 Furstenberg 路线的缺口已经量化得很明确：不是再改善一个常数，
而是要把当前多重指数级的乘子范围降到次线性。任何能对 π 的特殊算术结构
做到这一点的结果，都会立即解决“包含每个有限数字串”这个原问题。

上面的线性常数还可以只用禁词长度显式给出。若
\(|W|=r\)，只检查互不重叠的长度 \(r\) 位置就有

\[
p_{Y_W}(n)
\le10^{r-1}(10^r-1)^{\lfloor n/r\rfloor}.
\]

所以可取

\[
\lambda_r=(10^r-1)^{1/r}
=10(1-10^{-r})^{1/r}.
\]

例如任取

\[
\boxed{
0<\gamma_r<
\frac1{2\log_{10}2}
\left(
\frac{\log10}{\log\lambda_r}-1
\right)}
\]

都能保证：若 \(x\) 漏掉某个长度 \(r\) 的词，则

\[
M_x(L)>\gamma_rL
\]

对充分大的 \(L\) 成立。渐近地，

\[
\gamma_r\asymp\frac{10^{-r}}{r\log2}.
\]

禁词越长，所需线性斜率可以很小，但始终严格为正；这正是为什么
\(M_\pi(L)=o(L)\) 已足够排除任意长度的禁词。

新增参考：

- J. Bourgain, E. Lindenstrauss, P. Michel, A. Venkatesh,
  *Some Effective Results for ×a ×b*, Ergodic Theory and Dynamical
  Systems 29 (2009), 1705--1722,
  DOI: 10.1017/S0143385708000898, Theorem 1.8.
- D. Gayfulin, N. Moshchevitin,
  *On Furstenberg's Diophantine Result*, Moscow Journal of Combinatorics
  and Number Theory 12 (2023), 259--272, arXiv:2301.08212.
  该文给出 BLMV 有效结果的简化显式证明，并未把
  \((\log\log N)^{-\kappa}\) 提升到第 25 节所需的次线性范围。

### 25.2 与 Padé 高斯状态合并后的二参数目标

第 24.5--24.6 节的构造不只适用于 π，也可同时处理全部
\(2^m\pi\)。令

\[
Q_{m,n}=2^m10^n,\qquad
Y_{m,n}=4Q_{m,n},
\]

并仍取

\[
G(Y)=
\left(105Y^4-45Y^2+1\right)
+i\left(105Y^3-10Y\right).
\]

把 Padé 小角取为

\[
v_{m,n}=v(Y_{m,n}^{-1}).
\]

定义纯有理越界时间

\[
D_{m,n}
=\max\left\{
0\le k\le4Q_{m,n}:
\tan(kv_{m,n})<1
\right\}.
\]

因为

\[
\frac{\pi}{4Y_{m,n}^{-1}}
=Q_{m,n}\pi
\]

且 Padé 误差会在整数部分不同的情形下产生指数 8 的有理逼近，所以

\[
\boxed{
D_{m,n}=\lfloor2^m10^n\pi\rfloor}
\]

对充分大的 \(Q_{m,n}\) 成立。

写

\[
G(Y_{m,n})^{D_{m,n}}
=U_{m,n}+iV_{m,n}.
\]

阿基米德越界条件为

\[
0<V_{m,n}<U_{m,n}.
\]

而

\[
G(Y)\equiv1-10iY\pmod{Y^2\mathbb Z[i]}
\]

给出

\[
\boxed{
-\frac{V_{m,n}}{10Y_{m,n}}
\equiv D_{m,n}
\pmod{Y_{m,n}/10}.}
\]

当 \(n>L\) 时，模数 \(Y_{m,n}/10\) 含有因子 \(10^L\)，所以

\[
D_{m,n}\bmod10^L
\]

即 \(2^m\pi\) 在截至第 \(n\) 位处的长度 \(L\) 数字块，完全由上述高斯
同余恢复。

因此第 25 节的次线性判据可等价写成：对每个固定长度 \(L\) 和每个
\(a\bmod10^L\)，找到

\[
m=o(L),\qquad n>L,
\]

使

\[
\begin{cases}
0<V_{m,n}<U_{m,n},\\[1mm]
-V_{m,n}/(10Y_{m,n})\equiv a\pmod{10^L}.
\end{cases}
\]

这里 \(D_{m,n}\) 由有理正切越界定义，\(G(Y_{m,n})\) 是显式四次高斯
多项式值。这样，所需的“有效 Furstenberg 次线性化”已经完全翻译成一个
二参数 \((2^m10^n)\) 上的阿基米德/10-adic 联合分布问题。

### 25.3 乘子增长率直接给出轨道熵下界

第 25 节的计数还可保留常数。令 \(E_x\) 为 \(x\) 的十进制轨道闭包，并记

\[
h_x=h_{\rm top}(T|_{E_x}).
\]

假设沿某个 \(L_j\to\infty\) 的子序列有

\[
\frac{M_x(L_j)}{L_j}\longrightarrow\gamma<\infty.
\]

因为前 \(M_x(L_j)\) 个乘子必须合起来覆盖全部 \(10^{L_j}\) 个词，而
乘 \(2^m\) 后的长度 \(L_j\) 语言至多由原语言的

\[
L_j+\lceil m\log_{10}2\rceil
\]

位决定，所以

\[
10^{L_j}
\le
3(M_x(L_j)+1)\,
p_{E_x}\!\left(
L_j+\lceil M_x(L_j)\log_{10}2\rceil
\right).
\]

利用

\[
\lim_{n\to\infty}\frac1n\log p_{E_x}(n)=h_x
\]

并除以 \(L_j\)，得到

\[
\boxed{
h_x\ge
\frac{\log10}
{1+\gamma\log_{10}2}.}
\]

因此：

\[
\begin{array}{c|c}
M_x(L)=O(L)&h_x>0,\\
M_x(L)=o(L)&h_x=\log10\text{，从而 }E_x=[0,1).
\end{array}
\]

后一行使用了一个事实：十位全移位的任意真闭子移位都会禁止某个有限词，
因而其熵严格小于 \(\log10\)。

这给出一个分级研究目标。对 π 而言，即使暂时只能把有效 Furstenberg
乘子范围从多重指数降到 \(O(L)\)，也会首次无条件证明十进制轨道闭包具有
正拓扑熵；继续把线性常数压到 0，便完成全部数字词的证明。

### 25.4 正熵会迫使每个词被正密度的 \(2^m\) 命中

还有一个测度版本可与上一节配合。设 \(E_x\) 的拓扑熵为 \(h_x>0\)，并在
\(E_x\) 上取一个熵为 \(h_x\) 的 \(T(x)=10x\) 不变测度 \(\mu\)。
对 \(M\ge1\) 定义

\[
\nu_M=\frac1M\sum_{m=0}^{M-1}(2^m)_*\mu.
\]

乘 \(2^m\) 是一个与 \(T\) 交换的有限对一因子，因此不改变
\(T\)-测度熵：

\[
h_{(2^m)_*\mu}(T)=h_\mu(T)=h_x.
\]

熵对不变测度是仿射的，所以

\[
h_{\nu_M}(T)=h_x.
\]

任意弱极限 \(\nu\) 同时在乘 2 和乘 10 下不变。又因为乘 10 是扩张映射，
测度熵上半连续，从而

\[
h_\nu(T)\ge h_x.
\]

把 \(\nu\) 分解成乘 2、乘 10 联合作用的遍历分量。Rudolph--Johnson
刚性定理说明，每个具有正 \(T\)-熵的分量只能是 Lebesgue 测度。于是

\[
\nu=a\lambda+(1-a)\nu_0,
\qquad
a\ge\frac{h_x}{\log10},
\]

其中 \(\nu_0\) 的 \(T\)-熵为零。

因此对任意十进制柱区间 \(I_W\)，

\[
\liminf_{M\to\infty}
\frac1M\sum_{m<M}(2^m)_*\mu(I_W)
\ge
\frac{h_x}{\log10}|I_W|.
\]

若 \((2^m)_*\mu(I_W)>0\)，则
\(2^mE_x\cap I_W\ne\varnothing\)，也就是词 \(W\) 出现在 \(2^mx\) 中。
因为每项质量至多为 1，得到

\[
\boxed{
\underline d\left\{
m\ge0:W\text{ 出现在 }2^mx
\right\}
\ge
\frac{h_x}{\log10}\,10^{-|W|}.}
\]

所以一旦能先把 \(M_\pi(L)\) 压到线性并由第 25.3 节得到 \(h_\pi>0\)，
Furstenberg 联合轨道中的每个词就不只是“某个乘子能命中”，而是会被正下
密度的二次幂乘子命中。剩下的最后困难仍是把这些命中从变化的 \(m\) 拉回
\(m=0\)。

## 26. 与最初 Furstenberg 归约闭环的纯有理判据

第 4 节已经把原问题严格归约为

\[
\pi\text{ 包含每个有限十进制词}
\quad\Longleftrightarrow\quad
\liminf_{n\to\infty}\|(10^n-2)\pi\|=0.
\]

第 24.5 节的 Padé 旋转可以把右侧完全改写成有理数序列。

令

\[
Q_n=10^n-2,\qquad
z_n=\frac1{4Q_n},
\]

并取

\[
t_n=
\frac{z_n-\frac2{21}z_n^3}
{1-\frac37z_n^2+\frac1{105}z_n^4}
\in\mathbb Q,
\qquad
v_n=\arctan t_n.
\]

由 \([4/4]\) Padé 逼近，

\[
v_n=z_n+O(z_n^9).
\]

定义整数

\[
D_n=
\max\left\{
0\le k\le4Q_n:
\tan(kv_n)<1
\right\}.
\]

所有 \(\tan(kv_n)\) 都由有理多角公式得到，因此 \(D_n\) 是纯有理算术定义
的。若它与 \(\lfloor Q_n\pi\rfloor\) 不同，就会产生

\[
\left|\pi-\frac a{Q_n}\right|=O(Q_n^{-8}),
\]

与 \(\mu(\pi)<8\) 矛盾。故

\[
\boxed{D_n=\lfloor Q_n\pi\rfloor}
\]

对充分大的 \(n\) 成立。

再令

\[
T_n=\tan(D_nv_n)\in\mathbb Q,
\qquad
r_n=\tan\left(\frac\pi4-D_nv_n\right)
=\frac{1-T_n}{1+T_n}\in\mathbb Q.
\]

因为

\[
0<\frac\pi4-D_nv_n<v_n\asymp Q_n^{-1},
\]

且 \(\tan u-u=O(u^3)\)，有

\[
4Q_nr_n
=Q_n\pi-D_n+O(Q_n^{-2})
=\{Q_n\pi\}+O(Q_n^{-2}).
\]

因此得到与原问题完全等价的纯有理判据：

\[
\boxed{
\pi\text{ 包含每个有限十进制词}
\quad\Longleftrightarrow\quad
\liminf_{n\to\infty}
\operatorname{dist}(4Q_nr_n,\mathbb Z)=0.}
\]

这里 \(Q_n,D_n,T_n,r_n\) 全部由整数和有理数递推定义，不需要调用 π 的
小数展开或数值近似。

### 26.1 高斯整数的对角间隙形式

令

\[
Y_n=4Q_n
\]

并取第 24.5 节的高斯整数

\[
G_n=
\left(105Y_n^4-45Y_n^2+1\right)
+i\left(105Y_n^3-10Y_n\right).
\]

写

\[
G_n^{D_n}=A_n+iB_n.
\]

因为 \(\arg G_n=v_n\)，有

\[
T_n=\frac{B_n}{A_n},
\qquad
r_n=\frac{A_n-B_n}{A_n+B_n}.
\]

于是最终判据还可写成

\[
\boxed{
\liminf_{n\to\infty}
\operatorname{dist}\left(
4Q_n\frac{A_n-B_n}{A_n+B_n},
\mathbb Z
\right)=0.}
\]

并且首次越界保证

\[
0<A_n-B_n<A_n+B_n.
\]

所以这里只需证明规范化对角间隙

\[
4Q_n\frac{A_n-B_n}{A_n+B_n}
\]

无限次靠近区间端点 0 或 1。原来的 π 十进制稠密性问题由此被改写成：
一列显式高斯多项式值提升到显式有理越界指数后，其实嵌入中的对角间隙是否
具有端点回返。

这个归约没有自动证明端点回返；但它与第 4 节的目标完全等价，并且未知对象
已经变成整数幂、整数加减乘除及一个实不等式，适合继续尝试原始素因子、
模素理想和线性形式估计。

### 26.2 代数双曲作用的现有密度定理仍不能处理这条切片

还核查了 Gorodnik--Kadyrov 关于代数数、双曲作用与模 1 稠密的定理
（Journal of Number Theory 2012）。其典型结论允许

\[
\left\{
\sum_{j=1}^k\lambda_j^m\mu_j^n\xi_j:
m,n\ge0
\right\}
\]

中的系数 \(\xi_j\) 为任意实数；因此原则上可以取 \(\xi_j=\pi\)。
但密度来自两个独立指数 \(m,n\) 的高秩作用。取
\((\lambda,\mu)=(10,2)\) 时，它重新得到的正是 Furstenberg 联合轨道

\[
\{10^n2^m\pi\}.
\]

本节需要的却是单参数切片

\[
\{(10^n-2)\pi\}.
\]

常数项 \(-2\pi\) 对应特征值 1，破坏了定理所要求的双曲性；把两个指数
绑在一条曲线上也不再属于其高秩作用结论。现有证明没有给出足以控制这种
切片的 shrinking-target 估计。

同样，Baker 型线性形式定理只会给

\[
\left|
4Q_n\frac{A_n-B_n}{A_n+B_n}-j
\right|
\]

在非零时的下界，而原问题需要证明它对某些 \(n\) 有任意小的上界。
方向正好相反。因此当前没有可直接套用的代数对数密度定理来完成第 26 节的
端点回返。

新增参考：

- A. Gorodnik, S. Kadyrov,
  *Algebraic Numbers, Hyperbolicity, and Density Modulo One*,
  Journal of Number Theory 132 (2012), 2499--2509,
  arXiv:1109.0183, DOI: 10.1016/j.jnt.2012.05.018.

## 27. 乘积在 \(1/10\) 处的精确零点给出整系数进位状态

第 21.4 节定义了

\[
P(z)=\prod_{m\ge1}
\left(\frac{1+iz^m}{1-iz^m}\right)^{c_m}
=\sum_{n\ge0}p_nz^n,
\qquad p_n\in\mathbb Z[i].
\]

由反正切展开本身，

\[
P(1/10)=
\exp\left(2i\sum_{m\ge1}c_m\arctan(10^{-m})\right)=i.
\]

所以形式幂级数 \(P(z)-i\) 在普通复数意义下有精确因子
\(1-10z\)。定义

\[
\frac{P(z)-i}{1-10z}=\sum_{n\ge0}q_nz^n.
\]

逐项比较系数得到完全整数化的递推

\[
\boxed{
q_0=1-i,
\qquad
q_n=p_n+10q_{n-1}\quad(n\ge1),
\qquad q_n\in\mathbb Z[i].}
\]

由于 \(P(1/10)-i=0\)，同一个状态还具有尾和表达式

\[
\boxed{
q_n=-\sum_{j\ge1}\frac{p_{n+j}}{10^j}.}
\]

这个表达式说明递推中表面上的十倍膨胀被后续乘积系数精确抵消。
这种抵消不是数值近似，而是由 \(P(1/10)=i\) 强迫的整系数进位恒等式。

还可以严格控制该进位的大小。对 \(r=e^{-t}\) 有

\[
\max_{|z|=r}|P(z)|
\le
\prod_{m\ge1}
\left(\frac{1+r^m}{1-r^m}\right)^9,
\]

而

\[
\sum_{m\ge1}\frac{r^m}{1-r^m}
=O\left(t^{-1}\log\frac1t\right).
\]

在 Cauchy 系数估计中取
\(t\asymp\sqrt{\log n/n}\)，可得

\[
|p_n|
\le
\exp\bigl(O(\sqrt{n\log n})\bigr).
\]

再代入尾和公式，得到

\[
\boxed{
|q_n|
\le
\exp\bigl(O(\sqrt{n\log n})\bigr)=e^{o(n)}.}
\]

因此实际 Machin 系数序列等价地生成了一条次指数增长的高斯整数轨道；
对一般系数序列，递推 \(q_n=p_n+10q_{n-1}\) 通常会保留 \(10^n\)
量级的增长。

### 27.1 归一化进位的模 10 剩余类精确决定下一位

由

\[
\frac{1+iw}{1-iw}
=1+2\sum_{k\ge1}(iw)^k
\]

可知 \(p_n\in2\mathbb Z[i]\) 对每个 \(n\ge1\) 成立，进而
\(q_n\in2\mathbb Z[i]\)。令

\[
s_n=\frac{q_n}{2}\in\mathbb Z[i]
\qquad(n\ge1).
\]

在 \(p_n\) 中，位置 \(n\) 的新因子只能通过一次项贡献到 \(z^n\)，故有

\[
p_n=2ic_n+\Phi_n(c_1,\ldots,c_{n-1}),
\qquad
\Phi_n\in2\mathbb Z[i].
\]

对 \(n\ge2\)，把进位递推除以 2 并模 10 化简，得到

\[
\boxed{
s_n
\equiv
ic_n+\frac{\Phi_n(c_1,\ldots,c_{n-1})}{2}
\pmod{10\mathbb Z[i]}.}
\]

因为乘以 \(i\) 在 \(\mathbb Z[i]/10\mathbb Z[i]\) 中可逆，且
\(c_n\in\{0,\ldots,9\}\)，所以在已知旧前缀后，\(s_n\bmod10\)
唯一决定 \(c_n\)。这把系数序列改写成了一个精确的高斯整数进位编码：

\[
\boxed{
\text{次指数状态 }s_n
+\text{ 旧前缀}
\quad\Longrightarrow\quad
\text{下一位 }c_n.}
\]

目前仍不能由此推出任意词出现。障碍是
\(\Phi_n(c_1,\ldots,c_{n-1})\) 具有无界记忆，而
\(s_n=e^{o(n)}\) 虽远小于 \(10^n\)，却仍不落在有限状态空间中。
因此“漏掉一个词”尚未转化成会迫使 \(s_n\) 指数增长的谱半径定理。

### 27.2 单位圆恒等式强迫一个二重零点和二阶整数进位

第 27 节只使用了 \(P(1/10)=i\)，还没有使用 \(P\) 在实轴上的单位模性质。
定义两个实整系数级数

\[
U(z)=P(z)+P(z)^{-1},
\qquad
V(z)=\frac{P(z)-P(z)^{-1}}{i}.
\]

它们满足恒等式

\[
\boxed{U(z)^2+V(z)^2=4.}
\]

在 \(z=1/10\) 处，

\[
U(1/10)=0,
\qquad
V(1/10)=2.
\]

若

\[
H(x)=\sum_{m\ge1}c_m\arctan(x^m),
\]

则 \(U(x)=2\cos(2H(x))\)。由于 \(H'(1/10)>0\)，\(U\) 在
\(1/10\) 处是单零点。于是存在 \(U_1(z)\in\mathbb Z[[z]]\) 使

\[
U(z)=(1-10z)U_1(z).
\]

再由

\[
(V-2)(V+2)=-U^2
\]

可知 \(V-2\) 在 \(1/10\) 处恰有二重零点。因此

\[
\boxed{
V(z)-2=(1-10z)^2W(z),
\qquad W(z)\in\mathbb Z[[z]].}
\]

这里整系数性来自对常数项为 1 的多项式 \((1-10z)^2\) 作形式除法。
代回单位圆恒等式还得到精确关系

\[
\boxed{
W(z)(V(z)+2)=-U_1(z)^2.}
\]

这也可直接从第一层复进位看出。写

\[
P(z)=i+(1-10z)Q(z),
\qquad
Q(z)=A(z)+iB(z),
\]

其中 \(A,B\in\mathbb Z[[z]]\)。由 \(P\overline P=1\) 有

\[
2B+(1-10z)(A^2+B^2)=0.
\]

所以 \(B=(1-10z)C\)，并得到形式 Pell 型方程

\[
\boxed{
A(z)^2+2C(z)+(1-10z)^2C(z)^2=0,
\qquad A,C\in\mathbb Z[[z]].}
\]

二阶进位仍然只有次指数增长。若

\[
V(z)-2=\sum_{n\ge0}f_nz^n,
\qquad
W(z)=\sum_{n\ge0}w_nz^n,
\]

则双重零点给出尾和公式

\[
\boxed{
w_n=\sum_{j\ge1}(j-1)\frac{f_{n+j}}{10^j},}
\]

从而同第 27 节一样有

\[
|w_n|=\exp\bigl(O(\sqrt{n\log n})\bigr).
\]

此外 \(f_n\) 中新位置的线性贡献为 \(4c_n\)。对 \(n\ge1\)，
\(w_n\) 被 4 整除；令 \(h_n=w_n/4\)。由

\[
f_n=w_n-20w_{n-1}+100w_{n-2}
\]

可知，对 \(n\ge3\)，在已知旧前缀后，\(h_n\bmod10\) 也唯一决定
\(c_n\)。这把复高斯进位进一步压成了一个实整数二阶进位。

但形式 Pell 方程仍没有把状态降到有限集合：\(A,C\) 的系数保持
\(e^{o(n)}\) 而不是有界，且从 Euler 乘积恢复 \(c_n\) 仍需全部旧系数。
更重要的是，这个二重零点在有限乘积层面本质上只是第一层对角间隙的平方。
若截断乘积对应的高斯整数为 \(X_n+iY_n\)，则

\[
2-V_n
=\frac{2(X_n-Y_n)^2}{X_n^2+Y_n^2}
=4\sin^2\tau_n,
\]

其中 \(\tau_n\) 是剩余角。于是误差从 \(10^{-n}\) 平方为
\(10^{-2n}\) 的同时，有理分母也从约 \(10^{S_n}\) 平方为
\(10^{2S_n}\)；Liouville 型比较仍只给出原来的 \(S_n\ge n\)，没有改善
指数。因此二阶进位给出了新的精确系数恒等式，但没有提供独立的端点上逼近，
也尚未产生足以排除缺词子移位的有限状态谱半径矛盾。

## 28. \(10^n-2\) 使 Padé 高斯底数在非阿基米德方向冻结

第 26 节的高斯整数可视为关于 \(Q\) 的固定多项式

\[
\Gamma(Q)=
1-720Q^2+26880Q^4
+i(-40Q+6720Q^3).
\]

取 \(Q_n=10^n-2\) 时，\(Q_n\equiv-2\pmod{10^n}\)，所以

\[
\boxed{
\Gamma(Q_n)\equiv g\pmod{10^n\mathbb Z[i]},}
\]

其中固定高斯整数为

\[
\boxed{
g=\Gamma(-2)=427201-53680i.}
\]

于是对第 26 节的越界指数
\(D_n=\lfloor Q_n\pi\rfloor\)，若

\[
\Gamma(Q_n)^{D_n}=A_n+iB_n,
\]

便有

\[
\boxed{
A_n+iB_n
\equiv g^{D_n}
\pmod{10^n\mathbb Z[i]}.}
\]

因此原先看起来随 \(n\) 改变的 \(2\)-进、\(5\)-进底数，实际上在精度
\(10^n\) 内全部化成同一个固定底数 \(g\)。

这个固定底数的模阶还能精确计算。直接有

\[
v_2(g-1)=4,
\qquad
v_5(g-1)=1.
\]

由 \(2\)-进、\(5\)-进对数，或等价的提升指数计算，对任意非零整数
\(m\) 有

\[
v_2(g^m-1)=4+v_2(m),
\qquad
v_5(g^m-1)=1+v_5(m).
\]

故对 \(n\ge4\)，

\[
\operatorname{ord}_{2^n}(g)=2^{n-4},
\qquad
\operatorname{ord}_{5^n}(g)=5^{n-1},
\]

从而由中国剩余定理

\[
\boxed{
\operatorname{ord}_{10^n}(g)
=2^{n-4}5^{n-1}
=\frac{10^n}{80}.}
\]

这里模高斯整数的含义是实部、虚部同时取模。特别地，
\(A_n+iB_n\bmod10^n\) 唯一决定

\[
D_n\pmod{10^n/80}.
\]

事实上这里还能从剩余类恢复整个 \(D_n\)，而不只是恢复除常数位数外的
数字。令

\[
M_n=\frac{10^n}{80}.
\]

因为

\[
251<80\pi<252
\]

且

\[
\frac{D_n}{M_n}
=80\pi-\frac{2\pi+\{Q_n\pi\}}{M_n},
\]

所以对充分大的 \(n\) 恒有

\[
\boxed{
D_n=251M_n+r_n,
\qquad 0\le r_n<M_n.}
\]

而 \(r_n\) 正是由 \(g^{D_n}\bmod10^n\) 唯一确定的离散对数剩余类。
因此

\[
\boxed{
A_n+iB_n\pmod{10^n}
\quad\text{唯一决定整个整数 }D_n.}
\]

不过，把这个强化继续化简会暴露出一个严格的闭环。置

\[
\rho=80\pi-251.
\]

则

\[
r_n
=\left\lfloor \rho M_n-2\pi\right\rfloor,
\qquad
\{Q_n\pi\}=\{\rho M_n-2\pi\}.
\]

又因为

\[
M_n=125\cdot10^{n-4},
\]

右侧只是原十进制轨道删去有限多个初始位置后再作一次整数仿射变换。
所以固定底数离散对数虽然精确恢复了全部指数，却没有制造新的分布信息；
它在归一化后严格退化回最初的 \(\{10^n\pi\}\) 问题。

但这仍没有完成第 26 节的端点回返。固定底数模阶控制的是指数
\(D_n\) 的剩余类；需要证明的却是实嵌入中的

\[
4Q_n\frac{A_n-B_n}{A_n+B_n}
\]

无限次靠近 0 或 1。现有乘积公式与 Baker 下界只能防止它“过分接近”，
不能制造所需的上逼近。新的准确目标因此是：建立一个把固定的
\(g^{D_n}\) 非阿基米德轨道与上述实对角间隙耦合起来的真正 adelic
shrinking-target 定理。

本轮核查的 Bundschuh--Shiue--Yu Mahler 型数定理只处理数字拼接形成的
稀疏幂级数，并要求指数间出现极大间隙；它不能应用于这里的稠密 Machin
系数，也没有给出代数指数值 \(P(1/10)=i\) 所需的结论。

## 29. 只用 \(O(n)\) 位有理数的直接十进制取位公式

Padé 高斯幂并不是把 \(\lfloor10^n\pi\rfloor\) 整数化的唯一办法。
Euler 的恒等式

\[
\frac\pi4=\arctan\frac12+\arctan\frac13
\]

给出

\[
\pi=
4\sum_{k\ge0}\frac{(-1)^k}{2k+1}
\left(2^{-(2k+1)}+3^{-(2k+1)}\right).
\]

对 \(n\ge1\) 定义纯有理截断

\[
\boxed{
\Pi_n=
4\sum_{k=0}^{12n-1}\frac{(-1)^k}{2k+1}
\left(2^{-(2k+1)}+3^{-(2k+1)}\right)
\in\mathbb Q.}
\]

因为截断项数 \(12n\) 为偶数，交错级数余项为正，并满足

\[
0<\pi-\Pi_n
<\frac4{24n+1}
\left(2^{-(24n+1)}+3^{-(24n+1)}\right).
\]

令

\[
\Lambda=24\log_{10}2
=7.2247198959\ldots .
\]

则

\[
0<\pi-\Pi_n
<\frac Cn10^{-\Lambda n}
\]

对某个绝对常数 \(C\) 成立。关键是当前已知无理数度上界

\[
\mu(\pi)\le7.1032053341\ldots<\Lambda.
\]

在两者之间固定 \(\nu\)，即

\[
\mu(\pi)<\nu<\Lambda.
\]

若 \(\lfloor10^n\Pi_n\rfloor\ne\lfloor10^n\pi\rfloor\)，由于
\(\Pi_n<\pi\)，两者之间存在一个分母不超过 \(10^n\) 的有理数
\(a/10^n\)，并且

\[
0<\pi-\frac a{10^n}<\pi-\Pi_n<10^{-\nu n}
\]

对充分大的 \(n\) 成立。这与 \(\mu(\pi)<\nu\) 矛盾。因此

\[
\boxed{
\lfloor10^n\pi\rfloor
=\left\lfloor10^n\Pi_n\right\rfloor
\qquad(n\text{ 充分大}).}
\]

同一论证可把分母 \(10^n\) 换成 \(Q_n=10^n-2\)，因为
\(Q_n\asymp10^n\)。所以

\[
\boxed{
\lfloor(10^n-2)\pi\rfloor
=\left\lfloor(10^n-2)\Pi_n\right\rfloor
\qquad(n\text{ 充分大}).}
\]

这比第 24--26 节的高斯幂取位状态小得多。事实上，若

\[
L_n=\operatorname{lcm}(1,3,5,\ldots,24n-1),
\]

则 \(\Pi_n\) 的约分前分母可取为

\[
L_n2^{24n-1}3^{24n-1}.
\]

由 \(\log L_n=O(n)\)，\(\Pi_n\) 的分子、分母都只有 \(O(n)\) 个二进制位。
所以 π 的前 \(n\) 位已经被一个线性尺寸的显式有理数精确编码，不需要
指数高为 \(10^n\) 的高斯整数幂。

### 29.1 一个低高度的纯有理 Furstenberg 端点判据

由上面的同底取整以及

\[
Q_n(\pi-\Pi_n)
=O\left(\frac1n10^{-(\Lambda-1)n}\right)
\longrightarrow0,
\]

得到

\[
\{Q_n\pi\}
=\{Q_n\Pi_n\}+o(1).
\]

因此第 4 节和第 26 节的判据可以改写为

\[
\boxed{
\pi\text{ 包含每个有限十进制词}
\iff
\liminf_{n\to\infty}
\operatorname{dist}\left((10^n-2)\Pi_n,\mathbb Z\right)=0.}
\]

这里 \(\Pi_n\) 是上面只有 \(12n\) 项的显式有理和，且总高度仅为
\(e^{O(n)}\)。这是目前得到的最紧凑的纯有理端点归约。

### 29.2 该有理近似还满足带指数衰减输入的一阶递推

若只需以趋零误差跟踪 \(10^n\pi\)，可以把截断缩短为前 \(2n\) 项。令

\[
\Sigma_n=
4\sum_{k=0}^{2n-1}\frac{(-1)^k}{2k+1}
\left(2^{-(2k+1)}+3^{-(2k+1)}\right),
\qquad
T_n=10^n\Sigma_n.
\]

则

\[
0<10^n\pi-T_n
<\frac{2(5/8)^n+(4/3)(10/81)^n}{4n+1}.
\]

并且 \(T_0=0\)，

\[
\boxed{
T_{n+1}=10T_n+a_n,}
\]

其中显式有理输入为

\[
\boxed{
a_n=
\left(\frac58\right)^n
\left(\frac{20}{4n+1}-\frac5{4n+3}\right)
+\left(\frac{10}{81}\right)^n
\left(\frac{40/3}{4n+1}-\frac{40/27}{4n+3}\right).}
\]

特别地 \(a_n=O((5/8)^n/n)\)，而 \(\{T_n\}\) 与
\(\{10^n\pi\}\) 在圆周上的距离趋于 0。故

\[
\boxed{
\{10^n\pi\}\text{ 稠密}
\iff
\{T_n\}\text{ 稠密}.}
\]

序列 \(a_n\) 是有限个超几何项之和，所以是 P-递归的；由
\(T_{n+1}-10T_n=a_n\)，\(T_n\) 也是显式 P-递归有理序列。

但一般 P-递归性只控制渐近展开和代数生成函数结构，并不控制主导连接常数
乘 \(10^n\) 后的模 1 分布。这里该连接常数恰是 π，所以任何直接声称
“非周期 P-递归有理序列必模 1 稠密”的命题都会被 Pisot 型线性递归等反例
否定。仍需利用这组特定超几何输入的额外算术，而不能只引用 P-递归闭包性质。

### 29.3 用经典 Machin 恒等式可把截断项数降到 \(8n\)

若优先减少项数，可使用

\[
\pi=16\arctan\frac15-4\arctan\frac1{239}.
\]

定义

\[
\mathcal M_n=
16\sum_{k=0}^{6n-1}\frac{(-1)^k}{(2k+1)5^{2k+1}}
-4\sum_{k=0}^{2n-1}\frac{(-1)^k}{(2k+1)239^{2k+1}}.
\]

这里只有 \(8n\) 项，且

\[
|\pi-\mathcal M_n|
<
\frac{16}{(12n+1)5^{12n+1}}
+
\frac4{(4n+1)239^{4n+1}}.
\]

相应的十进制指数为

\[
\min\{12\log_{10}5,\,4\log_{10}239\}
=8.3876400520\ldots
>\mu(\pi).
\]

所以同样有

\[
\boxed{
\lfloor10^n\pi\rfloor
=\lfloor10^n\mathcal M_n\rfloor,
\qquad
\lfloor(10^n-2)\pi\rfloor
=\lfloor(10^n-2)\mathcal M_n\rfloor}
\]

对充分大的 \(n\) 成立。Euler 版本的优点是只出现素数 2、3，便于写出
简单的一阶超几何递推；Machin 版本的优点是项数更少。两者都把问题压到了
线性高度的有理模 1 序列，但目前都缺少能产生上逼近的剩余分布定理。

## 30. 固定两项 Machin 恒等式可把项数压到 \(n\) 以下

第 29.3 节的 \(8n\) 还远非项数极限。取 π 的一个下收敛分数

\[
\frac pq=\frac{833719}{265381}<\pi
\]

并令

\[
a=4q=1061524,
\qquad
m=p=833719,
\qquad
x=\frac1a.
\]

写

\[
(a+i)^m=A+iB,
\]

并定义固定正有理数

\[
\boxed{
y=\frac{A-B}{A+B}.}
\]

因为

\[
m\arctan x<\frac m a=\frac p{4q}<\frac\pi4,
\]

所以 \(A>B>0\)，而正切减法公式给出精确恒等式

\[
\boxed{
\frac\pi4=m\arctan x+\arctan y.}
\]

这里 \(y\) 极小，但它完全由两个固定整数的高斯幂定义，不含 π。
事实上，收敛分数估计和

\[
0<t-\arctan t<\frac{t^3}{3}
\]

给出

\[
\begin{aligned}
0<\frac\pi4-m\arctan\frac1{4q}
&=\frac14\left(\pi-\frac pq\right)
+p\left(\frac1{4q}-\arctan\frac1{4q}\right)\\
&<\frac1{4q^2}+\frac1{48q^2}
=\frac{13}{48q^2}.
\end{aligned}
\]

故

\[
\boxed{
0<y<\frac{13}{24q^2}
=7.6912\ldots\times10^{-12}.}
\]

现在令

\[
N_1(n)=\left\lceil\frac{3n}{5}\right\rceil,
\qquad
N_2(n)=\left\lceil\frac n3\right\rceil
\]

并定义有理截断

\[
\mathcal C_n=
4m\sum_{k=0}^{N_1(n)-1}\frac{(-1)^kx^{2k+1}}{2k+1}
+4\sum_{k=0}^{N_2(n)-1}\frac{(-1)^ky^{2k+1}}{2k+1}.
\]

总项数满足

\[
N_1(n)+N_2(n)
\le\frac{14}{15}n+2<n
\]

对充分大的 \(n\) 成立。两部分余项的十进制指数分别至少为

\[
\frac65\log_{10}a
=7.2311157810\ldots
\]

和

\[
\frac23\log_{10}\frac{24q^2}{13}
=7.4093383612\ldots .
\]

二者都严格大于 \(\mu(\pi)\le7.1032053341\ldots\)。因此与第 29 节
完全相同的无理数度论证给出

\[
\boxed{
\lfloor10^n\pi\rfloor
=\lfloor10^n\mathcal C_n\rfloor,
\qquad
\lfloor(10^n-2)\pi\rfloor
=\lfloor(10^n-2)\mathcal C_n\rfloor}
\]

对充分大的 \(n\) 成立。这是一个总 Taylor 项数最终少于待提取数字位数的
纯有理公式。

### 30.1 项数常数实际上可以任意小

上面的构造可直接推广。任取 π 的下收敛分数 \(p/q\)，置

\[
a=4q,
\qquad m=p,
\qquad
y=\tan\left(\frac\pi4-m\arctan\frac1a\right).
\]

正切加法公式仍说明 \(y\) 是有理数，并且同样有

\[
0<y<\frac{13}{24q^2}.
\]

给定任意 \(\varepsilon>0\)，先固定
\(\nu\) 满足 \(\mu(\pi)<\nu\)，再取充分大的下收敛分母 \(q\)，便能找到
正常数 \(c_1,c_2\) 使

\[
c_1+c_2<\varepsilon,
\]

同时

\[
2c_1\log_{10}(4q)>\nu,
\qquad
2c_2\log_{10}\frac{24q^2}{13}>\nu.
\]

分别截断前 \(\lceil c_1n\rceil\)、\(\lceil c_2n\rceil\) 项，仍能精确得到
\(\lfloor10^n\pi\rfloor\) 和 \(\lfloor(10^n-2)\pi\rfloor\)。所以

\[
\boxed{
\text{对每个 }\varepsilon>0，
\text{存在一个固定两项 Machin 恒等式，}
\text{使 }\varepsilon n+O(1)\text{ 项足以精确取出前 }n\text{ 位。}}
\]

这不是一个实际的亚线性算法：当 \(q\) 增大时，固定有理参数 \(y\) 的
分子、分母预先包含越来越多位，且总有理高度仍为 \(e^{\Theta(n)}\)。
它的意义是严格排除“继续减少 Taylor 项数就会自动带来数字分布定理”这一
方向。即使项数常数任意小，剩余问题仍原封不动地是低高度有理数模 1 的
端点回返。

### 30.2 G-函数值与自动数的现有纯性定理也没有封口

还有一个自然设想是：

\[
\frac\pi4=\arctan(1)
\]

是 G-函数在正则代数点处的值；若 π 的十进制数字由有限自动机生成，则其
数字生成函数是 10-Mahler 函数，而 π 的小数部分是该 Mahler 函数在
\(1/10\) 处的值。若存在一个定理断言“非代数 G-函数值不可能同时是
Mahler 值”，便可立即排除 π 的自动小数。

核查现有 Mahler 纯性、Nishioka 提升定理以及 2025--2026 年关于
E-函数值和 Mahler M-函数值的 Liouville 型不等式后，没有找到这样的
混合值定理。现有纯性定理比较的是不同 Mahler 变换之间的关系；
E-函数与 M-函数的新不等式也是分别在各自类别内部成立。它们不能从

\[
F(1/10)=\pi-3=4\arctan(1)-3
\]

这一单点相等提升为函数关系。

而且，即使将来能证明 π 的数字不是自动序列，也只会排除线性复杂度中的
一个很小子类；漏掉一个固定词的有限型子移位仍含有指数多个前缀和大量
非自动序列。因此这条路线目前既没有可用定理，也不足以单独完成缺词问题。

## 31. 2026 年 refined Diophantine exponent 的适用边界

Nguyen 在 2026 年引入 refined Diophantine exponent
\(\operatorname{Rdio}\)，把两个长块“完全相同”的要求放宽为：除去有限个
总长度为 \(o(n)\) 的误差区间后相同。其主定理说明，当
\(\operatorname{Rdio}>1\) 时，整数基展开对应的数要么落在基域中，要么
超越；定量版本还给出若干 Mahler 分类结论。

对 π 而言，这个结论本身没有产生矛盾，因为 π 已经是超越数。普通的
Diophantine exponent 倒是能由现有无理数度直接控制。记 π 的十进制词为
\(\mathbf d\)。若 \(\operatorname{Dio}(\mathbf d)>\rho\)，则存在越来越长的
前缀，它们在一个长度约为 \(s_n\) 的预周期和周期后，与 π 共享至少
\(t_n\ge\rho s_n\) 位。把该前缀延拓为最终周期小数，便得到分母
\(O(10^{s_n})\)、误差 \(O(10^{-t_n})\) 的有理逼近。因此

\[
\boxed{
\operatorname{Dio}(\mathbf d)
\le\mu(\pi)
\le7.1032053341\ldots .}
\]

这推广了第 3 节只处理一个固定重复词的估计：π 的数字可以出现复杂的
变周期重复，但其渐近“重复长度/描述长度”也不能超过当前无理数度上界。

然而 refined exponent 不能由 \(\mu(\pi)\) 类似控制。Nguyen 的论文证明，
在几何级数位置上修改数字的 lacunary word 可以满足
\(\operatorname{Rdio}=\infty\)，同时对应数字仍可具有有限无理数度。
允许稀疏噪声正是为了忽略那些会破坏普通有理周期逼近的位置。

更关键的是，“漏掉一个固定词”也不迫使
\(\operatorname{Dio}\) 或 \(\operatorname{Rdio}\) 大于 1。例如只使用
\(0,\ldots,8\) 的 Bernoulli 典型序列永久漏掉数字 9；标准大偏差与
Borel--Cantelli 论证说明，几乎每条这样的序列都不存在比例长度的精确或
稀疏噪声重复，因而两个指数都等于最小值 1。

所以新的 refined exponent 能排除 Sturmian、echoing、stuttering、lacunary
等高度重复模型，却不能处理任意缺词子移位。它没有把“禁止一个词”提升为
可与 π 的无理数度或超越性冲突的重复条件。

新增参考：

- Q.-K. Nguyen,
  *Transcendence and Measures via the Refined Diophantine Exponent*,
  arXiv:2605.30606 (2026).

## 32. 缺词会强迫一个显式的线性倍乘斜率

第 16 节的次线性倍乘判据还可以反向定量化。固定一个十进制词
\(w\)，长度为 \(k\)，并记

\[
A_w(N)=\#\{\text{长度为 }N\text{ 且不含 }w\text{ 的十进制词}\}.
\]

有限型子移位的 Perron--Frobenius 理论给出常数
\(1<\lambda_w<10\) 及 \(C_w>0\)，使

\[
A_w(N)\le C_w\lambda_w^N.
\]

置

\[
d_w=\frac{\log\lambda_w}{\log10}<1.
\]

若实数 \(x\) 的十进制展开永远不含 \(w\)，则它的十进制轨道闭包

\[
E_x=\overline{\{10^nx\bmod1:n\ge0\}}
\]

包含在禁词 Cantor 集 \(K_w\) 中。乘法映射
\(y\mapsto2^my\bmod1\) 的 Lipschitz 常数为 \(2^m\)，所以在尺度
\(10^{-L}\) 下，\(2^mE_x\) 所需的区间数至多为

\[
C'_w\lambda_w^L2^{d_wm}.
\]

如果 \(x,2x,\ldots,2^Mx\) 的十进制展开合起来已经包含全部长度
\(L\) 的词，那么

\[
\bigcup_{0\le m\le M}2^mE_x
\]

必须碰到每个长度 \(L\) 的十进制柱集，因而在同一尺度至少需要
\(c10^L\) 个区间。比较上下界得到

\[
10^L
\ll_w
\lambda_w^L2^{d_wM},
\]

也就是

\[
\boxed{
M_x(L)\ge
\frac{(1-d_w)\log10}{d_w\log2}\,L-O_w(1).}
\]

这给第 16 节判据一个严格的“熵间隙版本”：缺掉任何一个词，不仅排斥
\(M_x(L)=o(L)\)，还会强迫一个由禁词自动机谱半径决定的正线性斜率。

不计算自动机也能得到只依赖词长的统一常数。把数字按长度 \(k\) 的对齐块
分组；不含 \(w\) 的序列在每个对齐块上至多有 \(10^k-1\) 种选择，所以

\[
d_w\le d_k:=\frac{\log(10^k-1)}{k\log10}.
\]

因此只要某个长度 \(k\) 的词缺失，就必有

\[
\boxed{
M_x(L)\ge c_kL-O_w(1),
\qquad
c_k=
\frac{\log10}{\log2}
\frac{\log(10^k/(10^k-1))}{\log(10^k-1)}.}
\]

前几个统一斜率为

\[
\begin{array}{c|c}
k&c_k\\ \hline
1&0.1592918906\ldots\\
2&0.0072656414\ldots\\
3&0.0004812087\ldots\\
4&0.0000360696\ldots
\end{array}
\]

所以，例如若 \(\pi\) 漏掉某个单个数字，那么每补齐 \(L\) 位词所需的
二倍乘指数最终至少约为 \(0.15929L\)；若漏掉某个两位词，则至少约为
\(0.007265L\)。这不是正规性的证明，但把需要击破的量从定性的
“可能很慢”压成了一个显式线性屏障。任何能对 \(\pi\) 证明

\[
M_\pi(L_j)<c_kL_j
\]

沿无穷多个 \(L_j\) 成立的算术方法，都会立即排除长度 \(k\) 的缺词；若能让
斜率沿子列趋于零，就一次排除所有有限缺词。

### 32.1 仅靠无理数度不可能跨过这条屏障

这个线性屏障也说明为什么第 31 节的无理数度路线不是常数不够好，而是信息
类型不对。每个非空禁词集合 \(K_w\) 都是正维的图导向自相似集。标准的
极值性定理给出：对它的自然 Markov 测度几乎处处有

\[
\mu(x)=2.
\]

特别地，\(K_w\) 中有不可数多个超越数同时满足最优的通常无理数度
\(\mu(x)=2\)，却永远漏掉 \(w\)。还可同时取到普通和 refined
Diophantine exponent 都等于最小值 1 的点。因此，即使把目前

\[
\mu(\pi)\le7.1032053341\ldots
\]

改进到理论最优值 2，也不能单独推出任何固定词出现。需要的是对
\(10^n\pi\) 这一指定稀疏轨道的上回返，而不是对所有有理分母的下逼近。

### 32.2 2026 年固定素数分母障碍不能传给有限前缀

Kominers 在 2026 年证明了一个新的缺数字有理数判据。若约分后的
\(r/Q\) 在底 \(m\) 的缺数字集合中且 \((Q,m)=1\)，则 Korobov 的周期
数字估计给出

\[
\operatorname{ord}_Q(m)
\le c_{m,D}\operatorname{ord}_{\operatorname{rad}(Q)}(m),
\]

再与素数幂上的阶提升结合，可限制 \(Q\) 的固定素数赋值。它足以证明
\(1/n!\)、超阶乘倒数以及若干乘积序列只会有限次落入缺数字集合。

这条新方法看起来可以接第 29--30 节的有理取位器，但严格检查后有一个不可
绕过的断点：定理使用的是有理数的**整个最终周期**都禁数字；我们的取位器
只保证一个随 \(n\) 变长的有限前缀与 \(\pi\) 相同。

而有限前缀不能继承该分母障碍。事实上，对任意一个可继续的禁词前缀
\(u\)，在禁词自动机中从它的末状态走至某个有向环，再无限重复该环，就得到
一个仍然避开 \(w\) 的最终周期有理数。连接路径和环长都只由 \(w\) 的有限
状态数控制。因此每个长度 \(N\) 的允许前缀都能扩张为

\[
\frac{a}{10^{N+O_w(1)}(10^{\ell}-1)},
\qquad \ell=O_w(1),
\]

的禁词有理数。去掉底数部分以后，其分母甚至有界，但它仍可带任意长的允许
前缀。

所以固定素数判据无法只凭“前 \(N\) 位禁词”约束第 29--30 节取位器的分母；
若要利用它，必须先证明取位器共享的前缀长到覆盖其完整乘法周期，或得到一个
真正适用于不完整周期的 \(O(\log Q)\) 数字分布定理。对一般分子这种定理不
可能成立，因而还必须实质利用 Machin/超几何分子的特殊同余结构。

新增参考：

- S. D. Kominers,
  *A Fixed-Prime Criterion for Reciprocals in Missing-Digit Sets*,
  arXiv:2604.11282 (2026).
- X. Lin, J. Wu, Y. Yang,
  *On Factorial Reciprocals in Cantor Sets*,
  arXiv:2603.24614 (2026).

## 33. 对称 Padé 切片消去共同前缀并给出折叠轨道判据

第 26--28 节只使用了单侧切片 \(10^n-2\)。同时考察
\(10^n-a\) 与 \(10^n+a\) 会出现一个此前没有利用的共轭消元。

### 33.1 目标可以从 \(+2\pi\) 放宽为 \(\pm2\pi\)

先记

\[
E_x=\overline{\{10^nx\bmod1:n\ge0\}}.
\]

若 \(2x\in E_x\)，则连续性与闭性给出 \(2E_x\subset E_x\)。由于乘 2
和乘 10 乘法无关，Furstenberg 闭集定理迫使 \(E_x\) 在 \(x\) 无理时等于
整个圆周。

若 \(-2x\in E_x\)，同理有 \(-2E_x\subset E_x\)，再迭代一次得到
\(4E_x\subset E_x\)。乘 4 和乘 10 仍然乘法无关，所以结论同样是
\(E_x=\mathbb R/\mathbb Z\)。因此对任意无理数 \(x\)，

\[
\boxed{
E_x=\mathbb R/\mathbb Z
\iff
\liminf_{n\to\infty}
\min\bigl(
\|(10^n-2)x\|,
\|(10^n+2)x\|
\bigr)=0.}
\]

把圆周再按反射 \(y\sim-y\) 折叠，并用
\(\|y\|=\operatorname{dist}(y,\mathbb Z)\)，上式等价于

\[
\boxed{
E_x=\mathbb R/\mathbb Z
\iff
\liminf_{n\to\infty}
\left|\,\|10^nx\|-\|2x\|\,\right|=0.}
\]

特别地，

\[
\boxed{
\pi\text{ 包含每个有限十进制词}
\iff
\liminf_n
\left|\,\|10^n\pi\|-\|2\pi\|\,\right|=0.}
\]

这比第 4 节的单侧目标严格更适合对称算术：不再需要区分
\(2\pi\) 与 \(-2\pi\) 两个方向。

### 33.2 \(10^n\pm a\) 的有理越界指标只有一个两值差

沿用第 26 节的四次高斯 Padé 多项式

\[
\Gamma(Q)=
1-720Q^2+26880Q^4
+i(-40Q+6720Q^3).
\]

令 \(v_Q=\arg\Gamma(Q)\)。第 26 节的论证实际上对所有充分大的整数
\(Q\) 一致成立：纯用有理多角公式定义

\[
D(Q)=
\max\{0\le j\le4Q:\tan(jv_Q)<1\},
\]

则由 \(v_Q=(4Q)^{-1}+O(Q^{-9})\) 和 \(\mu(\pi)<8\) 有

\[
\boxed{D(Q)=\lfloor Q\pi\rfloor.}
\]

固定 \(a\ge1\)，置 \(t=10^n\)，并写

\[
D^-_{n,a}=D(t-a),
\qquad
D^+_{n,a}=D(t+a),
\qquad
\delta_{n,a}=D^+_{n,a}-D^-_{n,a}.
\]

若 \(t\pi=P_n+y_n\)，其中 \(P_n\in\mathbb Z\)、\(0<y_n<1\)，则

\[
\delta_{n,a}
=\lfloor y_n+a\pi\rfloor-\lfloor y_n-a\pi\rfloor.
\]

两个取整点之间的距离为 \(2a\pi\)，所以

\[
\boxed{
\delta_{n,a}\in
\{\lfloor2a\pi\rfloor,\ \lfloor2a\pi\rfloor+1\}.}
\]

记

\[
s_n=\|10^n\pi\|,
\qquad
s_a=\|a\pi\|.
\]

上面的两个分支恰好判断 \(s_n\) 位于阈值 \(s_a\) 的哪一侧；方向只取决于
\(\{a\pi\}<1/2\) 还是 \(>1/2\)。特别取 \(a=2\)，因为
\(\{2\pi\}=\|2\pi\|<1/2\)，得到完全显式的二值判据

\[
\boxed{
D(10^n+2)-D(10^n-2)=
\begin{cases}
13,&\|10^n\pi\|<\|2\pi\|,\\
12,&\|10^n\pi\|>\|2\pi\|.
\end{cases}}
\]

等号情形不可能发生，否则 \((10^n\pm2)\pi\) 会是整数。
这已经把折叠轨道相对目标的左右分支改写成了两个纯有理 Padé 越界指标之
差，不需要读取 \(\pi\) 的任何十进制位。

### 33.3 共轭冻结把两值分支压成固定的 10-adic 剩余类

令

\[
g_a=\Gamma(-a),
\qquad
h_a=\frac{\overline{g_a}}{g_a}.
\]

由于 \(\Gamma(-Q)=\overline{\Gamma(Q)}\)，且 \(t=10^n\)，有

\[
\Gamma(t-a)\equiv g_a,
\qquad
\Gamma(t+a)\equiv\overline{g_a}
\pmod{t\mathbb Z[i]}.
\]

所有这些高斯数的实部模 10 都为 1、虚部模 10 都为 0，因而在
\(2\)-进和 \(5\)-进局部化中都是单位。定义相位商

\[
\mathcal R_{n,a}=
\left(
\frac{\Gamma(t-a)}{\overline{\Gamma(t-a)}}
\right)^{D^-_{n,a}}
\left(
\frac{\Gamma(t+a)}{\overline{\Gamma(t+a)}}
\right)^{D^+_{n,a}}.
\]

共同的巨大主指数 \(\lfloor10^n\pi\rfloor\) 在共轭商中精确消掉，留下

\[
\boxed{
\mathcal R_{n,a}
\equiv h_a^{\delta_{n,a}}
\pmod{10^n\mathbb Z[i]}.}
\]

另一方面，若

\[
\varepsilon_Q=\frac\pi4-D(Q)v_Q,
\]

则越界定义给出 \(0<\varepsilon_Q\le v_Q\)。因此普通复嵌入中

\[
\mathcal R_{n,a}
=-\exp\bigl(-2i(\varepsilon_{t-a}+\varepsilon_{t+a})\bigr),
\]

从而

\[
\boxed{
|\mathcal R_{n,a}+1|=O_a(10^{-n}).}
\]

所以同一个显式高斯有理数同时满足：

\[
\begin{cases}
\text{普通复方向距 }-1\text{ 为 }O_a(10^{-n}),\\
\text{10-adic 方向落在两个固定剩余类 }
h_a^{\lfloor2a\pi\rfloor},
h_a^{\lfloor2a\pi\rfloor+1}	ext{ 之一。}
\end{cases}
\]

对 \(a=2\)，

\[
g_2=427201-53680i,
\qquad
h_2=\frac{427201+53680i}{427201-53680i},
\]

而两个分支就是 \(h_2^{12}\) 与 \(h_2^{13}\)。由于

\[
h_2-1=\frac{107360i}{427201-53680i},
\qquad
107360=2^5\cdot5\cdot11\cdot61,
\]

这两个剩余类从模 \(10^2\) 起已经不同。因此
\(\mathcal R_{n,2}\bmod10^n\) 精确识别
\(\|10^n\pi\|\) 位于 \(\|2\pi\|\) 的内侧还是外侧。

这条路线仍没有自动给出端点回返。它把问题变成：上述两个固定 10-adic
分支对应的复相位，是否会无限次任意贴近两分支的公共实边界
\(\|2\pi\|\)。普通乘积公式或 Baker 下界相对于
\(\mathcal R_{n,a}\) 的指数高度仍太弱，只能排除精确相等，不能制造所需
的上逼近。不过，与第 28 节单底数冻结不同，这里已经严格消去了共同的
\(n\) 位十进制主前缀，只留下一个两值进位变量；后续若有可用的
S-算术分支回返定理，目标将是有限而固定的。

## 34. 多角 Padé 越界把任意十进制块压成有界指数分支

第 33 节用空间上的对称偏移消去了共同主前缀。还可以在同一个
\(Q\) 上比较不同的角倍数，从而把巨大越界指数本身压成一个有界余数。

固定整数 \(M\ge1\)。仍令 \(v_Q=\arg\Gamma(Q)\)，并纯有理地定义

\[
D_M(Q)=
\max\{j\ge0:\tan(jMv_Q)<1\},
\]

其中只需在 \(j\le \lfloor4Q/M\rfloor+O(1)\) 的有限范围内搜索；
\(\tan(Mv_Q)\) 及其所有整数倍正切都由有理加法公式得到。

由于

\[
Mv_Q=\frac{M}{4Q}+O_M(Q^{-9}),
\]

阈值位置满足

\[
\frac{\pi}{4Mv_Q}
=\frac{Q\pi}{M}+O_M(Q^{-7}).
\]

若 \(D_M(Q)\ne\lfloor Q\pi/M\rfloor\) 对无穷多个 \(Q\) 成立，就会产生

\[
\left|\pi-\frac{Ma}{Q}\right|=O_M(Q^{-8})
\]

的无穷多有理逼近，与 \(\mu(\pi)<8\) 矛盾。因此对每个固定 \(M\)，

\[
\boxed{
D_M(Q)=\left\lfloor\frac{Q\pi}{M}\right\rfloor
\qquad(Q\text{ 充分大}).}
\]

现在作欧几里得除法。定义

\[
R_M(Q)=D_1(Q)-M D_M(Q).
\]

立刻得到

\[
\boxed{
R_M(Q)=\lfloor Q\pi\rfloor\bmod M,
\qquad 0\le R_M(Q)<M.}
\]

特别取 \(Q=10^n\)、\(M=10^k\)，其中 \(n\) 充分大，则

\[
\boxed{
D_1(10^n)-10^kD_{10^k}(10^n)
=\lfloor10^n\pi\rfloor\bmod10^k.}
\]

右侧正是 \(\pi\) 小数点后第 \(n-k+1\) 至第 \(n\) 位组成的长度
\(k\) 数字块。因而，对每个固定 \(k\)，全部滑动数字块已经被改写为两个
纯有理正切越界计数的有界差。这不是 Taylor 截断或数值取位：只用整数、
有理数、多角正切递推和严格大小比较。

### 34.1 巨大高斯幂也同时降成 \(10^k\) 个显式分支

令

\[
\eta_Q=\frac{\Gamma(Q)}{\overline{\Gamma(Q)}}.
\]

把两个越界状态作商，定义

\[
\mathcal B_{M}(Q)=
\frac{\eta_Q^{D_1(Q)}}
     {(\eta_Q^M)^{D_M(Q)}}.
\]

由上一节的整数恒等式，指数中的 \(Q\) 量级主项完全消掉：

\[
\boxed{
\mathcal B_M(Q)=\eta_Q^{R_M(Q)},
\qquad
R_M(Q)\in\{0,1,\ldots,M-1\}.}
\]

所以原本高度约为 \(\exp(\Theta(Q\log Q))\) 的两个高斯幂之商，精确降为
固定次数不超过 \(M-1\) 的有理函数值。普通复嵌入中

\[
\eta_Q=\exp(2iv_Q),
\]

故对固定 \(M\) 一致有

\[
\boxed{
Q\bigl(\mathcal B_M(Q)-1\bigr)
=\frac{i}{2}R_M(Q)+O_M(Q^{-1}).}
\]

不同数字块因此对应于 \(M\) 条彼此分离的显式一阶渐近分支。

在非阿基米德方向也有同样的有限化。取 \(Q=10^n-a\)，并沿用
\(g_a=\Gamma(-a)\)。则

\[
\eta_Q\equiv\frac{g_a}{\overline{g_a}}
\pmod{10^n\mathbb Z[i]},
\]

从而

\[
\boxed{
\mathcal B_M(10^n-a)
\equiv
\left(\frac{g_a}{\overline{g_a}}\right)^{R_M(10^n-a)}
\pmod{10^n\mathbb Z[i]}.}
\]

只要固定底数 \(g_a/\overline{g_a}\) 的阶大于 \(M-1\)，这 \(M\) 个剩余
类便两两不同。于是每个长度 \(k\) 的十进制块同时成为：

\[
\begin{cases}
\text{一个有界的纯有理越界差；}\\
\text{一条显式复渐近分支；}\\
\text{一个固定 10-adic 单位的有界次幂剩余类。}
\end{cases}
\]

最终问题因此可再写成一个有限分支覆盖问题：

\[
\boxed{
\pi\text{ 包含每个有限词}
\iff
\forall k\ge1,
\ \{R_{10^k}(10^n):n\gg_k1\}
=\{0,1,\ldots,10^k-1\}.}
\]

这里右侧没有任何近似误差，也没有随 \(n\) 增长的指数范围。尚缺的仍是
证明每条分支都会被选中；有界指数消元本身没有提供分支切换的上回返定理。
但它排除了第 26--28 节中“巨大幂指数可能遮蔽数字结构”的问题：在取模
\(10^k\) 后，巨大部分可以精确而非渐近地消掉。

## 35. Padé 余角在 \(Q\mapsto10Q\) 下满足一维纯有理取位递推

第 34 节直接消去巨大指数；另一种做法是保留余角，并比较相邻十进制尺度。
这会得到一个只有一个有理状态的精确 spigot 递推。

令

\[
Q_n=10^n,
\qquad
v_n=\arg\Gamma(Q_n),
\qquad
D_n=D_1(Q_n)=\lfloor Q_n\pi\rfloor,
\]

并定义余角及下一位

\[
\varepsilon_n=\frac\pi4-D_nv_n,
\qquad
d_{n+1}=D_{n+1}-10D_n\in\{0,\ldots,9\}.
\]

越界定义保证

\[
0<\varepsilon_n<v_n.
\]

再置

\[
\Delta_n=v_n-10v_{n+1}.
\]

直接代入 \(D_{n+1}=10D_n+d_{n+1}\)，得到精确角递推

\[
\boxed{
\varepsilon_{n+1}
=\varepsilon_n+D_n\Delta_n-d_{n+1}v_{n+1}.}
\]

因此 \(d_{n+1}\) 是唯一使

\[
0<\varepsilon_n+D_n\Delta_n-d_{n+1}v_{n+1}<v_{n+1}
\]

成立的数字。

这个判断可以完全有理化。定义

\[
r_n=\tan\varepsilon_n,
\qquad
c_n=\tan(D_n\Delta_n),
\qquad
s_n=\frac{r_n+c_n}{1-r_nc_n}.
\]

其中 \(r_n\in\mathbb Q\) 来自第 26 节；
\(\tan\Delta_n\) 由 \(\tan v_n,\tan(10v_{n+1})\) 的减法公式得到，
再用有理多角递推可得 \(c_n\in\mathbb Q\)。于是

\[
\boxed{
d_{n+1}=j
\iff
\tan(jv_{n+1})<s_n<\tan((j+1)v_{n+1}),}
\]

且取出数字后

\[
\boxed{
r_{n+1}=
\frac{s_n-\tan(d_{n+1}v_{n+1})}
     {1+s_n\tan(d_{n+1}v_{n+1})}.}
\]

所有量都是整数或有理数，比较也是严格实数比较；这里没有调用 \(\pi\) 的
十进制展开。

### 35.1 漂移的首项恰在第九阶

令 \(z=(4Q)^{-1}\)。第 26 节使用的 Padé 正切为

\[
t(z)=
\frac{z-\frac2{21}z^3}
     {1-\frac37z^2+\frac1{105}z^4},
\qquad
v_Q=\arctan t(z).
\]

形式展开给出精确首项

\[
\boxed{
v_Q
=z-\frac{z^9}{99225}
+\frac{z^{11}}{848925}
+O(z^{13}).}
\]

所以

\[
\boxed{
\Delta_n
=-
\frac{1-10^{-8}}
     {99225(4Q_n)^9}
+O(Q_n^{-11})<0}
\]

对充分大的 \(n\) 成立，并且

\[
D_n\Delta_n=O(Q_n^{-8}).
\]

若归一化为

\[
x_n=\frac{\varepsilon_n}{v_n},
\]

则由 \(D_n=\lfloor Q_n\pi\rfloor\) 有

\[
x_n
=\{Q_n\pi\}
+\left(\frac{\pi}{4v_n}-Q_n\pi\right)
=\{Q_n\pi\}
+\frac{\pi}{99225\,4^8Q_n^7}
+O(Q_n^{-9}).
\]

因此 Padé 余角编码是标准十进制轨道的一个显式、单侧、七阶小扰动。
若这个扰动无限次跨过某个十分点，就会给出

\[
\left|\pi-\frac{a}{10Q_n}\right|=O(Q_n^{-8}),
\]

与 \(\mu(\pi)<8\) 冲突；所以对充分大的 \(n\)，上面的有理阈值递推确实
输出 \(\pi\) 的真实下一位，而不是只输出一个渐近近似位。

### 35.2 小漂移不能直接推出混合

虽然单步漂移只有 \(O(Q_n^{-8})\)，归一化后只有 \(O(Q_n^{-7})\)，却不能
把它永久删去。十进制映射每步把已有误差放大 10 倍；在某个固定尺度产生的
非零误差经过足够多步后仍会变成宏观量。因此不存在一个仅凭

\[
\sum_n Q_n^{-7}<\infty
\]

就能保证数字语言不变的无限时刻 shadowing 论证。反向收缩确实能吸收这些
漂移，但吸收后的初始点正是由整条未来数字序列决定，等价于重新编码 \(\pi\)
本身。

所以第 35 节实现了一个严格的一维纯有理取位动力系统，并把 Padé 误差压到
第九阶；但“扰动很小”不等于“轨道混合”。若要从这里证明所有分支出现，
仍需利用分子分母的额外算术，而不能只用扩张映射的稳定性。

### 35.3 最新特殊函数值结果仍未提供满语言定理

还核查了 2024--2026 年关于 E-函数对数值、Mahler M-函数值、refined
Diophantine exponent 以及不同基展开的最新结果。Fischler--Rivoal 能证明
大量 \(\log f(\xi)\) 的超越性并在实正值情形给出无理数度；这些仍是有理
逼近下界。现有 G/E-函数值定理没有给出正拓扑熵、指数级子词复杂度下界，
更没有给出满十进制语言。

这一区别在本问题中是实质性的：每个禁词 Cantor 集都含有不可数多个超越数，
并且其中可取通常无理数度为 2 的点。因此，把 \(\pi\) 识别为 period、
G-函数值或代数数对数，只要结论仍停留在超越性与通常有理逼近下界，就不能
排除它落入某个禁词集合。

新增参考：

- S. Fischler, T. Rivoal,
  *Transcendence of Values of Logarithms of E-functions*,
  Mathematische Annalen (2026), DOI: 10.1007/s00208-026-03374-z,
  arXiv:2409.18537.

## 36. \(z\leftrightarrow z^{-1}\) 把 Machin 系数变成完整的 10-adic 坐标

令

\[
R(z)=\frac{1+iz}{1-iz}.
\]

一个直接计算给出精确倒数恒等式

\[
\boxed{R(z^{-1})=-R(z)^{-1}.}
\]

对有限乘积

\[
P_N(z)=\prod_{m=1}^N R(z^m)^{c_m},
\qquad
C_N=\sum_{m=1}^Nc_m,
\]

因此有

\[
\boxed{
P_N(1/10)=(-1)^{C_N}P_N(10)^{-1},
\qquad
P_N(1/10)^2=P_N(10)^{-2}.}
\]

左侧在普通复数中趋于

\[
P(1/10)^2=i^2=-1.
\]

右侧则在 \(2\)-进和 \(5\)-进高斯整数环中收敛，因为

\[
R(10^m)\equiv1\pmod{10^m\mathbb Z[i]}.
\]

于是存在一个同步的 10-adic 极限

\[
\boxed{
L_{\boldsymbol c}
=\prod_{m\ge1}R(10^m)^{c_m}
\in
\bigl(1+10\mathbb Z_2[i]\bigr)
\times
\bigl(1+10\mathbb Z_5[i]\bigr).}
\]

同一列高斯有理数 \(P_N(1/10)^2=P_N(10)^{-2}\) 因而在复嵌入中趋于
\(-1\)，在 \(2\)-进、\(5\)-进嵌入中趋于 \(L_{\boldsymbol c}^{-2}\)。

### 36.1 10-adic 对数给出三角权重

在两个局部域中取收敛的对数，并定义

\[
\lambda_m=\frac1{2i}\log R(10^m).
\]

由对数展开得到

\[
\boxed{
\lambda_m
=\sum_{r\ge0}
\frac{(-1)^r10^{(2r+1)m}}{2r+1}.}
\]

虽然分母 \(2r+1\) 有时含因子 5，但分子具有更高的 5-adic 赋值；该级数
同时在 \(\mathbb Z_2\) 和 \(\mathbb Z_5\) 中收敛。更重要的是

\[
\boxed{
\lambda_m=10^mu_m,
\qquad
u_m\equiv1\pmod{10\mathbb Z_{10}},}
\]

其中 \(\mathbb Z_{10}=\mathbb Z_2\times\mathbb Z_5\)。事实上所有
\(r\ge1\) 的修正项除以 \(10^m\) 后仍被 10 整除。

于是

\[
\boxed{
\Lambda_{\boldsymbol c}
:=\frac1{2i}\log L_{\boldsymbol c}
=\sum_{m\ge1}c_m\lambda_m.}
\]

这是一套相对于普通 10-adic 位权的上三角扰动。

### 36.2 系数序列与整个 10-adic 球一一对应

设两串数字 \(\boldsymbol a,\boldsymbol b\) 首次在第 \(m\) 位不同。则

\[
\Lambda_{\boldsymbol a}-\Lambda_{\boldsymbol b}
=10^m
\left((a_m-b_m)u_m+10Z\right),
\qquad Z\in\mathbb Z_{10}.
\]

因为

\[
a_m-b_m\in\{-9,\ldots,-1,1,\ldots,9\}
\]

不可能被 10 整除，所以

\[
\boxed{
\Lambda_{\boldsymbol a}\equiv\Lambda_{\boldsymbol b}
\pmod{10^m},
\qquad
\Lambda_{\boldsymbol a}\not\equiv\Lambda_{\boldsymbol b}
\pmod{10^{m+1}}.}
\]

因此该编码是严格等距的，特别地是单射。

它实际上还是满射。给定任意 \(Y\in10\mathbb Z_{10}\)，先由
\(Y/10\bmod10\) 唯一选择 \(c_1\in\{0,\ldots,9\}\)；减去
\(c_1\lambda_1\) 后余数被 \(10^2\) 整除。逐层重复即可唯一得到
\(c_2,c_3,\ldots\)。所以

\[
\boxed{
\{0,\ldots,9\}^{\mathbb N}
\longleftrightarrow
10\mathbb Z_{10},
\qquad
\boldsymbol c\longmapsto\Lambda_{\boldsymbol c}}
\]

是一个保持首个分歧位置的双射。

这说明实际 Machin 系数可以等价地看成某个 10-adic 数
\(\Lambda_{\boldsymbol c}\) 的非标准数字。若系数漏掉词 \(w\)，则这个
10-adic 点落在上述坐标中的禁词子移位；其覆盖增长率仍由
\(\lambda_w<10\) 控制。

### 36.3 实极限和 10-adic 极限之间还差一个高度指数

对实际系数，贪心余角给出

\[
|P_N(1/10)^2+1|=O(10^{-N}).
\]

另一方面，高斯有理数

\[
A_N=P_N(10)^{-2}=P_N(1/10)^2
\]

的对数高度满足

\[
\log H(A_N)=O(S_N),
\qquad
S_N=\sum_{m\le N}mc_m.
\]

若 \(A_N+1\ne0\)，普通乘积公式或 Liouville 不等式只给出

\[
|A_N+1|\ge\exp(-O(S_N)).
\]

与实上界比较至多重新得到

\[
S_N\gg N,
\]

即第 17 节已经得到的线性高度约束。这里 \(A_N+1\) 不会为零；否则会给出
一个有限十进制 Machin 恒等式，与第 10 节矛盾。

10-adic 收敛

\[
A_N\longrightarrow L_{\boldsymbol c}^{-2}
\]

暂时不能加强这个比较，因为极限 \(L_{\boldsymbol c}\) 本身没有已知的代数
描述。若它是一个固定代数数，便可尝试同时使用实、2-adic、5-adic 逼近的
Subspace 定理；目前却只有符号编码定义，不能把对未知超越极限的逼近计入
乘积公式。

所以倒数恒等式给出了一个新的完整结构：实际系数由一个唯一的 10-adic 点
无损编码，实条件 \(P(1/10)=i\) 则从所有 10-adic 点中挑出它。但现有高度
只看到 \(S_N\) 与 \(N\) 的线性比较，尚不能证明该点避开每个禁词子移位。

## 37. BBP 弱二分即使成立也不能从十六进制传回十进制

π 的经典 BBP 公式为

\[
\pi=
\sum_{n\ge0}\frac1{16^n}
\left(
\frac4{8n+1}-\frac2{8n+4}
-\frac1{8n+5}-\frac1{8n+6}
\right).
\]

它产生 Lagarias 所写的扰动 16 倍映射

\[
y_{n+1}=16y_n+\varepsilon_{n+1}\pmod1,
\]

其中 \(\varepsilon_n\) 是固定有理函数并趋于 0。Lagarias 的无条件定理说明，
这个有理扰动轨道与真正的十六进制轨道

\[
x_n=16^n\pi\pmod1
\]

具有完全相同的极限点集合。

Bailey--Crandall 的 Weak Dichotomy Hypothesis 正是断言：这种由有理函数
产生的扰动轨道要么只有有限多个极限点，要么在圆周稠密。若把这个尚未证明
的假设用于 π，由 π 的无理性可排除有限情形，从而得到

\[
\pi\text{ 在底 }16\text{ 下包含每个有限词}.
\]

Strong Dichotomy Hypothesis 则会进一步推出底 16 正规。Lagarias 已经指出，
一般的趋零扰动可以编码任意实数，因此二分结论不能来自普通 shadowing；
必须实质使用 \(\varepsilon_n=p(n)/q(n)\) 的算术。现有文献仍没有证明 π 所需
的弱二分版本。

### 37.1 独立基正常性不能推出十进制缺词结论

更关键的是，即使无条件证明了 π 的底 16 正规，也不能由此推出当前目标。
这是一个严格的逻辑障碍，而不只是缺少已知传递定理。

固定任意十进制词 \(w\)，令 \(K_w\) 为所有永远避开 \(w\) 的十进制数。
该有限型子移位支持一个遍历、正熵的乘 10 不变 Markov 测度 \(\mu_w\)。因为
10 和 16 乘法无关，Host 定理及 Hochman--Shmerkin 的完整乘法无关版本给出：

\[
\mu_w\text{-几乎每个 }x
\text{ 都在底 }16\text{ 下正规。}
\]

但按构造，\(\mu_w\) 的每个支撑点在十进制下都漏掉 \(w\)。因此

\[
\boxed{
\text{对每个十进制词 }w，
\text{存在不可数多个底 16 正规、却在十进制中漏掉 }w\text{ 的数}.}
\]

所以

\[
\boxed{
\text{底 16 正规}
\centernot\Longrightarrow
\text{底 10 数字稠密}.}
\]

这封闭了“先用 BBP 证明十六进制随机，再靠乘法独立性转回十进制”的路线。
Furstenberg 型定理能说明两个独立基之间的典型或维数关系，却不会把某个固定
数在一个基下的满轨道传给另一个基。第 10 节又已排除十进制 Machin 型 BBP
公式，因此 BBP 动力系统目前没有直接接入十进制分支覆盖的通道。

新增参考：

- J. C. Lagarias,
  *On the Normality of Arithmetical Constants*,
  Experimental Mathematics 10 (2001), 355--368,
  arXiv:math/0101055, DOI: 10.1080/10586458.2001.10504456.
- B. Host,
  *Nombres normaux, entropie, translations*,
  Israel Journal of Mathematics 91 (1995), 419--428,
  DOI: 10.1007/BF02761660.
- M. Hochman, P. Shmerkin,
  *Equidistribution from Fractal Measures*,
  Inventiones Mathematicae 202 (2015), 427--479,
  arXiv:1302.5792, DOI: 10.1007/s00222-014-0573-5.

## 38. Refined Diophantine exponent 在临界值 1 上与旧指数完全等价

重新核查 Nguyen 论文的 Proposition 2.1，可得到比第 31 节更强的适用边界。
对任意有限字母表上的无限词 \(\boldsymbol a\)，都有

\[
\boxed{
\operatorname{Rdio}(\boldsymbol a)=1
\iff
\operatorname{Dio}(\boldsymbol a)=1.}
\]

等价地，

\[
\boxed{
\operatorname{Rdio}(\boldsymbol a)>1
\iff
\operatorname{Dio}(\boldsymbol a)>1.}
\]

refined 指数允许在重复块中删去总长度为 \(o(n)\) 的有限多个噪声区间，因而
它的数值可以严格大于普通指数，甚至在普通指数有限时等于无穷。但 Nguyen
证明：只要这种稀疏噪声重复能以任意固定比例超过 1，就必能从两个噪声区间
之间抽出一个比例长度的完全重复块，所以普通指数也已经大于 1。

### 38.1 缺词不能触发 refined 超越判据

固定一个禁词 \(w\)。在避开 \(w\) 的混合有限型子移位上取自然 Markov
测度。标准大偏差和 Borel--Cantelli 论证给出，几乎每条序列都不存在长度与
位置成正比的精确重复，故

\[
\operatorname{Dio}=1.
\]

由上面的全局等价式立即又有

\[
\operatorname{Rdio}=1.
\]

因此

\[
\boxed{
\text{“漏掉一个固定词”既不迫使 Dio}>1,
\text{也不迫使 Rdio}>1.}
\]

这不是 π 的无理数度常数不够好；即使掌握最优的全部有理逼近下界，缺词
假设本身也不会产生 Nguyen 定理所需的组合输入。

### 38.2 定量 Mahler 分类仍与 π 相容

Nguyen 的 Theorem B 还要求重复数据满足正则增长条件
\((\ast\ast)_\rho\)：重复位置、长度以及相邻尺度的比值都必须有界。若底数
为整数 10、系数为十进制数字，并且这个条件对某个 \(\rho>1\) 成立，则其
Corollary B.1 把对应实数限制为

\[
\mathbb Q,
\quad U_1\text{-数},
\quad\text{或 }S/T\text{-数}.
\]

对 π，前两类分别由超越性和有限无理数度排除，但落在 \(S\) 或 \(T\) 类并不
与任何已知结果矛盾。更重要的是，普通缺词序列根本不满足
\((\ast\ast)_\rho\)；其典型 refined 指数已经停在 1。

所以 Mahler 分类路线只能排除 Sturmian、lacunary、stuttering、echoing
等具有强比例重复的特殊数字模型，不能排除正熵的任意缺词子移位。第 31 节
中“refined 指数没有完成问题”的结论由此加强为一个精确临界等价定理，而非
仅仅缺少对 \(\operatorname{Rdio}\) 的数值上界。

## 39. 现有无理数度不能改进 \(p_\pi(n)\ge n+1\)

第 2 节只用非最终周期性和 Morse--Hedlund 定理得到

\[
p_\pi(n)\ge n+1.
\]

一个自然问题是：能否把 \(\mu(\pi)\le7.1032053341\ldots\) 加进去，证明
更强的子词复杂度下界？Sturmian 数给出严格否定。

令 \(\boldsymbol f=0100101001\ldots\) 为 Fibonacci word，并对任意整数
底 \(b\ge2\) 定义

\[
\xi_{\boldsymbol f,b}
=\sum_{m\ge1}\frac{f_m}{b^m}.
\]

Fibonacci word 是 Sturmian word，所以对每个 \(n\ge1\)，

\[
\boxed{p_{\xi_{\boldsymbol f,b}}(n)=n+1.}
\]

这是所有非最终周期无限词能达到的最小复杂度。另一方面，Bugeaud--Kim 的
Sturmian 无理数度公式为

\[
\mu(\xi_{\boldsymbol s,b})
=\frac{\operatorname{rep}(\boldsymbol s)}
       {\operatorname{rep}(\boldsymbol s)-1}.
\]

Fibonacci word 满足

\[
\operatorname{rep}(\boldsymbol f)=\varphi
=\frac{1+\sqrt5}{2},
\]

故

\[
\boxed{
\mu(\xi_{\boldsymbol f,b})
=\frac{\varphi}{\varphi-1}
=\varphi^2
=\frac{3+\sqrt5}{2}
=2.6180339887\ldots .}
\]

该数由低复杂度数字的超越性定理可知是超越数。于是存在超越数同时满足

\[
\mu(\xi)=2.6181\ldots<7.1033
\quad\text{和}\quad
p_\xi(n)=n+1\ \text{对所有 }n.
\]

因此

\[
\boxed{
\text{“超越且无理数度至多 }7.1033\text{”}
\text{不能推出任何强于 }p(n)\ge n+1\text{ 的统一下界}.}
\]

### 39.1 已知的超线性复杂度阈值仍低于当前能力

**后续进展（2026-12-19）。** 本节保留当时的算术输入。关于 π 的现状，
见[曲线周期子空间定理与首次重复](pi-curve-periods.md)：新的多坐标输入可得
$p_\pi(k)/k\to\infty$，仍不意味着全覆盖。

Bugeaud--Kim 还证明：若

\[
\mu(\xi)
<\frac53+\frac4{15}\sqrt{10}
=2.509940\ldots,
\]

则对每个整数底 \(b\ge2\)，

\[
\boxed{p(n,\xi,b)-n\longrightarrow+\infty.}
\]

但 π 当前只有上界

\[
\mu(\pi)\le7.1032053341\ldots,
\]

远不足以进入这个阈值。即使将来证明 \(\mu(\pi)=2\)，所得结论也只是
\(p_\pi(n)-n\to\infty\)，仍远弱于缺词问题所需的指数级满语言
\(p_\pi(n)=10^n\)。

所以子词复杂度路线目前有两个不同层面的缺口：现有无理数度上界甚至不能
越过已知的 \(2.50994\ldots\) 门槛；而越过该门槛以后，结论与排除一个固定
禁词所需的满熵之间仍隔着从超线性到指数级的巨大距离。

新增参考：

- Y. Bugeaud, D. H. Kim,
  *A New Complexity Function, Repetitions in Sturmian Words, and
  Irrationality Exponents of Sturmian Numbers*,
  Transactions of the American Mathematical Society 371 (2019),
  3281--3308, arXiv:1510.00279,
  DOI: 10.1090/TRAN/7378.

## 40. 尾乘积的实代数性不能逐素数传到无限高斯因子

对实际 Machin 系数，任意截断点 \(N\) 后的实尾乘积满足

\[
\prod_{m>N}R(10^{-m})^{c_m}
=\frac{i}{P_N(1/10)}
\in\mathbb Q(i).
\]

这很容易诱导出一个看似有力、实际错误的论证：每个大位置 \(m\) 的因子
\(10^m\pm i\) 含有新的高斯原始素因子，而右侧有理数只含有限多个素因子，
所以新素因子似乎必须在更晚位置被共轭抵消。问题在于上式是普通复绝对值下
的无限乘积极限，不是有限素处收敛的 Euler 乘积，因而不能交换“取极限”和
“取 \(\mathfrak p\)-adic 赋值”。

一个最简单的模型已经说明这种失败：

\[
a_N=1+p^{-N}\longrightarrow1
\qquad(N\to\infty)
\]

在实数中成立，但

\[
v_p(a_N)=-N
\]

并不趋于 \(v_p(1)=0\)。实极限是有理数，并不迫使部分积的固定素数赋值
稳定为该有理数的赋值。

### 40.1 原始素因子只对更早层唯一

取 \(10^{4m}-1\) 的一个 Bang--Zsigmondy 原始素因子 \(p_m\)，并选择其
高斯素因子 \(\mathfrak p_m\) 使

\[
10^m\equiv i\pmod{\mathfrak p_m}.
\]

则 \(\mathfrak p_m\) 出现在 \(10^m-i\) 中，且不会出现在任何
\(10^k\pm i\)（\(k<m\)）中。但对更大的指标，它会周期性重现：

\[
\begin{aligned}
10^k\equiv i\pmod{\mathfrak p_m}
&\iff k\equiv m\pmod{4m},\\
10^k\equiv-i\pmod{\mathfrak p_m}
&\iff k\equiv3m\pmod{4m}.
\end{aligned}
\]

所以第一个可能的共轭重现位置是 \(3m\)，此后还有
\(5m,7m,\ldots\)。Zsigmondy 论证能在有限乘法关系中取最大下标，从而
证明乘法独立；对没有最大下标的无限尾部，它不能阻止赋值沿这些算术级数
继续变化。

若错误地假定有限素处赋值必须稳定，就会得到一种

\[
m\longrightarrow3m\longrightarrow9m\longrightarrow\cdots
\]

的支撑配对图，并试图调用第 21 节的 Mahler 几何链排除。但该配对前提本身
不成立；实收敛没有提供所需的 \(\mathfrak p_m\)-adic 收敛。

### 40.2 精确 reciprocity 直接显示局部极限不同

第 36 节的恒等式

\[
P_N(1/10)^2=P_N(10)^{-2}
\]

把这个拓扑问题完全显化。同一列高斯有理数在普通复嵌入中趋于 \(-1\)，
在 2-adic 和 5-adic 嵌入中却趋于

\[
L_{\boldsymbol c}^{-2},
\]

一般并不等于 \(-1\)。所以即使在确实存在局部收敛的两个素数上，不同完备化
的极限也已经不同；更不能把复极限 \(i\) 的素因子分解强加给无限尾部。

有限截断仍可比较。若

\[
B_{N,M}=\prod_{N<m\le M}R(10^{-m})^{c_m},
\]

则

\[
\left|\frac{i}{P_N(1/10)}-B_{N,M}\right|=O(10^{-M}),
\]

而 \(B_{N,M}\) 的高度为

\[
\exp\left(O\left(\sum_{m\le M}mc_m\right)\right).
\]

对两个不同高斯有理数使用 Liouville 下界，仍只得到

\[
\sum_{m\le M}mc_m\gg M,
\]

即第 17、36 节已经出现的线性高度约束。原始素因子说明约分结构，却没有把
总高度上界压低到足以使 \(O(10^{-M})\) 与有理分离矛盾。

因此“尾乘积是高斯有理数”不能产生逐位置的原始素因子配对定理。若要继续
这条路线，必须额外证明某个有限素处的尾积真正收敛到由复极限决定的代数值，
或得到远强于现有 \(S_M\gg M\) 的高度压缩；当前两者都没有。

## 41. 当前严格前沿：所有路线仍缺同一个上回返定理

对原目标作完成审计后，可以把尚未证明的部分压成以下几个严格等价的门槛。
记

\[
E_\pi=\overline{\{10^n\pi\bmod1:n\ge0\}}.
\]

则下列命题等价：

\[
\begin{aligned}
&(1)\quad \pi\text{ 的十进制展开包含每个有限词};\\
&(2)\quad E_\pi=\mathbb R/\mathbb Z;\\
&(3)\quad \liminf_n\|(10^n-2)\pi\|=0;\\
&(4)\quad \liminf_n
\left|\,\|10^n\pi\|-\|2\pi\|\,\right|=0;\\
&(5)\quad \liminf_{L\to\infty}\frac{M_\pi(L)}L=0;\\
&(6)\quad \forall k\ge1,\quad
\{R_{10^k}(10^n):n\gg_k1\}
=\{0,1,\ldots,10^k-1\}.
\end{aligned}
\]

这里 (3) 是 Furstenberg 单点归约，(4) 是第 33 节的折叠版本，(5) 是
次线性倍乘判据，(6) 是第 34 节的有界 Padé 分支覆盖。

### 41.1 已有证据没有完成任何一个等价门槛

逐项核查现有结果：

- 无理数度、Baker 线性形式、Mahler 分类和 Subspace 定理只给非零量的
  **下界**，不能证明 (3) 或 (4) 中某些项任意小。
- Padé、Machin、AGM/超几何及低高度有理取位器能精确恢复
  \(\lfloor10^n\pi\rfloor\)，但其分支覆盖条件正是 (6)，没有独立分布输入。
- Furstenberg、Rudolph--Johnson 与有效 \(\times2,\times5\) 定理允许额外
  乘子；它们没有把 \(M_\pi(L)\) 压到 \(o(L)\)。
- BBP 弱二分即使成立也只处理底 16；Host--Hochman--Shmerkin 反例说明
  底 16 正规与十进制缺词完全相容。
- 10-adic 冻结、对称共轭和有界指数消元能识别有限分支，却没有迫使分支
  切换；实代数极限也不能逐素数传给无限尾积。
- 子词复杂度和 refined repetition 的已知下界允许
  \(p(n)=n+1\) 或任意正熵真子移位，远不足以得到 (2)。

因此当前没有一条已完成的论证蕴含 (1)--(6) 中任意一个全称结论。

### 41.2 真正缺失的最小类型是“上逼近”

后续若要完成问题，必须新增至少一种当前不存在的输入：

\[
\boxed{
\text{在指定指数 }10^n\text{ 上制造目标回返的上界，
而不是非零时的下界}.}
\]

可用形式包括但不限于：

\[
\begin{aligned}
&\|(10^{n_j}-2)\pi\|\longrightarrow0;\\
&M_\pi(L_j)=o(L_j);\\
&R_{10^k}(10^n)\text{ 对每个固定 }k\text{ 覆盖全部剩余类};\\
&\text{Padé 有界分支的一个真正 S-算术回返/混合定理}.
\end{aligned}
\]

降低 Taylor 项数、提高逼近精度、加强普通无理数度、证明另一整数基正规，
或继续增加等价编码，都不能替代这个上回返输入。

截至 2026 年 7 月，文献中仍没有针对 π 的这种定理，也没有 π 非数字稠密的
反例。故原问题仍是公开问题；本文的推导给出了若干新等价式、有限分支编码和
严格排除路线，但没有达到证明或反证所需的最终门槛。

## 42. 新工具：高阶轨道的近对角带证书

第 25、32 节只用乘子 \(2^m\) 衡量 Furstenberg 轨道离十进制对角线有多远。
这里引入一个与 \(\times2,\times5\) 高阶作用完全对称的量，并把禁词造成的
线性障碍写成可计算证书。

对 \(d\in\mathbb Z\) 定义

\[
q_d=
\begin{cases}
2^d,&d\ge0,\\
5^{-d},&d<0,
\end{cases}
\qquad
\ell(d)=\log q_d.
\]

因为

\[
2^m5^n=10^{\min(m,n)}q_{m-n},
\]

所以 \(q_dE_x\) 正是双参数轨道中与对角线指数差为 \(d\) 的整条切片。令
\(R_x(L)\) 为最小的 \(R\ge0\)，使

\[
\bigcup_{\ell(d)\le R}q_dE_x
\]

碰到每个长度 \(L\) 的十进制柱集。Furstenberg 定理保证无理 \(x\) 的
\(R_x(L)\) 有限。

现在假设 \(x\) 漏掉词 \(w\)，并沿用第 32 节的

\[
d_w=\frac{\log\lambda_w}{\log10}<1.
\]

在尺度 \(10^{-L}\) 上，\(q_dE_x\) 的覆盖数至多为

\[
C_w\lambda_w^Lq_d^{d_w}.
\]

分别对 \(d\ge0\) 和 \(d<0\) 求和；两边都是几何级数，且最大项至多
\(e^{d_wR}\)。若这些切片碰到全部 \(10^L\) 个柱集，就必须有

\[
10^L\ll_w\lambda_w^Le^{d_wR_x(L)}.
\]

因此得到新的显式近对角障碍

\[
\boxed{
R_x(L)\ge
\rho_wL-O_w(1),
\qquad
\rho_w=
\frac{1-d_w}{d_w}\log10.}
\]

特别地，

\[
\boxed{
E_x=\mathbb R/\mathbb Z
\iff
\liminf_{L\to\infty}\frac{R_x(L)}L=0.}
\]

正向有 \(R_x(L)=0\)；反向由上面的任意禁词线性障碍立即得到。若改用普通
指数带宽 \(|m-n|\le B\)，因为负侧乘子 \(5^B\) 较大，一个充分条件是

\[
B_x(L)=o(L),
\]

而词 \(w\) 缺失时必有

\[
B_x(L)\ge\frac{\rho_w}{\log5}L-O_w(1).
\]

这个版本比单侧 \(M_x(L)\) 更直接匹配现有的 \(\times2,\times5\) 有效定理：
今后不必把双参数轨道强行压到 \(m=0\)，只需证明覆盖全部长度 \(L\) 柱集所需
的对角带具有次线性宽度。

脚本 `pi-strip-certificate.js` 根据禁词的 KMP 自动机计算
\(\lambda_w,d_w,\rho_w\)，完全不读取 π 的数字。例如：

```powershell
node .\pi-strip-certificate.js 00
node .\pi-strip-certificate.js --all 3
```

对长度 \(1\) 到 \(5\) 的全部词逐一计算后，最弱的障碍都由连续零词给出：

\[
\begin{array}{c|c|c}
|w|&\rho_w&\rho_w/\log5\\ \hline
1&0.110412724874&0.068603283184\\
2&0.009246570295&0.005745217149\\
3&0.000903202588&0.000561191321\\
4&0.000090039993&0.000055944993\\
5&0.000009000481&0.000005592313
\end{array}
\]

因此，例如若能证明 π 的双参数轨道覆盖全部长度 \(L\) 柱集时只需
\(|m-n|<0.0057L\)（沿无穷子列并留出固定余量），就已经足以排除所有两位
禁词；带宽做到 \(o(L)\) 才能同时处理任意长度。

它给出的不是数值证据，而是一个严格的条件证书：任何未来的有效高阶轨道
定理只要击破相应斜率，就能排除该词缺失。当前 BLMV 的盒状有效速率仍不能
给出次线性近对角带，因此这个工具缩小了所需新定理的形状，但尚未完成 π 的
证明。

## 43. 改换目标乘子，以及整数线性形式的指定系数合成

第 33、41 节固定使用目标 \(\pm2\pi\)，但 Furstenberg 闭集定理允许按算术
结构选择更合适的固定乘子。设 \(x\) 无理，\(a\in\mathbb Z\)，且
\(|a|\ge2\) 与 10 乘法独立。若

\[
\liminf_n\|(10^n-a)x\|=0,
\]

则 \(ax\in E_x\)，从而 \(aE_x\subset E_x\)。当 \(a<0\) 时再迭代一次得到
\(a^2E_x\subset E_x\)。因此 Furstenberg 定理给出

\[
\boxed{
E_x=\mathbb R/\mathbb Z
\iff
\liminf_n\|(10^n-a)x\|=0.}
\]

这允许把目标从 \(a=2\) 改成 \(a=-5\)：

\[
\boxed{\liminf_n\|(10^n+5)\pi\|=0}
\]

同样足以完成原问题，因为 25 与 10 乘法独立。

这个自由度可与 π 的整数线性形式配合。设已有

\[
L_j=A_j+B_j\pi,\qquad A_j,B_j\in\mathbb Z,
\qquad |L_j|\longrightarrow0.
\]

若能为 \(Q_n=10^n-a\) 找到有限组有理数 \(c_{n,j}\)，使

\[
P_n:=\sum_jc_{n,j}A_j\in\mathbb Z,
\qquad
Q_n=\sum_jc_{n,j}B_j,
\]

并且

\[
\sum_j|c_{n,j}|\,|L_j|\longrightarrow0,
\]

则立即有

\[
\boxed{
\|Q_n\pi\|
\le |P_n+Q_n\pi|
\le\sum_j|c_{n,j}|\,|L_j|
\longrightarrow0.}
\]

这是一种真正制造上逼近的工具，而不是对非零线性形式给下界。

对严格整数系数合成还有一个必要条件。定义尾部最大公因数

\[
G_m=\gcd\{B_j:j\ge m\}.
\]

任何只使用 \(j\ge m\) 的整数合成都满足

\[
G_m\mid Q_n.
\]

因此，若一个证书的支撑最小指标趋于无穷（这是让每个被使用的
\(|L_j|\) 都趋零的自然方式），就必须存在 \(m_n\to\infty\) 使

\[
\boxed{G_{m_n}\mid10^n-a.}
\]

所以高维合成也不会免费产生上回返；它把问题转成尾部 gcd 与
\(10^n-a\) 的短同余。若尾部 gcd 增长很快，就必须利用目标乘子 \(a\)
专门匹配它。

脚本 `pi-linear-form-synth.js` 实现了
Zeilberger--Zudilin/Salikhov 的 \((A,B)=(2,3)\) 三阶递推，全部使用
BigInt 有理数运算；每项先严格清分母，再约去实际最大公因数。生成的
\(-A_j/B_j\) 从第一项起即趋向 π，和论文给出的初值、递推一致。

该序列还有一个与 \(a=-5\) 对齐的现象：前 11 个 primitive π 系数的累计
最大公因数为 105，从第 12 项到已核查的第 30 项降为 15；而

\[
15\mid10^n+5\qquad(n\ge1).
\]

所以 \(a=-5\) 首次消除了 \(a=2\) 时不可绕过的模 3、模 5 系数障碍。
程序随后对两项 Bézout 格和三项二维解格作了精确搜索。三项情形写成

\[
c=c^{(0)}+s\,h^{(1)}+t\,h^{(2)}
\]

后，枚举加权 \(L^1\) 势函数的全部连续折点及其邻近整数点，而不是随机
抽样。

结果仍为负面：对 \(10^{500}+5\)，前 45 个线性形式中，折点邻域搜索得到
的最佳严格三项候选，忽略已知多项式修正后的对数误差余量仍约为

\[
+542.17,
\]

远未降到 0 以下，并且从 \(n=50,100,200,300,500\) 的结果看余量随尺度
增长。原因是该 Salikhov 序列的 primitive 线性形式虽指数趋零，但指定
巨大 π 系数所需的 Bézout 系数增长更快。有限窗口的反向 gcd 还显示，只用
高指标形式时会保留很大的共同因子；为得到 \(10^n+5\)，搜索器因而被迫重新
引入早期形式，损失其较大的误差。

这不是多项合成的普遍不可能定理，也不是二维整数格的全局最优性证明；它是
一个可复现的有限无候选审计。若要继续该路线，需要一个可证明的格最短向量
上界或高维异常短向量定理，且必须实质利用 \(10^n+5\) 的同余，而不能只靠
线性形式的渐近大小。

## 44. 收敛分母整除桥：一个直接的上回返充分条件

整数线性形式还有一个更简洁的指定系数版本。令

\[
\frac{p_j}{q_j}
\]

为 π 的连分数收敛分数，则

\[
\left|\pi-\frac{p_j}{q_j}\right|
<\frac1{q_jq_{j+1}}.
\]

固定一个与 10 乘法独立的整数 \(a\)。若存在无穷多组 \((j,n_j)\) 满足

\[
q_j\mid10^{n_j}-a
\]

以及

\[
\frac{10^{n_j}}{q_jq_{j+1}}\longrightarrow0,
\]

则 \((10^{n_j}-a)p_j/q_j\) 是整数，并且

\[
\boxed{
\|(10^{n_j}-a)\pi\|
<
\frac{10^{n_j}+|a|}{q_jq_{j+1}}
\longrightarrow0.}
\]

因此：

\[
\boxed{
\text{上述“收敛分母 + 短离散对数”条件}
\Longrightarrow
\pi\text{ 包含每个有限十进制词}.}
\]

这个条件的优点是方向完全正确：它直接给所需上界。其新困难被压成

\[
10^{n_j}\equiv a\pmod{q_j},
\qquad
n_j<\log_{10}(q_jq_{j+1})-o(1),
\]

即 π 收敛分母上的一个短离散对数问题。

验证器 `pi-convergent-return.js` 用 Chudnovsky 整数算法生成带
保护位的 π，再只保留满足 \(q_jq_{j+1}<10^{D-5}\) 的稳定收敛分数。它不
检查 π 的数字词，而是检查上述精确整除条件。

在 8000 位精度、请求前 5000 个收敛项的运行中，共核查了 2792 个与 10
互素且处于稳定范围的分母。对固定目标

\[
a\in\{\pm2,\pm3,\ldots,\pm9\},
\]

除最初的 \(q=7\) 外，只出现一个非平凡命中：

\[
\frac{355}{113},\qquad
113\mid10^5+5,\qquad
10^5+5=885\cdot113.
\]

于是严格得到

\[
\boxed{
|100005\pi-314175|
<
\frac{100005}{113\cdot33102}
<0.026736.}
\]

这解释了为什么 \(a=-5\) 是一个自然算术目标，但单个命中当然不能证明
极限。到第 2792 个稳定分母没有第二个非平凡固定小目标命中；这只是有限
审计，不能排除更远处出现无穷子列。

## 45. 为什么现有有效 Furstenberg 证明不能直接产生近对角带

重新逐步核查 BLMV 的 Theorem 1.8 后，可以精确指出方向信息丢失的位置。
论文定义

\[
X_K=\{m\alpha:m\in S_{a,b},\ m\le K\},
\]

只记录 S-unit 乘子的普通大小，不记录指数向量与对角线的差。Lemma 5.3
先从

\[
X_L-X_L
\]

制造一个小差值，再用整个 \(S_{a,b}\) 集合放大；Lemma 5.4 将差集稠密
转成大量分割原子，最后 Theorem 1.4 对这些原子构造的测度再次平均全部
允许乘子。差集步骤和熵平均步骤都没有保留某个乘子的指数方向。

因此现有证明只能输出一个总大小界

\[
a^sb^t\le K,
\]

不能输出

\[
|s-t|=o(L).
\]

要接上第 42 节，至少需要把 BLMV 的熵增益定理改成带方向权重的版本：
测度平均只允许落在收窄圆锥

\[
|s-t|\le B(L),\qquad B(L)=o(L),
\]

并仍在 \(10^{-L}\) 尺度获得满支撑。这个方向性输入在现有证明中不是常数
损失，而是在第一次使用差集时就已被删除。

## 46. 收敛分数近整除桥：比精确整除更有希望的上回返判据

第 44 节要求 \(q_j\mid 10^n-a\)，这在随机模型下过于稀薄。可以完全去掉
精确整除，只保留一个小模余数。令 \(p_j/q_j\) 是 π 的收敛分数，并令

\[
r_j(n,a)\equiv (10^n-a)p_j\pmod {q_j},
\qquad |r_j(n,a)|\le \frac{q_j}{2}.
\]

由收敛分数误差界和圆周距离的三角不等式，严格有

\[
\boxed{
\|(10^n-a)\pi\|
\le
\frac{|r_j(n,a)|}{q_j}
+
\frac{10^n+|a|}{q_jq_{j+1}}.}
\]

因此，若存在 \(j_k,n_k\to\infty\) 使

\[
\frac{|r_{j_k}(n_k,a)|}{q_{j_k}}\longrightarrow0,
\qquad
\frac{10^{n_k}}{q_{j_k}q_{j_k+1}}\longrightarrow0,
\]

则 \(\|(10^{n_k}-a)\pi\|\to0\)，从而只要 \(a\) 与 10 乘法独立，就由
第 43 节推出 π 包含每个有限十进制词。第 44 节的整除桥正是
\(r_j(n,a)=0\) 的特殊情形。

一个便于将来应用的窗口版本如下。取固定 \(c>0\) 和 \(\omega_j\to\infty\)，
定义

\[
I_j=
\left[
\left\lceil c\log_{10}q_j\right\rceil,
\left\lfloor\log_{10}(q_jq_{j+1})-\omega_j\right\rfloor
\right].
\]

若无穷多个 \(I_j\) 非空，且

\[
\min_{n\in I_j}
\frac{|r_j(n,a)|}{q_j}\longrightarrow0,
\]

则结论成立。下端点保证 \(n\to\infty\)，上端点保证有理近似误差趋零。
这把问题压缩成长度仅为 \(O(\log q_j)\) 的模指数轨道

\[
p_j10^n\pmod {q_j}
\]

是否越来越靠近固定移动目标 \(ap_j\pmod {q_j}\)。

脚本 `pi-modular-return.js` 用精确 BigInt 模运算计算余数，并用上述不等式
输出证书。为了避免后面的收敛分数不断重复同一个固定小指数造成假进展，
程序强制

\[
n\ge c\lfloor\log_{10}q_j\rfloor.
\]

可复现实验包括

```powershell
node .\pi-modular-return.js 5000 8000 250 0.5 10 -3 4
node .\pi-modular-return.js 9000 8000 500 0.5 20 4
```

第一轮在 4998 个稳定收敛项中稀疏抽取 500 个检查点，得到

\[
\|(10^{4426}+3)\pi\|<10^{-4.359096}
\]

以及更强的

\[
\boxed{
\|(10^{1548}-4)\pi\|<10^{-6.093163}<8.1\times10^{-7}.}
\]

第二轮把请求数增至 9000；8000 位输入实际支持 7841 个稳定收敛项。在
\(q_j\) 大到指数下限已经排除旧的 \(n=1548\) 后，又得到新的更大指数

\[
\boxed{
\|(10^{3049}-4)\pi\|<10^{-4.726686}<1.88\times10^{-5}.}
\]

第二个界弱于 \(n=1548\) 的偶然强命中，但它证明搜索窗口确实向无穷远
移动，而不是只提高同一固定回返的有理近似精度。有限结果仍不能证明这些
上界沿某个子列趋于 0。

## 47. 近整除桥的解析阻塞点：超短模指数和

若能证明窗口经验测度

\[
\mu_j=\frac1{|I_j|}\sum_{n\in I_j}
\delta_{p_j10^n/q_j}
\]

趋于 Lebesgue 测度，则第 46 节立即成立。由 Weyl 判据，一个充分条件是对
每个固定非零整数 \(h\)，

\[
\frac1{|I_j|}\sum_{n\in I_j}
e\!\left(\frac{hp_j10^n}{q_j}\right)
\longrightarrow0.
\]

关键困难是这里 \(|I_j|\asymp\log q_j\)，而模数 \(q_j\) 是 π 的任意复合
收敛分母，10 甚至未必在模 \(q_j\) 下可逆。关于乘法子群、原根连续幂和
指数和的经典结果通常要求素数模数、很大的乘法阶，或长度至少是模数的
一个正幂；这些输入都不能从 π 的收敛分数推出。

与这一阻塞最接近的文献之一是 Konyagin--Shparlinski，
*On the Consecutive Powers of a Primitive Root: Gaps and Exponential Sums*，
Mathematika 58 (2012), 11--20，DOI `10.1112/S0025579311002117`。其原根和
素数模数框架并不覆盖当前的 \(O(\log q_j)\) 任意复合模窗口。Bourgain
关于模乘法子群的指数和估计同样控制长子群或大集合，而不是这里的超短
轨道前缀。

因此近整除桥没有把公开问题偷偷变成现成定理；它精确指出了一个新的、
可独立攻击的目标：证明 π 收敛分母上的超短几何级数模轨道至少对目标
\(a=4\) 有消失的最小归一化距离。这个目标弱于完整等分布，但目前仍没有
找到可直接套用的文献结果。

## 48. 高维 Salikhov 系数合成：三项爆炸被消除，但低指标残差仍不消失

`pi-linear-form-synth.js` 现加入 `chains` 模式。对整数线性形式

\[
L_i=A_i+B_i\pi
\]

和指定目标 \(Q=10^n+5\)，它不再只选两项或三项，而是用全部连续窗口
求解

\[
\sum_i c_iB_i=Q.
\]

设前缀 gcd 为

\[
g_i=\gcd(B_1,\ldots,B_i).
\]

从高指标向低指标回代时，\(c_i\) 必须落在一个模
\(g_{i-1}/g_i\) 的精确同余类中；程序在这个同余类里选择使当前残差
\(|R-c_iB_i|\) 最小的代表。这给出一个精确整数表示，可视为非标准带符号
进位展开。程序还实现了尾 gcd 贪心、不同切点的混合消元，以及把高指标
后缀压成一个自由 gcd 变量的两前缀 CVP 候选。

结果比三项搜索好得多。对 \(Q=10^{500}+5\) 和前 45 个形式，三项最佳
归一化对数误差评分为

\[
542.172620\ldots,
\]

而高维平衡链降到

\[
\boxed{24.636346\ldots}.
\]

同一评分在不同尺度上为

\[
\begin{array}{c|c|c}
n&\text{形式数}&\text{高维链评分}\\ \hline
50&45&25.242260\\
100&45&25.233642\\
200&45&24.942700\\
300&45&25.193240\\
500&60&24.108836\\
1000&100&25.257475
\end{array}
\]

所以维数不足确实解释了原来约 500 的大部分余量，但新评分停在约 25，
没有随 \(n\) 下降。以 \(n=500\)、45 个形式为例，误差预算几乎完全由

\[
c_1=-1981120679450
\]

贡献；其单项对数贡献已是 \(24.636251\ldots\)。尝试先压低低指标系数
只会把代价转移到下一项：同一实例中，平衡前缀、第一切点混合和两前缀
CVP 的评分分别是

\[
24.6363,qquad40.6159,qquad47.0107.
\]

目标选择也受一个精确同余限制。已核查范围内全部 primitive
\(B_i\) 的 gcd 为 15，而 \(10^n\equiv10\pmod {15}\)。因此在
\(a\in\{\pm2,\ldots,\pm9\}\) 中，只有

\[
a=-5
\]

使 \(15\mid10^n-a\)。这不是搜索偏好，而是严格可解性条件。

新增 `obstruction` 模式还会把“总评分小于 0”转成低指标系数的必要盒约束
同余。只审计前两个系数时仍有小盒内见证，所以尚不能给出全维不可能
定理；阻塞会继续传到第三项以后。当前结论是：高维合成路线尚未失败，
但下一步必须是真正的多层加权格约化或盒约束证明，继续增加三项、调整
贪心切点已经不足以跨越剩余正余量。

## 49. 真实权重修正、精确对偶证书与有限回返

渐近权重不能直接代替有限指标上的

\[
w_j=|A_j+B_j\pi|.
\]

例如某个 \(n=65\) 实例的渐近评分为 \(-0.335\ldots\)，但用高精度
真实误差重算后，三角和对数为 \(0.912\ldots\)，不能给出小于 1 的
证书。因此 `pi-linear-form-lll.py` 增加了 `--actual-weights`，后续有限
结论一律用真实权重审计。

对 \(Q=10^{22}+5\)，30 个形式给出

\[
P=-31415926535897932384642,
\qquad
P+Q\pi=0.141796062977808164\ldots .
\]

脚本 `pi-machin-certificate.py` 不把小数版 \(\pi\) 当输入，而使用

\[
\pi=16\arctan(1/5)-4\arctan(1/239)
\]

及交错级数的精确有理上下界。40 项便严格证明

\[
0.1417960629778081640072106674557241658
<\|(10^{22}+5)\pi\|
<0.1417960629778081640072106674557241707.
\]

同一工具用 300 项也严格锁定了

\[
\|(10^{334}+5)\pi\|
=0.0005041851026098712391205165108197264\ldots .
\]

这解决了有限数值证书的可复核性，但不提供趋零子列。

真实权重下，单一 \((2,3)\) 族在 \(n\le1000\) 的记录包括

\[
\begin{array}{c|c}
n&\log(\text{三角证书})\\ \hline
22&-0.8379\\
29&-1.0737\\
43&-1.2097\\
127&-1.6269\\
205&-1.7022\\
236&-2.7792
\end{array}
\]

继续把同族项数从 30 增至 90 没有明显打破 \(-2.7792\ldots\) 平台。
精确有理对偶计算还证明若干渐近代理格的最短可能评分本来就大于 0，
所以那些实例不是 LLL 搜索失败。

## 50. 任意参数的 Salikhov 积分生成器

Zeilberger--Zudilin 的 Maple 包把 Salikhov 积分推广到参数 \((A,B)\)。
令 \(t=x-5\)，偶指标积分可写成

\[
\frac1i\int_{-1-2i}^{-1+2i}
\frac{[t(t^4+6t^2+25)]^{2An}}
{(t^2-25)^{2Bn+1}}\,dt=C_{A,B,n}+D_{A,B,n}\pi.
\]

无需通用符号积分。定义

\[
I_{k,m}=\frac1i\int_{-1-2i}^{-1+2i}
\frac{t^{2k}}{(t^2-25)^m}\,dt,
\]

则有精确递推

\[
\boxed{I_{k,m}=I_{k-1,m-1}+25I_{k-1,m}.}
\]

\(I_{0,1}=-\pi/20\)，其余 \(I_{0,m}\) 由标准有理积分降阶得到；端点互为
共轭，所以非对数部分全是有理数。这给出了只用 `Fraction` 的专用算法。
新工具 `pi-generalized-salikhov.py` 对 \((2,3)\) 前四项生成的 primitive
整数对与旧生成器逐项完全一致。

作者网页还提供 `SalikhovDataFile.txt`，含 60 个互素参数族的三阶递推。
文件已保存到研究目录。混合引擎先用上述积分算法生成 \(n=0,1,2\)，再解析
Maple 递推推进；对 \((2,3),(3,5),(5,8),(7,10)\) 的前 10 项，直接积分
与递推结果全部精确相等。\((7,10)\) 的 120 项现可在约 1.7 秒内生成。

低指标参数搜索确认 \((2,3)\) 仍是最稳定的单族。
\((7,11),(9,14),(13,20)\) 等数据库外参数提供新方向，但没有显示更好的
渐近误差指数。

## 51. 多个独立积分族：有限覆盖改善，但仍会重编码回返

把 \((3,5),(5,8),(7,10),(8,13)\) 各 10 项加入原 20 项后，
\(n\le500\) 的最佳评分降至

\[
-6.667550111\ldots\quad(n=334),
\]

并且主贡献确实来自多个参数族，不是单族换皮。把全部经验上有效的族加入
后，\(n=334\) 达到

\[
-7.592567090235875\ldots,
\]

恰好等于真实距离的对数。这说明更大的格已经把最近整数精确重编码出来。

低指标形式扫描到 \(n=5000\) 没有超过 334，但这时最大分母与目标严重
失配。使用文献递推把多个族推进到第 120 项，并按步长稀疏取样后，最大
分母达到约 4000 位。直接单起点 Babai 在高维条件数下会明显失效；恢复
多起点和方向池后得到

\[
\begin{array}{c|c|c}
n&\log(\text{联合证书})&
\log\operatorname{dist}((10^n+5)\pi,2\mathbb Z)\\ \hline
1000&-0.093120003947&-0.093120003947\\
2000&-1.062877478386&-1.062877478386
\end{array}
\]

在 \(n=1000\) 时普通最近整数是奇数，

\[
\log\|(10^{1000}+5)\pi\|=-2.420064975060\ldots,
\]

但所有 Salikhov 形式的常数系数都是偶数，因此组合只能到达偶整数；到
最近偶整数的距离为 \(0.911084160040379\ldots\)，其对数正是
\(-0.093120003947\ldots\)。在 \(n=2000\) 时普通最近整数本来就是偶数。
所以两个实例都精确饱和了“最近可达偶整数”，仍然没有出现独立于真实
回返的渐近衰减律。

目标扫描现在支持 `--scan-refine-top`、`--target-scan-start` 和
`--scan-report-top`：先用 Babai 筛选，再只精修最佳候选，避免对每个指数
重复昂贵的 \(L^1\) 精修。

## 52. 加权核格覆盖定理，以及精确的奇偶障碍

令

\[
L_i=A_i+B_i\pi,\qquad w_i=|L_i|,\qquad
\Lambda=\{c\in\mathbb Z^m:B\mathbin{\cdot}c=0\}.
\]

若 \(v_1,\ldots,v_{m-1}\) 是 \(\Lambda\) 的整数基，定义

\[
\rho=\frac12\sum_{j=1}^{m-1}\sum_{i=1}^m |v_{j,i}|w_i.
\]

对任意 \(\gcd(B_i)\mid Q\) 和任意 \(B_k\ne0\)，基本平行体给出严格界

\[
\boxed{
\min_{B\cdot c=Q}\sum_i|c_i|w_i
\le \rho+\frac{|Q|w_k}{|B_k|}.}
\]

证明只需取实解 \(x_k=Q/B_k\)，再在加权核格的基本平行体中把它约到
同一整数仿射格。该判据由 `--covering-bound` 实现；它一次控制整段目标，
而不是逐个运行 CVP。

然而还存在一个不可由 LLL 改善的整数下界。令

\[
g=\gcd_i B_i,\qquad
\Delta=\gcd_{i<j}(A_iB_j-A_jB_i),\qquad d=\Delta/g.
\]

则映射 \(v\mapsto A\cdot v\) 把 \(\Lambda\) 映到 \(d\mathbb Z\)。任意核基
的像必须生成 \(d\mathbb Z\)，且

\[
\sum_i|v_i|w_i\ge |A\cdot v|.
\]

因此每个基平行体证书都满足

\[
\boxed{\rho\ge d/2.}
\]

对所有已生成的 Salikhov primitive 形式，\(A_i\) 为偶数、\(B_i\) 为奇数；
多族组合仍有

\[
g=3,\qquad\Delta=6,\qquad d=2.
\]

实际 LLL 基给出

\[
\log\rho=0.002335541723\ldots,
\]

而不变量下界是 \(\log(d/2)=0\)。所以该基已经离理论最优只差约
0.234%，但任何“统一覆盖所有目标”的基平行体方法都不可能把上界压到
1 以下，更不可能令其趋于 0。

这不是 π 正规性问题的反证。它说明证明必须使用特殊目标
\(Q=10^n+5\) 的相位信息；若抹掉目标相位、要求统一覆盖所有可解 \(Q\)，
奇偶不变量会把方法精确卡在 1。

## 53. 当前严格前沿

新工具把计算前沿推进了三步：真实有限权重、任意参数积分族、以及快速
高指标递推；多族确实消除了单族的一部分覆盖半径。但它也暴露了两个
不能靠继续加维数解决的事实：

1. 足够大的格往往只是把到 \(2\mathbb Z\) 的真实距离重新编码，不能推出
   一列评分趋零；
2. 不使用 \(10^n+5\) 特殊相位的统一覆盖论证受 \(d=2\) 奇偶障碍限制。

因此下一条可证明的充分条件必须是“目标相关覆盖”：控制
\(10^n+5\) 所在仿射核格相对于奇偶层的相位，并证明某个子列到正确整数层
的距离趋零。这与前面的上回返判据一致，只是现在已经知道了 Salikhov
线性形式能提供的最佳局部几何，以及它缺少的那一个离散相位输入。

截至这里，仍没有证明或反证 \(\pi\) 的十进制展开包含每个有限数字串，
也没有证明 \(\pi\) 是十进制正规数。

## 54. 二维乘法轨道与“对角缺陷”判据

令

\[
T_q(x)=qx\pmod 1,
\qquad
E_x=\overline{\{T_{10}^n x:n\ge 0\}}.
\]

对 \(R\ge0\)，再令

\[
U_R(E_x)=
\bigcup_{0\le r\le R}\bigl(T_2^rE_x\cup T_5^rE_x\bigr),
\]

并把 \(R_x(\delta)\) 定义为使 \(U_R(E_x)\) 成为圆周上的
\(\delta\)-网所需的最小 \(R\)。这里 \(r\) 正是二维指数
\((a,b)\) 偏离十进制对角线 \(a=b\) 的距离，因为

\[
2^a5^b=
\begin{cases}
2^{a-b}10^b,&a\ge b,\\
5^{b-a}10^a,&b\ge a.
\end{cases}
\]

Furstenberg 的 \(\times2,\times5\) 拓扑稠密定理说明：只要 \(x\) 无理，
\(\{2^a5^b x\pmod1:a,b\ge0\}\) 就稠密。因此每个
\(R_x(\delta)\) 都是有限的。问题不再是它是否有限，而是它随分辨率
\(\delta\to0\) 增长多快。

有如下严格判据：

\[
\boxed{
R_x(\delta)=o\!\left(\log\frac1\delta\right)
\quad\Longrightarrow\quad
E_x=[0,1].}
\]

所以若能对 \(x=\pi\) 证明这个次对数“对角缺陷”界，就已经证明
\(\pi\) 包含每个有限十进制数字串；完全不需要先证明频率正确。

证明分三步。

1. 若 \(E_x\ne[0,1]\)，则存在一个十进制柱区间 \(C_w\) 与 \(E_x\)
   不相交。由于 \(T_{10}(E_x)\subset E_x\)，\(E_x\) 中每个数的展开都
   避开同一个有限词 \(w\)。故 \(E_x\) 包含在禁词子移位 \(K_w\) 中。
2. 禁掉一个有限词会严格降低熵。因而存在 \(d_w<1\) 和常数 \(C_w\)，
   使其覆盖数满足
   \[
   N(K_w,\eta)\le C_w\eta^{-d_w}.
   \]
3. \(T_{2^r}\) 和 \(T_{5^r}\) 至多把尺度放大 \(5^r\)，所以
   \[
   N(U_R(E_x),\delta)
   \le C'_w\delta^{-d_w}5^{d_wR}.
   \]
   另一方面，若 \(U_R(E_x)\) 是 \(\delta\)-网，它至少需要
   \(c/\delta\) 个尺度为 \(\delta\) 的区间覆盖。于是
   \[
   R_x(\delta)\ge
   \frac{1-d_w}{d_w\log5}\log\frac1\delta-O_w(1).
   \]
   这与次对数上界矛盾。

这个判据给出了一个新的、可量化的二选一：

- 若十进制轨道稠密，则 \(R_x(\delta)=0\)；
- 若漏掉某个词，则二维稠密轨道要填满精度 \(\delta\) 的圆周，必须离开
  对角线至少 \(c_w\log(1/\delta)\) 那么远。

它比直接估计 \(\{10^n\pi\}\) 多用了一个真实的已知定理，并把缺口变成
了明确的定量问题。但目前仍缺少对 \(\pi\) 的上界

\[
R_\pi(\delta)=o\!\left(\log\frac1\delta\right).
\]

普通的 Furstenberg 定理只给出 \(R_\pi(\delta)<\infty\)，没有增长率；
BBP、Machin 和现有无理性测度也都还不能给出上述次对数界。因此这是一条
新的可攻路线，而不是已经完成的证明。

这里可以与一条真正的有效结果比较。Bourgain--Lindenstrauss--Michel--
Venkatesh, *Some effective results for \(\times a\times b\)*,
Ergodic Theory Dynam. Systems 29 (2009), DOI
`10.1017/S0143385708000898`，证明：若 \(a,b\) 乘法独立，且 \(x\) 满足
有限型 Diophantine 下界，则

\[
\{a^s b^t x:0\le s,t\le N\}
\]

是 \((\log\log N)^{-c(a,b)}\)-稠密的。\(\pi\) 的有限无理性测度保证它
满足所需前提，所以取 \(a=2,b=5\) 后，这给出了 \(\pi\) 的严格二维定量
稠密性。但是该方形轨道容许对角缺陷 \(|s-t|\le N\)。若把
\(\delta=(\log\log N)^{-c}\) 反解，所得上界大致是

\[
R_\pi(\delta)
\le \exp\!\bigl(\exp(C\delta^{-1/c})\bigr),
\]

而判据所需的是 \(o(\log(1/\delta))\)。两者不是常数或一个对数的差距，
而是双指数上界与次对数目标之间的差距。现有有效 Furstenberg 定理因此
验证了二维部分，却完全没有解决“靠近 \(s=t\) 的薄带”这一核心问题。

## 55. 薄带反证尝试及其严格失败点

假设 \(\pi\) 漏掉词 \(w\)。第 54 节已经给出

\[
R_\pi(\delta)\ge c_w\log\frac1\delta-O_w(1).
\tag{55.1}
\]

另一方面，有效 Furstenberg 定理对某个 \(\kappa>0\) 给出

\[
\delta_N=(\log\log N)^{-\kappa},
\qquad
\{2^a5^b\pi:0\le a,b\le N\}
\text{ 是 }\delta_N\text{-稠密的}.
\]

把 \((a,b)\) 写成对角部分和缺陷部分后，整个方形包含在
\(U_N(E_\pi)\) 中，故

\[
R_\pi(\delta_N)\le N.
\tag{55.2}
\]

将 \(\delta_N\) 代入 (55.1)，禁词假设只给出

\[
R_\pi(\delta_N)
\ge c_w\kappa\log\log\log N-O_w(1).
\]

这与 (55.2) 完全相容，因为

\[
\log\log\log N=o(N).
\]

所以直接把现有有效 \(\times2,\times5\) 定理代入禁词维数界，不能得到
矛盾。需要的改进是把方形轨道中的缺陷 \(|a-b|\le N\) 压缩为

\[
|a-b|=o\!\left(\log\frac1\delta\right),
\]

而不是只优化有效定理中的常数或对数次数。

有限无理性测度也不能单独完成这一步。确实，存在由 Sturmian 词构造的
显式十进制数，它们只使用两个数字、因而漏掉大量有限词，同时无理性指数
仍然有限。这样的数同样满足 Bourgain--Lindenstrauss--Michel--Venkatesh
定理的 Diophantine 前提，但其十进制轨道显然不稠密。因此下面三条信息的
组合在逻辑上仍然不够：

1. \(x\) 无理甚至超越；
2. \(x\) 的无理性指数有限；
3. 完整二维轨道 \(\{2^a5^b x\}\) 有有效稠密估计。

任何成功证明都必须再输入一条只对 \(\pi\) 的具体解析结构成立的薄带估计。
用指数和写，所需的新工具可以取为：对 \(H\to\infty\)，在某个
\(R=o(\log H)\) 下控制

\[
\sum_{|r|\le R}\sum_{n<N}
e\!\left(h\,2^{r_+}5^{r_-}10^n\pi\right),
\qquad 1\le |h|\le H,
\]

使相应薄带轨道成为 \(H^{-1}\)-网。现有 BBP、Machin、Salikhov 公式尚未
给出这种薄带指数和的抵消。

## 56. 一个十进制兼容的精确对数级数

使用恒等式

\[
\frac\pi4=2\arctan\frac13+\arctan\frac17.
\]

它可由下面的高斯整数恒等式直接验证：

\[
(3+i)^2(7+i)=50(1+i).
\]

令

\[
z_1=\frac{1-3i}{10},
\qquad
z_2=\frac{3-i}{10}.
\]

因为

\[
1-z_1=\frac{9+3i}{10},
\qquad
1-z_2=\frac{7+i}{10},
\]

二者的辐角分别是 \(\arctan(1/3)\) 与 \(\arctan(1/7)\)。再用
\(\log(1-z)=-\sum_{n\ge1}z^n/n\)，得到精确恒等式

\[
\boxed{
\pi=-4\sum_{n=1}^{\infty}
\frac{\Im\bigl(2(1-3i)^n+(3-i)^n\bigr)}{n10^n}.}
\tag{56.1}
\]

这里没有使用 \(\pi\) 的预计算数字。系数完全由两个整数递推产生。令

\[
u_n=\Im(1-3i)^n,
\qquad
v_n=\Im(3-i)^n,
\]

则

\[
u_0=0,\quad u_1=-3,\quad
u_{n+2}=2u_{n+1}-10u_n,
\]

\[
v_0=0,\quad v_1=-1,\quad
v_{n+2}=6v_{n+1}-10v_n.
\]

因此若 \(c_n=-4(2u_n+v_n)\)，则 \(c_n\in\mathbb Z\) 且

\[
\pi=\sum_{n\ge1}\frac{c_n}{n10^n}.
\tag{56.2}
\]

余项也有完全显式的界。因为

\[
|z_1|=|z_2|=10^{-1/2},
\]

所以

\[
\left|\pi-\sum_{n=1}^{M}\frac{c_n}{n10^n}\right|
\le
\frac{12}{M+1}
\frac{10^{-(M+1)/2}}{1-10^{-1/2}}.
\tag{56.3}
\]

对十进制移位 \(10^N\pi\)，取

\[
M\ge 2(N+L)+O(1)
\]

即可把放大后的余项压到 \(10^{-L}\) 以下。于是任意固定长度的目标区间
可以严格化为下面这个有限模分布问题：

\[
\left\{
\sum_{n=1}^{M}\frac{c_n10^{N-n}}n
\right\},
\qquad M\asymp 2N.
\tag{56.4}
\]

式 (56.1) 的价值在于：在这条研究路线中，它把 π 的解析定义、十进制底数
和范数恰为 10 的高斯整数递推放在同一个公式中。它不是普通的十进制截断，
也不是从已知数字反推。

但它尚未自动给出稠密性。新的核心引理变成：证明 (56.4) 随 \(N\) 的
分数部分稠密，或者至少进入每个固定十进制柱区间。困难集中在变化分母
\(n\)、递推系数 \(c_n\) 与跨越 \(M\asymp N\) 项的进位相互作用。若能对
这些模和建立抵消或混合定理，便会得到真正使用 π 特殊公式的证明路线。

## 57. 阶段交接摘要

- 目标是证明 π 的十进制展开包含每个有限词；这比十进制正规性弱，但仍是公开问题。
- 最关键的等价判据是
  \[
  π\text{ 包含每个有限十进制词}
  \iff
  \liminf_{n\to\infty}\|(10^n-2)π\|=0.
  \]
- Furstenberg 定理只能保证每个词出现在某个 \(2^mπ\) 中，尚不能把 \(m\) 固定为零。
- 无理数度、BBP、Machin、Padé、Mahler、10-adic 和格方法已提供很多下界、取位器或有限回返，但都没有制造出指定回返量趋零的无穷子列。
- 前 3500 万位中，π 在第 32,911,429 位起匹配 \(2π\) 小数部分前 9 位；这只是有限证据。
- 下一阶段只应优先攻击“上回返”：尝试证明 \(\|(10^{n_j}-a)π\|\to0\)，攻击收敛分母上的超短模指数轨道，或对近对角 \(\times2,×5\) 薄带建立次线性覆盖。
- 第 56 节的十进制兼容对数级数把问题化为一个明确的有限模和分布问题，是当前最直接利用 π 特殊解析结构的续研起点。

一句话总结：前一阶段已经把缺口定位为“指定指数上的上回返”；继续增加等价编码或单次数值命中不会自动跨过这一门槛。

## 58. 素指标 Frobenius 同余与不可消去的非十进制分母

第 56 节的系数还有一个精确的素指标结构。令

\[
\alpha=1-3i,\qquad \beta=3-i,
\qquad
c_n=-4\,\Im(2\alpha^n+\beta^n).
\]

其普通生成函数为

\[
\boxed{
\sum_{n\ge1}c_nz^n
=
\frac{28z-152z^2+280z^3}
{1-8z+32z^2-80z^3+100z^4}.}
\]

因此

\[
c_1=28,\quad c_2=72,\quad c_3=-40,
\]

且对 \(n\ge4\)，

\[
c_n=8c_{n-1}-32c_{n-2}+80c_{n-3}-100c_{n-4}.
\tag{58.1}
\]

记模 4 的非平凡特征为

\[
\chi_4(p)=(-1)^{(p-1)/2}
=
\begin{cases}
1,&p\equiv1\pmod4,\\
-1,&p\equiv3\pmod4.
\end{cases}
\]

对每个奇素数 \(p\)，Frobenius 同余在
\(\mathbb Z[i]/p\mathbb Z[i]\) 中给出

\[
(a+bi)^p\equiv a+b\chi_4(p)i\pmod p.
\]

从而

\[
\Im(\alpha^p)\equiv-3\chi_4(p),
\qquad
\Im(\beta^p)\equiv-\chi_4(p)\pmod p,
\]

并得到精确同余

\[
\boxed{c_p\equiv28\chi_4(p)\pmod p.}
\tag{58.2}
\]

因此除 \(p=7\) 外，每个奇素数指标都满足

\[
\boxed{p\nmid c_p.}
\tag{58.3}
\]

这个同余还能转成一个整体分母障碍。令

\[
S_M=\sum_{n=1}^{M}\frac{c_n}{n10^n},
\qquad
L_M=\operatorname{lcm}(1,2,\ldots,M).
\]

用公分母 \(10^ML_M\) 合并各项。若

\[
\frac M2<p\le M
\]

且 \(p\) 为素数，则 \(1,\ldots,M\) 中唯一的 \(p\) 的倍数就是
\(p\) 本身。因此合并后的分子模 \(p\) 只剩下第 \(p\) 项：

\[
\operatorname{num}(S_M)
\equiv
c_p10^{M-p}\frac{L_M}{p}
\not\equiv0\pmod p.
\]

这里 \(p>7\) 时已用 (58.2)，而
\(10^{M-p}L_M/p\) 也不被 \(p\) 整除。故在最简分数中，

\[
\boxed{
\prod_{M/2<p\le M}p
\ \bigm|\ 
\operatorname{den}(S_M)
\qquad(M>14).}
\tag{58.4}
\]

素数定理给出

\[
\log\prod_{M/2<p\le M}p
=\vartheta(M)-\vartheta(M/2)
=\frac M2+o(M),
\]

所以

\[
\boxed{
\operatorname{den}(S_M)
\ge \exp\!\left(\frac M2+o(M)\right).}
\tag{58.5}
\]

乘上 \(10^N\) 不会约掉这些奇素数。因此第 56 节的有限模和

\[
10^NS_M
=\sum_{n=1}^{M}\frac{c_n10^{N-n}}n
\]

在 \(M=2N+O(1)\) 时，其最简分母中单是不可消去的奇素数部分就至少占

\[
\boxed{
\log_{10}\operatorname{den}(10^NS_M)
\ge
\frac{N}{\log 10}+o(N)
=0.434294\ldots N+o(N).}
\tag{58.6}
\]

这证明了一个具体的阻塞：(56.4) 不能靠逐项约分或普通的公分母消去，变成只含
\(2,5\) 两个素数的固定十进制状态。任何混合证明都必须真正处理随
\(M\) 增长的大量奇素数模数，或先找到一种超越有限截断分母的新解析重组。当然，(58.4) 并不排除后一种重组，也不是非正规性证明。

复现脚本 `pi-decimal-log-audit.js` 使用 (58.1) 的 BigInt 递推和精确最简分数审计。例如

```powershell
node .\pi-decimal-log-audit.js 10000 2000
```

对所有不超过 10000 的奇素数验证 (58.2) 无失败；前 2000 项和的最简分母有 2559 位十进制数字，并保留了
\((1000,2000]\) 中全部 135 个素数因子。这些素数的乘积本身已有 428 位数字，与 (58.5) 的渐近量级一致。

## 59. 将第 24 节的 Möbius--反正切反演作用于新对数级数

第 58 节证明了有限截断的非十进制分母不会普通地约掉。但若不要求保留原来的逐项截断，则确实存在一种精确的无穷重组。把第 24 节的恒等式

\[
z=
\sum_{\substack{r\ge1\\r\text{ 为奇数}}}
\frac{\mu(r)\chi_4(r)}r\arctan(z^r)
\]

逐项作用于第 56 节的对数级数，就能把所有显式的 \(1/n\) 分母吸收进反正切核。新的算术内容是：重组后的系数不仅是有理数，而且全部是整数。

对任意 \(n\ge1\)，定义

\[
\boxed{
b_n=
\frac1n
\sum_{\substack{d\mid n\\ d\text{ 为奇数}}}
\mu(d)\chi_4(d)c_{n/d}.}
\tag{59.1}
\]

这里 \(\mu\) 是 Möbius 函数，\(\chi_4\) 是第 58 节的模 4 特征。一个非显然但可完全初等证明的事实是

\[
\boxed{b_n\in4\mathbb Z\qquad(n\ge1).}
\tag{59.2}
\]

先证明奇素数幂的整除性。对奇素数 \(p\)，令

\[
\sigma_p(z)=
\begin{cases}
z,&p\equiv1\pmod4,\\
\overline z,&p\equiv3\pmod4.
\end{cases}
\]

Frobenius 同余及归纳法给出，对每个 Gaussian 整数 \(z\) 和 \(a\ge1\)，

\[
\boxed{
z^{p^a}\equiv
\sigma_p(z)^{p^{a-1}}
\pmod {p^a}.}
\tag{59.3}
\]

归纳步只用到：若 \(x\equiv y\pmod {p^a}\)，则二项式展开给出
\(x^p\equiv y^p\pmod {p^{a+1}}\)。将 (59.3) 应用于 \(\alpha,β\) 并取虚部，得到对任意 \(r\ge1\)，

\[
\boxed{
c_{rp^a}
\equiv
\chi_4(p)c_{rp^{a-1}}
\pmod {p^a}.}
\tag{59.4}
\]

写 \(n=2^km\)，其中 \(m\) 为奇数。若 \(p^a\Vert m\)，就把 (59.1) 的分子中不含 \(p\) 的除数 \(e\) 与 \(pe\) 配对。每对为

\[
\mu(e)\chi_4(e)
\left(
c_{n/e}-\chi_4(p)c_{n/(pe)}
\right),
\]

由 (59.4) 被 \(p^a\) 整除。因此整个分子被 \(m\) 整除。

2 的幂也不会造成障碍，因为

\[
\alpha=(1-i)(2-i),
\qquad
\beta=(1-i)(2+i).
\]

所以

\[
2^{\lfloor r/2\rfloor+2}\mid c_r.
\tag{59.5}
\]

当 \(r=2^k\times\text{奇数}\) 时，(59.5) 实际给出更强的

\[
2^{k+2}\mid c_r.
\]

对 \(k=0\) 这来自 \(4\mid c_r\)；对 \(k\ge1\)，只需注意
\(\lfloor r/2\rfloor+2\ge2^{k-1}+2\ge k+2\)。(59.1) 分子中每一项的指标都保留同一个 \(2^k\)，故分子被 \(2^{k+2}\) 整除。再结合它被奇数 \(m\) 整除以及
\((2^k,m)=1\)，即得 (59.2)。

反演 (59.1) 可得

\[
c_n=
\sum_{\substack{q\mid n\\ n/q\text{ 为奇数}}}
q b_q\chi_4(n/q).
\tag{59.6}
\]

而

\[
\arctan(z^q)
=
\sum_{j\ge0}\frac{(-1)^jz^{q(2j+1)}}{2j+1}
=
\sum_{r\text{ 为奇数}}\frac{\chi_4(r)z^{qr}}r.
\]

因此 (59.6) 逐个系数地证明了形式幂级数恒等式

\[
\boxed{
\sum_{n\ge1}\frac{c_nz^n}{n}
=
\sum_{n\ge1}b_n\arctan(z^n).}
\tag{59.7}
\]

在 \(z=1/10\) 处两边绝对收敛。结合 (56.2)，得到新的精确展开

\[
\boxed{
π=
\sum_{n=1}^{\infty}b_n\arctan(10^{-n}),
\qquad b_n\in4\mathbb Z.}
\tag{59.8}
\]

因此令 \(a_n=b_n/4\)，就得到一个更标准的整系数 Machin 形式：

\[
\boxed{
\fracπ{4}
=
\sum_{n=1}^{\infty}a_n\arctan(10^{-n}),
\qquad a_n\in\mathbb Z.}
\tag{59.9}
\]

前 12 个 \(b_n\) 为

```text
28, 36, -4, -96, 228, 1884, 3684, -2688,
-23848, -9108, 167508, 219616
```

相应的 \(a_n\) 为

```text
7, 9, -1, -24, 57, 471, 921, -672,
-5962, -2277, 41877, 54904
```

这个展开不读取 π 的任何小数位；\(b_n\) 由四阶整数递推、奇除数和 Möbius 反演完全确定。它与第 12 节的贪心十进制 Machin 展开不同：这里的系数有符号且不有界，但有一个闭合的算术公式。

收敛速度仍可显式控制。由 \(|c_r|\le12\cdot10^{r/2}\) 以及 (59.1)，

\[
|b_n|
\le
\frac{12}{n}
\sum_{\substack{d\mid n\\d\text{ 为奇数}}}
10^{n/(2d)}
\le
\frac{24}{n}10^{n/2}.
\]

因此

\[
\boxed{
\left|
π-∑_{n=1}^{M}b_n\arctan(10^{-n})
\right|
\le
\frac{24}{M+1}
\frac{10^{-(M+1)/2}}{1-10^{-1/2}}.}
\tag{59.10}
\]

式 (59.8) 正面回应了第 58 节留下的“新解析重组”可能性：有限最简分母虽包含指数多的奇素数，无穷反演后仍可把它们全部装入标准的十进制反正切核。

但这仍不是上回返定理。若重新展开每个 \(\arctan(10^{-n})\)，奇分母和跨尺度进位会再次出现；若用正切加法公式，则要控制指数快速增长的有理 Möbius 状态。所以新的最小目标是：从 (59.1) 的“原始轨道计数型” Möbius 结构中推出反正切部分和的模 1 抵消，而不是只再次证明它能精确计算 π。

`pi-decimal-log-audit.js` 现同时验证 (59.1) 的整性、\(4\mid b_n\) 以及 (59.6) 的反演。在前 10000 项中三项检查均无失败。

## 60. 新 Machin 系数的主项是一条零熵代数旋转

式 (59.8) 看上去给出了一串快速变号、幅度快速增长的整系数。但这些系数的主部其实是一条非常低复杂度的圆周旋转，不是独立随机扰动。

令

\[
\phi=\arctan\frac13,
\qquad
\lambda=e^{2i\phi}=\frac{4+3i}{5}.
\]

因为

\[
\alpha=\sqrt{10}\,e^{i(\phi-\pi/2)},
\qquad
\beta=\sqrt{10}\,e^{-i\phi},
\]

第 56 节的系数可精确写成

\[
\boxed{
c_n=10^{n/2}F_{n\bmod4}(n\phi),}
\tag{60.1}
\]

其中

\[
\begin{aligned}
F_0(x)&=-4\sin x,\\
F_1(x)&=4(\sin x+2\cos x),\\
F_2(x)&=12\sin x,\\
F_3(x)&=4(\sin x-2\cos x).
\end{aligned}
\tag{60.2}
\]

这里还能先排除精确零点。\(\lambda\) 不是单位根：否则它的实部 \(4/5\) 会是单位根的有理实部，但后者只可能是
\(0,\pm1/2,\pm1\)。对 (60.2) 的四个分支：

- \(F_0(n\phi)=0\) 或 \(F_2(n\phi)=0\) 会给出 \(\lambda^n=1\)；
- 当 \(n\equiv1\pmod4\) 时，\(F_1(n\phi)=0\) 会给出
  \(\lambda^{n+1}=-i\)；
- 当 \(n\equiv3\pmod4\) 时，\(F_3(n\phi)=0\) 会给出
  \(\lambda^{n-1}=i\)。

每种情形都会强迫 \(\lambda\) 为单位根，故

\[
\boxed{c_n\ne0\qquad(n\ge1).}
\tag{60.3}
\]

现在回到 \(a_n=b_n/4\)。在 (59.1) 中分离 \(d=1\) 的主项；其余奇除数都至少是 3。使用 \(|c_r|\le12\cdot10^{r/2}\) 得

\[
\boxed{
a_n=\frac{c_n}{4n}+E_n,
\qquad
|E_n|\le3\cdot10^{n/6}.}
\tag{60.4}
\]

因此 \(a_n\) 的主项就是 (60.1) 的代数旋转。为了排除主项与零点过分靠近，可以使用标准的 Baker--Wüstholz 代数数对数线性形下界。对固定代数数
\(\lambda\) 和四次单位根 \(\zeta\)，存在常数 \(C>0\)，使

\[
|\lambda^m-\zeta|\ge m^{-C}
\]

对所有充分大的 \(m\) 成立。结合上面三种零点形式，得到某个 \(C_1>0\) 使

\[
|F_{n\bmod4}(n\phi)|\ge n^{-C_1}
\]

对所有充分大的 \(n\) 成立。因为
\(10^{n/2}n^{-C_1-1}\) 最终压倒 \(10^{n/6}\)，(60.4) 便推出

\[
\boxed{
\operatorname{sgn}(a_n)
=
\operatorname{sgn}(c_n)
=
\operatorname{sgn}\!\left(F_{n\bmod4}(n\phi)\right)
}
\tag{60.5}
\]

对所有充分大的 \(n\) 成立；同时对某个 \(C_2>0\)，

\[
|a_n|\ge 10^{n/2}n^{-C_2}.
\tag{60.6}
\]

式 (60.5) 对“系数随机性”给出了一个严格的负面边界。将状态扩充为

\[
(x,r)\longmapsto(x+\phi,r+1\bmod4)
\]

后，\(\operatorname{sgn}(a_n)\) 最终只是这条圆周旋转相对于有限个区间的编码。长度 \(L\) 的符号块数量因此至多为 \(O(L)\)，拓扑熵为零。所以单靠 \(a_n\) 的正负变号不可能提供证明 π 数字稠密所需的混合。

剩余可能携带高复杂度的只能是 \(|a_n|\) 的精确整数位、它们在不同模数下的剩余类，以及反正切部分和之间的进位。这把第 59 节的后续目标进一步缩小为：必须建立整数幅度或进位的模分布，而不是研究系数符号。

精确审计的前 10000 项中，\(c_n\) 无零项，且
\(\operatorname{sgn}(a_n)=\operatorname{sgn}(c_n)\) 没有一次失配。这与 (60.3)--(60.5) 一致，但有限检查本身不代替 Baker 下界。

## 61. Machin 系数的奇偶性可完全刻画，且末位极不均匀

系数 \(a_n\) 的模 2 和模 5 结构可以从 (59.1) 完全抽出。这给出了一个比第 60 节的符号零熵更强的负面结论：\((a_n)\) 本身的十进制末位不仅没有已知的混合，而且可严格证明高度偏置。

仍写

\[
n=2^km,
\qquad m\text{ 为奇数},
\]

并令

\[
G_n=
\sum_{\substack{d\mid m}}
\mu(d)\chi_4(d)c_{n/d}
=4na_n.
\tag{61.1}
\]

先考察奇偶性。当 \(k=0\) 时，由 (59.5)，对奇数 \(r\ge3\)有 \(8\mid c_r\)，而

\[
\frac{c_1}{4}=7\equiv1\pmod2.
\]

当 \(k=1\) 时，除 \(r=2\) 外的所有同层指标在除以 8 后都是偶数，而

\[
\frac{c_2}{8}=9\equiv1\pmod2.
\]

对 \(k\ge3\)，(59.5) 直接使每项在除以 \(2^{k+2}\) 后仍为偶数。\(k=2\) 的起始项另外用

\[
\frac{c_4}{2^{4}}=-24\equiv0\pmod2,
\]

其余项再用 (59.5)。因此只有 \(k=0,1\) 时、Möbius 和中的 \(n/d=2^k\) 这一项可能对奇偶性有贡献。它对应 \(d=m\)，并且只在 \(m\) 无平方因子时 \(\mu(m)\ne0\)。于是得到完全刻画

\[
\boxed{
a_n\text{ 为奇数}
\iff
v_2(n)\le1
\text{ 且 }n/2^{v_2(n)}\text{ 无平方因子}.}
\tag{61.2}
\]

下面考察模 5。四阶递推 (58.1) 模 5 化简为

\[
c_n\equiv3c_{n-1}+3c_{n-2}\pmod5,
\]

并且初值立即给出四周期

\[
\boxed{
c_n\equiv
\begin{cases}
3,&n\equiv1\pmod4,\\
2,&n\equiv2\pmod4,\\
0,&n\equiv3\pmod4,\\
1,&n\equiv0\pmod4
\end{cases}
\pmod5.}
\tag{61.3}
\]

对奇数 \(r\)，这也可写成

\[
c_r\equiv4(1+\chi_4(r))\pmod5.
\]

将它代入 (61.1)。对 \(n>1\)，由

\[
\sum_{d\mid m}\mu(d)=0
\qquad(m>1)
\]

和 \(\chi_4\) 的完全乘法性，得

\[
G_n\equiv
K_k
\prod_{p\mid m}(1-\chi_4(p))
\pmod5,
\tag{61.4}
\]

其中

\[
K_0=4,
\qquad K_1=2,
\qquad K_k=1\quad(k\ge2).
\]

当 \(5\nmid n\) 时，\(4n\) 在模 5 下可逆。乘积 (61.4) 等于零，当且仅当某个素因子满足 \(\chi_4(p)=1\)。所以

\[
\boxed{
5\nmid n, n>1
\quad\Longrightarrow\quad
5\mid a_n
\iff
\exists p\mid n, p\equiv1\pmod4.}
\tag{61.5}
\]

这个判据立即带来密度结论。由算术级数中 \(p\equiv1\pmod4\) 的素数倒数和发散，所有素因子都落在 \(p\equiv3\pmod4\) 的整数集合自然密度为零。因此

\[
\boxed{
\lim_{X\to\infty}
\frac1X
\#\{n\le X:5\nmid n, 5\mid a_n\}
=\frac45.}
\tag{61.6}
\]

也就是说，单是排除 \(5\mid n\) 的指标后，已经有占全部整数密度 \(4/5\) 的系数被 5 整除。

再与 (61.2) 合并可以直接计算末位 5 和 0 的密度下界。集合

\[
\left\{
n:5\nmid n, v_2(n)\le1,
\ n/2^{v_2(n)}\text{ 无平方因子}
\right\}
\]

的密度为

\[
\frac34\cdot\frac45
\prod_{p\ne2,5}\left(1-\frac1{p^2}\right)
=\frac5{\pi^2}.
\]

去掉其中没有 \(1\pmod4\) 素因子的零密度子集，剩下每个指标都使 \(a_n\) 同时为奇数且被 5 整除，因而末位是 5。余下的与 5 互素指标中，\(a_n\) 为偶数的部分密度是 \(4/5-5/\pi^2\)，且几乎全部被 5 整除。故

\[
\boxed{
\underline d\{n:a_n\equiv5\pmod {10}\}
\ge\frac5{\pi^2}
=0.5066059\ldots,}
\tag{61.7}
\]

\[
\boxed{
\underline d\{n:a_n\equiv0\pmod {10}\}
\ge\frac45-\frac5{\pi^2}
=0.2933940\ldots.}
\tag{61.8}
\]

这两个下界之和已经是 \(4/5\)。因此 \((a_n)\) 的十进制末位不可能均匀分布，更不可能把它当成独立随机数字流。注意这不会推出 π 的数字不均匀：从 \(a_n\) 到 π 的普通十进制数字之间还有反正切高次项和无界进位。

`pi-decimal-log-audit.js` 已加入 (61.2) 和 (61.5) 的精确检查。前 10000 项中两个判据均无失败。在这个仍很小的范围内，末位 0 和 5 分别出现 1646 次和 3166 次；向 (61.7)--(61.8) 的渐近密度收敛很慢，原因是“没有 \(1\pmod4\) 素因子”这个零密度集合的计数量只按对数幂速度衰减。

## 62. 整系数 Machin 展开的有理 Euler 乘积封闭

第 59 节的整系数反正切展开可以完全指数化。令

\[
H(z)=\sum_{n\ge1}a_n\arctan(z^n)
=\frac14\sum_{n\ge1}\frac{c_nz^n}{n}.
\]

在 \(|z|<10^{-1/2}\) 内两边绝对收敛。利用

\[
\arctan w=\frac1{2i}
\log\frac{1+iw}{1-iw}
\]

以及第 56 节的 \(\alpha=1-3i,\beta=3-i\)，得到精确 Euler 乘积

\[
\boxed{
\prod_{n=1}^{\infty}
\left(
\frac{1+iz^n}{1-iz^n}
\right)^{a_n}
=
\frac{(1-\alpha z)^2(1-\beta z)}
{(1-\overline\alpha z)^2(1-\overline\beta z)}.}
\tag{62.1}
\]

证明中的符号可直接核查。若

\[
F(z)=\sum_{n\ge1}\frac{c_nz^n}{n},
\]

则

\[
F(z)=2i\log
\frac{(1-\overline\alpha z)^2(1-\overline\beta z)}
{(1-\alpha z)^2(1-\beta z)}.
\]

左边乘积的对数是 \(2iH(z)=iF(z)/2\)，所以正好给出上述比值的倒数，即 (62.1)。

对 (62.1) 取对数导数，还得到一个有理 Lambert 级数恒等式：

\[
\boxed{
\sum_{n=1}^{\infty}
\frac{na_nz^{n-1}}{1+z^{2n}}
=
\frac6{1-2z+10z^2}
+
\frac1{1-6z+10z^2}.}
\tag{62.2}
\]

因此 \((a_n)\) 可以视为右边这个低次有理函数在反正切 Lambert 核下的整系数 Witt 坐标。第 59 节的 Möbius 公式正是 (62.2) 的系数反演；第 61 节的模 2、模 5 规律则是这组坐标在十进制素数上的第一层约化。

在 \(z=1/10\) 处，第 56 节的 Gaussian 恒等式给出

\[
(3+i)^2(7+i)=50(1+i),
\]

从而 (62.1) 化为

\[
\boxed{
\prod_{n=1}^{\infty}
\left(
\frac{10^n+i}{10^n-i}
\right)^{a_n}
=i.}
\tag{62.3}
\]

这个乘积完全不读取 π 的小数位。若截断为

\[
P_M=
\prod_{n=1}^{M}
\left(
\frac{10^n+i}{10^n-i}
\right)^{a_n}
\in\mathbb Q(i),
\]

则由 (59.10) 和单位圆上的弦长不超过对应弧长，

\[
\boxed{
|P_M-i|
\le
\frac{12}{M+1}
\frac{10^{-(M+1)/2}}{1-10^{-1/2}}.}
\tag{62.4}
\]

这给出了一族显式 Gaussian 有理数向 \(i\) 收敛的上界证书。但它也暴露了这条路线的精确信息损失点：乘积 (62.3) 只保留

\[
2H(1/10)=\fracπ2
\pmod {2π},
\]

却丢掉了对数的绕圈整数和实数分支。对 \(N\ge2\)，

\[
\exp\!\left(2i10^NH(1/10)\right)
=
\exp\!\left(i\,10^N\fracπ2\right)
=1,
\]

所以一旦只使用指数化乘积，所有十进制移位 \(10^Nπ\) 都坍缩成同一个平凡单位根。原问题所需的

\[
\{10^Nπ\}
\]

恰好存在于被指数映射忘掉的实对数分支中。因此 (62.1)--(62.3) 对推导系数同余和构造精确乘积很有用，但任何只在乘法群中进行的证明都不可能恢复十进制轨道。必须额外控制部分积对数的实分支或其进位整数。

## 63. 模 25 层完全周期化，密度 4/5 的系数被 25 整除

第 61 节只使用了 \(c_n\) 的模 5 四周期。在模 25 下，这条线性递推仍然可以完全处理，并得到更强的密度结论。

先给出一个一般的 5-adic 周期引理。在 Gaussian 整数环中

\[
5=(2+i)(2-i).
\]

而第 56 节的四个 Gaussian 底数满足

\[
\begin{aligned}
\alpha&=(2-i)(1-i),&qquad
\beta&=(2+i)(1-i),\\
\overline\alpha&=(2+i)(1+i),&qquad
\overline\beta&=(2-i)(1+i).
\end{aligned}
\]

在模 \((2+i)^s\) 和模 \((2-i)^s\) 的两个中国剩余分量中，每个底数要么被相应 Gaussian 素数整除，要么是单位。前者的第 \(n\) 次幂在 \(n\ge s\) 后消失；后者所在的单位群指数整除

\[
T_s=4\cdot5^{s-1}.
\]

因此中国剩余定理给出

\[
\boxed{
c_{n+T_s}\equiv c_n\pmod {5^s}
\qquad(n\ge s).}
\tag{63.1}
\]

对 \(s=2\)，\(T_2=20\)。直接核查唯一没被 (63.1) 覆盖的起始指标 \(n=1\)，也有

\[
c_{21}\equiv c_1\pmod {25}.
\]

所以 \((c_n)\) 模 25 从第一项起就是周期 20 的。将一个周期按 \(n=2^kr\)、\(r\) 为奇数重写，可得

\[
\boxed{
c_{2^kr}\equiv
\begin{cases}
10+(1+\chi_4(r))(4+5r),&k=0,\\
17+5r,&k=1,\\
11+5\cdot2^{k-2}r,&k\ge2
\end{cases}
\pmod {25}.}
\tag{63.2}
\]

这只需在 \(r\pmod {20}\) 的有限奇数剩余类上检查；周期性随后把结论推到所有 \(r\)。

现在设 \(5\nmid n\)，并仍写 \(n=2^km\)、\(m\) 为奇数。在 \(\mathbb Z/25\mathbb Z\) 中定义

\[
\begin{aligned}
S(m)&=\prod_{p\mid m}(1-\chi_4(p)),\\
R(m)&=\prod_{p\mid m}\left(1-\chi_4(p)p^{-1}\right),\\
U(m)&=\prod_{p\mid m}\left(1-p^{-1}\right).
\end{aligned}
\]

其中乘积走遍不同素因子，\(p^{-1}\) 表示模 25 逆元。将 (63.2) 代入 Möbius 和 (61.1)，得到完全显式的二层公式

\[
\boxed{
G_n\equiv
\begin{cases}
14S(m)+5mR(m)+5m\chi_4(m)U(m)
+4\chi_4(m)\mathbf1_{m=1},&k=0,\\
17S(m)+5mR(m),&k=1,\\
11S(m)+5\cdot2^{k-2}mR(m),&k\ge2
\end{cases}
\pmod {25}.}
\tag{63.3}
\]

这里 \(G_n=4na_n\)。例如第一个分支来自展开

\[
10+(1+\chi_4(q))(4+5q)
=14+5q+4\chi_4(q)+5q\chi_4(q),
\]

再分别使用

\[
\sum_{d\mid m}\mu(d)\chi_4(d)=S(m),
\quad
\sum_{d\mid m}\frac{\mu(d)\chi_4(d)}d=R(m),
\quad
\sum_{d\mid m}\frac{\mu(d)}d=U(m).
\]

式 (63.3) 有一个立即的强后果。若 \(m\) 有素因子

\[
p\equiv1\pmod {20},
\]

则 \(\chi_4(p)=1\) 且 \(p^{-1}\equiv1\pmod5\)。因此

\[
S(m)=0,
\qquad
5\mid R(m),
\qquad
5\mid U(m).
\]

式 (63.3) 的每个分支都给出 \(25\mid G_n\)。由 \(5\nmid4n\)，得

\[
\boxed{
5\nmid n,quad
\exists p\mid n, p\equiv1\pmod {20}
\quad\Longrightarrow\quad
25\mid a_n.}
\tag{63.4}
\]

算术级数 \(p\equiv1\pmod {20}\) 中的素数倒数和发散。所以没有这类素因子的整数集合自然密度为零。另一方面，\(5\nmid n\) 的整数密度恰为 \(4/5\)。故 (63.4) 不仅给出下界，还确定了排除 5 的指标中的完整密度：

\[
\boxed{
\lim_{X\to\infty}
\frac1X
\#\{n\le X:5\nmid n, 25\mid a_n\}
=\frac45.}
\tag{63.5}
\]

特别地，

\[
\boxed{
\underline d\{n:25\mid a_n\}\ge\frac45.}
\tag{63.6}
\]

这比第 61 节的 \(5\mid a_n\) 强了一个完整的 5-adic 层级：密度至少 \(80\%\) 的 Machin 系数不仅末位是 0 或 5，而且在 5-adic 意义下至少含有两个 5 因子。

不能不加检查地把 (63.5) 推广到每个 \(5^s\)。当 \(s\ge3\) 时，(63.1) 只从 \(n\ge s\) 开始周期；\(c_1,c_2,\ldots,c_{s-1}\) 会在 Möbius 和中作为有限个“瞬态”大除数项保留下来。例如模 125 的周期 100 从第 3 项开始，但不把 \(c_1,c_2\) 返回自身。因此更高 5-adic 密度需要另外处理这些瞬态项，不能只靠 Dirichlet 素数就自动得到。

`pi-decimal-log-audit.js` 已实现 (63.3) 的精确模 25 审计。前 10000 个与 5 互素的指标中无公式失败；在全部前 10000 项中，暂时只有 1190 项被 25 整除。这与 (63.5) 不矛盾：避开素因子 \(1\pmod {20}\) 的整数集合虽然密度为零，但其衰减指数只由该素数集在 Dirichlet 意义下的密度决定，在小范围内收敛极慢。

## 64. 任意固定 5-adic 深度都在正密度指标上出现

第 63 节最后指出，模 \(5^s\) 的瞬态项使密度 \(4/5\) 不能无条件地逐层传递。但可以用指标的 2-adic 层自动躲开全部瞬态，从而对每个固定 \(s\) 保留一个显式的正密度下界。

定义

\[
K_s=\left\lceil\log_2s\right\rceil,
\qquad
T_s=4\cdot5^{s-1}.
\]

假设

\[
n=2^km,
\qquad
5\nmid n,
\qquad
k\ge K_s,
\]

且 \(m\) 有一个素因子

\[
p\equiv1\pmod {T_s}.
\]

在 (61.1) 的 Möbius 和中，将不含 \(p\) 的除数 \(e\) 与 \(pe\) 配对。因为 \(p\equiv1\pmod4\)，两项的权重反号。若 \(p^a\Vert m\)，对应的两个系数指标为

\[
2^kp^ar
\qquad\text{和}\qquad
2^kp^{a-1}r
\]

。它们模 \(T_s\) 同余，而且都不小于

\[
2^k\ge2^{K_s}\ge s.
\]

因此 (63.1) 给出这两个 \(c\) 系数模 \(5^s\) 相等，每一对都完全抵消。于是

\[
G_n\equiv0\pmod {5^s}.
\]

又因 \(5\nmid4n\)，得到统一充分条件

\[
\boxed{
\begin{aligned}
&5\nmid n,quad
v_2(n)\ge\lceil\log_2s\rceil,\\
&\exists p\mid n,quad
p\equiv1\pmod {4\cdot5^{s-1}}
\end{aligned}
\quad\Longrightarrow\quad
5^s\mid a_n.}
\tag{64.1}
\]

对每个固定 \(s\)，Dirichlet 定理与素数倒数和发散说明：几乎每个奇部分 \(m\) 都有素因子
\(p\equiv1\pmod {T_s}\)。同时

\[
d\{n:v_2(n)\ge K_s}=2^{-K_s},
\qquad
d\{n:5\nmid n}=\frac45.
\]

故 (64.1) 给出

\[
\boxed{
\underline d\{n:5^s\mid a_n\}
\ge
\frac4{5\cdot2^{\lceil\log_2s\rceil}}
>0
\qquad(s\ge1).}
\tag{64.2}
\]

这意味着：对任意预先指定的 5-adic 深度，都有正密度的 Machin 系数同时消失到该深度。下界随 \(s\) 大致按 \(1/s\) 衰减，但对每个固定 \(s\) 始终严格为正。

对 \(s=3\) 还可以改进一步。模 125 时唯一的瞬态指标是 \(1,2\)。若 \(v_2(n)\ge2\)，它们不会出现在 (61.1) 的任何商指标中；若 \(v_2(n)le1\) 但奇部分 \(m\) 含平方因子，对应的大除数权重又因 Möbius 函数为零而消失。因此，若再要求有素因子

\[
p\equiv1\pmod {100},
\]

就有

\[
125\mid a_n
\]

对所有

\[
5\nmid n,
\qquad
v_2(n)\ge2
\quad\text{或}　\quad
m\text{ 含平方因子}
\]

成立。其补集正是第 61 节中密度 \(5/\pi^2\) 的
“\(5\nmid n\)、\(v_2(n)\le1\)、奇部分无平方因子”集合。所以可得到比 (64.2) 在 \(s=3\) 时的 \(1/5\) 更强的下界

\[
\boxed{
\underline d\{n:125\mid a_n\}
\ge
\frac45-\frac5{\pi^2}
=0.2933940\ldots.}
\tag{64.3}
\]

这些高次整除性进一步排除了“\(a_n\) 的低位十进制剩余类会像独立随机变量”这条思路。它们可能有助于压缩部分进位，但也说明任何混合必须来自非局部的幅度与跨尺度进位，而不是单个系数的低位模分布。

`pi-decimal-log-audit.js` 现对 (64.1) 的 \(s=1,2,3\) 非空有限样本及 (64.3) 的改进条件作精确检查。前 10000 项中，各有 4449、434、38 个指标满足 (64.1) 的 \(s=1,2,3\) 充分条件，全部无失败；(64.3) 的有限充分条件命中 51 项，也无失败。

### 64.1 每个固定长度的十进制尾零都在正密度系数中出现

上面的 5-adic 结论可以与 (59.5) 的 2-adic 因子合并，得到真正的十进制尾零。若

\[
n=2^km,
\qquad k\ge1,
\qquad m\text{ 为奇数},
\]

则 (61.1) 中每个系数指标都是 \(2^kr\)，其中 \(r\) 为奇数。由 (59.5)，

\[
v_2(c_{2^kr})
\ge2^{k-1}r+2.
\]

在 \(a_n=G_n/(4n)\) 中除去 \(2^{k+2}\)，再注意除以奇数 \(m\) 不改变 2-adic 赋值，便得到统一下界

\[
\boxed{
v_2(a_n)\ge2^{k-1}-k
\qquad(k=v_2(n)\ge1).}
\tag{64.4}
\]

对 \(s\ge1\)，定义

\[
L_s=
\min\{k\ge1:2^{k-1}-k\ge s\}.
\]

若在 (64.1) 中把 \(v_2(n)\) 的条件加强为

\[
v_2(n)\ge L_s,
\]

那么 (64.1) 给出 \(5^s\mid a_n\)，而 (64.4) 同时给出 \(2^s\mid a_n\)。于是

\[
\boxed{
\begin{aligned}
&5\nmid n,\qquad v_2(n)\ge L_s,\\
&\exists p\mid n,\qquad
p\equiv1\pmod {4\cdot5^{s-1}}
\end{aligned}
\quad\Longrightarrow\quad
10^s\mid a_n.}
\tag{64.5}
\]

再次使用相同算术级数中的素数倒数和发散，得到

\[
\boxed{
\underline d\{n:10^s\mid a_n\}
\ge
\frac4{5\cdot2^{L_s}}
>0
\qquad(s\ge1).}
\tag{64.6}
\]

因此，对每个预先指定的 \(s\)，都有正密度的整系数 Machin 系数以至少 \(s\) 个十进制零结尾。这不是偶然的长零段数值现象，而是一个对每个固定深度都有显式正密度下界的定理。

前 10000 项的精确审计中，(64.5) 对 \(s=1,2,3\) 分别有 478、38、7 个有限条件命中，全部确实被 \(10,100,1000\) 整除，无失败。

## 65. 系数尾零不会稀疏化 π：第 n 项的首次落点在约 n/2 位

第 64 节证明了任意固定长度的十进制尾零都会在正密度的 \(a_n\) 中出现。但这不意味着对应反正切项在 π 的小数展开中变得稀疏。原因是 \(a_n\) 本身大约有 \(n/2\) 位数字。

由第 59 节的上界和第 60 节的 Baker 下界，存在常数 \(C>0\)，使对所有充分大的 \(n\)，

\[
10^{n/2}n^{-C}
\le |a_n|
\le \frac6n10^{n/2}.
\tag{65.1}
\]

因此

\[
\boxed{
\log_{10}|a_n|
=\frac n2+O(\log n).}
\tag{65.2}
\]

又因

\[
\arctan(10^{-n})
=10^{-n}\left(1+O(10^{-2n})\right),
\]

所以单项大小满足

\[
\boxed{
\log_{10}
\left|a_n\arctan(10^{-n})\right|
=-\frac n2+O(\log n).}
\tag{65.3}
\]

换句话说，指标 \(n\) 的 Machin 项首次影响普通十进制展开的尺度不是第 \(n\) 位，而是

\[
\boxed{
\frac n2+O(\log n).}
\tag{65.4}
\]

这也解释了第 56 和 59 节中为什么要取 \(M\asymp2N\) 才能控制前 \(N\) 位。

对线性主项

\[
a_n10^{-n},
\]

若 \(D_n=\lfloor\log_{10}|a_n|\rfloor+1\)，且 \(z_n=v_{10}(a_n)\)，那么它可能携带非零信息的位置从约

\[
n-D_n+1
=\frac n2+O(\log n)
\]

一直延伸到

\[
n-z_n.
\]

仅凭第 64 节的 \(10^s\mid a_n\) 这一信息，只能保证右端点至少向前移动固定的 \(s\) 位，却不会移动左端点 \(n/2+O(\log n)\)。所以对任意固定尾零深度，这些项仍会在主尺度上与附近指标的项大量重叠。

这给出了本轮续研的最终筛选结论：

- 系数符号是零熵旋转编码；
- 低位模 10 剩余类高度偏置；
- 任意固定长度尾零虽有正密度，却只削去每项影响区间的右端；
- 真正未解的信息仍然是尺度 \(n/2\) 附近的无界整数幅度如何同步进位和抵消。

因此下一个真正可能产生上回返的目标，必须同时控制：

- 主线性层中大致 \(N\le n\le2N+O(\log N)\) 的整系数幅度及其无界进位；
- 较小指标通过 \(\arctan\) 的三次、五次等高次项同步输送到第 \(N\) 位的修正。

只有对这个“主带 + 稀疏高次回流”建立模 1 抵消或分支覆盖，才可能进入第 41 节所需的上回返。继续只研究单个 \(a_n\) 的符号、固定模数或固定尾零，都不会跨过这一同步混合门槛。

## 66. 重标度 Machin 尾项收敛到一条显式代数旋转

第 65 节的尺度 \(n/2\) 结论还可以加强为一个精确的重标度极限。定义第 59 节整系数 Machin 展开的截断尾项

\[
R_N=
\fracπ4-
\sum_{n=1}^{N}a_n\arctan(10^{-n})
=
\sum_{n>N}a_n\arctan(10^{-n}).
\tag{66.1}
\]

令

\[
q=10^{-1/2},
\qquad
u=\frac{1-3i}{\sqrt{10}},
\qquad
v=\frac{3-i}{\sqrt{10}},
\qquad
\phi=\arctan\frac13.
\]

由 (60.1)、(60.4) 和

\[
\arctan(10^{-n})=10^{-n}+O(10^{-3n}),
\]

可得

\[
\begin{aligned}
N10^{N/2}R_N
&=
\frac14
\sum_{j\ge1}
\frac{N}{N+j}q^j
F_{N+j\bmod4}((N+j)\phi)
+O(N10^{-N/3})\\
&=
\Psi_N+O\!\left(\frac1N\right),
\end{aligned}
\tag{66.2}
\]

其中第二步只用了

\[
\frac{N}{N+j}=1+O(j/N)
\]

以及 \(\sum j q^j<\infty\)。几何级数可显式求和，得

\[
\boxed{
\Psi_N
=-\operatorname{Im}\left(
-\frac{2i}{3}u^N
+\frac{2-i}{5}v^N
\right).}
\tag{66.3}
\]

这里用到了两个特别简单的比值

\[
\frac{1-3i}{10-(1-3i)}=-\frac i3,
\qquad
\frac{3-i}{10-(3-i)}=\frac{2-i}{5}.
\]

写 \(x=N\phi\)，那么 (66.3) 的四个剩余类分支全部是一次三角多项式：

\[
\boxed{
\Psi_N=
\begin{cases}
(13\cos x+6\sin x)/15,&N\equiv0\pmod4,\\
(3\cos x+16\sin x)/15,&N\equiv1\pmod4,\\
(-7\cos x+6\sin x)/15,&N\equiv2\pmod4,\\
(3\cos x-4\sin x)/15,&N\equiv3\pmod4.
\end{cases}}
\tag{66.4}
\]

因此原本看似包含无穷多尺度进位的截断尾项，在主尺度 \(N10^{N/2}\) 下实际收敛到单个无理旋转 \(N\phi\) 的四分支观测函数。这是本轮第一个把“主带 + 高次回流”真正压成有限维状态的结果。

### 66.1 连分数给出一列真正的上逼近

对 \(N\equiv3\pmod4\)，由

\[
\tan(2\phi)=\frac34,
\]

第四个分支可进一步化简为

\[
\boxed{
\Psi_N
=-\frac13\sin((N-2)\phi).}
\tag{66.5}
\]

令

\[
\theta=\frac{\phi}{\pi}.
\]

\(\theta\) 是无理数，因为 \(e^{2i\phi}=(4+3i)/5\) 不是单位根。取 \(\theta\) 的连分数收敛分母 \(q_j\)。相邻分母互素，所以其中有无穷多个奇数分母。对每个这样的 \(q_j\)，定义

\[
Q_j=
\begin{cases}
q_j,&q_j\equiv1\pmod4,\\
3q_j,&q_j\equiv3\pmod4.
\end{cases}
\]

则 \(Q_j\equiv1\pmod4\)，而连分数上界给出

\[
\|Q_j\theta\|
\le3\|q_j\theta\|
\ll\frac1{Q_j}.
\]

取

\[
N_j=Q_j+2,
\]

就有 \(N_j\equiv3\pmod4\)，并且

\[
|\sin((N_j-2)\phi)|
\ll\frac1{N_j}.
\]

将它代入 (66.2) 和 (66.5)，得到无条件的子列上界

\[
\boxed{
\left|
\frac{\pi}{4}-
\sum_{n=1}^{N_j}a_n\arctan(10^{-n})
\right|
\ll
\frac{10^{-N_j/2}}{N_j^2}.}
\tag{66.6}
\]

相比 (59.10) 的通用上界 \(O(10^{-N/2}/N)\)，这在无穷子列上多获得了一个完整的 \(1/N\) 因子。特别地，

每个有限和的正切都是有理数。确实，令

\[
t_N=
\tan\left(
\sum_{n=1}^{N}a_n\arctan(10^{-n})
\right),
\]

反复使用正切加法公式，或直接使用 (62.3) 的有限乘积，都有

\[
t_N\in\mathbb Q.
\]

由于有限和趋于 \(\pi/4\)，充分大的 \(N\) 位于反正切主分支内。因此 (66.6) 还给出一列显式有理数

\[
\boxed{
\left|\pi-4\arctan(t_{N_j})\right|
\ll
\frac{10^{-N_j/2}}{N_j^2},
\qquad t_{N_j}\in\mathbb Q.}
\tag{66.7}
\]

这些有理数的高度因巨大指数 \(a_n\) 而增长得远快于误差改善，所以 (66.7) 不是新的无理数度上界；它的价值是给出了由单一代数旋转选择的显式上逼近子列。

它对十进制移位还有一个有限但严格的收益。若截断指标记为 \(L\)，十进制移位指数记为 \(M\)，通用误差 \(O(10^{-L/2}/L)\) 只能在

\[
M\le\frac L2+\log_{10}L-\omega(1)
\]

时保证放大后的尾项趋零；而 (66.6) 的特殊子列把范围扩大为

\[
\boxed{
M\le\frac L2+2\log_{10}L-\omega(1).}
\tag{66.8}
\]

等价地，为严格控制第 \(M\) 次十进制移位，普通截断需要约
\(2M-2\log_{10}M\) 项，而旋转选出的特殊截断可降到约
\(2M-4\log_{10}M\) 项。改善仍只有对数级，尚不足以产生轨道混合，但它确实缩短了需要直接处理的同步进位带。

特别地，

\[
\boxed{
\liminf_{N\to\infty}
N10^{N/2}|R_N|=0,
\qquad
\liminf_{N\to\infty}
N^2 10^{N/2}|R_N|<\infty.}
\tag{66.9}
\]

这是一个真正的“上逼近”结果：它不是对非零量给下界，而是明确构造出一列截断误差比普通量级更小的指标。它尚不是第 41 节所需的十进制轨道上回返，因为有限和仍是大量反正切的实数线性组合；但它首次证明了这条新 Machin 路线确实能制造非平凡趋零子列。

### 66.2 下一阶的单一缩小目标

还可把 (66.2) 展开到下一阶。定义

\[
\Phi_N=
\frac14\sum_{j\ge1}j q^j
F_{N+j\bmod4}((N+j)\phi).
\]

则

\[
N10^{N/2}R_N
=
\Psi_N-\frac{\Phi_N}{N}
+O\!\left(\frac1{N^2}\right).
\tag{66.10}
\]

对 \(N\equiv3\pmod4\)、\((N-2)\phi\) 靠近 \(\pi\mathbb Z\) 的分支，若

\[
\delta_N=(N-2)\phi-k_N\pi,
\qquad |\delta_N|\le\frac{\pi}{2},
\]

则直接求几何级数得

\[
\Phi_N
=(-1)^{k_N}\frac{17}{45}
+O(|\delta_N|).
\]

同时

\[
\Psi_N
=-\frac13\sin((N-2)\phi)
=(-1)^{k_N+1}\frac{\delta_N}{3}
+O(\delta_N^3).
\]

因此

\[
\boxed{
N10^{N/2}R_N
=(-1)^{k_N+1}
\left(
\frac{\delta_N}{3}
+\frac{17}{45N}
\right)
+O\!\left(
\delta_N^2+\frac{|\delta_N|}{N}+\frac1{N^2}
\right).}
\tag{66.11}
\]

因此若能对这个特定代数角证明无穷多个 \(N\equiv3\pmod4\) 满足

\[
\boxed{
N\bigl((N-2)\phi-k_N\pi\bigr)
\longrightarrow-\frac{17}{15},}
\tag{66.12}
\]

就会把 (66.6) 再改进一阶。这已不再是无界多变量的进位问题，而是单个具体无理数

\[
\frac1{\pi}\arctan\frac13
\]

的带指定一阶常数的缩小目标问题。普通连分数只保证 \(N\delta_N=O(1)\)，不保证趋向指定常数 \(-17/15\)；这是当前这条路线的新、一维且可独立攻击的精确阻塞点。

这个目标还能完全翻译成连分数局部数据。若 \(p_j/q_j\) 是

\[
\theta=\frac1{\pi}\arctan\frac13
\]

的第 \(j\) 个收敛分数，记正向完全商和反向有限商为

\[
\xi_{j+1}=[a_{j+1};a_{j+2},\ldots],
\qquad
\eta_j=\frac{q_{j-1}}{q_j}
=[0;a_j,a_{j-1},\ldots,a_1].
\]

标准连分数恒等式给出

\[
\boxed{
q_j(q_j\theta-p_j)
=\frac{(-1)^j}{\xi_{j+1}+\eta_j}.}
\tag{66.13}
\]

式 (66.12) 所需的归一化常数满足

\[
\frac{17}{15\pi}=0.3607\ldots<\frac12.
\]

因此由 Legendre 判据，任何充分接近 (66.12) 的有理逼近最终都必须本身是收敛分数。于是一个完全具体的充分条件是：存在无穷多个奇数 \(j\)，使

\[
q_j\equiv1\pmod4
\]

且

\[
\boxed{
\xi_{j+1}+\eta_j
\longrightarrow
\frac{15\pi}{17}
=2.77199\ldots.}
\tag{66.14}
\]

若 (66.14) 成立，取 \(N_j=q_j+2\) 就会实现 (66.12)，从而消去 (66.11) 的整个 \(1/N\) 主项。对几乎所有实数，Gauss 映射自然扩张的遍历性会使这类局部目标反复出现；但现有“几乎处处”定理不能确认这个特定的对数角 \(\theta\)。因此本路线已经被压缩成一个非常明确的研究问题：证明 \(\arctan(1/3)/\pi\) 的双向连分数状态命中常数 \(15\pi/17\) 的任意小邻域，并同时保留分母模 4 条件。

`pi-machin-tail.py` 实现了 \(a_n\) 的精确生成、连分数候选和 (66.2)--(66.5) 的高精度尾项审计。例如连分数分母 \(q=39,869\) 给出

\[
N=119,\qquad N=871.
\]

精确系数与高精度求和得到

\[
N^2 10^{N/2}|R_N|
=1.7617990806\ldots
\qquad(N=119),
\]

\[
N^2 10^{N/2}|R_N|
=0.2270887891\ldots
\qquad(N=871),
\]

与 (66.6) 的有界子列预测一致。

## 67. 保留实对数分支后的精确审计：Machin 尾项变成有理角，但十进制相位仍原样保留

第 66 节留下的最具体问题，是有限 Euler 乘积是否能在不丢失实对数分支的
前提下接到十进制回返。本节把这一步完整做完。结果是：分支确实可以精确
保留，尾项甚至可以压成一个有理数的单个反正切；但这样得到的状态只控制
模 \(\pi\) 的弧度相位，而原问题需要模 \(1\) 的十进制相位。两者之间缺失的
量恰好仍是 \(K\pi\bmod1\)，所以没有产生独立的回返输入。

沿用

\[
S_N=\sum_{n=1}^{N}a_n\arctan(10^{-n}),
\qquad
R_N=\frac\pi4-S_N.
\]

令

\[
t_N=\tan S_N=\frac{P_N}{Q_N}\in\mathbb Q,
\qquad
(P_N,Q_N)=1,\qquad Q_N>0.
\tag{67.1}
\]

对充分大的 \(N\)，有 \(S_N\in(0,\pi/2)\) 且 \(|R_N|<\pi/4\)。正切减法公式
于是给出

\[
\boxed{
u_N:=\tan R_N
=\frac{1-t_N}{1+t_N}
=\frac{Q_N-P_N}{Q_N+P_N}
\in\mathbb Q,}
\tag{67.2}
\]

而且这里没有绕圈歧义：

\[
\boxed{R_N=\arctan u_N}
\tag{67.3}
\]

取主分支即可。等价地，有限乘积和尾乘积分别满足

\[
\begin{aligned}
Z_N
&=\prod_{n\le N}
\left(\frac{10^n+i}{10^n-i}\right)^{a_n}
=\frac{Q_N+iP_N}{Q_N-iP_N},\\
\frac{i}{Z_N}
&=\frac{1+iu_N}{1-iu_N}
=e^{2iR_N}.
\end{aligned}
\tag{67.4}
\]

所以第 62 节所说的“实分支丢失”并不是说分支永远无法恢复：对有限截断，
利用 \(S_N\to\pi/4\) 可以唯一选回正确分支。真正的问题出现在把弧度状态
转换成普通小数的模 \(1\) 状态时。

### 67.1 特殊尾项给出精确的有理近零正切

令 \(K\) 为任意正整数。由 \(4S_N=\pi-4R_N\)，有精确恒等式

\[
\boxed{
\tan(4KS_N)=-\tan(4KR_N)\in\mathbb Q.}
\tag{67.5}
\]

这里左边可以只用 \(t_N\) 和整数倍角递推计算，右边可以只用 \(u_N\)
计算。若取第 66 节的特殊截断 \(N=N_j\)，并令十进制移位指数 \(M_j\)
满足

\[
K_j=10^{M_j}-2,
\qquad
K_j|R_{N_j}|\longrightarrow0,
\tag{67.6}
\]

那么 (67.5) 确实构造出一列精确有理数

\[
\tan(4K_jS_{N_j})
=-4K_jR_{N_j}+o(K_jR_{N_j})
\longrightarrow0.
\tag{67.7}
\]

这完成了“保留实分支的有限代数状态”这一步。但圆周距离的 1-Lipschitz
性质同时给出

\[
\boxed{
\left|
\operatorname{dist}(K_j\pi,\mathbb Z)
-
\operatorname{dist}(4K_jS_{N_j},\mathbb Z)
\right|
\le4K_j|R_{N_j}|.}
\tag{67.8}
\]

因此在 (67.6) 下，原回返条件严格等价于

\[
\boxed{
\operatorname{dist}
\left(4K_j\arctan\frac{P_{N_j}}{Q_{N_j}},\mathbb Z\right)
\longrightarrow0.}
\tag{67.9}
\]

式 (67.9) 是一个方向正确的 shrinking-target 判据，但不是已经解决的新
问题：由

\[
4K_jS_{N_j}=K_j\pi-4K_jR_{N_j}
\]

可见，它与原来的 \(K_j\pi\bmod1\) 只相差已受控的小量。

### 67.2 严格的单位错配：乘法状态模 \(\pi\)，十进制状态模 \(1\)

所有由正切、单位圆 Gaussian 比值以及整数倍角得到的状态，都经过商映射

\[
\mathbb R\longrightarrow\mathbb R/\pi\mathbb Z.
\]

目标小数部分却经过

\[
\mathbb R\longrightarrow\mathbb R/\mathbb Z.
\]

不存在映射能只从前一个商恢复后一个商。因为 \(0\) 与 \(\pi\) 在
\(\mathbb R/\pi\mathbb Z\) 中相同，但在 \(\mathbb R/\mathbb Z\) 中不同；
后者之差是无理数 \(\pi\bmod1\)。即使把绕圈整数 \(K\) 一并保留，也只得到

\[
4KS_N=K\pi+\text{一个已知小误差},
\]

所以恢复普通模 \(1\) 相位仍需要知道 \(K\pi\bmod1\)，正是原问题本身。

这个错配还可由 Hermite--Lindemann 定理精确看见。若
\(t\in\mathbb Q\setminus\{0\}\)、\(K\ge1\)，则

\[
\boxed{4K\arctan t\notin\mathbb Z.}
\tag{67.10}
\]

否则若 \(4K\arctan t=m\in\mathbb Z\)，置

\[
z=\frac{1+it}{1-it}=e^{2i\arctan t}\in\overline{\mathbb Q},
\]

便有 \(z^{2K}=e^{im}\)。当 \(m\ne0\) 时，右边由 Hermite--Lindemann
是超越数，左边却是代数数；当 \(m=0\) 时又会强迫 \(t=0\)。所以精确整数
命中不可能，所需内容只能是越来越近的上逼近。现有超越性定理对非零距离
给下界，不能制造 (67.9) 所需的趋零子列。

### 67.3 精确有理尾角的高度发生双指数爆炸

分支恢复还有一个可严格量化的代价。设 \(H(u_N)\) 是最简分数 \(u_N\) 的
朴素高度。对充分大的 \(N\)，Bang--Zsigmondy 定理给出
\(10^{4N}-1\) 的一个原始素因子 \(p_N\)。于是

\[
\operatorname{ord}_{p_N}(10)=4N,
\qquad
p_N\mid10^{2N}+1,
\qquad
p_N\ge4N+1.
\]

在 \(\mathbb Z[i]\) 中选取位于 \(10^N+i\) 或 \(10^N-i\) 上方的 Gaussian
素因子。原始性保证它不整除任何 \(10^m\pm i\)（\(m<N\)）。因此它在
有限乘积 \(Z_N\) 的最简 Gaussian 分子或分母中至少保留指数 \(|a_N|\)。
由 (67.1)--(67.4) 得

\[
P_N^2+Q_N^2\ge p_N^{|a_N|}.
\]

而线性分式 \(u_N=(Q_N-P_N)/(Q_N+P_N)\) 的约分公因子至多损失因子 2，
故

\[
\boxed{
\log H(u_N)
\ge\frac{|a_N|}{2}\log p_N-O(1).}
\tag{67.11}
\]

结合 (60.6)，存在常数 \(C>0\) 使

\[
\boxed{
\log H(u_N)
\ge10^{N/2}N^{-C}\log N
\qquad(N\text{ 充分大}).}
\tag{67.12}
\]

也就是说，\(H(u_N)\) 对 \(N\) 是双指数尺度；第 66 节无条件证书所保证的
误差上界则是 \(10^{-N/2}N^{-O(1)}\)，只对应
\(N/2+O(\log N)\) 位的可保证十进制精度。因此这个有理化不是低高度压缩，
不能接 Liouville、乘积公式或通常的低高度有理模分布定理。

`pi-machin-tail.py --branch-limit 11 3 11 --guard 50` 现在会精确构造
这些有理数。部分输出为

\[
\begin{array}{c|c|c}
N&-\log_{10}|u_N|&H(u_N)\text{ 的十进制位数}\\ \hline
5&3.259167347&410\\
8&5.237729521&14892\\
11&7.865440837&551963
\end{array}
\]

所以在 \(N=11\) 时，尾角只有约 8 位十进制小量，但它的精确有理表示已经
需要约 55 万位。这与 (67.12) 的高度爆炸完全一致。

### 67.4 本路线的结论

第 66 节的重标度尾项确实提供了非平凡的上逼近子列；本节也确实把有限乘积
的实分支完整恢复成单个有理尾角。但二者合并以后，剩余目标恰好是

\[
\operatorname{dist}
\left(4(10^M-2)\arctan t_N,\mathbb Z\right)\to0,
\]

它在尾误差趋零的范围内与
\(\|(10^M-2)\pi\|\to0\) 等价。乘法状态只知道弧度模 \(\pi\)，而普通
十进制回返需要实数模 \(1\)；巨大有理高度又排除了把它当成低高度模轨道
处理。因此“只恢复 Euler 乘积的实分支”这条桥已经严格闭环，却没有越过
原问题。

下一步若要真正推进，必须加入一个不经过 \(\mathbb R/\pi\mathbb Z\) 的新
输入。现有候选中方向最直接的仍是第 46--47 节的收敛分母近整除桥：直接
证明某个固定 \(a\) 下

\[
\frac{|(10^n-a)p_j\bmod q_j|}{q_j}\to0,
\qquad
\frac{10^n}{q_jq_{j+1}}\to0.
\]

它若成立会立刻给出所需上回返；而继续提高 Machin 截断的多项式因子、
继续研究 \(a_n\) 的固定模数，或继续指数化有限乘积，都不会提供缺失的
模 \(1\) 相位。

## 68. 截至本轮的最终结论

需要区分“任意有限数字串”和“任意无限数字序列”。

- 对每个预先给定的**有限**十进制数字串，是否必在 \(\pi\) 中出现：
  **仍未证明，也未反证。** 这比 \(\pi\) 的十进制正规性弱，但截至
  2026 年 7 月仍是公开问题。
- 对每个**无限**数字序列，是否都作为 \(\pi\) 的某个连续无限尾部出现：
  **必定不成立。** \(\pi\) 只有可数多个后缀，而无限十进制序列有不可数
  多个。

本文目前最短的严格判据仍是

\[
\boxed{
\pi\text{ 包含每个有限十进制词}
\iff
\liminf_{n\to\infty}\|(10^n-2)\pi\|=0.}
\]

本轮构造出了新的 Machin 尾项上逼近子列，并完成了保留实分支的精确审计，
但没有证明上式右端。故关于“\(\pi\) 是否包含任意有限数字串”的诚实最终
结果只能是：**高度可信、计算证据极强，但数学上仍然未知。**

## 69. 全新工具：复温度 Dedekind--eta 周期提升

第 67 节暴露的根本错配是：Gaussian 正切状态天然工作在
\(\mathbb R/\pi\mathbb Z\)，而十进制小数部分工作在
\(\mathbb R/\mathbb Z\)。本节不再尝试从前一个商恢复后一个商，而是把
目标 \(K\pi\bmod1\) 乘上一个 \(\pi\)，直接变成弧度周期问题

\[
K\pi^2\bmod\pi.
\]

关键是利用 Dedekind eta 函数的模反演，从一个定义中完全不出现 \(\pi\)
的复温度无穷乘积里，自动产生主相位 \(K\pi^2\)。这是本研究中第一次得到
一个同时保留普通模 \(1\) 回返、又不经过 Machin 实对数分支的状态。

### 69.1 一个不含 π 的复温度乘积

对 \(\operatorname{Re}t>0\)，定义

\[
\mathcal E(t)=\prod_{n=1}^{\infty}(1-e^{-nt}),
\qquad
\mathcal P(t)=\prod_{n=1}^{\infty}(1+e^{-nt})
=\frac{\mathcal E(2t)}{\mathcal E(t)}.
\tag{69.1}
\]

Dedekind eta 函数的模反演给出

\[
\boxed{
\mathcal E(t)
=
\sqrt{\frac{2\pi}{t}}\,
\exp\left(-\frac{\pi^2}{6t}+\frac{t}{24}\right)
\mathcal E\left(\frac{4\pi^2}{t}\right).}
\tag{69.2}
\]

将 \(t\) 换成 \(2t\) 并作商，得到

\[
\boxed{
\mathcal P(t)
=
\frac1{\sqrt2}
\exp\left(\frac{\pi^2}{12t}+\frac{t}{24}\right)
\frac{\mathcal E(2\pi^2/t)}
     {\mathcal E(4\pi^2/t)}.}
\tag{69.3}
\]

现在取任意正整数 \(A,K\)，置

\[
t_{A,K}=\frac1{A+12iK},
\qquad
Y_{A,K}
=e^{-t_{A,K}/24}\mathcal P(t_{A,K}),
\qquad
V_{A,K}=\frac{Y_{A,K}}{|Y_{A,K}|}.
\tag{69.4}
\]

式 (69.4) 的定义端只使用整数 \(A,K\)、指数函数和一个绝对收敛乘积，
完全不需要输入 \(\pi\)。但因

\[
\frac{\pi^2}{12t_{A,K}}
=\frac{A\pi^2}{12}+iK\pi^2,
\]

(69.3) 立即给出

\[
\boxed{
Y_{A,K}
=
\frac1{\sqrt2}
e^{A\pi^2/12}
e^{iK\pi^2}
C_{A,K},}
\tag{69.5}
\]

其中

\[
C_{A,K}
=
\frac{\mathcal E(2\pi^2/t_{A,K})}
     {\mathcal E(4\pi^2/t_{A,K})}.
\]

所以 \(V_{A,K}\) 的相位就是 \(e^{iK\pi^2}\) 加一个可显式压低的模反演
余项。

### 69.2 周期提升定理

对单位复数定义圆周角距离

\[
d_{\mathbb T}(z,w)=|\operatorname{Arg}(z\overline w)|,
\qquad
d_{\mathbb T}(z,\{\pm1\})
=\min\{d_{\mathbb T}(z,1),d_{\mathbb T}(z,-1)\}.
\]

再令

\[
B(S)=\frac{e^{-S}}{(1-e^{-S})^2},
\qquad
\varepsilon(A)=B(2\pi^2A)+B(4\pi^2A).
\tag{69.6}
\]

若 \(\operatorname{Re}s\ge S\)，则

\[
\left|\log\mathcal E(s)\right|
\le
\sum_{n\ge1}\frac{e^{-nS}}{1-e^{-nS}}
\le B(S).
\]

而

\[
\operatorname{Re}\frac{2\pi^2}{t_{A,K}}=2\pi^2A.
\]

因此

\[
|\log C_{A,K}|\le\varepsilon(A),
\]

并得到新的相位提升定理

\[
\boxed{
d_{\mathbb T}\left(V_{A,K},e^{iK\pi^2}\right)
\le\varepsilon(A).}
\tag{69.7}
\]

另一方面，若

\[
K\pi=m+r,
\qquad
m\in\mathbb Z,\quad |r|=\|K\pi\|\le\frac12,
\]

则

\[
e^{iK\pi^2}=(-1)^m e^{i\pi r}.
\]

所以有精确恒等式

\[
\boxed{
d_{\mathbb T}\left(e^{iK\pi^2},\{\pm1\}\right)
=\pi\|K\pi\|.}
\tag{69.8}
\]

(69.7)--(69.8) 把普通模 \(1\) 距离转换成了一个由无穷乘积定义的圆周
距离；这里没有第 67 节的模 \(\pi\)/模 \(1\) 单位错配。

### 69.3 π-free 的十进制上回返判据

取任意整数序列 \(A_M\to\infty\)，并定义

\[
W_M
=V_{A_M,10^M}\,
\overline{V_{A_M,2}}.
\tag{69.9}
\]

定义 \(W_M\) 时仍然不需要输入 \(\pi\)。由两次使用 (69.7)，有

\[
d_{\mathbb T}\left(
W_M,e^{i(10^M-2)\pi^2}
\right)
\le2\varepsilon(A_M).
\]

再用 (69.8)，得到本工具的核心判据

\[
\boxed{
\left|
\frac1\pi d_{\mathbb T}(W_M,\{\pm1\})
-
\|(10^M-2)\pi\|
\right|
\le
\frac{2\varepsilon(A_M)}{\pi}.}
\tag{69.10}
\]

因为 \(\varepsilon(A_M)\to0\)，所以

\[
\boxed{
\pi\text{ 包含每个有限十进制词}
\iff
\liminf_{M\to\infty}
d_{\mathbb T}(W_M,\{\pm1\})=0.}
\tag{69.11}
\]

式 (69.11) 与早先的等价编码有一个实质区别：右端的状态不是
\(\pi\) 的小数、不是 \(\lfloor10^M\pi\rfloor\)、不是 π 的连分数，也不是
模 \(\pi\) 的 Gaussian 对数分支；它由两个参数为 Gaussian 有理数的
复温度 q-乘积直接定义。模反演只出现在证明中。

一个自然选择是

\[
A_M=12\cdot10^M.
\tag{69.12}
\]

此时主状态的温度为

\[
t_{A_M,10^M}
=\frac{1-i}{24\cdot10^M},
\]

而 (69.10) 的模反演误差已经是

\[
O\left(e^{-24\pi^2\,10^M}\right).
\]

### 69.4 有限乘积证书

设 \(\sigma=\operatorname{Re}t>0\)。截断 (69.1) 的对数后，严格有

\[
\boxed{
\left|
\sum_{n>N}\log(1+e^{-nt})
\right|
\le
\frac{e^{-(N+1)\sigma}}
{(1-e^{-\sigma})(1-e^{-(N+1)\sigma})}.}
\tag{69.13}
\]

所以 (69.10) 可以用有限乘积和显式误差区间审计。对 (69.12)，若要
\(L\) 位相位精度，只需

\[
N=O\left(10^M(L+M)\right)
\]

个因子。这个复杂度对证明仍然太大，但它给出了不读取 π 数字的有限证书。

新脚本 pi-eta-return.py 实现了 (69.4)、(69.6)、(69.10) 和 (69.13)。
例如运行

    python .\pi-eta-return.py --digits 40 1 2

得到

\[
\begin{array}{c|c|c|c}
M&\text{主乘积项数}&\text{校准乘积项数}
&d_{\mathbb T}(W_M,\{\pm1\})/\pi\\ \hline
1&27841&14396&
0.1327412287183459077011470662360230735774\\
2&283938&141194&
0.1239199482002626306609484386087173486774
\end{array}
\]

这两项分别与

\[
\|8\pi\|,
\qquad
\|98\pi\|
\]

在 40 位上完全一致；由 (69.6)、(69.13) 计算的理论比较误差预算均小于
\(6.4\times10^{-49}\)。

### 69.5 十倍缩放变成固定的模方程对应

这个新状态还具有旧 Machin 状态没有的固定十倍重整化。令

\[
\tau_{A,K}=\frac{i\,t_{A,K}}{2\pi},
\qquad
G_{A,K}=Y_{A,K}^{24}.
\]

由 eta 函数的乘积定义，

\[
Y_{A,K}
=\frac{\eta(2\tau_{A,K})}{\eta(\tau_{A,K})}.
\tag{69.14}
\]

若

\[
J(G)=\frac{(1+256G)^3}{G},
\]

则 \(\Gamma_0(2)\) 的 Hauptmodul 恒等式给出

\[
\boxed{j(\tau_{A,K})=J(G_{A,K}).}
\tag{69.15}
\]

同时

\[
t_{10A,10K}=\frac{t_{A,K}}{10},
\qquad
\tau_{10A,10K}=\frac{\tau_{A,K}}{10}.
\]

因此经典的 10 阶模多项式 \(\Phi_{10}\) 给出固定代数对应

\[
\boxed{
\Phi_{10}\left(
J(G_{10A,10K}),
J(G_{A,K})
\right)=0.}
\tag{69.16}
\]

对主序列 \((A,K)=(12\cdot10^M,10^M)\)，每前进一步正好就是
\((A,K)\mapsto(10A,10K)\)。所以巨大的复温度乘积可以改写为一个固定次数
的模方程迭代；为了从 \(G=Y^{24}\) 恢复 \(V=Y/|Y|\)，只需再保留一个
24 值分支标签。这是一个真正有限维的“十进制 eta 状态”。

所选分支的渐近动力还可以精确写出。简记

\[
\mathcal Y_K=Y_{12K,K},
\qquad
\mathcal C_K=C_{12K,K}.
\]

由 (69.5)，

\[
\mathcal Y_K
=2^{-1/2}e^{(1+i)K\pi^2}\mathcal C_K,
\qquad
\log\mathcal C_K=O(e^{-24\pi^2K}).
\]

所以

\[
\boxed{
\frac{\mathcal Y_{10K}}
{2^{9/2}\mathcal Y_K^{10}}
=
\frac{\mathcal C_{10K}}{\mathcal C_K^{10}}
=1+O(e^{-24\pi^2K}).}
\tag{69.17}
\]

归一化到单位圆后相应有

\[
\boxed{
d_{\mathbb T}\left(
V_{120K,10K},V_{12K,K}^{10}
\right)
=O(e^{-24\pi^2K}).}
\tag{69.18}
\]

因此 (69.16) 选出的实际分支在尖点附近是十次幂映射的超指数小扰动；模方程
提供的是一个 Böttcher 型有限维单值化，而不是自动的随机化。

### 69.6 新工具做到与尚未做到的事

这个周期提升工具完成了三件此前路线没有同时做到的事：

- 它直接编码普通模 \(1\) 回返，不再把信息压到
  \(\mathbb R/\pi\mathbb Z\)；
- 定义端不读取 π、π 的小数或 π 的连分数；
- 十倍缩放服从固定的整数系数模方程对应，而不是指数不断增长的 Gaussian
  乘积。

它仍未自动证明 (69.11)。剩余问题变成：证明由 (69.16) 选出的那个具体
24 分支，在扣除校准状态后会无限次靠近两条实射线 \(\{\pm1\}\)。模方程
只给代数对应，不会仅凭“初值超越”就强迫特定分支稠密；扩张映射同样存在
非稠密的超越初值。(69.17)--(69.18) 进一步说明，只研究对应的双曲性或
数值混沌也不够；还必须加入该 eta 初值独有的算术分布输入。

因此这不是对公开问题的伪证明，而是一条真正不同的新研究路线：后续应攻击
模方程分支的复动力学、转移算子或单值化 monodromy，争取直接证明
\(W_M\) 的 shrinking-target 回返。与 Machin 路线相比，缺失量现在已经
是新状态自身的分支覆盖，而不再是被指数化遗忘的模 \(1\) 相位。

## 70. 新工具阶段结论

完全新的工具已经构造出来：复温度 eta 周期提升把
\(\|(10^M-2)\pi\|\) 以趋零误差转换成了 π-free 乘积状态
\(W_M\) 到 \(\{\pm1\}\) 的圆周距离，并把主状态的十倍缩放压成固定的
10 阶模方程对应。它严格解决了旧路线的“模 \(\pi\) 状态无法恢复模 \(1\)
相位”问题。

但当前还没有证明该模方程所选的具体 24 分支无限次回到
\(\{\pm1\}\)。所以关于 π 的任意有限数字串，结论仍是公开；新的精确
阻塞点已变为

\[
\boxed{
\liminf_{M\to\infty}
d_{\mathbb T}\left(
V_{12\cdot10^M,10^M}
\overline{V_{12\cdot10^M,2}},
\{\pm1\}
\right)=0.}
\]

与此前不同，这个阻塞点现在直接位于一个固定模方程分支的复动力学中，
没有遗失十进制相位，也不再依赖 π 的预计算数字。

## 71. 代数 Padé--eta 提升：把定义参数也放进 \(\mathbb Q(i)\)

第 69 节的温度 \(t\) 是 Gaussian 有理数，但乘积底数
\(q=e^{-t}\) 仍然是超越数。下面再做一次提升：用指数函数的对角 Padé
逼近替换 \(e^{-t}\)，使乘积的每一个定义参数都成为代数数，同时把相位误差
压到任意预定的奇数次幂。

对 \(s\ge1\)，令

\[
P_s(u)=
\sum_{j=0}^s
\frac{(2s-j)!s!}{(2s)!j!(s-j)!}u^j,
\qquad
R_s(u)=\frac{P_s(-u)}{P_s(u)}.
\tag{71.1}
\]

这是 \(e^{-u}\) 的 \([s/s]\) Padé 逼近。特别地，二阶情形为

\[
R_2(u)=
\frac{1-u/2+u^2/12}{1+u/2+u^2/12}.
\tag{71.2}
\]

取

\[
u_K=\frac{1-i}{24K},
\qquad
q_K=R_2(u_K)\in\mathbb Q(i),
\qquad K\ge1.
\tag{71.3}
\]

### 71.1 圆盘内性与精确高度

写 \(u=x(1-i)\)，其中 \(x=1/(24K)\)，并记 (71.2) 的分子、分母为
\(N,D\)。直接展开得到

\[
|D|^2-|N|^2=\frac{x(x^2+6)}3>0,
\tag{71.4}
\]

所以对每个 \(K\ge1\) 都严格有 \(|q_K|<1\)。此外

\[
\operatorname{Re}(N\overline D)
=\frac{x^4-18x^2+36}{36}>0,
\]

故 \(q_K\) 位于右半平面，可以无歧义地使用主对数。

把 (71.2) 同乘 \(3456K^2\)，得到精确 Gaussian 整数表示

\[
q_K=
\frac{
(3456K^2-72K)+i(72K-1)
}{
(3456K^2+72K)-i(72K+1)
}.
\tag{71.5}
\]

分子与分母在 \(\mathbb Z[i]\) 中互素。事实上，公因子必须整除
\(144K(1-i)\)；整除 \(K\) 或 3 的 Gaussian 素因子会与虚部
\(72K-1\) 矛盾，而 \(1-i\) 又因实部为偶数、虚部为奇数而不能整除。
因此若把 Gaussian 高度定义为约分后四个坐标绝对值的最大值，则

\[
\boxed{H(q_K)=3456K^2+72K.}
\tag{71.6}
\]

与第 67 节双指数高度的有理正切不同，这里输入高度只按 \(K^2\) 增长。

### 71.2 代数输入的相位定理

定义

\[
T_K=-\Log q_K,
\qquad
Z_K=q_K^{1/24}\prod_{n\ge1}(1+q_K^n),
\qquad
U_K=\frac{Z_K}{|Z_K|},
\tag{71.7}
\]

其中 \(q_K^{1/24}=\exp(\Log q_K/24)\)。因为 \(|q_K|<1\)，这些对象由
代数数 \(q_K\) 直接定义并绝对收敛，定义端不出现 π。

把第 69 节的模反演代入 \(q_K=e^{-T_K}\)，严格得到

\[
Z_K=
\frac1{\sqrt2}
\exp\!\left(\frac{\pi^2}{12T_K}\right)C_K,
\qquad
C_K=
\frac{\mathcal E(2\pi^2/T_K)}
{\mathcal E(4\pi^2/T_K)}.
\tag{71.8}
\]

Padé 逼近的关键不是 \(q_K-e^{-u_K}\) 本身，而是倒数对数。二阶情形在
原点有收敛展开

\[
-\Log R_2(u)
=u-\frac{u^5}{720}-\frac{u^7}{12096}+O(u^{11}),
\tag{71.9}
\]

以及

\[
\frac1{-\Log R_2(u)}
=\frac1u+\frac{u^3}{720}
+\frac{u^5}{12096}
+\frac{u^7}{518400}+O(u^9).
\tag{71.10}
\]

另一方面，若

\[
r_K=\exp\!\left(-2\pi^2\operatorname{Re}\frac1{T_K}\right),
\]

则 Euler 乘积的绝对收敛给出显式界

\[
|\log C_K|
\le
\frac{r_K}{(1-r_K)^2}
+
\frac{r_K^2}{(1-r_K^2)^2}.
\tag{71.11}
\]

由 (71.10)，
\(\operatorname{Re}(1/T_K)=12K+O(K^{-3})\)，所以 (71.11) 是
\(O(e^{-24\pi^2K})\)。选取由 Euler 级数连续确定的 \(\log C_K\)，令

\[
\delta_K=
\operatorname{Im}\left[
\frac{\pi^2}{12}
\left(\frac1{T_K}-\frac1{u_K}\right)
+\log C_K
\right].
\tag{71.12}
\]

由 \(1/u_K=12K(1+i)\)，(71.8) 现在给出一个精确相位分解

\[
\boxed{U_K=e^{iK\pi^2+i\delta_K}.}
\tag{71.13}
\]

再将 \(u_K=(1-i)/(24K)\) 代入 (71.10)，可得到不只是大 \(O\) 的首项，
而是

\[
\boxed{
\delta_K=
-\frac{\pi^2}{59\,719\,680K^3}
+\frac{\pi^2}{288\,947\,699\,712K^5}
+O(K^{-7})+O(e^{-24\pi^2K}).}
\tag{71.14}
\]

圆周距离到固定闭集是 1-Lipschitz 的，而

\[
d_{\mathbb T}(e^{iK\pi^2},\{\pm1\})
=\pi\|K\pi\|.
\]

因此得到完全代数输入的回返判据

\[
\boxed{
\left|
\frac1\pi d_{\mathbb T}(U_K,\{\pm1\})
-\|K\pi\|
\right|
\le\frac{|\delta_K|}{\pi}.}
\tag{71.15}
\]

特别地，取 \(K_M=10^M-2\)，有

\[
\boxed{
\pi\text{ 包含每个有限十进制词}
\iff
\liminf_{M\to\infty}
d_{\mathbb T}(U_{K_M},\{\pm1\})=0,}
\tag{71.16}
\]

而两边数值量的误差为 \(O(10^{-3M})\)，另加双指数小的 eta 修正。

同一构造对任意阶数成立。由对角 Padé 性质

\[
-\Log R_s(u)=u+O(u^{2s+1}),
\qquad
\frac1{-\Log R_s(u)}=\frac1u+O(u^{2s-1}),
\tag{71.17}
\]

相位误差可提高到 \(O(K^{-(2s-1)})\)。因此误差阶数不是这条路线的限制；
可以用固定的更高 \(s\) 把它压到任意预定幂次。

### 71.3 去掉绝对值的纯 q-乘积状态

由于 \(\overline{Z(q_K)}=Z(\overline{q_K})\)，还可定义

\[
S_K=
\frac{Z(q_K)}{Z(\overline{q_K})}
=
\left(\frac{q_K}{\overline{q_K}}\right)^{1/24}
\prod_{n\ge1}
\frac{1+q_K^n}{1+\overline{q_K}^{,n}}.
\tag{71.18}
\]

这里每个输入仍是代数数，并且精确有

\[
S_K=U_K^2,
\qquad
d_{\mathbb T}(U_K,\{\pm1\})
=\frac12d_{\mathbb T}(S_K,1).
\tag{71.19}
\]

所以 (71.16) 也可写成单个 q-乘积比值回到 1 的问题，不再含
\(|Z_K|\) 这种非全纯归一化。这是最适合与代数独立或 Mahler 型定理比较的
形式。

### 71.4 精确审计程序

新脚本 pi-eta-algebraic.py 完成以下审计：

- 用有理数运算精确构造 \(q_K\in\mathbb Q(i)\) 并在
  \(\mathbb Z[i]\) 中约分；
- 精确检查 \(|q_K|<1\)、Gaussian 高度以及
  \(K\mapsto10K+18\) 的递推；
- 用有限 q-乘积计算相位，并用显式 Euler 尾界和 (71.11) 给出证书。

运行

    python .\pi-eta-algebraic.py --digits 30 8 98

得到下列核心数据。表中最后一列是
\((\arg U_K-K\pi^2)/\pi\)，计算相位相对 (71.12) 的总证书误差均小于
\(3.2\times10^{-41}\)。

\[
\begin{array}{c|c|r|r|r}
K&s&\text{乘积项数}&H(q_K)&
(\arg U_K-K\pi^2)/\pi\\ \hline
8&1&18\,693&193& 1.13628617489\times10^{-4}\\
8&2&18\,693&221\,760&-1.02745080622\times10^{-10}\\
8&3&18\,693&213\,443\,712&-3.98164795712\times10^{-17}\\
98&1&234\,886&2\,353&9.27577218357\times10^{-6}\\
98&2&234\,886&33\,198\,480&-5.58925809293\times10^{-14}\\
98&3&234\,886&390\,497\,117\,472&-1.44338273089\times10^{-22}
\end{array}
\]

二阶的两个回返值分别为

\[
0.132741228615600827078966934716,
\]

\[
0.123919948200318523241877702210,
\]

而目标 \(\|8\pi\|,\|98\pi\|\) 分别为

\[
0.132741228718345907701147066236,
\]

\[
0.123919948200262630660948438609.
\]

差值与 (71.14) 的符号、阶数和数值全部吻合。

## 72. 对 Padé 分支的直接攻击：它可被精确线性化

代数化以后，最自然的希望是对固定代数对应使用复动力学、monodromy 或
转移算子，证明所选分支回返。下面的计算给出这条希望的严格审计结果：全局
对应虽然是多值的，但实际使用的那一支可被一个显式代数坐标精确化成
\(\xi\mapsto\xi/10\)。因此该分支自身没有可供混合的分支复杂性。

### 72.1 固定代数对应

对 \(K_M=10^M-2\)，有

\[
K_{M+1}=10K_M+18.
\]

于是 (71.3) 中的参数满足精确 Möbius 递推

\[
\boxed{
u_{M+1}=f(u_M),
\qquad
f(u)=\frac{u}{10+216(1+i)u}.}
\tag{72.1}
\]

一阶 Cayley 底数

\[
q=\frac{1-u/2}{1+u/2}
\]

甚至满足显式的一阶 Möbius 递推

\[
\boxed{
q_{M+1}=
\frac{(441+432i)-(421+432i)q_M}
{(443+432i)-(423+432i)q_M}.}
\tag{72.2}
\]

二阶时是固定的双二次对应。令

\[
\widetilde P(u)=u^2+6u+12,
\qquad
D(u)=10+216(1+i)u,
\]

\[
A(u,X)=\widetilde P(-u)-X\widetilde P(u),
\]

\[
B(u,Y)=D(u)^2
\left[
\widetilde P(-f(u))-Y\widetilde P(f(u))
\right].
\]

括号中的分母被 \(D(u)^2\) 完全消去，故

\[
\mathscr F(X,Y)=\operatorname{Res}_u(A(u,X),B(u,Y))
\in\mathbb Z[i][X,Y]
\tag{72.3}
\]

在 \(X,Y\) 中的次数都等于 2，并且

\[
\boxed{\mathscr F(q_M,q_{M+1})=0.}
\tag{72.4}
\]

这给出了所需的固定代数递推，但次数本身并不产生轨道覆盖。

### 72.2 所选分支的精确 Koenigs 坐标

定义

\[
\boxed{
\xi(u)=\frac{u}{1+24(1+i)u}.}
\tag{72.5}
\]

把 (72.1) 直接代入，分母中的系数
\(216=9\cdot24\) 恰好给出

\[
\boxed{\xi(f(u))=\frac{\xi(u)}{10}.}
\tag{72.6}
\]

这不是渐近共轭，而是恒等式。对特殊参数 (71.3)，还有

\[
\boxed{
\xi(u_K)=\frac{1-i}{24(K+2)}.}
\tag{72.7}
\]

因此当 \(K=K_M=10^M-2\) 时，

\[
\boxed{
\xi_M=\frac{1-i}{24\cdot10^M},
\qquad
\xi_{M+1}=\frac{\xi_M}{10}.}
\tag{72.8}
\]

又因为 \(R_s(0)=1\)、\(R_s'(0)=-1\)，所以在 \(q=1\) 附近存在唯一的
代数反函数分支 \(u_s(q)\)。令

\[
\Xi_s(q)=\xi(u_s(q)),
\]

则 (72.6) 说明由任意阶 Padé 对应选出的实际分支都严格满足

\[
\boxed{\Xi_s(q_{M+1})=\Xi_s(q_M)/10.}
\tag{72.9}
\]

所以实际轨道始终停留在同一个趋向尖点的单值分支上；它不访问全局
双二次对应的其他分支，也不存在可由 monodromy 自动制造的随机分支切换。

### 72.3 全部振荡来自尖点的本性奇点

由 (72.5) 反解

\[
u=\frac{\xi}{1-24(1+i)\xi},
\qquad
\frac1u=\frac1\xi-24(1+i).
\tag{72.10}
\]

再由 (71.17)，

\[
\frac1{-\Log R_s(u)}
=\frac1\xi-24(1+i)+O(\xi^{2s-1}).
\tag{72.11}
\]

因此 eta 乘积在这个线性坐标中具有尖点展开

\[
Z_s(\xi)=
\frac1{\sqrt2}
\exp\!\left(
\frac{\pi^2}{12\xi}-2(1+i)\pi^2
+O(\xi^{2s-1})
\right)
\left(1+O(e^{-c/|\xi|})\right)
\tag{72.12}
\]

（最后一个估计沿 (72.8) 的固定扇区成立）。把 (72.8) 代入主指数，恰好是

\[
\frac{\pi^2}{12\xi_M}-2(1+i)\pi^2
=(10^M-2)(1+i)\pi^2.
\tag{72.13}
\]

这精确定位了动力来源：代数底数 \(q_M\) 在坐标 \(\xi\) 中只是按十倍收缩；
所有圆周振荡都由 eta 函数在 \(\xi=0\) 的本性奇点
\(\exp(\pi^2/(12\xi))\) 重新放大出来，而且放大后的主相位正是原来的
\((10^M-2)\pi^2\)。

若记二阶相位误差为 \(\delta_M=\delta_{K_M}\)，则 (71.13) 还给出精确
扰动递推

\[
\boxed{
U_{M+1}=e^{i18\pi^2}U_M^{10}
\exp\!\bigl(i(\delta_{M+1}-10\delta_M)\bigr),}
\tag{72.14}
\]

其中

\[
\delta_{M+1}-10\delta_M=O(10^{-3M}).
\]

高阶 \(s\) 时为 \(O(10^{-(2s-1)M})\)。这些误差绝对可和，并且

\[
U_M=e^{i(10^M-2)\pi^2}+o(1).
\tag{72.15}
\]

未扰动映射 \(z\mapsto e^{i18\pi^2}z^{10}\) 又可通过
\(z\mapsto e^{i2\pi^2}z\) 共轭为 \(z\mapsto z^{10}\)。所以转移算子至多
重新得到“十倍映射对几乎处处初值混合”；它仍然不能判定这个由 π 指定的
单独初值。

### 72.4 这条代数化路线的严格 no-go

由 (71.15) 和 \(\delta_{K_M}\to0\)，有

\[
\liminf_M d_{\mathbb T}(U_{K_M},\{\pm1\})=0
\iff
\liminf_M\|(10^M-2)\pi\|=0.
\tag{72.16}
\]

(72.6)--(72.13) 进一步证明，这个等价并非只因误差估计不够好：所选代数
分支可被精确线性化，而乘积的本性奇点又把它精确放回原十进制相位。因此仅靠
以下信息不可能自动跨过缺口：

- \(q_M\) 是低高度代数数；
- \(q_M,q_{M+1}\) 满足固定双二次对应；
- 全局模对应具有多分支或双曲性；
- 相关 q-乘积值是超越数或代数独立。

现有 Mahler 型和 q-乘积代数独立定理研究的是非零性、超越性及代数关系，
典型轨道是在固定代数点上作幂迭代并趋向 0。这里则是变化的代数点
\(q_M\to1\)，所需结论是其乘积比值的**上回返**，不是非零下界。
第 71.3 节虽使代数工具可以合法介入，却没有把下界型结论变成所需的
shrinking-target 上界。

因此这条路线得到的是一个严格的结构性障碍：若要继续，必须证明一个真正新的
“本性奇点沿指定代数收缩射线的相位回返定理”。对本函数而言，该定理经
(72.13) 就是要控制 \((10^M-2)\pi\bmod1\)，因而不能再从固定对应的普通
混合性或代数性中推出。

## 73. 本轮最终研究结论

本轮完成了比第 69 节更强的工具：定义 eta 状态的底数已经完全代数化为
\(q_K\in\mathbb Q(i)\)，高度只有 \(O(K^2)\)，相位误差可借高阶 Padé
逼近压到任意预定幂次；同时得到了固定代数递推、无绝对值的 q-乘积比值状态、
有限乘积证书和精确数值审计。

对所选分支的继续攻击也已经完成：显式坐标 (72.5) 把它精确化为
\(\xi\mapsto\xi/10\)，证明全局模方程的分支复杂性在实际轨道上并未出现。
eta 本性奇点随后恢复的主相位恰为
\((10^M-2)\pi^2\)。所以这条代数 eta 路线最终不是一条隐藏的正规性证明，
而是原十进制轨道的一个高精度、低高度、可审计的解析模型。

截至这里，诚实的最终答案仍是：

\[
\boxed{
\text{尚不知道 π 的十进制展开是否包含每一个有限数字串。}}
\]

等价的唯一剩余门槛仍为

\[
\boxed{
\liminf_{M\to\infty}\|(10^M-2)\pi\|=0.}
\]

本轮没有证明它成立，也没有构造反例证明它失败；但已经严格排除了“仅凭
Padé 代数化、固定模对应的混合性或现有 q-乘积代数独立性即可推出它”的
方案。若“任意数列”指任意**无限**十进制序列，则命题由可数性立即为假；
这里仍然公开的仅是每个任意给定的**有限**数字串是否都会出现。

## 74. 直接锁定 \(10^n-2\) 的积分微分格

前面的 eta 路线最终仍由本性奇点恢复了原相位。本节改走最直接的道路：不再
构造圆周状态，而是试图直接产生整数线性形式

\[
A_n+(10^n-2)\pi\longrightarrow0.
\tag{74.1}
\]

令

\[
\mathcal D R(y)=R(y)+2yR'(y).
\]

对任意整数 \(Q\) 和有理系数多项式 \(R\)，定义

\[
P_{Q,R}(y)=4Q+(1+y)\mathcal D R(y).
\tag{74.2}
\]

因为

\[
\frac{d}{dx}\left[xR(x^2)\right]
=R(x^2)+2x^2R'(x^2),
\]

所以有精确恒等式

\[
\boxed{
\int_0^1\frac{P_{Q,R}(x^2)}{1+x^2}\,dx
=Q\pi+R(1).}
\tag{74.3}
\]

这给出了“锁定 π 系数”的积分微分格。若能对
\(Q_n=10^n-2\) 构造 \(R_n\)，使

\[
R_n(1)\in\mathbb Z,
\qquad
\int_0^1
\left|\frac{P_{Q_n,R_n}(x^2)}{1+x^2}\right|dx
\longrightarrow0,
\tag{74.4}
\]

那么 (74.1) 立即成立，原问题随即解决。特别地，如果
\(P_{Q_n,R_n}\) 在 \([0,1]\) 上同号，则只需控制一次普通积分，不需要
读取 π 的数字来选择最近整数。

式 (74.3) 比线性形式的事后格合成更直接：π 的系数从构造开始就被固定为
\(10^n-2\)。真正困难也被精确暴露出来：必须同时满足
\(R_n(1)\in\mathbb Z\) 与实区间上的强衰减。

## 75. 一个指数衰减的“几乎证明”，以及移动素数障碍

下面可以把 (74.1) 做到只差“有理常数不是整数”这一件事，而且误差已经
指数衰减。这个尝试给出了锁定分母路线的严格算术审计。

对固定整数 \(a\ge2\)，令

\[
C_a(y)=\frac{(-1)^a}{2}y^a(1-y).
\tag{75.1}
\]

它满足

\[
C_a(-1)=1,
\qquad
\|C_a\|_{[0,1]}
=\frac{a^a}{2(a+1)^{a+1}}.
\tag{75.2}
\]

记

\[
Q_n=10^n-2,
\qquad
L_{a,n}=4Q_n
\int_0^1\frac{C_a(x^2)^n}{1+x^2}\,dx.
\tag{75.3}
\]

由 (75.2)，严格有

\[
|L_{a,n}|
\le4Q_n\|C_a\|_{[0,1]}^n
<4\rho_a^n,
\qquad
\rho_a=\frac{5a^a}{(a+1)^{a+1}}<1.
\tag{75.4}
\]

例如 \(a=2\) 时 \(\rho_2=20/27\)。所以 (75.3) 的确指数趋零。

另一方面，由 \(C_a(-1)^n=1\)，存在
\(S_{a,n}\in\mathbb Z[1/2][y]\) 使

\[
C_a(y)^n=1+(1+y)S_{a,n}(y).
\tag{75.5}
\]

于是

\[
\int_0^1\frac{C_a(x^2)^n}{1+x^2}\,dx
=\frac\pi4+r_{a,n},
\qquad
r_{a,n}=\int_0^1S_{a,n}(x^2)\,dx\in\mathbb Q,
\tag{75.6}
\]

从而

\[
\boxed{
L_{a,n}=Q_n\pi+4Q_nr_{a,n}.}
\tag{75.7}
\]

如果 \(4Q_nr_{a,n}\) 是整数，(75.4) 就会直接证明原回返，甚至对所有充分
大的 \(n\) 成立。下面证明这个最后的整数性被一个随 \(n\) 移动的素数严格
破坏。

### 75.1 素数窗口分母定理

写

\[
S_{a,n}(y)=\sum_{k=0}^{(a+1)n-1}s_k y^k.
\]

因为 \(C_a(y)^n\) 在 \(y=0\) 处有 \(an\) 阶零点，由 (75.5) 的低阶
系数递推可得

\[
s_k=(-1)^{k+1},
\qquad 0\le k<an.
\tag{75.8}
\]

又有

\[
r_{a,n}=\sum_{k=0}^{(a+1)n-1}\frac{s_k}{2k+1}.
\tag{75.9}
\]

现在取奇素数 \(p\) 满足

\[
\frac{2(a+1)n}{3}<p<2an.
\tag{75.10}
\]

分母 \(2k+1\le2(a+1)n-1\) 中只有一个能被 \(p\) 整除：它就是
\(p\) 本身，因为 \(3p>2(a+1)n\)。相应指标
\(k=(p-1)/2<an\)，由 (75.8) 其分子为 \(\pm1\)。其他项的系数只有
2 的幂次分母，因而都是 \(p\)-进整数。因此

\[
\boxed{v_p(r_{a,n})=-1.}
\tag{75.11}
\]

这不是粗略的公分母上界，而是约分后的精确素数分母。

### 75.2 总能选到不整除 \(10^n-2\) 的窗口素数

区间 (75.10) 的长度与 \(n\) 成正比。素数算术级数定理保证，对充分大的
\(n\)，可以按 \(n\) 的奇偶性作如下选择：

- 若 \(n\) 为偶数，取窗口内 \(p\equiv3\pmod8\)。此时
  \((2/p)=-1\)。若 \(p\mid10^n-2\)，则
  \(2\equiv(10^{n/2})^2\pmod p\)，矛盾。
- 若 \(n\) 为奇数，取窗口内 \(p\equiv2\pmod5\)。此时
  \((5/p)=-1\)。若 \(p\mid10^n-2\)，取 Legendre 符号得到
  \[
  (2/p)=(10/p)^n=(2/p)(5/p),
  \]
  从而 \((5/p)=1\)，仍然矛盾。

所以两种情形都可取得

\[
p\nmid Q_n.
\tag{75.12}
\]

结合 (75.11)，并注意 \(p\ne2\)，得到

\[
\boxed{
v_p(4Q_nr_{a,n})=-1,
\qquad
4Q_nr_{a,n}\notin\mathbb Z}
\tag{75.13}
\]

对每个固定 \(a\ge2\) 和所有充分大的 \(n\) 成立。

因此 (75.3) 是一个真正指数趋零、π 系数也完全正确的有理线性形式，但它
永远不能成为所需的**整数**线性形式。阻塞不是误差太大，而是一个位于
\(p\asymp n\) 的移动素数分母。

### 75.3 有限审计

新脚本 pi-locked-integral.py 用 `Fraction` 精确构造
\(S_{a,n},r_{a,n}\)，检查 (75.7)，并在 (75.10) 中寻找上述字符障碍素数。
例如

    python .\pi-locked-integral.py --digits 30 20 21

给出

\[
\begin{array}{c|r|r|r|r}
n&\text{有理常数分母位数}&p&v_p(r_{2,n})&L_{2,n}\\ \hline
20&48&43&-1&
5.5553455804719861\times10^{-4}\\
21&50&47&-1&
4.0155830210657412\times10^{-4}
\end{array}
\]

对应的严格绝对值上界分别为
\(9.90\times10^{-3}\) 与 \(7.33\times10^{-3}\)。虽然积分本身已经很小，
其有理常数仍因 \(p=43,47\) 不可能是整数。

### 75.4 固定有限状态乘积也受 2-adic 阻塞

还可以排除更一般的“固定整数矩阵核迭代”。设
\(M(y)\in M_d(\mathbb Z[y])\)，并假设每个矩阵元在 \([0,1]\) 上的绝对值
都严格小于 1。由于 \(M_{ij}(0),M_{ij}(1)\) 是绝对值小于 1 的整数，它们
必须全为 0。因此每个矩阵元都被 \(y(1-y)\) 整除，并且

\[
M(-1)\in2M_d(\mathbb Z).
\tag{75.14}
\]

对任意固定整数向量 \(u,v\)，于是

\[
u^{\mathsf T}M(-1)^n v\equiv0\pmod{2^n}.
\tag{75.15}
\]

但对 \(n\ge2\)，

\[
v_2(10^n-2)=1.
\tag{75.16}
\]

所以任何这类固定有限状态、逐项一致收缩的整数多项式核，都不可能把
\(10^n-2\) 生成为其 π 系数。标量方案中“一个底数给出 \(10^n\)，另一个
收缩底数保存常数 2”的设想正是 (75.14)--(75.16) 的一维特例。

## 76. 锁定分母路线的当前结论

本轮确实找到了一个直接的新工具：(74.3) 把指定 π 系数变成一个多项式
微分格问题，而 (75.3) 构造出了 π 系数**恰为** \(10^n-2\)、实绝对值又
指数趋零的显式积分。它距离证明只差有理常数的整数性。

继续审计后，这个差距被证明不是可忽略的技术细节：所有固定 beta 核都带有
一个 \(p\asymp n\) 的精确移动素数分母；固定有限状态整数核则受到
2-adic 整除度的直接排除。因此“找一个固定收缩核然后取 n 次幂”的最自然
版本已经严格失败。

仍未被排除、也最值得继续的版本是：构造真正随 \(n\) 变化的
Hermite--Padé 核 \(R_n\)，在每一步主动消去 (75.10) 中出现的移动素数，
同时保持 (74.4) 的实区间衰减。这样的构造不能来自固定次数幂或固定有限状态
递推；它必须同时携带随 \(n\) 增长的 Archimedean 零点结构和
non-Archimedean 分母校正。

截至本节，这条尝试仍没有证明
\(\liminf_n\|(10^n-2)\pi\|=0\)，但已经得到一个新的、严格而具体的设计
规格：下一件真正可能解决问题的工具必须是“移动素数自适应的锁系数
Hermite--Padé 系统”，而不能再是固定核、固定模对应或固定维格覆盖。

## 77. 自适应 Hermite--Padé 完备化：无限增维会精确重编码真实距离

第 76 节留下的可能性是让多项式随 \(n\) 任意变化。下面先完成一个必要审计：
如果不对这些多项式施加新的统一算术结构，只是在越来越高的次数中优化
\(L^1\) 范数，那么优化极限恰好就是真实的
\(\|Q\pi\|\)，不会产生独立上界。

固定非零整数 \(Q\) 和整数 \(A\)，考虑第 74 节的仿射类

\[
\mathscr A_{Q,A}=
\left\{
P_{Q,R}(y)=4Q+(1+y)\mathcal DR(y):
R\in\mathbb Q[y],\ R(1)=A
\right\}.
\tag{77.1}
\]

由 (74.3)，其中每个多项式都满足

\[
\int_0^1\frac{P(x^2)}{1+x^2}\,dx=Q\pi+A.
\tag{77.2}
\]

所以三角不等式立即给出

\[
\int_0^1\frac{|P(x^2)|}{1+x^2}\,dx
\ge |Q\pi+A|.
\tag{77.3}
\]

这个下界实际上是精确的。

### 77.1 精确完备化定理

\[
\boxed{
\inf_{P\in\mathscr A_{Q,A}}
\int_0^1\frac{|P(x^2)|}{1+x^2}\,dx
=|Q\pi+A|.}
\tag{77.4}
\]

证明如下。令

\[
\Delta=Q\pi+A\ne0,
\qquad
c=\frac{4\Delta}{\pi}.
\]

取 Chebyshev 尖峰多项式

\[
h_d(y)=\frac{T_d(2y-1)}{T_d(-3)}.
\tag{77.5}
\]

它具有有理系数，并满足

\[
h_d(-1)=1,
\qquad
\|h_d\|_{[0,1]}le\frac1{|T_d(3)|}\longrightarrow0.
\tag{77.6}
\]

选有理数 \(c_d\to c\)，并令

\[
P_d^{(0)}(y)=c_d+(4Q-c_d)h_d(y).
\tag{77.7}
\]

则 \(P_d^{(0)}(-1)=4Q\)，故其积分可唯一写为

\[
\int_0^1\frac{P_d^{(0)}(x^2)}{1+x^2}\,dx
=Q\pi+B_d,
\qquad B_d\in\mathbb Q.
\]

由 (77.6)--(77.7)，左端趋于 \(c\pi/4=\Delta\)，所以
\(B_d\to A\)。现在作精确有理修正

\[
P_d(y)=P_d^{(0)}(y)+(A-B_d)(1+y).
\tag{77.8}
\]

修正项在 \(y=-1\) 消失，而

\[
\int_0^1\frac{1+x^2}{1+x^2}\,dx=1,
\]

故 \(P_d\in\mathscr A_{Q,A}\)。同时 \(P_d\to c\) 在 \([0,1]\) 上一致
成立。因为 \(c\) 与 \(\Delta\) 同号，充分大的 \(d\) 上
\(P_d\) 处处同号，于是

\[
\int_0^1\frac{|P_d(x^2)|}{1+x^2}\,dx
=\left|
\int_0^1\frac{P_d(x^2)}{1+x^2}\,dx
\right|
=|Q\pi+A|.
\]

这证明了 (77.4)。

### 77.2 对自适应搜索的含义

取 \(A\) 为最接近 \(-Q\pi\) 的整数，(77.4) 变成

\[
\inf_{P\in\mathscr A_{Q,A}}
\int_0^1\frac{|P(x^2)|}{1+x^2}\,dx
=\|Q\pi\|.
\tag{77.9}
\]

所以只要次数足够高，锁系数多项式格一定能把任何一个有限目标的真实最近整数
精确重编码成同号积分。这解释了为什么继续增加 Hermite--Padé 维数、LLL
基或采样点，最终会越来越准确地复现 π 的已知数字，却不会自动给出一列统一
趋零上界。

因此“随 \(n\) 自适应”只有在多项式族还满足一个**独立于最近整数选择**的
统一公式、递推或正性定理时才有证明价值。若每个 \(n\) 都单独优化，
(77.9) 说明优化目标本身就是原问题。

## 78. 固定矩阵核的更强谱阻塞

第 75.4 节假设每个矩阵元逐项小于 1。即使只要求整个矩阵在区间上谱收缩，
固定有限状态方案仍然不能产生 \(10^n-2\)。

设

\[
M(y)\in M_d(\mathbb Z[y]),
\qquad
\sup_{0\le y\le1}\rho(M(y))<1,
\tag{78.1}
\]

其中 \(\rho\) 是谱半径。因为 \(M(0),M(1)\) 是整数矩阵且所有特征值的
绝对值都小于 1，其特征多项式只能是 \(X^d\)：先由整数行列式绝对值小于 1
推出行列式为 0，再逐次除去零根即可。因此 \(M(0),M(1)\) 都是幂零矩阵。

写

\[
\det(XI-M(y))
=X^d+c_1(y)X^{d-1}+\cdots+c_d(y),
\qquad c_j(y)\in\mathbb Z[y].
\]

幂零性说明

\[
c_j(0)=c_j(1)=0.
\]

故每个 \(c_j(y)\) 都被 \(y(y-1)\) 整除，从而

\[
c_j(-1)\equiv0\pmod2.
\]

于是

\[
\boxed{
\det(XI-M(-1))\equiv X^d\pmod2.}
\tag{78.2}
\]

代入 \(X=1\) 可见 \(1\) 不可能是 \(M(-1)\) 的特征值。

另一方面，若存在固定整数向量 \(u,v\)，使

\[
u^{\mathsf T}M(-1)^n v=10^n-2
\tag{78.3}
\]

对所有充分大的 \(n\) 成立，则左端的有理生成函数必须具有与
\(-2/(1-z)\) 对应的 \(z=1\) 极点。因此
\(\det(I-M(-1))=0\)，也就是 1 必须是特征值，与 (78.2) 矛盾。

故有严格定理

\[
\boxed{
\text{任何固定维整数多项式矩阵的统一谱收缩幂，均不能生成 }10^n-2.}
\tag{78.4}
\]

这把第 75.4 节的 2-adic 障碍从逐项范数推广到了任意固定维谱动力。允许矩阵
随 \(n\) 改变当然能避开定理，但那时固定有限状态结构已经消失，并重新落入
第 77 节的逐目标自适应问题。

## 79. 本次继续后的严格前沿

移动素数校正确实不能靠“把次数继续加高”或“换成固定矩阵核”完成：

- 无限增维的无结构优化由 (77.9) 精确等于真实的
  \(\|(10^n-2)\pi\|\)，只会重编码答案；
- 任意固定维、统一谱收缩的整数矩阵核又被 (78.4) 排除。

所以若锁系数 Hermite--Padé 路线最终能够成功，所需对象必须处在两者之间：
它要随 \(n\) 变化以消去移动素数，但又必须服从一个足够刚性的统一算术定理，
使衰减证明不依赖于先知道最近整数。当前还没有这样的构造。

原结论因而仍未改变：关于 π 的有限数字串问题尚未解决；本轮新增的是两个
严格 no-go，排除了“无限维自由优化”和“固定维谱收缩”这两个看似能够绕过
第 75 节素数障碍的自然方案。

## 80. 高秩动力与稀疏指数和所需的 π 专属性

下一种希望是把 π 的有限无理数度、超越性或轨道正熵与
\(\times2,\times10\) 高秩动力结合，证明单点回返。下面的反例定理说明：
即使把这些一般性质加强到最优无理数度和正拓扑熵，它们仍不足以推出目标。

令

\[
K=\left\{
\sum_{j\ge1}\frac{\varepsilon_j}{10^j}:
\varepsilon_j\in\{0,1\}
\right\}.
\tag{80.1}
\]

这是十进制 \(\{0,1\}\) 自相似 Cantor 集。取等权 Bernoulli 测度 \(\nu\)。
标准的 friendly-measure 极值定理说明，\(\nu\)-几乎处处的 \(x\) 具有最优
无理数度

\[
\mu(x)=2.
\tag{80.2}
\]

这里可直接使用 Kleinbock--Lindenstrauss--Weiss，*On fractal measures
and Diophantine approximation*, Selecta Math. 10 (2004), 479--523：删位
自相似 Bernoulli 测度属于 friendly measures，因而几乎处处不是
very well approximable。

同时由 Bernoulli 遍历定理，几乎每个数字序列包含每个有限
\(\{0,1\}\)-词，并且是移位遍历的。去掉可数个代数数后，可以选取一个
超越数 \(x\in K\)，同时满足这些性质。

### 80.1 正熵、最优无理数度仍可完全不回返

对上述 \(x\)，十进制轨道闭包恰为

\[
E_x=K,
\]

其拓扑熵为

\[
h_{\mathrm{top}}(E_x,\times10)=\log2>0.
\tag{80.3}
\]

但 \(2x\) 的十进制数字只含 \(0,2\)，且因为典型 \(x\) 含有数字 1，

\[
2x\notin K.
\]

集合 \(K\) 紧致，所以

\[
\delta_x=\operatorname{dist}(2x,K)>0.
\tag{80.4}
\]

又因 \(K\subset[0,1/9]\)、\(2x\in[0,2/9]\)，这里没有绕圆产生的歧义，
从而对每个 \(n\) 都有

\[
\|(10^n-2)x\|
=|\{10^nx\}-2x|
\ge\delta_x.
\tag{80.5}
\]

因此得到严格反例定理

\[
\boxed{
\begin{gathered}
x\text{ 可取为超越数},\qquad \mu(x)=2,\\
h_{\mathrm{top}}(E_x,\times10)=\log2>0,\\
\inf_n\|(10^n-2)x\|>0.
\end{gathered}}
\tag{80.6}
\]

所以“超越性 + 有限无理数度 + 轨道闭包正熵”仍不是所需的新分布定理。
Rudolph--Johnson 型正熵刚性要求同一个测度已经同时在两个乘法作用下不变；
在当前问题中，建立 \(\times2\) 不变性本身正是缺失结论，不能由
\(\times10\) 的正熵单独获得。

### 80.2 最优丢番图性质仍不能给出 lacunary Weyl 消去

这个反例还直接审计了稀疏指数和路线。对 \(\nu\)-典型的同一个 \(x\)，
遍历定理给出

\[
\frac1N\sum_{n=0}^{N-1}
e^{2\pi i10^nx}
\longrightarrow
\widehat\nu(1).
\tag{80.7}
\]

Bernoulli 卷积的 Fourier 系数具有显式乘积

\[
\widehat\nu(1)
=\prod_{j=1}^{\infty}
\frac{1+e^{2\pi i10^{-j}}}{2}.
\tag{80.8}
\]

其绝对值为

\[
\prod_{j=1}^{\infty}|\cos(\pi10^{-j})|>0,
\tag{80.9}
\]

因为各因子非零且
\(\sum_j(1-\cos(\pi10^{-j}))<\infty\)。所以 (80.7) 的极限不为 0。

于是甚至在 \(\mu(x)=2\) 的最优丢番图情形，lacunary Weyl 和也可能具有
线性主项。任何只使用 π 的有限无理数度或一般超越测度的指数和论证，都无法
排除这种数字自相似共振。

## 81. 新算术分布定理必须增加什么

第 80 节把“π 专属”变成了严格要求，而不再是一句泛泛描述。一个足以解决
问题的新定理，至少必须使用下列某种输入；现有已知性质均未提供它：

1. 排除 π 的十进制轨道测度具有任何非 Lebesgue 的自相似 Fourier 共振；
2. 直接证明对一列增长的频率窗口，
   \[
   \sum_{n<N}e^{2\pi ih10^n\pi}
   \]
   具有足以产生目标区间命中的一致消去；
3. 或证明 \(2\pi\) 属于 π 的 \(\times10\) 轨道闭包，从而直接触发
   Furstenberg 刚性。

有限无理数度、超越性、正熵、固定模对应、固定核以及自由高维优化都已经有
严格反例或 no-go。剩余输入必须辨认 π 的具体 Fourier/数字相位，而不能只
属于一个包含自相似 Cantor 数的宽泛丢番图类别。

## 82. 十位全覆盖的有限 Selberg 证书

现在只攻击有限命题

\[
p_\pi(10)=10^{10},
\]

而不再要求证明全部有限词。置

\[
q=10^{10},\qquad x_n=\{10^n\pi\},\qquad
S_h(N)=\sum_{n=0}^{N-1}e^{2\pi i h x_n}.
\tag{82.1}
\]

对 \(0\le a<q\)，令

\[
I_a=\left(\frac aq,\frac{a+1}{q}\right).
\]

这里使用开区间没有损失：若某个 \(x_n\) 落在端点
\(q^{-1}\mathbb Z\)，则 π 会是有理数。

周期 Selberg 小函数定理说明：对任意整数 \(H\ge1\)，存在次数不超过
\(H\) 的实三角多项式 \(P^-_{a,H}\)，使

\[
P^-_{a,H}(x)\le \mathbf 1_{I_a}(x),
\qquad
\widehat P^-_{a,H}(0)=\frac1q-\frac1{H+1},
\tag{82.2}
\]

并且对 \(1\le |h|\le H\)，

\[
\left|\widehat P^-_{a,H}(h)\right|
\le
c_h(H):=\min\!\left(\frac1q,\frac1{\pi|h|}\right)
+\frac1{H+1}.
\tag{82.3}
\]

因此，记 \(A_a(N)=\#\{0\le n<N:x_n\in I_a\}\)，便有对所有 \(a\)
同时成立的下界

\[
\boxed{
A_a(N)\ge
N\left(\frac1q-\frac1{H+1}\right)
-2\sum_{h=1}^{H}c_h(H)|S_h(N)|.}
\tag{82.4}
\]

这给出了一个完全有限、无需正规性的充分条件：只要存在一组 \(H,N\)，满足

\[
\boxed{
2\sum_{h=1}^{H}c_h(H)|S_h(N)|
<N\left(\frac1q-\frac1{H+1}\right),}
\tag{82.5}
\]

那么每个 \(A_a(N)>0\)，从而前 \(N\) 个十进制移位已经覆盖全部
\(10^{10}\) 个十位词。

### 82.1 一组带明确常数的单行目标

取

\[
H=8q-1=79{,}999{,}999{,}999.
\]

再令

\[
m=\left\lfloor\frac q\pi\right\rfloor
=3{,}183{,}098{,}861,
\]

并用 \(\mathcal H_r=\sum_{j=1}^rj^{-1}\) 表示调和数。此时

\[
\begin{aligned}
W&:=\sum_{h=1}^{H}c_h(H)\\
&=\frac mq+
\frac{\mathcal H_H-\mathcal H_m}{\pi}
+\frac{H}{8q}\\
&=2.34459552625316227\ldots .
\end{aligned}
\tag{82.6}
\]

所以 (82.5) 的一个更易读的充分条件是

\[
\boxed{
\max_{1\le h\le79{,}999{,}999{,}999}
\frac{|S_h(N)|}{N}
<1.8659934948317396\times10^{-11}.}
\tag{82.7}
\]

只要对某一个 \(N\) 证明 (82.7)，十位全覆盖便严格完成。举例说，若能得到
这个频率窗口内一致的平方根消去

\[
|S_h(N)|\le C\sqrt N,
\]

那么取

\[
N>2.87196901\times10^{21}C^2
\tag{82.8}
\]

就足以证明全部十位词出现。这里的 \(N\) 很大，但 (82.8) 是一个理论上
统一的指数和估计，不是逐个扫描 π 的数字。

反向看，(82.7) 还给出缺词的有限 Fourier 见证。若 π 永远漏掉某个十位词，
则对每个 \(N\) 必有

\[
\max_{1\le h\le79{,}999{,}999{,}999}|S_h(N)|
\ge
1.8659934948317396\times10^{-11}N.
\tag{82.9}
\]

由于频率集合有限，必存在一个固定的 \(h\) 满足

\[
\boxed{
\limsup_{N\to\infty}\frac{|S_h(N)|}{N}
\ge1.8659934948317396\times10^{-11}.}
\tag{82.10}
\]

所以缺词必有固定频率的线性偏置见证。反向不成立：全覆盖不要求均匀分布。

## 83. 频率 \(10^{10}\) 的门槛不是估计粗糙造成的

上节出现数百亿个频率看似只是 Selberg 常数太差。下面的精确对偶构造说明：
在 Fourier 路线中，至少到达频率 \(q=10^{10}\) 是信息论上不可避免的。

固定一个长度 \(1/q\) 的开区间 \(I\)，并取任意 \(H\le q-1\)。令
\(r=H+1\)。因为相邻 \(r\) 次单位根在圆周上的间距为
\(1/r\ge1/q\)，可以平移等距网格

\[
G=\left\{t+\frac jr\pmod1:0\le j<r\right\}
\]

使 \(G\cap I=\varnothing\)。在 \(G\) 上放等权概率测度 \(\nu_G\)。则

\[
\widehat\nu_G(h)=0
\qquad(1\le |h|\le H),
\tag{83.1}
\]

与 Lebesgue 测度在前 \(H\) 个非零 Fourier 系数上完全相同，但
\(\nu_G(I)=0\)。因此：

\[
\boxed{
\text{即使精确证明所有 }|h|<q\text{ 的 Fourier 系数为零，
仍不能迫使一个长度 }1/q\text{ 的区间被命中。}}
\tag{83.2}
\]

等价地，若次数 \(H\le q-1\) 的三角多项式 \(P\) 满足
\(P\le\mathbf1_I\)，则由离散求积精确性

\[
\int_0^1P(x)\,dx
=\int P\,d\nu_G
\le0.
\tag{83.3}
\]

所以不存在具有正平均值的低于 \(q\) 次 Fourier 小函数。Selberg 证书要求
\(H\ge q\) 不是技术性损失；上节的常数 8 还可以优化，但频率尺度
\(10^{10}\) 本身不能靠改良同类逼近消掉。

## 84. 对现有 π 理论的最终审计

式 (82.7) 是本轮的一种充分输入。以下几类定理均不能直接提供它：

1. π 的无理数度只给 \(\|Q\pi\|\) 的下界。第 80 节已经构造出
   \(\mu(x)=2\) 且相应 lacunary Fourier 和具有线性主项的超越数，故这类
   下界在逻辑上不能推出 (82.7)。
2. 有效 Furstenberg 定理控制二维集合
   \(\{2^a5^b\pi\}\)，不控制固定对角线 \(a=b=n\) 上的
   \(S_h(N)\)。第 54--55 节的薄带缺陷仍然原样存在。
3. BBP 公式控制十六进制扰动轨道；即使底 16 正规，也不能推出底 10
   缺词不存在。Machin、eta 与积分核路线则分别被第 67、72、75--78 节的
   单位错配、精确线性化和移动素数障碍阻断。
4. 十进制 Fourier 相位在 π 处实际是
   \[
   e^{2\pi i h10^n\pi}=e^{2i h10^n\pi^2}.
   \tag{84.1}
   \]
   经典恒等式 \(e^{i\pi}=-1\) 控制的是模 \(\pi\) 的角度，不能控制
   (84.1) 的模 1 相位。现有 Hermite--Lindemann、Gelfond--Schneider
   或线性对数形式定理都不给这些项的加性消去。

事实上，当前甚至不知道怎样纯理论证明最初一个频率的断言

\[
\frac1N\sum_{n<N}e^{2i10^n\pi^2}\longrightarrow0.
\tag{84.2}
\]

而十位全覆盖需要的只是有限尺度结论，不必证明 (84.2) 的极限；但是目前也
没有任何 π 专属定理能在某个 \(N\) 上给出 (82.5) 或 (82.7)。

## 85. 本轮进攻的明确结果

本轮得到的不是对问题的改写，而是三个可核查的最终判断：

\[
\boxed{
\begin{gathered}
\text{纯理论上，目前仍不能证明或否定 }p_\pi(10)=10^{10};\\
\text{一个足够的新定理是有限窗口估计 (82.7);}\;\\
\text{对任意概率测度通用的单区间 Fourier 小函数，}\\
\text{正平均要求次数至少为 }10^{10}\text{，见 (83.3)。}
\end{gathered}}
\tag{85.1}
\]

因此，在禁止海量数字扫描的前提下，关于 π 是否包含每个十位组合，当前
诚实答案是：**尚未被现有数学理论决定**。若直接宣称“成立”或“不成立”，
都不是证明。真正尚缺的对象已被缩到一条明确的 π 专属算术分布定理：排除
\(h\le 79{,}999{,}999{,}999\) 中任何一个 Fourier 模式保持约
\(1.866\times10^{-11}\) 的线性偏置。这不是必要条件。利用十进制
移位关系时，独立检查的最高频率还可低于 \(10^{10}\)，见第 107 节。

本节使用的周期极值逼近可参见：

- J. D. Vaaler, *Some Extremal Functions in Fourier Analysis*,
  Bulletin of the American Mathematical Society 12 (1985), 183--216,
  DOI: 10.1090/S0273-0979-1985-15349-2.

## 86. 算术张量几何试验：从缺词到轨道矩阵的有效秩

本节的 \(\pi\) 是圆周率，\(x\) 是任意无理数。先证明一个不依赖预印本的
双向估计，再检验 OpenAI 的 *Arithmetic tensor geometry*（2026-12-11
预印本，以下简称 ATG）中 `thm:robust-cut-rank` 的输入条件。

### 86.1 为什么不能直接删坐标

设 \(D=10^m,\ p=p_x(m)\)。若缺一个长度 \(k\) 的词，将长度 \(m\)
的串分成不重叠的 \(k\) 位块和余段，则
\[
 p/D\le (1-10^{-k})^{\lfloor m/k\rfloor}.
\]
在单位矩阵 \(I_D\) 中只保留出现过的词对应的对角元，得到秩 \(p\)
的矩阵。但即使允许逐项减去任意 \(2^q\) 的整数倍（\(q\ge1\)），
剩余误差的最小相对 Frobenius 范数仍是 \(\sqrt{1-p/D}\)：
每个漏掉的对角元与偶整数至少相距 1。于是 ATG 秩下界中的
\((1-\epsilon^2)D\) 至多为 \(p\)，无法导出矛盾。

### 86.2 不读取词标签的有效秩公式

令 \(t_n=\{10^n x\}\)，取任意有限支撑的概率权重 \(a_n\)，并设
\[
 v(t)=D^{-1/2}(e^{2\pi ijt})_{0\le j<D},\qquad
 B_a=\sum_n a_n v(t_n)v(t_n)^*,\qquad
 R_D(x)=\sup_a\frac{1}{\operatorname{tr}(B_a^2)}.
\]
因 \(\operatorname{tr}B_a=1\)，这是优化后的逆纯度，不是通常的秩。
普通秩无用：任取 \(D\) 个不同轨道点就得到可逆 Vandermonde 矩阵。
我们有
\[
 \boxed{p/4\le R_D(x)\le (\pi^2/2)p.} \tag{86.1}
\]

证明：写
\[
 K_D(u)=|\langle v(0),v(u)\rangle|^2
 =\left|\frac{\sin(\pi Du)}{D\sin(\pi u)}\right|^2,\qquad
 \operatorname{tr}(B_a^2)=\sum_{n,l}a_na_l K_D(t_n-t_l),
\]
整数处取连续延拓。将每个被访问的十进制格等分成两半，同半格内
\(K_D\ge4/\pi^2\)。至多 \(2p\) 个半格的质量平方和至少为 \(1/(2p)\)，
故得右界。

反过来，每个被访问的格选一个轨道点，等权赋值。固定其中一点，
本格及圆周上两个相邻格贡献之和至多为 3。格编号的循环距离为
\(r\ge2\) 时，点间圆周距离至少为 \((r-1)/D\)，故每格贡献至多
\(1/[4(r-1)^2]\)。每行核之和至多 \(3+\pi^2/12<4\)，故得左界。
整个证明对任意非空有限轨道前缀及其实际访问格数同样成立。

### 86.3 一个仅用相位的等价判据

取 \(x=\pi\)，令 \(z=e^{2i\pi^2}\)。展开平方可得
\[
 F_D:=\inf_a\left[1+2\sum_{h=1}^{D-1}(1-h/D)
 \left|\sum_n a_n z^{h10^n}\right|^2\right]=D/R_D(\pi).
\]
因此
\[
 \boxed{\text{所有有限词出现}\iff
 \liminf_{m\to\infty}\frac{\log F_{10^m}}m=0.} \tag{86.2}
\]
确实，全覆盖时 \(1\le F_D\le4\)；缺一个 \(k\) 位词时则有
\[
 F_D\ge\frac{2}{\pi^2}(1-10^{-k})^{-\lfloor m/k\rfloor}.
\]
故任一有限权重使方括号严格小于此右端，就能证明所有 \(k\) 位词出现。
这允许自由选择采样时刻和权重，不要求自然顺序的平均消去。代价是
尺度很大：对 \(k=10\)，仅使右端超过 1 就要约 \(1.6\times10^{11}\)
位的块长 \(m\)，频率上限为 \(10^m-1\)。这不是实用扫描算法，
也没有突破第 83 节的低频障碍。

### 86.4 尝试接入 ATG：一个具体的充分条件

对有限个 \(t_n\) 构造实矩阵 \(V\)，每行是 \(v(t_n)\) 的实、虚部拼接。
在每个十进制格内再等分 100 份，将点替换成所在小格的中点，
再将矩阵元素舍入到 \(2^{-b}\mathbb Z\)，其中
\(b=\lceil\log_2(100\sqrt{2D})\rceil\)。所得 \(W\) 满足
\[
 \operatorname{rank}W\le100p,\qquad
 \max_n\|V_{n,:}-W_{n,:}\|_2\le\pi/100+1/200<0.04.
\]
这是因为每一小格只产生一种行，且 \(\|v'(t)\|_2\le2\pi D\)。

具体试验目标：若沿无穷多个 \(m\) 能取整数矩阵 \(A,C\)，使
\(Z=AWC\) 为 \(D\) 阶方阵，并且
\[
 \inf_{G\in 2^b\mathbb Z^{D\times D}}\|I_D-Z-G\|_F\le\sqrt D/2,
\]
则 ATG 的双误差秩界（取 \(q=b,\epsilon=1/2\)）给出
\[
 100p\ge\operatorname{rank} Z
 \ge \frac{3D}{4}\frac{b-\log_2(1+1/\sqrt3)}{2b}>D/4.
\]
这与任何固定缺词造成的指数衰减矛盾。**未完成的是构造 \(A,C\)**：
行误差不能穿过任意放大的整数变换。即便知道 \(z\) 超越，也不能
控制近奇异矩阵求逆时的误差。上述充分条件本身已要求 \(W\) 有线性秩，
不能先假定能解码再据此声称证明了覆盖。

原文：[ATG 源码](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex)，检索 `thm:robust-cut-rank`。

## 87. 圆分域相对迹：单位矩阵的来源与共轭数下界

ATG 引言 `Diophantine approximation and the field trace` 区分主嵌入、
被压低的嵌入和允许放大的低成本项。这里仅检验一种具体提升，不调用
其完整转移定理。第 86 节的 \(W\) 已是有理矩阵，逐项取迹只会给出
\(\operatorname{Tr}(\xi W)=\operatorname{Tr}(\xi)W\)，所以必须在舍入前动手。

### 87.1 一个轨道点就能给出完整单位矩阵

令 \(D=10^m,\ m\ge1\)，格号 \(j=\lfloor D t_n\rfloor\)。为使所有行
属于同一个共轭轨道，将该点替换为 \(s_j=(j+1/10)/D\)，而非 86.4
的小格中点。这里只研究格号，不沿用 86.4 的行误差界。设
\[
 K=\mathbb Q(\zeta_{10D}),\quad L=\mathbb Q(\zeta_{10}),\quad
 P_j=v(s_j)v(s_j)^*,\qquad \zeta_d=e^{2\pi i/d}.
\]
虽然 \(v\) 有归一化因子，\(P_j\) 的元素是
\(\zeta_{10D}^{(10j+1)(u-v)}/D\)，均属 \(K\)。
这些 \(P_j\) 是两两正交的一维投影，和为 \(I_D\)，由等比求和即得。

相对 Galois 群的指数恰为 \(1+10r,\ 0\le r<D\)：这些数都与
\(10D\) 互素，且恰好固定 \(\zeta_{10}\)。记对应自同构为 \(\sigma_r\)。
注意它对格号的作用并非统一平移，而是
\[
 \sigma_r(P_j)=P_{j+(10j+1)r\bmod D}.
\]
因 \(10j+1\) 在模 \(D\) 下可逆，每个固定的 \(j\) 都遍历所有格。故
\[
 \boxed{\operatorname{Tr}_{K/L}(P_j)=I_D.} \tag{87.1}
\]
这对只访问一个格的样本也成立。全迹恢复的是共轭轨道，不能当作
十进制轨道覆盖的证据。

### 87.2 加权截断迹的精确误差

将格号改用群坐标 \(g=1+10j\bmod 10D\)，群 \(H=\operatorname{Gal}(K/L)\)
按乘法记。以 \(P_g\) 表示对应投影。令 \(S\subset H\) 为实际访问集，
\(p=|S|\)，取 \(B=\sum_{g\in S}a_gP_g\)，其中 \(a_g\) 为有理概率权重。
允许任意复系数 \(c_h\)，支撑为 \(T\)，设 \(s=|T|\)。则
\[
 Z=\sum_{h\in T}c_h h(B),\qquad
 \boxed{\|I_D-Z\|_F^2=\sum_{u\in H}|1-(c*a)(u)|^2
 \ge D-|TS|\ge D-sp.} \tag{87.2}
\]
这里 \((c*a)(u)=\sum_h c_h a_{h^{-1}u}\)。等式来自投影的 Frobenius
正交性；乘积集外的坐标每个贡献 1。因而相对误差至多 \(\epsilon<1\)
要求 \(sp\ge(1-\epsilon^2)D\)。界可达：取 \(S\) 为子群、\(a\) 均匀，
从不同陪集中各取一个代表组成 \(T\)，令每个 \(c_h=p\)，则误差平方
恰为 \(D-sp\)。这是抽象格集的锐性例子，不主张它来自 π。

### 87.3 缺词时的代价及适用边界

若缺一个 \(k\) 位词，代入 86.1 节的不重叠分块界得
\[
 s\ge (1-\epsilon^2)(1-10^{-k})^{-\lfloor m/k\rfloor}.
\]
固定误差下，共轭数必须随块长指数增长。反之，全覆盖时可取
\(B=I_D/D\)，只用恒等嵌入并乘 \(D\)。所以沿无穷多个尺度存在
\(s=\exp(o(m))\) 的此类逼近，与全覆盖等价，尚未给出独立算术输入。

若另允许 ATG 的可整除误差 \(G\)，(87.2) 不能直接套用。但若最终
\(Z\) 满足 86.4 的二进制分母条件和双误差界，则由
\(\operatorname{rank}Z\le sp\) 和 86.4 的秩下界仍有 \(sp>D/4\)。
这只限制逐个共轭相加的方案，未排除对整批共轭构造联合低成本证书。
特别地，(87.1) 不是 \(AWC\) 的整数解码，也没有证明 π 的任何新覆盖下界。

## 88. 联合共轭的精确成本与主嵌入障碍

本节回答第 87 节留下的三个不同问题：保留所有共轭的联合张量能否
压缩，求和后需要多少个共轭，能否在不同嵌入制造不同的近似秩。
以下证明不依赖 ATG 预印本的正确性。

### 88.1 保留共轭标签：最优相对误差与访问集无关

沿用第 87 节的 \(B,H,P_g\)，补零使 \(a\) 定义在 \(H\) 上。
记 \(v_g=v(s_j)\)，\(P_g=v_gv_g^*\)。把所有共轭堆成三阶张量
\[
 \mathcal T=\sum_{h\in H}e_h\otimes h(B)
 =\sum_{u\in H} b_u\otimes v_u\otimes\overline{v_u},
 \qquad b_u(h)=a_{h^{-1}u}.
\]
对 \(0\le r\le D\)，允许任意复数系数的至多 \(r\) 个简单张量之和，
有精确公式
\[
 \boxed{\min_{\operatorname{rank}_{CP}X\le r}
 \frac{\|\mathcal T-X\|_F^2}{\|\mathcal T\|_F^2}=1-r/D.} \tag{88.1}
\]
证明：以第二个指标为行展平。左侧向量 \(v_u\) 正交归一，右侧向量
\(b_u\otimes\overline{v_u}\) 两两正交且范数均为 \(\|a\|_2\)。
故展平矩阵 \(M\) 满足 \(MM^*=\|a\|_2^2I_D\)。将误差投影到近似
矩阵列空间的正交补，平方范数至少为 \((D-r)\|a\|_2^2\)；保留任意
\(r\) 项即取等号。相同下界适用于此切口容量至多 \(r\) 的网络
（跨切口边维数之积至多 \(r\)，展开边指标即得），也适用于极限。
这不是对所有 ATG 多点谱量的计算，尤其不把 CP 秩等同于其几何成本。

### 88.2 只求逼近单位阵：第 87 节的指数率对每个访问集都精确

固定 \(0<\epsilon<1\)。给定实际访问集 \(S\)，令 \(s_\epsilon\)
为 (87.2) 中使相对误差不超过 \(\epsilon\) 的最小支撑数，允许优化
概率权重。则
\[
 (1-\epsilon^2)D/p\le s_\epsilon
 \le\min\{D,\max(1,\lceil(D/p-1)/\epsilon^2\rceil)\}. \tag{88.2}
\]
左界由 (87.2)。右界取 \(B=p^{-1}\sum_{g\in S}P_g\)，独立均匀抽取
\(h_1,\dots,h_s\in H\)，令 \(Z=(D/s)\sum_i h_i(B)\)。因为
\(\mathbb E[D h_i(B)]=I_D\)，独立中心化项的交叉内积期望为零，故
\[
 D^{-1}\mathbb E\|Z-I_D\|_F^2=(D/p-1)/s.
\]
至少一个样本不超过期望，重复的共轭可合并。另可直接取全迹。
因此对任意实数的规范十进制展开，记 \(h_x=\lim_m m^{-1}\log p_x(m)\)
（由 \(p_x(m+n)\le p_x(m)p_x(n)\) 存在），有
\[
 \boxed{\lim_{m\to\infty}m^{-1}\log s_\epsilon
 =\log 10-h_x.} \tag{88.3}
\]
这不是只对某些子群锐利的下界。即使访问集没有任何群结构，最优指数
仍完全由语言熵决定。这里不允许额外可整除误差，亦未限制乘子高度。

### 88.3 不求和：为什么同一族没有 ATG 所需的嵌入差异

对 \(h\in H\)，取酉矩阵 \(U_h v_g=v_{hg}\)。对任意有理系数的
\(T=\sum_g d_gP_g\) 都有 \(h(T)=U_hTU_h^*\)。所以各相对嵌入的
奇异值完全相同。事实上绝对嵌入也如此：对应模 \(10D\) 的任意单位
\(b\)，各向量改为频率 \(bg/(10D)\) 的 Fourier 列；两列的频率差
是非整数的 \(1/D\) 的整数倍，仍为正交基。故任一绝对嵌入
\(\sigma\) 都有
\[
 \|\sigma(T)-I_D\|_F=\|T-I_D\|_F.
\]
若主嵌入误差至多 \(\delta\sqrt D\)，且另一嵌入能被秩 \(r\) 矩阵以
\(\eta\sqrt D\) 误差逼近，则由三角不等式与单位阵的核空间界，
\[
 \boxed{r\ge[1-(\delta+\eta)^2]D.} \tag{88.4}
\]
更一般地，任意有理系数表达式只要在同时酉共轭下协变，结论不变；
这包括对多组此类投影的矩阵加乘和存在时的求逆。外加不随基变换的
坐标选择器、非有理系数或非协变操作时，不能直接引用此结论。

对照 ATG 原文 `Diophantine approximation and the field trace`：
其主嵌入近目标与选定嵌入有低成本逼近是要先验证的输入，不是域迹
自动产生的输出。这里即使允许每个嵌入独立选择最佳低秩矩阵，也没有
相对主嵌入的奇异值优势。且第 87 节的 \(B\) 本身迹为 1，距 \(I_D\)
至少为 \((D-1)/\sqrt D\)，不能直接充当主嵌入的近似。

**结论范围。** 第 87 节的圆分格模型中，联合保留标签的相对秩成本
不区分单格与全覆盖；丢弃标签后的最优稀疏求和指数恰是原问题的熵亏损；
有理协变构造又无法制造嵌入间的秩差。这三个结论没有使用 π 的特殊
算术性质，不能据此断言 π 全覆盖，也不能据此排除其他 ATG 构造。

## 89. 代数权重能制造嵌入差异，但精度有代价

### 89.1 在原圆分域内显式制造秩差

由于 \(K\) 含 \(\zeta_5\)，它含实二次子域 \(\mathbb Q(\sqrt5)\)
（\(1+2(\zeta_5+\zeta_5^{-1})=\sqrt5\)）。令
\[
 u=(3+\sqrt5)/2,\quad q_n=u^n+u^{-n},\quad
 \alpha_n=u^n/q_n,\quad e_n=1-\alpha_n=u^{-n}/q_n.
\]
由 \(q_0=2,q_1=3,q_{n+2}=3q_{n+1}-q_n\)，分母 \(q_n\) 是整数。
对 \(n\ge1\)，有 \(q_n^{-2}<e_n<2q_n^{-2}\)，因为
\(e_n q_n^2=1+u^{-2n}\)。在恰好一半的绝对嵌入下 \(u\) 变为
\(u^{-1}\)，故 \(\alpha_n\) 变为 \(e_n\)。这是绝对嵌入之间的差异，
第 87 节固定 \(L\) 的相对嵌入不会改变 \(\sqrt5\)。

设 \(P_S=\sum_{g\in S}P_g\)，构造
\[
 T_n=P_S+\alpha_n(I_D-P_S).
\]
主嵌入下 \(\|T_n-I_D\|_F=e_n\sqrt{D-p}\)；在改变 \(\sqrt5\)
的嵌入下 \(\|\sigma(T_n)-\sigma(P_S)\|_F=e_n\sqrt{D-p}\)。
后者的比较矩阵秩恰为 \(p\)。各嵌入的算子范数均至多 1，
\(Dq_n T_n\) 逐项为代数整数。这里显式使用了目标 \(I_D\)，
所以只证明两种逼近可以共存，不是从轨道解码出了目标。

### 89.2 任意代数矩阵的分母与精度不等式

设 \(T\in K^{D\times D}\) 的秩为 \(R>r\ge0\)，\(Q\) 为正整数，
\(QT\) 逐项为代数整数，所有绝对嵌入的算子范数至多 \(M\ge1\)。
若占比 \(\rho>0\) 的嵌入能以 Frobenius 误差 \(\eta\sqrt D\)
逼近秩至多 \(r\) 的矩阵，则
\[
 \boxed{\eta\ge
 \sqrt{\frac{R-r}{D}}\ M\,(QM)^{-R/[\rho(R-r)]}.} \tag{89.1}
\]
若主嵌入距单位阵的 Frobenius 误差为 \(\delta\sqrt D\)，还可用
\(R\ge(1-\delta^2)D\)，因为在核空间上误差就是单位阵。

证明：固定一个非零 \(R\) 阶子式 \(\Delta\)。代数整数
\(Q^R\Delta\) 的绝对范数至少为 1。任一嵌入下该子式的绝对值不超过
前 \(R\) 个奇异值的乘积（取 \(R\) 次外幂的一个矩阵元），故至多
\(M^R\)。在选定嵌入下，后 \(R-r\) 个非零奇异值的平方和至多
\(\eta^2D\)：把误差投影到近似矩阵列空间的正交补，去掉的能量至多为
前 \(r\) 个奇异值平方和。由均方不等式，子式上界改进为
\(M^r(\eta\sqrt{D/(R-r)})^{R-r}\)。乘遍嵌入，取次数方根，得
\[
 1\le (QM)^R
 \left(\frac{\eta}{M}\sqrt{\frac{D}{R-r}}\right)^{\rho(R-r)}.
\]
这就给出 (89.1)，没有使用预印本的转移定理。

### 89.3 精度指数的锐性与结论

在一般矩阵类取 \(T=\alpha_n I_D\)，则 \(R=D,r=0,M=1,Q=q_n\)，
\(\rho=1/2\)。下界为 \(q_n^{-2}\)，实际 \(\eta=e_n\)，二者之比
趋于 1。故仅凭这些参数不能统一改善这一特例的分母指数。
这不是声称 \(P_S\) 例子的分母也最优。

对原问题，若要由缺词推出矛盾，需要从 π 独立构造一个违反 (89.1)
的条件性对象，或利用该界未编码的额外结构。单有“主嵌入近单位阵、
一半嵌入近低秩、误差指数小”不够：上例对任意非空访问集都成立，
且误差随 \(n\) 指数缩小的同时分母也指数增长。

## 90. π 的双侧 Ridout 新输入与缺词的直接反例

### 90.1 2026 年 12 月的算术进展

Yin-Kai Yu 的预印本 *Ridout's theorem for π*（2026-12-07，
[arXiv:2612.11441](https://arxiv.org/abs/2612.11441)，
[作者的 Lean 工程](https://github.com/YinkaiYu/pi-ridout-theorem)）
定理 1.1 给出如下输入。令 \(s_P(a)=\prod_{\ell\in P}\ell^{v_\ell(a)}\)。
对每对有限素数集 \(P,D\) 及每个 \(\varepsilon>0\)，充分大的
正整数 \(q\) 和所有非零整数 \(a\) 满足
\[
 |x-a/q|>s_P(|a|)s_D(q)q^{-2-\varepsilon},\qquad x=\pi. \tag{90.1}
\]
允许集合相交和分数未约分。本节的 \(D\) 是素数集，不是矩阵维数。
其定理 1.3 推出 \(\limsup p_\pi(k)/k\ge2\)，是渐近子序列结论，
不能代入 \(k=10\)。这里引用预印本，未在本地重放 Lean。

另一个直接推论是，对固定 \(C,\delta>0\)，充分大的 \(k\) 下，
任意 \(0\le i<j\le Ck\) 且 \(j-i\le(1-\delta)k\) 都满足
\[
 \|(10^j-10^i)\pi\|>10^{-k}.
\]
确实取 \(q=10^i(10^{j-i}-1)\)，\(D=\{2,5\}\)，\(P=\varnothing\)，
用最近整数为分子，得到 \( \|q\pi\|>10^{i-j-\varepsilon j}\)，
选 \(\varepsilon C<\delta\) 即可；有限个小 \(q\) 由无理性处理。
这限制了近邻碰撞，但没有迫使轨道接近指定目标。

该文定理 1.6 的例子会实现所有不变数字分布，特别是均匀分布作子列
极限，故仍包含所有有限词。要回答本项目的覆盖问题，须另造缺词例子。
下面沿用其第 6.4 节的有理中心分离思想，改用粗分档及逐位避让。

### 90.2 任意接近线性复杂度的双侧 Ridout 反例

**命题。** 对任意非降函数 \(f:\mathbb N\to[1,\infty)\)，
\(f(n)\to\infty\)，存在不可数多个超越数 \(x\in(0,1)\)，对全部
\(P,D,\varepsilon\) 满足 (90.1)，而且十进制只用 0、1，满足
\[
 p_x(n)=O(n f(n)),\qquad h_x=0.
\]
因此即使给定任意发散的 \(g(n)\)，也不能仅由这些不等式推出
\(p_x(n)\ge n g(n)\) 对无穷多个 \(n\) 成立（取趋于无穷的非降
下包络的平方根作为 \(f\)）。并未断言可以取有界的 \(f\)。

**第一步：可选位置。** 在小数位编号区间 \([2^j,2^{j+1})\)
取 \(m_j=\min(\lfloor2^{j/2}\rfloor,\lfloor f(2^{\lfloor j/2\rfloor})\rfloor)\)
个位置 \(2^j+\lfloor t2^j/m_j\rfloor,\ 0\le t<m_j\)。
这些位置任选 0 或 1，其余全填 0。因 \(m_j\to\infty\)，对任意固定
\(0<c<d\)，区间 \([cU,dU]\) 内的可选位置数随 \(U\to\infty\)
趋于无穷：相交的各段最大间隔均为 \(o(U)\)，跨段也一样。

段内以及到下一段首位的间隔至少为 \(\lfloor2^j/m_j\rfloor\)。
若 \(2^j\ge4n f(n)\)，则 \(2^j\le n^2\) 时 \(m_j\le f(n)\)，
而 \(2^j>n^2\) 时 \(2^j/m_j\ge2^{j/2}>n\)。故从第一个满足
该阈值的段开始，每个 \(n\) 位窗至多一位为 1，之前只有
\(O(n f(n))\) 个起点。相同论证单用 \(2^j>n^2\) 又给出
\(p_x(n)=O(n^2)\)，故熵为零。

**第二步：每个大尺度只需有限种避让任务。** 固定 \(P,D\) 和
\(\varepsilon=1/l,\ l\ge1\)。令 \(U=2^j\)，考察
\(U\le\log_{10}q<2U\)。只考虑 \(|a|\le2q\)：若违反 (90.1)，
则 \(|x-a/q|\le |a|q^{-1-\varepsilon}\)，对 \(x\in[0,1]\)
和充分大的 \(q\) 必有此限制。以下对数均以 10 为底。

取 \(t=|P|+|D|\)，\(\gamma=\varepsilon/[4(t+2)]\)。将
\(\log q/U\) 和分子、分母上对应的 \(t\) 个量
\(v_\ell(\cdot)\log\ell/U\) 分别按宽 \(\gamma\) 向下分档。
各量都在 \([0,3]\)，故档数组合与 \(j\) 无关且有限。记分母对数档
下端为 \(b\)，所有赋值档下端之和为 \(A\)。同档两个不同中心的
交叉差整数 \(aq'-a'q\) 被分子公共素数幂与分母公共素数幂的乘积
整除，即使两组素数相交也成立。该乘积至少 \(10^{AU}\)，故间距至少
\[
 10^{-wU},\qquad w=2(b+\gamma)-A.
\]
滞留至任意大尺度的非空档满足 \(w\ge0\)，因为
\(AU\le\log(|a|q)\le2(b+\gamma)U+\log 2\)。
同档坏区间半径至多
\[
 10^{(A+t\gamma-2b-\varepsilon)U}
 =10^{-(w+3\varepsilon/4)U}.
\]

**第三步：一位避开整档。** 为该档选一个尚未决定的可选位置
\[
 (w+\varepsilon/4)U\le N\le(w+\varepsilon/2)U.
\]
到决定第 \(N\) 位时，前缀区间长 \(10^{1-N}\)，加上两侧坏半径仍
小于中心最小间距，故至多涉及一个不同的有理中心。所有同中心坏区间
都包含在上述统一半径内。填 0 和填 1 的两类可能最终值间距至少
\((8/9)10^{-N}\)，大于两倍坏半径；至少一个选择可永久避开整档。

**第四步：同时安排全部任务。** 对每个固定的三元组和档，记上面
位置区间为 \([c2^j,d2^j]\)。再按 \(j\bmod L\) 拆分，取
\(2^L>d/c\)，使同一子任务的各位置区间互不相交。将可数多个
子任务依次编号 \(i=1,2,\dots\)。将全部可选位置从 1 起顺序编号，
编号的 2-adic 赋值为 \(i\) 的位置专给子任务 \(i\)。每类在编号中
有固定周期 \(2^{i+1}\)，由第一步，每个子任务在其所有充分大的
区间中必有专属位置。各区间只用一个，有限个未安排的早期尺度不影响
渐近断言。按位递增执行，奇数编号仍完全自由。于是有连续统多个
展开满足全部任务；去掉可数多个代数数，仍有连续统多个超越数。
取 \(1/l\le\varepsilon\) 即覆盖任意正指数。证毕。

**与第 88 节合并。** 对这些例子，(88.3) 左端达到最大值
\(\log10\)，而所需的 π 结论是 0。故即使把 (90.1) 的全部算术信息
与第 86 至 89 节对任意轨道成立的界同时使用，也不能迫使任何正的
十进制语言熵。该反例不否定 π 的覆盖性，也不限制 Yu 证明过程中
未被 (90.1) 保留下来的 π 专属结构。

### 90.3 加上任意长的 π 前缀、可计算性及相位代数独立性

给定任意 \(L\)，先照写 π 的整数部分和小数前 \(L\) 位，此后仍按
90.2 节的绝对位置构造，仅跳过前 \(L\) 位涉及的任务。此时
\(3<x<4\)，将 \(|a|\le2q\) 改为 \(|a|\le8q\)，分档坐标仍在
\([0,3]\)，\(w\ge0\) 的论证将 \(\log 2\) 改为 \(\log 8\)。
每档仅丢掉有限多个尺度。复杂度至多多计 \(L\) 个起点，所有
不在该前缀内出现且末位为 2 的词均缺失。若前缀本来就漏了某个
指定词，可以将尾部的二元字母表选成避开该词末位的两个相邻数字
（0、1 或 2、3），连跨界出现也被排除。

取可计算的 \(f\)，例如 \(f(n)=1+\lfloor\log_2 n\rfloor\)。
上述过程甚至可在剩余自由位上同时保证
\[
 \operatorname{trdeg}_{\mathbb Q}\mathbb Q(x,e^{2\pi i x})=2.
\]
这里指数中的 π 仍是圆周率。枚举非零整数二元多项式 \(F_i\)，依次
排除 \(F_i(x,e^{2\pi i x})=0\)。每个整函数
\(z\mapsto F_i(z,e^{2\pi i z})\) 都非恒零：写成关于第二变量的
多项式，在 \(z=iy,\ y\to+\infty\) 处除去最低次非零指数因子，
剩下一个非零多项式加指数衰减项。故在 \([3,4]\) 上仅有有限个零点。

为明确有效性，枚举所有有理分档参数对应的任务（包括空档，取
\(w\ge0\)），而不判定哪个档会无穷次出现。区间端点均为有理数，
有限分档比较可通过整数幂完成。每次遇到专属位置，只在它是该区间
内首个专属位置且两条间距检验成立时执行；可以用更严格的有理指数
条件 \(N-wU\ge2,\ (w+3\varepsilon/4)U-N\ge2\)。给定位置只需
检查所属子任务的有限个可能尺度，候选有理中心可穷举。若两位都
安全则固定选较小者。这给出可逐层生成、有无限次自由分叉的树。

在当前前缀之下，逐层搜索合法子前缀，使其整个闭十进制区间上
\(|F_i(z,e^{2\pi i z})|>0\)（此处 \(z\) 为实数）。例如用中点值的
认证下界减去区间半径乘导数上界；中点指数是单位根，导数上界由
系数逐项取绝对值、\(|z|\le4,\ 2\pi<7\) 得到。每层只用有限精度，
随层深提高。当前前缀仍有不可数多个延拓，不可能全落入有限零集，
故搜索必停。每轮至少延长一位，即得可计算的极限数。这个构造没有
可行时间复杂度保证。

因此，任意有限的 π 前缀、可计算性、双侧 Ridout 界和基础相位的
代数独立性这四项合在一起，仍兼容零语言熵。没有假设或证明 π
本身与 \(e^{2i\pi^2}\) 代数独立；这里排除的是仅靠这一性质补足
上述输入的推理，不是把反例当作 π。

## 91. 插值的临界值与 π 的连续块 Hankel 秩

### 91.1 直接使用十进制截断为什么不够

沿用第 90 节所引 Yu 预印本的 (2.5)、(2.6)、(4.1)、(4.2)。
解析侧将插值中心从 \(2ij p/q\) 平移到 \(2ij\pi\)，主要输入为
\(|\pi-p/q|\le q^{-\nu}\)；算术侧提取分子分母在固定素数集上的
对数权重 \(\tau\)。对 \(q=10^n,\ p=\lfloor q\pi\rfloor\)，(90.1)
与截断误差上界一起给出
\[
 -\log_q|\pi-p/q|\to1,\qquad \log_q s_P(p)\to0
\]
（固定 \(P\)，取 \(D=\{2,5\}\)）。故总指数趋于 \(1+1=2\)。
即使赋值区间零宽、忽略全部误差，原文第 4 节的充分条件也要求
\(G=2a-\theta-1>0\)，而 \(a=A(1-\eta)\le A,\ A^2<\theta\)
给出 \(G<-(1-A)^2\)。这里审计的是原参数选择，不是所有插值法。

### 91.2 任意块长下，局部 Hankel 矩阵的有理秩一致地渐近满秩

小数位从 0 编号。令 \(B=10^t,\ t\ge1\)，\(W_j\) 为从
\(s+jt\) 起的 \(t\) 位十进制块的整数值。定义
\[
 H_n(s,t)=(W_{i+j})_{0\le i,j<n}.
\]
**推论（以 Yu 定理 1.1 为输入）。** 对任意固定 \(C>0\)，
\[
 \boxed{\lim_{n\to\infty}\ \inf_{\substack{t\ge1\\0\le s\le Cnt}}
 \frac{\operatorname{rank}_{\mathbb Q}H_n(s,t)}n=1.} \tag{91.1}
\]
这里 \(s,t\) 为整数，块长可以随 \(n\) 任意增长。结论并非每个行列式非零。

**证明。** 假设沿某个序列 \(n\to\infty\) 有秩 \(r\le(1-\delta)n\)，
固定 \(0<\delta<1\)。保留前 \(d=\lfloor(1-\delta/2)n\rfloor\) 列。
取这些列中对应的一个行空间基（即截短后矩阵的极大无关行组），
其行数至多 \(r\)。令 \(L=(2nB)^{\lceil4/\delta\rceil}\)。
将 \(\{0,\ldots,L-1\}^d\) 映到与这些基行的内积向量，像至多
\((2nBL)^r\) 种。充分大时 \(d-r\ge\delta n/3\)，所以
\(L^d>(2nBL)^r\)。两原像作差，得到非零整数多项式
\(P(X)=\sum_{j<d}c_jX^j\)，高度小于 \(L\)，且
\[
 \sum_j c_jW_{i+j}=0\qquad(0\le i<n). \tag{91.2}
\]

**去除基数根。** 若 \(P=(X-B)R\)，则 \(R\) 为整数多项式，
\(\|R\|_\infty\le\|P\|_\infty/(B-1)\)（此处范数为最大系数绝对值，
比较 \(R\) 最大系数所在次的乘积系数）。写
\(y_i=\sum_j [X^j]R\, W_{i+j}\)，则 \(y_{i+1}=By_i\) 对 \(0\le i<n\)
成立。因 \(|y_n|\le nBL<B^n\) 对充分大 \(n\) 一致成立，且
\(y_0\in\mathbb Z\)，必有 \(y_0=\cdots=y_n=0\)。故可反复除根而
不损失任何一行。以下仍记所得多项式为 \(P\)，此时 \(P(B)\ne0\)。

**回到有理逼近。** 写 \(x_j=\{10^sB^j\pi\}\)。用 (91.2) 消掉
每个 \(x_j\) 的前 \(n\) 个块，得
\[
 q=10^s|P(B)|,\qquad
 \|q\pi\|\le\left|\sum_jc_jx_j\right|\le nLB^{-n},
 \qquad |P(B)|\le nLB^{d-1}.
\]
右端误差趋零，由无理性 \(q\to\infty\)。取 \(P\) 所对应的素数集
为空集（不使用分子整除），分母素数集为 \(\{2,5\}\)，(90.1) 给出
\[
 nLB^{-n}\ge\|q\pi\|>10^s q^{-1-\varepsilon}
 \ge B^{-\varepsilon Cn}(nLB^{d-1})^{-1-\varepsilon}.
\]
因 \(\log_B(nL)=O_\delta(1+\log n)=o(n)\) 一致成立，取对数得到
\[
 1\le 1-\delta/2+\varepsilon(C+1)+o(1),
\]
选 \(\varepsilon<\delta/[4(C+1)]\) 即矛盾。证毕。

### 91.3 更直接的矩阵含义与限制

上述证明实际表明，对任意固定 \(\delta>0\)（小于 1），前
\(\lfloor(1-\delta)n\rfloor\) 列间不存在非零整系数关系满足
\(\log_B\max_j|c_j|=o(n)\)，即使关系并非由抽屉原理产生。
此外若把矩阵改动 \(e\) 个单元降至秩 \(r'\)，则
\(e+r'\ge n-o(n)\)，因为每个单元改动的秩至多为 1。

但 \(H_n\) 的秩只区分长窗口所张成的线性空间，不能直接计数单块取值。
第 90 节只含 0、1 的数也满足本证明使用的全部假设；取 \(t=1\)
便得到只有两种矩阵元却渐近满秩的同类实例。因而这与第 86 节
按十进制格计数的 Fourier 有效秩是两种不同性质。

## 92. 缺词的非线性约束：位置权重的有理秩

### 92.1 从逐位多项式到有限进位

对无理数 \(x\) 及块长 \(k\ge1\)，设 \(B=10^k\)，
\(\{x\}=\sum_{n\ge1}d_nB^{-n}\)，即从小数首位开始不重叠分块。
以下是实数的有理线性秩，不是第 91 节有理矩阵的秩。定义
\[
 U_a=\sum_{d_n=a} B^{-n},\quad
 M_j=\sum_{n\ge1}d_n^j B^{-n}=\sum_{a=0}^{B-1}a^j U_a
 \quad (0\le a,j<B;\ 0^0=1).
\]
特别地 \(\sum_a U_a=M_0=1/(B-1)\)，\(M_1=\{x\}\)。
Vandermonde 矩阵可逆，故两族的有理秩相等，记为 \(r_k(x)\)。
若 \(a\) 缺失，则 \(U_a=0\)，等价于把
\(\prod_{b\ne a}(X-b)/(a-b)\) 的各次系数与 \(M_j\) 做内积得到 0。

**有限进位引理。** 设 \(c_a\) 为整数，\(Y=\sum_a c_a U_a\)。
若 \(Y\) 为有理数，取 \(q\ge1\) 使 \(qY\) 为整数，则
\[
 z_n=q\sum_{i\ge1} c_{d_{n+i}}B^{-i}\in\mathbb Z,\quad
 z_{n+1}=Bz_n-qc_{d_{n+1}},\quad
 |z_n|\le q\max_a|c_a|/(B-1).
\]
这是从 \(z_0=qY\) 归纳得到的。反之任何满足该递推的有界整数状态
都给出 \(qY=z_0\)，只需除以 \(B^n\) 后求和。对一般非线性
系数表，消去所有尾项后剩下的是这个有限状态条件。

### 92.2 全覆盖当且仅当每个块长都有满有理秩

\[
 \boxed{\forall m,\ p_x(m)=10^m\quad\Longleftrightarrow\quad
 \forall k,\ r_k(x)=10^k.} \tag{92.1}
\]
右推左由缺词导致 \(U_a=0\)。反过来，若十进制包含全部词，
则任意有限块串也必在对齐的块边界出现：把其十进制串 \(w\)
写成 \(k\) 份副本，中间各插一个 0，相邻副本起点相差
\(|w|+1\equiv1\bmod k\)，故至少一份对齐。

假设有非平凡有理关系，清分母后 \(\sum c_aU_a=0\)。
非零常数表不可能给出 0。取 \(c_a\ne c_b\)，对每个 \(m\) 考察
全部 \(2^m\) 个由 \(a,b\) 组成的对齐块串。沿一个这样的串，
起止状态决定 \(\sum_{j=1}^m c_{d_{n+j}}B^{m-j}\)。减去常数表
\(c_a\) 的贡献再除以 \(c_b-c_a\)，得到由 0、1 组成的 \(B\) 进制
整数，唯一确定该串。有限状态对无法容纳任意大的 \(2^m\)，矛盾。
注意固定 \(k\) 只出现过全部单块并不保证该尺度满秩。

### 92.3 定量形式：秩的指数增长率精确等于语言熵

记 \(h_x=\lim_{m\to\infty}\log p_x(m)/m\)。有
\[
 \boxed{\exp(k h_x)\le r_k(x)\le p_x(k),\qquad
 \lim_{k\to\infty}\frac{\log r_k(x)}k=h_x.} \tag{92.2}
\]
右侧不等式因未出现的块贡献零。固定 \(k\)，写 \(r=r_k(x)\)，令
\[
 \Lambda=\{c\in\mathbb Z^B:\sum c_aU_a\in\mathbb Q\}.
\]
由于 \(\sum U_a=1/(B-1)\)，取值空间模掉有理数后维数为 \(r-1\)，
故格秩为 \(B-r+1\)。取其整基作为矩阵 \(C\) 的行。格是饱和的：
若 \(tc\in\Lambda\) 且整数 \(t\ne0\)，则 \(c\in\Lambda\)。因此商群
无挠且有限生成，为自由阿贝尔群，整基可补成幺模矩阵。故 \(C\)
模 2 仍有行秩 \(B-r+1\)。特别地，至少有 \(B-r+1\) 个不同的
模 2 列值，每类至多含 \(r\) 个字母。

取正整数 \(q\) 清掉 \(CU\) 的分母。将引理同时用于所有行，得到
有限个整数向量状态 \(z_n\)，满足
\[
 z_{n+1}=Bz_n-q C_{d_{n+1}},
\]
其中 \(C_a\) 表示第 \(a\) 列。若 \(q\) 为偶数，不能直接模 2
消去 \(q\)。写 \(q=2^v q'\)，由递推知 \(n\ge v\) 后每个状态
均逐项被 \(2^v\) 整除。此后除以 \(2^v\) 即可使用奇数 \(q'\)。
从末状态反推时，模 2 便确定前一字母的列类；每选一个字母，
前一状态由递推唯一确定。故若状态数为 \(K\)，长度 \(m\) 的对齐
块串数至多 \(v+Kr^m\)，其中 \(v\) 吸收最初的起点。

每个任意起点的 \(km\) 位串都由一个偏移量和 \(m+1\) 个对齐块决定，
故 \(p_x(km)\le k(v+Kr^{m+1})\)。固定 \(k\)，先令 \(m\to\infty\)
即得 \(kh_x\le\log r\)。再令 \(k\to\infty\)，由两侧夹逼得 (92.2)。
此证明不要求 \(K\) 随 \(k\) 一致有界，也不给出其有效上界。

### 92.4 逐块非线性函数的统一代数消去判别

固定 \(B\)，任给实系数表 \(c_0,\ldots,c_{B-1}\)，在无理数
\(0<x<1\) 上写 \(F_c(x)=\sum_{n\ge1}c_{d_n}B^{-n}\)。
若存在非零实多项式 \(P(X,Y)\)，使 \(P(x,F_c(x))=0\)
在某个非空开区间内的所有无理数上成立，则必有
\[
 \boxed{c_a=\alpha a+\beta,\quad F_c(x)=\alpha x+\beta/(B-1).}
 \tag{92.3}
\]
这里开区间取在 \((0,1)\) 中。反向显然成立。

证明：该区间包含一个完整的有限前缀柱。固定此前缀，去掉它相当于
对横、纵坐标同时作平移和相同倍数的缩放，故可换成全区间上的非零
多项式关系。取总次数最低的关系 \(P\)。固定首位 \(a\) 得
\(P((X+a)/B,(Y+c_a)/B)\) 仍为关系。乘以 \(B^{\deg P}\) 后最高
次齐次部分不变，减去 \(P\) 只能为零多项式，否则违反最低性。
对不同首位比较得到
\[
 P(X+a-b,Y+c_a-c_b)=P(X,Y).
\]
多项式沿一个方向有非零周期便沿整条方向恒定（限制到直线后有无限
多个等值点）。若点 \((a,c_a)\) 不共线，则有两个独立方向，迫使
\(P\) 为常数，矛盾。

例如 \(M_2\) 与任意单个位置权重 \(U_a\) 都不可能由这种统一代数
公式求出。结论只针对区间恒等式，不排除在 π 这个特定输入发生关系。

### 92.5 固定尺度反例及 π 的下一道门槛

给定任意 \(k\)，先写一遍全部 \(B\) 个对齐块，再接只含块 0、1 的
非最终周期尾部（例如尾部在平方序号处取 1，其他取 0）。所有块
都已出现，但 \(U_2,\ldots,U_{B-1}\) 为有理数，\(U_0+U_1\) 有理，
\(M_1\) 无理，故 \(r_k=2\)。这也说明有限前缀不能证明满秩。

对 π，若能沿无穷多个 \(k\) 证明
\(\dim_{\mathbb Q}\langle M_0,\ldots,M_{10^k-1}\rangle
\ge 10^k\exp(-o(k))\)，(92.2) 即给出全覆盖。这里不要求各矩
代数独立。但第 90 节的反例满足同一双侧 Ridout 界且 \(r_k=O(k^2)\)，
第 91 节的线性秩不能替代它。(92.3) 则说明直接用仅依赖十进制
递推的统一代数消元无法把非线性矩还原为 π 的幂。

## 93. 所有块长同时最小秩：双侧逼近界究竟能推出多少

### 93.1 反例的量词从单个尺度加强到所有尺度

第 92 节的 \(r_k(x)\) 对无理数至少是 2，因为包含 \(M_0,M_1\)。
改变有限前缀也不影响它：逐个 \(U_a\) 只会增加有理数，而改变前后
的张成空间都含 \(\mathbb Q\)。下面构造**同一个** \(x\)，使
\[
 \boxed{ r_k(\{10^s x\})=2\quad(k\ge1,\ s\ge0). } \tag{93.1}
\]
它仍可与 π 共享任意预先给定的有限前缀，满足 (90.1) 的全部双侧
不等式，并且可计算、与 \(e^{2\pi i x}\) 代数独立。

只改动第 90 节的可选位置。小数位从 1 编号，在 \([2^j,2^{j+1})\)
令 \(L_j\) 是不超过 \(2^{j/4}\) 的最大阶乘，令
\(m_j=2^{\lfloor j/2\rfloor}\)。对 \(0\le a<m_j\)，将
\[
 2^j+a\,2^j/m_j
\]
向上舍入到最近的 \(L_j\) 的倍数。舍入量小于 \(2^{j/4}\)，
原步长至少 \(2^{j/2}\)，故位置仍在本段、互不相同；段内及跨段间距
趋于无穷且为 \(O(2^{j/2})\)。因而每个固定 \(0<c<d\) 的
\([cU,dU]\) 仍含趋于无穷多个可选位置。第 90.2 节第二至四步只用到
这一性质，90.3 节的有效选位及排除代数关系也照用。前缀之后，
非可选位填 0，可选位填 0 或 1。

对任意固定 \(k\)，从某段起 \(k!\le 2^{j/4}\)，故以后每个可选
位置都被 \(k\) 整除。于是从任意固定偏移 \(s\) 开始对齐的 \(k\)
位块，最终只能为 0 或 \(b=10^{s\bmod k}\)：同一块里至多有一位 1，
且它右侧的位数恰为 \(s\bmod k\)。这两种块都必须出现无穷次，
否则最终周期。其余 \(U_a\) 均为有理数，而 \(U_0+U_b\) 为有理数，
故 (93.1) 成立。开始退化的阈值依赖于 \(k\)，不可交换量词。

### 93.2 任意有限窗口的联合张成空间也只有二维

令 \(d_i\) 为上述 \(x\) 的小数位，固定窗口长 \(w\ge1\)、步长
\(k\ge1\)、偏移 \(s\ge0\)，允许窗口重叠或跳过部分位。任取
\(F:\{0,\ldots,9\}^w\to\mathbb Q\)，定义
\[
 Y_{s,k,w,F}=\sum_{n\ge0}10^{-kn}F(d_{s+kn+1},\ldots,d_{s+kn+w}).
\]
在充分靠后的窗口中至多一位非零，故 \(F\) 在这些输入上恰等于
\(F(0)+\sum_{i=1}^w(F(e_i)-F(0))d_{s+kn+i}\)，其中 \(e_i\)
为第 \(i\) 位为 1 的单位向量。若 \(k\nmid s+i\)，对应位置子列
最终为零；若 \(k\mid s+i\)，则
\[
 \sum_{n\ge0}10^{-kn}d_{s+kn+i}=10^{s+i}x+\text{有理数},
\]
因为该等差数列外只有有限个非零位。常数项求和为有理数。因此
\[
 \boxed{\operatorname{span}_{\mathbb Q}\{Y_{s,k,w,F}\}
 =\mathbb Q+\mathbb Q x.} \tag{93.2}
\]
反向包含由常数函数和逐位取值函数得到。特别地，连同时使用所有
重叠数字多项式都不能仅从 (90.1) 推出第三个线性无关量。

### 93.3 能对 π 推出的分母下界

记 \(B=10^k\)，仍取从首位开始的对齐块。给定至多两个块值的集合
\(A\)，设 \(J_k(A)\) 为最后一个取值不在 \(A\) 的块号（从 1 起，
无限次时为无穷，从不出现时为 0）。由 Yu 定理 1.4，对每个固定
整数 \(m\ge0\)，当 \(k\) 充分大时，从偏移 \(mk\) 开始的 15 个块
至少含三种值。因此
\[
 \min_{|A|\le2}J_k(A)\longrightarrow\infty.
\]
若 \(J=J_k(A)<\infty\) 且 \(J>0\)，则例外位置权重
\[
 E_k(A)=\sum_{a\notin A}U_a=\sum_{n:\,d_n^{(k)}\notin A} B^{-n}
\]
的最简分母**恰好**为 \(B^J\)：乘以 \(B^J\) 得到的整数模 \(B\)
为 1，这里 \(d_n^{(k)}\) 表示块值。故在任何最终只剩两种块的
尺度子序列上，例外权重分母超过 \(B\) 的任意固定次幂。
此下界不涵盖无限但周期出现的例外，也不把秩 2 等同于最终两种块。

**结论。** 第 91 节的 Hankel 渐近满秩和 (93.1) 可在同一数上共存。
对第 92 节目标，双侧 Ridout 界能统一保证的最小秩精确为 2；
仅靠它无法证明 π 的 \(r_k\) 无界。这里没有得到 π 本身的秩上界。

### 93.4 不要求最终只有两种块：秩 2 时的系数高度

若 \(r_k(\pi)=2\)，则每个 \(U_a\) 都在
\(\mathbb Q+\mathbb Q\pi\) 中。定义 \(H_a\) 为表示
\(q_a U_a=p_a+v_a\pi\) 的最小正整数 \(q_a\) 与 \(|p_a|,|v_a|\)
三者的最大值（系数均为整数）。对任意固定 \(\varepsilon>0\)，若
字母 \(a\) 在第 \(m_a\) 块首次出现，则
\[
 \boxed{H_a^{2+\varepsilon}\gg_\varepsilon B^{m_a}.} \tag{93.3}
\]
事实上 \(0<U_a\le2B^{-m_a}\)。若 \(v_a=0\)，则 \(q_aU_a\)
是正整数。否则由 (90.1) 的空素数集情形及有限个小分母的无理性，
\(2H_a B^{-m_a}\ge|q_aU_a|\ge\|v_a\pi\|
\gg_\varepsilon H_a^{-1-\varepsilon}\)。这也适用于单个有如此表示的
字母，不要求其他字母有表示。由 15 块定理，至少有一种块的首次出现
位置不小于 3，故沿秩 2 尺度 \(\max_a H_a\ge B^{3/2-o(1)}\)。
这是条件命题，不主张有无穷多秩 2 尺度。

还能控制后续的空窗。以下只论证一个必要条件。

假设所有高度都不超过 \(B^C\)，其中 \(C\ge1\) 固定。对某个在
前 \(N\) 块内只于位置集合 \(I\) 出现的字母，记 \(j=\max(I\cup\{0\})\)。
取 \(T=\sum_{i\in I} B^{-i}\)，则
\[
 |p_a+v_a\pi-q_aT|\le2 B^{C-N-1}.
\]
若 \(v_a\ne0\)，乘 \(B^j\) 后取分母 \(Q=B^j|v_a|\)，由 (90.1)
（取 \(\varepsilon=1/10\)，分母素数集为 \(\{2,5\}\)），
\[
 2B^{j+C-N-1}\ \ge\ \|Q\pi\|\ \gg\
 B^{-j/10-11C/10}.
\]
有限小分母可由无理性统一吸收。因而对于充分大的 \(k\)，若
\(N>1.1j+2.1C\)，必有 \(v_a=0\)；此时整数性又迫使 \(U_a=T\)，
故该字母不再出现。

上述间隙估计本身不能保证足够大的空窗，尤其未排除三个或更多字母
以有界间隔交错出现的情形。故不能把 93.3 节的超多项式分母结论
直接推广到一般秩 2 表示。

## 94. 跨块长碰撞分离：几乎所有尺度上的系数高度

### 94.1 把起点与位移分开计数

小数从 0 编号，写 \(d[u,u+k)\) 为 π 的长度 \(k\) 十进制串。
固定实数 \(C>0\)。用第 90.1 节的近邻分离结论（即 Yu
[预印本](https://arxiv.org/abs/2612.11441) 第 5.2 节的输入），
可得以下尺度计数。所有阈值均可依赖 \(C\)，不宣称有效。

令 \(D_C(N)\) 为所有正整数位移 \(t\)，使得存在整数 \(u\ge0\)
满足 \(u+t\le CN\) 且
\[
 d[u,u+N)=d[u+t,u+t+N).
\]
则对充分大的 \(N\)，有
\[
 \boxed{|D_C(N)|\le(\lfloor4C\rfloor+1)^2.} \tag{94.1}
\]
证明：对每个不同位移选一个见证 \((u,t)\)，按
\((\lfloor4u/N\rfloor,\lfloor4t/N\rfloor)\) 分箱。若同箱有两点，
则起点相差小于 \(N/4\)，两个不同位移相差也小于 \(N/4\)。
在两个源窗口的交集内取 \(v=\max(u,u')\)，\(L=\lfloor N/2\rfloor\)。
于是
\[
 d[v+t,v+t+L)=d[v,v+L)=d[v+t',v+t'+L).
\]
这两个目标起点至多 \(2CN\)，间距介于 1 与 \(N/4\) 之间。
对充分大 \(N\)，它们至多为 \(6CL\)，间距至多 \(2L/3\)，
与第 90.1 节取 \(\delta=1/3\) 矛盾。故每箱至多一个不同位移。
同一位移可以对应许多起点，结论不限制见证总数。

### 94.2 任意固定数量的早期块同时互异

固定整数 \(M\ge2\) 和实数 \(A\ge0\)。若存在整数 \(0\le s\le Ak\)，
使从 \(s\) 开始的前 \(M\) 个不重叠 \(k\) 位块中有两个相同，称
\(k\) 为坏尺度。对 \(N\le k<2N\)，其碰撞位移为 \(t=hk\)，
\(1\le h<M\)，且源起点 \(u=s+ik\) 和目标起点 \(u+t\) 都小于等于
\(2(A+M)N\)。把两块截为前 \(N\) 位，故 \(t\in D_{2(A+M)}(N)\)。
同一位移可能有多个分解 \(t=hk\)，不能直接把位移数当作块长数。

固定 \(h\) 后，源起点不超过 \(2(A+M)N\)，位移在
\([hN,2hN)\)。每个起点箱和位移箱仍至多给出一个 \(k\)。
对 \(h\) 求和得到明确的三次上界
\[
 \#\{N\le k<2N:k\text{ 坏}\}
 \le(\lfloor8(A+M)\rfloor+1)\,2M(M-1). \tag{94.2}
\]
所以固定 \(A,M\) 时，至 \(X\) 的坏尺度数为 \(O_{A,M}(\log X)\)。
等价地，在自然密度 1 的块长上，**所有**这些起始偏移的前 \(M\)
个块都互异。这里的 \(M\) 不可无依据地换成 \(10^k\)。

### 94.3 统一处理多种块交错的低高度情形

沿用第 93.4 节，若某个 \(U_a\notin\mathbb Q+\mathbb Q\pi\)，
把它的 \(H_a\) 定为无穷。写 \(H(k)=\max_a H_a\)。
固定任意实数 \(F>0\)，则
\[
 \boxed{\#\{k\le X:H(k)\le(10^k)^F\}=O_F(\log X).} \tag{94.3}
\]
证明：取固定整数 \(M>3F+1\)，令 \(A=0\)。好尺度上第 \(M\) 个
块首次出现位置恰为 \(M\)；由 (93.3) 取 \(\varepsilon=1\)，
若 \(H(k)\) 有限则 \(H(k)^3\gg B^M\)。故充分大的符合高度上界的
尺度都在 (94.2) 的例外集中。不需要假定某种块有长空窗。

还可以选同一个密度 1 的集合 \(S\)，使 \(\log_{10^k}H(k)\)
沿 \(S\) 趋于无穷：对第 \(j\) 个二进区间，取不超过 \(j\) 且使
本区间中 \(\log_{10^k}H(k)\le m\) 的比例至多 \(1/m\) 的最大正整数
\(m=m_j\)。逐个固定 \(m\) 应用 (94.3) 得 \(m_j\to\infty\)。
删去相应例外，分段比例趋零蕴含累计比例趋零。

### 94.4 对秩与覆盖能推到哪里

若有外部输入保证在正上密度的尺度上 \(r_k(\pi)=2\) 且表示高度
至多为 \(B^F\)（同一固定 \(F\)），则 (94.3) 排除了这种情形。
它不排除秩 2 而高度极大的表示，也未排除稀疏尺度例外。
第 93 节的同一反例满足 (94.1) 至 (94.3) 的相应版本：其每个
固定尺度最终只剩两个块，但当尺度变化时，进入该尾部前所需的块数
不必一致有界。故早期出现越来越多不同块仍不能推出全覆盖。

## 95. 块数能否增长：可计算的自适应下界与预设速率反例

### 95.1 由 π 的近邻重复首次出现位置决定块数

固定非负整数 \(A\)。给定 \(N\ge16\)，令 \(L=\lfloor N/2\rfloor\)。
取 \(m\le\lfloor N^{1/4}\rfloor\) 中最大的正整数，要求 π 的前
\((2(A+m)+1)N\) 位内不存在两个相等的 \(L\) 位窗，其正起点间距
至多 \(2L/3\)。若无可行值记 0。称这个整数为 \(m_\pi(N)\)。
它只需有限前缀，且不必先知道所求的 \(k\) 位对齐块是否互异。

对每个固定 \(m\)，这个前缀的长度至多为 \(3(2(A+m)+1)L\)，
由 90.1 节的近邻分离及 \(N^{1/4}\to\infty\)，最终该值可行。因此
\[
 m_\pi(N)\to\infty.
\]
此处没有断言 \(m_\pi(N)\) 最终等于上限。第 94 节分箱证明只需
上面的有限分离条件：碰撞的两个目标起点原本至多 \(2(A+m)N\)，
取交集后向右移动不足 \(N/4\)，再读 \(L\) 位仍在前缀内。因此当
\(m=m_\pi(N)\ge2\) 时无需任何额外阈值便有
\[
 \boxed{\#\{N\le k<2N:\ \exists\,0\le s\le Ak,\
 \text{从 }s\text{ 起前 }m\text{ 个 }k\text{ 位块有重复}\}
 \le (8(A+m)+1)2m(m-1)=O_A(N^{3/4}).} \tag{95.1}
\]
在二进区间取 \(N=2^{\lfloor\log_2 k\rfloor}\)，小尺度若 \(m<2\)
改用 1。于是得到一个可计算、趋于无穷的块数函数，至 \(X\) 的
例外为 \(O_A(X^{3/4})\)。若要单调性，不能直接声称未来下确界
可计算。此处不需要单调性。

`pi-block-scales.py` 使用 `pi-machin-certificate.py` 的有理上下界，
仅在两端确定同一十进制前缀后检查。取 `--offset 1`，在 \(N=16,81,256\)
分别认证 112、729、2816 位，得到 \(m=2,3,4\)，三个区间实测均无
坏尺度。这些小规模的 (95.1) 右端都超过 \(N\)，实测并非渐近证明。

### 95.2 任何预先指定的发散块数都能被双侧 Ridout 反例击败

**命题。** 对每个预先给定的正整数函数 \(M(k)\to\infty\)，存在
满足 (90.1) 全部双侧不等式的超越数 \(x\)，可共享任意指定长度的
π 前缀，且对任意固定 \(A\ge0\)，一致于整数 \(0\le s\le Ak\)，
从 \(s\) 开始的前 \(M(k)\) 个对齐块中，非零块比例趋于 0。
特别地，每个充分大的 \(k\) 都有重复。允许 \(M\) 非单调。

证明：第 93.1 节的阶乘舍入位置仍可用，但把第 \(j\) 段可选位置数
改为
\[
 R_j=\min\{M(k):2kM(k)\ge 2^j\},\qquad
 m_j=\min(2^{\lfloor j/2\rfloor},\lfloor\sqrt{R_j}\rfloor).
\]
集合非空，并且对固定 \(T\)，满足 \(M(k)\le T\) 的有限多个 \(k\)
最终均不符合约束，故 \(R_j\to\infty\)。把 \(2^j+a2^j/m_j\)
直接向上舍入至 \(L_j\) 的倍数。最小步长仍至少 \(2^{j/2}\)
（指舍入前），实际间距趋于无穷，最大间距为 \(o(2^j)\)。
故第 90 节的逐位避让仍成立，可从不可数多个延拓中排除代数数。
对一般的 \(M\) 不声称构造可计算；若 \(M\) 单调且可计算，
只需搜索首个满足约束的 \(k\) 即可求出 \(R_j\)。

记 \(m=M(k)\)。充分大时 \(m\ge A\)，窗口总终点至多 \(2km\)。
第一块以外的所有块只涉及小数位 \([k+1,2km]\)，与至多
\(2+\lceil\log_2(2m)\rceil\) 个二进段相交。每个相交段的
\(2^j\le2km\)，所以 \(R_j\le m\)，可选位至多 \(\sqrt m\) 个。
越过预设前缀后，非零位必须是可选位，故非零块比例至多
\[
 \frac{1+(2+\lceil\log_2(2m)\rceil)\sqrt m}{m}\longrightarrow0.
\]
按 93.1 节，该数仍在每个固定块长及偏移上具有最小秩 2。

**量词区别。** (95.1) 是对每个满足输入的无理数，都能从自身数字
算出一个发散函数；95.2 是不存在一个对这些数通用的预设发散函数。
后者不排除针对 π 的显式速率，但排除了仅靠 (90.1) 和无理性证明它。

### 95.3 互异块数与全覆盖的另一处差距

若能沿无穷多 \(k\) 找到 \(10^{k-o(k)}\) 个不同块，则
\(\lim_k\log p_\pi(k)/k=\log10\)，足以证明全覆盖。但要求它们
**从首块连续出现且从不碰撞**过强。作为尺度比较，独立均匀十进制
数字在固定块长下给出 \(B=10^k\) 个等概率块，前 \(m\le B\)
个对齐块互异概率为
\[
 \prod_{i=0}^{m-1}(1-i/B)\le\exp[-m(m-1)/(2B)].
\]
取 \(m=\lceil B^{1/2+\delta}\rceil\)，\(0<\delta<1/2\)，右端
按 \(k\) 可求和。由第一 Borel–Cantelli 引理，几乎每条随机展开
最终每个尺度都在此前碰撞，却几乎必然包含全部词（对每个固定词用
独立的不重叠尝试，再取可数交）。这不是对 π 的随机性假设。
因此继续推进时应容许碰撞，估计不同块总数或碰撞总量。

## 96. 滑动首碰撞：把复杂度的上极限下界推进到下极限

以下推导只引用 Yu 的 [*Ridout's theorem for π*](https://arxiv.org/abs/2612.11441)
引理 5.1，不把本节结论归给原文。其定理 1.3 陈述的是
\(\limsup p_b(k)/k\ge\limsup r_b(k)/k\ge2\)，其中 \(r_b(k)\)
是从固定首位计的第一次重复起点，不是第 92 节的有理秩。
这里固定长度而改变起点；不声称固定首位的首次重复也有相同下极限。

### 96.1 有限滑动引理

设一条无限字序列中，起点在 \([0,4k]\) 内的两个不同位置 \(i<j\)
若匹配长度 \(L\)，总有
\[
 L\le j-i+E,\qquad E\ge0. \tag{96.1}
\]
取正整数 \(m<2k-2E\)。则存在 \(0\le a\le 2k\)，使从 \(a\)
开始的连续 \(m\) 个起点给出两两不同的长度 \(k\) 的词。

**证明。** 若不然，对每个 \(0\le a\le2k\)，取区间
\([a,a+m-1]\) 内最早的重复目标 \(j(a)\)，及其唯一的较早匹配
起点 \(i(a)\)（此前的词互异）。令 \(t(a)=j(a)-i(a)\)，则
\[
 k-E\le t(a)\le m-1 .
\]
比较相邻两窗，旧对记为 \((i,j)\)，新对为 \((i',j')\)，位移为
\(t,t'\)。必有 \(j'\ge j\)：更早的目标和它的源都在旧窗内。
若 \(i>a\)，旧对仍可用，由最早性和唯一性两对相同。
否则 \(i=a\)，令 \(g=i'-i>0,\ h=j'-j\ge0\)。由于
\(j'\le a+m\)，有
\[
 g\le m-t',\qquad h\le m-t,\qquad
 \max(g,h)\le m-k+E< k-E.
\]
若 \(h>g\)，两源窗口重叠，位置 \(j+g\) 和 \(j'\) 匹配长度
\(k-g\)，故由 (96.1) 有 \(k-g\le h-g+E\)，与 \(h<k-E\)
矛盾。若 \(g>h\)，两目标窗口重叠，位置 \(i+h\) 和 \(i'\)
匹配长度 \(k-h\)，同理得 \(g\ge k-E\)。这里即使 \(h=0\)
也有效；被比较的起点都不超过 \(2k+m\le4k\)。
所以 \(g=h\)，整个滑动过程中位移恒为同一个 \(t\)。

源起点每次不动或前进不到 \(k\)，所以所有源区间首尾相接或重叠。
将相同位移的等式合并，起点 \(i(0),j(0)\) 匹配的长度至少为
\[
 k+i(2k)-i(0)\ge 3k-(m-1-t)=t+3k-m+1>t+E .
\]
最后一步用 \(m<2k-2E\)。这违反 (96.1)，证毕。

### 96.2 对 π 的推论

固定任意整数底 \(b\ge2\)。由引理 5.1，在起点不超过 \(4k\)
的范围内可取 \(E=E_b(k)=o(k)\)，对匹配长度一致。取
\(m=\lceil2k-2E_b(k)\rceil-1\)，充分大时为正。因此
\[
 \boxed{\liminf_{k\to\infty}\frac{p_b(k)}k\ge2.} \tag{96.2}
\]
更局部地，π 的前 \(5k\) 位中存在一段连续的 \(2k-o(k)\) 个
起点，其 \(k\) 位词没有碰撞。相同推导可平移到任意不超过
\(Ck\) 的起点，改用引理 5.1 在 \((C+4)k\) 范围的误差。
这个下界没有有效的起始阈值，不能给固定十位问题直接代入。

### 96.3 碰撞总量的有限版本

对任意 \(N\) 个起点，设各词计数为 \(n_w\)，相同词的无序对数
为 \(T=\sum_w\binom{n_w}2\)。由 Cauchy–Schwarz，
\[
 p_b(k)\ge N^2/(N+2T).
\]
96.1 节在长度约 \(2k\) 上给出 \(T=0\) 的一段。更长时，对任意
固定 \(C>0\) 的前 \(N=\lfloor Ck\rfloor\) 个起点，每个词的相邻
出现须间隔至少 \(k-o_C(k)\)，故 \(2T\le N\lfloor C\rfloor\)
对充分大的 \(k\) 成立（每种词至多 \(\lfloor C\rfloor+1\) 次）。
这条粗总量界不如滑动引理的线性常数。若要靠总量证全覆盖，只需
沿无穷多尺度找到起点集使 \(N^2/(N+2T)\ge b^{k-o(k)}\)，
不要求 \(T=0\)。第 90 节的低复杂度反例同样服从 (96.1)
的渐近版本，故单靠该分离条件无法把 (96.2) 升级为正熵。

有限检查：`python3 pi-sliding-audit.py` 穷举长度 \(5k\) 的
\((b,k)=(2,2),(2,3),(3,2)\) 三组有限词，直接比较匹配超长量
与窗口集合大小。共 92,841 个词，63,696 个的目标长度为正，
1,798 个需要移动起点。此检查不替代一般证明或对引理 5.1 的验证。

## 97. 下界接近 2 时的刚性：短回返与两次位移改变

### 97.1 长度 \(k\) 的最小回返给出额外增益

仍按第 96 节从 0 编号。在起点 \([0,10k]\) 内记
\(R\) 为相同 \(k\) 位词的最小正间距，若不存在或超过 \(2k\)
则取 \(2k\)。令 \(E\) 是这个范围内 (96.1) 的非负误差。则
\[
 \boxed{p_b(k)\ge \lceil k+R-E\rceil-1.} \tag{97.1}
\]
事实上若 \(m=\lceil k+R-E\rceil-1>0\)，在起点
\(0\le a\le 4k\) 的某个连续 \(m\) 窗中就有 \(m\) 个互异词。
反设每窗有重复，沿用 96.1 节的最早目标对。比较相邻窗时
\(\max(g,h)\le m-R<k-E\)，故位移不变且源起点每步前进不到 \(k\)。
于是首对的匹配长度至少为 \(k+4k-(m-1-t)>t+E\)，矛盾。

特别地，若 π 沿某个子列有 \(p_b(k)/k\to2\)，由 Yu 引理 5.1
和 (97.1)，必有 \(R/k\to1\)。这个条件还可以局部化：把整段平移
到任意固定 \(Ck\) 以内的起点，结论一致成立。反过来，若能证明
所有充分大尺度中各有一段这样的局部区间，里面 \(R\ge(1+\delta)k\)，
就可将下极限提高到至少 \(2+\delta\)。

### 97.2 两次跳变之间的匹配长度限制

假设沿某子列 \(p_b(k)/k\to2\)。取 \(m=p_b(k)+1\)，对每个窗口
\([a,a+m-1]\) 记录第 96 节的最早目标对 \((i,j)\)，位移 \(t=j-i\)。
只考察 \(a=O(k)\) 范围。以下坐标均除以 \(k\) 后取子列极限。
区间端点写成极限值，仅表示一列精确整数区间的端点收敛，不把
相差 \(o(k)\) 的数字位置视为相同。

在位移改变的一步，旧源必为 \(a\)。记两源之差、两目标之差的
归一化极限为 \(g,h\)，旧、新位移极限为 \(t,t'\)。由第 96 节
的重叠比较，位移改变时至少有一个增量不小于 \(k-E\)，所以
\[
 1\le t,t'\le2,\quad g\le2-t',\quad h\le2-t,\quad
 \max(g,h)=1,\quad t'=t+h-g. \tag{97.2}
\]
故每次改变的两侧至少有一个极限位移为 1。

考虑两次相继的位移改变，其间保持同一位移，且该中间位移极限
\(T>1\)。平移首个旧源为 0。由 (97.2)，两次改变的外侧位移
极限都是 1，第一次增量为 \((g,1)\)，第二次为 \((1,g)\)，
其中 \(g=2-T\in[0,1)\)。设中间源推进量极限为 \(z\)。
因为中间每步增量至多 \((2-T+o(1))k<k\)，匹配区间可以精确合并。
对应三组匹配如下，表中均为归一化极限：

| 匹配 | 源起点 | 目标起点 | 长度 |
|---|---:|---:|---:|
| 前 | 0 | 1 | 1 |
| 中 | \(g\) | 2 | \(1+z\) |
| 后 | \(1+g+z\) | \(2+g+z\) | 1 |

由分离界 \(1+z\le T=2-g\)。若 \(0<g<1\)，再记
\(w=g+z\le1\)。当 \(w<1\) 时，把后匹配的源区间向左平移
前匹配的位移，再与前、中两源区间求交。在整数坐标上这是三个
区间的精确交集；其归一化端点趋于 \(w,1\)，长度趋于 \(1-w\)。
交内的数字既等于经中间位移复制的数字，也等于依次经前、后两个
位移复制的数字。两个目的位置相差的绝对值除以 \(k\) 趋于
\(2-T=g>0\)，故分离界给出 \(1-w\le g\)。当 \(w=1\) 该不等式
自动成立。因此
\[
 \boxed{0<g<1\ \Longrightarrow\
 \max(0,1-2g)\le z\le1-g.} \tag{97.3}
\]
上下界仍有差距，不能由此声称长位移必然饱和。

### 97.3 余下情形

若 \(1<T<2\)，(97.3) 迫使中匹配的长度至少为
\(\max(1,2T-2)\) 倍的块长；当 \(T\) 接近 2 时，匹配长度也必须
接近 2。恰在 \(T=2\) 时两条复制路径的整数位移可能完全相同，
此时不能调用正间距分离。若所有位移极限都为 1，(97.2) 也允许
两增量同时趋于 1。尚未排除这两类边界或 (97.3) 的内部可行区，
所以 (97.1) 目前只给条件改进，未提高第 96 节的无条件线性常数。

## 98. 双向复制消去中间推进量的全部内点

### 98.1 两条额外的整数匹配

沿用 97.2 节的子列、平移及 \(1<T\le2,\ g=2-T,\ w=g+z\)。
以下用大写 \(I,J,K\) 表示前、中、后三段的**整数源区间**，用
\(t,u,v\) 表示相应的整数位移，不是其归一化极限。区间均左闭右开。
写 \(d_x\) 为位置 \(x\) 的数字。三段分别有
\(d_x=d_{x+t},d_x=d_{x+u},d_x=d_{x+v}\)。构造
\[
 A=(I\cap J)+t,\qquad B=((J+u)\cap(K+v))-u.
\]
于是有两条精确等式：
\[
 d_y=d_{y+u-t}\ (y\in A),\qquad
 d_y=d_{y+u-v}\ (y\in B). \tag{98.1}
\]
第一条先沿前匹配退回再沿中匹配前进，第二条先沿中匹配前进
再沿后匹配退回。两条位移除以 \(k\) 都趋于 \(T-1=1-g>0\)。
由 97.2 节的表，端点除以 \(k\) 后有
\[
 A\longrightarrow[1+g,2),\qquad
 B\longrightarrow[g+w,1+w).
\]
故两段的归一化长度都趋于 \(1-g\)，其交集的归一化长度趋于
\(w-g=z\)。这些极限只用于算长度，不用于代替整数坐标上的等式。

### 98.2 推进量的二择一

若 \(z>0\)，则两段最终有正比例交叠。在交集上比较 (98.1)，
若 \(t\ne v\) 无穷次，就有两起点相距 \(|t-v|=o(k)\) 却匹配
\((z+o(1))k\) 位，违反 Yu 引理 5.1。故最终 \(t=v\)。
此时两段具有同一整数位移，且有交叠，可沿并集拼接。其长度
除以 \(k\) 趋于 \(2(1-g)-z\)，由同一引理不得超过 \(1-g\)。
结合 \(z\le1-g\)，得到
\[
 \boxed{z=0\quad\text{或}\quad z=1-g=T-1
 \ \text{且最终 }t=v.} \tag{98.2}
\]
第二种情形两段端点在极限中完全重合，不能再靠并集增益。
这里仅要求三段出现在 \(O(k)\) 范围内，故该引理的统一误差适用。

若 \(z=0\) 且 \(0<g<1\)，(97.3) 给出 \(g\ge1/2\)；若 \(g=0\)
且 \(z=0\)，97.2 节的三重交集长度为 \(k-o(k)\)，两条正向路径
位移差 \(|t+v-u|=o(k)\)，故最终必须有 \(u=t+v\)。
因此在 \(3/2<T<2\) 范围，只可能是第二种情形，中匹配长度为
\(Tk+o(k)\)，外侧整数位移相等。

### 98.3 有限误差检查与剩余限制

不用取极限：若 \(u>\max(t,v)\)，记 \(e\) 为相关起点的最大匹配
长度减去间距的正部，则 \(t\ne v\) 时
\(|A\cap B|\le |t-v|+e\)；若 \(t=v\) 且两段相交，则
\(|A\cup B|\le u-t+e\)。这两条不等式可用有限词直接核验。
尚未排除 (98.2) 的两个端点，也未处理所有位移极限均为 1 的情况。
本节压缩了第 97 节的可行区域，但未证明 \(p_b(k)/k\) 的下极限
严格大于 2，更没有得到全覆盖。

## 99. 共同长核心的接缝计数：排除连续短位移

### 99.1 有限词引理

设有限词内任意两不同起点的匹配长度不超过间距加 \(E\)，
其中 \(E\) 为非负整数。设 \(U\) 长 \(L\)，词内出现 \(UaU\)，
其中中间串 \(a\) 至少有三种不同取值，长度都不超过 \(s\)
（允许空串）。记 \(H=10(s+E+1)\)。则该有限词内不同 \(L\) 位串数
至少为
\[
 3\max(0,L-2H+1)-\lfloor(L+E)/2\rfloor. \tag{99.1}
\]

选三种中间串。每种取 \(H\le i\le L-H\) 的跨界词
\[
 W(a,i)=\operatorname{suffix}_i(U)\ a\
 \operatorname{prefix}_{L-i-|a|}(U).
\]
同一 \(i\) 时若两词相等，中间串长度必须相同：否则 \(U\) 的
两个前部起点相距至多 \(s\)，匹配长度至少 \(H-s>s+E\)。
继而中间串本身相同。

若 \(W(a,i)=W(b,j)\)，\(i<j\)，记 \(D=j-i\)，
\(\alpha=|a|,\ \beta=|b|\)。比较前 \(i\) 位，在 \(U\) 中得到
相距 \(D\) 的两个长 \(i\) 匹配，故 \(i\le D+E\)，特别是
\(D>s\)。比较末 \(L-j-\beta\) 位，得到
\(L-j-\beta\le D+\beta-\alpha+E\)。比较中间坐标
\([i+\alpha,j)\)，得到 \(U\) 中起点 0 与 \(L-D+\alpha\)
匹配 \(D-\alpha\) 位。故
\[
 (L-i-2s-E)/2\le D\le L/2+s+E/2,\qquad
 i\le(L+E)/2.
\]
最后一个不等式由 \(i\le D+E,\ i+D=j\le L\) 得到。

对固定 \(i\)，若出现两个不同的 \(D\)，则 \(U\) 中两处
\(L-i-D\) 都匹配同一长 \(i\) 的后缀，间距至多
\(i/2+2s+E<i-E\)，矛盾。因此 \(D\) 唯一。此时
\(a\) 必须是 \(U\) 从 \(L-D\) 开始的长 \(\alpha\) 的串，
且 \(U\) 从 \(L-D+\alpha\) 起匹配其前缀 \(D-\alpha\) 位。
若有两种 \(\alpha\)，这两个起点间距至多 \(s\)，匹配至少
\(D-s\ge H-E-s>s+E\)，矛盾。故每个较小相位 \(i\) 至多有一个
词会与更大相位重复，且对应的 \(j=i+D\) 唯一。同相位已知无重复，
所以总共至多损失 \(\lfloor(L+E)/2\rfloor\) 项。证毕。

### 99.2 五个共同核心足够

若有连续子串 \(Ua_1Ua_2Ua_3Ua_4U\)，且 \(L>2s+E\)，
则相邻两个中间串不能相同，否则位移 \(L+|a_i|\) 匹配至少
\(2L+|a_i|\) 位。若只有两种，必为交替排列，位移
\(2L+|a_1|+|a_2|\) 匹配该位移再加 \(L\) 位，也矛盾。
故 (99.1) 适用。若 \(L=k-o(k),s+E=o(k)\)，在无限序列中
将每个 \(L\) 位串向右延长至 \(k\) 位，得到
\[
 p_b(k)\ge(5/2-o(1))k. \tag{99.2}
\]

### 99.3 第 98 节的全短位移情形不可能

反设 \(p_b(k)/k\to2\) 沿一列成立，且在 \(0\le a\le 10k\)
滑动 \(m=p_b(k)+1\) 的首碰撞对时，全部位移一致为 \(k+o(k)\)。
以下使用第 96 节的分离输入，范围放宽到前 \(16k\) 位。
相邻源起点的增量至多 \(m-(k-o(k))=k+o(k)\)。若位移改变，
由 (97.2) 前的整数比较及两位移差为 \(o(k)\)，源增量至少
\(k-o(k)\)。若位移相同且源增量小于 \(k\)，合并两匹配即知
该增量为 \(o(k)\)。

把源增量小于 \(k/2\) 的连续步骤归为一组。组内位移相同，
匹配可合并，故整组源推进量为 \(o(k)\)，不因步骤多而累积。
组间增量为 \(k+o(k)\)。首源不超过 \(m-1\)，末源至少 \(10k\)，
故至少有四组。取前四组的首源 \(x_0,\ldots,x_3\)，位移为
\(t_0,\ldots,t_3\)，令 \(x_4=x_3+t_3\)。这些相邻源相距
\(k+o(k)\)，且 \(t_i=k+o(k)\)。

设 \(y_0=x_0,\ y_{i+1}=y_i+t_i\)，则 \(y_i-x_i=o(k)\)。
令整数 \(D=\max_{i<4}|y_i-x_i|+\max_{i<4}|t_i-k|+1=o(k)\)。
各区间 \([y_i+D,y_i+k-D)\) 对 \(i<4\) 都落在精确匹配源内，
逐个平移 \(t_i\) 得到五个完全相同的核心。核心长 \(L=k-2D\)，
中间串长 \(t_i-L\ge0\) 且为 \(o(k)\)。由 (99.2) 矛盾。

因此若下极限等于 2，则任一逼近该下极限的尺度序列都必须在这段
滑动范围内出现位移比 \(k\) 大固定正比例的首碰撞（否则可抽取
全短子列）。这排除了全短情形，不排除长位移与短位移混合；
不能据此把全局下界改写为 \(5/2\)。

## 100. 饱和窗口的反向碰撞：排除所有内部长位移的零推进端点

### 100.1 有限计数引理

令 \(W_i\) 为从位置 \(i\) 起的 \(k\) 位词，记全局不同词数为 \(p\)。
对起点 \(a\) 记 \(J(a)\) 为最小的 \(j\)，使某个 \(a\le i<j\)
有 \(W_i=W_j\)，源 \(i\) 唯一。取 \(A\le c\)，设
\[
 J(A)=J,\quad J(c)=j,\quad W_c=W_j,\quad J(c+1)=j'>j.
\]
令 \(D=p-(J-A)\ge0\)，因为 \([A,J)\) 内起点给出的词互异。
若 \(j'-j>D+1\)，则
\[
 \boxed{c-A\ge k-E-2(D+1),} \tag{100.1}
\]
其中 \(E\) 是涉及起点上的 (96.1) 误差。

证明：\(J\le j\)。从 \(j+1\) 到 \(j+D+1\) 的 \(D+1\) 个起点
都在 \([c+1,j')\) 中，给出互异词。至多 \(D\) 个不在旧窗口
\([A,J)\) 的词集中，故存在 \(y=j+h,\ 1\le h\le D+1\) 和
\(x\in[A,J)\) 满足 \(W_x=W_y\)。若 \(x>c\)，与新窗口互异矛盾；
若 \(x=c\)，则 \(W_y=W_j\)，也矛盾。因此 \(x<c\)。

当 \(h<k\) 时，目标窗口 \(j,y\) 重叠，故 \(x\) 与 \(c+h\)
匹配 \(k-h\) 位。两起点严格不同，由 (96.1)
\[
 k-h\le c+h-x+E,\qquad c-A\ge c-x\ge k-E-2h.
\]
若 \(h\ge k\)，(100.1) 右侧已为负。证毕。有限词也可用此引理，
只需把 \(p\) 换成覆盖上述所有起点的有限词集大小。

### 100.2 应用于第 98 节

仍假设沿某列尺度 \(p_b(k)/k\to2\)，取第 97.2 节两次相继改变，
中间位移极限 \(1<T<2\)。沿用 \(g=2-T,\ w=g+z\)，此时 \(g>0\)。
以前一短匹配的最后源为整数坐标 0（平移前各位置都在 \(O(k)\)
内），第一步改变后窗口起点恰为 \(A=1\)，因为旧源尚未离开时
最早匹配不会改变。此时 \(J(A)/k\to2\)，所以 \(D=o(k)\)。
中间组最后源为 \(c\)，第二次改变发生在 \(c\to c+1\)，有
\[
 c/k\to w,\qquad (j'-j)/k\to g>0.
\]
因而 (100.1) 适用。由 Yu 引理 5.1 有 \(E=o(k)\)，故
\(w\ge1\)。结合 97.2 节的 \(w\le1\) 和 (98.2)，得到
\[
 \boxed{1<T<2\ \Longrightarrow\ z=T-1,\quad t=v
 \text{ 对充分大的子列指标成立。}} \tag{100.2}
\]
这里 \(t,v\) 是前后两个短匹配的实际整数位移。这个结论也覆盖
先前未解决的 \(1<T\le3/2\)；不必假定位移差有有效的收敛速率。

### 100.3 位移恰趋于 2 时的零推进

此时若 \(z=0\)，第 98 节给出 \(u=t+v\)。前后两个短匹配源
相距 \(k+o(k)\)，故可像 99.3 节那样直接连接，跳过中间的长匹配。
若 \(z=1\)，则前后短源相距 \(2k+o(k)\)，中间位移为 \(2k+o(k)\)，
中间源始于 \(o(k)\)，精确匹配长度 \(2k+o(k)\)。它把第一个短源
的几乎全部复制到第二个短源附近。具体地，从首源相对坐标 \(r\)
沿前位移 \(t\)、再沿 \(u-t\)、最后沿后位移 \(v\)，得到
\[
 r,\quad r+t,\quad r+u,\quad r+u+v .
\]
只需从 \([0,k)\) 两端各删 \(o(k)\) 位，便同时满足前、中、后
三段的源条件。四个位置均读到同一核心，间距都是 \(k+o(k)\)。

### 100.4 只含极限 1 和 2 的混合也不可能

在 \(0\le a\le 30k\) 上记录首碰撞对。反设沿上述低复杂度子列，
所有位移除以 \(k\) 到集合 \(\{1,2\}\) 的最大距离趋于 0。
把相邻步骤按以下规则切组：位移改变，或源增量至少 \(k\)，即切开。
组内精确位移相同且源匹配可合并。若相邻对的源、目标增量为
\(G,H\)，二者非负，各自总和至多 \(30k+m\)。每次切开至少
\(\max(G,H)\ge k-o(k)\)，故组数一致有界。抽子列固定组数及
各归一化端点极限。

短组（位移极限 1）的组内源跨度为 \(o(k)\)，长组（极限 2）
至多 \(k+o(k)\)，因为合并长度不超过位移加 \(o(k)\)。组间源
增量至多 \(k+o(k)\)。两长组不能相邻：若相邻，源和目标增量
分别至多 \(m\) 减去新、旧位移，皆为 \(o(k)\)，不构成切口。
首源至多 \(m\)，末源至少 \(30k\)，故源总跨度至少 \(28k-o(k)\)；
若短组不超过 4 个，则长组至多 5 个，总跨度至多 \(13k+o(k)\)。
因此至少有五个短组，取连续五个短组，舍弃两端外面的所有组。

两相邻短组之间若无长组，其源相距 \(k+o(k)\)，直接用前短位移
连接；若夹一个长组，两次切开必为位移改变，故适用 100.3 节。
取各短组的最后源为锚点（首末源差 \(o(k)\)）。每个连接都有
整数平移量，把前锚点的相对坐标送至后锚点的相对坐标加 \(o(k)\)
的固定整数偏移，且仅需删去两端 \(o(k)\) 位。四次复合后累计偏移
仍为 \(o(k)\)。将所有允许区间拉回第一锚点，交集仍含长
\(k-o(k)\) 的整数区间。保留 100.3 节中的中途复制点后，每次
前进均为 \(k+o(k)\)，再统一缩短核心至不超过最小步长，就得到
至少五个第 99 节要求的共同核心。由 (99.2) 矛盾。

**剩余必要条件。** 若 \(p_b(k)/k\to2\)，必有固定 \(\delta>0\)，
使每个充分大的子列尺度在上述范围内至少出现一个位移落入
\([(1+\delta)k,(2-\delta)k]\)。否则可抽取刚排除的子列。
要确保这个组有前后邻居，可把考察范围平移至 \([10k,40k]\)，
再在 \([0,50k]\) 中分组；单组内源跨度至多 \(k+o(k)\)，且源与
窗口起点差至多 \(m\)，故该组不可能触及外边界。抽取收敛子列后
它的两个邻组位移极限均为 1，且满足 (100.2)。尚未排除这种
饱和的内部长位移，不据此提高全局常数。

## 101. 饱和窗口之间的匹配：排除内部长组

沿第 100 节的低复杂度假设，固定一个内部长组，平移其前一短组
末源至 0。归一化坐标用小写实数描述，所有实际匹配仍在整数上做。
令 \(g=2-T\in(0,1)\)，前短位移为 \(t\)，内部长位移为 \(u\)。
由 (100.2)，第一窗口的互异词起点区间为 \([1,J)\)，
\(J/k\to2\)。中间组最后源 \(c/k\to1\)，末目标
\(j=c+u\)，\(j/k\to3-g\)。下一短组首目标 \(j'/k\to3\)；
其末源 \(d/k\to2\)。以下把 \(o(k)\) 个起点的损失称为零比例损失。

### 101.1 前半段的两条精确复制路径

归一化目标区间 \([2,3-g]\) 上，中间匹配将目标 \(y\) 拉回
\(x=y-u\)，源范围为 \([g,1]\)。在 \((j,j')\) 内，除零比例
损失外，每个目标也能在第一窗口找到唯一的源 \(x\)：新窗口
\([c+1,j')\) 的词互异，而第一窗口仅缺 \(o(k)\) 种词。
同 100.1 节，必有 \(x<c\)。以下证明在归一化开区间
\((3-g,3)\) 内，这些匹配只能是 \(x=y-u-t\)。

先取 \(y=j+h\)，\(h=o(k)\) 的第一个成功回配，由 (100.1) 的
证明得 \(x=o(k)\)。中间复制使 \(c+h\) 与 \(x\) 匹配 \(k-h\)
位；前短复制使 \(t\) 与 0 匹配 \(k\) 位。比较两个源在
\([x,x+k-h)\cap[0,k)\) 上的像，长度 \(k-o(k)\)，位移差
\(|c+h-x-t|=o(k)\)，故两位移必须精确相同。

为向右延伸，按目标递增排列所有成功回配。相邻目标差 \(\Delta=o(k)\)
一致成立（所有缺口加起来为 \(o(k)\)）。若源从 \(x\) 跳到 \(x'\)，
目标重叠给出
\[
 x'=x+\Delta\quad\text{或}\quad
 |x'-x-\Delta|\ge k-\Delta-E. \tag{101.1}
\]
因所有源在 \([1,c)\)，第二种只能在归一化端点 0 与 1 之间跳。
还需防止一开始就从 0 跳到 1：若存在首次偏离，则偏离前的
源归一化至多 \(g<1\)，故只能从 0 跳至 1，偏离目标必为
\(j+o(k)\)。但 100.1 节的比较对每个这样的成功目标都给出
\(x=o(k)\)，矛盾。于是得到下表（端点按极限理解）：

| 目标区间 | 源区间 | 整数位移 |
|---|---|---|
| \([2,3-g]\) | \([g,1]\) | \(u\) |
| \([3-g,3]\) | \([0,g]\) | \(u+t\) |

### 101.2 不能紧跟第二个饱和窗口

反设从 \(d+1\) 开始还有长 \(2k-o(k)\) 的互异窗口，即
\(J(d+1)/k\to4\)。于是第二窗口 \([2,4]\) 和第一窗口 \([0,2]\)
之间有一个只损失零比例起点的部分双射。表中两行在第二窗口内
只损失零比例；它们用尽第一窗口的 \([0,1]\) 部分至零比例误差。
删去所有越界点，剩下的 \([3,4]\) 与 \([1,2]\) 之间也有这样的
部分双射。这里可以在整数坐标用 \(3k,4k,k,2k\) 截断，窗口端点
误差及表中缺口总计仍为 \(o(k)\)。

按目标递增排列最后这部分，应用 (101.1)。若不改变位移，源按
斜率 1 从 1 走到 2。若改变位移，每次跳跃只能在端点间发生。
从 1 向 2 的跳跃不能直接排除（可能只涉及孤立点），故用下述
有限段论证：给每个匹配按实际源、目标分别以 \(k/4\) 分箱。
同箱中两目标相差不到 \(k/4\)，两源也相差不到 \(k/4\)，由
(101.1) 位移必相同。故只有有界多种位移；同位移的目标若相距
不超过 \(k\)，两次匹配必合并，之间所有起点也匹配。在两个截断
窗口的交映范围内，这些中间点的配对由唯一性确定。因此整个部分
双射由有界多段斜率 1 的平移组成。此处取两个截断窗口间的**全部**
匹配，未主动删去内部起点。

抽取子列使各段端点收敛，忽略极限长度为零的段。相邻正长度段间
目标间距 \(o(k)\)，故源端点要么重合，要么相差至少 1。前一种
情形由 (101.1) 得实际位移相同，合并即可；后一种只能从 2 跳到 1，
因为一段正长度的上升段不可能终止于 1 或始于 2。因此至多一次跳跃。
写第一段源起点极限为 \(1+h\)，\(0\le h<1\)。必有
\[
 [3,4-h]\to[1+h,2],\qquad [4-h,4]\to[1,1+h].
\]
当 \(h=0\) 时第二段为空。

比较目标 3 两侧的匹配：源从 \(g\) 跳到 \(1+h\)，由 (101.1)
得 \(h\ge g\)，故第二段非空。反过来按源排序，比较源 1 两侧：
目标从 \(3-g\) 跳到 \(4-h\)，同理得 \(h\le g\)。故 \(h=g\)。
于是 \([3,4-g]\) 上的位移与 \(u\) 相差 \(o(k)\)，且该段的
首目标与中间组末目标 \(j\) 相距 \(gk+o(k)<k\)。两段的目标
重叠长度为 \((1-g)k+o(k)\)，故位移必须精确相同，否则两个源
相距 \(o(k)\) 而匹配正比例长度。两段一旦合并，匹配长度至少
为 \(k+(3-2)k+o(k)=2k+o(k)\)，超过 \(u+E=(2-g)k+o(k)\)。
矛盾。

### 101.3 离开每个短组时必有饱和窗口

按 100.4 节选择位于平移前 \([10k,40k]\) 滑动范围的内部长组，
在 \([0,50k]\) 上分组。内部长组及其后一短组都能看到右切口：
每组源跨度至多 \(k+o(k)\)，且任一源距其滑动起点不超过
\(m-(k-o(k))=k+o(k)\)，故两组总共占用至多 \(4k+o(k)\) 步。

从后短组的末源 \(d\) 移到窗口起点 \(d+1\)，记源、目标增量为
\(G,H\)，旧、新位移为 \(v,v'\)。无论下一组是长是短，
\[
 \max(G,H)\ge k-o(k),\qquad H-G=v'-v\ge-o(k),
 \qquad H\le m-v=k+o(k).
\]
第一式来自切组规则与第 96 节重叠比较，第二式因 \(v/k\to1\)
且 \(v'\ge k-o(k)\)。所以 \(H/k\to1\)，而 \(d/k\to2\)
（使用本节平移坐标），故 \(J(d+1)=d+v+H\) 满足
\(J(d+1)/k\to4\)，正是 101.2 节排除的情形。

### 101.4 结论与验证范围

综上，若沿某列 \(p_b(k)/k\to2\)，第 99 至 100 节迫使出现内部
长组并满足 (100.2)，101.1 至 101.3 节又排除了这种组。结合
第 96 节的下界，本推导给出
\[
 \boxed{\liminf_{k\to\infty}p_b(k)/k>2.} \tag{101.2}
\]
逻辑上若下极限等于 2 就有收敛到 2 的子列，因而上述反证给出严格
间隙，但没有算出间隙大小。所需输入为每个固定 \(C\)，在前 \(Ck\)
个起点内等词匹配长度至多为间距加统一 \(o(k)\)。对 π 的应用以
Yu 预印本引理 5.1 为依据，结论是本项目的推导，不是原文定理。
尚未独立形式化核验。有限枚举只检查了局部组合步骤，并不证明极限
或紧致性论证。即使这一严格线性下界成立，它也不推出正语言熵。

## 102. 分离法的线性上限与多窗口仿射关系

### 102.1 证明链的输入审计

第 96 至 101 节对 π 的算术输入仅为 Yu [引理 5.1](https://arxiv.org/abs/2612.11441)：
每个固定 \(C\) 下，起点不超过 \(Ck\) 时匹配长度 \(L\le s+o_C(k)\)，
其中 \(s\) 是正间距，误差对起点和长度一致。下面列明三处量词：

- 100.4 节的「长组」原指极限为 2 的组。其后的「内部长组」指
  极限严格介于 1 与 2 的组。抽取固定组数的理由对两者相同：
  每次切组源、目标增量之和至少 \(k-o(k)\)。若某组极限为
  \(T>1\)，两侧切口一定是位移改变，因保持位移时源增量至多
  \(m-Tk+o(k)<k\)。由 (97.2) 它的邻组只能有极限 1。
- 101.2 节用 (101.1) 比较任意两配对，不限于相邻成功回配：
  只要目标距离 \(\Delta<k\)，两个目标的交集就给出该不等式。
  反向使用时交换源、目标即可。截断窗口应取实际互异区间与
  \([k,2k)\)、\([3k,4k)\) 的交，避免把极限端点当成精确端点。
- 以上是内部复核，不是独立验证。无论 (101.2) 是否最终通过审查，
  **仅凭该分离输入推不出超线性增长**，下述反例不依赖 (101.2)。

令 \(\tau_n\) 为 \(n\) 的二进制数位和模 2。Thue–Morse 词无重叠，
所以任意匹配长度均不超过间距（否则出现周期 \(s\) 的长 \(2s+1\)
因子）。由 [*Subword complexity and power avoidance*，式 (2)](https://arxiv.org/abs/1801.05376)，
在 \(2^i\le n\le2^{i+1},\ i\ge1\) 时，
\[
 p_\tau(n+1)=\min(4n-2^i,\,2n+2^{i+1}).
\]
所以 \(\liminf p_\tau(k)/k=3,\ \limsup p_\tau(k)/k=10/3\)。
把它当十进制词并不改变这些性质。即使分离误差恒为零，也不能
统一推出下极限大于 3，或复杂度超线性。这里**没有**把该词当成
满足 (90.1) 的反例。

### 102.2 从两窗口分离改为稀疏线性关系的高度下界

固定整数底 \(b\ge2\)，令 \(d_i\) 为 π 的小数位（从 0 起），
\(V_i=(d_i,\ldots,d_{i+L-1})\)。对固定 \(C>0\)，取
\(0\le a\le a+D\le CL,\ D<L\)。若有非零整数关系
\[
 \sum_{j=0}^D c_j V_{a+j}=0,\qquad H=\max_j |c_j|,
\]
则由 Yu 式 (5.1) 得
\[
 \boxed{2\log_b H\ge L-D-o_C(L).} \tag{102.1}
\]
误差对关系和位置一致。这是第 91 节去根法的定量版；不同于第 91
节的矩阵秩，它约束每一个低高度关系。

证明：若 \(H\ge b^{L/2}\) 已成立。否则令 \(P(X)=\sum c_jX^j\)。
若 \(P=(X-b)R\)，比较 \(R\) 最大系数位置可知
\(\|R\|_\infty\le H/(b-1)\)。令
\(y_i=\sum_j [X^j]R\,d_{a+i+j}\)，则 \(y_{i+1}=b y_i\)
对 \(0\le i<L\) 成立。因 \(|y_L|\le (D+1)H<b^L\)
对充分大 \(L\) 成立，整数 \(y_0\) 必为 0，故可反复去根而保留
全部 \(L\) 行。所得多项式仍记为 \(P\)，高度至多 \(H\)。

置 \(q=b^a|P(b)|>0\)。对各尾数 \(\{b^{a+j}\pi\}\) 作相同线性
组合，前 \(L\) 位逐位抵消，于是
\[
 \|q\pi\|\le (D+1)Hb^{-L},\qquad |P(b)|\le (D+1)Hb^D.
\]
第一式的右端一致趋于零，故由无理性 \(q\) 一致趋于无穷。对任意
固定 \(\eta>0\)，Yu 式 (5.1) 给出
\[
 (D+1)Hb^{-L}\ge\|q\pi\|>
 |P(b)|^{-1}q^{-\eta}.
\]
取对数，用 \(\log_b q\le(C+1/2)L+\log_b(L+1)\)，先令 \(L\)
趋于无穷再令 \(\eta\downarrow0\)，即得 (102.1)。

### 102.3 最小相关集的大小

取 \(r\) 个不同起点，跨度 \(D<L\)，末起点不超过 \(CL\)。
若这 \(r\) 个数字窗口在有理数上仿射相关，则
\[
 \boxed{(r-1)\log_b((r-1)(b-1)^2)\ge L-D-o_C(L).} \tag{102.2}
\]
证明：把每个窗口添上常数坐标 1，取极小相关子集，大小记为
\(s\le r\)。选 \(s-1\) 个独立行，用带符号的最大子式给出非零
整数核向量。Hadamard 界给出高度至多
\(((b-1)\sqrt{s-1})^{s-1}\)。其余位置补零，代入 (102.1) 即可。
对按位置逐位作独热编码的窗口，同一结论还可将 \((b-1)^2\)
换成 1：对应子式元素为 0、1，而通过数字值加权可还原原关系。
该后一种界与前者用途不同，不是对原数字窗口中任意关系的加强。

特别地，固定 \(0<\delta<1\)，当 \(D\le(1-\delta)L\) 时，
仿射相关至少需要
\((\delta-o(1))L/\log_b L\) 个窗口。这是对所有小子集的结论，
而非只说整个矩阵秩很高。它不能直接给出指数级词数。

### 102.4 这个输入确实排除 102.1 节的反例

对 \(t=2^m\)，Thue–Morse 在对齐的 \(t\) 位块上只使用两种互补
模板，因为 \(\tau_{jt+i}=\tau_j\mathbin{\mathrm{xor}}\tau_i\)
（\(0\le i<t\)）。在首 15 个模板标签
`011010011001011` 内可以直接找短关系。下面的检查程序以整数
枚举寻找系数，而非把无重叠误认为仿射独立。若在标签位置
\(a,\ldots,a+\ell+D-1\) 上有系数和为零的关系，连续 \(\ell>D\)
行均消去，则提升到模板后窗口长 \(\ell t\)，起点跨度 \(Dt\)，
而高度不随 \(t\) 增长，违反 (102.1)。

`pi-sliding-audit.py` 的枚举给出 \(a=4,D=3,\ell=4\)，相应
七个标签为 `1001100`，四个连续的四元组都满足
\(-x_0+x_1-x_2+x_3=0\)。因此在原始数字上有
\[
 V_{4t}+V_{6t}=V_{5t}+V_{7t},\qquad L=4t,\quad t=2^m.
\]
等式逐坐标成立，起点跨度 \(3t\)，高度 1。这正是两窗口分离
没有捕捉到的约束。对 π 可排除更一般的情形：令
\(i<j\)、\(s>0\)，若 \(V_{i+s}-V_i=V_{j+s}-V_j\)，则系数
多项式为 \((X^s-1)(1-X^{j-i})\)，即使 \(i+s=j\) 也非零，
高度至多 2。故在 \(j+s\le CL\) 时有
\[
 (j-i)+s\ge L-o_C(L).
\]
这个差分限制仍未排除所有线性复杂度序列，不能据此断言 π
具有超线性复杂度。

## 103. 折纸序列反例：线性词数不强迫低高度窗口关系

**回答第 102 节的问题：不强迫。** 以下两个十进制例子均有线性
子词复杂度。第一个在 \(L\ge D+4\) 时没有任何非零有理线性关系；
第二个在 \(L>D\) 时没有任何非零有理仿射关系。结论对所有起点
成立，不只是距首位 \(O(L)\) 的起点。

### 103.1 外部输入与下标

采用 Cora Shallit 与 Jeffrey Shallit 的
[*A sequence over an integer alphabet of size 8 with all nonzero shifted Hankel determinants*](https://arxiv.org/abs/2612.10148)
第 2 节约定和引理 3。该引理使用 Adiceam 与 Badziahin 的
[折纸序列定理](https://arxiv.org/abs/2509.12826)。本节不需要把
第一篇论文的八个整数直接编码为十进制数字。

令 \(T\) 为左移，\(\lambda_{2j}=(-1)^j,\ \lambda_{2j+1}=\lambda_j\)
（\(j\ge0\)）。引理 3 在模 3 下说：若非零多项式
\(Q\in\mathbb F_3[X]\) 的次数为 \(d\) 且被 \(X^2-1\) 整除，则
\(Q(T)\lambda\) 从任何 \(s\ge1\) 起都不可能连续 \(d\) 项为零。
以下都从 \(\lambda_1\) 而非 \(\lambda_0\) 开始取数。整数关系
先清分母再除系数最大公因子，故约化后多项式非零，但允许次数下降。

### 103.2 仅两个数字就能避开第 102 节的禁区

令 \(x_j=(1+\lambda_{j+1})/2\in\{0,1\}\)，\(j\ge0\)。
若次数至多 \(D\) 的本原整数多项式 \(P\) 满足 \(P(T)x\) 从
\(a\ge0\) 起连续 \(L\) 位为零，则从 \(a+1\) 起 \(P(T)\lambda\)
连续 \(L\) 位为常数 \(-P(1)\)。差分后
\[
 Q=(X^2-1)\overline P\in\mathbb F_3[X]
\]
非零、次数至多 \(D+2\)，且 \(Q(T)\lambda\) 连续 \(L-2\) 位为零。
故 \(L\ge D+4\) 不可能。等价地，每当 \(D\le L-4\)，
\[
 \operatorname{rank}_{\mathbb Q}(x_{a+i+j})_{0\le i<L,\,0\le j\le D}
 =D+1. \tag{103.1}
\]
事实上模 3 也满列秩，同一证明可直接从非零模 3 核向量出发。
因此 (102.1) 对这个例子成立，甚至可将 \(o_C(L)\) 取为常数 3：
在可能存在关系的剩余情形 \(L-D\le3\) 时，\(H\ge1\) 已足够。
任意稀疏支持可补零，故这不是只排除连续非零系数的反例。

### 103.3 三数字版本在临界长度也仿射独立

令 \(y_j=x_j+x_{j+1}\in\{0,1,2\}\)。若 \(P(1)=0\) 且
\(P(T)y\) 连续 \(L\) 项为零，则
\[
 2P(T)y=(1+T)P(T)T\lambda .
\]
此处 \(Q=(1+X)\overline P\) 已含因子 \(X^2-1\)，次数至多
\(D+1\)，故 \(L\ge D+1\) 不可能。于是对每个 \(L\ge1\) 和
每个 \(a\ge0\)，在 \(L\) 个连续的长 \(L\) 窗口上添加常数坐标 1
后，所得 \((L+1)\times L\) 矩阵模 3 及有理数上均满列秩。
这比 (102.2) 强，不声称去掉常数行后每个方阵都可逆。

### 103.4 词数上界与结论范围

取最小的二次幂 \(m\ge n\)。由递推，对 \(r\ge0\)，
\(\lambda_r\) 由 \(r+1\) 的奇数部分模 4 决定（余 1 给 \(+1\)，
余 3 给 \(-1\)）。一个长 \(n\) 区间中至多有一个 \(r+1\)
被 \(m\) 整除。其余位置的二进赋值至多 \(\log_2 m-1\)，
故由起点模 \(2m\) 及相对位置即可决定符号。特殊位置至多两选，
从而
\[
 p_x(n)\le4m<8n,\qquad p_y(n)\le p_x(n+1)<8(n+1).
\]
由 (103.1) 不可能最终周期（否则尾部有固定次数的移位关系），
对 \(y\) 同理由仿射独立性排除最终周期。因此两者均给出无理数、
零语言熵，并漏掉绝大多数十进制词。任意有限前缀替换只增加至多
前缀长个词；截掉受影响的前若干行后 (103.1) 的常数损失也仅增加
该前缀长。于是加上任何已知 π 前缀仍不能修复这条渐近推理。

**未排除的输入。** 这证明单一十进制下 (102.1)、(102.2) 和
两窗口分离合用仍不能推出超线性增长。不声称这些数满足实数
双侧 Ridout 界、任意底下的对应性质或第 91 节所有分块矩阵的结论。
数字逐位相加与先按位值加权再允许整数进位不同。后者可能把并不
逐位消去的关系压成很小的实数，应另行考察。

## 104. 从折纸矩阵到实数：允许全部十进制进位仍有线性反例

本节用 (103.1) 推导一个关于实数尾数的下界。设
\(f_n=(1+\lambda_{n-1})/2\)（\(n\ge1\)），
\(\xi=\sum_{n\ge1}f_n10^{-n}\)。第 103 节的 \(x_j=f_{j+2}\)，
故只相差首位。记 \(\|z\|\) 为距最近整数的距离。以下是本项目
推导，不是对所引预印本结论的转述：
\[
 \boxed{\inf_{a\ge0}\|m10^a\xi\|
 \ \ge\ m^{-1}\exp\{-O(\sqrt{\log m\log\log m})\}
 \qquad(m\to\infty).} \tag{104.1}
\]
这里 \(a,m\) 为整数，\(m>0\)。特别地，对任意 \(\varepsilon>0\)，
充分大的 \(m\) 同时对所有 \(a\ge0\) 有下界 \(m^{-1-\varepsilon}\)。
输入仅为第 103 节所述 [Shallit 与 Shallit 引理 3](https://arxiv.org/abs/2612.10148)
及折纸递推。证明分三步。

### 104.1 任意尾部的一致短余项

给定整数 \(s\ge0,n\ge1\)，令
\[
 F_s(Z)=\sum_{i\ge1} f_{s+i}Z^{-i}.
\]
取非零整数向量 \((c_0,\ldots,c_n)\) 使
\(r_i=\sum_{j=0}^n c_j f_{s+i+j}=0\) 对 \(1\le i\le n\) 成立。
系数矩阵有 \(n+1\) 列，选极小相关列组，由子式构造核向量即可使
\(\max|c_j|\le n!\)（有零列时直接取单位向量）。置
\(Q(Z)=\sum c_j Z^j\)，\(P(Z)\) 为 \(QF_s\) 的非负次幂部分，
\(K=(n+1)n!\)。则
\[
 QF_s-P=\sum_{i\ge1}r_iZ^{-i},\qquad |r_i|\le K.
\]
首个非零 \(r_\ell\) 必满足 \(n+1\le\ell\le n+5\)：否则
第 2 至 \(n+5\) 行是从 \(x_s\) 起的 \(n+4\) 行零关系，
违反 (103.1)。这里丢掉第 1 行是为了允许 \(s=0\)。
对整数 \(B>2K+1\)，首项为非零整数乘 \(B^{-\ell}\)，其后尾项
至多为 \(K B^{-\ell}/(B-1)\)。同理最高次非零项保证 \(Q(B)\ne0\)。
于是
\[
 1\le |Q(B)|\le K B^n,\qquad
 \tfrac12 B^{-n-5}\le |Q(B)F_s(B)-P(B)|\le 2K B^{-n-1}.
 \tag{104.2}
\]

### 104.2 对齐后只有一个短周期分母

任选二次幂 \(w\)，置 \(B=10^w,\ a=sw+r,\ 0\le r<w\)。
因 \(f_i\) 只取决于 \(i\) 的奇数部分模 4，故 \(f_{wi}=f_i\)。
当 \(w\nmid i\) 时，\(v_2(i)\le\log_2 w-1\)，所以
\(f_{i+2w}=f_i\)。因此在 \(\{10^{sw}\xi\}\) 中把每第 \(w\)
位清零，留下的序列以 \(2w\) 为周期；被清零的贡献恰为 \(F_s(B)\)。
存在整数 \(A\)，使
\[
 \{10^{sw}\xi\}=\frac{A}{B^2-1}+F_s(B).
 \tag{104.3}
\]
这里 \(s\) 任意大，分母代价却与 \(s\) 无关。余下的移位 \(r\)
吸收入 \(M=m10^r\)，故 \(m\le M<mB\)，且目标等于
\(\|M(A/(B^2-1)+F_s(B))\|\)。这是实数恒等式，没有忽略进位。

### 104.3 整数行列式分两种情形

令 \(X=\log_{10}m\)。取 \(w\) 为不小于
\(8\sqrt{X\log_{10}X}\) 的最小二次幂，并取
\(n=\lceil X/w\rceil+4\)。当 \(m\) 足够大，\(n+1\le2X/w\)，
\[
 \log_{10}K\le(n+1)\log_{10}(n+1)\le 2X\log_{10}X/w\le w/32.
\]
故 (104.2) 适用，且 \(mB^4\le B^n<mB^5\)。简记
\(D=B^2-1,\ Q=Q(B),\ P=P(B),\ R=QF_s(B)-P\)。
取 \(p\) 为 \(M(A/D+F_s(B))\) 的最近整数。令
\[
 \Delta=M(AQ+DP)-pDQ\in\mathbb Z.
\]
则 \(DQ[M(A/D+F_s(B))-p]=\Delta+MDR\)，并且
\(|MDR|\le2K m B^{2-n}\le2K/B^2<1/2\)。

若 \(\Delta\ne0\)，目标至少为
\(1/(2D|Q|)\ge1/(2KmB^7)\)。若 \(\Delta=0\)，目标恰为
\(M|R|/|Q|\ge m/(2KB^{2n+5})\ge1/(2KmB^{15})\)。
两种情形都得到后一较弱下界，且
\(\log(KB^{15})=O(\sqrt{\log m\log\log m})\)，证毕。

对每个固定的正整数 \(m\)，另取 \(n=5\) 并令 \(w\) 为足够大的
固定二次幂，同一行列式论证给出与 \(a\) 无关的正下界
（此时直接保留 \(1/(2KB^{n+2})\) 与 \(m/(2KB^{2n+5})\)）。

### 104.4 对 π 路线的准确限制

若 \(q=10^a m\)，上界 \(|q|\) 与起点并未用于 (104.1) 的误差。
结合固定 \(m\) 的结论，对任意固定 \(\eta>0\) 及充分大的 \(q\)，
对所有这种分解同时有
\[
 \|q\xi\|>m^{-1}q^{-\eta}.
\]
这正是第 91、102 节在十进制中使用的单底移位形式，且 \(\xi\)
只有数字 0、1，子词复杂度小于 \(8k+1\)。所以即使恢复任意整数
乘子及其全部实数进位，单凭这种不等式仍不能推出超线性复杂度。
第 103 节的原数 \(\{10\xi\}\) 只需把移位改成 \(a+1\)。

这不等于完整 (90.1)：例如 \(q=2^a\) 时可提取的 10 的幂只有 1，
而 (90.1) 可以提取整个 \(2^a\)，还可同时利用分子的素数赋值。
也不能把 (104.1) 的一致正下界移植给 π；恰恰相反，若 π 全覆盖，
则对每个固定 \(m\ge1\) 都有 \(\inf_a\|m10^a\pi\|=0\)。

## 105. 全部素数赋值的定量反例：共享候选位

本节不对第 104 节的特定折纸数作额外假设。改用第 90 节的有理
中心分离，同时处理细分后的所有档。结果是一个**比 (90.1) 更强**
的逼近下界仍与零熵相容。它不是关于 π 本身的定量估计。

### 105.1 统一概率界

给定任意固定的 π 前缀（含整数部分 3）。其后只在预先选定的
位置独立等概率填 0 或 1，其余填 0。记所得数为 \(x\)。
小数位从 1 编号。设前 \(3N\) 位内，包含初始前缀在内，任意
连续 \(G(N)\) 位至少有一个随机位，且 \(G(N)\log N=o(N)\)。
只需对充分大的 \(N\) 成立。则几乎必然，对每对有限素数集
\(P,D\)，充分大的 \(q\) 及全部非零整数 \(a\)，有
\[
 \boxed{|x-a/q|>
 \frac{s_P(|a|)s_D(q)}{q^2}\,10^{-R_N},\qquad
 N=\lfloor\log_{10}q\rfloor,\quad
 R_N=4+G(N)\lceil(|P|+|D|+3)\log_2 N\rceil.} \tag{105.1}
\]
无须约分，也无须 \(P,D\) 不交。证明不使用任何关于 π 的预印本。

**分档。** 固定 \(N,P,D\)，设 \(t=|P|+|D|\)。若违反结论，
则 \(|x-a/q|\le |a/q|10^{-R_N}\)，故只需考虑 \(|a|\le8q\)。
按 \(s_P(|a|)=A,\ s_D(q)=B\) 的精确值分档。每个相关赋值
至多 \(O(N)\)，故至多 \(O_{P,D}(N^t)\) 档。每档的不同中心
间距大于 \(\Delta=AB\,10^{-2N-2}\)，因为交叉差是 \(AB\) 的
非零整数倍。坏半径至多为 \(\rho=\Delta\,10^{2-R_N}\)。

**条件概率。** 对非空档取
\(n=\max(0,\lceil-\log_{10}\Delta\rceil+1)\)。长 \(n\) 的前缀
柱长度至多 \(\Delta/10\)，故给定这个前缀后，至多一个中心的
坏区间可能相交。令 \(m=n+R_N-4\)。因 \(AB\ge1\)，有
\(n\le2N+3\)，故充分大时 \(m\le3N\)。又因
\(\Delta\le8\)，有 \(10^{-n}\ge\Delta/100\)，所以
\(10^{-m}\ge\rho\)。为严格分离，改在第 \(m-1\) 位前比较：
若两个延拓在 \(n+1,\ldots,m-1\) 中首次不同，二者距离至少为
\((8/9)10^{-(m-1)}>2\rho\)。因而至多一种随机位配置能命中。
这段有 \(G(N)\lceil(t+3)\log_2N\rceil-1\) 位，至少含
\(\lceil(t+3)\log_2N\rceil-1\) 个独立随机位。条件概率至多
\(2N^{-t-3}\)。对前缀取平均，再对各档求和，失败概率
\(O_{P,D}(N^{-3})\) 可求和。第一 Borel–Cantelli 引理及对可数
多个 \(P,D\) 取交即证。不同档、不同尺度的失败事件不必独立。

### 105.2 三种间距选择

在 \([2^j,2^{j+1})\) 中从段首每隔 \(g_j\) 位安排一个可选位，
前缀内的位除外。以下取非降正整数间距，且 \(g_j\to\infty\)。
每段末到下一段首的间距至多 \(g_j\)，故可取
\(G(N)=O(g_{\lfloor\log_2(3N)\rfloor}+1)\)，常数允许依赖前缀。
每个样本的语言熵均为 0：固定 \(h\)，足够靠后的相邻两可选位
除跨段间距外都相隔至少 \(h\)。跨段处至多有一对紧邻位置，故
尾部任意 \(k\) 位窗至多 \(2k/h+O(1)\) 个 1。按二项式计数再令
\(h\to\infty\) 即得零熵。也可在各段最后 \(g_j-1\) 位取消选位，
使跨段间距也至少 \(g_j\)，最大空档至多加倍。以下均采用此删位版，
有限个短段不影响结论。

1. 取 \(g_j=\max(1,\lceil\log_2(j+2)\rceil)\)。得到
   \(R_N=O_{P,D}(\log N\log\log N)\)，即损失为
   \((\log q)^{O_{P,D}(\log\log\log q)}\)。还可把 \(g_j\) 换成
   任意更慢的非降发散整数序列。对零熵样本，此证明未达到固定次幂的对数损失。
2. 取 \(g_j=\lceil 2^{\alpha j}\rceil\)，\(0<\alpha<1\)。则
   \(R_N=O_{P,D}(N^\alpha\log N)\)，且 \(p_x(k)=O(k^{1/\alpha})\)：
   从 \(2^j\ge k^{1/\alpha}\) 的首段起，每个 \(k\) 位窗至多一个 1，
   之前仅有 \(O(k^{1/\alpha})\) 个起点。因而任意固定
   \(\delta>0\) 可取 \(\alpha=1/(1+\delta)\)。
3. 取 \(g_j=\max(1,\lfloor 2^j/(j+1)^3\rfloor)\)，将有限个初值
   改为非降。则 \(R_N=O_{P,D}(N/(\log N)^2)\) 且
   \(p_x(k)=O(k(\log k)^3)\)。后者因为到
   \(2^j\asymp k(\log k)^3\) 时，取足够大的隐常数后间距已至少为 \(k\)。

这些概率空间均无原子，故可同时避开所有代数数以及第 90.3 节中
可数多个非恒零整函数的零点。不能由概率一直接声称样本可计算。

### 105.3 若只要求缺词，可以达到固定次幂的对数损失

不指定前缀，令所有小数位独立等概率取 0、1，此时 \(G(N)=1\)。
令 \(t=|P|+|D|\)，(105.1) 直接给出
\[
 |x-a/q|\gg_{P,D}
 \frac{s_P(|a|)s_D(q)}{q^2(\log q)^{(t+3)\log_2 10}}.
\]
它对每对固定素数集最终成立，却连数字 2 都不包含。若固定有限
π 前缀，只需取 \(G\) 为前缀长加 1，幂次乘上 \(G\) 即可。
这里不能宣称零熵；事实上每个二元有限词可通过不相交的独立试验
几乎必然命中，故无前缀时语言熵为 \(\log 2\)。

### 105.4 还差什么

前缀以后只含 0 和 1，故任意未在前缀出现且末位为 2 的词必然缺失。
这里控制了分子分母的任意固定素数集，包括不平衡的 \(2,5\) 赋值；
因此仅仅把单底移位换成完整双侧下界，甚至进一步给出 (105.1)
第一种速率，仍不能推出正语言熵。另一方面，第 104 节的严格线性
词数样本与本节的双侧样本并非同一个数。本节没有证明存在严格线性
词数且满足全部双侧界的数，也没有证明这两种性质不相容。

## 106. ATG 三点谱值：联合缺口与平移覆盖

采用 OpenAI [Arithmetic tensor geometry 原文](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L219-L252)
中 `thm:geometric-cost` 的普通复谱泛函部分。以下是本文推论，不是
预印本对 π 的结论。本节用二进制对数。取三点 \(A,B,C\)，
\(AC=BC=1,\ AB=2t,\ 0<t\le1\)，半周长 \(\Delta=1+t\)。
对任一兼容谱泛函 \(H\)，\(2^{H/\Delta}\) 在三方直和上可加，
在张量积上可乘，在各方分别施加线性映射时不增。对共享指标，
\(H\) 等于参与点的半周长乘指标的对数维数。

### 106.1 固定块长的精确变分式

设 \(r=2^k,s=5^k,D=rs\)，非空词集 \(S\subseteq\mathbb Z/D\)，
\(p=|S|\)。按中国剩余定理构造
\[
 T_S=\sum_{a\in S}e_{a\bmod r}\otimes e_{a\bmod s}\otimes e_a .
\]
全体词的张量 \(Y\) 经第三方换基就是 \(AC,BC\) 两条独立线，
故 \(H(Y)=\log D\)。令 \(\delta=\log(D/p)\)。则
\[
 \boxed{\delta-t\log p\ \le\ H(Y)-H(T_S)\ \le\ (1+t)\delta .}
 \tag{106.1}
\]
左端还可与零取最大值。事实上 \(T_S\) 既是 \(Y\) 的第三方投影，
又是三方共享同一个 \(p\) 值指标后分别重标号的结果。

右界用覆盖证明。在群 \((\mathbb Z/D)^n\) 中独立均匀平移
\(S^n\) 共 \(M=\lceil(D/p)^n(n\ln D+1)\rceil\) 次。未覆盖点数的
期望至多 \(D^n\exp(-M(p/D)^n)<1\)，故有全覆盖。每次平移
只需三方各自置换坐标；重复命中的点由第三方投影只留首次。
于是 \(Y^{\otimes n}\) 是 \(M\) 份 \(T_S^{\otimes n}\) 直和的限制，
故 \(nH(Y)\le nH(T_S)+\Delta\log M\)。除以 \(n\) 取极限即证。
这里的幂是独立选词，不假设实际语言允许任意拼接。

令 \(\mathcal P_t\) 为原文的全平面谱值上确界。因上述界一致，
\[
 \boxed{\sup_{0<t\le1}
 \frac{\mathcal P_t(Y)-\mathcal P_t(T_S)}{1+t}
 =\log(D/p).} \tag{106.2}
\]
上界由覆盖给出，下界令 \(t\downarrow0\)，无需谱泛函连续性。
甚至对十位只缺一词也可固定非退化三角形：取 \(t=10^{-12}\)，
只要 \(p<10^{10}\)，谱差至少
\(\log_2(10^{10}/(10^{10}-1))-10^{-12}\log_2(10^{10}-1)>1.1\cdot10^{-10}\)
比特。这是区分阈值，不是对 π 谱差的估计。

### 106.2 正三角形上两个投影都满的反例

按长度逐层串接数字 0 至 4 上的全部有限词，作为十进制小数。
每个 \(k\) 恰有 \(5^k\) 个词。两个不同词从个位起首次不同的位置
若为 \(j\)（从零起算），差为 \(10^j(d+10m)\)，其中
\(0<|d|\le4\)，故 5 赋值恰为 \(j\)。于是模 \(5^k\) 投影双射；
限制到 0、1 词，同理模 \(2^k\) 投影已满。

记模 \(r\) 各行词数为 \(d_i\)。因每列只出现一次，不同行在
三方都用不相交的基向量，故这是三方直和，每行是一条 \(BC\) 线。
在正三角形 \(t=1/2\) 上精确得到
\[
 H(T_S)=\tfrac32\log\sum_i d_i^{2/3}
 \le \log s+\tfrac12\log r .
\]
最后一步用凹性和 \(\sum_i d_i=s\)。所以谱差至少 \(k/2\) 比特。
此处直和公式不能推广到不同行共用列的一般词集。

### 106.3 对 π 的判定边界

两个模数是基向量标签，不是数域的两个赋值处。式 (106.2) 说明
这种归一化最优谱差精确重现词数缺口；它不能凭两个投影全满
认定联合覆盖。更直接地，第三方对其余两方的展平秩已经是 \(p\)。
若直接取 \(Z=T_S\) 代入 ATG 双误差定理，每个缺词坐标处
\(Y-Z=1\)，减去任意 \(2^q\) 的整数倍仍至少差 1（\(q\ge1\)），
最小相对误差仍为 \(\sqrt{1-p/D}\)。因此第 86.1 节的障碍未消失。
真正有用的下一步须从 π 的独立算术表示构造近似或控制谱差，
不能先把未知的词集作为证书输入。这里没有否定其他 ATG 编码。

## 107. 不输入词集的相位证书：轨道频率门槛恰为 \(10^k-1\)

这里的门槛指：对所有无理数，要求从 1 到某个上限的每个频率的
轨道平均都趋于零，保证所有 \(k\) 位词出现的最小上限。不是断言
对 π 的所有证明都要检查这么多频率。以下为独立推导，不需要 ATG 假设。

### 107.1 一个正弦向量和两档有限证书

设 \(q=10^k,\ k\ge1,\ m\ge q,\ l=m+1,\ \alpha=\pi/q,\ \beta=\pi/l\)。
记 \(e(u)=\exp(2\pi i u)\)，\(s_h=N^{-1}\sum_{n<N}e(h10^nx)\)。
为检测中心 \(c=(a+1/2)/q\) 的开区间，取
\[
 v_j=\sqrt{2/l}\sin((j+1)\beta)\quad(0\le j<m),\qquad
 P(z)=\sum_{j=0}^{m-1}v_j z^j,\quad z=e(u-c).
\]
令 \(K(u-c)=(\cos(2\pi(u-c))-\cos\alpha)|P(z)|^2\)。
区间外 \(K\le0\)。由正弦递推，
\[
 (\tfrac12(z+z^{-1})-\cos\beta)P(z)=\tfrac{v_0}{2}(z^{-1}+z^m).
\]
乘以 \(\overline P\) 再加 \(d|P|^2,\ d=\cos\beta-\cos\alpha>0\)，
可知 \(K\) 的未平移 Fourier 系数全非负。由 \(\sum v_j^2=1\)，
常数项为 \(d\)，非零频率系数总和以及最高一对的总和分别是
\[
 L=K(0)-d=\frac{4\sin^2(\alpha/2)}{l}\cot^2(\beta/2)-d,\qquad
 B=v_0^2=\frac2l\sin^2\beta .
\]
因此对每个中心，轨道上的平均至少为 \(d-L\max_{1\le h\le m}|s_h|\)。
正平均就保证命中；此处不要求 \(K\le1\)。

1. **较宽容的误差。** 取 \(l=7q/4\)。十位时只需
   \(\max_{1\le h\le17\,499\,999\,999}|s_h|<4.74\cdot10^{-11}\)。
   这是直接代入 \(d/L>4.74\cdot10^{-11}\)，比 (82.7) 同时减少
   频率数、放宽容差。
2. **最窄的连续窗口。** 取 \(m=q\)。因
   \(s_q-s_{q/10}=(e((q/10)10^Nx)-e((q/10)x))/N\)，
   最高一对的额外代价最多 \(2B/N\)。故
   \[
   \boxed{L\max_{1\le h<q}|s_h|+2B/N<d\quad\Longrightarrow\quad
   p_x(k)=q.} \tag{107.1}
   \]
   十位时 \(N\ge q\) 且最大值小于 \(2.46\cdot10^{-20}\) 即足够。
   这里减小窗口牺牲了约九个数量级的容差。

核算这些保守常数时可写 \(d=2\sin((\alpha+\beta)/2)\sin((\alpha-\beta)/2)\)，
其中 \(\alpha-\beta=\pi(l-q)/(ql)\)，避免两个近 1 数相减。
例如用 \(3.14159<\pi<3.14160\)、\(u-u^3/6\le\sin u\le u\)、
\(\cot u\le1/u\) 分别下估 \(d\)、上估 \(B,L\) 即可。

### 107.2 少检查一个频率就有单条无理轨道反例

令 \(r=q-1\)，\(W_j\) 为整数 \(1\le j\le r\) 补齐前导零的 \(k\) 位词。
第 \(b=1,2,\ldots\) 阶段依次写下 \(W_1^b,W_2^b,\ldots,W_r^b\)，
每一组后都加数字 1。每个周期词都含非零位，且分隔符阻止跨组零串，
故永远没有 \(0^k\)。因连续 9 的长度无界且 1 无限出现，所得数无理。

固定观察长度 \(J\)。到第 \(b\) 阶段末，离组尾不足 \(J\) 位的起点及
分隔符共 \(O(rb(J+1))\) 个，总长为 \(\Theta(rkb^2)\)；未完成的
最后阶段也只占 \(O(1/b)\)。组内其余起点与无限周期串的相位输入
相差至多 \(10^{-J}\)。无限周期串的起点为 \(j/r\)（模 1），
每个固定偏移 \(i\) 给出 \(10^ij/r\)，随 \(j\) 遍历完整网格，
因为 \(\gcd(10,r)=1\)。先令 \(b\to\infty\)，再令 \(J\to\infty\)，得
\[
 \lim_{N\to\infty}s_h=\mathbf1_{r\mid h}.
\]
所以前 \(q-2\) 个频率即使全部趋零也不够；而前 \(q-1\) 个趋零
由 (107.1) 足够。第 83 节使用的 \(q\) 点网格在乘 10 下会塌缩，
不能直接用作轨道极限反例。

### 107.3 π 的有理输入及精度限制

若已有 \(|\pi-A/Q|\le\eta\)，用模 \(Q\) 的 \(A10^n\) 算出有理轨道
的平均 \(\tilde s_h\)，则由单位圆弦长界
\[
 |s_h-\tilde s_h|\le\frac{2\pi h(10^N-1)}{9N}\eta .
\]
因此可在上述最大值上加相应误差后检验，无需事先知道出现了哪些词。
但用这条误差界在固定 \(q\) 下保证固定容差，要求
\(\eta=O_q(N10^{-N})\)，且命中全部词必有 \(N\ge q\)。
这仅是该传递估计所需的精度，不是一般算法的下界。
尚未从 π 的算术结构证明任一档所需的消去，也未用轨道扫描代替证明。

## 108. 有限频率的最优通用容差及十进制轨道的严格改进

沿用第 107 节记号。先不要求测度来自轨道，求所有避开长度 \(1/q\)
的指定开弧的概率测度中，\(\max_{1\le h\le m}|\widehat\mu(h)|\)
的最小值。平移不改变模长，故可把开弧中心移到 0。

### 108.1 通用界的闭式解

对 \(q\le m\le 2q-1\)，令 \(l=m+1,\ \alpha=\pi/q,\ D=1-\cos\alpha\)，
\[
 R=l+\cot(\alpha/2)\cot((l-q)\alpha/2).
\]
则上述最小值恰为 \(1/(R-1)\)。特别是 \(l=7q/4\) 时第二个余切为
\(\sqrt2-1\)，故第 107 节的十位容差可以从 \(4.74\cdot10^{-11}\)
提高到 \(4.965\cdot10^{-11}\)，无需增加频率。

**下界。** 取 \(v_j=1-\cos((j-l/2)\alpha)/\cos(l\alpha/2)\)，
\(0\le j\le l\)。两端为零，内部严格为正，余弦求和得
\(\sum_{j=1}^m v_j=R\)。令 \(P(z)=\sum_{j=1}^m v_jz^{j-1}\)，则
\[
 ((z+z^{-1})/2-\cos\alpha)P(z)
 =D\sum_{j=0}^{m-1}z^j+\tfrac12v_1(z^{-1}+z^m).
\]
在单位圆乘以 \(\overline P\) 得核 \(K\)。系数全非负，常数项
为 \(DR\)，系数总和为 \(DR^2\)。弧外 \(K\le0\)，故避弧测度必有
\(0\ge\int K\,d\mu\ge DR-DR(R-1)\max_{1\le h\le m}|\widehat\mu(h)|\)。

**达到下界。** 取形式矩泛函 \(\Lambda(f)=\int_0^1 f(u)\,du-f(0)/R\)。
这里只指定次数至多 \(m\) 的矩，不把有符号测度当作概率测度。
由 [Yang 与 Xie 的单弧截断矩定理 4](https://arxiv.org/pdf/1605.02431#page=12)，
在闭补弧上存在具有这些矩的正测度，只需核验以下两个矩阵半正定：

1. 普通矩阵 \(I_l-\mathbf1\mathbf1^*/R\)，由 \(R\ge l\) 即得。
2. 补弧由 \(g(u)=\cos\alpha-\cos(2\pi u)\ge0\) 定义。
   局部矩阵为 \(A+(D/R)\mathbf1\mathbf1^*\)，其中 \(A\) 是
   \(m\) 阶三对角阵，主对角为 \(\cos\alpha\)，上下副对角为 \(-1/2\)。
   其未修正特征值为 \(\cos\alpha-\cos(j\pi/l)\)，\(1\le j\le m\)，
   仅第一项为负。递推给出 \(Av=-D\mathbf1\)（只取内部向量），
   故 \(v^*Av=-DR<0\)。对任意 \(y\perp\mathbf1\)，\(y^*Av=0\)，
   因而 \(y^*Ay\ge0\)，否则出现二维负定子空间。修正矩阵消去
   \(v\)，在 \(\mathbf1^\perp\) 上二次型不变，两空间张成全空间。

所得正测度质量为 \(1-1/R\)，归一化后前 \(m\) 个非零正频率矩
全为 \(-1/(R-1)\)。特别地，\(l=2q\) 时直接取 \(2q\) 等分网格
删去中心后等权分布即可，此时通用最优容差为 \(1/(2q-1)\)。

### 108.2 利用移位关系严格超过通用界

取 \(k\ge2,\ l=2q,\ M=q/10,\ E=\max_{1\le h<2q}|s_h|\)。
对十进制轨道，有如下充分条件：
\[
 \boxed{(2q-1-M/600)E+M/N<1\quad\Longrightarrow\quad p_x(k)=q.}
 \tag{108.1}
\]
证明：把核除以常数项 \(2qD\)，记所得系数为 \(b_h\)。此时
\(v_j=1-\cos(j\alpha)\)，对 \(1\le h\le q\)，
\[
 b_h=\frac{\sum_{j=1}^{2q-1-h}v_j+v_h/2}{2q}\ge\tfrac12 .
\]
分子随 \(h\) 递减，在 \(q\) 处为 \(q\)。对每对 \(j,10j\)
（\(1\le j\le M\)）各取系数 \(1/4\)，一个频率最多被取两次。
在中心 \(c=(a+1/2)/q\) 平移后，以 \(s_j\) 替代 \(s_{10j}\)，
连同负频率每对误差至多 \(1/N\)。配对前每对的绝对值上界为 \(E\)，
配对后除误差外为 \(E|\cos(9\pi jc)|\)，节省至少
\(E(1-\cos(18\pi jc))/4\)。

令 \(\rho=\|9c\|\ge1/(2q)\)，因为分子 \(9(2a+1)\) 为奇数。
若 \(\rho\le1/(2M)\)，则
\[
 \sum_{j=1}^M(1-\cos(2\pi j\rho))
 \ge8\rho^2\sum_{j=1}^M j^2\ge M/150.
\]
否则几何和模长至多 \(1/\sin(\pi\rho)\le M/\sqrt2\)，最后一步用
\(\sin(\pi/(2M))\ge\sqrt2/M\)（在 \([0,\pi/4]\) 上取弦）。
故此时也至少节省 \(ME/600\)。合并剩余系数即得 (108.1)。

十位时，若某个 \(N\ge10^{15}\) 满足 \(E<5.0003\cdot10^{-11}\)，
即可证明全覆盖。这个容差严格超过同窗口的任意测度最优界，
但未证明是轨道最优界。也没有证明 π 满足该假设。改进来自
相位配对，并非从 π 的无理数度或 ATG 谱值自动得到。

## 109. 从 π 的逼近界直接得到 Fourier 矩阵下界

采用第 90.1 节所引 [Yu 预印本](https://arxiv.org/abs/2612.11441)
定理 1.1，仅用 \(P=\varnothing,D=\{2,5\}\)。本节不是对该预印本
的独立验证。与第 106 节不同，矩阵的构造不输入任何已出现的词。

### 109.1 允许频率和维数增长

记 \(e(u)=\exp(2\pi i u)\)，对正整数 \(h,m\) 定义
\[
 V_{n,j}=e(jh10^n\pi)\quad(0\le n<N,\ 0\le j\le m),\qquad
 G_{N,h,m}=V^*V,\qquad c_m=\frac{(6\cdot10^m)^{-2m}}{m+1}.
\]
若 \(H_N,M_N\ge1,\ B_N=1+M_N+\log_{10} H_N=o(N)\)，则
\[
 \boxed{\inf_{1\le h\le H_N,\ 1\le m\le M_N}
 \frac{\lambda_{\min}(G_{N,h,m})}{c_m\log(N/B_N)}
 \longrightarrow+\infty .} \tag{109.1}
\]
外层对数为自然对数。特别地，固定 \(0<\alpha<1\)，取
\(H_N=10^{N^\alpha}, M_N=1\)，二阶矩阵的较小特征值给出
\[
 \frac{N-\max_{1\le h\le10^{N^\alpha}}|S_h(N)|}{\log N}
 \longrightarrow+\infty . \tag{109.2}
\]
这里 \(S_h\) 如 (82.1)。即使在频率随 \(N\) 改变时也排除了
距离完全同相仅 \(O(\log N)\) 的情形。没有给出有效起始点。

**分离窗口。** 固定 \(0<\eta<1\)，令 \(t_n=h10^n\pi\bmod1\)，
\(\delta=10^{-m}/12\)。称起点 \(n\) 好，若 \(t_n,\ldots,t_{n+m}\)
两两圆周距离至少 \(\delta\)。坏起点必有
\[
 \|d_nt_n\|<\delta,\qquad d_n=10^j-10^i,\quad 0\le i<j\le m.
\]
故 \(t_n\) 距某个分母为 \(d_n\) 的有理点 \(r_n\) 小于
\(\delta/d_n\)，分母不必最简。若相邻起点都坏，则
\[
 \|10r_n-r_{n+1}\|<10\delta/d_n+\delta/d_{n+1}
 <1/(d_nd_{n+1}),
\]
最后一步用 \((10d_{n+1}+d_n)\delta<1\)。故二者模 1 相等。
误差在每一步精确放大十倍，因为放大后的绝对值仍小于 \(1/2\)。
若 \(a,\ldots,a+L\) 都坏，倒推得
\[
 \|d_a h10^a\pi\|< d_a\delta\,10^{-L}\le10^{-L}/12 .
\]
另一方面令 \(Q=d_a h10^a\)，由 (90.1) 对充分大的 \(Q\) 有
\[
 \|Q\pi\|>10^a Q^{-1-\varepsilon}
 \ge 10^{-\varepsilon a-(1+\varepsilon)B_N}.
\]
取 \(\varepsilon=\eta/8\)。当 \(a\ge 8B_N/\eta\) 且 \(a\)
超过只依赖 \(\eta\) 的常数时，\(L=\lceil\eta a\rceil\) 即矛盾。

**从分离到谱下界。** 对好起点的 \(m+1\) 个节点 \(e(t_{n+i})\)，
弦距至少 \(4\delta\)。每个 Lagrange 基多项式的系数一范数
至多 \(2^m/(4\delta)^m=(6\cdot10^m)^m\)，因为分子各线性因子
的一范数为 2。插值和 Cauchy–Schwarz 给出任意次数不超过 \(m\)
的多项式在这些节点的取值平方和至少为系数平方和的 \(c_m\) 倍。

从 \(a_0=\lceil\max(8B_N/\eta,C_\eta)\rceil\) 起，按
\(a_{i+1}=a_i+\lceil\eta a_i\rceil+M_N+1\) 分段（\(M_N\) 可取整数）。
增大常数 \(C_\eta\) 后 \(a_{i+1}\le(1+2\eta)a_i\)。
每个完整段都能容纳一整个好窗口，窗口可依赖 \(h,m\)。
于是每个 Gram 矩阵都至少得到
\(\lfloor\log(N/a_0)/\log(1+2\eta)\rfloor\) 份 \(c_m I\)。
因 \(a_0=O_\eta(B_N)\) 且 \(N/B_N\to\infty\)，(109.1) 左端
的下极限至少为 \(1/\log(1+2\eta)\)。最后令 \(\eta\downarrow0\)。

### 109.2 仅凭 (90.1) 不能加上指定的发散因子

给定任意 \(g(N)\to\infty\)，在第 90.2 节中取非降发散函数
\(f(n)=\max(1,\sqrt{\inf_{t\ge n}g(t)})\)（先把 \(g\) 截到至少 1）。
由该构造得到满足全部双侧界的缺词数 \(x\)，可保留任意固定 π 前缀。
前 \(N\) 位中非零位至多 \(O(1+f(N)\log N)\)，这是逐段相加，
而非由词复杂度猜测。设小数位为 \(b_j\)，则
\[
 \sum_{n<N}\{10^nx\}
 =\sum_{n<N}\sum_{j>n}b_j10^{n-j}
 \le \tfrac19\sum_{j\le N}b_j+\tfrac{10}{9}.
\]
所以对每个固定 \(h\ge1\)，由 \(1-\cos u\le |u|\) 得
\[
 0\le N-\left|\sum_{n<N}e(h10^nx)\right|
 \le O_h(1+f(N)\log N)=o(g(N)\log N).
\]
这也上界了任意 \(m\ge1\) 的相应最小特征值，只需限制到前两列。
因此固定维数、固定频率时，(109.1) 的超对数增长不能仅凭双侧
Ridout 不等式提升到任何预设的更快发散速率。这里的反例依赖
\(g\)，不是一个数同时击败所有 \(g\)。对 π 本身，(109.2) 仍与
\(|S_1(N)|/N\to1\) 相容，离第 108 节所需的消去有实质距离。

## 110. 候选定量改进：单次换基和坏尺度的打包

本节是待独立复核的推导，不是所引论文的原结论。输入是
[OpenAI 插值证明](https://github.com/openai/math/blob/main/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/build/sections/interpolation.tex)
及 [Yu 预印本](https://arxiv.org/pdf/2612.11441) 的引理 2.2、命题 2.3、
引理 3.1、3.2 和命题 3.3 的证明。**不**把 (90.1) 中的无效阈值
当作可随误差指数一致使用的常数。以下对数为自然对数。

目标是对固定 \(0<\alpha<1\)、固定正整数 \(r\)，证明
\[
 \inf_{1\le h\le10^{N^\alpha}}\lambda_{\min}(G_{N,h,r})
 \gg_{\alpha,r}\frac{(\log N)^{5/4}}{\log\log N}. \tag{110.1}
\]
取 \(r=1\) 即对 (109.2) 分子的定量下界。这里 \(r\) 是 Fourier
次数，以下 \(m\) 是插值维数，两者无关。

### 110.1 插值只需相邻权重比足够大

沿用 OpenAI 源码 `geom:sigma`、`geom:constant`、`geom:all-bases`
的记号。假设 \(w_0\ge v_0\)，\(v_i=w_i/\theta\) 对 \(i>0\)，
\(C_*=\max_{1\le k\le m}2k!((m+2)/\sigma)^k\)。保留其余假设，把
`geom:separation` 换为
\[
 w_i>R w_{i-1},\qquad R=2C_*\theta^{-m},\quad 1\le i\le m .
 \tag{110.2}
\]
理由如下。原证明在持久分支的法空间上得到对每个坐标法基 \(A\)
和标架法基 \(B\) 均有 \(\prod_A w_a\le C_*\prod_B v_b\)。
只要 \(A=B-\{j\}+\{i\}\) 且 \(i>j\)，两积之比至少
\(\theta^m w_i/w_j>C_*\)，即矛盾。需检查原文用分离的两处：

1. 在 \(Y\ne0\) 的法空间，正指标的两套向量完全相同。取最大的
   非零正指标 \(i\)，假设某标架基 \(B\) 不含它。把 \(D_i\) 在
   \(B\) 中展开，替换任一非零系数对应的指标 \(j\)，得到标架基
   \(B'\)。必有 \(j<i\)，因为更高正指标在法空间中全为零。
   若 \(0\notin B'\)，它已是坐标基。否则保留 \(B'\) 的所有
   正指标，从整套坐标向量中任选一个补成坐标基 \(A\)。补入指标
   的权重至少为 \(w_0\)，故总有
   \(\prod_A w_a\ge\prod_{B'}w_b=(w_i/w_j)\prod_B w_b\)，
   与 `geom:all-bases` 矛盾。故每个标架基都含
   \(i\)，后续对数微分的留数论证不变。
2. 在 \(Y=1\) 的纤维中两套向量相同。若基不唯一，在一个基中
   展开另一基独有的一个向量，替换任一非零系数对应的向量即可
   得到相差一次交换的两个基。让较大指标在 \(A\) 侧即矛盾。

其余步骤，包括由曲线不等式得到充分大可整除次数上的满射，
不使用更强的权重分离。因此 (110.2) 足够，且
\(\log R=O(m\log m)\) 当 \(\sigma=1/(100m),\ \theta>1/2\)。

### 110.2 有限组逼近的排斥引理

令整数 \(J\) 足够大，\(t=1/J,\ m=1000J^2\lceil\log J\rceil\)，取
\[
 \theta=1-2t,\quad A=1-t-t^2,\quad B=1-t-3t^2/4,\quad
 C=1+t+3t^2/2,\quad \eta=t^2,\quad \nu=1+8t .
\]
令 \(K=\lfloor C^m\rfloor,\ w_0=B^{-m},\ v_0=2K\theta^m w_0\)，
\(F=J^4,\ \sigma=1/(100m)\)，按 (110.2) 取 \(R\)。
不存在 \(m\) 组正整数 \(p_i,q_i\) 同时满足
\[
 w_i=\lceil\log q_i\rceil>R w_{i-1},\quad
 10^{b_i}\mid q_i,\quad b_i\log10\ge(1-t^2)w_i,\quad
 |\pi-p_i/q_i|\le q_i^{-\nu},\qquad b_i\in\mathbb N . \tag{110.3}
\]
这里不要求约分。证明只用分母行展开，无须对分子做素数定向。

**参数预算。** \(B/A,C\theta/B,1/(CB),1/(CA)\) 的展开均为
\(1+c t^2+O(t^3)\)，依次 \(c=1/4,1/4,1/4,1/2\)，故各自的
\(m\) 次幂最终都超过 \(J^{100}\)。且 \(C\theta=1-t+O(t^2)\)，
故 \(v_0/w_0\to0\)，两个插值体积比 \(K\theta^m\) 和
\(K(w_0/v_0)\theta^m\) 分别趋于 0 和恒为 \(1/2\)，乘上
\((1+3\sigma)^{m+1}\) 后仍小于 1，且 \((1+\sigma)\theta<1\)。
取 Yu 第 2.2 节的中心 \(2\mathrm i j p_i/q_i\)，每一坐标随 \(j\)
互异。由 110.1 得到非零满行子式。此时才令次数 \(H\to\infty\)，
固定 \(J\) 和全部逼近对，无须控制满射所需的最小次数。

记矩阵行数为 \(M\)，\(u=\bar w_H\in[0,\theta]\)，\(a=A(1-\eta)\)。
由 Yu 引理 2.2，解析碰撞比与分母低权标签比分别满足
\[
 \lim_{H\to\infty}\frac{\eta^2 M}{H N_A(H)}
 =\frac{\eta^2}{2(m+1)}(B/A)^m,\qquad
 \lim_{H\to\infty}\frac{N_{\rm den}(H)}M=2(m+1)KA^m .
\]
前者乘 \((\log2)/4\) 后最终大于 2，后者小于 \(\eta/2\)。
命题 2.3、3.3 的误差和为
\[
 O\left(\frac{\nu}{F}+\frac{1+Fm}{v_0}+
 \frac K{w_0}+\frac{1+\nu+\log K}{\min_i w_i}\right)=o(t^2)
\]
（随 \(J\) 增长）。故归一化对数行列式上界为
\(\max\{-3/2,-\nu(a-u)\}+o(t^2)\)，其中次数余项可对每个
固定 \(J\) 先压到 \(t^3\) 以下。

**算术下界。** 在 Yu 式 (3.3) 中直接提取公底 10 的幂，置
\(e(\gamma)=\sum_i b_i\gamma_i\)。每个标签 \(\gamma\ge\beta\)
的系数含 \(10^{e(\gamma)-e(\beta)}\)，因为清分母后的截断对数
系数为整数，而 \(10^{b_i}\mid q_i\)。高权标签有
\(e(\gamma)\log10>(1-t^2)AH\)，行扣除满足
\(e(\beta)\log10\le w\cdot\beta\)。由引理 3.1（环元可取 10）
和命题 3.3 的逆缩放，归一化下界为
\[
 -1+u+(1-t^2)a-u-o(t^2)=-1+(1-t^2)a-o(t^2).
\]
这里无需分子低权标签比。下界主项大于 \(-1\)，与第二个上界
主项之差至少
\[
 (1-t^2)a-1+\nu(a-\theta)=3t^2+O(t^3)>2t^2.
\]
两界矛盾，证毕。这一步需要的是一组分离的坏逼近，未声称
任意单个大分母都满足有效的 Ridout 下界。

### 110.3 在对数尺度上扣除全部坏段

固定 \(\alpha<\beta<1\)，令
\(J=\lfloor(\log N)^{1/4}/\log\log N\rfloor\)，按 110.2 选参数。
从 \(s_0=\lceil N^\beta\rceil\) 起，递推
\[
 L_i=\lceil 12s_i/J\rceil,\qquad s_{i+1}=s_i+L_i+r+1 .
\]
只取 \(s_{i+1}\le N\) 的完整段。相邻起点的对数差在
\([6/J,14/J]\) 内，故有 \(\gg_\beta J\log N\) 段。
对每个给定的 \(h\le10^{N^\alpha}\)，若某段前 \(L_i+1\) 个
起点均非第 109 节的好起点，则同节倒推给出
\[
 Q_i=d_i h10^{s_i},\qquad 1\le d_i<10^r,\qquad
 \|Q_i\pi\|\le10^{-L_i}/12 .
\]
取最近整数为分子。因
\(\lceil\log Q_i\rceil/(s_i\log10)=1+O_r(N^{\alpha-\beta})\)，
充分大时满足 (110.3) 中除权重分离外的所有条件，取 \(b_i=s_i\)。
首权重也已大于 \(Rw_0\)，因为
\(\log(Rw_0)=O(m\log m)=o(\log N)\)。

按起点递增贪心取首个坏段，每选一次删除起点不超过该起点
\(3R\) 倍的其余后续坏段。所选权重比严格大于 \(R\)，故所选
不足 \(m\) 段。每次含自身至多删除 \(1+J\log(3R)/6\) 段。
总坏段数为 \(O(Jm^2\log m)=o(J\log N)\)，因为
\(m^2\log m=O(J^4(\log J)^3)=o(\log N)\)。这些估计一致于 \(h\)。
每个剩余段含一个独立于其他段的完整好窗口，按第 109 节插值
贡献至少 \(c_r I\)，相加得到 (110.1)。

另一个可检验推论：取 \(h=1,r=1\)，若从某起点起接下来四位
相同，则该轨道点距某个 \(d/9\) 至多 \(10^{-4}\)，相邻轨道点
圆周距离至多 \(9\cdot10^{-4}<1/120\)，起点不可能好。因此
前 \(N\) 位中相邻数字变化次数也应有 (110.1) 右端量级的下界
（每次变化至多计三次，尾端丢弃至多三个起点）。

本节未重放 Lean，亦未找到外部对这一修改的独立验证。第 109.2 节
的反例不矛盾：本节用的是同时排除有限组逼近的插值论证，不仅是
最终的 (90.1)。所得下界仍为 \(o(N)\)，不能据此声称命中指定区间。

## 111. 从有限组排斥到有位置限制、有纠错距离的不同词

以下依赖第 110 节的候选插值改进，复核状态相同。相较第 95 节，
块数现在能预先指定且同时控制汉明距离，代价是只保证对数密度一。
沿用第 94 节从零起算的数字串记号，令
\[
 U_n=\frac{n^{1/4}}{(\log n)^{5/4}},\qquad n=\lfloor\log_2 k\rfloor .
\]
忽略有限个初始尺度。除去满足
\[
 \sum_{\substack{k\le X\\k\ {\rm exceptional}}}\frac1k
 =O\left(\frac{\log X}{\log\log X}\right) \tag{111.1}
\]
的一组块长，对**所有**正整数 \(M\ge2,H\ge1\) 且 \(MH\le U_n/64\)，
任意偏移 \(0\le s\le Mk\)，从 \(s\) 起前 \(M\) 个不重叠的
\(k\) 位块两两汉明距离至少 \(H\)。例如 \(M=H=\lfloor\sqrt{U_n}/8\rfloor\)。

### 111.1 允许截去分母中多余的 10 次幂

令 \(D\) 为充分大的二次幂，取第 110 节参数 \(J=64D\)，但改用
\[
 \tau=1-1/(3D),\qquad \nu=1+1/(2D).
\]
对 \(w_i=\lceil\log q_i\rceil>Rw_{i-1}\)，若
\(10^{b_i}\mid q_i,\ b_i\log10\ge\tau w_i\)，令
\(b'_i=\lfloor\tau w_i/\log10\rfloor\)。用 \(b'_i\) 代替 \(b_i\)
提取公因子后，每个比例 \(b'_i\log10/w_i\) 在
\([\tau-t^2,\tau]\) 内，因为 \(w_i>Rw_0\gg t^{-2}\)。
高标签和行扣除于是给出下界主项
\(-1+(\tau-t^2)a+(1-\tau)u\)。它大于 \(-1\)，与第二个解析
上界主项之差在 \(u=\theta\) 时最小，等于
\[
 (\tau+\nu)a-(\tau+\nu-1)\theta-1-t^2a
 =\tfrac{17}{3}t^2+O(t^3).
\]
故第 110.2 节的矛盾仍成立。关键是行扣除也按截后的比例估计，
否则会平白损失 \(O(t)\)，淹没 \(t^2\) 级的正差。

### 111.2 对数尺度上的近邻重复计数

令 \(L=2^b\)。称 \(b\) 坏，若存在相同的两个 \(L\) 位词，起点为
\(u,v=u+d\)，其中 \(1\le d\le L/4,\ v\le U_b L\)。则
\[
 \#\{b\le Y:b\text{ 坏}\}=O(Y/(\log Y)^2). \tag{111.2}
\]
对有界的 \(v/L\)，第 90.1 节已排除充分大的尺度。其余按
\(D\le v/L<2D\) 分档，\(D\) 取二次幂。取
\(q=10^u(10^d-1),\ w=\lceil\log q\rceil\)，相同词推出
\(\|q\pi\|<10^{-L}\)。由 \(q<10^v\) 得最近整数 \(p\) 满足
\(|\pi-p/q|<q^{-1-1/(2D)}\)。又因
\[
 u\log10\ge(v-L/4)\log10\ge(1-1/(3D))(v\log10+1)\ge\tau w
\]
（\(L\) 充分大且 \(v\ge DL\)），恰可用 111.1。

固定 \(D\)，每个有见证的 \(b\) 只取一组。\(w\asymp D2^b\)，
隐常数绝对。先丢弃 \(w\le Rw_0\) 的 \(O(m\log m)\) 个尺度；
其余按 \(b\) 递增贪心抽取，间隔
\(\lceil\log_2 R\rceil+5\) 即保证权重比大于 \(R\)
（例如 \(D2^b\le w\le6D2^b\)）。因此抽不到 \(m\) 个，
每档总计 \(O(m^2\log m)=O(D^4(\log D)^3)\)。将二次幂档求和至
\(D\le U_Y\) 得 (111.2)，这里及下文只用 \(U_n\) 最终递增。

### 111.3 由近邻重复控制汉明距离

设 \(T=2^n,\ T\le k<2T\)。先剔除那些存在坏 \(b\) 满足
\(n-\lceil\log_2 U_n\rceil-3\le b\le n\) 的整段 \(n\)。
由 (111.2)，到 \(n\le Y\) 至多丢掉 \(O(Y/\log Y)\) 段，
因为每个坏 \(b\) 至多影响 \(O(\log Y)\) 段。

在剩余段，若两块距离小于 \(H\)，把两块分别按相同边界分为
\(H\) 个长度差至多 1 的部分，至少一对部分完全相同。取
\[
 b=\lfloor\log_2(T/(2H))\rfloor,\qquad L=2^b .
\]
相同部分长至少 \(2L\)，且 \(T/(4H)<L\le T/(2H)\)，故此 \(b\)
不坏。得到两个相同的 \(2L\) 位窗，源起点 \(u\)，位移 \(z=jk\)
其中 \(1\le j<M\)，两起点均小于 \(4MT\)。

按 \((\lfloor4u/L\rfloor,\lfloor4z/L\rfloor)\) 分箱。同箱若有
两种不同位移 \(z,z'\)，从两个源窗的较晚起点 \(v\) 开始取
公共的 \(L\) 位，则 \(v+z,v+z'\) 处出现相同词，间距小于
\(L/4\)。两起点均小于 \(8MT<32MHL\le U_n L/2\le U_bL\)，
最后一步因 \(b=n-O(\log n)\)。这与 \(b\) 不坏矛盾。

固定 \(M,H\)，箱数 \(O((MH)^2)\)，每箱唯一可能的位移至多
对应 \(M\) 个候选 \(k\)。粗略对 \(O(U_n^2)\) 对参数求并，
段内至多有 \(O(U_n^5)\) 个例外块长，权重总和
\(\sum_n O(U_n^5/2^n)<\infty\)。每个被整段剔除的 \(n\) 则至多
贡献 1。取 \(Y=\lfloor\log_2 X\rfloor\) 即得 (111.1)。

这是早期指定位置上的分离，不是 \(p_\pi(k)\) 超线性增长的证明。
即使 \(M,H\) 同时发散，也没有指定其中任意一块的取值，更不能
把渐近例外集估计直接用于 \(k=10\)。

## 112. 有限组排斥的精确量级：零熵反例与匹配下界

本节把 (110.3) 的排斥结论记作条件甲，把 111.1 的排斥结论记作
条件乙，即分别对所有充分大的 \(J\) 和 \(J=64D\)（\(D\) 为二次幂）
禁止相应的 \(m\) 元组。只讨论这两条**结论**，不假定一般的行列式
不等式也适用于其他数。设
\[
 f(y)=y^{1/4}/(\log y)^{3/4},\qquad
 T(N)=(\log N) f(\log N).
\]
只在足够大的参数上使用。以下反例与条件推论均不依赖第 110 节
插值修改的正确性；把条件代入 π 则仍依赖该修改。

### 112.1 条件甲直接给出 \(T(N)\) 下界

在 110.3 中改取 \(J=\lfloor c f(\log N)\rfloor\)，其中常数 \(c>0\)
依赖 \(\beta\)。由 \(m=1000J^2\lceil\log J\rceil\) 及 (110.2)，
\[
 m\log(3R)=O(J^4(\log J)^3)=O(c^4\log N).
\]
对 \(0<c\le1\) 隐常数一致。首权重条件仍成立。取 \(c\) 足够小使
被删段数 \(m(1+J\log(3R)/6)\) 不及完整段数的一半，无需小量
估计。故 (110.1) 的右端可换成 \(T(N)\)，即分母改为
\((\log\log N)^{3/4}\)。特别地，满足甲的无理数在前 \(N\) 位
至少有 \(\gg T(N)\) 次数字变化，且对固定 \(h\ge1\)，
\(N-|S_h(N)|\gg T(N)\)。这里 \(S_h\) 改用相应的数作输入。

### 112.2 同时满足甲、乙和 (90.1) 的稀疏构造

可保留任意固定 π 前缀。其后只用 0、1，未指定位填 0。
目标是每个位置段 \([2^j,2^{j+1})\) 中仅有 \(O(f(j))\) 个可选位。
先说明何时只需排除**单个**坏逼近。记 \(w=\lceil\log q\rceil\)，
若有甲或乙禁止的整组，则最后一对满足 \(w_m>R^m w_0\)。由
\(C_*\ge ((m+2)/\sigma)^m\) 可得
\[
 \log w_m>m\log R\ge m^2\log m\ge J^4(\log J)^3 .
\]
若 \(2^j\le\log_{10} q_m<2^{j+1}\)，则最终
\(j\ge J^4(\log J)^3\)，故 \(J\le 4 f(j)\)（代入右端最小的
\(j\) 并用最终单调性）。于是只需在每个大 \(j\) 同时排除
所有充分大的 \(J\le 4 f(j)\) 的单个坏逼近。

写 \(U=2^j,\ x_0=\log_{10}q\in[U,2U)\)，令 \(b\) 为使
\(10^b\mid q\) 的最大整数，\(y=x_0-b\)。两类坏逼近均满足
\[
 0\le y\le 22 x_0/J,\qquad
 |x-p/q|\le 10^{-(x_0+y+6U/J)}. \tag{112.1}
\]
确实甲给出 \(y\le x_0/J^2,\ \nu-1=8/J\)，乙给出
\(y\le64x_0/(3J),\ \nu-1=32/J\)。两者都有所需余量。

**为一档分配一位。** 按二次幂 \(P\le J<2P\) 分组，取
\(P\ge256,\ P\le4f(j)\)，令 \(d=U/(32P)\)。按
\(i=\lfloor x_0/d\rfloor,\ l=\lfloor y/d\rfloor\) 分档，
故 \(32P\le i<64P,\ 0\le l\le1408\)。同档两个不同有理中心
之差至少为
\[
 10^{\min(b,b')-x_0-x'_0}\ge10^{-(i+l+3)d},
\]
因为交叉差被 \(10^{\min(b,b')}\) 整除。由 (112.1)，坏半径
至多 \(10^{-(i+l+96)d}\)。给这个档的专属位置为
\[
 n=(i+l+4)d+d/2+4l+2(j\bmod2).
\]
对充分大的 \(j\)，所有 \(d\) 均为大于 \(2^{16}\) 的二次幂，
故 \(n\) 是偶数且在 \(((i+l+4)d,(i+l+5)d)\) 内。决定第 \(n\)
位前，前缀柱长 \(10^{1-n}\)，加两倍坏半径仍小于中心间距。
故至多一个中心相关，选 0 或 1 至少一种可避开其全部坏区间，
因为两种延拓相距至少 \((8/9)10^{-n}\)。

**位置不冲突。** 每个 \(n\in[2^j,2^{j+2})\)，不同 \(j\) 只有
相邻段可能冲突，由模 4 区分。固定 \(j\)，不同 \(P\) 的网格中点
是不同二次幂步长的奇数半倍，间距至少为较小步长的一半，大于
所有附加偏移。相同 \(P\) 的不同中点也不冲突；中点相同则
由 \(4l\) 区分。按 \(P\) 求和只用 \(O(f(j))\) 个偶数位。

**其余双侧任务。** 每个 \([2^j,2^{j+1})\) 再均匀布置
\(\lfloor f(j)\rfloor\) 个奇数位置（等距网格向上取到最近奇数）。
这些位置在任意固定比例区间 \([cU,d'U]\)，\(0<c<d'\)，
数目随 \(U\to\infty\) 发散。仅对这列位置按第 90.2 节第四步
分配全部 (90.1) 任务，保留序号为奇数的位置自由。两套任务统一
按位置递增执行；各自避让对所有后续二元延拓有效。故可得连续统
多个超越数，全部满足甲、乙和全部固定素数集的 (90.1)。

### 112.3 对 Fourier 证书和词数的限制

前 \(N\) 位非零数为 \(O(\sum_{j\le\log_2N} f(j))=O(T(N))\)。
第 109.2 节的尾和估计与 112.1 合并，得对每个固定 \(h\ge1\)
\[
 \boxed{N-|S_h(N)|\asymp_h T(N),\qquad |S_h(N)|/N\to1.}
\]
相邻数字变化次数也是 \(\asymp T(N)\)。此外，该构造有零语言熵：
对长度 \(k\) 的窗，若起点小于 \(k\)，直接用前 \(2k\) 位计数；
否则至多跨两个二进段。段号 \(j\le2\log_2 k+2\) 时可选位至多
\(O(f(2\log_2 k+2))\)。更远处，同一个 \(j\) 的所有偶数位网格
中点彼此相距至少 \(2^j/(256f(j))\)，每个中点至多对应 1409 位；
奇数位间距也超过 \(k\)。来自前一段的偶数位同理。故任意窗中
至多 \(O(T(2k))=o(k)\) 个非零位，由二项式计数得零熵。

这严格区分两件事：有限组排斥确实比 (90.1) 多给出一个确定速率，
但即使加上乙和全部双侧界，仍与每个固定频率几乎完全同相相容。
不指定前缀时甚至可以漏掉数字 2。这个反例不否定 π 的全覆盖；
若继续用行列式，必须利用未被甲、乙保留的信息。

## 113. 保留各坐标实际误差的行列式估计

直接从 [Yu 预印本](https://arxiv.org/pdf/2612.11441) 式 (2.5)、
命题 2.3 与第 3 节出发。以下为本文推导，假设固定参数后在无界的
次数 \(H\) 上有非零满行子式，不需要第 110 节修改后的分离阈值。
这里分析的对象是插值行列式，不是第 106 节的 ATG 谱泛函。

### 113.1 换成完整对数，满行子式原值不变

沿用原文 \(w_i=\lceil\log q_i\rceil,\ r_i=2\mathrm i p_i/q_i\)，
列为 \(P=Y^hX^\alpha\)，\(w_0h+w\cdot\alpha\le H\)，行取**全部**
\((j,s,\beta)\)，其中 \(0\le j<K,\ v_0s+w\cdot\beta/\theta<H\)。
第 \(j\) 组取 \(P(1+t,jr+G(t)+u)\) 的 \(t^su^\beta\) 系数。
若 \(G_i-\log(1+t)\) 的最低次数乘 \(v_0\) 至少为 \(w_i/\theta\)，
将 \(G_i\) 全换为完整对数不改变任何满行子式。

证明：在截去权重 \(\ge H\) 的商环上，代换
\(u_i\mapsto u_i+G_i-\log(1+t)\) 良定义，且除原项外每一项的
\(u\) 总次数严格下降。故代换矩阵为对角全 1 的三角阵。再作
\(t=\exp z-1\)，也因其首项为 \(z\) 而行列式为 1。两次都是每个
\(j\) 组的完整行变换，任取同一组列的方阵行列式精确不变。
若删去部分行则不保证成立。于是解析侧可用完整对数，算术侧仍可
取原截断，甚至可取 \(T_i=\lceil w_i/(\theta v_0)\rceil\)。

### 113.2 联合计数而不按最差误差分档

设 \(K\ge2,\ w_*=\min_i w_i,\ R_0=100K,\ \lambda=\log 2\)，
定义有效指数及均值
\[
 d_i=-\frac{\log(2K|\pi-p_i/q_i|)}{w_i}>0,\qquad
 \bar d=m^{-1}\sum_i d_i,\qquad g=(\prod_i d_i)^{1/m}.
\]
以下只取 \(q_i=10^{n_i}\)，\(n_i\ge1\)。令 \(M\) 为总行数，
\(\Delta_H\) 为任一非零满行子式。则
\[
 \limsup_{H\to\infty}\frac{\log|\Delta_H|}{MH}
 \le E+\frac{m\theta\bar d}{m+2}-A,\qquad
 E=\frac{R_0}{w_0}+\frac{\log(4R_0)}{w_*},\quad
 A=\frac{m+1}{m+2}
 \left(\frac{\lambda K\theta^m g^m}{v_0}\right)^{1/(m+1)} .
 \tag{113.1}
\]
极限均沿有相应子式的次数取。证明：令 \(\omega=2\pi\mathrm i\)，
\(f_{a,P}(Z)=[u^a]P(e^Z,Z+u_1,\ldots,Z+u_m)\)，
\(\epsilon_i=j(r_i-\omega)\)。113.1 小节的代换使行精确等于
\[
 \sum_{a\ge\beta}\binom a\beta\epsilon^{a-\beta}
 [z^s]f_{a,P}(j\omega+z).
\]
因此原文的截断尾误差消失。把 \(f\) 按 \((Z/R_0)^n\) 展开；
由 \(|Z|=R_0\) 上的 Cauchy 估计及两个二项式系数，除
\(\exp(HE)\) 外，每对标签 \((a,n)\) 的代价因子至多
\[
 \exp\left(\sum_i d_iw_i\beta_i-\sum_i d_iw_i a_i-\lambda n\right).
\]
这里对 \(z\) 取单位圆，因 \((2\pi(K-1)+1)/R_0<1/2\)。
相同 \((a,n)\) 的列系数向量完全相同，故非零项需 \(M\) 个不同
标签。令代价 \(c(a,n)=\sum_i d_iw_i a_i+\lambda n\)。将标签
放宽为任意非负整数点，取最便宜 \(M\) 个，记代价和为 \(C_M\)。
对任意固定 \(0<\delta<1\)，全部有序互异选择的指数权重和至多
\[
 e^{-(1-\delta)C_M}\left(\sum_{a,n}e^{-\delta c(a,n)}\right)^M .
\]
括号与 \(H\) 无关，行列式展开的 \(M!\) 也仅贡献 \(o(MH)\) 的对数。
由单纯形体积，代价 \(\le x\) 的标签数渐近为
\(x^{m+1}/((m+1)!\lambda\prod_i d_iw_i)\)。结合 Yu 引理 2.2
的 \(M\) 渐近，第 \(M\) 个代价除以 \(H\) 趋于
\((\lambda K\theta^m g^m/v_0)^{1/(m+1)}\)，前 \(M\) 个的平均
再乘 \((m+1)/(m+2)\)。行单纯形的重心给出每个 \(w_i\beta_i/H\)
平均趋于 \(\theta/(m+2)\)。最后令 \(\delta\downarrow0\) 即证。

### 113.3 算术侧与可检出的最小增益

置 \(\tau_i=n_i\log10/w_i\le1\)，取原文 \(F>2/\theta\)，
\(E_D=4(\log2)Fm/v_0\)。则
\[
 \liminf_{H\to\infty}\frac{\log|\Delta_H|}{MH}
 \ge -1+B-E_D,\qquad
 B=\frac{m}{m+1}
 \left(\frac{\theta^m w_0\prod_i\tau_i}{(m+1)v_0}\right)^{1/m}.
 \tag{113.2}
\]
确实，清分母后用 Yu 式 (3.3) 的分母展开。每个非零行列式项
必须取互异的 \((j,k,a)\)，\(0\le k\le H/w_0\)，其 10 次幂
至少为 \(\sum_{\rm rows} n\cdot(a-\beta)\)，这里 \(n=(n_i)_i\)。
取最小总幂得到公共整除因子，逆缩放时行的 \(\beta\) 扣除精确
抵消，列代价每列至多 \(H\)。原文清截断对数分母代价至多
\(E_D MH\)。对 \(\sum_i \tau_i w_i a_i\) 取最便宜 \(M\) 个标签，
每个 \(a\) 允许 \(K(\lfloor H/w_0\rfloor+1)\) 次，单纯形平均
同上，维数改为 \(m\)，即得 \(B\)。

要让这两条估计产生严格矛盾，必须
\[
 A+B>1+E+E_D+\frac{m\theta\bar d}{m+2}.
\]
在原文体积条件 \(K\theta^m<1,\ K\theta^m w_0/v_0<1\) 下，这要求
\[
 \boxed{\bar d>1+2/m.} \tag{113.3}
\]
证明：令 \(x=K^{1/m}\in(1,1/\theta)\)。算术几何平均不等式给出
\[
 A\le\frac{m\theta x\bar d+\lambda/v_0}{m+2},\qquad
 B\le\frac{m}{(m+1)x}.
\]
因 \(E_D>\lambda/((m+2)v_0)\)，必须有
\[
 \frac{m\theta(x-1)\bar d}{m+2}+\frac{m}{(m+1)x}>1 .
\]
左边关于 \(x\) 凸，在 1 处小于 1，在 \(1/\theta\) 处若
\(\bar d\le1+2/m\) 也至多为 \(1-\theta/(m+1)\)，故不可能。

取 \(p_i=\lfloor10^{n_i}\pi\rfloor\)。若其后连续零位数为 \(L_i\)，
则 \(d_i\le1+(L_i+1)/n_i\)，故 (113.3) 要求
\(\sum_i(L_i+1)/n_i>2\)。两个位置后出现相同的非零开头长词，
虽使两段尾数之差很小，却不增加各自的 \(L_i\)。当所有 \(L_i=0\)
且 \(\sum_i1/n_i\le2\) 时，无论这些词多长，上述联合估计都
无法导出矛盾。障碍在对 \(\epsilon^{a-\beta}\) 逐项取模；精确行
变换本身没有抹去相位。这不是任意行列式方法的必要条件，也不
是对 π 的缺词或覆盖结论。

## 114. 不先取模：尾数碰撞能否成为行列式因子

从 [Yu 的行平移公式](https://arxiv.org/pdf/2612.11441#page=10)
和第 113.1 节出发。设 \(q_i=10^{n_i}\)，位置严格递增，
\(p_i=\lfloor q_i\pi\rfloor,\ T_i=q_i\pi-p_i,\ \omega=2\pi\mathrm i\)。
将中心先视作独立变量 \(r_i\)，最后代入 \(2\mathrm i p_i/q_i\)。
写 \(E_i=r_i-\omega\)，代入后 \(q_iE_i=-2\mathrm i T_i\)。

### 114.1 固定标签集内只有同一误差单项式

在 113.2 的展开中固定一组 \(M\) 个不同标签 \((a,n)\)，先将分配
给各行的所有排列按符号相加。对行 \(\rho=(j,s,\beta)\)，标签列为
\[
 \binom a\beta j^{|a-\beta|} E^{a-\beta}
 [z^s]((j\omega+z)/R_0)^n
\]
（\(a\not\ge\beta\) 时为零）。故其行列式每个非零排列项的误差
幂次全是 \(\sum_{\rm labels}a-\sum_{\rm rows}\beta\)。
与另一侧列系数行列式相乘不改变这一点。可先截断 \(n\) 再取极限，
因为第 113 节的圆盘估计给出绝对收敛。因而组内可以整组消失，
但不同误差单项式之间的抵消只能来自跨组求和。

### 114.2 所有跨组求和后，精确可见的是哪种线性关系

固定满行子式，完整对数代换后其条目为
\([z^su^\beta]e^{hz}\prod_i(jr_i+z+u_i)^{\alpha_i}\)，
故其值是 \(F(r)\in\mathbb Q[r_1,\ldots,r_m]\)。下述判断对任意
有代数系数的多项式也成立。要求全部 \(q_iE_i\) 相同，即限制到
\[
 r_i=\omega+c/q_i,\qquad c\in\mathbb C .
\]
若 \(F\) 在这条直线上恒为零，则多项式
\(F(y+c/q_1,\ldots,y+c/q_m)\) 关于 \(c\) 的每个系数都在
\(y=\omega\) 消失。由 \(\omega\) 超越，它们必须恒零。反向显然。
所以在尾数相等直线上恒零，等价于在由
\(\mathbf1,(1/q_i)_i\) 张成的整个平面恒零。消去前两个变量作为
自由坐标，可知消失理想由 \(m-2\) 个独立线性式生成，它们满足
\[
 \sum_i c_i r_i=0,\qquad \sum_i c_i=\sum_i c_i/q_i=0 .
\]
此处 \(m\ge2\)。特别地，两尾数时平面已是全空间，非零子式绝无
\(q_1E_1-q_2E_2\) 这一因子，即使保留其他中心为自由变量也一样。
这不排除普通中心差因子：例如取 \(j,s\in\{0,1\},\beta=0\)，
列 \(1,Y,X_1^2,X_1X_2\)，按 \(j\) 再按 \(s\) 排行，行列式为
\(r_1^2(r_1-r_2)\)。中心差并非缩放后的尾数差。

### 114.3 三尾数的唯一方向与锐利长度

取位置 \(n,n+a,n+a+b\)，\(a,b\ge1\)，写 \(A=10^a,B=10^b\)，
按顺序给尾数编号 \(0,1,2\)。设两段间隔的数字串为 \(U,V\)，
分别按固定宽度 \(a,b\) 读成整数。递推给出唯一线性方向
（差一个非零倍数）在真实输入上的值：
\[
 (AB-A)T_0-(AB-1)T_1+(A-1)T_2
 =(B-1)U-(A-1)V. \tag{114.1}
\]
左侧权重和及与 \((1,A,AB)\) 的内积都为零，故符合 114.2
（从尾数转到中心时再分别乘 \(q_i\)）。右侧为零当且仅当
\(U/(A-1)=V/(B-1)\)。令 \(g=\gcd(a,b)\)，由
\(\gcd(A-1,B-1)=10^g-1\)，这等价于存在一个 \(g\) 位词，
使 \(U,V\) 分别为它的 \(a/g,b/g\) 次重复，包括全零和全九。
这只是允许的因子方向，不保证每个子式都含该因子。

若三个起点有相同的 \(L\) 位前缀，则能对任意数字串强迫
(114.1) 为零的最小长度恰为
\[
 \boxed{L_*=a+b-\gcd(a,b).}
\]
证明：公共词内部有周期 \(a,b\)。长度至少 \(a+b-g\) 时它有
周期 \(g\)：可只看长度 \(a+b-g\)，按模 \(g\) 分组后，每组
有 \(a/g+b/g-1\) 个点。令 \(p=a/g,q=b/g\)，在模 \(p+q\)
的循环上按加 \(p\) 行走遍历所有点，删去末编号点后仍连通，
剩余边的普通距离均为 \(p\) 或 \(q\)。这给出各组内相等。
由于 \(L_*\ge\max(a,b)\)，两段间隔都是公共词的前缀，故结论成立。

少一位时，在 \(a+b+L\) 个位置上对每个 \(0\le i<L\) 只需连边
\((i,i+a),(i,i+a+b)\)。连通分量数至少 \(a+b-L=g+1\)。
每个分量都触及前 \(a+b\) 个位置，因为更后的位置可沿第二类边
反复减 \(a+b\)。边保持模 \(g\) 余数，故有两个不同分量在前
\(a+b\) 位触及同一余数。给其中一个分量填 1，其余填 0 即得反例。
可续接任意非最终周期尾部。`pi-tail-factor-audit.py` 对
\(1\le a,b\le10\) 的两个边界长度枚举了所有分量二元赋值。

因此两尾数的精确差因子被排除；三尾数允许的精确关系只检测
同一周期词的拼接。此结论不控制非零子式在碰撞直线附近有多小，
也不能把一般缺词推成上述三重周期事件。

## 115. 带符号的近似碰撞：指数多个乘子共用一个分离窗口

这次直接保留尾数误差的符号。算术输入只有
[Yu 预印本式 (5.1)](https://arxiv.org/pdf/2612.11441#page=16)，
不用第 110 节的候选改进。以下结论是本文推导。

固定 \(0\le\rho<1/3,\ 0<\delta<1-3\rho\)，令
\[
 B=\lfloor10^{\rho k}\rfloor,\quad
 U=\{1\le u\le B:10\nmid u\},\qquad
 m=\lfloor(2-4\rho-\delta)k\rfloor .
\]
对充分大的 \(k\)，存在 \(0\le a\le2k\)，使
\[
 \boxed{\{u10^i\pi\bmod1:u\in U,\ a\le i<a+m\}
 \text{ 的 }m|U|\text{ 个带标号点两两圆周距离 }>10^{-k}.}
 \tag{115.1}
\]
特别地，圆周网格无论怎样共同平移，每格至多一点。取标准网格，
这些位置在全部 \(u\pi\) 中读到的 \(k\) 位词联合互异。排除
10 的倍数为避免 \(10u\) 与 \(u\) 的时间平移完全重合。

### 115.1 交叉相乘锁定比例

对 \(0\le l\le4k,\ 1\le |D|\le10^{4k}\)，由 Yu 式 (5.1)
对任意固定 \(\varepsilon>0\)，充分大的 \(k\) 一致有
\[
 \|10^lD\pi\|>|D|^{-1}10^{-\varepsilon k}.
 \tag{115.2}
\]
取原式指数 \(\varepsilon/8\)，有限个例外小分母由无理性吸收。
下取 \(\varepsilon=\delta/8\)。反设每个窗口都有碰撞，按固定
字典序选最小 \((j,i,u,v)\)，其中 \(i\le j\)，两标签不同，
\[
 e=(v10^j-u10^i)\pi-p,\qquad p\in\mathbb Z,\qquad |e|\le10^{-k}.
\]
由 (115.2) 应用于 \(D=v10^{j-i}-u\ne0\)，每次都有
\(t=j-i\ge(1-\rho-\varepsilon)k\)，特别地不可能同起点。

窗口右滑一步，旧对若仍可用则不变（新入点的时间更晚）。
否则旧源 \(i\) 恰被移出，新对用撇号标记，令
\(g=i'-i>0,\ h=j'-j\ge0\)，与第 96 节一样，
\[
 \max(g,h)\le m-\min(t,t')\le(1-3\rho-\delta+\varepsilon)k .
\]
消去源项得
\[
 ue'-u'10^g e\equiv10^j(u v'10^h-u'v10^g)\pi\pmod1 .
\]
若括号非零，提取 \(10^{\min(g,h)}\)，剩余整数绝对值至多
\(B^2 10^{|h-g|}\)。当 \(h\ge g\) 时，左端至多
\(2B10^{g-k}\)，与 (115.2) 合并得
\(k\le h+(3\rho+\varepsilon)k+\log_{10}2\)，矛盾。
当 \(g>h\) 时改消去目标项：
\[
 ve'-v'10^h e\equiv10^i(v'u10^h-vu'10^g)\pi\pmod1 .
\]
同理得 \(k\le g+(3\rho+\varepsilon)k+\log_{10}2\)，仍矛盾。

因此 \(uv'10^h=u'v10^g\)。**单个乘子不被 10 整除不代表两者
的乘积也不被 10 整除**，故不能直接断言 \(g=h\)。正确的不变量
是 \(v10^t/u=v'10^{t'}/u'\)。更重要的是，第一式左边现在是
绝对值至多 \(2B10^{g-k}<1\) 的整数，所以
\[
 e'/u'=10^g e/u .
\]

### 115.2 接合误差而非接合数字

首末两窗分别用下标 0、1 表示。即使中间改变了很多次乘子，
上式也精确望远镜相消，故
\[
 |e_0|\le B10^{-k-i_1+i_0},\qquad
 i_1\ge2k,\quad i_0+t_0\le m-1 .
\]
与 (115.2) 给出的
\(|e_0|>10^{-t_0-(\rho+\varepsilon)k}\) 合并得
\(3k\le m-1+(2\rho+\varepsilon)k\)，矛盾。证毕。
事实上整个证明只需乘子集合中没有两个相差 10 的整数次幂倍。

`pi-joint-window-audit.py` 用有理数核对滑动次序、交叉同余及
整数误差接合，包括接近 \(1/(9u)\) 时改变乘子公因子的样例。
脚本不验证 Yu 定理或任意大 \(k\) 的结论。

### 115.3 这给哪一个语言带来指数增长

例如 \(\rho=1/8\) 时窗口长度可取接近 \(1.5k\)，乘子数约为
\(0.9\cdot10^{k/8}\)。单条轨道取 \(\rho=0\) 则得到接近 \(2k\)
个连续起点的**圆周**分离，比第 96 节不落在同一格更强。
但集合 \(U\) 随 \(k\) 增长。若想把指数个点转回 π 的单个语言，
一个长度 \(k+\lceil\log_{10} B\rceil\) 的原词对每个 \(u\) 至多
产生两个 \(k\) 位词，合计仍有 \(2|U|\) 的损失。这个计数至多
给出原词数下界 \(m/2\)，不能据此断言 π 有正语言熵。
第 90.2 节的零熵数也满足 (115.2)，所以联合分离本身并不充分。

## 116. 从整数乘子到单轨道：十位精确覆盖证书与返回比例

记 \(D=10^k,\ W_k(y)=\lfloor D\{y\}\rfloor\)，
\(C_k(N)=|\{W_k(u\pi):1\le u\le N\}|\)。这里是**连续正整数**
乘子，不是 \(u=10^i\)。用 `python3 π/pi-multiplier-cover.py 10`
得到
\[
 \boxed{\min\{N:C_{10}(N)=10^{10}\}=199081298026.}
\]
最后一个新词为 `6018064581`，前一步覆盖 \(9999999999\) 个词。
加 `--limit 10000000000` 得 \(C_{10}(10^{10})=6759322740\)。
均使用第 29 节相关工具 `pi-machin-certificate.py` 的有理区间，
不读取 π 的长数字串，也不逐点枚举大乘子区间。

### 116.1 三类间隙计数

设 \(p/q<x<r/s,\ qr-ps=1,\ q,s\le N<q+s\)，写
\(e=qx-p,\ f=r-sx\)。从上下相邻整数开始，反复用中项替换
同侧端点，直到分母和大于 \(N\)。脚本用整数除法合并同向步骤。
对分母大于 \(N\) 的有理 \(x\) 或无理 \(x\) 都可如此做。
圆周上从编号 \(i\) 到后继的编号增量、整数扣除量及正向距离如下：

| 编号 | 增量 \(h\) | 扣除 \(z\) | 距离 \(hx-z\) |
|---|---:|---:|---:|
| \(1\le i\le N-q\) | \(q\) | \(p\) | \(e\) |
| \(N-q<i\le s\) | \(q-s\) | \(p-r\) | \(e+f\) |
| \(s<i\le N\) | \(-s\) | \(-r\) | \(f\) |

三组像依次为 \([q+1,N],[N+1-s,q],[1,N-s]\)，所以给出置换。
总正向距离为 \(se+qf=1\)，每个循环至少走一圈，故只有一个循环，
正是排序后的圆周顺序。\(N=1\) 时按绕一整圈理解。

一条间隙跨过的网格边界数为
\(b_i=\lfloor D(i+h)x\rfloor-\lfloor Dix\rfloor-Dz\)。
每个有点的格子对应唯一一条跨过至少一个边界并落在该格的间隙，
故覆盖数为 \(\sum_i\min(1,b_i)\)。距离至少 \(1/D\) 的整组
直接计组长，较短的一组中 \(b_i\in\{0,1\}\)，只需两段取整和。
脚本的 `floor_sum` 用欧几里得递推计算：对
\(\sum_{i=0}^{n-1}\lfloor(ai+b)/m\rfloor\)，先提取 \(a,b\) 的
整数商，再令 \(an+b=mn'+b'\)，余下和等于
\(\sum_{j=0}^{n'-1}\lfloor(mj+b')/a\rfloor\)（按高度倒序计点，
\(n'=0\) 时返回零）。因此无需逐项展开。

若已知 \(x_-\le\pi\le x_+\)，两端的
\(\sum_{i=1}^N\lfloor Dix_\pm\rfloor\) 相等，逐项单调性就保证
每个乘子的词编号都已认证。于是可在同一有理端点上二分最小 \(N\)。
脚本使用严格区间并要求端点分母大于搜索上界。

### 116.2 十位最小性的短核验

取 \(p=21053343141,\ q=6701487259,\ r_0=14885392687,\ s_0=4738167652\)，
\(r=r_0+28p,\ s=s_0+28q,\ N_0=q+s=199081298163\)。
有 \(qr-ps=1\)。对 \(x=\pi\)，
\(De\in(0.01753,0.01754),\ Df\in(0.98886,0.98887)\)。
在 \(N_0\) 点上，上表中间一组为空，置换证明仍成立，
故最大间隙小于格宽，已经全覆盖。

倒序删除 \(i=N_0,N_0-1,\ldots,N_0-137\)。这些点不相邻，
原左右邻居分别是 \(i-q,i-s\)，均未删除。删除后恰在
\[
 \{D(i-q)\pi\}+D(e+f)>2
\]
时漏掉一个格子，因为新间隙此时跨两个边界。用 `pi_bounds(32)`
对这 138 个表达式作有理区间比较：前 137 项均小于 \(1.99949\)，
最后一项大于 \(2.00079\)。最后被删点及其左右邻居的词依次为
`6018064581`、`6018064580`、`6018064582`。这独立于取整和二分，
说明 \(N_0-137\) 正是首次覆盖的乘子上限。

### 116.3 精度有限的返回率恰好测出语言熵

令 \(S_k\) 为 π 单条十进制轨道的词集，定义
\[
 R_k=\#\{1\le u\le D: W_k(u\pi)\in S_k\}.
\]
由 [Yu 定理 1.1](https://arxiv.org/abs/2612.11441) 取空素数集，
任意固定 \(\varepsilon>0\)，充分大 \(D\) 时有
\(\min_{1\le u\le D}\|u\pi\|\ge D^{-1-\varepsilon}\)，有限个小
分母由无理性处理。故每个格子最多 \(1+D^\varepsilon\) 个乘子点，
\(R_k\le(1+D^\varepsilon)p_\pi(k)\)。

反向要避免 \(D\) 点尚未覆盖全部格子的损失。用 116.1 的邻分数
取 \(N=D\)，因 \(e,f\le1/\min(q,s)\)，且较小分母的误差至多
\(1/\max(q,s)<2/D\)，上述逼近下界迫使
\(\min(q,s)\ge(D/2)^{1/(1+\varepsilon)}\)（对较小分母自身用界）。
故最大间隙为 \(D^{-1+o(1)}\)。任取固定 \(0<\eta<1\)，每个
\(\ell=\lfloor(1-\eta)k\rfloor\) 位格都含乘子点，但**不能**
由此认定该点的 \(k\) 位词也出现。为此把返回精度也调到 \(\ell\)：
\[
 R_{k,\eta}=\#\{1\le u\le10^k:W_\ell(u\pi)\in S_\ell\}.
\]
每个粗格含 \(10^{k-\ell+o(k)}\) 个点，下界由最大间隙、上界由
最小间隙给出，误差对格子一致。因此
\[
 \boxed{\lim_{k\to\infty}\frac1\ell\log\frac{10^k}{R_{k,\eta}}
 =\log10-h_\pi.}
\]
对同精度 \(R_k\)，每个访问词自身的轨道点虽可用乘子 \(10^i\)
表示，但该乘子未必小于 \(D\)，所以此论证不能给出同精度的下界。
这里严格得到等式的仅是留出固定比例余量的 \(R_{k,\eta}\)。
由第 106 节，右端也是最优归一化谱差按每位取极限并换成自然对数。
若 π 漏掉任一固定词，则返回比例必指数衰减。仍缺少不事先知道
\(S_\ell\) 就能证明返回比例不指数衰减的 π 专属机制。

## 117. 单个乘子内的覆盖：两个精确的一阶矩阈值

第 116 节允许每个词换一个乘子。现在要求在**同一个** \(u\pi\)
的小数前 \(n\) 位看到全部十位词。对 \(A\ge0\) 整数，记
\(P(A,N,n)\) 为 \(A<u\le A+N\) 中满足该条件的整数比例。则
\[
 \begin{array}{c|c}
 n&\lim_{N\to\infty}\inf_{A\ge0}P(A,N,n)\\ \hline
 237189981176 &>1/2\\
 276310211277 &>99/100
 \end{array}
\]
结论对任意无理数替代 π 成立；只用无理性，不假设 π 的数字随机。
这里的两个长度是**一阶矩证书**首次过线的长度，未声称覆盖比例
本身首次过线，更未声称 π 在这些长度已覆盖。

### 117.1 只需计算 21 类

先在全部 \(10^n\) 个等长词上等权计数。令 \(E_k(n)\) 为缺失的
不同 \(k\) 位词数的平均值。对一个指定词 \(w\)，记 \(A_w(n)\)
为避开它的长度 \(n\) 词数。令 \(c_0=1,c_k=0\)，对 \(0<d<k\)
令 \(c_d\) 表示相距 \(d\) 的两个 \(w\) 能否重叠，写
\(C(z)=\sum_{d=0}^{k-1}c_d z^d\)。由单词自相关公式
（[Guibas 与 Odlyzko](https://experts.umn.edu/en/publications/string-overlaps-pattern-matching-and-nontransitive-games/)，
另见[单禁词移位研究](https://arxiv.org/abs/2409.09024)），
\[
 \sum_{n\ge0}A_w(n)z^n=\frac{C(z)}{(1-10z)C(z)+z^k}.
\]
简证：设左侧为 \(A\)，以末位刚首次完成 \(w\) 的串的生成函数为
\(B\)。向避词串追加一位得 \(10zA=A-1+B\)；追加完整的 \(w\)
后按首次命中的终点分解，结尾剩余 \(d\) 位只在 \(c_d=1\) 时
可行，故 \(z^k A=BC\)。消去 \(B\) 即得公式。

令 \(a_w(n)=10^{-n}A_w(n)\)，前 \(k\) 项从下标 0 起均为 1，
此后递推的第 \(d\) 个系数为
\((10c_{d-1}-c_d-\mathbf1_{d=k})/10^d\)。对每个要求的重叠集合
\(S\subseteq\{1,\ldots,k-1\}\)，将 \(i\) 与 \(i+d<k\) 连边
（\(d\in S\)），满足至少这些要求的词数为 10 的连通分量数次幂。
对集合包含关系反演，得精确重叠集合的重数。十位时 512 个集合
只有 21 个重数非零。按重数求和即 \(E_k(n)=\sum_w a_w(n)\)。

`pi-missing-expectation.py` 用特征多项式取模计算 \(X^n\)，以
初值线性组合得到每类的 \(a_w(n)\)，每次乘法及降次都用定点整数
向两侧舍入。缺词数随追加数字不增，故可二分查找首次严格小于
目标的 \(n\)。默认目标为 `1/2`，改用 `--target 1/100` 可核验
第二行。相邻两点的有理区间分别认证：
\[
 \begin{aligned}
 E_{10}(237189981175)&>0.500000000039,&
 E_{10}(237189981176)&<0.499999999990,\\
 E_{10}(276310211276)&>0.01000000000017,&
 E_{10}(276310211277)&<0.00999999999918 .
 \end{aligned}
\]

### 117.2 从组合计数到确定性乘子，再到限制

记 \(P_n\) 为等长词中全覆盖者的比例。每个失败者至少缺一个词，
故 \(P_n\ge1-E_{10}(n)\)。全覆盖者对应单位圆上至多 \(10^n\)
个半开区间的并。对任一既约 \(p/q\) 满足
\(|\pi-p/q|<q^{-2}\)，任意连续 \(q\) 个乘子点都是一个平移
等距网格的逐点小于 \(1/q\) 的扰动（把起点的相位计入平移）。
每个区间的点数与 \(q\) 倍长度相差至多 3，因而
\[
 |P(A,N,n)-P_n|\le3\cdot10^n/q+q/N.
\]
先取任意大的连分数收敛分母 \(q\)，再令 \(N\) 充分大，得到
一致极限。取 \(A=10^j\) 也成立，但此时 \(u=10^j+v\) 的相位
扰动为 \(v\pi\bmod1\)，并非因为 \(v/10^j\) 小而小。
要保留一个给定的 \(n\) 位格，同格两点的圆周距离必须小于
\(10^{-n}\)。满足这个必要条件的扰动 \(v\) 的渐近比例仅为
\(2\cdot10^{-n}\)，远小于上述失败比例上界。故多数成功无法
推出这个小集合中必有成功者。第 90.2 节的二元无理数也满足
本节全部乘子计数，而自身连数字 2 都缺。第 116.3 节的同精度
返回下界及 π 自身的覆盖问题仍未解决。

## 118. 同时贴近乘子 1、整数部分和小数前缀的代价

依据 [Yu 预印本定理 1.1](https://arxiv.org/pdf/2612.11441#page=3)
的双侧形式。以下是本文推论，不需要第 110 节的候选修改。
取非负整数 \(t,s,k,l\)，\(u=1+10^t v,\ v\ge1\)，要求

1. \(\lfloor u\pi\rfloor\equiv3\pmod{10^s}\)；
2. \(u\pi\) 的小数前 \(k\) 位与 π 相同；
3. 之后的 \(l\) 位是指定的词 \(w\)（允许前导零和空词）。

记最小可行乘子为 \(U(w)\)，令 \(H=t+s+k+l\)。则
\[
 \boxed{\log_{10}\max_{|w|=l} U(w)=H+o(H).} \tag{118.1}
\]
更精确地，**每个** \(w\) 都有
\[
 t+s+k-o(H)\le\log_{10} U(w)\le H+o(H).
\]
因而 \(l=0\) 时得到一次非平凡回返的匹配界。对任意固定
\(\delta>0\)，在任意连续 \(V=\lceil10^{s+k+l+\delta H}\rceil\)
个正整数 \(v\) 中，每个 \(w\) 的命中数均为
\((1+o(1))V10^{-s-k-l}\)，对起点、参数分配和词一致。

### 118.1 两侧素数因子各用一次

令 \(\alpha=10^t\pi/10^s\)。第 1 至 3 条恰好要求
\(\{\pi/10^s+v\alpha\}\) 落入某个长 \(10^{-s-k-l}\) 的半开区间。
当 \(s>0\) 且 \(10^t d\pi/10^s\) 接近零时，不能拿零分子套用
Yu 的定理。为此先用抽屉原理选 \(1\le d\le L\) 使
\(\|d\alpha\|\le1/L\)，其中 \(L=\lfloor10^{s+k+l+\delta H/2}\rfloor\)。
因 \(\alpha\ge\pi10^{-s}>1/L\)，最近整数 \(a\) 必非零。
约去 \(a,d\) 的公因子后仍有 \(0<|d\alpha-a|\le1/L\)，且
\(\gcd(a,d)=1\)。对 \(Q=10^t d,\ P=10^s a\)，Yu 定理给出
\[
 \frac1L\ge|d\alpha-a|=\frac{|Q\pi-P|}{10^s}
 >\frac{10^t}{Q^{1+\varepsilon}}=\frac{Q^{-\varepsilon}}d.
\]
这里分子和分母的素数集都取 \(\{2,5\}\)；\(Q\) 一致趋于无穷，
因为 \(|Q\pi-P|\le10^s/L\to0\)。又 \(Q\le10^{(1+\delta/2)H}\)，
故 \(d\ge L10^{-o(H)}\)。任意连续 \(d\) 个点与平移后的
\(d\) 等分网格逐点相距至多 \(1/L\le1/d\)。每个完整段的区间
计数误差至多 3；剩余不满一段的命中数至多为完整段的命中数。
于是对长度 \(z=10^{-s-k-l}\) 的每个区间，总误差为
\(O(V/d+dz+1)=o(Vz)\)。这给出一致计数和 (118.1) 的上界。

对任一成功的 \(v\)，令 \(Q=10^tv,\ P=\lfloor u\pi\rfloor-3\)。
则 \(P\ne0,\ 10^s\mid P,\ |Q\pi-P|<10^{-k}\)。于是
\(v>10^{s+k}Q^{-\varepsilon}\)。当 \(t+s+k\) 有界时可直接用
平凡下界；否则 \(Q\to\infty\)，由已证上界得单词的下界。
为得到最坏续词的下界，任取两个不同的成功位置 \(v_1<v_2\)
（可对应不同的词），相减得
\[
 |10^t(v_2-v_1)\pi-(P_2-P_1)|<10^{-k}.
\]
分子差非零且仍被 \(10^s\) 整除。对不超过最坏首次命中位置的
这些差，重复上式得 \(v_2-v_1\ge10^{s+k-o(H)}\)；有限小分母
只在 \(t+s+k\) 有界时可能出现，直接用间距至少 1。把 \(10^l\)
个首次命中位置和起点 0 排序，相邻间距相加即证 (118.1)。

### 118.2 可以逼近到什么程度

令 \(t=s=k=10\)。运行 `python3 π/pi-prefix-return.py 10 0000000000 --t 10 --s 10`
及将续词换为 `9999999999`，分别得到以下最小正整数乘子（排除 1）：

| 续词 | 最小 \(u\) | \(u\pi\) 的小数前 20 位 |
|---|---:|---|
| `0000000000` | `3727850366498788407276991785220000000001` | `14159265350000000000` |
| `9999999999` | `2041636445378698829083061284130000000001` | `14159265359999999999` |

两者的整数部分模 \(10^{10}\) 均为 3。算法用第 116 节的取整和，
对目标格 \([a,b)\) 将每项指示写成
\(\lfloor u\pi/10^s-a\rfloor-\lfloor u\pi/10^s-b\rfloor\)。
对两项分别用 Machin 上下界认证总和相同，再倍增和二分首个命中。
最小性是有限有理算术结论，不依赖 Yu 的无效阈值。

### 118.3 仍不能把乘子换成 1

固定 \(l=276310211277\)，令 \(t=s=k\to\infty\)。上述计数对全部
续词一致，故在符合前两条的乘子中，后续 \(l\) 位单独覆盖全部
十位词的比例下极限超过 99%（第 117 节）。但也总有续词全零的
乘子。若令 \(l=o(k)\) 发散，甚至可在 \(u=10^{3k+o(k)}\) 内分别
实现这两类续词。故同时逼近三个条件到匹配的指数尺度，仍不能
控制公共前缀之后的数字。若想把命中传回 π，必须使命中位置落在
已复制的范围内；本节的计数对那一段没有提供新信息。
