# 两段重复，怎样直接送入算术张量的三维样本？

我们希望限制 π 里长串过早重复的次数。以下把任意间距的问题分成两部分：
已有定量界的有理逼近，以及 OpenAI 的 `KeyData.Sample`。给定整数 $J\ge1$，
后一部分最多要用 **$128J+1$ 组固定权重**。两起点的距离就能提供 `tilt`，
无需先估计 π 的无理数度。全篇是纸笔推导，未在 Lean 中重放。

**边界。** 下文证明从有限样本排斥到坏尺度计数的换算；没有把上游的定性结论
当成样本数的有效上界。另见[有理平面法](pi-repeat-planes.md)，它不需要这套接口。

## 1. 同时右移，让所有位置共用一组比例

写 $P=2^j$，$j\ge0$。设 $0\le v<u\le JP$，有整数 $p_0$ 使

$$
|\pi(10^u-10^v)-p_0|<10^{-P}.
$$

这包括两起点开始的 $P$ 位完全相同，但不要求反过来成立。记有上述见证的
$j$ 总数为 $B(J)$。令 $C=2J$，先单独记下 $P<512C$ 的 $O(\log(2J))$ 个尺度。其余取

$$
d=\left\lfloor\frac{u+P}{64(C+1)}\right\rfloor,\qquad
t=64Cd,\qquad r=64d,\qquad g=u-v.
$$

有 $t\ge u$：舍入前比 $u$ 多 $(CP-u)/(C+1)\ge P/3$，舍入损失小于 $64C$。
同理 $P/2\le t\le (J+1)P$，$d\ge4$。同时右移 $t-u$ 位，置

$$
U=10^t,\quad V=10^{t-g},\quad p=10^{t-u}p_0,\quad
\xi=\pi(U-V)-p .
$$

因 $t+r\le u+P$，有 $|\xi|<10^{-r}$，而 $t=Cr$ **恰好**成立。

## 2. 两种情形用同一张标记表

对 $U\pi$ 取[前篇式 (4)](pi-repeat-planes.md)的相邻收敛分数 $a_i/c_i$，
将门槛换成 $10^{3r/8}$。固定

$$
\delta=\frac{3}{8C+3},\qquad h=2^a\ge\max(32,8C+3)
$$

其中 $h$ 取最小可能值。下列任一情形都给出
[$q=c10^n$ 的例外逼近](pi-frequent-words.md)，参数为同一对 $\delta,h$：

* 若 $g\le r/4$，取 $q=U-V$，$c=10^g-1$，分子为 $p$。
  因 $g\le r/4\le\delta(t-1)$，得 $c\le q^\delta$。且 $|q\pi-p|<10^{-r}$。
* 若 $c_2>10^{r/2}$，取 $q=Uc_1$，$c=c_1$，分子为 $a_1$。
  因 $\log_{10}c_1<3r/8$，得 $\log c_1/\log q\le\delta$，且 $|q\pi-a_1|<10^{-r/2}$。

两种情形均有

$$
t-1\le\log_{10}q\le(C+3/8)r,\qquad
(\delta+1/h)\log_{10}q\le r/2.
$$

令 $l=\lfloor\log_2(t-1)\rfloor$。因 $C\ge2,t\ge256C$，
上端小于 $3(t-1)/2<3\cdot 2^l$，故 $l$ 是 Darling 的标记。
固定 $l$ 时 $P/2\le t\le (J+1)P$ 仅允许 $O(\log(2J))$ 个 $j$。
按[高频词篇式 (3)](pi-frequent-words.md)，这两类加起来至多占
$O(J^4(\log(2J))^4)$ 个尺度。后文只考虑

$$
g>r/4,\qquad 10^{3r/8}\le c_2\le 10^{r/2}.
$$

## 3. 两个小向量和一个补列

在 $K=\mathbb Q(\mathrm i)$ 中取标准的 $\mathrm i$，标记唯一无穷处以及 2、5
上方的**全部**有限处。同一个有理素数 $\ell$ 上方都按 $|\ell|=\ell^{-1}$
归一化。见上游 [`RootI`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/RootI.lean)
及 [`Betti.compat` 与 `chart`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Key.lean#L81)。
取比较矩阵和无穷处有理换基

$$
\mathrm{cmp}=\mathrm{diag}(1,1,\pi),\qquad
r_\infty=\begin{pmatrix}1&0&1\\0&1&-1\\0&0&1\end{pmatrix}.
$$

无穷处的测试是 $R=r_\infty\mathrm{cmp}^t$，即
$R(x)=(x_1+\pi x_3,x_2-\pi x_3,\pi x_3)^t$。
有限处的有理换基和测试均为单位阵；比较矩阵为对角阵，故保持任何有限处权重分块。

令 $w=t$，$A_0=64C$，$b=\lfloor(t-g)/d\rfloor$，
$s=(\lfloor(A_0+b)/3\rfloor+3)d$。取

$$
y_i=(-a_i/U,(a_i-pc_i)/V,c_i)^t,\qquad X=10^s[y_1,y_2,e_1],
$$

其中 $e_1$ 是第一标准基向量，第三列只负责补成基。下表中每项在无穷处乘
$\log(10)/w$，在 $\ell$ 上方乘 $\log(\ell)/w$，得到实际权重。所有对数默认为自然对数。

| 处 | 第 1 行 | 第 2 行 | 第 3 行 | 三行合计 |
| --- | ---: | ---: | ---: | ---: |
| 无穷 | $(A_0+23)d-s$ | $(b+23)d-s$ | $-33d-s$ | $\ge4d$ |
| 2、5 各自 | $s-(A_0+1)d$ | $s-(b+1)d$ | $s$ | $\ge5d$ |

因 $w=A_0d$，权重只依赖 $J,b$。$0\le b\le64C$，所以至多 $128J+1$ 档。
每处平均权重至少 $\kappa=1/(64C)$，因为 $4\log10>3$、$5\log2>3$。

写 $\epsilon_i=a_i-c_iU\pi$。无穷处有

$$
R y_i=(-\epsilon_i/U,(\epsilon_i+c_i\xi)/V,\pi c_i)^t,\qquad
|\epsilon_i|<10^{-24d},\quad |c_i\xi|<10^{-32d}.
$$

因此前两列各行的模至多 $\exp(-\mathrm{wt}\cdot w)$，所留 $d$ 吸收因子 2 和 π。
有限处同样的界由分母 $U,V,1$ 直接得到，标记外所有列均整。

## 4. 逆矩阵的一行同时记住间距和误差

由 $|a_1c_2-a_2c_1|=1$，有 $|\det X|=10^{3s}/V$。
因为 $(U,V,p)X=(0,0,10^s U)$，故

$$
\boxed{\displaystyle e_3^t(RX)^{-1}=\frac{(U,V,-\xi/\pi)}{10^s U}.}
$$

第一分量的模最大。选取 `k=3, z=1, y=2`（从 1 编号），要求的比值就是

$$
\exp(-100w)< V/U=10^{-g}\le\exp(-w/(2C)).
$$

这里仅用 $w/(4C)<g\le w$。因此可取 `a` 为 $1/(2C)$、`A` 为 100。
粗高度也满足：$0\le s\le w$、$|p|<4U$、$|a_i|<5Uc_i$，
所以各标记处 $X$ 和测试矩阵乘 $X$ 的每项模至多 $10^{5w}$。
由余子式和 $|1/\det X|\le10^{3w}$（逐处成立），逆矩阵各项模至多
$2\cdot10^{13w}<\exp(100w)$。这核对了
[`KeyData`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Key.lean#L182)
及 [`Sample`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Key.lean#L243)
的数值条件，倾斜和高阶展开都在无穷处。

## 5. 缺少什么样的有限估计？

上游 [`Pace`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Core/Pace.lean#L22)
用 $m=2^L$ 个样本，同一组要有相同的测试矩阵和权重。给整数 $T\ge2$，若有
$w_1\ge T^{10}$，$w_{i+1}\ge T w_i$，则对任意正整数 $Q$ 可取

$$
N=Q\,T!\,T^{10}\prod_i w_i,\qquad D_i=N/w_i .
$$

每个 $D_i\ge T^{10}$，并且能被所有 $1,\ldots,T$ 整除。辅助次数 $N$ 还可任意增大。
上游 [`pace_freq` 与 `obstruction`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Descent/Engine.lean#L377)
用无界样本抽出这样的数据，先选合适的 $L$，再取足够大的 $T$。
[`runs`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Descent/Main.lean#L361)
的两个“最终”量词顺序不能倒过来。

**条件换算。** 假设对给定 $J$ 的每档都能排除上述 $m$ 个分离样本，且 $m,T$ 通用。则

$$
B(J)\ll J^4(\log(2J))^4+Jm\log(2JT).
$$

证明：每个剩余的 $j$ 只留一个见证。$w<T^{10}$ 时 $P<2T^{10}$，先付
$O(\log T)$ 个尺度。每档从小到大贪心取 $j$，每取一次删掉从它开始的
$\lceil\log_2(2(J+1)T)\rceil$ 个连续指数。因 $P/2\le w\le(J+1)P$，
下一次选到的 $w$ 至少放大 $T$ 倍，所以每档不到 $m$ 次。合并第 2 节即得。

**不能由接口直接推出速率。** `Comparison` 只要求可逆；若要用
[`KeyFromArm`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Armory/Key.lean#L19)
的证明路线，还须实现指定的比较矩阵，并追踪原证明中 $L,T$ 随 $J$ 的变化。
即便知道固定参数下样本最终消失，也不等于知道这些参数的增长率。
