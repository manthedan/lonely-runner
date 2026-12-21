# Conditional pair counts with nilmanifold marks

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Two winning hits from a low-energy list have the expected limiting mean even after conditioning on lattice data with polynomial and nested floor tests. We use an upper bound on triples with one sparse input. The additional issue with two hits is that a large common prime power of their speeds can prevent a simultaneous lift under multiplication of time by a prime. A rational shift then removes part of the observed data.

## 1. The result

Let $`W\subset[1,N^C]`$ consist of at most $`N`$ distinct positive integers, with fixed $`C`$ and $`E_+(W)=o(N^3)`$, where the energy counts solutions of $`x+y=z+w`$ in $`W^4`$. Suppose for some $`\eta_N\downarrow0`$,

```math
\#\{(v,w)\in W^2:\max(v,w)/\gcd(v,w)<N^{\beta-\eta_N}\}=o(N^2)
```

with $`\beta=2.71397957871768\ldots`$ as in [Compatible branches](../branches/README.md#1-a-bound-for-weighted-triples). At each rational center $`n/v`$ modulo one keep only the least speed having this center, in $`W`$ or in a prescribed containing list. Use the same election for all subsequent restrictions. Let $`\omega_v`$ be the fraction kept at $`v`$.

For two families of intervals $`I_v,J_v\subset[-K,K]`$ with $`K`$ fixed, allowing empty intervals, consider the count $`Y`$ of ordered pairs of **distinct** winning hits for which the first scaled error $`N(vt-n)`$ belongs to $`I_v`$ and the second belongs to $`J_w`$. Write

```math
\mu_I=\frac1N\sum_{v\in W}\omega_v |I_v|,
  \qquad
\mu_J=\frac1N\sum_{v\in W}\omega_v |J_v|.
```

Time is uniform, taken modulo $`N!`$ so all fixed levels of the observations are defined for large $`N`$.

Take the [presentations with polynomially bounded windows](../joint-moments/triples.md#3-an-additional-lattice-window) and [joint observations](../joint-moments/prime.md) for a fixed finite system of pairwise noncomparable bases. The horizontal dimensions may be one, and fixed numbers of offsets are allowed. In each presentation we may also observe finitely many [nilmanifold marks](../nil-marks/prime.md) at every column, including rational columns of any fixed denominators. These include arbitrary bounded-degree polynomial phases and [the stated class of nested floor tests](../nil-marks/floors.md). Denote the observation including these marks by $`Z`$.

**Theorem.** In every joint weak limit with convergent means,

```math
\mathbb E[Y\mid Z]=\lim\mu_I\mu_J.
```

Here the pair counts are uniformly integrable. The same conclusion holds for a countable family when the hypotheses hold on each finite subsystem. No coverage assumption is used.

For example if $`I_v=J_v=[-1,1]`$ and $`A`$ counts the winning hits, then $`Y=A(A-1)`$. Combined with the [conditional first moment](../nil-marks/prime.md), both the limiting conditional mean and the limiting conditional variance of $`A`$ equal its ordinary limiting mean. This does not determine the full conditional law.

## 2. Proof

The [first moment argument for marks](../nil-marks/prime.md) supplies the coefficient groups, prime lifts and a bound for the prime mean of a nontrivial central Fourier mode. To use these for the second moment we prove a [shift lemma](shifts.md). The [assembly](pairs.md) treats primes at which the two labels have a large common divisor by the shift lemma and the others by simultaneous lifting.

## 3. Finite checks

The [orientation tests](check_orientations.py) check the distribution of primitive rows and columns, the offset phase sums and examples in the Heisenberg group. The [dual calculations](check_shears.py) check the polynomial substitutions and the central period argument. They concern finite identities. Run the scripts with assertions enabled.

```sh
python3 -IB check_orientations.py
python3 -IB check_shears.py
```
