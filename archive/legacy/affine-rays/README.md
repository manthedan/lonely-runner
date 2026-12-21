# Integer multiples near the origin of a centered progression

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

A polynomially bounded almost cover with large heights on almost all pairs forces the following structure in a centered progression. For every $`\eta>0`$ there is a small ball about the origin and a finite list of signed integer multipliers so that, locally in real position and in every fixed residue class, at least a fraction $`1-\eta`$ of its indices have an actual selected multiple from this list. The progression is the same for all $`\eta`$.

We impose no restriction on shared rational centers among the sparse speeds. The proof uses conditional sparse pair moments, ordinary incidence for two marked lines, and a change of probability supported on short marked columns with a rational vertical coordinate.

## 1. The result

Use a sequence of at most $`N`$ distinct positive integer speeds of size at most $`N^C`$ with $`C`$ fixed. Assume

```math
\Pr_t(\|vt\|>1/N \text{ for every speed }v)\to0,\qquad
\#\{(v,w):\max(v,w)/\gcd(v,w)<N^{\mu-\eta_N}\}=o(N^2)
```

for uniform time modulo one, with $`\eta_N\downarrow0`$ and $`\mu>b_*`$ for the [five-prime exponent](../three-omissions/applications.md#1-at-the-endpoint) $`b_*=2.704189443\ldots`$. For example one can use $`\mu=2.7042`$. The strict margin is used for the structural mass bound. Use the [minimal prefix and decomposition](../central-layers/offsets.md#1-choosing-the-speed-scale), retaining centered layers. Denote the prefix by $`V=W\sqcup S`$ with $`E_+(W)=o(N^3)`$ and the structural parts in $`S`$ organized by [classes and rational layers](../progressions/horizontal.md#1-classes-and-rational-layers). Take convergent subsequences throughout.

In each class of horizontal dimension $`d`$ let $`P=P_N`$ have determinant $`1/N`$ and shrinking columns. The centered speeds are given by an integral row $`b=b_N`$ on horizontal indices, with no nonzero zero-speed index in any fixed bounded window of $`Pj`$ for large $`N`$. Parts may use rational indices with a bounded denominator on each fixed part. Use $`S^0_N`$ for the positive speeds assigned to zero layers of this class across its structural parts. One may take a sufficiently slowly growing diagonal prefix of these assignments. Missing labels of total size $`o(N)`$ have no effect on the conclusions below.

**Theorem.** On a further subsequence some class of dimension $`d\ge2`$ has the following property. For every $`\eta>0`$ there exist $`\alpha>0`$ and $`T\in\mathbb N`$ such that, putting

```math
A_N(j)=1_{\{\exists a\in\mathbb Z,\ 1\le|a|\le T,\
a b j\in S^0_N\}},
```

we have for every bounded Jordan measurable $`U\subset\{|x|<\alpha\}`$, integer $`q\ge1`$ and $`c\bmod q`$ in dimension $`d`$,

```math
\liminf_N\frac1N
\sum_{\substack{Pj\in U\\j\equiv c\bmod q}} A_N(j)
\ \ge\ (1-\eta)|U|/q^d. \tag{1}
```

There is no primitivity condition on $`j`$. The same claims hold with membership in $`V`$ instead. Neither the radius nor the multiplier bound is asserted to be uniform as $`\eta\downarrow0`$.

More precisely the limiting density of the failures, in real and finite horizontal coordinates $`(Pj,j)\in\mathbb R^d\times\widehat{\mathbb Z}^d`$, is at most $`\eta`$ almost everywhere in the indicated ball. Each index has mass $`1/N`$. For every fixed $`T`$ these empirical measures have subsequential limits with densities between zero and one by the shrinking mesh at each fixed residue level. Changes on $`o(N)`$ labels affect at most $`o(N)`$ tested indices on a fixed bounded window, since each fixed multiplier is injective there. The same argument shows that the growing prefix of assigned parts gives the decreasing density limit of the missing bits from finite prefixes, using the vanishing unsigned density of the tails.

## 2. The contradiction hypothesis

Prepare a common extraction with the empirical densities in §1 at all positive integer bounds and all classes. Record the bits on rational columns as in [the incidence construction](../rational-rays/candidates.md#1-ordinary-data-and-line-colors). Since the tests for $`A_N`$ are deterministic functions of the horizontal index, their conditional probabilities given the unmarked observations are the empirical densities on each class. Two distinct rational lines have conditionally independent families of these bits by [pair incidence](../pair-incidence/README.md#2-conditional-independence), also in separate classes. Bits on a rational column can be tested at an integral multiple by composing the horizontal selection with the corresponding fixed rational division on its integrality locus. The change of horizontal variables on the real and finite coordinates preserves product measure. Nonintegral vertical coordinates are tested separately. We will use dimension one only with unmarked dummy columns and nonzero-layer selections.

Suppose no class has the more precise conclusion in §1. For each class $`i`$ of dimension at least two there exists $`\kappa_i>0`$ such that for **every** $`\alpha>0`$ and finite bound $`T`$ there is a positive-measure set of $`(x,u)`$ with $`|x|<\alpha`$, $`u`$ integral and

```math
f_i(x,u)\ge\kappa_i,
```

where $`f_i`$ is the density of the missing bit $`r_i=1-A_N`$ for that bound. In dimension one take $`\kappa_i=1`$, with no such test. The crucial order is that the $`\kappa_i`$ are fixed before the radius and the bound are chosen.

Use the speed scale $`B`$ of [Central layers §§1–2](../central-layers/offsets.md#1-choosing-the-speed-scale). The tightness, per-part velocity bounds and polynomial bounds on all fixed presentation windows apply unchanged. The exclusion of zero layers there is not used, except in dimension one where the height hypothesis excludes a positive-density zero layer. For the internally elected sparse winners with fractions $`\omega_v`$, the limiting measure

```math
\nu_N=\frac2N\sum_{v\in W}\omega_v\delta_{v/B}
  \longrightarrow \nu
```

has $`\nu([0,\infty))<13/9`$ and $`\nu(\{0\})\le47/50`$ by the [two-shift mass bound](../coupled-mass/README.md#2-the-mass-bound) and the scale choice. We contradict these inequalities.

## 3. Proof

1. [The prime families](families.md) order a finite set of classes by the divisibility of their horizontal speed rows at many primes. Pairs of sparse labels are separated according to how often both have higher valuation than the current row.
2. [Rational shifts](projection.md) remove a marker weight from pairs of higher common valuation. Markers at later classes are chosen so that those shifts preserve them. Only two-line conditional independence is needed to bound fluctuations.
3. [The simultaneous lift](lifting.md) compares the remaining weighted pairs at interval widths $`R`$ and $`R/p`$. The normalized count varies little on average over the comparison primes. Two nearby primes then yield arbitrarily small periods in the logarithm of the width. Large widths determine the constant by ordinary conditional variances.
4. [The structural estimate](tails.md) gives the order of choices and makes structural hits rare on a fixed translated segment. Vertical units exclude nonintegral proportional terms up to a tail controlled by the integral of the selection densities.
5. [The weighted laws](line.md) combine these estimates with truncations on the high-valuation pieces. The limiting sparse process has exact first intensity and an upper bound on its second factorial measure. The integrated covering inequality gives a contradiction.

[Simultaneous patterns](patterns.md) records a consequence of (1) for arbitrary finite families of integer linear forms and moving translations.

## 4. Checks

Run [the arithmetic diagnostics](check_lifts.py) under Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_lifts.py
```

The script tests 523,776 displacement choices, 2,633,040 valid prime lifts, 13,800 shift congruences, 163,494 tied markers and 347,028 proportional denominators. The limiting arguments are given in the proof chapters.
