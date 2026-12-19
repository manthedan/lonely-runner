# A sharp inverse logarithm on arbitrary fibers

[Main results and proof index](README.md)

This gives a limitation of the method in [the rough-modulus proof](projections.md). There one may replace the miss of the multiples of $`Q`$ by **any** event $`F`$ measurable in $`Qt`$, and use $`P`$ equal to the probability of $`F`$ and no outsider hit. No other property of this miss is used. We show the resulting inverse-logarithm bound on $`\Pr(F)`$ is sharp even for prime defects, comparable speeds, and events defined by arcs about rational points. Our examples do not represent $`F`$ as the miss of an actual list of multiples of $`Q`$.

For the example, let $`m`$ run through large even integers. There are positive integers $`N,Q`$ and $`N/4`$ distinct positive integer speeds $`v`$ between $`V_*`$ and $`2V_*`$ for some real $`V_*>0`$ with the following properties.

* The integer $`Q`$ is squarefree and its least prime factor exceeds $`e^{\sqrt m}`$. Each $`Q/(Q,v)`$ is prime.
* There is a measurable $`E`$ on the circle, with

```math
|E|\asymp \frac1{\log m},
```

such that for uniform time $`t`$, writing $`F=\{Qt\bmod1\in E\}`$,

```math
m^{-C}\le\Pr(\text{no hit}\mid F)\le m^{-c}
```

for some absolute constants $`C>c>0`$. Hits mean $`\|vt\|\le1/N`$.

The [height refinement](heights.md) permits prescribed height control and low additive energy at once. In particular $`P=\Pr(F,\text{no hit})`$ satisfies $`\Pr(F)\asymp1/\log(1/P)`$, while any negative power of the least allowed prime is negligible even against $`P`$. We adapt [a projected-center construction](../center-frequency/projection-example.md). We let the scale vary and choose it by averaging so that the contributing prime reciprocals now sum to order $`\log m`$ at every selected point.

## 1. Prime bands

For $`0\le i<m`$ use all primes in

```math
[e^{10m+3i},2e^{10m+3i})
```

as band $`i`$, and let $`M`$ be the product of all these primes. Distinct bands have ratios greater than two between any two primes, in the increasing orientation. By the prime number theorem their reciprocal masses $`w_i`$ satisfy

```math
c_0/m\le w_i\le C_0/m,\qquad \max_i w_i/\min_i w_i\le 2
```

for absolute positive constants and all large $`m`$.

Put $`k=m/2`$. Let $`\mathcal C`$ consist of products choosing one prime from each of $`k`$ distinct bands. Write $`S=\sum_{c\in\mathcal C}1/c`$. Form the analogous family of products $`r`$ selecting $`k+1`$ distinct bands. Their total reciprocal mass is comparable to $`S/m`$, by adding a prime in an unused band and dividing by $`k+1`$.

Call such an $`r`$ balanced if every consecutive interval of at least $`\sqrt m`$ band indices contains at least a hundredth of its length in selected bands. The balanced products still have reciprocal mass $`\gg S/m`$. Indeed in the reciprocal law the mass of each $`(k+1)`$-subset of bands is proportional to the product of the corresponding $`w_i`$. For an interval of $`b\ge\sqrt m`$ indices let $`p_j`$ be the probability it has $`j`$ selected. Exchanging one selected index outside the interval with one unselected inside gives

```math
p_{j+1}(j+1)(m-b-k-1+j+1)
  \ge \tfrac12\,p_j(b-j)(k+1-j).
```

For $`j\le b/50`$ with $`p_j>0`$ the ratio $`p_{j+1}/p_j`$ is at least two for large $`m`$. Thus the probability of fewer than $`b/100`$ choices is exponentially small in $`b`$ and a union bound suffices.

## 2. A favorable scale

Vary $`D=e^u`$ with $`u`$ real. Use those $`c\in\mathcal C`$ for which

```math
2\sqrt m\le\log(D/c)\le4m.
```

Write $`\mathcal B_c`$ for the primes in $`[D/c,2D/c)`$, so that

```math
\#\mathcal B_c\asymp D/(c\log(D/c)),\qquad
\sum_{b\in\mathcal B_c}1/b\asymp1/\log(D/c)
```

uniformly. All these primes are coprime to $`M`$. Let $`n(u)`$ count the pairs $`c,b`$. Integrating each contribution gives

```math
\int_{\mathbb R} n(u)e^{-u}\,du\ll S\log m. \tag{1}
```

Let $`\mathcal R(u)`$ be the balanced products satisfying

```math
11m\le \log(r/D)\le 12m,
```

and let $`W(u)=\sum_{r\in\mathcal R(u)}1/r`$. We have

```math
\int_{\mathbb R} W(u)\,du\gg S. \tag{2}
```

For every such $`r`$, the union of the $`\mathcal B_c`$ over used divisors $`c`$ of $`r`$ has reciprocal mass $`\gg\log m`$. Indeed write $`c=r/s`$ for a selected prime $`s`$. Then

```math
\log(D/c)=\log s-\log(r/D).
```

For each dyadic $`H`$ between $`16\sqrt m`$ and $`m/4`$ there are $`\gg H`$ selected primes placing this difference in $`[H,2H)`$. The whole band lies inside the prescribed interval for at least $`H/4`$ consecutive indices, and we use balance. Each contributes $`\gg1/H`$, and the intervals for $`\mathcal B_{r/s}`$ are disjoint for different $`s`$ by the separation of the bands. This gives the claim.

Conversely summing this claim over $`r`$ with reciprocal weights bounds $`W(u)\log m`$ by a constant times $`n(u)/D`$, because for each $`c`$ the possible extensions $`r=cs`$ have $`\sum_s1/s\ll1`$ and each $`b\in\mathcal B_c`$ has $`1/(cb)\le1/D`$. By (1)–(2) we may and do fix $`u`$ with $`W=W(u)>0`$, $`n=n(u)>0`$ and

```math
n/D\asymp W\log m. \tag{3}
```

## 3. The event and the lift

Set $`N=4n`$. This tends to infinity even using just one nonempty $`\mathcal B_c`$. Let $`Q`$ be the product of all distinct primes in these used bands $`\mathcal B_c`$, and take

```math
v_{cb}=MQ/(cb).
```

These are distinct, have defects $`b`$ and all lie in $`(MQ/(2D),MQ/D]`$.

Use the union $`E`$ of arcs of radius $`\rho=D/(NM)`$ about residues $`x/M`$ with $`(x,M)\in\mathcal R(u)`$, taking $`x`$ modulo $`M`$. The sum of the arc lengths is

```math
2\rho\sum_{r\in\mathcal R(u)}\phi(M/r)
\asymp \rho M W \asymp1/\log m \tag{4}
```

by (3), since the reciprocal mass of all the primes of $`M`$ is bounded. The arcs use distinct primitive centers on the grids of denominators $`q=M/r`$, with $`\rho q<1/2`$. Their union has measure comparable to (4). Indeed for a pair of such grids $`q,q'`$ the total intersection at distinct centers is $`O(\rho^2qq')`$. Differences belong to the grid of denominator $`[q,q']`$, at most $`4\rho[q,q']`$ nonzero differences can contribute, and each has $`(q,q')`$ pairs on the unrestricted grids. The whole second moment of the arc count is at most (4) plus a constant times its square, giving the lower bound by Cauchy.

Condition on $`y=Qt\bmod1`$ with $`t=(y+j)/Q`$, $`j`$ uniform modulo $`Q`$. Every used center $`x/M`$ within distance $`\rho`$ of $`y`$, taking its real lift, supplies tests

```math
b\mid x+Mj\qquad(c\mid x,\ b\in\mathcal B_c)
```

which guarantee a hit. This uses $`cb\ge D`$. When $`y\in E`$, at least one such center has $`(x,M)\in\mathcal R(u)`$. At this center the relevant primes have reciprocal mass $`\gg\log m`$. Their tests are independent by the Chinese remainder theorem. Thus the conditional probability of no hit is at most $`m^{-c}`$ throughout $`E`$.

For the reverse bound let $`L(y)`$ count the centers $`x/M`$ within $`2\rho`$ of $`y`$ for which some used $`c`$ divides $`x`$. Then

```math
\mathbb E L\le 4\rho\sum_{c\ \mathrm{used}} M/c
  \ll m.
```

Indeed $`\log(D/c)\le4m`$ and the prime counts imply $`\sum_c1/c\ll mn/D`$. Every hit at $`y`$ has such a center since $`cb<2D`$. For each $`b\mid Q`$ prime define $`l_b(y)`$ to be the number of residues of $`j\bmod b`$ giving any hit from that prime at $`y`$. Then $`l_b(y)\le L(y)`$ since at fixed $`x`$ the required residue is unique. Put $`H(y)=\sum_{b\mid Q,\ b\ {\mathrm{prime}}}l_b(y)/b`$. Its mean is at most the mean number of hits, $`2n/N=1/2`$. On at least half of $`E`$ we have both $`L(y)\le m^2`$ and $`H(y)\le C'\log m`$ for a sufficiently large absolute $`C'`$, by Markov and (4). There $`l_b(y)/b\le1/2`$ for every $`b`$, and the Chinese remainder theorem gives probability of no hit

```math
\prod_b(1-l_b(y)/b)
  \ge e^{-2H(y)}\ge m^{-2C'}.
```

Absorbing the half in an absolute exponent proves the other assertion.
