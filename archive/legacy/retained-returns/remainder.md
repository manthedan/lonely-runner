# A sublist that keeps the original masks

[Main results and proof index](README.md)

Let $`V`$ [almost cover using the retained centers](README.md), and take $`X\to\infty`$, $`X=N^{o(1)}`$ with $`\log\log N=o(\log X)`$. Use

```math
m=\lfloor .51N\rfloor+1,\qquad
B_*=\text{the }m\text{-th smallest speed},\qquad
g_*=\text{the largest divisor holding on }m\text{ speeds}.
```

As in [the original normalization](../weighted-returns/normalization.md#1-the-reduced-list), these quantities exist eventually and $`B_*/g_*\le N^{C_0}`$ for a fixed $`C_0`$, since ordinary intervals almost cover.

## 1. Two gaps

Take $`G=g_*:D_0=g_*/\gcd(g_*,D_0)`$ with $`D_0=N^{o(1)}`$ eventually divisible by every fixed positive integer. Choose $`B\ge B_*`$ and $`R\to\infty`$ with $`RB/B_*=N^{o(1)}`$ so that only $`o(N)`$ speeds lie in $`(B,RB]`$. For instance use $`R=\log\log N`$ and a least populated one of the first $`\lfloor R\rfloor`$ successive strips starting at $`RB_*`$. By the [simultaneous count theorem](../uniform-turnover/README.md#1-simultaneous-restrictions) we can ensure that the multiples of $`G`$ up to $`B`$ almost cover, since they include those up to $`RB_*`$.

Write $`v/G=a_v/d_v`$ in lowest terms. Choose $`J,L`$ as in the [frequency estimate](frequency.md), with $`\log J=o(\log X)`$, such that

```math
\#\{v:J<d_v\le J^L\}=o(N).
```

Indeed for $`r=\log X/\log\log N`$ take $`L=\min(\log\log r,\log\log N)`$ for sufficiently large $`N`$. Choose a least populated of the strips starting at

```math
\log J=r^{1/3}L^i\log\log N,\qquad
0\le i,\quad L^i\le r^{1/3}.
```

There are a divergent number of such disjoint strips. Put

```math
U=\{v\in V:v\le B,\ d_v\le J\},\qquad
S=\operatorname{lcm}_{v\in U} d_v,\qquad c=G/S,\qquad W=U/c.
```

Then $`W`$ is integral and

```math
u=v/c=S a_v/d_v,\qquad a_v\le N^C,\qquad \log S\ll J,
```

as $`B/G\le N^{C_0+1}`$ and $`S`$ divides the lcm through $`J`$. Also $`v/B_*\le N^{o(1)}`$ and $`g_*:v\le D_0 J`$ on $`U`$. Since $`U`$ contains the almost-covering multiples above, $`|U|\ge m`$ eventually.

**Claim.** The list $`U`$ almost covers with its original retained intervals. In particular, no new centers have to be chosen on $`U`$.

Let $`F`$ denote the indicator of a miss of these intervals at uniform time $`t`$. We show that ordinary hits on the other speeds cover measure at most

```math
\Pr(F=1)\,\frac{2|V\setminus U|}{N}+o(1)
```

inside this event. The coefficient is at most $`.98`$, proving the claim by retained almost coverage in $`V`$.

The two discarded strips cost $`o(1)`$ by the union bound. On the speeds $`w>RB`$ use the [enlargement argument](../projection-cuts/turnover.md#2-a-speed-cutoff). Elect just within this group, which preserves the ordinary union, enlarge the elected intervals by $`K=\min(\sqrt R,\sqrt N)`$ and give them weight $`1/K`$. The resulting count has mean at most twice the number of these speeds divided by $`N`$ and variance $`o(1)`$ by the [symmetric estimate (4)](../projection-cuts/scales.md#1-symmetric-intervals-and-triangles). Indeed each reduced denominator has one radius at most $`K/(Nw)`$, at most half its reciprocal for large $`N`$. The $`2K/(NRB)`$ neighborhood of the original miss set has measure at most $`\Pr(F=1)+O(K/R)`$, by the $`O(NB)`$ boundary points. It contains the whole enlargement of every intersecting interval. Integration over that neighborhood and Cauchy–Schwarz thus give the desired contribution.

It remains to handle the speeds $`w\le B`$ with $`d_w>J^L`$.

## 2. Very large denominators

Consider first a $`w`$ with $`d_w>N^2 S`$. Write $`t=(x+y)/c`$ with $`x`$ uniform in $`[0,1)`$ and $`y`$ independently uniform modulo $`c`$. The ordinary hits from $`U`$ depend only on $`x`$. Their number has expectation at most two. At a fixed $`x`$ with at most $`K`$ of them, $`F`$ is a Boolean function of at most $`K`$ towers of residues per prime of $`y`$. A tower uses one residue at each prime power, consistent under reduction. Indeed for $`v=cu`$ and its ordinary hit with numerator $`n_0+uy`$, each required prime-power divisibility is already decided or asks for a residue of $`y`$ after removing the common power in $`u`$. These requests are compatible at each prime.

Write $`w/c=a/d`$ in lowest terms. Then $`d=d_w/\gcd(d_w,S)>N^2`$ and $`d\mid c`$. Conditional on $`x`$, an ordinary hit of $`w`$ asks that $`a y\bmod d`$ lie in a circular interval of $`H=2d/N+O(1)`$ consecutive residues. It has probability $`2/N+O(N^{-2})`$ uniformly.

Under this conditioning, the decision $`F`$ has probability within $`o_K(1)`$ of its unconditioned probability at this $`x`$. Here are the details. Both before and after conditioning one may first average the decision over the higher digits not given by $`y\bmod d`$, by sampling them uniformly. After fixing those independent digits each tower reduces to one on the powers dividing $`d`$, with any deeper question either impossible or equivalent to its last available match. With $`a y\bmod d`$ as variable, the towers are still compatible by the unit action. Under the interval law or the uniform law modulo $`d`$, discard all requests at powers above $`(\log d)^4`$ by declaring them false. The probability cost is

```math
O_K\left((\log d)\big((\log d)^{-4}+1/H\big)\right),
```

using at most $`\log_2 d`$ prime powers. For the remaining towers apply [the interval comparison allowing small primes](../weighted-returns/towers.md#2-passing-to-consecutive-integers). The largest modulus has log $`o(\log H)`$ since $`H\ge\sqrt d`$. This proves the comparison uniformly.

The excluded $`x`$ have measure at most $`2/K`$. Even there the conditional probability of a hit is $`O(1/N)`$. Therefore the integral of $`F`$ on this speed's ordinary hit set is at most

```math
\frac2N \Pr(F=1)+\frac{o_K(1)+O(1/K)}N.
```

Sum over these speeds and then let $`K`$ tend to infinity.

## 3. Replacing the high prime coordinates

Let $`E`$ consist of all remaining speeds, so $`w\le B`$, $`J^L<d_w\le N^2S`$ and $`\log d_w\ll J`$. Now use $`t=(x+j)/G`$, independently uniform in $`x\in[0,1)`$ and $`j\bmod G`$. Write $`Y`$ for the indicator of an ordinary hit from $`E`$. By [the frequency estimate (3)](frequency.md#3-consequence),

```math
\mathbb E F_0Y\le\frac{2|E|}{N}\Pr(F=1)+o(1)
```

where $`F_0`$ averages $`F`$ over all prime coordinates of $`j`$ above $`P=J^3`$. We show

```math
\mathbb E F Y\le\mathbb E F_0Y+o(1). \tag{4}
```

Replace the coordinates at $`p>P`$ dividing $`G`$ one at a time by independent copies in the argument of $`F`$. Always use $`Y`$ with the original coordinates. At a step write $`F_1,F_2`$ for the values before and after changing the $`p`$ coordinate, keeping all earlier replacements. Let $`Y'`$ denote $`Y`$ with just this coordinate changed to the same new value. Swapping the old and new values gives

```math
\mathbb E(F_1-F_2)Y=\tfrac12\mathbb E(F_1-F_2)(Y-Y')
  \le \Pr(F_1=Y=1,\ F_2=Y'=0).
```

On this event some $`w\in E`$ has an ordinary hit at the original time and $`p\mid d_w`$. Otherwise a hit from $`E`$ would survive the replacement. Some $`v\in U`$ changes to a retained hit. Since $`d_v\le J`$, all its ordinary hit tests are unchanged under every replacement made here. It has an ordinary hit at the original time with numerator $`n_v`$ divisible by $`p`$.
 Indeed only the $`p`$ valuation can change at this step. It must decrease by the mask hypothesis and its pre-change value agrees with the original one, up to the cap $`\nu_p(v)`$.

First suppose the two original hits have distinct centers. Since $`p\mid v`$, the center at $`v`$ belongs to the grid of $`v/p`$ with radius still $`1/(Nv)`$. The distinct-center contribution of this pair is at most $`4/(pN^2)`$. For arbitrary radii this bound by the product of the two means follows by summing the even decreasing overlap function at nonzero multiples of the reciprocal lcm, with multiplicity the gcd. Integrating from zero on each side bounds the sum. Summing over $`v,w,p`$ costs $`o(1)`$ since

```math
\sum_{p\mid d_w,\ p>P}\frac1p
  \le\frac{\log d_w}{P\log P}=o(1)
```

uniformly.

## 4. Coincident centers in the replacement

At equal centers count only the existence of such a $`v`$ for each fixed $`w,p`$. If $`w<v/J^2`$, the interval of $`w`$ contracted by $`J^{-2}`$ about the center contains the overlap. Summing over $`w`$ costs at most $`2/J^2`$ before counting prime choices, of which there are $`O(J)`$ per speed.

Otherwise let $`n_w`$ be the numerator at $`w`$. At a common center $`z`$ we have the same denominator of $`Gz`$ for both labels, namely

```math
\frac{a_v}{\gcd(n_v,a_v)}
  =\frac{a_w}{\gcd(n_w,a_w)}.
```

Consequently

```math
h_w=\gcd(n_w,a_w)
\ \ge\ \frac{w}{v}\frac{d_w}{d_v}
\ \ge\ \frac{d_w}{J^3}
\ \ge\ d_w^{1/2}
```

for large $`N`$. For each $`w`$ there are at most $`\log d_w/\log J`$ choices of $`p>P`$.

Use the [numerator moment estimate](../projection-cuts/window.md#2-a-moment-bound-on-the-original-numerators) with speed bound $`B`$. In a nonempty group $`T\le d_w<T^2`$ with $`T\ge J^L`$, its parameters satisfy

```math
k=\log(e^8\max(1,B/(NG)) T^4)=O(J),\qquad
\beta=\frac1{4\log k}\gg\frac1{\log J},
```

since $`\log T\ll J`$ and $`\log N\le J`$. The sum of the length of all intervals with $`h_w\ge d_w^{1/2}`$ in this group is thus

```math
\frac2N\sum_w\Pr_{n\bmod w}
(\gcd(n,a_w)\ge d_w^{1/2})
  \ll \exp(-c_1\log T/\log J)
```

with a fixed $`c_1>0`$. Taking $`T=J^{L2^i}`$ for $`i\ge0`$ and including the prime choices gives total cost

```math
\ll\sum_{i\ge0} L2^i e^{-c_1 L2^i}=o(1).
```

This proves (4), completing the proof of the claim in §1.
