# Counts under a simultaneous congruence

[Results](README.md) · [Last change](compression.md)

## 1. Cost of the test

Take the [joint measure](../mixed-neighbors/measure.md#1-a-restricted-measure), adding the countably many admissible observations in §3 below to the base in [Mixed Frames](../mixed-frames/README.md#1-setting) before selecting the partition. In particular one may use them for all possible retained subtuples. This selects the pieces used throughout the statements and proofs. The first intensity given the intrinsic observations includes conditioning on $`E_l`$. For finite factors in a changed chart the splittings are on the original finite translation component. The real directions are among the intrinsic observations [by Real Flags, Proposition 3](../real-flags/observations.md#2-a-class-of-observations).

Given the base $`\Theta`$ and width $`h`$, each event $`E_l`$ satisfies

```math
\Pr(E_l\mid h,\Theta)\le B/l^n.
```

Indeed use the mean count of short primitive vectors up to sign, then the proportion $`(l^{r_i-1}-1)/(l^{r_i}-1)\le 1/l`$ for each hyperplane. The ordinary lattices are conditionally independent Haar, the hyperplanes conditionally independent uniform given them when defined. For the lower bound the uniqueness requirement costs at most $`O_{r_i}(\delta^{2r_i})`$ in the primitive count before imposing the hyperplane by [the primitive mean proof](../sharp-lines/primitive.md#1-the-haar-normalization) with radius $`2\delta`$. On the domain where every direction needed is defined this gives

```math
\Pr(E_l\mid h,\Theta)=\frac{B}{l^n}
(1+o_{\delta\downarrow0}(1)+O_I(1/l)).
```

The domain omission costs $`o_N(1)`$ in the harmonic average on each compact width range by [Real Flags, Theorem 1](../real-flags/README.md#1-real-frames) and domination. Thus (1) has mass tending to $`\log 2`$ in the stated order.

Here is a related upper estimate. For a prime $`k`$ and $`0<t\le1`$ let $`F_{k,t}`$ require, at every retained index, a nonzero vector of length below $`t^{1/r_i}\delta`$ belonging to the preimage of the **defined** hyperplane at $`k`$. Allow all multiples. Then

```math
\Pr(F_{k,t}\mid h,\Theta)
  \le B(t/k)^n(1+1/k)^n. \tag{18}
```

In each factor a primitive generator either belongs to the preimage or has length below $`t^{1/r_i}\delta/k`$, since otherwise a multiple cannot supply the test. Its contribution by the first case is at most $`w_i t/k`$ using $`w_i=c_{r_i}\delta^{r_i}`$, and by the second at most $`w_i t/k^{r_i}`$.

## 2. Interval counts

On the three cells in Theorem 1 the full process covers almost surely at almost every time with the indicated lengths, by the ordinary coverage and the two projections. Given the intrinsic observations the means of all three $`Z`$ counts are $`z`$ by the first intensity. The corresponding means for the omitted part of $`Y`$ are at most $`\tau`$.

Consider an intrinsic test $`C`$ implying that every retained lattice has a nonzero vector shorter than $`\delta`$, with

```math
\Pr(C\mid h,\Theta)\le b_C
```

for a positive constant $`b_C`$. We use either $`Q=[H,2H]`$ or $`Q=[H/4,H]`$ and write $`|Q|_{\log}=\int_Q dh/h`$. For a fixed bounded interval $`W`$ and any of the three counts,

```math
\begin{aligned}
  b_C^{-1}\left\langle 1_{\{h\in Q\}}1_C\int_W 1_{\{N'=0\}}\,ds\right\rangle
  &\le |W|\big(|Q|_{\log}\tau+\eta(H,\delta)\big),\\
  b_C^{-1}\left\langle 1_{\{h\in Q\}}1_C\int_W (N'-1)_+\,ds\right\rangle
  &\le |W|\big(|Q|_{\log}(d+\tau)+\eta(H,\delta)\big),
\end{aligned} \tag{19}
```

where $`\limsup_{H\to\infty}\limsup_{\delta\downarrow0}\eta(H,\delta)=0`$ uniformly in these tests.

Indeed an uncovered point in the first inequality must be covered by $`Y`$. Besides the omitted part already estimated, centers outside $`[-H/8,H/8]`$ meeting $`W`$ with lengths at most double the given lengths cost $`o_H(1)`$ in conditional probability by the unchanged first intensity and finite mean length. Inside this box the probability of any selected center given the intrinsic observations has the component forecast bound from [Mixed Neighbors, Measure §1](../mixed-neighbors/measure.md#1-a-restricted-measure).

Apply the [disappearance estimate there](../mixed-neighbors/measure.md#3-disappearance-in-a-box) in its proof form. At fixed $`H`$ the cutoffs on $`h,\Theta`$ cost an arbitrarily small multiple of $`b_C`$ by the assumed conditional bound, since the forecast is at most the box length times the total rate. On the retained cuts the forecast tail is arbitrarily small and the selected cosets have shortest lengths $`O_{\mathrm{cuts}}(\delta)`$ in the relevant coordinates when $`C`$ occurs. Thus the same translated-candidate estimate bounds the remaining forecast arbitrarily closely to zero as $`\delta\downarrow0`$. This use needs only the upper bound with $`b_C`$, also when $`C`$ is exceedingly rare.

For the second inequality subtract the first integral from the excess integral, using the conditional first moment and $`z-1\le d`$. Use $`C=E_l`$, $`b_C=B/l^n`$ in the sum of (19) and average over $`l`$ to obtain (2). This completes Theorem 1.

## 3. Local tests at a residue

We record how to handle additional conditions on a change at a **specified** residue, for use in (18)–(19) and the [last change](compression.md). Fix large distinct primes $`l,k`$ outside $`S`$. Fix a residue $`j\bmod l`$ with a lift supported at $`l`$. Take the three samples

```math
X,\qquad X_1=D_{1/l}(X-(0,j)),\qquad X_2=D_k X_1.
```

For every real factor require that each step have the ordinary local rule, in the first step from $`X`$ and in the second written downwards from $`X_2`$ to $`X_1`$ at residue zero.

In detail, $`lK_v(X_1)`$ must equal $`K_v(X)`$ at each finite place $`v\ne l`$, and at $`l`$ it must be the preimage of the defined hyperplane in $`K_l(X)`$. Likewise use $`k K_v(X_1)`$ and $`K_v(X_2)`$ at all places, with the hyperplane at $`k`$. The real metrics scale automatically. Write $`D_j`$ for failure of any of these conditions and put

```math
\sigma_{lk}=l^{-1}\sum_{j\bmod l}1_{D_j}.
```

We use two observation properties.

* The fraction $`\sigma_{lk}`$ may be put in the base $`\Theta`$. For any finite collection of the conditions, dilations by primes $`r`$ outside $`\{l,k\}`$ and the finitely many user lists preserve the number of failures among the $`l`$ residues. In fact the individual tests transform by the permutation $`j\mapsto rj\bmod l`$, since $`X_1,X_2`$ are then multiplied by $`r`$ up to translations in $`K`$. In the first transformed sample the change due to the lift is integral, and it remains integral on multiplication by $`k`$. The module and hyperplane comparisons are preserved by [the local rule](../real-flags/local.md#1-definitions-in-one-coset). Thus add all finite truncation fractions and their histories as admissible coordinates. Their limit gives the assertion.

* Each $`D_j`$ can be included in the intrinsic conditioning giving the first intensity. Again first truncate to finitely many conditions. Their truth at each $`j`$ is unchanged by translations in $`K`$ supported away from $`l`$, as the resulting changes on $`X_1,X_2`$ are integral. For any sufficiently large prime $`r`$ outside the finite lists in the previous paragraph, they are unchanged by translation in $`r^{-1}\mathbb Z_r`$ supported at $`r`$. To see this, apply $`D_r`$ to the translated and untranslated samples, permuting the tests by the same permutation of $`j`$, then use the integral translation property at $`r`$. Thus these observations can be used in [the projection proof of Real Flags](../real-flags/observations.md#3-the-projection-argument). Explicitly, specify the finitely many exceptional lists first, approximate by averages over $`M K`$ with $`M`$ sufficiently divisible at the exceptional primes, and take the subsequent averaging prime outside them. These approximations are unchanged by translations in $`(M/r)K`$, as needed in that proof. Exhaust the finite tests, using the countable observation field.

Use the harmonic law on $`l\in\mathcal P_N`$ and then a uniform prime $`k`$ in $`[l/4,l/2]`$. The mean of $`\sigma_{lk}`$ over samples and widths in $`[H,2H]`$ tends to zero for fixed $`H`$. Indeed by domination work in the original stationary law. With any fixed $`j`$ the downward rule in the first step holds with probability tending to one on average by [Real Flags, Theorem 1](../real-flags/README.md#1-real-frames) and translation invariance. In the second step $`X_2`$ has the original law for each choice of parameters.

The marginal prime weights on $`k`$ are $`O(1/(A_N k))`$ by the prime number theorem. This is bounded by a constant times the harmonic law to the upper cutoff by Mertens' theorem, so the same result applies.
