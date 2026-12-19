# 固定间隔下重建辅助张量：条件 H 的逐项核算

问题见[参数预算第 2 节](pi-repeat-budget.md)。要算的不是 π 的多少位，而是
**假如很多种长度上都过早重复，抽出样本时需要把长度隔开多少倍**。
本文检查 `Runs` 一侧。不直接调用上游的两层“最终成立”：固定 $T$ 后再增大
$Q$ 并不会使 `Pace` 趋于 `fast L`。

**证明口径。** 以下是对[固定版本的上游证明][src]的纸笔改写，沿用其中不涉及
速度的引理和曲线输入。未在 Lean 中重放，待独立复核。文件名、行号均相对于
该版本的 `CurvePeriods`。运行 `node π/pi-repeat-source-audit.js`，用 GitHub CLI
读取固定目录，核对 `Core/Seed/Loop/Swap/Bridge/Descent` 六组的 52 个文件的
Git 对象，再列出涉及极限等关键词的行号。清单只是定位工具，不会检查证明，
也不覆盖其余目录的依赖。

## 1. 选取参数的顺序

固定[三维样本第 6 节](pi-repeat-sample.md)中的**具体**曲线、环路、直和、
换基和地方集。先固定它们给出的有限程序、坐标集 $Y$ 和各曲线常数。令

$$
m=2^L,\quad Z=2^{L^2},\quad\lambda=Z^{-1},\quad r=L^5,\quad R=L^{20},
\qquad T=2^{2m^3}.
$$

这里 $R$ 是上游的预算单位，不是三维矩阵。充分大时 $m^3\le\log T\le m^4$。
取任意符合条件 H 的 $w$；置

$$
N=Q\,T!\,T^{10}\prod_iw_i,\quad D_i=N/w_i,\quad
\ell=N/T,\quad M=\lambda^{20}N,\quad
K_s=2^{\lfloor3mL^2/r\rfloor+1+sLR}\quad(0\le s\le L^8).
$$

$T!$ 保证 `Pace.div`，且 $Z^{20}\le T$，所以 $M$ 和 $\ell$ 已经是整数。
由 $w_iD_i=N$、$w_1\ge T^{10}$、$w_{i+1}\ge Tw_i$ 及等比级数，

$$
\sum_{j>i}D_j\le D_i/(T-1),\qquad
\sum_iD_i\le2\ell/T^9,\qquad
2^{3mL^2}\le K_s^r\le2^{4mL^2},\qquad K_s\le2^m . \tag{1}
$$

第三项的上界只需 $L^5+L^{34}\le mL^2$。以下使用两种不同的估计：

* **先取 $L$ 大。** 对任意固定 $a,b$，$m^a Z^b/T\to0$。故 $m^{O(1)}\sum D_i$
  可小于 $\ell$ 的任意固定正比例，一致于 $w,Q$；同理 $\ell/M=Z^{20}/T$。
  这里没有让 $Q$ 消掉比例。
* **最后取 $Q$ 大。** 固定 $L,T,w$ 后，任意 $C(1+N)^b$ 的对数都是
  $o_Q(\ell)$，其中 $C,b$ 可以依赖上述固定数据。任意有限多个此类条件及
  $M\ge B(L,T,w)$ 可同时满足。**不能**用此规则支付 $(1+N)^{\sum D_i}$。

只涉及 $L$ 的上游最终条件可以原样保留，因这里允许一个与 $J,w$ 无关的
未知起效点。用到的是 $L^a/m\to0$ 和 $m^a/Z\to0$（固定 $a$）。

## 2. Seed：启动和收尾

沿 [Seed/Trim:714][trim] 反向检查 `bundle_starts, bundle_passive, eventually_scalar,
scalar_starts, eventually_plan`。写 $d=|Y|$，它不依赖 $L$。这一节其实只需
$T\ge4Z^{18}$ 且 $L$ 充分大。

**整除与插值。** [Core/Growth:417][growth] 和 [Seed/Start:113,403][start]
用到的模数为

$$
Z,\ Z^2,\ Z^5,\quad (Z^{12}+2d)(Z^6+1),\quad(8m^2Z+1)(m^2+1).
$$

启动另取素数 $2Z<q_0\le4Z$，收尾取 $Z/(2m^2)<q_1\le Z/m^2$。
由 Bertrand 定理可取，全部模数不超过 $T$。于是

$$
e_i=\mathrm{extra}_i=\lambda D_i,\quad
g_{s,i}=(\lambda+s\lambda^2)D_i\le2e_i,\quad
\mathrm{slowGrowth}_i=m^{100}\lambda^5D_i,\quad
4\sum_{j>i}D_j\le e_i .
$$

启动有 $D_i/q_0+2\sum_{j>i}D_j\le e_i$ 且 $q_0^m\le K_0^r$，足以执行
`Readable` 的对角插值。收尾时取 $h=\lfloor(\log_2 K_{L^8})/L\rfloor+3$，
则 $20hL^3\le m$，$q_1^h\ge m^h\ge K_sm^2$，且
$\log_2 q_1\ge0.95L^2$、$q_1\lambda\le1/m^2$。由 $D_i+e_i\le2D_i$
和尾和界得 `Plan.jetRoom`（`Seed/Trim:475–569`）。

**维数。** 按 `Seed/Basic:93–235`，每个 `Orders` 至多有
$(g+1)(g+e+1)$ 个元素，故标量输入和总指标数满足

$$
|A_0|\le N^{m^2},\qquad
|\mathrm{Idx}_s|\le(2K_s+1)^{rm}(4N)^{4m^2}.
$$

慢单项式数 $U$ 及操作数 $V$ 分别至多 $(1+m^{100}N)^{dm}$、
$(1+m^{100}N)^{2dm}$。对数均为 $o_Q(\ell)$；事实上 $N\ge T^{20}$ 给出
$\log N/\ell\le20\log T/T^{19}$，故这一步对所有 $Q$ 一致。可取
$(2|A_0|)^4\le e^{\ell/2}$、$|\mathrm{Idx}_s|\le e^\ell$、
$(2U)^4\le e^{\ell/4}$、$U^2V\le e^{\ell/100}$。
任意 `Small` 的两个非空自由标签大小 $a,b$ 满足 $ab\le e^{\ell/100}$，
其总指标数 $U^2Va^4b^2\le e^{\ell/20}$。这里没有预先固定自由标签。

**高度。** 由 `Core/Growth:653,676`，$c\ge1$ 时

$$
\log\mathrm{scalarHeight}(s,c)=m\log(4rK_sc)\sum_iD_i,\qquad
\log\mathrm{slowHeight}=d(\log4)m^{100}\sum_iD_i .
$$

取 $c=1$，由 (1) 两者均不超过 $\ell$。`Seed/Start:273,511` 中两种
`catalystFee` 只涉及 $L$：慢块位数至多 $md(12L^2+1)$，标量块位数为
$m^2(L^2+2L+3)$，乘 $0.555L^{18}/m^2$ 并加常数后分别为 $O_d(1)$、
$(0.555+o(1))R$，满足 $L^{10}$ 和 $0.60R$ 两个门槛。其余启动、
裁剪、质量和价格结算照 `Seed/Trim` 的逐点证明，得到 `Seed.Works`。

## 3. Loop：曲线输入的常数

两种时钟记为 $A,C$，阶为 $o_A,o_C$，指标数为 $I_A,I_C$。
按 `Bridge/Exchange:278` 与 `Bridge/Clock:130,174`，

$$
o_A\le o_C=(m^{100}+3m)\sum_iD_i\le\alpha\ell,\qquad
\alpha=\frac{2(m^{100}+3m)}{T^9},\qquad
I_A,I_C\le(1+o_C)^{m(m+d)}. \tag{2}
$$

所以阶不超过 $\ell$，且 $\log I_A+o_A\log\max(1,d)\le\ell$。

**先固定有限程序。** [Swap/Phase:369][phase] 的 `program A v` 在指定臂和地方后
就选好了，适用于所有细胞数和位移。对其中各条环路命令，依 `Loop/Spec:155`
选出原始臂和重复映射，使用其**曲线**输入 `Arc.Available`，不是从抽象的
`Loop.Available` 倒推。按 [Loop/Proof:40][loop] 先取精度参数 10，
从而每条命令有固定指数 $c\ge2$ 和固定损失 $q$（`Loop/Endpoint:78`）。
这不要求同一个常数适用于任意绕数。

写 $a=2^{1000R}$、$F=\lambda^8N$。对 $2\le V\le K_{L^8}$，曲线输入另有
起效点 $b(V,a)$，但只需 $M\ge b(V,a)$。固定 $L$ 后对有限个 $V$ 和命令取最大，
交给 $Q$。相反，`probe_ok` 是比例条件。由

$$
20L^2+c(m+1000R)\le 2m^3,\qquad (Va)^c\lceil\ell\rceil\le M
$$

可用该输入，第二式由第一式和 $\lceil\ell\rceil=\ell$ 推出。下面逐项检验
[Loop/Parameters:53–88][sched] 的剩余要求：

* `clock` 由 (2)。对原始坐标集 $\iota$，`Sheet` 的大小固定于 $\iota,V$；
  因 $\log(I_A\,|\mathrm{Sheet}|\,cM)=o_Q(\ell)$ 且 $\ell\le M$，
  `slots, volume` 同时成立。
* 设 $x_i=\lambda^{10}w_i\ge1$，$u_i=\lceil x_i\rceil\le2x_i$。
  则 $\lfloor cM/u_i\rfloor\le\lfloor c\lambda^{10}D_i\rfloor
  \le\lfloor\lambda^7D_i\rfloor$。按 $w_iD_i=N$，
  $\sum_i(m^{100}+m)D_i(cu_i+1)\le2(2c+1)m^{101}\lambda^{10}N\le F$。
  这是 `order, exact_cost`，后一项不能靠 $Q$ 支付。
* `loglog, cm_ok, m_ok, arc_cost` 各自不超过
  $[2+c+(q+2)(1+c)+cm+1]M\le F$，因为 $\log V\le m$。
* $2/a\le e^{-200R}$，$100F\le\lambda^7N$，$a\lambda^{20}\ge128\lambda^{-3}$，
  故 $-aM+100F\le-\lambda^{-3}N$，覆盖 `rank, covers, error`。

由 `Loop/Proof:51–55` 的逐点 `rectify` 和 `gate_of_rect`，得到位移上界
$2^{1000cR}$ 的 `Gate`。自由作用及其指标集在此之后才传入，门槛不依赖它们。
再按 `Swap/Protocol:511–554` 取所有普通命令的界和环路指数 $1000c$ 的有限
最大值 $d_*$。只要 $H\ge 2^{d_*R}$，整个程序就满足 `Cmd.Ready`。

## 4. Swap：有限代表不能只靠有限性

**位移。** 记 $P_\pi=\operatorname{diag}(1,1,\pi)$，
$B=r_\infty^t$，$Z_\infty=B^{-1}$、$Z_f=I$。用 `Swap/Jump:128`，
投影取 $I$，则 $P_\pi B=\mathrm{hi}^t$、$P_\pi=\mathrm{lo}_v^t Z_v$。
高、低整数变换都可用行和上界 3；`outer` 只是选取单个变量。

**大小。** 令 $k=2d=6$，$n=2|\mathrm{program}|+1$。依
[Swap/Restriction:604][fits]，取

$$
B_0=2^R,\qquad e=d_*+402,\qquad f=\mathrm{AGL.Tiling.exponent}(k,e),
\qquad U=B_0K_s,\quad V=UB_0^f,\quad H=B_0^e.
$$

$f$ 仅依赖固定数据且 $f\ge e$。边距取 $3K_s$。充分大时
$3V\le B_0V\le K_{s+1}$（$L\ge f+2$），$2m\le H$，$n<H$，
$\lceil e^{200R}\rceil m\le B_0^{401}\le H$，$6km(Z^{50}+1)\le B_0$。
`payload, coarse` 的二进制对数分别至多 $km^2\le m^2L^2$、
$k^2m+fkmR\le mL^{40}$。由 `Atlas.exists_atlas, tiles_good`，各阶段
可在选择 $Q$ 之前就固定满足 `Good` 的 $t_s$。

**高度。** [Shared/AGL/Tile:531][tile] 的每行宽度不超过 $V$；
`entry_natAbs_tile` 给出线性部和偏移的整数条目绝对值至多 $V$。
逆线性部、逆偏移由同文件 `AGL.coord_natAbs_le:646` 的幺模矩阵余子式界
至多 $k!V^k$。按 `Swap/Position:161,186` 每列都用同一个线性部，
不必对 $km$ 维矩阵取行列式。这里使用带 $U$ 的构造，不是只适用 $U=1$ 的
`turnkey`。`Small` 的直接变换也有 $UH\le V$。

模定向只更换标签。由 [Swap/Gauges:143–193][gauges] 和 `Swap/Phase:57–68`，
复数坐标变换只用固定的比较矩阵及其逆，线性部为常数，平移为
$\delta\eta$，次数至多 1。正反向各项系数绝对值之和可用
$W=Ck!V^k$ 控制，$C$ 仅依赖固定臂。特别是 $\log W=O(m)$。
设 $q_0'=m(m+d)$。按 `Bridge/MaskCost:125–172` 引用的逐点仿射代换界，
对两种时钟都有

$$
\log\max(1,\|\mathrm{aff}\|)
\le q_0'\log(1+o_C)+o_C\log((q_0'+1)W)\le \ell. \tag{3}
$$

第一项是 $o_Q(\ell)$，第二项由 $\alpha\log((q_0'+1)W)\to0$ 一致控制。
次数至多 $o_C\le N$，所以 `Bounded, SmallBound` 成立。这一步若只有
“固定 $L$ 下代表有限”就不能控制第二项。

**指令合成。** 由 $3/T\le\lambda^7$ 有
$E=\lambda^7N+2+\ell\le2\lambda^7N$。`Swap/Restriction:492–540` 中
五项 `Allowance` 为

$$
\begin{aligned}
nE&\le\lambda^6N,& nE-\lambda^{-3}N&\le-m^{30}N,\\
2n-5M&\le-M,&2n\lfloor\lambda^7D_i\rfloor&\le\lfloor\lambda^4D_i\rfloor,\\
2(n+1)e^{-200R}&\le e^{-100R}.
\end{aligned}
$$

只用 $2n\lambda\le1$、$m^{30}+1\le\lambda^{-3}$、$M\ge n$、$R\ge n+1$。
按 `Swap/Restriction:691–701` 末尾的 `Stage.exchange_exists`，逐个传入
`Jumps, Fits, Allowance, Bounded, SmallBound, Ready`，得到每个嵌入所需的
`Exchange` 和 `Low`。同一阶段的所有嵌入共用 $t_s$。

## 5. Bridge：同一阶段共用一份储备

按 [Bridge/Assembly:148–167][assembly] 的调用顺序，除 `Exchange` 外尚需
`Room, Enough, Allowance, tune, swing, FeeOK, Small` 以及 $M>0$。

**次数和误差。** `Bridge/Joint:188–220` 所需的条件由
$2\lambda<1$、$\lambda^3m^{100}+\lambda^2\le1$ 给出：

$$
g_{s,i}+\lambda^5m^{100}D_i+\lfloor\lambda^4D_i\rfloor
\le g_{s+1,i}<D_i .
$$

由 $100/T\le\lambda^4-\lambda^6$ 及 $\lambda m^{30}\le1$，

$$
\mathrm{tally}=\lambda^6N+100\ell\le\lambda^4N,\qquad
\mathrm{saving}=(Z^{30}+1)M\ge m^{30}N=\mathrm{digits}.
$$

故 $\mathrm{tally}-\mathrm{digits}$ 和 $22\ell-\mathrm{saving}$ 都不超过
$-m^{20}N-1$，两项误差相加仍不超过 $\exp(-m^{20}N)$。

**平移和代换。** `Bridge/Joint:140–154` 的 `slip, jog` 各项范数至多
$(r+2+3\pi)2^m$。用 (3) 的平移情形得到算子范数至多 $e^\ell$。
`Rep` 大小为 $Z^{30}+1$，也不超过 $e^\ell$，满足 `Bridge/Tracking:110`。
令 $W_j=I_j2^{o_j}$，$j=A,C$。由 (2)，

$$
W_A\le e^\ell,\qquad I_AI_C W_C W_A^2\le e^\ell .
$$

这是 `Bridge/Weyl:338,380` 的 `overhead, projectCost`，于是
`Bridge/Tune:252` 给出 `swing` 范数至多 $e^{2\ell}$。

**系数调整。** `Bridge/Tune:270–289` 使用的 `sparse` 由
$(2N+1)^{rm}\le e^\ell$ 给出。`Head, Slot, Deck` 的大小是依赖 $L,t_s$
的常数乘 $M$；`Code, Tracks` 固定于 $L,t_s$。因此所有宽度不超过 $e^\ell$。
`Bridge/Amp:107–153` 的分数函数 `meter` 可先固定；编码、解码范数由
`Bridge/Moment` 的插值矩阵范数控制，对整个单位圆一致。这两个常数可能很大，
但既不依赖 $Q$ 也**不作为时钟阶的幂底数**，所以能用第 1 节的第二条规则。
由 `Exchange.boundsA/C` 和 $W_A\le e^\ell$，`coat` 范数至多 $e^{3\ell}$、
次数至多 $2N$。`follow` 使用 `norm_post` 及 `norm_order`，范数至多 1。
这些正是 `TunableScript.tune` 的逐点假设，并不对单位圆上的点分别选 $Q$。

**价格。** 用 [Bridge/Allowance:247–289][allow] 的逐点证明。
`Head, SlowMono, S₀, S₁, Code` 的二进制对数及 $L^{10}$ 均可取到
不超过 $\ell/1000$。由 `pot_eq, packet_eq` 立即有
$2\,\mathrm{regularCost},2\,\mathrm{thinCost}\le\ell$，且
$|\mathrm{Head}|\,|\mathrm{Code}|\le e^{\ell/100}$，即 `Small`。
另外取 $M\ge e^{100R}$，得到 `rank_bits` 所需的 $100R$ 节省。
其余 `eventually_env, eventually_bend, eventually_broadcast` 的最终量词
只有 $L$；分别由 $m\ge6d$、$L^{58}\le m$ 及
$1000+41(30L^2+1)\le L^{10}\le R$ 保证。将这些条件代入
`Allowance` 两次 `passive` 的原不等式即可，没有剩余的 `fast L` 条件。

所以 `Exchange.bridgeStep` 给出 `BridgeStep`，其储备
$b_s=t_s.\mathrm{bundle}(p)$ 只依赖 $s,p$，不依赖嵌入。

## 6. 合并与结论

[Descent/Main:64–102][main] 中 `Ready` 的纯 $L$ 条件对充分大的 $L$ 成立，
另需

$$
\frac{L^{20}}{T}\le\min(\lambda^3-\lambda^4,\ m^{20}-m^{10}),
$$

这由第 1 节成立。固定这样的 $L$，再给任意允许的 $w$。有限程序、有限模数、
有限个阶段及各自的 $t_s$ 均已固定。对所有需要 $Q$ 的下界取最大值；
不用对后选的自由作用、单位圆点或任意系数作逐个取最大。于是**同一**
`Pace` 上同时有 `Ready`、`Seed.Works` 及
$\forall s<L^8\ \exists b_s,\ \mathrm{Good}(p,Y,\mathcal H,s,b_s)$。
由 `Descent/Main:346` 的 `Pool.runs` 得 `Runs`。这里用的是逐点组装，
不是 `Descent.runs` 的极限结论。

**纸笔结论。** 在上述上游曲线和张量引理输入下，本推导给出
[条件 H](pi-repeat-budget.md) 的一个证明，指数可取 4。它没有给出
起效点 $L_0$ 的数值，也没有计算出 π 最后一次过早重复在哪里。
要得出数字结论，还要用独立的样本构造、插值和 `no_runs` 那一侧的证明；
本篇的源码校验并不验证那些步骤。

[src]: https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods
[trim]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Seed/Trim.lean#L714
[growth]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Core/Growth.lean#L417
[start]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Seed/Start.lean#L113
[phase]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Swap/Phase.lean#L369
[loop]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Loop/Proof.lean#L40
[sched]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Loop/Parameters.lean#L53
[fits]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Swap/Restriction.lean#L604
[tile]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/Shared/AGL/Tile.lean#L531
[gauges]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Swap/Gauges.lean#L143
[assembly]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Bridge/Assembly.lean#L148
[allow]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Bridge/Allowance.lean#L247
[main]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Descent/Main.lean#L64
