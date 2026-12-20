# Six-Seven 的对数间隔命题：分段等差给出长周期块

**结论。** [SixSeven/Ladder.lean 第 29–32 行](https://github.com/Sio-MLST/Six-Seven/blob/be174b3a86bd6c12a62593e1573d31f9846ae7cc/SixSeven/Ladder.lean#L29-L32)
的 `log_gaps_dec` 与 `log_gaps_hex` 都成立。事实上，对每个固定整数底 $b\ge8$，

$$
\boxed{\neg\,\mathrm{SparseTail}\!\left(b,\{m(\lfloor\log_2(m+1)\rfloor+1):m\in\mathbb N\}\right).}
$$

关键是原式中 **先取整、再乘 $m$**。在同一档里，6 的位置构成整段等差数列。
这给出长度与起点同阶的周期块，尽管单个连续 7 段的长度仍是次线性的。

这里用 Yin-Kai Yu 已形式化的 π 的变周期界，无需任何关于数字分布的猜想。
第 2 节的结论对应 [Lean 源码](pi-log-gaps.lean)，不依赖本项目的定量周期增长估计，也未扫描 π。
第 3 节允许插入、删除和替换。第 5 节给出立方和 $\lfloor m^{3/2}\rfloor$ 两项的
精确重复尺度，这两项仍未排除。

## 1. 对齐两个项目的下标

[原 README](https://github.com/Sio-MLST/Six-Seven/blob/be174b3a86bd6c12a62593e1573d31f9846ae7cc/README.md#the-ladders)
按前缀结束处重新编号。[Defs.lean 第 11–12、41–44 行](https://github.com/Sio-MLST/Six-Seven/blob/be174b3a86bd6c12a62593e1573d31f9846ae7cc/SixSeven/Defs.lean)
规定第 $r\ge1$ 位是 $D_b(r)=\lfloor b^r\pi\rfloor\bmod b$。假设存在固定 $N\ge0$，
对每个 $r\ge1$，$D_b(N+r)$ 在 $r\in E$ 时等于 6，在 $r\notin E$ 时等于 7。
这里

$$
c_m=\lfloor\log_2(m+1)\rfloor+1,\qquad e_m=m c_m,\qquad E=\{e_m:m\ge0\}.
$$

$m=0$ 给出 0，不约束前缀的最后一位。

采用原 README 在 Sturmian 一节指明的 Yu 版本
`cd15c3cb954bcfae74d765b29ef142d2dbb22352`。
其中 [DigitSemantics.lean 第 15–34 行的 `PiBlocks.pi_variable_period`](https://github.com/YinkaiYu/pi-ridout-theorem/blob/cd15c3cb954bcfae74d765b29ef142d2dbb22352/lean/DigitSemantics.lean#L15-L34)
给出以下原样可用的结论。固定 $b\ge2,\ \varepsilon>0$。只要 $n+t$ 充分大、$t>0$，就有

$$
\left(\forall j\ge0,\ j+t<L\ \Longrightarrow
 D_b(n+j+1)=D_b(n+j+t+1)\right)
 \quad\Longrightarrow\quad L\le\varepsilon n+(2+\varepsilon)t. \tag{1}
$$

Yu 使用从 0 开始的分数部分数字。该文件第 7–13 行的 `digit_eq_mathlib`
与 $\lfloor \pi b^{j+1}\rfloor-b\lfloor\pi b^j\rfloor
=\lfloor \pi b^{j+1}\rfloor\bmod b$ 给出上述换算。$n$ 是块前面的位数。

也可从 [Yu 的 Ridout 定理 1.1](https://arxiv.org/abs/2612.11441) 直接推出 (1)。
若 $L<t$，(1) 已显然成立。否则将前 $n$ 位之后的第一个 $t$ 位块无限重复，
得到分母 $q=b^n(b^t-1)$ 的有理数 $p/q$。这种写法与 π 共享前 $n+L$ 位，
即使循环块全为最大数字，误差也至多为 $b^{-(n+L)}$。
取分子素数集为空，分母素数集为 $b$ 的全部素因子。
[未约分形式的原定理](https://github.com/YinkaiYu/pi-ridout-theorem/blob/cd15c3cb954bcfae74d765b29ef142d2dbb22352/lean/Main.lean#L9-L17)
允许直接保留 $b^n$，且 $p\ne0$。因 $b^{n+t}/2\le q<b^{n+t}$，最终有

$$
 b^{-(n+L)}\ \ge\left|\pi-\frac pq\right|
 > b^n q^{-2-\varepsilon}
 > b^{n-(2+\varepsilon)(n+t)}.
$$

比较指数即得 (1)。这两种引法使用同一算术输入。

### Lean 复现

使用 Lean 4.36.0 和 Yu 仓库锁定的 Mathlib。设 `PROJECT`、`SIX` 分别为本项目和
Six-Seven 的绝对路径，Six-Seven 固定在 `be174b3a86bd6c12a62593e1573d31f9846ae7cc`。
在上述 Yu 版本的仓库根目录运行：

```bash
lake exe cache get
lake build DigitSemantics
out=$(mktemp -d)
mkdir -p "$out/SixSeven"
lake env lean -R "$SIX" -o "$out/SixSeven/Defs.olean" "$SIX/SixSeven/Defs.lean"
LEAN_PATH="$out${LEAN_PATH:+:$LEAN_PATH}" lake env lean "$PROJECT/π/pi-log-gaps.lean"
```

只导入 `SixSeven.Defs` 和 `DigitSemantics`，不导入带有待证命题的 `SixSeven.Ladder`。
`log_gaps` 对任意 $b\ge2$ 成立，其中 $b\ge8$ 才能同时使用数字 6 和 7。
`log_gaps_dec` 和 `log_gaps_hex` 分别对应原题。第 3 节的编辑推广不在此验证范围内。
本地从源码编译了 Yu 的 884 个相关模块和 `SixSeven.Defs`，再用 Lean 4.36.0
检查本文件对应的证明，退出码为 0。三条 `#print axioms` 的实际输出为：

```text
'SixSeven.log_gaps' depends on axioms: [propext, Classical.choice, Quot.sound]
'SixSeven.log_gaps_dec' depends on axioms: [propext, Classical.choice, Quot.sound]
'SixSeven.log_gaps_hex' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## 2. 原命题的短证

对 $k\ge2$ 令 $a=2^{k-1}$。由自然数对数的定义，

$$
c_m=k\iff a-1\le m\le 2a-2.
$$

$c_m$ 正且非降，故 $e_m$ 严格递增。定义左闭右开区间

$$
I_k=[A_k,B_k)=[k(a-1),\,k(2a-1)),\qquad L_k=B_k-A_k=ka .
$$

则 $E\cap I_k$ 恰是 $I_k$ 中的所有 $k$ 的倍数。左端是本档第一个标记，
末标记为 $B_k-k$，下一档第一个标记是 $(k+1)(2a-1)>B_k$。
因此在假设的尾部中，这一段恰为 $a$ 份相邻的 $6\,7^{k-1}$，其中幂表示重复。

将

$$
n=N+A_k-1=N+L_k-k-1,\qquad t=k,\qquad L=L_k
$$

代入 (1)。注意 $n+t=N+L_k-1\to\infty$。固定 $\varepsilon=1/2$，得到

$$
2L_k\le n+5k=N+L_k+4k-1,\qquad
\boxed{k2^{k-1}\le N+4k-1}.
$$

对固定 $N$ 和充分大的 $k$ 矛盾。取 $b=10,16$ 即分别得到原文件中的两个命题。
证明也允许将 6、7 换成任意两个合法数字。

例如 $k=5$ 时 $I_k=[75,155)$，其中的 6 在 $75,80,\ldots,150$，
下一档从 $186$ 开始。顺便，跨档的连续 7 段实际长
$e_{2^k-1}-e_{2^k-2}-1=2^k+k-2$，远长于档内的 $k-1$，但相对起点仍趋于零。
仅用单个同数字段的长度会漏掉整个周期块。

## 3. 允许失配，甚至随前缀重选相位与模板

令 $z$ 在各个 $I_k$ 上分别是任意一个 $k$ 周期词，档间任意填充。
周期词、相位、档间数字都可随 $X$ 改变。固定 $0<\rho<1$，对每个固定 $b\ge2$ 有

$$
\boxed{\displaystyle
\frac1{\log X}\min_{\substack{0\le N\le X^\rho\\z}}
\#\{1\le r\le X:D_b(N+r)\ne z_r\}\longrightarrow\infty .} \tag{2}
$$

证明只用 (1)。固定任意正整数 $J$，取 $\rho<\alpha<\beta<1$，
考虑 $\alpha\log_2 X\le k\le\beta\log_2 X$。一致地有
$N=o(L_k)$、$k=o(L_k)$、$B_k\le X$。把每个 $I_k$ 等分成 $J$ 个整数段，
长度相差至多 1。每段的长度至少为 $L_k/(2J)$，段前位数 $n\le3L_k$。
若整段吻合，取 $\varepsilon=1/(12J)$，由 (1) 其长度至多
$L_k/(4J)+(2+\varepsilon)k<L_k/(2J)$，矛盾。所有段的 $n+k$ 一致趋于无穷。

不同档互不相交，故总失配至少为 $J((\beta-\alpha)\log_2 X-O(1))$。
让任意固定的 $J$ 依次取大即得 (2)。尤其不能靠总共 $O(\log X)$ 次改位修复原模式。

**插入和删除也允许。** 把 (2) 中的计数换成两段长度 $X$ 的词之间的编辑距离
（单字符插入、删除、替换各计 1），极限仍为无穷。否则沿某子列有代价
$\le C\log X$ 的对齐。对齐路径中任一处的两个下标之差至多 $C\log X$。
仍切出上面那些模板段。若某段没有字符被替换或删除，段内相邻字符间也没有插入，
它必在 π 一侧连续照抄，起点偏移的改变量至多 $C\log X=o(L_k)$。
因此仍有 $n\le3L_k$ 且 $n+k$ 一致趋于无穷，照抄与 (1) 矛盾。
每段至少消耗一次编辑，而上述三类编辑一次至多计入一段。取
$J>C\log 2/(\beta-\alpha)$ 得矛盾。这个结论不提供可计算的起效点。

## 4. 对更一般的整数倍下标的限制

设 $e_m=m c_m$（$m\ge1$），其中 $c_m$ 为正整数，$e_m$ 严格递增。
若 π 确有一个有限前缀之后恰在这些位置为 6、其余为 7 的尾部，则必须有

$$
\boxed{\displaystyle \frac{c_m}{\log m}\longrightarrow\infty.} \tag{3}
$$

这里不预设 $c_m$ 单调。先看任意一段 $c_p=\dots=c_{p+r-1}=t$。
从 $pt$ 到 $(p+r-1)t$（含两端）之间没有别的标记，故长度 $(r-1)t+1$
的一段以 $t$ 为周期。由 (1)，对任意固定 $\varepsilon>0$，当 $p$ 足够大时，

$$
(r-1)t+1\le\varepsilon(N+pt-1)+(2+\varepsilon)t .
$$

因此所有这样的段一致满足 $r=o(p)$。特别地，在 $[2^j,2^{j+1})$ 上，
$c_m$ 的变化次数随 $j$ 趋于无穷，否则有一段占据该档的固定比例。

若沿无穷多个 $M$ 有 $c_M\le C\log M$，那么在
$\lceil M^{2/3}\rceil\le m\le M$ 上
$c_m\le Mc_M/m\le C M^{1/3}\log M<m$。
在这个区间 $c_m$ 不能下降，因为
$(m+1)(c_m-1)<mc_m$，会违反 $e_m$ 的严格递增。
故区间内变化次数至多 $c_M=O(\log M)$。其中却含有
$(1/3+o(1))\log_2 M$ 个完整二进档，每档变化次数一致趋于无穷，矛盾。
这证明 (3)，也排除了把原式中的对数换成任意固定底的取整对数并保持严格递增的版本。

## 5. 另两项的精确重复尺度

[同一份 Ladder.lean](https://github.com/Sio-MLST/Six-Seven/blob/be174b3a86bd6c12a62593e1573d31f9846ae7cc/SixSeven/Ladder.lean#L13-L27)
还指定了立方和 $\lfloor m^{3/2}\rfloor$ 下标。下面给出它们若成立时 π 必须满足的
精确算术限制，并定位 (1) 在这两项上的局限。

对任一模板 $z=z_1z_2\ldots$，记 $R_z(X)$ 为在 $0\le u<v\le X$ 中，
从 $u+1,v+1$ 开始能读到的最长相同前段长度。允许重叠，末端不限于 $X$。
对任意整数底 $b\ge8$ 定义

$$
T_b(X)=\max_{0\le u<v\le X}
-\log_b\big\|(b^v-b^u)\pi\big\|_{\mathbb R/\mathbb Z}.
$$

若 `SparseTail` 成立，则下表对应行的 $R_z(X)$、$T_b(X)$ **有相同的渐近式**：

| 6 的下标 $e_m$ | $R_z(X)$，以及该假设下的 $T_b(X)$ |
| --- | --- |
| $m^3$ | $6X^{2/3}+O(X^{1/3})$ |
| $\lfloor m^{3/2}\rfloor$ | $2\sqrt6\,X^{1/2}+O(X^{1/3})$ |

### 5.1 立方

相同窗口里不能有两个 6。否则相邻两个标记间的距离会在两个不同下标处相同，
与 $(m+1)^3-m^3$ 严格递增矛盾。取 $m^3\le v<(m+1)^3$，
窗口长度小于 $(m+2)^3-v\le6m^2+12m+8$。

反过来，取 $m=\lfloor X^{1/3}\rfloor-1$，从偏移
$u=(m-1)^3$ 和 $v=u+(m+1)^3-m^3$ 开始读。
$v\le(m+1)^3\le X$。第一段中从前一个标记之后到下一个标记之前，
只含中央的 $m^3$。把它平移到 $(m+1)^3$，前后空隙都更长，
所以两处至少匹配 $(m+1)^3-(m-1)^3-1=6m^2+1$ 位。

### 5.2 取整的 $3/2$ 次幂

写 $F(x)=x^{3/2}$，$e_i=\lfloor F(i)\rfloor$，并补 $e_0=0$。
设两个长度为 $L$ 的相同窗口各有 $r$ 个标记。令 $M$ 为满足 $e_M\le v+L$
的最大下标。先设 $r\ge2$，两窗口中的标记下标必分别为
$i,\ldots,i+r-1$ 和 $i+h,\ldots,i+h+r-1=M$，其中 $h\ge1$。因对应位置相同，

$$
 e_{j+h}-e_j=v-u\qquad (i\le j\le i+r-1). \tag{4}
$$

**让差分形成尽量大的矩形。** 取

$$
t=h\left\lceil\frac{r-1}{2h}\right\rceil,\qquad
s=r-1+h-t .
$$

则 $t\ge h,\ s\ge1$，且 $|t-s|\le h$。对 $j=i$ 和 $i+s$，
各把 (4) 以步长 $h$ 相加 $t/h$ 次。最后使用的起点至多为
$i+s+t-h=i+r-1$，所以

$$
e_{i+s+t}-e_{i+s}-e_{i+t}+e_i=0.
$$

把取整值换成 $F$ 后，两个正号处的取整余数之和严格小于 2。
另一方面该混合差分是 $F''$ 的二重积分，$i+s+t=M$，故

$$
\frac{3st}{4\sqrt M}\le
\int_0^s\int_0^t F''(i+y+z)\,dz\,dy <2.
$$

又 $4st\ge(r-1+h)^2-h^2\ge(r-1)^2$，推出
$r-1<\sqrt{32/3}\,M^{1/4}$。$r\le1$ 时直接使用 $r+1\le2$ 即可。
两窗口的后一个在 $e_{M-r}$ 之后开始，在 $e_{M+1}$ 之前结束，所以

$$
\begin{aligned}
L&\le e_{M+1}-e_{M-r}
 \le\tfrac32(r+1)\sqrt{M+1}+1,\\
M&<(X+L+1)^{2/3}.
\end{aligned}
$$

合并得 $L\le2\sqrt6\sqrt{X+L+1}+O((X+L+1)^{1/3})$。
先推出 $L=O(\sqrt X)$，再代回即得表中上界。

**达到主项。** 取最大的整数 $a$ 使 $(2a)^3\le X$，令
$q=(2a)^2,\ p=3a,\ J=\lfloor\sqrt{16a/3}\rfloor-1$。在 $q$ 处函数值、切线斜率
都是整数。对 $|j|\le J$，

$$
0\le F(q+j)-F(q)-pj\le\frac{3J^2}{8\sqrt{q-J}}<1.
$$

末个不等式来自 $\sqrt q\ge3(J+1)^2/8$ 及
$\sqrt q-\sqrt{q-J}\le J/\sqrt q$。所以这 $2J+1$ 个连续标记严格等距。
取 $u=e_{q-J}-1,\ v=u+p\le X$，即得匹配长度至少
$(2J-1)p+1=2\sqrt6\sqrt X+O(X^{1/3})$，主项常数达到。

### 5.3 转回 π 的近整数问题

令 $x=\{b^N\pi\}$。若其数字恰是模板，两处尾串在第 $l+1$ 位首次不同，
该位差为 $\pm1$，后续反向抵消至多为 $b^{-l-1}/(b-1)$。整个差的绝对值
小于 $1/2$，所以

$$
\frac{b-2}{b-1}b^{-l-1}\le
\big\|(b^v-b^u)x\big\|\le\frac{b}{b-1}b^{-l-1}.
$$

将模板中的两个偏移同时加 $N$ 得到下界，反向用
$\|b^Ny\|\le b^N\|y\|$ 得上界。具体地，对 $X\ge N+1$，

$$
R_z(X-N)+\log_b(b-1)\le T_b(X)
\le R_z(X)+N+1+\log_b\frac{b-1}{b-2}.
$$

固定 $N$ 不影响表中渐近式。

特别地，令 $P=2^j$，若统计满足 $T_b(JP)>P$ 的非负整数 $j$，
立方假设下个数为 $2\log_2 J+O(1)$，取整 $3/2$ 次幂假设下为
$\log_2 J+O(1)$。事实上将表中主项写成 $cX^\alpha$，则临界长度为
$P_*=(cJ^\alpha)^{1/(1-\alpha)}$，分别是 $216J^2$ 和 $24J$。
对任意固定 $0<\eta<1$，充分大的 $J$ 下，$P\le(1-\eta)P_*$ 全满足，
$P\ge(1+\eta)P_*$ 全不满足，因为 $JP\ge J$ 使相对误差一致趋零。

这两个模板都满足 $R_z(X)=o(X)$。因此把任一周期段去掉一个周期后所剩的
重复长度都是 $o(n+t)$，与 (1) 相容。这解释了为什么同一长周期方法不能直接
排除它们。上表对 π 的断言带有各自的尾部假设。

## 6. 有限复核

运行 `python3 -B π/pi-sparse-ladder.py`，只需标准库。脚本只生成模板。

* 用整数位长直接求原下标，在 $2\le k\le17$ 检验 2,097,152 个档内位置、
  跨档空隙和前缀偏移等式。
* 对 $1\le a\le4096$，以整数平方比较独立核对切线构造的 799,194 个取整值。
* 两个幂模板各查 $0\le u<v\le1024$ 的全部 524,800 对偏移，
  允许匹配越过 1024。立方的最大长度为 487，见证 $(512,783)$；
  取整 $3/2$ 次幂为 163，见证 $(911,926)$。同时逐对检查标记数及混合差分上界。

这些核验只检查离散部分。排除无限尾部的算术依据是第 1 节的定理，未从有限样本外推。
