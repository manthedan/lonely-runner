# A sparse winning count and an arbitrary mark at one lattice point

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

The lattice associated to an arithmetic progression records its hits at a random time. We prove a first moment formula that allows **arbitrary selection of a distinguished point** in this lattice. The other count comes from a sparse list of speeds and retains only the intervals winning at their rational centers. We also give a necessary condition on short multiples in any almost cover built from one centered progression and a sparse list of winning mass at most one.

## 1. The first moment formula

Let $`B`$ be an oriented basis matrix in dimension $`d`$ of determinant $`1/N`$, with columns tending to zero. Let $`a`$ be a nonzero real linear functional with $`aB`$ integral. In a centered presentation with $`d\ge2`$ the lattice has columns indexed by $`(j,n)\in\mathbb Z^d\times\mathbb Z`$ and physical points

```math
(Bj,N((aBj)t+n)).
```

Assume the shortest nonzero relation $`aBj=0`$ in the scaled coordinates $`Bj`$ tends to infinity. We may instead use one offset $`h`$ and observe a fixed nonzero integral layer, allowing also $`d=1`$, as in [the precise setup](setup.md#1-presentations).

Use uniform time and a bounded continuous test $`F`$ of this lattice and one of its primitive points, supported in compact ranges of both the lattice and the point. Fixed congruence data may also be retained. For arbitrary weights $`0\le f_N(j)\le1`$ on the original indices put

```math
X_N(t)=\sum_{\text{primitive points}} f_N(j)F.
```

There is no bound on the complexity of $`f_N`$. The same mark can, for example, test simultaneous membership of any fixed finite list of multiples of $`j`$ in arbitrary subsets of the index lattice.

Take a set $`W`$ of at most $`N`$ distinct positive integers. Assume it has $`o(N^3)`$ ordered solutions of $`w_1+w_2=w_3+w_4`$. For $`w\in W`$ count a hit at $`t`$ when $`\|wt\|\le1/N`$ and $`w`$ is the least speed at the corresponding rational center. This election can use a larger list containing $`W`$. Let $`A(t)`$ denote the number of these winning hits.

**Theorem 1.** With no growth bound on any speed,

```math
\mathbb E[A X_N]=\mathbb E A\,\mathbb E X_N+o(1)
```

uniformly over the marks. We can also clip the winning intervals at each speed to deterministic subintervals. No covering hypothesis is used.

The unmarked first moment is due to [Progressions](../progressions/external.md) with [the affine extension in dimension one](../polynomial-marks/plane.md). Arbitrary marks were allowed in [the ordinary incidence mean](../progressions/incidence.md). The new assertion concerns the **product** with the sparse count. It does not permit arbitrary marks at several independently chosen points in that product.

## 2. A consequence for short multiples

Suppose $`V=S\sqcup W`$ is a list of at most $`N`$ distinct positive integers with $`W`$ as above. Use the winners in the full list. Assume that

```math
\Pr_t(\|vt\|>1/N\text{ for all }v\in V)\to0,
  \qquad\sup_{g\ge1}|V\cap g[CN]|=o_C(N)
  \quad\text{for each fixed }C,
```

where $`g[CN]`$ denotes the first $`\lfloor CN\rfloor`$ positive multiples of $`g`$. Take a centered presentation as in §1. Assume

```math
S=\{aBj:j\in I_N\},\qquad
I_N\subset\{j\in\mathbb Z^d: |Bj|\le K,\ aBj>0\}
```

for some fixed $`K>0`$, using the Euclidean norm. No selection rule is imposed on $`I_N`$.

**Theorem 2.** On any sequence with $`\mathbb E A\to\mu\le1`$, for every fixed integer $`L\ge1`$ and $`R>0`$ with

```math
K+LR<(L+1)^{1/d},
```

all but $`o(N)`$ indices $`0<|Bj|\le R`$ have $`cj\in I_N`$ for some signed integer $`c`$ with $`1\le|c|\le L`$.

For example, if the selection leaves a fixed neighborhood of the origin empty, this forces $`\liminf_N\mathbb E A>1`$ and hence $`\liminf_N |W|/N>1/2`$. Indeed choose $`L`$ sufficiently large and then $`R`$ sufficiently small that the displayed inequality holds and $`L R`$ stays inside the omitted neighborhood. There are asymptotically $`N`$ times the volume of the radius-$`R`$ ball many indices in that ball.

The condition is necessary. This argument leaves open whether selections satisfying the short multiple conditions can form an almost cover with such a sparse part.

## 3. Proofs and checks

* [The setup](setup.md) gives the precise mixed moment and the pair estimate for marks and prescribed congruences.
* [A simultaneous prime lift](pullback.md) uses time multiplication by $`p`$ for both hits. After averaging over the common prime power the relevant test is divisibility of a single normalized displacement.
* [Mixing at the marked point](mixing.md) treats the factor $`p`$ in that average by a high moment estimate on dyadic prime blocks and proves Theorem 1.
* [Short multiples](rays.md) finds a lattice window where all possible hits lie on one line. The first moment and a two-time replacement argument then give Theorem 2.

Run the [Python checks](check_incidence.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_incidence.py
```

They test 4,005 prime lifts including 2,209 with common prime powers and 31,128 translations, 14,364 lattice window exclusions, 500 totient expansions and the block exponents in 999 dimensions. The limiting arguments are proved separately.
