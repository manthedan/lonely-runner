# Parallel classes of prime-index lattices and a single grid below exponent 11/8

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

The main estimate counts incidences of primitive vectors with lattices of prime index. Its application concerns sets of speeds that cover almost all times. Under a pair-height hypothesis the speeds on a single short grid already cover almost all times.

## 1. Incidences

Allow uniform factors $`P^{o(1)}`$ in $`\lesssim,\gtrsim,\asymp_*`$ as $`P\to\infty`$. Take a planar lattice $`\Lambda`$ and a centered parallelogram of area $`V`$. Let $`Y`$ consist of primitive vectors of $`\Lambda`$ in this parallelogram with no two proportional. Let $`\mathcal L`$ consist of distinct sublattices of $`\Lambda`$ with prime indices $`p\asymp_*P`$. Many members may have the same index.

**Theorem 1.** Suppose

```math
J\ge1,\qquad 0<\tau\le\omega<2/3,\qquad
V/\det\Lambda\lesssim P^{1+\omega},\qquad
|Y|\lesssim P^{2\tau},\qquad |\mathcal L|\lesssim P^J.
```

Then one cannot have

```math
\sum_{L\in\mathcal L}|Y\cap L|\gtrsim P^{J+\tau}.
```

The [previous estimate](../dual-triples/README.md#1-incidences) applies up to $`\omega<5/8`$. We make three changes.

1. In [the progression count](smoothing.md) retain the actual third point and give the first two points independent auxiliary lattices. Expanding the two lattice conditions in the step leads to an average over solutions of $`b\theta=r\xi`$ on a torus. Averaging over both integers gives a power saving on nonconstant frequencies.
2. In [the family selection](family.md) group lattices that have the same unusually short vector. A large contribution from pairs in different classes yields a new incidence problem in a smaller square. One choice of square controls this contribution to the second moment.
3. For [a single class](stars.md) with many prime indices, a planar incidence bound limits the concentration on parallel lines. For a class at one prime, a centered fourth moment of multiplicative characters controls the possible residues. These give the other moment bounds required by the progression count.

## 2. Applications

**Theorem 2.** The [multiplier theorem and its two applications](../anchor-determinants/README.md#1-results) hold for every fixed $`4/11<\alpha<3/8`$. In particular let $`V`$ consist of at most $`N`$ distinct positive integers in $`[1,N^{1+\alpha}]`$ and have at most $`N^{3-\kappa}`$ solutions of $`a+b=c+d`$ in $`V`$, with $`\kappa>0`$ fixed. For uniform time $`t\bmod1`$ count hits $`|vt-n|\le1/N`$ with $`v\in V`$ and $`n\in\mathbb Z`$. The expected number of ordered triples of hits at three distinct centers $`n/v\bmod1`$ equals $`(2|V|/N)^3+o(1)`$, and the probability of no hit stays bounded below.

The single-grid theorem there holds for every fixed $`s<11/8`$. Explicitly, take any $`V`$ of at most $`N`$ distinct positive integers and write

```math
p_N(W)=\Pr\{\|vt\|>1/N\text{ for every }v\in W\},
```

using distance to the nearest integer. Suppose $`p_N(V)\to0`$ and only $`o(N^3)`$ triples in $`V`$ have all three pair heights $`\max(v,w)/\gcd(v,w)`$ above $`N^s`$. Then for every $`H_N\to\infty`$,

```math
\min_{g\in\mathbb Z_{>0}}p_N\big(V\cap\{gj:j\in\mathbb Z,\ 1\le j\le NH_N\}\big)
  \longrightarrow 0.
```

This includes $`\max V/\gcd V\le N^s`$. See [the proof of Theorem 2](application.md). The unrestricted single-grid question and the exact Lonely Runner conjecture remain open.

## 3. Checks

Run the finite checks with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check_smoothing.py
python3 -IB check_stars.py
~~~

The [averaging tests](check_smoothing.py) check 5,400 character sums over offsets, including 720 trivial characters. They count 640 repeated frequency pairs and 2,736 transfers with noncoprime coefficients. The folding calculation uses 135,240 lifts with 35,075 ties and maximum multiplicity three. Of 91,560 pairs in four lattice boxes, 20,119 have nonempty intersections away from zero and 5,251 have a nonprimitive shortest common vector. The 17,758 pairs in different classes with nonempty intersections give a directed count of 39,320 signed representatives and 142,064 scale checks.

The [class tests](check_stars.py) check 1,132 interval lengths in prime fields with 65,240 lattice discrepancies. They cover 42,768 phase lifts and 1,380 pairs of strips, including 626 positive and 662 negative covariances. The phases use floating-point arithmetic. Rational comparisons use 117 graph cases, 2,345 scale cases and 9,051 class cases. These checks illustrate finite steps in the proofs and do not certify the limiting arguments.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
