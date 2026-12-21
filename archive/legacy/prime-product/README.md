# The product of the large prime factors

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Consider the [weighted short relations](../prime-multipliers/README.md#3-weighted-triples) away from the linear threshold, with coefficient exponent below $`1/2`$. On at least one coefficient we need a product of **large** prime factors exceeding the earlier cubic threshold. We may leave an entire inner harmonic band unrestricted in the argument by projecting two hit lists.

## 1. Main result

Write $`[v]=\lim \log_N |v|`$ on subsequences as $`N\to\infty`$, and use $`\lesssim,\gtrsim,\asymp_*`$ to allow uniform factors $`N^{o(1)}`$. Use three lists $`V_i`$ of at most $`N`$ distinct positive integers each, uniformly bounded by a fixed power of $`N`$. A record $`(x,a)`$ has one label $`x_i\in V_i`$ at each position and a primitive integral relation $`a\cdot x=0`$ with $`a_1>0`$, $`a_i\ne0`$. Require uniformly, with $`G=\gcd(x_1,x_2,x_3)`$,

```math
[a_i]=\alpha,\quad [\max_i x_i/G]=\mu,\quad
\gcd(x_i,x_j)\lesssim G\quad(i\ne j),\qquad
0<\alpha<1/2,\quad\mu>1+\alpha.
```

Use nonnegative weights $`w(x,a)`$ with

```math
\sum_{x_i,a:\ d\mid a_i} w(x,a)\lesssim 1/d
```

for each $`i`$ and each positive integer $`d`$ at every fixed pair of labels in the other positions.

For an integer $`n\ne0`$ and $`\eta>0`$ define the large prime part with multiplicities

```math
B_\eta(n)=\prod_{p>N^\eta}p^{\nu_p(n)}.
```

Choose any fixed integer $`m\ge4`$ with $`\mu\le1+(m-2)/3`$ and put

```math
\tau=(3-10^{-5}m^{-4})^{-1}.
```

**Theorem 1.** There is a fixed $`\eta>0`$ such that the total weight of records satisfying

```math
\max_i B_\eta(a_i)\le N^{\tau+\eta}
```

is eventually at most $`N^{2-\eta}`$. The same holds with the maximum replaced by **one prescribed position** $`i`$ if $`E(V_i)\le N^{3-\xi}`$ for some fixed $`\xi>0`$, allowing dependence on $`\xi`$. Here $`E`$ counts ordered quadruples with equal pair sums.

Thus for $`\alpha>\tau`$ we exclude the simultaneous occurrence in all three positions of a small-prime part of exponent at least $`\alpha-\tau-\eta`$, up to the exponent tolerances in the sizes of the coefficients. In the one-position version we only need this small-prime part on the selected coefficient. The choices of small primes and their multiplicities may depend on the whole record.

As in [the branch theorem](../branch-paths/README.md#1-results), the specific value of $`\tau`$ is supplied by the one-list bound. More generally one may replace it by any fixed $`\tau\in(0,1/2)`$ such that at $`[L]=\min(\tau,\alpha)`$ the [cubic saving (1)](bands.md#1-the-scales) holds for every $`1<[Y_1]\le\mu`$ under a fixed power saving in energy. Use a sufficiently small fixed center parameter $`\theta>0`$ as there. For the displayed choice this follows from [the one-list bounds given the graph lemma](../branch-paths/README.md#2-graph-form). Scaling a list by a positive subpower integer preserves energy and the limiting height exponent.

## 2. Proof

Call a restriction large if its total weight is $`\gtrsim N^2`$. Suppose the theorem fails, pass to a subsequence with $`\eta\downarrow0`$ and retain a large restriction with the stated bound on the large prime part at each designated position. For any such position $`i`$ write $`a_i=d b`$ with

```math
d>0,\qquad P^+(d)\lesssim1,\qquad [b]=\min(\alpha,\tau),
```

where $`P^+`$ is the largest prime factor, taken as one at one. Indeed if $`\alpha>\tau`$ multiply the prime factors of $`|a_i|`$ of size at most $`N^\eta`$, with their repetitions, until reaching $`N^{\alpha-\tau}`$ or exhausting these factors. The overshoot in the first case is subpower, and in the second case $`|b|\le N^{\tau+\eta}`$. Otherwise use $`d=1`$.

Use [the preparation and extraction for weighted triples](../prime-multipliers/README.md#4-proof-for-weighted-triples) unchanged. In particular it suffices to exclude a fixed energy saving at any one designated position after the preparation. If there is none, the same extraction in every designated position gives small difference sets on a large restriction there. This contradicts the assumed energy saving in the one-position case, or [the many-denominator theorem](../denominators/README.md#1-statement) in the three-position case.

For this exclusion suppose there is a fixed energy saving, calling its position one. Impose the [pruning bound](../relative-heights/centers.md#1-deleting-highly-populated-progressions) in **all** positions, keeping a large restriction. This uses just $`\mu>1+\alpha`$, the coefficient gcd bounds of the preparation and the opposite divisor estimates. Keep dyadic bands

```math
D/2<d\le D,\qquad L/2<|b|\le L
```

in the splitting of $`a_1`$, retaining large weight. Thus $`[P]=\alpha`$ for $`P=L D`$.

Take $`\mathcal D`$ to be the set of all surviving $`d`$ from this splitting. Use the first-position sum

```math
G_1^*(t)=\sum_{d\in\mathcal D}G_L(dt).
```

The other two positions use the [same smooth Fourier tests](../relative-heights/inputs.md#1-one-list) at their own dyadic coefficient scales. Every retained record contributes at least $`N^{-3}`$ to the integral of $`G_1^* G_2 G_3`$ by expansion, with no negative terms. Its weight is $`\lesssim1/P`$ by the opposite bound at $`|a_1|`$. Hence the integral is $`\gtrsim P/N`$. This contradicts [the mixed estimate (8)](projection.md#2-the-trilinear-estimate), proving both assertions.

More explicitly, the proof of that estimate takes three steps.

1. [Harmonic bands](bands.md) treats absolute sums over the outer factors at a new normalization $`N'=N/L`$. A single large center of the inner band gives an assignment at the original angle resolution.
2. [The final scale](terminal.md) uses (1) to pay for the remaining inner band when the outer scale becomes subpower. It permits the other two positions to be raw counts with one center removed from just one of them.
3. [Projection](projection.md) reaches this case by a sequence of divisor choices among the outer factors. The high count need not reach $`D`$ in the first step.

## 3. Actual records

Use [the actual shorter records](../prime-multipliers/README.md#5-actual-scores), with $`H=\max_i |a_i|`$. For each fixed $`\epsilon>0`$ take

```math
H\le N^{1/2-\epsilon},\qquad D\ge N^{1+\epsilon}H
```

where here $`D=\max_i x_i/G`$. For some $`\eta>0`$ the weight on this region with $`\max_i B_\eta(a_i)\le N^{\tau+\eta}`$ is $`o(N^2)`$, taking $`m=5`$ in §1. The same one-position variant holds.

Indeed [pairing](../pairing/README.md#2-consequences-for-the-single-grid-question) allows $`D\lesssim N H^2`$ after a deletion of weight $`o(N^2)`$. Thus $`[D]\le 2`$ on any limiting restriction, within the stated range for $`m=5`$. Use the same conversion of opposite bounds, positive lower exponent and compactness argument as for the cited result on actual scores. On a diagonal sequence with $`\eta\downarrow0`$ the multiplier splitting in §2 works without any rate assumption on convergence of the exponents.

For actual hits, [the divisor-gap consequence](../pairing/README.md#2-consequences-for-the-single-grid-question) already restricts the entire small-prime part when the height gap is fixed. Theorem 1 also works directly with the abstract weights in §1, without an underlying hit configuration.

The result still permits products of primes above this threshold, and the linear exponent $`\mu=1+\alpha`$ is excluded from the hypotheses. It does not resolve the unrestricted single-grid or Lonely Runner problem.

## 4. Finite checks

Run [the script](check.py) using Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

There are 70,547 multiplier splittings, including 29,115 with both small and large prime factors in the inner band and a nontrivial outer multiplier. The test with interval coefficients counts 76,826 ordered records and 64,080 after removing duplicate presentations of each first coefficient. The script also checks divisor bounds on the frequencies, 1,044 changes of the denominator in (6) and 5,184 comparisons for distinct fractions. The asymptotic estimates are proved in the text.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
