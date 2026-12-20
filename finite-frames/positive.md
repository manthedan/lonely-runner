# Positive entropy from prime dilations

[Frames](frames.md) · [Compact orbits](orbits.md)

Fix a nonempty subtuple and an invariant probability bounded by a constant times its [split law](frames.md#3-disjoint-pairs), with the full base retained. The transformations $`A,B`$ act by positive powers and compensating negative powers at disjoint pairs of places. We prove that $`A`$ has positive entropy. We use a single lattice projection and a test of its physical form at $`p_1`$.

## 1. Short rows

For a factor of dimension $`d`$ use representatives $`g`$ integral at all selected finite places. For any selected prime $`p`$, $`D_0>0`$ and integer $`k\ge0`$ we have

```math
\Pr\{\exists\,0\ne v\in\mathbb Z^d:
|v g_\infty|\le D_0,\quad v g_p e_1\in p^k\mathbb Z_p\}
  \ll D_0^d p^{-k}. \tag{8}
```

Indeed on the bounded log interval of (7) both $`\Delta`$ and its inverse are bounded by [the cut (5)](frames.md#1-a-test-at-one-place). Apply the second [mean value identity](../finite-siegel/README.md#2-exact-mean-values) with metric radius $`D_0\sup\Delta^{1/d}`$ and finite coordinate in $`p^k K`$, then use domination. Changes of integral representative and the unit averages do not affect the event.

Thus almost surely in every such representative and for any fixed positive rational $`a,\eta`$, for all sufficiently large $`n`$,

```math
0\ne v\in\mathbb Z^d,\quad |v|\le e^{an}
  \quad\Longrightarrow\quad |v g_p e_1|_p>e^{-(da+\eta)n}.
\tag{9}
```

Use (8) on the events with $`g_\infty`$ in any fixed bounded set by increasing $`D_0`$ by a constant. Summability gives (9) on a countable exhaustion. In particular a rational matrix of entry heights $`\le e^{a n}`$ annihilating this column to precision $`e^{-bn}`$ must be zero for all large $`n`$ if $`b`$ is sufficiently large compared with $`a`$ in terms of $`d`$. Indeed multiply each row by the product of its denominators, of size at most $`e^{d a n}`$, and apply (9). We take the height of a rational number to be the maximum absolute numerator or denominator in lowest terms.

## 2. A partition for either action

For $`T=A`$ or $`B`$ take a countable partition of its base and lattice variables. Record the branch integer in [the base action](frames.md#3-disjoint-pairs). In each chosen factor use the level $`l\ge0`$ where the ordinary shortest nonzero length in the sup norm belongs to $`(2^{-l-1},2^{-l}]`$. These levels exhaust by Minkowski, with exponentially decaying tails by (8). Choose integral finite representatives with real matrix and inverse of norm $`\le2^{O_d(l+1)}`$. The [basis argument](../prime-directions/entropy.md#1-reduction-to-concentration-on-the-real-quotient) uses successive minima to find $`d`$ independent vectors of this size, then Hermite normal form in the bounded-index overlattice and cofactors for the inverse.

Refine by grids of the real coordinates of these representatives and by finite congruence classes. Use at most $`2^{O(l+1)}`$ cells per level in that factor. We require the relative right multipliers within a cell to be sufficiently close to identity, at most $`2^{-C(l+1)}`$ at infinity with $`C`$ a large fixed constant, and in fixed deep congruence groups at the finite places. Such grids suffice by the inverse bounds. The partition has finite entropy by the tail estimate.

For any two samples with the same name from $`-n`$ to $`n`$ let $`b_j`$ be the relative right multiplier in the chosen representatives at time $`j`$. Consecutive levels differ by $`O(1)`$. Indeed multiplying ordinary vectors by a fixed integer makes their finite coordinates integral after any of the finitely many branches or inverses. Since the branch $`a_j`$ is common to the two samples, $`a_j^{-1}b_j a_j`$ and $`b_{j+1}`$ give the same relative displacement on the quotient. They are equal. To see this, take the congruences deep enough that both multipliers are integral at all selected finite places. Their quotient conjugated by the first representative at time $`j+1`$ belongs to $`\Gamma_d`$ and is integral at the selected primes as well. Its distance to identity at infinity is less than one entrywise for large $`C`$, by the level and inverse bounds. This proves equality.

It follows that at both primes active for $`T`$, the two off-diagonal blocks of $`b_0`$ between the first axis and the remaining axes have local norms $`O(e^{-c_0 n})`$ for some $`c_0>0`$. One block expands by at least a fixed factor in each forward step, the other in each backward step, and both end multipliers are integral. The initial congruences can also be as deep as desired at inactive primes.

## 3. Two primes

Assume that $`A`$ has entropy zero. Apply the two-sided Shannon–McMillan–Breiman theorem to the partition of §2 for any single factor with the base. For a typical point $`x`$ satisfying (9), the name atoms from $`-n`$ to $`n`$ have probabilities $`\ge e^{-o(n)}`$ for all large $`n`$. Fix $`p=p_1`$ and $`\lambda=g_p(x)e_1`$. Hence a set of this much probability admits integral finite representatives bounded together with their inverses at infinity by a fixed constant, with first column at $`p`$ of the form

```math
c\lambda+O_p(e^{-c_0 n}),
  \qquad c\in\mathbb Z_p^\times.
```

The same lower bound up to a fixed factor holds in the full one-factor adèlic law with $`dh/h`$ on the bounded interval used in [the split](frames.md#3-disjoint-pairs). Indeed that event is unchanged by unit averaging, and selected integral representatives lift to full integral representatives by the rational change in $`\Gamma_d`$. Use the bounded density of the base time and domination.

Put $`Q=e^{\delta n}`$ for a small fixed $`\delta>0`$. Apply the transformations (6) with $`t=\ell/\lfloor Q\rfloor`$ for every prime $`\ell\in[Q,2Q]`$, transforming $`h`$ simultaneously. They preserve the measure on the full space and the images stay in a fixed larger log interval. There are $`\gg Q/\log Q`$ primes, so two images intersect. Write $`g_1,g_2`$ for the original integral representatives, $`s=\ell_1/\ell_2`$ for the ratio of the two primes. The common image gives a rational matrix $`L`$ with

```math
L_\infty=s^{R/d}g_{1,\infty}g_{2,\infty}^{-1},\qquad
L_f=g_{1,f}\operatorname{diag}(s^R,1,\ldots,1)g_{2,f}^{-1}.
\tag{10}
```

Indeed multiply the rational left change between the images by $`s^{R/d}`$. The entries have rational heights $`e^{O_R(\delta n)}`$ for large $`n`$, since the denominator divides $`\ell_2^R`$. The matrix is integral with rank $`d-1`$ modulo $`\ell_1`$, and at our fixed prime

```math
L\lambda=\sigma\lambda+O_p(e^{-c_0 n})
```

for some local unit $`\sigma`$.

## 4. Stabilization of the line

Choose $`\delta`$ sufficiently small, depending only on the fixed dimensions and actions. By [simultaneous approximation, Lemma 3](../prime-directions/eigenvalues.md#2-simultaneous-approximation) applied to this one matrix there is an eigenvalue $`\alpha`$ within $`e^{-c_0 n/(3d)}`$ of $`\sigma`$, of height $`e^{O_{d,R}(\delta n)}`$. Its monic minimal polynomial $`P`$ over $`\mathbb Q`$ has coefficients of the same height bound by symmetric functions, integral at $`p`$ since $`L`$ is integral there. Thus

```math
P(L)\lambda=O_p(e^{-c_0 n/(3d)}).
```

By (9) we have $`P(L)=0`$. In particular the characteristic polynomial is $`P^j`$ and each eigenspace has dimension $`j`$ by separability.

At $`\ell_1`$ some root of $`P`$ reduces to zero in a local splitting field, since the determinant of $`L`$ has positive valuation and all eigenvalues are integral there. Subtract that root times the identity. The result has rank $`d-j`$, so the same upper bound holds after reduction by vanishing of minors. But the reduction is that of $`L`$, of rank $`d-1`$. Hence $`j=1`$.

Consequently the chart conclusion of the same approximation lemma gives, for all large $`n`$, an eigenline of bounded degree with coordinates of heights $`e^{O_{d,R}(\delta n)}`$, within $`e^{-c_0 n/(4d)}`$ of the line of $`\lambda`$. Use a fixed unit coordinate of $`\lambda`$ as chart. By [height separation](../prime-directions/eigenvalues.md#1-height-and-separation), consecutive approximating lines agree for sufficiently small $`\delta`$. Thus they equal the actual line in the limit. By [Lemma 1](frames.md#1-a-test-at-one-place) each such rational matrix $`L`$ must be scalar, contrary to the rank modulo $`\ell_1`$. This proves positive entropy for $`A`$.
