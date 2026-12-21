# Marked grids alongside progression observations

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Suppose one knows which points of several speed grids were selected, and observes the full lattices associated with other arithmetic progressions. We prove two conditional first moment formulas in this setting. The formulas allow the selected grid and a translated progression to use the same step. They also allow an additional arbitrary observation on multiples of a common divisor.

## 1. Observations

Use finitely many [progression presentations](../relative-lattices/mixing.md#1-the-relative-haar-law). In one such presentation the point of horizontal coordinate $`b`$ and layer $`k`$ has speed

```math
a(b)+h\cdot k.
```

The horizontal lattice $`B`$ in dimension $`d`$ has covolume $`1/N`$ and a basis tending to zero. The speeds are integral for $`b\in B`$ and $`k\in\mathbb Z^r`$. We exclude nonzero relations of bounded size in these coordinates. All dimensions are fixed, and the presentations must be pairwise noncomparable on every subsequence. There is no height bound on the speed coefficients.

Let $`t`$ be uniform modulo $`N!`$. Write $`Z`$ for all ordinary observations at time $`t`$, namely the extended lattices with columns

```math
(b,N((a(b)+h\cdot k)t+n),k)
```

and original column residues at every fixed level. In horizontal dimension one the linear layer is a grid with step $`g`$, the positive generator of $`a(B)`$. Designate any of these grids and observe arbitrary bounded marks of the original horizontal index at finitely many columns in each local frame chart. Let $`\mathcal B`$ denote the resulting linear observations and marks. The selection sets and marks may vary with $`N`$. In particular one may observe hits and misses on arbitrary subsets of the first $`CN`$ multiples of each designated step, for any fixed $`C`$.

Optionally retain any bounded observation $`\Omega_N`$ of $`Gt\bmod1`$ for a positive integer $`G`$ satisfying

```math
G/\gcd(G,g)\to\infty
```

in **every** factor, defining $`g`$ by $`a(B)=g\mathbb Z`$ also in higher dimensions. For example $`\Omega_N`$ may indicate that an arbitrary list of multiples of $`G`$ has no hit. The condition is unnecessary if no such observation is used.

## 2. Results

All identities refer to any joint weak limit of the observations and counts under discussion. We write $`\Omega`$ for the optional limiting observation.

* [Joint law](companions.md). The marked linear grids have independent laws and are independent of the other factors. Within a designated factor the ordinary offsets have their usual Haar law independently of the marks given the linear observations. The whole family is independent of $`\Omega`$. [Additional shifted grids](companions.md#5-extra-shifted-grids) are allowed under the same phase comparison as in [grid independence](../grid-independence/README.md#2-the-marked-theorem).
* [Selected progression](relative.md). Take any fixed layer outside the designated zero layers. Use arbitrary horizontal selections in a bounded window, including fixed rational denominators as specified there. At each selected speed count the returns in a fixed vertical window around the integers, in the scaled coordinate $`N(vt-n)`$. For this raw count $`X`$,

```math
\mathbb E[X\mid Z,\mathcal B,\Omega]
  =\mathbb E[X\mid Z].
```

The right side is the [ordinary profile formula](../progressions/incidence.md#1-conditional-counts). This holds in particular for a translated layer in a designated factor while observing all the selected linear grid points.

* [Arbitrary outside list](external.md). Take at most $`N`$ distinct speeds $`v`$ in $`W`$. Assume for each designated $`g`$ and fixed $`C`$ that only $`o(N)`$ of these speeds satisfy both $`v\le CNg`$ and $`g/\gcd(g,v)\le C`$. At each rational center retain only the least speed having that center, using a fixed containing list if desired. Count retained hits of $`W`$ in arbitrary deterministic scaled subintervals of $`[-K,K]`$ depending on the speed, for fixed $`K`$. Let $`Z_0`$ be obtained from $`Z`$ by omitting the designated factors having no offsets. For this count $`X`$,

```math
\mathbb E[X\mid Z,\mathcal B,\Omega]
  =\mathbb E[X\mid Z_0,\Omega].
```

The same conclusion holds if the left side also conditions on any finitely many translates of the marked grids. No hypothesis of separation among those translates is needed. The right side can depend on the remaining progressions and the common divisor event.

For example, if all designated factors have no offsets, every event $`E`$ read on those marked grids satisfies

```math
\mathbb E[X1_E\mid Z_0,\Omega]
  =\Pr(E)\,\mathbb E[X\mid Z_0,\Omega]
```

for the outside list. Thus one can test the outside first moment on a grid miss while still observing the other lattices and offsets.

## 3. Proof map

The [joint law](companions.md) combines the doubled observation argument in [relative lattice mixing](../relative-lattices/mixing.md) with the [finite information bound for marked grids](../grid-independence/entropy-shifts.md). The additional offsets affect which parts of the system can be averaged out by rational shifts.

For the [selected progression](relative.md) start with the [relative first moment without grid marks](../relative-lattices/marks.md). Center the marked observations conditionally on the linear lattices. Two different large prime dilations then give small correlation. For a count in the same factor as a marked grid, [the offset calculation](relative.md#4-off-diagonal-terms) recovers one offset from the position and residue of the counted point. The other linear data keep exactly the law used for the correlation estimate.

For the [outside list](external.md) we use the proof of the [grid first moment](../grid-remainder/moment.md). Here the prime calculations include a vector of arbitrary weights evaluated at the transformed times. Its entries can be mutually dependent. The joint law allows the same prime estimates after conditioning on the entire vector. The [argument for translated grids](../grid-remainder/shifts.md) then applies in the mixed system as well.

## 4. Finite checks

The proofs are independent of the script. Run the [exact checks](check_relative.py) with Python 3.10 or later.

```sh
python3 -IB check_relative.py
```

The script verifies 2,808 primitive residue classes, 5,616 finite offset tilings and 345,384 reconstructions at the original time and two prime dilations. It also checks 130,530 prime-lift multiplicities and the associated centered second moments.
