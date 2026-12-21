# Sparse hits relative to a periodic weight and affine lattices

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

A sparse count can retain its mean against two observations together. One is a weight periodic under a rational shift, with a bound on how fast it varies. The other records returns in fixed-rank progressions with arbitrary offsets. The two observations may be strongly dependent. In particular a progression can have its entire linear part visible to the weight and its offsets invisible to it.

We prove this by comparing two times which the weight almost identifies. Their sparse counts have a product first moment even after observing the associated lattices. A short vector in a random lattice gives a way of excluding the extra points that could obstruct this identity.

## 1. The projection result

Use $`N\to\infty`$ and uniform time $`t`$ modulo $`N!`$. Take at most $`N`$ distinct positive integer speeds in a set $`W`$ with additive energy

```math
E(W)=\#\{(x,y,z,w)\in W^4:x+y=z+w\}=o(N^3).
```

Elect the smallest speed at each rational center $`n/v`$ within $`W`$ or a fixed containing list. Subsequent restrictions may keep the same masks. Write $`Z(t)`$ for the count of elected hits with $`N(vt-n)\in I_v`$, with a deterministic interval $`I_v\subset[-K,K]`$ per speed, $`K`$ fixed. Write $`\mu_N=\mathbb E Z`$.

Take $`d=d_N`$ a positive integer and $`B=B_N\ge1`$. Let $`\Omega_N`$ be measurable, of absolute value at most one and period $`1/d`$, with

```math
\|\Omega_N(\cdot+u)-\Omega_N\|_1=o(1)
  \quad\text{whenever }NB|u|\to0. \tag{1}
```

A piecewise constant weight with $`O(NB)`$ boundaries per unit interval suffices. For a set of speeds $`S`$ define

```math
\omega_d(S)=\sup_{A>0}\Pr_{j\bmod d}
  \left(\exists v\in S\cap(A,2A]:\frac{d}{\gcd(d,v)}\mid j\right).
```

Use finitely many [progression presentations](../progressions/bases.md#1-presentations), pairwise noncomparable on every further subsequence. Include their ordinary frame observations with all offsets and any fixed principal levels. One may include the [nilpotent coefficient observations](../nil-marks/coefficients.md#2-the-observation) with the independent scalar hypothesis there. Denote these observations by $`\mathcal L_N(t)`$, and use any fixed bounded continuous test $`H`$. The precise setup is recalled in [the shift construction](shifts.md#1-the-internal-observation).

**Theorem 1.** Suppose $`W`$ is the union of a set $`S`$ with $`\omega_d(S)\to0`$ and a set of speeds with $`v/B\to\infty`$ uniformly. Then

```math
\mathbb E\big[(Z(t)-\mu_N)\Omega_N(t)H(\mathcal L_N(t))\big]=o(1).
\tag{2}
```

There is no bound on the heights, the modulus, the progression steps or the offsets. In the pure divisibility case $`W=S`$ one may omit (1) entirely, taking $`B`$ sufficiently large by continuity of translation in $`L^1`$. In particular

```math
\left\|\mathbb E[(Z-\mu_N)H(\mathcal L_N)\mid dt\bmod1]\right\|_2=o(1).
\tag{3}
```

Indeed tests against all bounded weights give this in $`L^1`$. The squares are uniformly integrable by the [two-count theorem](../slope-colors/README.md#1-statement) and conditional Jensen, or by truncating the count in $`L^2`$ first. This gives (3). If $`H`$ has only a Haar-null set of discontinuities, the same results hold by bounded approximation.

The main step is more general. On suitable subsequences denote by $`P H`$ the Haar conditional mean on the [internal part](shifts.md#1-the-internal-observation) of the observations.

**Theorem 2.** Without any condition on the divisibility or size of the labels of $`W`$, one has

```math
\mathbb E\big[Z(t)\Omega_N(t)(H-PH)(\mathcal L_N(t))\big]=o(1).
\tag{4}
```

This also holds with $`Z`$ replaced by one. For bounded continuous tests take the version of the conditional mean given by integration over the fibers, including the independent omitted factors. This version is continuous by local trivialization and bounded convergence. We use approximation in the limiting Haar law as explained in [the proof](conclusion.md#1-removing-the-free-observations).

## 2. An almost-cover consequence

For a set $`V`$ of at most $`N`$ distinct positive integer speeds put

```math
p_N(V)=\Pr_{t\bmod1}(\|vt\|>1/N\ \text{for all }v\in V),
  \qquad g[L]=\{gj:j\in\mathbb Z,\ 1\le j\le L\}.
```

Use $`\|\cdot\|`$ for distance to the nearest integer. Call $`G`$ tight in translated progressions if for every $`\delta>0`$, eventually all but $`\delta N`$ of its labels lie on at most $`C`$ progressions $`h+a[CN]`$, with $`C`$ fixed depending on $`\delta`$. Steps are positive integers and offsets are arbitrary integers.

**Theorem 3.** There is an absolute $`\eta>0`$ with the following property. Let $`p_N(V)\to0`$ and suppose $`V=G\sqcup W\sqcup R`$, where

* $`G`$ is tight in translated progressions,
* $`E(W)=o(N^3)`$ and $`W`$ lies on at most three grids $`d_i[N^{4/3+\eta}]`$ with arbitrary steps,
* $`|R|\le\eta N`$.

Then for every prescribed $`H_N\to\infty`$,

```math
\min_{g\ge1}p_N\big((G\cup R)\cap g[N H_N]\big)\to0.
```

If $`R`$ is also sparse then $`p_N(G)\to0`$. This removes the separation condition at the longer scale in [the translated three-grid theorem](../affine-gaps/README.md#1-theorems). The application uses the weight for an inside event on one grid and the affine observations for the translated progressions. Arbitrary selection masks on those progressions require a separate reduction.

## 3. Proof and checks

1. [Shifts and observations](shifts.md) chooses a divisor with boundedly many prime factors and a small real shift. A shift preserves the internal observations. Two independent shifts give independent samples of the other coordinates conditional on the internal ones.
2. [Two sparse counts](counts.md) establishes the marginal estimates and states the product identity needed for (4).
3. [Prime averaging](lift.md) transfers the shifted pair to two narrower tests, keeping a common distribution of shifts across the primes.
4. [A short-vector test](cusp.md) excludes points in bounded windows at the narrowed scale and finishes the product identity.
5. [Projection and the application](conclusion.md) proves the three theorems.

Run the [finite checks](check.py) with assertions enabled on Python 3.10 or later.

```sh
python3 -IB check.py
```

These test the arithmetic of the shifts, the counting of lifts and the short-vector comparison. The limiting assertions are mathematical arguments.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
