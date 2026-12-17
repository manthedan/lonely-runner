# A fixed least prime two modulo three

[Main results and proof index](../README.md)

This supplement to the [projection argument](../axis/hidden/) and the [argument at powers of seven](../seven/) treats a fixed least prime factor $`\ell\equiv2\bmod3`$. The additional density $`1/(3\ell)`$ pays for the changed prime sums. In particular the conclusion here is exclusion of the indicated Fourier coefficients.

## 1. Statements

Write $`G=\mathbf Z/n`$, $`A=-A\subseteq G`$, with normalized counting measure and normalized Fourier coefficients. An additive triple $`x,y,x+y`$ in $`A`$ is primitive if $`\gcd(x,y,n)=1`$. Suppose each prime factor of $`n`$ is $`7,13,19`$ or at least $`29`$, and let $`\ell`$ be the least prime factor two modulo three, assumed to exist. Let $`p\mid n`$ be a prime one modulo three. Consider characters $`\chi`$ such that

```math
p\mid\operatorname{ord}(\chi),\qquad
49\mid\operatorname{ord}(\chi)\ \text{if }p=7.
```

* **Finite case.** If $`A`$ has no primitive triples and $`\mu A\ge(1+1/\ell)/3`$, then $`|\widehat{1_A}(\chi)|<.14`$ for every such character.
* **Sequential case.** Fix $`p,\ell`$ and let $`n\to\infty`$. Suppose $`A`$ has $`o(n^2)`$ primitive triples and $`\mu A\ge(1+1/\ell)/3-o(1)`$. There is no sequence of such characters with $`\liminf|\widehat{1_A}(\chi)|\ge.14`$. There is no restriction on how the positive exponent $`a=\nu_p(\operatorname{ord}(\chi))`$ varies except $`a\ge2`$ when $`p=7`$.

We may assume $`7\mid n`$. Otherwise use the pullback along $`\mathbf Z/(7n)\to G`$, also pulling back the character. Any primitive triple projects to a primitive triple and each pair of inputs has at most $`49`$ lifts. The densities and Fourier coefficients are unchanged.

Assume the opposite in either case. In the sequential case use [primitive removal](../../coprime-finite-primes/primitive-removal.md) and intersect with negatives as in the projection argument. This deletes $`o(n)`$ points and makes the primitive-triple count exactly zero. Pass to subsequences as needed to take the limits of finitely many statistics, reading inequalities without the vanishing errors on those limits. Every strict numerical comparison below has slack.

For $`p\ge13`$ the changes in the projection argument are given below and in [the angular calculations](angles.md). For $`p=7`$ use [the seven calculation](seven.md) with the arithmetic bounds below. Both arguments finish with [the same vacancy comparison](vacancy.md).

## 2. Reciprocal sums

Use the [threshold notation](../axis/hidden/project.md). Thus $`G_0`$ is the quotient by the subgroup of order $`p^{\nu_p(n)-a}`$, and $`H`$ is the quotient of $`G_0`$ by the subgroup of order $`p`$. Call $`p`$ simple when $`a=1`$ and repeated otherwise. In every case here $`7\mid |H|`$. For $`x\in H`$ put

```math
\gamma_x=\sum_{q\mid\gcd(x,|H|)}\frac1q,\qquad
\gamma'_x=\gamma_x-\frac{1_{7\mid x}}7
```

with prime indices throughout. Conditionally on any residue modulo seven, the other prime tests include each available prime $`q`$ independently with probability $`1/q`$.

Use [the tail bounds of the marker argument](../axis/marker.md#3-arithmetic-tails), replacing its list of primes from thirteen upwards by

```math
q\ge13,\qquad q\equiv1\bmod3\quad\text{or}\quad q\ge h
```

where $`h\le\ell`$ is a lower bound, at least $`29`$. Here and below the condition $`q\ge13`$ applies to both alternatives. Use the same enumeration, rounding and exponential bounds through $`10^4`$, and the same remaining tail bound over all integers. Denote the upper bound for $`\Pr(\gamma'_x\ge t)`$ by $`F_h(t)`$, with the optional omission of $`p`$ at simple thirteen or nineteen. Write

```math
R_h(t)=\frac{6F_h(t)+F_h(t-1/7)}7,\qquad
B_h(u,v)=\frac{6F_h(u)+F_h(v)}7.
```

Thus $`R_h`$ bounds the tail of $`\gamma_x`$, and $`B_h`$ bounds the loss with cutoffs $`u,v`$ on $`\gamma'_x`$ according as $`7\nmid x`$ or $`7\mid x`$. Unless otherwise stated use $`h=29`$ and omit no primes.

The [checker](verify.py) verifies the following bounds, all strict.

```math
\begin{array}{c|rrrrrrrr}
  t&.04&.109&.16&.17&.19&.23&.26&.28\\ \hline
  R_{29}(t)<&.305&.156&.055&.041&.023&.0068&.0014&.0006
\end{array}
```

```math
\begin{array}{c|rrr}
  \text{omitted}&R_{29}(.23)&R_{29}(.27)&R_{29}(.295)\\ \hline
  13&.001&.000019&.000001\\
  19& &.000272&.000024
\end{array}
```

Also $`2\sum_{q\mid |H|}q^{-2}<.0753`$, using the sum to $`10^4`$ and a remainder of $`10^{-4}`$ before doubling. With $`\ell\ge101`$ this is below $`.0688`$.

Use the usual arithmetic admissibility cutoffs $`.145,.087`$, respectively. For $`h=29,101,401`$ the bounds $`B_h(.145,.087)`$ are below $`.00830,.00428,.00315`$, respectively. In particular the inadmissible fraction $`b`$ satisfies

```math
b<.00830,\qquad b<.0032+\frac7{6\ell}. \tag{1}
```

For further estimates the checker partitions at the lower endpoints $`29,47,101,149,401,809`$. In each range use its lower endpoint for $`h`$, and the reciprocal of its upper endpoint for a lower bound on $`1/\ell`$, with zero in the last range. The estimates for the smaller primes and the mass lost in the vacancy proof use these ranges.

## 3. Rank and marker estimates for primes from thirteen upwards

Put $`p=3k+1`$ and $`\sigma=p/(3\ell)`$. Write $`r=r(x,t)`$ for the row size in $`G_0`$ at a uniform label and an independent uniform threshold, as in [the projection argument](../axis/hidden/project.md). Then

```math
\mathbb E(r-k)\ge1/3+\sigma.
```

The [rank profile](../axis/profile.md) used there is unchanged. The tested primes beyond seven are at least thirteen and all untested digits are at primes at least seven. Hence $`\mathbb E(r-k)_+<1.12`$ at thirteen and $`<1.43`$ otherwise.

Use [the marker argument](../axis/marker.md) through §4, with complementary thresholds as in [the projected version](../axis/hidden/project.md#2-complementary-thresholds-and-the-excess-estimate). The hundredth moment bound there is now $`60000`$ in place of $`13000`$, by the same computation. This still gives a contribution below $`10^{-12}`$ to either conditional mean of $`(r-k-6)_+`$. Use the iteration with the revised prime list and with the original weaker lower bound $`1/3`$ for the mean excess. The checker verifies

```math
T_1=\mathbb E(r-k-1)_+<10^{-5}. \tag{2}
```

In this check take the weighted mean with weights $`6/7,1/7`$ of the two conditional bounds at the end. Only the unconditional estimate (2) is needed.

Put $`Y=\{r\ge k+1\}`$, $`D=\mathbb E(k-r)_+`$. The [orientation and difference ranks](../axis/hidden/project.md#3-orientation) give, with $`C`$ the probability of a corner, zero at repeated primes,

```math
\Pr(Y)\ge1/3+\sigma+D-T_1,\qquad
3\Pr(Y)-C\le15/13.
```

At simple primes the original zero column has mean density

```math
Z_0\le\frac{(p-1)15/13-2p/3}{p-3}
  =\frac{19}{39}+\frac4{13(p-3)}
```

by the same proof. Since $`C\le Z_0`$ we have

```math
D+\sigma<
\begin{cases}
  .0513 & p\text{ repeated},\\
  .224 & p=13\text{ simple},\\
  .221 & p=19\text{ simple},\\
  .21735 & p\ge31\text{ simple}.
\end{cases} \tag{3}
```

The column inequalities at thirteen also hold as before when $`Z_0\ge1/5`$.

## 4. A common step and the small-prime geometry

We adjust the constants of [the direction argument](../axis/orientation.md#2-most-large-rows-have-a-common-difference), always using a fixed support marker and the two other rows at complementary thresholds as in [the projected argument](../axis/hidden/project.md#4-geometry-and-the-common-direction). A row of size $`k+1`$ with $`\gamma_x<\Pr(Y)-2D`$ is a progression by the same sum and difference test. Consequently the probability $`P_0`$ of progression rows of this size satisfies

```math
P_0>
\begin{cases}
  .326+D &D\le.10,\\
  .278+D &.10<D\le.17,\\
  .177+D &D>.17.
\end{cases}
```

Indeed $`\Pr(Y)-2D\ge1/3-D-T_1`$. Use the tails at $`.23,.16,.109`$, respectively, and deduct at most $`T_1`$ for rows larger than $`k+1`$.

Since $`P_0>.305`$, take such a progression with $`\gamma_x\le.04`$. Use its step as one. Let $`P'`$ be the probability of progression rows of this size of another step up to sign. Two such different progressions sum to the whole vertical group, so a partner in the other direction forces an output of size at most one. Hence

```math
P'\le.04+D/(k-1),\qquad
\gamma_y\ge P_0-P'-D/(k-1)
```

for any label $`y`$ carrying a progression of another step in its support. Since $`k\ge4`$, the second bound first gives $`\gamma_y>.19`$, so $`P'<.023`$. Repeating gives $`\gamma_y>.26`$, then $`P'<.0014`$, and finally $`\gamma_y>.28`$, $`P'<.0006`$. The event $`J`$ of a progression row of size $`k+1`$ in the common direction thus satisfies

```math
\Pr(J)>.176+D,\qquad \Pr(J)>.25+D/2.
```

For $`D\le.10`$ we have $`\Pr(J)>.325+D`$.

At a repeated prime, every row with at least $`k`$ entries over $`\gamma_x<.23`$ has span at most $`k`$, using $`\Pr(J)-D>.325`$. At a simple $`p\ge31`$ the [usual gap argument](../axis/orientation.md#3-arcs-at-a-typical-label) gives span at most $`k+2`$ for rows of size between $`k-2`$ and $`k+1`$ over an admissible label. The maximum width $`k+2`$ requires $`\gamma_x>.17`$, of probability less than $`.041`$.

For a simple thirteen or nineteen apply the three stages of [the small-prime geometry](../axis/small/geometry.md#2-geometry).

1. Stage 1 is unchanged through the progression conclusion for $`\gamma_x<.295`$. This improves the mass of $`J`$ to at least $`1/3+D-2T_1-.000024-.0006>.332+D`$. As there, progression markers of a different direction and nonzero pairs at distance above $`k`$ now require $`\gamma_x>.332`$.
2. Emptying rows larger than $`k+1`$ and rows at $`\gamma_x\ge.295`$ costs less than $`10^{-5}+7(10^{-5}+.000024)<.00025`$ in the mean. Since $`1/3-.00025>.08+.92\cdot.27`$, stage 2 again forces $`\gamma_x>.27`$ for its markers.
3. With the cutoff $`.27`$ the total cost is below $`10^{-5}+7(10^{-5}+.000272)<.002`$. Since $`1/3-.002>.05+.95\cdot.295`$, stage 3 forces $`\gamma_x>.295`$.

Thus at either simple small prime the entire support over $`\gamma_x<.295`$ lies in an interval of span at most $`k`$. These estimates will be used in [the angular argument](angles.md).

## 5. Checking the supplement

Run `python3 -IB verify.py` from this directory, together with the checks for [the prime direction](../axis/), [the small primes](../axis/small/) and [the projection](../axis/hidden/). The additional checker uses Python 3.10 or later and only the standard library. It uses the two existing files of integer prices at thirteen. The new price comparisons are explained in [the angular argument](angles.md).
