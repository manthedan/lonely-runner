# Seeing arbitrary selections in a progression and counting two sparse hits

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We give each index of a generalized progression an arbitrary color. For example, a bit can say whether the corresponding speed belongs to the list. The observation records these colors at **all** lattice points. If the steps and offsets have no relation in the box specified below, this additional information does not change the limiting first and second factorial moments of a sparse count. For the first moment alone we need much less information about the sparse list.

## 1. Setup

Use finitely many [presentations](../progressions/bases.md#1-presentations). In one presentation write $`d\ge1`$ for the horizontal dimension, $`D=d+1`$, $`r\ge0`$ for the number of offsets, $`B`$ for a basis matrix with $`\det B=1/N`$ and shrinking columns, $`a`$ for a real linear form with $`aB`$ integral, and $`h`$ for an integral $`r`$-column. Use reduced bases. Thus $`B`$ has columns of lengths $`1/L_j`$ with $`L_j\to\infty`$, the matrices of unit columns and their inverses are bounded, and $`\prod_j L_j\asymp N`$. The lattice at time $`t`$ has vectors

```math
\big(Bj,N((aBj+h^Tk)t+n),k\big),
  \qquad j\in\mathbb Z^d,\quad n\in\mathbb Z,\quad k\in\mathbb Z^r.
```

Write $`c_{ij}`$ for all the entries of $`(aB,h^T)`$ in factor $`i`$, with $`L_{ij}`$ the corresponding parameters as above, using $`1`$ for offsets. Suppose for each fixed $`C_0`$ and all large $`N`$ that

```math
\sum_{i,j} c_{ij} z_{ij}=0,\qquad
z_{ij}\in\mathbb Z,\quad |z_{ij}|\le C_0 N L_{ij}
  \quad\Longrightarrow\quad z=0. \tag{1}
```

This is the exponent-one condition of [Index colors](../index-colors/README.md). As there, each factor has an arbitrary deterministic coloring of its indices $`(j,k)`$ with values in a fixed compact metrizable space. The colors do not use $`n`$. One may give colors on rational indices too. Let $`\mathcal O`$ denote the joint observation of the lattices with all congruence levels and the colors at all columns in the [moving frame model](../index-colors/observations.md).

Take at most $`N`$ distinct positive integer speeds $`W`$ with additive energy $`o(N^3)`$. At each center keep only the least speed, in $`W`$ or a prescribed list containing it. For intervals $`I_v,J_v\subset[-K,K]`$, $`K`$ fixed, let $`A`$ count the winning hits from $`W`$ with $`N(vt-n)\in I_v`$, and $`Y`$ the ordered pairs of distinct winning hits with the first error in $`I_v`$ and the second in $`J_w`$, as in [Conditional pairs with nilmanifold marks](../marked-pairs/README.md). The elections and interval restrictions are separate. Take uniform time modulo $`N!`$. Write $`\mu_I,\mu_J`$ for the respective single means and take limits of these along the subsequences in use.

## 2. Theorems

**First moment.** In every joint weak limit,

```math
\mathbb E[A\mid\mathcal O]=\lim\mu_I.
```

No size bound on the speeds or steps is needed. In particular at exponent one this removes condition (C) of [the earlier Fourier argument](../index-colors/wide.md).

**Second moment.** Suppose additionally the [hypotheses on pair heights and polynomial speed bounds](../marked-pairs/README.md#1-the-result) hold. Explicitly $`W`$ and each fixed observation window have polynomially bounded speeds, and

```math
\#\{(v,w)\in W^2:\max(v,w)/\gcd(v,w)<N^{\beta-\eta_N}\}=o(N^2)
```

for some $`\eta_N\downarrow0`$, with $`\beta=2.71397957871768\ldots`$ from [Compatible branches](../branches/README.md#1-a-bound-for-weighted-triples). Then in every joint weak limit

```math
\mathbb E[Y\mid\mathcal O]=\lim\mu_I\mu_J.
```

Both assertions extend to countably many factors if the hypotheses hold for each finite subsystem. They do not assert independence of the count from the colors.

## 3. Proof map

* [Frames](frames.md) replaces the observed phases by independent phases for unweighted calculations. In a compact chart the horizontal indices of a frame are then sampled like a box of integer matrices with a primitivity condition.
* [Colors](colors.md) separates a part readable by nilmanifold tests from a remainder. The latter cancels in products if its column is on its own rational line.
* [Rational shifts](shifts.md) show how to discard some of the observations for highly divisible pairs.
* [Prime dilations](primes.md) use a graph of collisions between the rational lines sampled at different primes. This bounds a sixth moment and completes both proofs.

## 4. Finite checks

Run both scripts from this directory with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_columns.py
python3 -IB check_frames.py
```

The [column checks](check_columns.py) test the prime sieve, the change between box and field sums, primitive representatives and collisions of lines at several primes. The [frame checks](check_frames.py) include the unfolding identities, mixed-radix encoding, finite norms, congruences and the sixth-moment count. The limiting estimates use the proofs above.
