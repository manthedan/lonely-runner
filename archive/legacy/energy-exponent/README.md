# An absolute height exponent for near-cubic additive energy

**AI-assisted research preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

If the forbidden intervals at the Lonely Runner radius cover almost all times, the speeds must have nearly the maximum possible exponent of additive energy throughout a fixed range above linear height. We also prove a restriction on the ratios of coefficients in short relations, valid for speeds of arbitrary size.

For a set $`V`$ of at most $`N`$ distinct positive integers, put

```math
\begin{aligned}
  p_N(V)&=\Pr_{t\in\mathbb R/\mathbb Z}
    (\|vt\|>1/N\text{ for all }v\in V),\\
  E(V)&=\#\{(a,b,c,d)\in V^4:a+b=c+d\}.
\end{aligned}
```

Time is uniform, and $`\|\cdot\|`$ denotes distance to the nearest integer.

## Results

**Theorem 1.** Let $`c_*=10^{-6}`$. For each fixed $`\kappa>0`$ there are $`\delta_\kappa>0`$ and $`P_\kappa`$ such that

```math
P_\kappa\le P\le N^{c_*},\quad V\subset[1,NP],\quad
p_N(V)<\delta_\kappa
  \quad\Longrightarrow\quad E(V)>N^3P^{-\kappa}.
```

In particular,

```math
\frac{\max V}{\gcd V}\le N^{1+c_*},\qquad p_N(V)\to0
  \quad\Longrightarrow\quad E(V)=N^{3-o(1)}.
```

Indeed dividing by a common factor preserves both quantities by cancellation in the additive equation and invariance of uniform time under integer multiplication. Take $`P=N^{c_*}`$ and then take $`\kappa`$ arbitrarily small, using $`E(V)\le N^3`$.

The [earlier estimate](../speed-energy/range.md) allows the exponent of $`N`$ in the cutoff for $`P`$ to depend on $`\kappa`$. Here one exponent works for every fixed $`\kappa`$. The thresholds $`P_\kappa,\delta_\kappa`$ are ineffective. The result leaves open whether the energy must be a constant fraction of $`N^3`$, or whether the exponent conclusion holds for every fixed polynomial height. It does not settle the Lonely Runner Conjecture.

**[Theorem 2. Coefficient ratios](ratios.md).** Suppose $`p_N(V)\to0`$ and $`E(V)\le N^{3-\kappa}`$ for fixed $`\kappa>0`$, with no height bound. In the weighted family of [short relations on three speeds](../short-relations/README.md), each pair of coefficient positions must use at least $`N^{\kappa-o(1)}`$ distinct ratios. There must be at least $`N^{2+\kappa/2-o(1)}`$ distinct ordered speed triples. The proof gives a squared bound on the total weights at each ratio, as well as a separate conclusion for each of many fixed speed pairs at polynomial height.

The ratio argument can be read independently. The rest of this page proves Theorem 1.

## Triple moment and proof guide

Assume $`0<\kappa<1`$, decreasing it if needed. Suppose $`P\to\infty`$, $`N\ge P^{10^6}`$, $`V\subset[1,NP]`$ and $`E(V)\le N^3P^{-\kappa}`$. We can delete $`o(N)`$ labels so that, for the resulting list or **any** further sublist $`V'`$, the expected number of ordered triples of hits at three different centers is

```math
(2|V'|/N)^3+o(1). \tag{1}
```

A hit consists of $`v\in V'`$ and a numerator $`m\in\mathbb Z`$ with $`|vt-m|\le1/N`$. Its center is $`m/v`$ modulo one. For (1) we count the raw hits, without merging coincident intervals.

We use the [determinant identity](../speed-energy/README.md#2-an-exact-triple-identity) and the [argument across different speed scales](../speed-energy/range.md). Two estimates there used the stronger hypothesis $`\log P=o(\log N)`$.

1. [Minor arcs with an absolute denominator cutoff](minor.md) bounds incidences among sampled frequencies. Removing frequent divisors at both endpoints gives a rational translation at every step along a path. Its denominator controls the number of paths between fixed endpoints. The paths may still be long, but their relevant products stay within an absolute power.
2. [Rational arcs with a fourth moment across conductors](rational.md) replaces an argument using arbitrarily high moments of periodic tests. Large Fourier averages from many conductors give separated samples of a single unprojected input. In another case the [positive kernel estimate](../speed-energy/operators.md) applies after changing the normalization. A separate interpolation controls the square against a central factor.

The other analytic ingredients are the [path estimate for residue classes and real coordinates](../speed-energy/paths.md), the [corresponding smooth bound](../speed-energy/hybrid.md) and the [two-sided operator estimates](../speed-energy/operators.md). Once the physical mesh is fixed they concern residues and real intervals. They impose no further restriction on the size of $`N`$ in terms of $`P`$.

## 1. Deletion and pair estimates

Write $`\lesssim`$ for losses $`P^{o(1)}`$. Use the [divisor deletion](../speed-energy/README.md#1-a-harmless-deletion) through $`P^{1000}`$. Its estimates use the upper bound $`NP/\operatorname{lcm}(d_1,\ldots,d_j)`$ for the number of common multiples, valid for every $`N`$. After deleting $`o(N)`$ labels, each remaining speed has at most $`P^{o(1)}`$ divisors through $`P^{1000}`$ and $`o(\log P)`$ distinct prime factors through that cutoff. The same bounds hold after division by a divisor.

**All divisor sums on original or divided labels in this proof are truncated.** For example the conductors use $`k,d,r\le P^{100}`$, and the Möbius sums may use $`k,e\le P^{100}`$ separately. This keeps all products of divisors used on the original speeds within the deletion range, including the gcd division below. There is no upper bound on $`N`$ in terms of $`P`$.

We can also delete the labels at most $`N`$. By Cauchy on their sums they number $`O(NP^{-\kappa/4})`$. Finally discard labels $`v`$ with

```math
\sum_{\substack{p>P^3\\p\mid v}}\frac1p>P^{-1},
```

where $`p`$ runs over primes. The sum of these prime tails over all integers through $`NP`$ is at most $`NP\sum_{d>P^3}d^{-2}=O(N/P^2)`$, so this costs $`O(N/P)`$ labels.

For remaining pairs put $`R=\max(v,w)/(N\gcd(v,w))`$. Then

```math
\#\{(v,w):R\le P^{\kappa/8}\}=o(N^2). \tag{2}
```

Indeed for each $`v`$ there are at most $`P^{o(1)}`$ possible gcds $`g\le P^3`$. The partners divisible by a fixed $`g`$ with $`w/g\le NP^{\kappa/8}`$ number $`O(NP^{-7\kappa/32})`$ by Cauchy on sums after division. For larger gcds the tail over all integers through $`NP`$ costs at most $`(NP)^2\sum_{d>P^3}d^{-2}=O(N^2/P)`$.

## 2. Reduction to the Fourier estimates

Follow [the ordering of speeds](../speed-energy/range.md#2-ordering-the-speeds) with dyadic roles $`NB_i/2<v_i\le NB_i`$, $`B_1\ge B_2\ge B_3`$, and triple gcd $`g`$. Set $`H=B_1/g`$, $`h_i=B_i/g`$. Write $`n_g`$ for the number of remaining labels divisible by $`g`$, and $`E_g`$ for their energy after division.

The [determinant formula](../speed-energy/README.md#2-an-exact-triple-identity) has prefactor $`1/(N^2H)`$. Its three integer coefficients $`A_i`$ are nonzero, satisfy $`\sum_i A_i v_i=0`$ and obey $`|A_i|\le2H`$, $`|A_1|\le2h_2`$. Each fixed coefficient vector gives at most $`\sqrt{n_g E_g}`$ solutions by two applications of Cauchy. Thus for $`H<P^{\kappa/8}`$ the discrete cost in a fixed choice of ranges is

```math
\ll \frac{P^{\kappa/4}}{N^2}\sum_{g\le2P}\sqrt{n_gE_g}
  \lesssim P^{-\kappa/4},
```

since $`\sum_{g\le2P}n_g\lesssim N`$ and $`\sum_{g\le2P}E_g\lesssim E(V)`$. For $`g>2P`$ no coefficient vector is possible. The proportion of triples with these small $`H`$ is negligible by (2). Groups with $`n_g<NP^{-5}`$ also cost $`o(1)`$ by the trivial bound $`n_g^2`$ per vector, since $`P^2 N^{-2}\sum_{g\le2P:n_g<NP^{-5}}n_g^2\lesssim P^{-3}`$. Their triple count is $`o(N^3)`$ as well.

The retained ranges satisfy

```math
P^{\kappa/8}\le H\le P,\quad P^{-1}\le h_i\le H,\qquad
\mu=n_g/N\ge P^{-5}.
```

In fact $`B_i\ge1`$ and $`g\le P`$. Each role after division has energy at most $`N^3H^{-\kappa}`$. Subpower losses relative to $`H`$ and $`P`$ are interchangeable for fixed $`\kappa`$.

Use the [separated nonnegative gcd test](../speed-energy/README.md#3-separation-and-the-main-term) for primes through $`P^{110}`$. The bit weights are $`P^{o(1)}`$ by the deletion. The extra discrete terms due to larger common primes cost $`O(P^{5-110})`$ per choice of ranges, by fixing two labels in each equation. Each original triple occurs at most once under the relaxed test, as all prime factors of $`g`$ lie below the cutoff and their full common valuations are fixed.

After separation and tensor approximation as in [the continuum calculation](../speed-energy/range.md#6-continuum-approximation-with-vanishing-coordinates), each factor has the form

```math
B_Q(\theta)=\frac1{NH}\sum_v f(v)
\sum_{a\ge1}\psi(Qa/H)\exp(2\pi iav\theta),
  \qquad 1\le Q\le H,
```

allowing either sign of the phase. Here $`v`$ denotes a divided label in $`(Nh/2,Nh]`$ with $`h=h_i`$. The weights are bounded up to subpowers, and the smooth multiplier tests have support in a fixed compact subinterval of $`(0,\infty)`$. For each fixed tensor, gcd, role and assignment of bits the input weights are fixed before splitting by any rational denominator. Fourier orthogonality gives $`NH^2`$ times the integral of the product of the three factors.

## 3. Arcs and the main term

Take the rational arcs $`\theta=b/q+u/(NH^2)`$ with $`(b,q)=1`$ and $`q,|u|\le P^{100}`$. They are disjoint by rational spacing since $`N\ge P^{10^6}`$. For each factor put $`u'=hu/(QH)`$ and $`\eta=\kappa/1000`$. On $`|u'|\le H^\eta`$ call the terms with $`q\mid v`$ central. There are no central terms elsewhere. If $`\mu_k`$ is the number of labels in this role divisible by $`k`$, divided by $`N`$, then

```math
\mu_k\ll\min\{\mu,h/k,(hH^{-\kappa}/k)^{1/4}\},\qquad
  \sup_{k\le P^{100}} k\mu_k^2\ll hH^{-\kappa/3},\qquad
\sum_{d:\,kd\le P^{100}}\mu_{kd}\lesssim\mu_k.
```

These follow by counting integers, Cauchy on sums and the divisor deletion.

The [minor-arc estimate](minor.md) and the [projected cubic and mixed square](rational.md) save a fixed power relative to $`\mu`$. For the constant projection of the noncentral terms near zero, use the three displayed physical bounds in [the constant projection argument](../speed-energy/scales.md#1-the-constant-projection) with the duration factor $`H/h`$ as in [the different-scale calculation](../speed-energy/range.md). This proves the estimates (3) and (5) of that calculation. Hölder and Cauchy now control products with at most one central factor.

For two or three central factors and the continuum integral, apply [the remaining argument across scales](../speed-energy/range.md#5-the-two-central-factors). In particular $`Q_1\gg H/h_2`$ follows from the equation itself on either the discrete or continuous plane. Pieces failing this bound vanish by orthogonality before the arc decomposition. With two central factors the estimate uses cancellation on summing over the unit numerators. The principal interval at $`q=1`$ with $`|u|\le H^\eta\min_i(Q_iH/h_i)`$ lies inside $`|u|\le P^{100}`$ since $`h_1=H`$.

The errors per $`g`$ are $`O(\mu H^{-\gamma})`$ for some $`\gamma>0`$ depending on the fixed parameters and tests. The dyadic choices cost only logarithms, $`\sum_{g\le P}\mu\lesssim1`$ and $`H^{-\gamma}\le P^{-\kappa\gamma/8}`$. Thus these errors sum to $`o(1)`$. Averaging the bits and taking the fixed tensor approximation error to zero gives (1) by [the summation argument](../speed-energy/range.md#7-summation-and-conclusion). On any further sublist the original mass bounds are still valid upper bounds.

## 4. Contradiction for an almost-cover

The [two-displacement estimate](../short-relations/moments.md#4-two-displacements) applies by (2). We detail how to check its marked pair input directly in the present range. On the pairs outside (2), $`P^{\kappa/8}<R\le P`$, so $`j=\lfloor\log_2 R\rfloor`$ is comparable to $`\log P`$ for fixed $`\kappa`$. With $`y=j^2`$, the deletions give

```math
\sum_{\substack{p>y\\p\mid vw}}\frac1p
  \le 2/P+o(\log P)/y=o(1/\log P).
```

Thus these pairs meet the large-prime condition of the [elementary prefix estimate (7)](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers). This calculation applies to both the retained and complementary gcd marks, uniformly over prefix scales between $`R`$ and $`\operatorname{lcm}(v,w)`$.

For clarity, put $`a\ge b`$ for the two interval lengths, $`l=\operatorname{lcm}(v,w)`$ and use a shift uniform on $`[s,(1+\theta)s]`$, $`0<s\le2/N`$, $`0<\theta<1`$. When $`a\ge s`$, the overlap tests for the common, departing and arriving pieces have support $`O(a)`$ and supremum and variation $`O(b)`$. Use prefix scale $`3al`$ on each sign of the displacement, since $`al=2R`$. When $`a<s`$, the common piece is empty. Equal pieces use the ordinary overlap. For opposite pieces the averaged overlap has support $`O(s)`$ and supremum and variation $`O(ab/(\theta s))`$, so use prefix scale $`3sl`$. Both scales are at most $`l`$ for large $`N`$. These are the [two-time kernel estimates](../short-relations/moments.md#1-two-nearby-times). Partial summation costs $`o_\theta(N^{-2})`$ per good pair since $`\gcd(v,w)\,l\,a b=4/N^2`$. For the pairs in (2), including equal labels, the nonzero grid count gives $`O_\theta(N^{-2})`$ per pair, negligible in total.

If $`p_N(V)\to0`$, deleting $`o(N)`$ speeds preserves that limit by the union bound. The two-displacement estimate then gives a lower bound $`(2|V'|/N)^3+1/80-o(1)`$ for the same raw triple moment on the pruned list, contradicting (1). Failure of Theorem 1 for fixed $`\kappa`$ would give such a sequence by letting $`P_\kappa\to\infty`$ and $`\delta_\kappa\to0`$. This completes the proof.

## Finite checks

Run both scripts from this directory with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
python3 -IB check_ratios.py
```

[The first script](check.py) checks 6,000 translated paths, 2,757 inverse-branch iterations, 10,100 path-length comparisons, 29,331 exponent comparisons for the projected cubic and 238,140 mixed-square coefficient comparisons. [The second script](check_ratios.py) checks the counting identity for coefficient ratios, finite progression examples, the exact energy of a union of blocks and weighted energy identities. The limiting assertions require the proofs above and in the linked chapters.
