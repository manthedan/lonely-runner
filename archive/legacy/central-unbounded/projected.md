# Disjoint sets of primes on the lifts

[Main results and proof index](README.md)

Here is a product estimate at arbitrary heights. We allow all three lists to have many different denominators relative to an integer $`Q`$. At a fixed projected time a hit with a given denominator is certified by one congruence. Coprime denominators give disjoint certificates. The occupied centers themselves can involve every prime of $`Q`$.

## 1. Three projected counts

Use the [score convention](README.md#1-the-interval-estimate) on three lists with radii $`r_v/N`$, $`0\le r_v\le K`$ in phase. Use the distinct-center condition, the election in each role and the fixed pointwise completion cap $`K_1`$. No other score or list restriction is needed in this chapter. For any integer $`Q\ge1`$ put

```math
a_v/b_v=v/Q\quad\text{in lowest terms},\qquad
t=(s+j)/Q,\quad 0\le s<1,\quad j\in\mathbb Z/Q\mathbb Z.
```

Use independent uniform $`s,j`$ with $`j`$ represented by an integer. For the moment restrict to scores with $`b_x,b_y,b_z`$ pairwise coprime.

In each role take the raw tested intervals, merging at each center by keeping a widest tested interval there. We can use a new election because every contributing center remains occupied at the corresponding time. Let the three counts of occupied centers be $`X_1,X_2,X_3`$, and write $`Y_i(s)=\mathbb E_j X_i(t)`$ and $`m_i=\sum_{v\text{ in role }i}2r_v/N`$. We have

```math
\mathbb E Y_i\le m_i,\qquad
\mathbb E Y_i^2\le\mathbb E X_i^2\le m_i+m_i^2
```

by conditional Jensen and the [distinct-center overlap estimate](../polynomial-height/denominators.md).

**Lemma.** If $`\|Y_1-\mathbb E Y_1\|_2=o(1)`$, then the total expected score is at most $`m_1m_2m_3+o(1)`$. The same conclusion holds after permuting the roles.

**Proof.** At a fixed $`s`$ and real $`z`$ let $`A_i(z)`$ be the event in $`j`$ that the center $`(z+j)/Q`$ is occupied in role $`i`$, using real representatives within the tested radii of $`t`$. This means that for some $`v`$ in that role

```math
a_v z\in\mathbb Z,\qquad a_v z+a_v j\equiv0\pmod{b_v},
  \qquad |s-z|\le \frac{r_v b_v}{Na_v}. \tag{1}
```

Indeed the numerator of the hit must be $`(a_v z+a_v j)/b_v`$. Thus $`A_i(z)`$ is a union of cylinders, each determined only by the prime-power coordinates of $`j`$ at primes dividing $`b_v`$. Put $`p_i(z)=\Pr_j(A_i(z))`$, so $`Y_i(s)=\sum_z p_i(z)`$. The sum is finite for fixed $`s`$. Different original centers modulo one give different real $`z`$. We keep the real projected centers, without identifying them modulo one.

Let $`S(t)`$ denote the sum of scores. At fixed $`s,j,z_1,z_2,z_3`$ there is at most one scoring triple of labels with these centers, since in each role an eligible hit must have won its original election. A contributing triple witnesses disjoint occurrence of the three events $`A_i(z_i)`$ by (1), since its certificates use disjoint sets of primes. On the finite product of the prime-power coordinates of $`j`$ use [Reimer's inequality for arbitrary events](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/proof-of-the-van-den-bergkesten-conjecture/8732DD27B55177AA737CC41A423186F2).

The probability of disjoint occurrence is at most the product. Apply the two-event inequality twice, since the first two witnesses together certify their disjoint occurrence. We obtain

```math
\mathbb E_j S(t)\le Y_1(s)P(s),\qquad
P(s)=\sum_{z_2\ne z_3}p_2(z_2)p_3(z_3).
```

The two-event inequality and the completion cap similarly give

```math
\mathbb E_j S(t)\le K_1 Y_1(s)Y_2(s).
```

For this bound use the two actual scoring winners at fixed centers $`z_1,z_2`$ before summing over completions.

We claim $`\mathbb E P\le m_2m_3`$. In each probability use the sum over individual labels in (1), each of weight $`1/b_v`$. For a pair $`v,w`$ integrate their two projected trains of intervals on real grids of denominators $`a_v,a_w`$. Unfold under simultaneous translation of the centers by integers. With $`L=\operatorname{lcm}(a_v,a_w)`$, every displacement $`k/L`$ for $`k\ne0`$ occurs with multiplicity $`\gcd(a_v,a_w)`$. The overlap as a function of displacement is even and nonincreasing on the positive half-line, so the sum over nonzero $`k`$ is at most $`L`$ times its real integral. The integral is the product of the two lengths in (1). Since $`L\gcd(a_v,a_w)=a_va_w`$, this gives $`4r_vr_w/N^2`$ after both weights. This computation permits intervals longer than the period.

On $`Y_2+Y_3\le A`$ for fixed $`A`$, use the first bound and replace $`Y_1`$ by its mean against the bounded truncated $`P`$. On the rest use the second bound and the same replacement against $`Y_2`$ times the exceptional indicator, bounded in $`L^2`$ with integral $`O(1/A)`$ by the moment bounds above. Sending $`A`$ to infinity proves the lemma.

## 2. Two sufficient conditions for concentration

All conditions in this section concern just the first role. Either of the following is sufficient for the lemma.

* For uniform $`j\bmod Q`$, the probability that some $`b_v\mid j`$ tends to zero.
* For some fixed $`\epsilon>0`$ and $`C>0`$,

```math
b_v>N^\epsilon,\qquad \log a_v\le (\log N)^C
  \quad\text{on the entire first list}. \tag{2}
```

In the first case apply [the support estimate](../center-frequency/support.md) to the widest tested intervals, with a fixed tie rule. This election depends on the numerator only through its gcd with the label. If the list has more than $`N`$ labels, take boundedly many pieces preserving the same masks, or change the budget by a constant factor.

For the second case, write $`H=\exp((\log\log N)^2)`$. Discard occupied intervals whose elected numerator $`n`$ at $`v`$ has $`(n,a_v)>H`$. The discarded count tends to zero in $`L^2`$ before projection. Indeed

```math
\sup_v\sum_{d\mid a_v,\ d>H}\frac1d=o(1).
```

Use the Rankin parameter $`1/\log\log N`$ and the Euler product over primes of $`a_v`$. Through $`(\log N)^{2C+2}`$ the log of that product is $`O_C(\log\log\log N)`$ by the reciprocal-prime bound, and the larger primes contribute $`o(1)`$ by counting prime divisors. This is absorbed by $`H^{-1/\log\log N}`$. The sum bounds the proportional loss per single label. For the second factorial moment use the distinct-center estimate against another label. The restriction $`d\mid n`$ tests speed $`v/d`$ with radius $`r_v/(Nd)`$ and unchanged center, giving the extra factor $`1/d`$ again. The discarded part therefore tends to zero in $`L^2`$ also after projection.

The proof of the [support estimate](../center-frequency/support.md) only needs the following bound on each dyadic speed band $`A\le v<2A`$. At any one real projected center $`z`$ the sum of the projected weights on that band must tend to zero uniformly. To see the scope of this assertion, the treatment of very long rows there is independent of the bound. The rounding proof uses it separately on each band, and the final Fourier summation uses the estimates for individual bands. The remaining masks are still functions of the numerator gcd. We check this bound.

At $`z=c/q`$ reduced put $`h=a_v/q`$. A nonzero weight implies that $`h`$ is an integer. By (1) one has $`\gcd(n,a_v)=\gcd(a_v z,a_v)=h`$, since $`(a_v,b_v)=1`$. Thus $`1\le h\le H`$ after the truncation. In particular

```math
b_v=\frac{Q q h}{v}
\in \left[\frac{Qq}{2A},\frac{QqH}{A}\right].
```

Each such lift requires $`qj+c\equiv0\bmod b_v`$, since $`h`$ is coprime to $`b_v`$. Also $`q`$ is coprime to all the participating $`b_v`$. As $`j`$ varies uniformly, $`qj+c`$ is uniform modulo their common multiple formed by taking their lcm. Each lift at this $`z`$ carries at most one elected label. Hence the sum of weights is bounded by the probability that a uniform residue has a divisor among these $`b_v`$. This tends to zero by §3, since their logarithms have spread at most $`\log(2H)`$ and are at least $`\epsilon\log N`$. This proves the second assertion.

## 3. The divisor window

For completeness take $`U\to\infty`$ and any finite family of divisors $`d`$ of a common integer with

```math
U\le\log d\le U+U^{1/5}.
```

A uniform residue modulo that integer is divisible by some such $`d`$ with probability $`o(1)`$, uniformly in the family. This is the independent-prime case of [the divisor-window calculation](../xi/test.md#3-a-divisor-window-at-a-fixed-slope).

Indeed sample independent geometric valuations with $`\Pr(\nu_p\ge j)=1/p^j`$, which realize all necessary divisibility tests. Up to $`\exp(U^{1/2})`$ their total logarithmic weight has expectation $`O(U^{1/2})`$ and up to $`\exp(U^{.98})`$ it has expectation $`O(U^{.98})`$, by the prime sum bound. Thus with probability $`1-o(1)`$ these weights are at most $`U^{.53}`$ and $`U/2`$ respectively. Above $`\exp(U^{1/2})`$ and through $`\exp(2U)`$ no selected prime is repeated except with vanishing probability. Their number of distinct selections is at most $`.58\log U`$ with probability $`1-o(1)`$ since its mean is $`\tfrac12\log U+O(1)`$ by the prime reciprocal sum and its variance is at most the mean.

If a divisor in the window occurs on this event, some selected prime $`p>\exp(U^{.98})`$ can be adjoined to a subset of the other selected primes above $`\exp(U^{1/2})`$ to give log product within $`2U^{.53}`$ of $`U`$. Charge its selection at price $`1/p`$ and draw all the other selections independently. We can use a fresh sample of all primes in the given range, ignoring $`p`$ and allowing one more selection.
 For that sample there are at most $`2U^{.58\log 2}`$ subsets, and for each the sum of the prices is $`O(U^{-.45})`$ by summing the elementary prime upper bound over dyadic intervals. Since $`.58\log2<.45`$, this proves the claim.
