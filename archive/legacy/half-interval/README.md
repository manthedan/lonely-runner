# Stability from the lower half of a grid

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Let $`V_N`$ be a set of at most $`N`$ distinct positive integers and let $`g=g_N`$ be a positive integer. Write $`[m]=\{1,\ldots,m\}`$ and

```math
p_N(V_N)=\Pr_{t\in\mathbb R/\mathbb Z}
\big(\|v t\|>1/N\text{ for every }v\in V_N\big),
  \qquad r_N=|g[N-1]\setminus V_N|.
```

Time is uniform and $`\|\cdot\|`$ denotes distance to the nearest integer. We assume almost coverage and tightness on the grid of step $`g`$,

```math
p_N(V_N)\longrightarrow 0,\qquad
  \lim_{C\to\infty}\limsup_{N\to\infty}
|V_N\setminus g[\lfloor CN\rfloor]|/N=0. \tag{1}
```

These allow $`o(N)`$ arbitrary exceptions to the grid and no upper bound on the largest label. There are no hypotheses on the frequencies of congruence classes or of patterns of multiples.

## 1. Two criteria

**Theorem.** Under (1), either of the following conditions implies $`r_N=o(N)`$.

1. All but $`o(N)`$ labels of $`g[\lfloor N/2\rfloor]`$ occur in $`V_N`$.
2. The number of labels above the interval or away from the grid satisfies

```math
\limsup_{N\to\infty}|V_N\setminus g[N]|/N\le1/40.
```

In particular each condition gives $`|V_N\triangle g[N-1]|=o(N)`$ by the size bound. By [sharp template stability](../template-stability/README.md#1-theorem) we have the stronger conclusion

```math
r_N\le\log^*N+K+K N\sqrt{p_N(V_N)}
```

for all sufficiently large $`N`$, with an absolute $`K`$. Here $`\log^*`$ counts iterations of the natural logarithm needed to reach a value at most one.

For the proof, discard the $`o(N)`$ labels not divisible by $`g`$ and divide the others by $`g`$, obtaining $`A_N`$. The discards cost $`o(1)`$ in hit probability by the union bound and the division preserves Haar time probabilities. The original hole count is unchanged. This reduces the theorem to the unit grid.

## 2. Finite consequence

For every fixed $`C\ge1`$ there are $`\eta>0`$ and $`N_0`$ with the following property for every $`N\ge N_0`$ and every $`g`$. Suppose

```math
p_N(V_N)\le\eta,\qquad
|V_N\setminus g[\lfloor CN\rfloor]|\le\eta N
```

and at least one of

```math
|g[\lfloor N/2\rfloor]\setminus V_N|\le\eta N,\qquad
|V_N\setminus g[N]|\le(1/40+\eta)N.
```

Then the same quantitative bound for $`r_N`$ holds. Moreover if $`|V_N|=N-1`$ there is a time $`t`$ with $`\|vt\|\ge1/N`$ for every $`v\in V_N`$.

Indeed choose the absolute proximity threshold small enough for both sharp template stability and the [replacement theorem](../bounded-height/replacement.md#statement). This threshold holds uniformly for suitable $`\eta,N_0`$. Otherwise take counterexamples with $`N\to\infty`$ and $`\eta\downarrow0`$ on a subsequence where the same alternative holds. These meet (1) and one of the two criteria, contradicting $`r_N=o(N)`$. The two cited theorems now apply. In particular the finite assertion uses no effective rate of convergence of the grid laws.

## 3. Proof guide

The argument uses the [ordinary frame law and conditional two-line formula](../grid-lines/pairs.md#1-horizontal-profiles). The limiting horizontal density records the scaled label and all its residues. The mass $`B`$ beyond one is the limiting proportion of exterior labels along the chosen subsequence.

* [Direct replacements](direct.md) proves the $`1/40`$ criterion. A transverse test bounds the cost of a missing label whose first selected multiple is too late. The earlier multiples can be matched to disjoint strips of exterior labels. A second frame excludes those strips, leaving a contradiction from the distribution of the prime divisors of an ordinary label.
* [The moving boundary](half.md) proves the first criterion when $`B<1/2`$. The frame inequality becomes an equality at the half-interval scale. Moving the boundary orders the occupied slopes. This ordering first excludes all but two slopes, then reduces their competition to a single threshold on even inputs.
* [Angular saturation](angular.md) handles the remaining case $`B=1/2`$. A projection bound using Ramanujan sums forces decay of the exterior density. This allows individual changes of eligibility to be isolated as an angle varies, even with no prescribed decay rate in (1).

Every subsequence admits a further one with the horizontal and pattern limits used here. For the first criterion $`B\le1/2`$ follows from the size bound. The conclusion along every such extracted sequence proves the result.

## 4. Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_direct.py
python3 -IB check_boundary.py
```

[Direct arithmetic](check_direct.py) certifies the comparisons and both prime-tail bounds used in the $`1/40`$ criterion. It also tests 338,350 residue counts. [Boundary arithmetic](check_boundary.py) illustrates the congruence lifts, dilated row bound, complete-period cancellations, reciprocal weights and moving crossings on finite instances. The general identities and estimates are proved in the text.
