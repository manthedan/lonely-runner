# Sampling with a prime divisor in the second multiplier

## 1. The paired estimate

Take the hypotheses of [Projected sampling §1](../one-grid/projected.md#1-proposition), with

```math
N=H^{\nu+o(1)},\qquad \nu>2.
```

Use both grid-angle sums $`G_X,G_Y`$ there, with their own smooth functions and multiplier weights $`c_X(m),c_Y(n)`$, and the scalar sum $`V(t)`$. Alternatively, take the translated hypotheses of [Grid offsets §1](../grid-offsets/translated.md#1-statement), retaining the exclusion of a large subset on a short grid in the first position. The first-position residue bound is then replaced by the absence of a short congruence between the two specified residues. We may take signs fixed in each multiplier sum, using conjugation for norm estimates.

Let $`\mathcal P`$ be any set of primes in $`[H^\gamma,H^{\gamma'}]`$ with $`0<\gamma<\gamma'`$ fixed. Require that each prime be coprime to $`b`$ and

```math
c_Y(\pi e)=c_Y(e)
  \qquad(\pi\in\mathcal P).
```

We use this when $`c_Y`$ depends on the gcd with a fixed polynomially bounded integer relatively prime to all these primes. Put superscript $`\pi`$ on a sum to restrict its multiplier to multiples of $`\pi`$, and superscript $`[\pi]`$ for multipliers **not** divisible by $`\pi`$. With $`\theta_j=(t+j)/b`$ write

```math
D(t)=\left|\sum_{\pi\in\mathcal P}\sum_{j\bmod b}
G_X^{[\pi]}(\theta_j) G_Y^\pi(\theta_j)
\right|.
```

Let $`\mathcal T`$ satisfy the size and scalar hypotheses of that projected estimate, namely $`N H|\mathcal T|\lesssim H^2`$, and on $`\mathcal T`$ either $`|V(t)|\gtrsim1`$ or

```math
t=a/q+u/(N H),\qquad q\max(1,|u|)\lesssim H,
```

using reduced fractions. For sufficiently small $`\gamma'>0`$ we claim

```math
N H\int_{\mathcal T} D(t)\,dt
  \ll H^{3-\eta} \tag{1}
```

for some fixed $`\eta>0`$. For the choice of $`\gamma'`$ we fix any constant $`C>1`$ and take $`\gamma=\gamma'/C`$. The saving may depend on these fixed choices. All such assertions allow $`\nu`$ in a fixed compact subinterval of $`(2,\infty)`$ and structural gaps bounded below. In the proof the prime exponents will first be fixed, and sent to zero only in §4.

## 2. Choosing the samples

For fixed $`\gamma,\gamma'`$ suppose the left side of (1) is $`\gtrsim H^3`$. Partition the circle into cells of length comparable to $`1/(N H)`$. We have

```math
\sum_{\mathrm{cells}}\sup D\lesssim H^3.
```

Indeed expand $`G_X^{[\pi]}=G_X-G_X^\pi`$. In the first part use the multiplier weights $`c_Y(n)\sum_{\pi\in\mathcal P,\,\pi\mid n}1`$ of subpower size. Apply Cauchy over lifts and cells and [the sampling bound (2)](factors.md#1-sampling-and-blocks) with $`D_0=P=1`$. In the second part use Cauchy also over primes, since (2) with its support factor gives a bound $`\lesssim H^3`$ for the sum of the corresponding squared estimates over $`\pi`$ in each position.

As in [the original selection](../one-grid/projected.md#2-sampling), dyadically select separated cells with retained portions in $`\mathcal T`$ on which $`D`$ is comparable, also taking comparable relative measures in each cell. These choices lose at most subpowers since the quantities needed are polynomially bounded and the lower bound permits omission of sufficiently small contributions. Thus the relative measures are $`\gtrsim1`$ by the displayed sum. With one representative $`t`$ in each portion this gives $`K`$ representatives with

```math
K\lesssim H^2,\qquad \|t-t'\|\gtrsim1/(NH)\quad(t\ne t'),
  \qquad D\asymp_* A_0^2=H^3/K \tag{2}
```

throughout the retained portions.

Consider the bands of reduced approximations to these representatives as in [Occupancy](occupancy.md#1-statement-and-reduction), with $`X=N H`$, $`q\asymp Q`$, $`P=Q U\lesssim K`$. We claim that on some further subsequence there must be an assignment of $`\gtrsim K`$ points in a band to $`\lesssim K^2/P^2`$ denominators. As usual a chosen approximation covers the retained portion too on enlarging the normalized offset by a bounded amount.

## 3. Splitting the primes

If there were no such assignment, delete $`o(K)`$ points by [the occupancy bound](occupancy.md) to get (1) there. On the remaining points, color the primes in $`\mathcal P`$ independently red or blue with equal probability. Use the $`X`$ sum with additional multiplier weight

```math
\prod_{\pi\in\mathcal P,\,\pi\mid m}
2\cdot 1_{\pi\ \mathrm{red}},
```

where the product is of the individual factors $`2\cdot 1_{\pi\ \mathrm{red}}`$. Use the $`Y`$ sum with additional weight

```math
\sum_{\pi\in\mathcal P,\,\pi\mid n}
2\cdot 1_{\pi\ \mathrm{blue}}.
```

The expectation of their product at each lift gives exactly the sum over $`\pi`$ inside $`D`$. Let $`\mathcal G_X,\mathcal G_Y`$ be the two resulting Euclidean norms over lifts at fixed colors. Then

```math
D(t)\le\mathbb E_{\mathrm{colors}}
\mathcal G_X(t)\mathcal G_Y(t).
```

We need the individual bounds at many of the original points, even though this expectation may use different colorings. We give the detail.

At a single multiplier the two additional weights are bounded by constants depending on the fixed prime exponents, since each multiplier has at most $`O(1/\gamma)`$ prime factors in the window. We have

```math
\sum_{t}\mathbb E_{\mathrm{colors}}
\big(\mathcal G_X(t)^2+\mathcal G_Y(t)^2\big)
  \lesssim K A_0^2
```

by [sampling](factors.md#1-sampling-and-blocks), summing over the retained representatives. Thus on all but a small fixed fraction of these points each expected square is $`\lesssim A_0^2`$.

The extra weights are polynomials of bounded degree in independent signs, with each exponent at most one. For each coordinate $`Z`$ of either vector we have

```math
\mathbb E |Z|^4\le 9^r(\mathbb E|Z|^2)^2
```

if the degree is at most $`r`$. Indeed write $`Z=U+\epsilon V`$ at one sign $`\epsilon`$, so that the conditional fourth moment is at most $`|U|^4+6|U|^2|V|^2+|V|^4`$. Induct on the number of signs, using Cauchy on the mixed term and degree at most $`r-1`$ for $`V`$. For $`r=0`$ it is immediate. The same bound holds for Euclidean norms by Cauchy on pairs of coordinates.

Consequently at each of these points $`\mathbb E(\mathcal G_X\mathcal G_Y)^2\lesssim A_0^4`$, while the first moment is $`\gtrsim A_0^2`$ by (2). By Cauchy the product is $`\gtrsim A_0^2`$ with probability $`\gtrsim1`$. Both norms are then individually $`\gtrsim A_0`$ on a set of probability $`\gtrsim1`$, by omitting subpower-large exceptions using their second moments. Averaging over points gives one fixed coloring with these conclusions on $`\gtrsim K`$ points. Now apply [the construction with an additional prime block](factors.md#4-the-contradiction), using the blue primes for its final prime block. Take $`\delta`$ there at least $`\gamma'`$ and small as required, possible for all sufficiently small $`\gamma'`$. This proves the assignment claim.

## 4. Excluding the assignments

If (1) were false for arbitrarily small fixed $`\gamma'`$ with $`\gamma=\gamma'/C`$, select a sequence of such pairs tending to zero. For each pair use §§2–3 at the fixed exponents. For failure of a fixed power bound one takes a subsequence with a subpower lower bound on the ratio to $`H^3`$, as the upper bound is already subpower. Select diagonally one sufficiently late member of each resulting sequence, retaining all subpower comparisons in (2), the portion sizes and the assignment just proved. We may take a limit of the exponents for $`N`$ in the prescribed compact interval. On this diagonal, all the primes in each window are subpower, as is their number. We no longer use the colored sums.

On the assigned portions choose one common $`\pi`$ with

```math
\left|\sum_{j\bmod b}
G_X^{[\pi]}(\theta_j)G_Y^\pi(\theta_j)\right|
\gtrsim A_0^2 \tag{3}
```

on normalized measure $`\gtrsim K`$, using $`N H\,dt`$.

Each factor still uses subpower sums of divisibility conditions since the additional tests are just $`1-1_{\pi\mid m}`$ and $`1_{\pi\mid n}`$. For both factors restrict to norm on lifts $`\lesssim A_0`$ by (2) of [the sampling calculation](factors.md#1-sampling-and-blocks), discarding exceptional large values with sufficient subpower slack to retain normalized measure $`\gtrsim K`$. Keep representatives with portions of normalized measure $`\gtrsim1`$ still satisfying (3) and these upper bounds. There are $`\gtrsim K`$ such representatives. For $`P\ge H^{1+\lambda_0}`$ with any fixed $`\lambda_0>0`$, the scalar lower bound $`|V(t)|\gtrsim1`$ holds on these portions, by rational separation from the other scalar alternative since $`P H\lesssim H^3\ll N H`$ with a fixed power gap.

For the ordinary list we can select lifts with $`|G_X^{[\pi]}|\lesssim|G_Y^\pi|`$ retaining a subpower fraction of the pairing. Indeed the absolute contribution from the lifts beyond a sufficiently large subpower ratio is negligible by the upper bound on the first squared norm. By Cauchy the first sum on these selected lifts has norm $`\gtrsim A_0`$. Thus we have precisely the assignment excluded by [the rational estimate](assignment.md#1-inputs-to-the-restriction-estimate).

For two translated lists take also the controls $`P_X,P_Y`$ in [the paired selection](../grid-offsets/translated.md#3-projected-sampling-with-the-paired-sum) bounded by a subpower times $`A_0`$, retaining the same measure lower bound. Indeed their squared suprema summed over cells are $`\lesssim H^3`$ as in that proof. Apply its single-multiplier bound, omitting the exceptional set there if $`K\ge H^{2-\eta_1/4}`$, where $`\eta_1`$ denotes its exponent from the sum of gcds. This exceptional set has normalized measure $`\ll H^{2-\eta_1/2}=o(K)`$ with a fixed power saving in that case. Thus on the needed portions each single first multiplier costs $`O(A_0^2 H^{-\gamma_1})`$ in the pairing for some fixed $`\gamma_1>0`$. The [translated assignment argument](../grid-offsets/translated.md#4-the-rational-estimates-after-pairing) now removes the large multiplier gcds and gives both required lower bounds on the same lift class. This too is impossible by [the rational estimate](assignment.md). This proves (1).

## 5. A smaller first list

In [the smaller-speed case](../grid-offsets/short.md#1-two-angular-scales), the original projected conclusion, without any prime test, holds for $`\nu>2`$. Indeed the selection in §2 there still gives $`K\lesssim H^2/D_0`$ separated points and (1) of [the factor calculation](factors.md#1-sampling-and-blocks) with $`X=N H/D_0`$, $`D_0`$ growing as a fixed power. One can use all lifts for the norm lower bound on individual samples.

 Recall that the rational alternative has fine offset $`\lesssim1`$ in that case. Its negligible contribution to each coarse cell follows since $`H^2/X`$ saves a fixed power, so the scalar lower bound applies on the retained portions. The [rational estimate](assignment.md) gives the assignment exclusion with the original lift restrictions. Apply [Occupancy](occupancy.md) and then [the first case in Factors §4](factors.md#4-the-contradiction) to contradict the selection. This proves the smaller-speed assertion.
