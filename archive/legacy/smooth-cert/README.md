# Two shifted counts force short relations on restricted harmonics

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Consider integer speeds at a common polynomial scale with small pairwise gcds. Each speed can have its own target, a union of a bounded number of intervals anywhere on the circle. Near coverage at total length two requires many short harmonic relations. Two positions can be restricted to harmonics with all prime factors at most $`N^{0.9104}`$, even after further deletions. This gives an explicit lower bound on the missed measure above a fixed exponent strictly below three for lists with a power saving in additive energy.

## 1. The harmonic requirement

Take at most $`N`$ distinct positive integers $`v\in V`$ with

```math
v=N^{\mu+o(1)}\quad (v\in V),\qquad
\gcd(v,w)\le N^{o(1)}\quad(v\ne w\in V),\qquad
2<\mu<\infty. \tag{1}
```

The exponent is fixed and asymptotics are uniform. For each $`v`$ choose a target $`A_v\subset\mathbb R/\mathbb Z`$ consisting of at most $`K`$ intervals, with $`K`$ fixed. Use normalized length and assume

```math
m_v=|A_v|\le N^{-1+o(1)},\qquad m=\sum_{v\in V}m_v\le2.
```

For $`t`$ uniform on the circle put

```math
X(t)=\sum_{v\in V}\mathbf1_{A_v}(vt),\qquad p_N=\Pr(X=0).
```

A common factor of all speeds may first be divided out, leaving the law unchanged. Put

```math
\varpi=569/625=0.9104.
```

Say that $`k\ne0`$ passes if its largest prime factor is at most $`N^\varpi`$, with $`\pm1`$ always passing.

**Theorem 1.** If $`\limsup p_N\le10^{-9}`$ there are constants $`c>0`$ and $`B<\infty`$ such that the following holds eventually. Delete any set $`\mathcal D`$ of label and signed harmonic pairs with $`\sum_{(v,k)\in\mathcal D}m_v^2\le c`$. Consider all ordered records

```math
a x+b y+d z=0,\qquad x,y,z\in V\ \text{distinct},
```

with

```math
\begin{gathered}
0<|a|,|b|\le BN,\qquad
0<|d|\le 2BN\max(V)/\min(V),\\
a,b\text{ pass},\qquad (x,a),(y,b)\notin\mathcal D.
\end{gathered} \tag{2}
```

Then the sum of $`m_x m_y m_z`$ over these records is at least $`c`$. All multiples and signs count.

In particular when $`m_v\le C/N`$ for fixed $`C`$ there remain $`\gg N^3`$ records after arbitrary deletion of at most $`c'N^2`$ pairs, for some $`c'>0`$. One may then select $`\gg N^3`$ records with the following simultaneous upper bounds.

* Each $`(v,k)`$ appears at most $`N`$ times in the first two positions combined.
* Each pair of labels appears at most $`N^{1+o(1)}`$ times in any prescribed two positions.

For the first bound, decrease $`c'`$ if necessary so that at least $`c'N^3`$ records remain after any permitted deletion. Start from no deletions and greedily select records, forbidding pairs after $`N`$ appearances. Before $`c'N^3/4`$ choices, fewer than $`c'N^2`$ pairs are forbidden. The theorem leaves unchosen records at every step.

For the second bound discard records on the exceptional pairs in [the sparse-pair theorem](../raw-pairs/README.md#1-sparse-sets-of-pairs) with $`L=N^{1+o(1)}`$ the cutoff on $`d`$. For each fixed positive tolerance the cost is $`o(N^3)`$ by a strict power saving, so we can take the tolerance down to zero slowly.

## 2. A consequence for the speed scale

**Theorem 2.** Under the assumptions of §1 suppose

```math
\mu>1+2\varpi=2.8208,\qquad E(V)\le N^{3-\kappa}
```

for fixed $`\kappa>0`$. Here $`E(V)`$ counts ordered equal pair sums. Then $`\liminf p_N>10^{-9}`$.

Indeed if this fails, apply Theorem 1 on a subsequence with $`\limsup p_N\le10^{-9}`$. But the [raw smooth coefficient bound](../raw-relations/README.md#1-statements) gives a strict power saving over $`N^3`$ for all (2), even using just the passing condition on $`a`$. This uses $`\varpi<(\mu-1)/2`$ and $`L=N^{1+o(1)}`$. Since $`m_xm_ym_z\le N^{-3+o(1)}`$, summing contradicts the theorem.

If we drop $`m\le2`$, the same conclusion holds with $`p_N`$ replaced by $`p_N+(m-2)_+`$. Indeed we can shorten intervals to make $`m\le2`$, increasing the miss probability by at most the total removed length.

These conclusions allow arbitrary independent choices of the positions of the target intervals. The common-start problem with one interval centered at zero per label admits other estimates reaching smaller speed exponents, for example the [three-hit estimate at exponent 2.702](../mixed-sparse/README.md). The assertions here concern one list satisfying (1), so adjoining arbitrary outside labels may invalidate the hypotheses.

## 3. Proof guide

1. [Testing a pair of counts](pencil.md) gives a deterministic quadratic inequality for the three cells of two overlapping targets. It uses the integer covering constraints. A fixed correction handles every exceptional state where one or both constraints fail.
2. [Restriction in frequency](restriction.md) computes the proportion of the allowed harmonics and their action on scaled arcs. Their mutual distances can vary arbitrarily.
3. [Moment transfer](moments.md) shows that if (2) is too sparse, the three actual cells and their restricted Fourier sums violate the inequality. The third count in this calculation uses its full indicator.

Run the [finite checks](checks.md) with Python 3.10 or later and assertions enabled. The [integer computation](check_pencil.py) is part of the proof. This gives a sufficient criterion and makes no claim of optimality for $`\varpi`$.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
