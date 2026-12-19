# A counting estimate below the physical height

[Main results and proof index](README.md)

The cubic input is [filter-local](filter-local.md). This note gives a consequence for integer equations, with no event or covering hypothesis. The distinction between the height of the labels and the size of the coefficients will be used to control [paths of growing coefficients](freeze-short.md).

## 1. Statement

Fix $`0<\kappa<.01`$, $`C_*>4`$ and a sufficiently small fixed $`0<\tau_0<.001`$. The last smallness is the one required in the shorter range of [filter-local §1](filter-local.md#1-statement). Let $`X\to\infty`$ with

```math
3+2.99\tau_0\le \lim\log_X N\le 2C_*.
```

For $`i=1,2,3`$ take at most $`N`$ distinct positive integers $`V_i\subset(Nh_i/2,Nh_i]`$ with $`h_i=X^{1+\tau_0+o(1)}`$. Suppose that no centered symmetric integer generalized arithmetic progression of rank at most two and volume $`\le N^{1+\kappa}`$ contains $`N^{1-\kappa}`$ elements of any one role. Repeated roles are allowed. Fix $`0<\tau<\kappa/10^4`$.

**Counting lemma.** For some $`c>0`$, the number of tuples $`(\mathbf v,\mathbf A)`$ with $`v_i\in V_i,\ A_i\in\mathbb Z`$ satisfying

```math
(v_1,v_2,v_3)=1,\qquad
0<|A_i|\le X,\quad
(A_1,A_2,A_3)< X^{1-\tau},\qquad
\sum_i A_i v_i=0 \tag{1}
```

is $`O(N^2 X^{1-c})`$. The gcd of signed arguments is positive. The estimate is uniform on the given compact limiting ranges by subsequence contradiction.

## 2. The circle integral

Impose primitivity of the labels by the independent even-parity bit weights of [Speed energy §3](../speed-energy/README.md#3-separation-and-the-main-term), at all primes through the largest label. The nonnegative weights are subpower in $`X`$ by the polynomial size of all labels. For each realization the product of supports contains only primitive triples.

Split each coefficient into signs and dyadic ranges, using nonnegative smooth majorants of one on each such range, supported on fixed multiples of the range away from zero. Thus the tests have the form $`\psi_i(Q_i |A_i|/X)`$ with $`1\le Q_i\lesssim X`$. On a fixed piece let $`B_{i,E},Z_{i,E},R_{i,E}`$ be the vectors from the shorter range of [filter-local §1](filter-local.md#1-statement), with multiplier scale $`X`$, no prime window, and $`u=2\tau`$ there. Use $`\mathcal I=NX^2\int_{\mathbb R/\mathbb Z}`$, and let

```math
\mathcal T(U_1,U_2,U_3)=\prod_i U_{i,1}
  -\sum_{D\ge X^{1-\tau}} b_D\prod_i U_{i,D},\qquad
b_D=\sum_{\substack{e\mid D\\e\ge X^{1-\tau}}}\mu_{\mathrm{ar}}(D/e).
```

Only $`D\le C X`$ need be considered, for a fixed support constant $`C`$. The contribution of this piece divided by $`N^2 X`$ is exactly $`\mathcal I(\mathcal T(B_1,B_2,B_3))`$ by Möbius inversion and Fourier orthogonality. This normalization is $`NX^2/(NX)^3`$.

Use the identity [filter-transfer (11)](filter-transfer.md#4-the-filtered-tensor-estimate). The term with no centers has a fixed power saving by [§5 of that argument](filter-transfer.md#5-three-residual-factors). Here all $`C_i`$ and $`B`$ in its divisor filter equal one, the cutoff is $`J=X^{1-\tau}`$, and no test for a prime divisor is used. The paired-peaks argument applies as $`X`$ is between fixed positive powers of $`N`$ and strictly below $`\sqrt N`$ in exponent. All its label tests are polynomially bounded in support.

The term with exactly one center has a power saving by [filter-transfer §6](filter-transfer.md#6-one-center), with $`X`$ in place of the multiplier scale $`H`$ there, the auxiliary smoothing parameter $`P=X^{1+\tau_0}`$ and $`\beta'=0`$. To avoid confusion with the present $`X`$, call the loss factor in Mixed §3 $`X_{\mathrm{loss}}=kr^2 U P^\epsilon/(Nh)`$. The only changed size comparison is

```math
q U\lesssim X^{2.05+\tau_0},
```

since on common arcs $`q\max(1,|v_0|)\le X^{2.05}`$ and $`U\asymp\max(1,h|v_0|/(QX))`$. This still permits smoothing on the individual residues, using $`N\ge X^{3+2.99\tau_0-o(1)}`$. The branch $`X_{\mathrm{loss}}>1`$ after summation costs at most

```math
\lesssim X^\eta P^\epsilon
  \frac{r^{4/3}U^{1/3}}{QN}
  \lesssim X^{\eta+(1+\tau_0)\epsilon+
  (4/3)(2.05+\tau_0)-3-2.99\tau_0}.
```

This saves a fixed power. Elsewhere the same inequalities of [filter-transfer §6](filter-transfer.md#6-one-center) hold with $`(1+\tau_0)\epsilon`$ in place of $`\epsilon`$, and these still have strict margins. All estimates use only the centered progression exclusion and the envelopes and operator bounds there.

## 3. Short duration at two centers

For every divisor $`D`$ under consideration, including $`D=1`$, fix a primitive label triple. A center in position $`i`$ requires $`q\mid Dv_i`$ and $`|v_0|\le X^\eta Q_i X/h_i`$. Write $`W_i=Dv_i`$. With at least two centers, say $`i,j`$, the duration in $`dv_0`$ is $`O(X^\eta\min(Q_i X/h_i,Q_j X/h_j))`$. For three centers the sum over numerators and admissible denominators costs at most the sum of Euler totients over the divisors of $`(W_1,W_2,W_3)=D`$, which is $`D`$.

With only the central pair specified, sum over $`q\mid(W_i,W_j)`$ and over all reduced numerators. In the remaining position $`k`$ this gives the Ramanujan sum at $`nW_k`$, where the multiplier is $`Dn`$. In absolute value it is $`\lesssim(q,nW_k)`$. Since $`(q,W_k)\mid D`$, averaging over the allowed $`1\le n\ll X/(Q_k D)`$ with normalization $`Q_k D/X`$ costs $`\lesssim D`$ by expanding the gcd in divisors. Empty sums contribute zero. There are subpower many $`q`$. Thus, as in [Central (7)](../prime-window/central.md#2-a-summand-at-fixed-labels-and-primes), each such term costs up to subpowers, before the label weights and $`N^{-3}`$ normalization, at most

```math
\frac{X^\eta \min(Q_i X/h_i,Q_j X/h_j)}{Q_1Q_2Q_3 D^2}
  \lesssim \frac{X^{\eta-\tau_0}}{D^2}.
```

Take the common strip exponent $`\eta<\tau_0/10`$. The weight sum over $`D`$ costs a subpower by the bound on $`b_D`$ and convergence of $`\sum D^{-2}`$. This gives a power saving directly even for $`D=1`$.

All estimates are uniform in the bit assignments, so averaging them and summing the dyadic choices gives the result. In this calculation the factor $`X/h_i`$ is small at every position and no continuum approximation is required.
