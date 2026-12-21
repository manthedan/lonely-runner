# The path inequalities

[Main results and proof index](README.md)

Continue with $`X=Y L,\ K=h L^2`$ from [the assignment lemma](projection.md), and assume the energy saving of [the residual estimate](fourier.md#1-the-estimate). We work on $`S`$ from §3 there. Take on this set the full band of the ordinary test, or the sum over nonzero multipliers in (17) for the hit test without any label restriction. Write it as $`T(t)`$, so $`|T|\gtrsim1`$ on $`S`$. The harmonic cutoffs are bounded and supported through $`N^{o(1)}L`$.

## 1. Sampling

Both

```math
\int |T|^2,\qquad X^{-2}\int |T'|^2
```

are $`\lesssim L/N`$ by expansion, Parseval and divisors on nonzero frequencies. Thus the sum of squared suprema over bins of length comparable to $`1/X`$ is $`\lesssim K`$ by the fundamental theorem of calculus and Cauchy. Only $`\lesssim K`$ such bins meet $`S`$, and $`S`$ has measure $`\gtrsim K/X`$. Hence we can take $`\asymp_* K`$ points of $`S`$, mutually separated by at least $`1/X`$, one in each of a selection of bins with $`\gtrsim1/X`$ measure of $`S`$ per bin.

No set of $`\gtrsim K`$ of these samples admits an assignment of type (18). Indeed such an assignment extends to the retained portions of $`S`$ in the corresponding bins, changing offsets by at most a constant. This would contradict the lemma. Thus we may thin the samples by a vanishing fraction to get [the occupancy bound (11)](../joint-large-values/paths.md#1-separated-samples-and-occupancy). The [count of common denominators](../assigned-angles/aggregate.md#3-a-count-of-common-denominators) underlying that step uses the assignment exclusion, polynomial ranges, $`K/X=L/N`$ saving a fixed power and

```math
K^3/X^2=h L^4/N^2
  \le N^{\nu-3+4\alpha+o(1)}
```

also saving a fixed power. In the notation of that proof one may use powers of $`N`$ for all fixed savings.

Choose a common dyadic range of $`|m|`$ contributing $`\gtrsim1`$ in absolute value on $`\gtrsim K`$ samples. Its upper end is $`\asymp_*L`$, since the same squared supremum estimate on a band through $`L'`$ gives at most $`N^{o(1)}K L'/L`$. Reflect signs if necessary. Splitting also by the size of $`|F(mt)|`$, we obtain $`\gtrsim K`$ samples $`t`$ each with $`\gtrsim\ell`$ distinct positive multipliers $`m\asymp_*L`$ giving $`|F(mt)|\gtrsim1/\ell`$, for a common $`\ell\ge1`$. Values below $`N^{-2}`$ contribute negligibly.

There are $`\lesssim h\ell^2`$ bins of width comparable to $`1/Y`$ containing any such $`mt`$. This follows from the same squared supremum bound for $`F`$ itself with degree at most $`Y`$ and squared integral at most $`1/N`$.

## 2. Repeated paths

Apply [the path count of Joint large values §2](../joint-large-values/paths.md#2-repeated-multiplier-choices) with first-type samples and $`P'=L`$. The required bin count (12) there is exactly $`K\ell^2/L^2=h\ell^2`$ up to subpowers. We give the change in the choice of length. This uses the argument through (13) there, before the original choice of length.

If $`\ell`$ grows by a fixed power, the path argument gives auxiliary quantities $`R,B,S_0`$ with

```math
1\le R\lesssim L/\ell,\qquad 1\le B\lesssim\sqrt\ell,
  \qquad S_0=L/(R B)\gtrsim\sqrt\ell.
```

These symbols are local to this step. For a fixed positive integer $`k`$ put $`D'=R S_0^k`$. As proved there it suffices that

```math
\frac{K}{(D')^2 B^k},\qquad
  \frac{K D'}{R^2 X B^k},\qquad
  \frac{(D')^2}{R X} \tag{21}
```

all save fixed powers. Indeed the repeated graph construction and recovery before the endpoint argument use only the sample sizes and spacing, bin bound, polynomial ranges and $`D'/X=o(1)`$, the latter implied by the third ratio since $`D'\gtrsim R`$. The first two ratios bound the endpoint contributions in ranks at most one and three. The third permits the projection to two coefficients in rank two. The occupancy bound of §1 then excludes rank two by the same divisor count.

Fix small $`\tau>0`$ with $`\nu+6\alpha+4\tau<3`$ and $`3\alpha+4\tau<1`$. Use the first $`k`$ with

```math
D'\ge\sqrt h\, L N^\tau.
```

Such a $`k`$ is bounded since $`S_0`$ has positive exponent, and we can take a subsequence to fix it. Then $`D'\lesssim\sqrt h\,L^2 N^\tau`$ since $`S_0\le L`$. The three ratios in (21) are respectively at most, up to subpowers,

```math
N^{-2\tau},\qquad
  \frac{\sqrt h\,L^3 N^\tau}{N},\qquad
  \frac{L^3 N^{2\tau}}{N}.
```

All save fixed powers by the choice of $`\tau`$. Thus $`\ell\lesssim1`$.

Every occupied bin can receive $`\lesssim L^2`$ samples, since each of $`\lesssim L`$ multipliers has $`\lesssim L`$ inverse branches taking that bin into intervals of length $`\lesssim 1/X`$. Consequently $`\gtrsim h`$ bins contain points with $`|F|\gtrsim1`$. As $`|F'|\ll Y`$, this gives

```math
\int |F|^4\gtrsim h/Y=1/N
```

by thinning the bins for separation. This contradicts $`E(V)\le N^{3-\xi}`$, proving (15).
