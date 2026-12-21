# The comparison for weighted hits

[Blocks](blocks.md) · [Prime products](weights.md) · [Partitions](planes.md)

## 1. The real integral

Work on the remaining family (10) of [Blocks](blocks.md), separately on each block with weight (13) from [Prime products](weights.md#2-a-nonnegative-weight-at-hits). Uniform time $`s=g_0t\bmod1`$ at $`y_i=v_i/g_0`$ preserves the modified marks and normal $`m`$, since the numerator vector changes by an integral multiple of $`y`$ and $`d_{v_i}\mid y_i`$.

Use the positive majorant from [Exterior Scores, Integrals §1](../exterior-scores/integrals.md#1-a-positive-majorant). To recall its normalization, let $`\Phi`$ be the indicator of the product of rounded intervals $`I'_i`$ and use $`z_i=A_i/r_i`$ where $`A=g m/H`$. In a numerator class $`n\bmod\mathbb Z y`$ the time integral without marks or weight is

```math
\frac1{N^2 H}
K_\Phi(\mathbf x,A),\qquad
K_\Phi(\mathbf x,A)
  =\int_{\mathbb R}\Phi\left(\frac{\mathbf x\times A}{|\mathbf x|^2}+u\mathbf x\right)du.
```

Indeed $`A=-\mathbf x\times N(y s-n)`$, and the coefficient along $`\mathbf x`$ has derivative $`N^2 H`$. The marks, weight and restriction (8) are constant on the class.

There is a finite sum $`T(\mathbf x,z)`$ of products of separate smooth functions of each $`x_i,z_i`$, with $`z_i`$ factors supported in a common compact set avoiding zero, such that on $`A\cdot\mathbf x=0`$

```math
1_{\{\min |z_i|\ge\eta\}}K_\Phi(\mathbf x,A)
  \le T(\mathbf x,z),
  \qquad
0\le\mathcal L_{\mathbf x}(T)
:=\int T(\mathbf x,A/r)\frac{dS(A)}{|\mathbf x|}
  \le\prod_i |I'_i|+O_R(\eta).
\tag{14}
```

Here $`dS`$ denotes ordinary plane area. The tensor count and each fixed derivative bound can depend on $`\Delta,\eta,R`$ and are uniform even as some $`r_i`$ decrease. We use $`T`$ as an upper bound with all marks and (13) still nonnegative.

## 2. Divisibility in the numerator

Expand the modified marks by Möbius inversion as in [Integrals §2](../exterior-scores/integrals.md#2-numerator-divisors):

```math
p'_{v_i}(n_i)
  =\sum_{q_i\mid d_{v_i}}\theta_{i,q_i}(v_i)1_{\{q_i\mid n_i\}},
  \qquad|\theta_{i,q_i}|\lesssim1.
```

For fixed $`q_i`$ restrict to the corresponding labels and write

```math
y'_i=y_i/q_i,\qquad n'_i=n_i/q_i,\qquad
g'=(y'_1,y'_2,y'_3),\qquad
Q=\prod_i q_i,\qquad B_i=Q/q_i.
```

Thus $`g'\mid g`$ on the block. There are $`g'`$ classes $`n'\bmod\mathbb Z y'`$ for each integral vector $`m'\cdot y'=0`$ under $`m'=(y'/g')\times n'`$, by the [primitive cross product identity](../wiener-cubics/transfer.md#1-the-speed-scales-and-the-gcd). In this notation

```math
m_i=(g'/g) B_i m'_i,\quad
z_i=m'_i/U_i,\qquad U_i=H_i/(g' B_i).
\tag{15}
```

No cutoff on the gcd of $`m'`$ is present. Fix the three exact pair gcds of $`y'`$ as well as the original restrictions. They divide the corresponding pair gcds of $`y`$ and determine $`g'`$. Together with $`q_i\mid D_N`$ they have subpower many possibilities.

The primes in (13) exceed the subpower factors $`g,g',q_i,B_i`$. Therefore on the block (13) becomes

```math
\sum_{\substack{d\in\mathcal D,\ d\mid m'_1\\(d,m'_2 y'_2 y'_3)=1}}
\zeta_d,\qquad
\zeta_d=\Lambda^{-1}1_{\{(d,g_0)=1\}}.
```

We keep the test against $`g_0`$, which need not be subpower.

For a tensor with $`z_i`$ factors $`\psi_i`$, let $`c(y')`$ include all exact gcd restrictions, the three $`\theta`$ factors and the factors in $`x_i`$. This is an average of products of separate weights of subpower size. Indeed on the suitable multiples the equality $`(v_j,v_k)=D_i`$ can be written

```math
\sum_{a\mid v_j/D_i,\ a\mid v_k/D_i}\mu(a),
```

where $`\mu`$ is the Möbius function. Use independent symmetric random signs indexed by $`a`$ on both divisor sums, with $`\mu`$ on one side, and average. The divisor counts are subpower by polynomial height. Use independent sign families also for the extra gcd tests, as in [Exterior Scores, Divisors (5)](../exterior-scores/divisors.md#2-a-large-pair-gcd). Gcd conditions on the support of $`c`$ thus hold after averaging.

## 3. Angular inputs and main term

The expression for this tensor and divisor choice is

```math
\frac{g'}{N^2 H}\sum_{y'} c(y')
\sum_{\substack{m'\in\mathbb Z^3\\m'\cdot y'=0}}
\prod_i\psi_i(m'_i/U_i)
\sum_{\substack{d\in\mathcal D,\ d\mid m'_1\\(d,m'_2 y'_2 y'_3)=1}}\zeta_d.
\tag{16}
```

Apply [Marked Harmonics, Theorem 1](../marked-harmonics/README.md#1-the-formula) with $`H`$ unchanged, $`P_i=U_i`$, and list bands of upper bounds $`Y_i/q_i`$.

* By (7), (10) and (15), $`U_i\asymp_*H=N^{3/8+o(1)}`$ for every $`i`$. All $`Y_i/q_i\gtrsim N`$, all $`\le NH`$ and two are $`\asymp_*NH`$. Use the original $`N`$.
* If an ordinary role now meets a forbidden grid for exponent $`\kappa/2`$, multiply its step by $`g_0 q_i`$. A common forbidden progression on the specified roles lifts by multiplying both steps by $`g_0`$ and enlarging both lengths by $`\max q_i\lesssim1`$. Each contradicts the corresponding original exclusion at $`\kappa`$. In case G a role contained in $`b[L]`$ is still on a grid of length at most $`L`$ after dividing its multiples of $`g_0 q_i`$ by that number, with step $`b/(b,g_0 q_i)`$.
* Apply the formula separately on the fixed $`J`$ prime ranges. All accumulated exponent tuples in each range are allowed. The power error remains $`o(1)`$ after summing, since $`g'\lesssim1`$ in (16), there are only subpower many terms including blocks and prime dyadic bands, and the bounds above have common envelopes. Equivalently, failure of a uniform power on a sequence would give a violating subsequence with one limiting exponent tuple and configuration.

The result per $`y'`$ is, apart from these errors,

```math
\frac{c(y')}{N^3}\,L(v)\,(g')^2\frac{\prod_i U_i}{H^3}
\int_{\mathbb R}\prod_i
\widehat\psi_i\left(-\frac{U_i y'_i}{NH^2}s\right)ds,
  \qquad
L(v)=\frac1\Lambda\sum_{\substack{d\in\mathcal D\\(d,v_2v_3)=1}}
  \frac{\varphi(d)}{d^2}.
```

In particular $`L(v)`$ is independent of the numerator divisors, with $`0\le L(v)\le1`$. The gcd condition here is exact because $`v_i=g_0 q_i y'_i`$ and $`(d,q_i)=1`$.

The factor after $`L(v)`$ equals

```math
\frac{\prod_i r_i}{Q}\int_{\mathbb R}\prod_i
\widehat\psi_i(-r_i x_i s)\,ds
  =\frac1Q\int_{A\cdot\mathbf x=0}
\prod_i\psi_i(A_i/r_i)\frac{dS(A)}{|\mathbf x|}.
```

Indeed $`\prod_i B_i=Q^2`$ and $`U_i y'_i/(NH^2)=r_i x_i/(g'Q)`$. The last equality is Fourier inversion in the coordinate $`A\cdot\mathbf x`$, as in [Integrals §3](../exterior-scores/integrals.md#3-the-comparison).

Sum over the tensors and all divisibility data. On each original triple the main term is now

```math
\frac{L(v)}{N^3}\mathcal L_{\mathbf x}(T)
\prod_i\left(\sum_{q_i\mid d_{v_i}}\frac{\theta_{i,q_i}(v_i)}{q_i}\right)
  =
  \frac{L(v)}{N^3}\mathcal L_{\mathbf x}(T)
\prod_i\mathbb E_{n\bmod v_i}p'_{v_i}(n).
```

Only now use $`L(v)\le1`$ and (14), giving at most the product of the three modified single masses plus $`O_R(\eta/N^3)`$ per triple. The blocks are disjoint, and the errors on the entire family, including (8), (9), (12) and the smaller-$`H`$ comparison, total

```math
O_R(\eta+J^{-1/2})+o(1).
```

At fixed $`\Delta`$ take $`N\to\infty`$, then $`J\to\infty`$ and $`\eta\downarrow0`$. This proves [Proposition 3](blocks.md#1-the-estimate-for-exact-blocks).
