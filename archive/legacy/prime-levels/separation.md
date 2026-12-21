# Separation with both kinds of primes

[Prime operators](orientations.md) · [Main statement](README.md)

## 1. Compressing the selected pairing

Work on one retained piece from [Incidence §3](incidence.md#3-the-lower-valuation-errors),
with modified right vector as in [Prime operators §4](orientations.md#4-a-weak-test-in-the-original-hilbert-space).
Write $`h_R(\tau'),h_L(\tau)`$ for the initial outside coefficients,
omitting the unit vectors (9) at $`B\cup G`$. Their $`L^2`$ norms are
the initial norms on this piece.

In the pairing insert $`P_{T,A}`$ on both sides, for accepted $`T`$ and
$`A\subseteq T`$, and then apply $`U_{q_A}`$ on both sides. This keeps
the pairing by commutation. Use the ideal images of
[Prime operators §2](orientations.md#2-projections-at-bad-primes).
The cost is

```math
O_a(R^{-1/2})\|h_R\|\|h_L\|. \tag{18}
```

In fact the right vector after good acceptance, before the bad
projections, still has the integral factors at all bad primes. This
follows first for polynomials in the good generators by unit invariance,
then on completion. Use the direct-sum error there on both sides and
(16). At each $`T`$ the bad ideal image after removing the phase (13)
is common to all $`A`$, with squared local norm $`\kappa_T`$.

For the good variables use (14) and write

```math
\begin{split}
g_L(\theta,\tau)&=P_\tau(\theta)^{1/2} h_L(\tau),\\
g_j(\theta,\tau')&=1_{\{\tau'\ {\mathrm{in\ piece}}\ j\}}
P_{\tau'}(\theta)^{1/2} h_R(\tau')/
\gamma(\tau').
\end{split} \tag{19}
```

The measure in $`\theta`$ here is product Haar. Thus
$`\|g_L\|=\|h_L\|`$ and $`\sum_j\|g_j\|^2\ll_a\|h_R\|^2`$.
The good generators are now multiplications by $`\theta_p`$. After
including the normalized common ideal image at $`T`$, compress $`C`$
to this spectral representation between the indicated real bands.
It gives a measurable field of contractions $`C_T(\theta)`$ acting
from the right band to the left, with the relevant multiplicities.

To verify this step one can take the cyclic spaces generated from
the two bands of vectors with the fixed bad ideal factor and all
remaining outside coefficients invariant under the simultaneous unit
rotations in use. A Laurent polynomial times the square root density
in (19) maps to the corresponding polynomial in the good generators
applied to the vector. This is isometric by (14), with the bad ideal
factor normalized. The image and the original band space reduce the
good generators. Laurent polynomials and simple coefficient tests are
dense with this strictly positive product density. The compression
therefore commutes with the good spectral multipliers and is
decomposable in $`\theta`$. This uses no decomposition of $`C`$ in
the real frequency.

Up to (18) and the bounded factor $`1/\beta`$, the pairing is

```math
\left\langle\sum_{j,T} D_j(\theta)\,
\kappa_T\!\!\prod_{p\in T}(1+e^{-i(\tau-\tau')\log p})
\ [C_T(\theta)]\, g_j,\ g_L\right\rangle. \tag{20}
```

Here and below $`T`$ ranges only over accepted subsets. The product
comes from summing (13) over $`A`$. A symbol
$`e^{iu\tau+iv\tau'}[C_T]`$ denotes output multiplication by
$`e^{iu\tau}`$ times $`C_T`$ applied after input multiplication by
$`e^{iv\tau'}`$. This notation requires no integral kernel.

## 2. Two bounds for the row

Use the angular sampling method of
[the joint row estimate](../prime-switch/rows.md#2-a-joint-row-estimate).
With $`r=(L^2\log x)^{-1}`$, for fixed angle $`\alpha`$ write
$`z_j=c_j+r e^{i\alpha}`$. Cauchy's integral formula in $`\tau'`$ on
each monomial replaces $`\tau'`$ in the product in (20) by $`z_j`$ and
replaces $`g_j`$ by

```math
\widetilde g_j(\theta,\tau')=
  \frac{g_j(\theta,\tau')}
{1-(\tau'-c_j)e^{-i\alpha}/r}
```

on the piece, averaging the resulting expression in $`\alpha`$. In
particular $`\|\widetilde g_j\|\le2\|g_j\|`$. Write
$`w_T=2^{|T|}\kappa_T`$, so $`\sum_T w_T\ll1`$. Put the factor
$`\sqrt{w_T}`$ on $`C_T\widetilde g_j`$. At each output $`(\theta,\tau)`$
the squared norm of the resulting scalar row is

```math
\sum_j D_j(\theta)\!
\sum_T w_T\prod_{p\in T}
  \frac{|1+e^{-i(\tau-z_j)\log p}|^2}{4}. \tag{21}
```

For a set $`V`$ of primes write $`C_V(t)=\sum_{p\in V}p^{-1}\cos(t\log p)`$.
Set $`b_*=\sqrt{H_b}`$ if the bad test is applied and zero otherwise.
The inner sum in (21) satisfies, uniformly,

```math
\sum_T w_T\prod_{p\in T}
  \frac{|1+e^{-i(\tau-z_j)\log p}|^2}{4}
  \ll
\exp\big(-(\log 2)(2H_b+a b_*)+2C_B(\tau-c_j)+O(L^{1/3})\big). \tag{22}
```

Indeed replace the restriction by the weight
$`2^{|T|-2H_b-a b_*}`$, paying at most an extra
$`2^{2L^{1/3}}`$ if the test was omitted. The unrestricted sum with
factor $`2^{|T|}`$ alone factors as

```math
\prod_{p\in B}\left((1-1/p)^2+
  p^{-1}|1+e^{-i(\tau-z_j)\log p}|^2\right)
  \ll\exp\big(2 C_B(\tau-c_j)\big).
```

Here $`r\log p\le L^{-2}`$ and $`\sum_{p\in B}1/p=O(L)`$.

For the good factors set $`g_*=\sqrt{H_g}`$ if the good test is applied
and zero otherwise. At **output** frequency $`\tau`$ we have

```math
\int D_j(\theta)P_\tau(\theta)\,d\theta
  \ll \exp\big(-H_g-a g_*+2 C_G(\tau-c_j)+O(L^{1/3})\big). \tag{23}
```

For the active test use the exponential moment of $`S_j`$ in (15).
In the logarithm of that moment the local linear term is
$`2p^{-1}\cos((\tau-c_j)\log p)`$, and the quadratic term is
$`1/p+O(p^{-2})`$ by (14). The error is $`O(p^{-3/2})`$ since the
summand is bounded by $`2/\sqrt p`$. Multiply over primes and use the
threshold. If the test is omitted the trivial estimate one gives
(23) since $`|C_G|\le H_g`$.

## 3. Joint integration

We use the endpoint version of
[the cosine integral bound](../prime-switch/rows.md#1-uniform-integrability-in-the-separated-variable).
For any fixed compact interval $`I`$ away from zero and any subset
$`V`$ of primes up to $`x`$,

```math
\int_I e^{2 C_V(t)}\,dt\ll_I 1+L. \tag{24}
```

Indeed the proof there gives
$`|\{t\in I:2C_V(t)>k+O_I(1)\}|\ll_I e^{-k}`$ with the same constant
in the threshold at every integer $`k\ge1`$. It uses the Euler product
upper bound up to $`\log p\le e^k`$ and an $`L^2`$ estimate for the rest.
Since $`2C_V\le2L+O(1)`$, summing over only $`O(1+L)`$ levels gives (24).

The expectation of (21) against $`P_\tau(\theta)\,d\theta`$ is at most

```math
O(1)\exp\big(-2(\log2)H_b-H_g
  -a((\log2)b_*+g_*)+O(L^{1/3})\big)
\sum_j\exp\big(2 C_{B\cup G}(\tau-c_j)\big). \tag{25}
```

This follows by (22) and (23), using disjointness of the prime sets.
The sum is $`O((1+L)/r)`$ uniformly on $`I_L`$. In fact the arguments
are separated by at least $`r/2`$ and stay in a fixed compact interval
away from zero. Integrating over disjoint intervals of radius $`r/5`$
changes the exponential by at most a bounded factor since
$`\sum_{p\le x}(\log p)/p\ll\log x`$. Apply (24).

By (11) of Incidence we have
$`(\log2)b_*+g_*\gg\sqrt L`$ for all large $`L`$. Since
$`\log(1/r)=L+2\log L`$, the logarithm of the resulting bound in (25)
is at most

```math
O_M(\sqrt L)-a((\log2)b_*+g_*)+O(L^{1/3}+\log L).
```

Choose $`a`$ sufficiently large at fixed $`M`$. This proves that (25)
tends to zero, uniformly on the retained pieces and in the angle.

For clarity, in (20) after Cauchy sampling take the inner product
of the column with entries $`\sqrt{w_T} C_T\widetilde g_j`$ against
the adjoint row applied to $`g_L`$. The column has norm
$`O_a(\|h_R\|)`$ by (19) and contractivity. The squared norm of the
second vector is precisely the integral in $`\tau`$ of the expected
row square (21) times $`\|h_L(\tau)\|^2`$. Thus (25) and (18) give
$`o(1)\|h_R\|\|h_L\|`$ for the modified pairing on this piece, including
the factor $`1/\beta`$.

The piece projections commute with $`C`$. Sum by Cauchy–Schwarz over
the pieces and apply [weak convergence (17)](orientations.md#4-a-weak-test-in-the-original-hilbert-space).
This gives zero in the limit on the retained part of the original
pairing. By (10) of Incidence the discarded part costs $`O(M^{-1/2})`$.
Send $`M`$ to infinity. This proves (8).
