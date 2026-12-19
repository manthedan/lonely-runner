# A power saving for the absolute cubic integral

[Main result](README.md#1-theorem)

## 1. Hypotheses

Fix $`0<\epsilon<1/10`$, $`C>3`$, $`0<\kappa,\gamma,\sigma<1`$, and
$`0<\eta<\min(\epsilon,\gamma)/4`$. Assume

```math
H^{5/2+\epsilon}\le N\le H^C,\qquad
1\le h\le H,\quad Y=Nh,\qquad H^\gamma\le M\le H.
```

Let $`V\subset[Y/2,Y]`$ consist of $`\rho N`$ positive integers, $`0\le\rho\le1`$,
with additive energy $`E(V)\le N^3 H^{-\kappa}`$.
Use complex coefficients $`|c_v|\le1`$ on $`V`$, extended by zero elsewhere.
Write $`e(t)=\exp(2\pi i t)`$ and

```math
\mathcal W(c)=\int_0^1\Big|\sum_v c_v e(vt)\Big|\,dt,
  \qquad \Lambda=\min\left(\frac N{M^2},
  \frac{\sqrt N}{h^{1/4}\sqrt M}\right).
```

Require either

```math
M^3\le N H^{-\sigma},
  \qquad\text{or}\qquad
\mathcal W(c)+\mathcal W(1_V)\le \Lambda H^{-\sigma}. \tag{1}
```

Let $`\psi`$ be smooth with fixed compact support away from zero and bounded
derivatives of every fixed order. Set

```math
F(t)=N^{-1}\sum_v c_v e(vt),\qquad
G(t)=\sum_m\psi(m/M)F(mt),\qquad X=Y M.
```

On the disjoint arcs

```math
t=a/q+u/X\bmod 1,\quad (a,q)=1,\quad
1\le q\le h M H^\eta,\qquad |u|\le H^\eta
```

let $`Z(t)`$ be the part of $`G`$ on labels divisible by $`q`$. Use $`Z=0`$ elsewhere and put $`R=G-Z`$.

**Theorem 2.** Uniformly in these data, there is a fixed $`\delta>0`$ such that

```math
\int_0^1 |R|^3\ll H^{-\delta}\rho\, M/N. \tag{2}
```

One can replace $`1_V`$ in (1) by a pointwise majorant $`w\ge 1_V`$ on positive integers, supported in $`[1,2Y]`$ with $`\sum_v (w_v+w_v^2)\le10N`$.

Use $`\lesssim`$ for an upper bound up to factors $`H^{o(1)}`$ along the sequence under consideration, $`\asymp_*`$ for the two-sided version. Pass to subsequences with limiting exponents to base $`H`$. It suffices to exclude an integral $`\gtrsim\rho M/N`$ for nonempty lists. Indeed failure of uniform power saving would give such a sequence. We may fix which alternative in (1) holds.

## 2. Large and small amplitudes

The [square and cubic bounds](../raw-center-tail/fourier.md#1-the-subtraction) give

```math
\int(|R|^2+|R|^3)\lesssim\rho M/N.
```

Their hypotheses hold with any common scale parameter in $`(4\eta,\min(\gamma,\epsilon))`$. Thus if (2) fails some band $`A\le |R|<2A`$ has measure

```math
\gtrsim \rho M/(N A^3),\qquad 1\lesssim A\ll M. \tag{3}
```

Indeed values below $`H^{-1}`$ are negligible and there are only logarithmically many dyadic bands above that cutoff.

In fact $`\rho\asymp_*1`$. Suppose otherwise, with $`\rho\le H^{-b}`$ for fixed $`b>0`$.
On the set in (3), Poisson summation gives $`\gg N A/M`$ hits at radius $`H^\beta/M`$ even after removing one most populated center. Here $`0<\beta<\min(b,\eta)/4`$ is fixed. Indeed each label contributes $`O(M/N)`$ and the labels outside this radius contribute negligibly by rapid decay. A center of half the surviving hits, within $`2H^\beta/X`$ of the time, would have reduced denominator $`\ll hM/A\le h M H^\eta`$ by counting multiples. Its labels would already have been removed. Restoring labels before deleting a largest center can only increase the resulting count. Now [the raw tail estimate](../raw-center-tail/tail.md#1-statement) applies since the threshold divided by the mean is $`\gg A/(\rho H^\beta)`$, growing by a power. It gives measure $`\lesssim H^{2\beta}\rho^2 M/(N A^3)`$, contradicting (3).

Also $`A\asymp_*1`$. To see this, the energy assumption excludes a centered rank-two progression of volume $`\le N H^{\kappa/6}`$ carrying $`\ge NH^{-\kappa/6}`$ labels. Its sumset has size at most four times its volume, so Cauchy–Schwarz gives the contradiction for large $`H`$. If $`A`$ has positive exponent replace it by $`\min(A,M)`$ and fix $`\epsilon'>0`$ smaller than $`\epsilon,\gamma,\sigma`$ and half that exponent. Use [Odd lifts Theorem 1](../odd-lifts/README.md#1-statement) at parameter $`\epsilon'`$ and tolerance $`\sigma/2`$. Its hypothesis holds at the scales

```math
M/H^\beta,\qquad \min(A,M)/H^\beta
```

with $`\beta>0`$ now chosen sufficiently small in terms of $`\epsilon',\eta`$ and its fixed saving. Indeed apply the same Poisson argument as above. Decreasing both scales costs only a factor $`H^{2\beta}`$ in the required measure.
The ratio of these scales is at most $`M`$, so its two conclusions contradict both alternatives of (1). This proves the assertion about $`A`$.

## 3. Rational assignments

Let $`K=h M^2`$ and take a measurable set $`S`$ of measure $`\gtrsim K/X=M/N`$ as in (3). Thus $`|R|\gtrsim1`$ on $`S`$.

Recall a [rational assignment](../joint-large-values/assignments.md#2-assignments). On a subset of measure $`\gtrsim K/X`$ choose measurably

```math
t=a/q+u/X\bmod1,\quad (a,q)=1,\quad
q\in\mathcal D\subset[Q,2Q],\quad |u|\asymp_* U,
```

with $`Q,U\ge1,\ QU\lesssim K`$ and $`\#\mathcal D\lesssim K/(QU)`$. At $`U\lesssim1`$ allow all $`|u|\lesssim1`$.

First consider assignments with $`U\lesssim1`$ for which $`q\le h M H^\eta`$. Then $`t`$ lies in the indicated arc, where $`R`$ omits precisely $`q\mid v`$. We can also omit terms with

```math
(q,v)> B q/M \tag{4}
```

in computing this large value of $`R`$, with $`B`$ subpower. In detail, for $`q\nmid v`$ we have $`\|a v/q\|\ge (q,v)/q`$. Choose $`B\ge 2\max |u|+2`$ over the assignment, growing sufficiently slowly on the power scale that it is still subpower, and sufficiently large for $`M B^{-j}`$ times the constant in the Poisson decay bound at order $`j`$ to be $`\le H^{-2}`$. This can be done by first fixing arbitrarily large $`j`$ and then increasing it diagonally. Thus the omitted labels not divisible by $`q`$ contribute negligibly together. The retained sum uses $`c_v`$ times the restriction $`(q,v)\le B q/M`$, which also removes every multiple of $`q`$.

This assignment is impossible. Indeed apply [Joint Assignments §§4–5](../joint-large-values/assignments.md#4-a-single-ordinary-test) with $`L_0=L=M`$ there to this single smooth band. It uses only $`M`$ growing by a fixed power, the ambient scales as here, absence of translated progressions of length $`\lesssim N`$ carrying $`\gtrsim N`$ labels, and fixed bounded label coefficients multiplied by this gcd restriction. To see the last point, the [ordinary test](../assigned-angles/assignment.md#2-character-decomposition) allows complex coefficients. The Möbius expansion of the restriction in Joint Assignments (8) is unchanged, with $`c_v`$ kept in the original Cauchy–Schwarz factor. The exceptional estimates there are upper bounds using absolute counts, and the grid-square test there also allows coefficients of magnitude at most one. That proof either obtains an excluded translated progression from one multiplier on each of many denominators, or from a divisor of size $`\gtrsim h`$ with $`\gtrsim N`$ labels divisible by it. The same exclusion works for unrestricted coefficients $`c_v`$ on the labels without any gcd cut when $`U`$ grows by a positive power, provided $`|G|\gtrsim1`$ on the assignment, as in the other case of that proof.

We may assume $`|G|\gtrsim1`$ on $`S`$. Indeed if $`|G|<|R|/2`$ on a subset of measure $`\gtrsim K/X`$, then $`|Z|\gtrsim1`$ there. On its own arc

```math
|Z|\ll_j M\mu_q(1+|u|)^{-j},\qquad
\mu_q=N^{-1}\#\{v\in V:q\mid v\},
  \qquad q\mu_q\le h, \quad\sum_q\mu_q\lesssim1, \tag{5}
```

by Poisson summation and the divisor bound. This forces $`|u|\lesssim1`$ and $`q\lesssim h M`$, with $`\lesssim M`$ possible denominators.
Fixing a dyadic denominator band gives an assignment just excluded, since $`K/(Q U)\gtrsim M`$.

Now every assignment on the remaining $`S`$ is impossible. The only additional case is $`U\lesssim1`$ and $`q>h M H^\eta`$. On these representations the labels with $`q\mid v`$ cost $`O(M\mu_q)=O(H^{-\eta})`$ in $`G`$. Thus (4) yields the same restricted large sum as before.

## 4. Multiplier paths and energy

Apply the first sampling argument of [Joint Paths §1](../joint-large-values/paths.md#1-separated-samples-and-occupancy) to $`S`$ with $`L=M`$. For detail, the sum of the squared suprema of $`G`$ over a partition of the circle into intervals of length comparable to $`1/X`$ is $`\lesssim K`$. Use

```math
\int(|G|^2+X^{-2}|G'|^2)\lesssim M/N
```

by Parseval and bounded frequency multiplicities up to divisors, and on each interval apply the fundamental theorem of calculus and Cauchy–Schwarz. Hence we have $`\asymp_* K`$ samples in $`S`$ mutually separated by $`\gg1/X`$ with $`\gtrsim1/X`$ measure of $`S`$ in each corresponding interval. An assignment on $`\gtrsim K`$ samples extends to their portions of $`S`$, changing the offsets by $`O(1)`$, which is impossible by §3. Thus we may thin by a vanishing fraction to have the [occupancy estimate (11)](../joint-large-values/paths.md#1-separated-samples-and-occupancy) with fixed savings. This uses

```math
K^3/X^2=h M^4/N^2\le H^{-2\epsilon}.
```

Keep one sign of $`m`$ and one dyadic range of $`|F(mt)|`$ contributing $`\gtrsim1`$ to the sum of absolute values on $`\gtrsim K`$ samples. Values below $`H^{-2}`$ cost negligibly.

After reflecting the argument of $`F`$ if necessary each of these samples gives $`\gtrsim\ell`$ distinct positive $`m\asymp M`$ with $`|F(mt)|\gtrsim1/\ell`$, for some $`1\le\ell\lesssim M`$. With $`W=\max(1,\mathcal W(c))`$ there are at most

```math
\lesssim h\ell\min(\ell,W)
```

bins of length comparable to $`1/Y`$ from an equal partition containing any such $`mt`$. This follows from the squared and first-power sums of suprema in [Odd lifts §2](../odd-lifts/README.md#2-reduction-to-a-graph). These use only $`\sum |c_v|^2\le N`$ and the degree bound for $`F`$, so hold also for complex coefficients and after reflection.

Consequently $`\ell\lesssim1`$. For the first alternative in (1) apply [Joint Paths Lemma 4](../joint-large-values/paths.md#2-repeated-multiplier-choices), which at the first type uses the occupancy just verified and $`M^3/N`$ saving a fixed power. For the second alternative, if $`\ell`$ had positive exponent then [Odd paths Lemma 2](../odd-lifts/paths.md#1-data) with $`E=\max(1,\ell/W)`$ would give $`\min(\ell,W)\gtrsim\Lambda`$. Here we use just the graph lemma with $`L=M`$. Its data are the spacing, scales, occupancy, labels and bin count, all verified above. This contradicts (1) since $`\Lambda\ge H^{1/2+\epsilon/2}`$.

Each occupied bin receives at most $`O(M^2)`$ samples because each $`m\asymp M`$ has $`m`$ inverse branches taking this bin to intervals of length $`O(1/X)`$. Thus $`\gtrsim h`$ bins contain values $`|F|\gtrsim1`$. Thin them by a constant for separation and use $`|F'|\ll Y`$ to get

```math
\int |F|^4\gtrsim h/Y=1/N.
```

This integral is at most $`E(V)/N^4`$ by expanding and using $`|c_v|\le1`$, the final contradiction.

## 5. Shorter physical scales

We also use (2) when $`0<h<1`$ and $`N h\ge1`$, with the same definitions. In this case no assumption (1) is needed. Indeed

```math
\rho^4 N^4\le 2 Nh E(V)
```

by Cauchy–Schwarz on the sumset, so $`\rho\ll H^{-\kappa/4}`$.
For clarity the square bound used in §2 remains valid. The nonzero frequencies in $`G`$ have subpower multiplicity as before. If any central arcs occur, then $`h M H^\eta\ge1`$, the arcs are disjoint by $`h M H^{3\eta}\ll N`$, and (5) gives

```math
\int |Z|^2\ll \frac{M^2}X\sum_q q\mu_q^2
  \lesssim \rho M/N.
```

The level selection and small-mass contradiction of §2 now apply verbatim, since the raw tail bound has no height hypothesis and the reduced denominator of any center carrying half the required hits is still $`\ll h M/A`$. If $`h M H^\eta<1`$ such a center is impossible. This proves the extension.
