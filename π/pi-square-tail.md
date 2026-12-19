# π 能否从某处起只在平方位置写 6，其余全写 7？

**采用 Goel 2026 年 12 月 17 日第二版预印本的推论 5.2，可以排除。**
十进制和十六进制一起成立，甚至允许再改任意有限个位置。
这个输入所依赖的核心下界尚未完整形式化。这里把结论标成**依赖预印本**，
没有声称已独立证明该下界，也没有得到任意串覆盖或正规性。

这是 GitHub 项目 [Six-Seven 的第一组问题](https://github.com/Sio-MLST/Six-Seven/blob/be174b3a86bd6c12a62593e1573d31f9846ae7cc/SixSeven/Ladder.lean#L18-L20)
中的 `squares_dec` 和 `squares_hex`。
[它的约定](https://github.com/Sio-MLST/Six-Seven/blob/be174b3a86bd6c12a62593e1573d31f9846ae7cc/SixSeven/Defs.lean)
是先随意跳过 $N$ 位，之后从 1 重新编号。前面几位不符合规律，不能排除很远处才开始符合。

**更一般的结论。** 对任意整数底 $b\ge2$，任意两个合法数字 $u,v$ 和任意 $N\ge0$，
以下预测与 π 的真实数字有无穷多处不符：

$$
d_{N+n}=
\begin{cases}
v,&n\text{ 是正平方数},\\
u,&\text{其余 }n\ge1.
\end{cases}
$$

也就是说，不能把数字限制为这套精确的位置安排。仍未排除 π 从某处起只用 6 和 7、
而这两个数字的具体位置可以任意选择。

## 1. 从数字规则到一个等式

以 $d_j=\lfloor b^j\pi\rfloor\bmod b$ 表示小数点后第 $j$ 位。定义

$$
T_b=1+2\sum_{m\ge1} b^{-m^2}.
$$

例如 $b=10$ 时，$(T_b-1)/2$ 的前 16 位小数为 `1001000010000001`。
每个正平方位置有一个 1。若预测仅有有限多处错误，则

$$
b^N\pi-\lfloor b^N\pi\rfloor
=\sum_{n\ge1}d_{N+n}b^{-n}
=\frac{u}{b-1}+(v-u)\frac{T_b-1}{2}+r,\qquad r\in\mathbb Q ,
\tag{1}
$$

其中 $r$ 是改动数字的有限和。第一处等号可由
$d_j=\lfloor b^j\pi\rfloor-b\lfloor b^{j-1}\pi\rfloor$ 望远镜求和再取极限。
若 $u=v$，(1) 违反 π 的无理性。否则 $T_b=A+B\pi$，其中 $A,B\in\mathbb Q$。
尤其对原题无一例外的 6、7 排列，

$$
T_b=1+\frac{14}{b-1}+2\lfloor b^N\pi\rfloor-2b^N\pi .
\tag{2}
$$

## 2. 真正用到的新算术输入

取 $\tau=i\log b/\pi$。要特别区分两个常见记号：

| 用途 | 量 | 此处的值 |
|---|---|---|
| Jacobi theta 函数 | $t=e^{\pi i\tau}$ | $1/b$ |
| Eisenstein 级数 | $q=e^{2\pi i\tau}$ | $1/b^2$ |

写 $\sigma_s(n)=\sum_{d\mid n}d^s$，并令

$$
U=E_4(\tau)=1+240\sum_{n\ge1}\sigma_3(n)q^n,\qquad
V=E_6(\tau)=1-504\sum_{n\ge1}\sigma_5(n)q^n .
$$

本篇需要的输入只有下面这一句：

> **假设 G。** 对上述 $b$，$\pi,U,V$ 在 $\mathbb Q$ 上代数独立。
> 即任何非零有理系数三元多项式都不在 $(\pi,U,V)$ 处取零。

Dave Goel 的 [第二版推论 5.2](https://github.com/david44hello/paper_nesterenko-five-number-conjecture-modular-schanuel/blob/56aac935658b7b5389ef927c23a83ace02a75618/paper/paper_107-A_D_v2.tex#L892-L904)
对 $0<|q|<1$ 的代数数 $q$ 给出更强的五数代数独立性。
这里 $q=1/b^2$ 是有理数，直接取其中三个即可。
经典 Nesterenko 定理在这个输入处给出 $E_2,E_4,E_6$ 的代数独立性，
它单独缺少这里要用的 π。

这条路线与 OpenAI 算术张量几何的联系见
[Goel 的上游输入](https://github.com/david44hello/paper_nesterenko-five-number-conjecture-modular-schanuel/blob/56aac935658b7b5389ef927c23a83ace02a75618/paper/paper_107-A_D_v2.tex#L334-L353)。
他使用 OpenAI 的[周期与单值群论文](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026)
以及 Schanuel 论文的 Kummer 像引理。由 Schanuel 猜想的通常陈述本身不能直接读出假设 G。

[作者说明](https://github.com/david44hello/paper_nesterenko-five-number-conjecture-modular-schanuel/tree/56aac935658b7b5389ef927c23a83ace02a75618)
明确区分了已形式化的代数和微分步骤、从主下界到各推论的推导、以及尚未形式化的主下界。
本篇核对的是 [v2](https://doi.org/10.5281/zenodo.25355487)，主手稿源文件 MD5 为
`b3aa1bfb95c88151c58a0710646cc14c`。本文不把对上游结果的引用当作独立复核。

## 3. 一个可以直接展开的多项式

下面是经典恒等式以及代数消元，无需给未知的 $N$ 设上限。
写 $X=\theta_2(0,t)^4,\ Y=\theta_4(0,t)^4$。
由 [DLMF 20.2.3](https://dlmf.nist.gov/20.2.E3) 和 [20.7.5](https://dlmf.nist.gov/20.7.E5)，

$$
T_b=\theta_3(0,t),\qquad T_b^4=X+Y.
$$

在格子 $\mathbb Z+\mathbb Z\tau$ 上用 [DLMF 23.6.2–4](https://dlmf.nist.gov/23.6.E2)。
这里 DLMF 的 $\omega_1$ 是**半周期**，取 $1/2$，得

$$
(e_1,e_2,e_3)=\frac{\pi^2}{3}(X+2Y,\ X-Y,\ -2X-Y).
$$

代入 [DLMF 23.3.6–7](https://dlmf.nist.gov/23.3.E6) 的
$g_2=2\sum e_j^2,\ g_3=4e_1e_2e_3$。
按[通常的归一化](https://github.com/david44hello/paper_nesterenko-five-number-conjecture-modular-schanuel/blob/56aac935658b7b5389ef927c23a83ace02a75618/paper/paper_107-A_D_v2.tex#L415)
$g_2=4\pi^4 U/3,\ g_3=8\pi^6 V/27$，故

$$
U=X^2+XY+Y^2,\qquad
2V=(Y-X)(X+2Y)(2X+Y).
$$

于是 $4U-3T_b^8=(Y-X)^2$ 且 $3T_b^8-U=(X+2Y)(2X+Y)$。
消去 $X,Y$ 得

$$
\boxed{4V^2=(4U-3T_b^8)(3T_b^8-U)^2.}
\tag{3}
$$

若 (1) 成立，把 $T_b=A+B\pi$ 代入 (3)。则下面的有理系数多项式在 $(\pi,U,V)$ 处取零：

$$
4z^2-\big(4y-3(A+Bx)^8\big)\big(3(A+Bx)^8-y\big)^2 .
$$

它的 $z^2$ 系数是 4，因此肯定非零。与假设 G 矛盾，证毕。

同一论证还说明 $T_b$ 在 $\mathbb Q(\pi)$ 上超越。否则 (3) 使 $V$ 在
$\mathbb Q(\pi,U,T_b)$ 上代数，$\pi,U,V$ 的超越次数至多是 2。

## 4. 有限复核

```bash
python3 -B π/pi-square-tail.py
```

[脚本](pi-square-tail.py)从定义直接算出两个 Eisenstein 级数及平方级数的整数系数，
核对 (3) 在 $t^0$ 至 $t^{192}$ 的 193 个系数，尤其检查了 $q=t^2$ 的换算。
又在七种进制中用分数精确核对 392 个有限求和例子，包含前缀修正与平方数边界。
程序不检验假设 G，(3) 在全部次数上的保证来自第 3 节恒等式。

## 5. Lean 验证的具体范围

[独立编译的 Lean 文件](pi-square-tail.lean)已经在 Lean 4.36.0、mathlib 提交
`fc4f59e577feb1a4956671bc04ac18aaaf8cd842` 上通过。采用与 [Six-Seven 原定义](https://github.com/Sio-MLST/Six-Seven/blob/be174b3a86bd6c12a62593e1573d31f9846ae7cc/SixSeven/Defs.lean) 相同的 `digit` 和 `SparseTail`。没有导入含有未完成证明的 `Ladder.lean`。

| 已检查的步骤 | 文件中的名称 |
|---|---|
| 从自然数下取整取模出发，对真实数字求和 | `digit_hasSum` |
| 在所有正整数中取出正平方数，核对求和下标 | `square_hasSum` |
| 任意有限处错误只贡献有理修正，推出 $\pi=A+B T_b$ | `forced_line` |
| 用三个经典公式做多项式消元，排除上式，包括 $B=0$ | `eliminate`、`no_affine_theta`、`no_line` |
| 在任意下标之后都找得到至少一个错误 | `infinitely_many_errors` |
| 提取十进制和十六进制的条件结论 | `squares_dec_of_independence`、`squares_hex_of_independence` |

**外部前提仍有两组。** 对实数 $U,V$，文件要求 `AlgebraicIndependent ℚ ![Real.pi,U,V]` 和 `ClassicalIdentities b U V`。后一项要求存在实数 $X,Y$ 同时满足第 3 节的 $T_b^4=X+Y$、$U=X^2+XY+Y^2$ 和 $2V=(Y-X)(X+2Y)(2X+Y)$。文件中 $T_b$ 从平方级数定义。把 $U,V$ 取为实际的 Eisenstein 级数并证明这两组前提需要第 2、3 节的外部结果。这些前提在定理参数中明确给出，未将它们注册成公理。

在已经配置好上述 mathlib 版本的项目根目录，可单独重放。将 `PI_REPO` 设为本仓库的绝对路径。

```bash
lake env lean "$PI_REPO/π/pi-square-tail.lean"
```

本次复核使用相同版本的 `lean -j2`，从 mathlib 的官方编译缓存加载依赖。三个 `#print axioms` 检查均只列出 `propext`、`Classical.choice`、`Quot.sound`。它们检查的是**由前提推出结论**的证明。
