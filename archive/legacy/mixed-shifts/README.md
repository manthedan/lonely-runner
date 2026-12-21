# Translated progressions and observations at several times

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Let $`V`$ consist of at most $`N`$ distinct positive integer speeds. Write $`p_N(V)`$ for the probability that uniform time $`t`$ on the circle satisfies $`\|vt\|>1/N`$ for every $`v\in V`$, where $`\|\cdot\|`$ denotes distance to an integer. An almost cover has $`p_N(V)\to0`$.

**[Translated progressions](affine.md#1-arithmetic-progressions).** Fix $`k\ge1`$ and $`C>0`$. There are $`\delta,\eta>0`$ and $`D<\infty`$ depending only on $`k,C`$ with the following property for all sufficiently large $`N`$. Suppose $`p_N(V)<\eta`$ and at least $`(1/2-\delta)N`$ speeds lie in the union of $`k`$ arithmetic progressions

```math
h_i+g_i j,\qquad 1\le j\le CN,
```

with arbitrary integer translates and positive integer steps. Then some given step $`g_i`$ satisfies

```math
\#\{v\in V:v\le DNg_i,\quad g_i/\gcd(g_i,v)\le D\}
  \ge\eta N.
```

In particular a positive fraction lies among the first $`O_{k,C}(N)`$ multiples of a divisor of one of the steps, with bounded quotient. There is no restriction on which sites in the progressions were selected, or on the speeds outside them. The conclusion concerns the full list. It does not assert that this fraction almost covers by itself.

**[Several families and a remainder](families.md).** In a second result the miss events of the families must be approximable by the observations below. Assume a tight family of parts from pairwise noncomparable presentations, and a remainder $`W`$ with negligible intersection with every bounded rational window of each presentation. In an almost cover, either one part of limiting density above $`.51`$ almost covers on its own, or the total lengths of intervals won by $`W`$ in the original list exceed one by an absolute positive amount in lower limit. One additional part of arbitrary multiples of a common divisor is allowed under the conditions given there.

For the first result the main difficulty is to compare the same returns at two times, including when the shift tends rapidly to zero. We prove two conditional first moment theorems permitting arbitrary time shifts of the entire system of lattices, offset points and linear grid marks. The first theorem gives the applications. The second also allows arbitrary selections in a fixed layer of a presentation. The constants from the limiting arguments are qualitative.

## 1. Setup

Use a finite [system of presentations](../grid-companions/companions.md#1-the-system-and-conclusion). At one presentation the horizontal lattice $`B`$ of dimension $`d`$ has covolume $`1/N`$ and a basis tending to zero. Write $`a`$ for the linear form giving integral speeds on $`B`$ and $`h`$ for a row of $`r`$ integral offset speeds. Dimensions are fixed. For any fixed bound on $`|b|+|k|`$, eventually there is no nonzero $`(b,k)\in B\times\mathbb Z^r`$ within the bound with $`a(b)+h k=0`$. Between presentations require noncomparability on every subsequence as in [the relative Haar law](../relative-lattices/mixing.md#1-the-relative-haar-law). There is no height restriction.

Take $`t`$ uniform modulo $`N!`$. At time $`t`$ the ordinary observation is the extended lattice with columns

```math
\left(b,\ N((a(b)+h k)t+n),\ k\right),
  \qquad b\in B,\quad n\in\mathbb Z,\quad k\in\mathbb Z^r,
```

including the original coordinates modulo every fixed level. In dimension one designate the linear grid in each factor for arbitrary bounded marks on the original horizontal index of its zero-layer columns. Trivial marks are allowed. Use any fixed finite number of such marks in local charts as in [grid independence](../grid-independence/rational.md#1-the-limits).

Observe these data at $`t`$ and, separately in each factor, at finitely many further times $`t+\tau_{i,j,N}`$ with arbitrary real shifts varying with $`N`$. Within each factor always start from the same presentation. Write $`\mathcal T`$ for the entire family including the original time and its marks. The assertions on all fixed levels and countable families follow by testing finite cylinders.

The original ordinary observations alone are denoted by $`Z`$. Let $`Z_0`$ omit from $`Z`$ the one-dimensional factors with no offsets. Optionally retain any bounded weight data $`\Omega_N`$ measurable in $`Gt\bmod1`$ for a positive integer $`G`$ with $`G/\gcd(G,g)\to\infty`$ in **every** factor, where $`a(B)=g\mathbb Z`$. We write $`\Omega`$ for the optional data in a joint weak limit.

## 2. First moments

In each of the following statements use any joint limiting law, with $`X`$ the limiting count.

* **Outside counts.** Use [the outside count](../grid-companions/external.md#1-conditional-first-moment) of a list $`W`$ of at most $`N`$ distinct speeds, retaining only least-speed centers in a fixed containing list before taking any prescribed scaled intervals $`I_v\subseteq[-K,K]`$, for fixed $`K`$. At a retained center $`n/v`$ test $`N(vt-n)\in I_v`$. For each one-dimensional step $`g`$ assume

```math
\#\{v\in W:v\le CNg,\ g/\gcd(g,v)\le C\}=o_C(N)
  \qquad(C>0\ \text{fixed}).
```

Then

```math
\mathbb E[X\mid\mathcal T,\Omega]
  =\mathbb E[X\mid Z_0,\Omega]. \tag{1}
```

When all horizontal dimensions are at least two, $`W`$ is unrestricted and $`Z_0=Z`$.

* **Progression counts.** Use [the raw selected count](../grid-companions/relative.md#1-relative-first-moments) in any layer except the zero layer of a one-dimensional factor. The selection in a fixed window can be arbitrary. Fixed rational denominators are allowed. Then

```math
\mathbb E[X\mid\mathcal T,\Omega]
  =\mathbb E[X\mid Z]. \tag{2}
```

The right side is the [ordinary profile formula](../progressions/incidence.md#1-conditional-counts).

In each case the assertion at the original time alone is the cited theorem. We prove a reduction from arbitrary shifts to that case. No shift separation is assumed and the observation tests at different shifts may be strongly dependent.

## 3. Proof map

* [Laws](laws.md) groups the shifts according to the linear lattices, and gives a Haar law in the presence of additional fixed vertical translations of the offsets. In horizontal dimension one such a translation can instead be read using two horizontal marks.
* [Time classes](classes.md) uses primes to remove all groups which separate from the original linear presentation. This part uses only the unweighted observation laws.
* [Vertical offsets](vertical.md) removes the additional constant offsets in dimension at least two. A nonzero frequency in such an offset can survive the prime average only at an exceptionally short horizontal vector in the dual. The exceptional cost is small even on the incidence measure of a counted point.
* [Rational overlap](consequences.md) removes the whole ordinary system from the outside mean under relative sparsity. Without any sparsity assumption it isolates the original data and certain marked observations of the one-dimensional factors. An example shows how a translate can change the conditional mean even if it moves the linear lattice by a vanishing shear.
* [Translated progressions](affine.md) uses short lattice vectors to make bounded nonzero layers unlikely to hit. A comparison at two times rules out equality at the half threshold.
* [Several families](families.md) applies the same first moment formula at two times to a different set of misses. Here the [two-time comparison](../grid-remainder/comparison.md#2-two-times) gives an absolute gain.

## 4. Finite checks

The proofs are independent of the script. Run the [exact checks](check_shifts.py) with Python 3.10 or later.

```sh
python3 -IB check_shifts.py
```

The script tests 13,125 level transports, 14,100 changes of offset representatives, 40,176 readings of vertical translations by marked columns, and the prime character calculation on 4,913 pairs of lines and frequencies. It also checks 256 simultaneous lift distributions and 6,400 pairs of phase classes.
