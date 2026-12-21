# Dense triples with short relations force a progression of linear size

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

## 1. Integer labels

Take at most $`N`$ distinct positive integers $`V`$ with no bound on their size. Suppose for some fixed $`\delta>0`$ every two distinct labels satisfy

```math
\max(x,y)/(x,y)>N^{1+\delta}.
```

Here parentheses denote the gcd. Fix $`\delta'>0`$ and $`C>0`$.

**Theorem 1.** Designate any $`\gg N^3`$ ordered triples of distinct labels with

```math
\max(x,y,z)/(x,y,z)\ge N^{2+\delta'},\qquad
ax+by+cz=0,\qquad 0<\max(|a|,|b|,|c|)\le CN
```

for integers $`a,b,c`$ depending on the triple. There are positive integers $`I,J,u,v`$ such that

```math
\mathcal P=\{iu+jv:\ i,j\in\mathbb Z,\ |i|\le I,\ |j|\le J\},
  \qquad IJ\asymp N,
```

contains all three entries of $`\gg N^3`$ designated triples. Its parametrization is still injective after replacing both bounds by $`N^{1+\delta'/2}`$ times their original values.

In particular, if even one position uses a list of additive energy $`o(N^3)`$, there can be only $`o(N^3)`$ such triples. Indeed $`\gg N`$ labels in that position would have only $`O(N)`$ distinct pair sums.

The [dense relation theorem](../dense-planes/README.md) gives subpower losses in the size and the fraction captured. Here the precise linear height bound and positive density give constant factors in both. We use the pair height hypothesis on the whole list, including pairs not participating in the selected triples. For why some such hypothesis matters with unbounded labels, see [the reciprocal example](../dense-planes/divided.md#5-why-the-divisors-can-be-necessary).

## 2. A rational plane theorem

Take at most $`N`$ nonzero vectors $`x=t_xu_x`$ with $`t_x>0`$ rational, $`u_x\in\mathbb Z^2`$ primitive in pairwise distinct projective directions. Suppose some $`S\in\mathrm{SL}_2(\mathbb R)`$ satisfies

```math
\max_x\|S u_x\|^2\le N^{1+o(1)}.
```

**Theorem 2.** Suppose $`\gg N^3`$ designated ordered triples of distinct such vectors have an integral relation of height at most $`CN`$ for fixed $`C`$. Then $`\gg N^3`$ designated triples lie entirely in a single lattice and in a single origin-centered ellipse of area $`O(N)`$ times the lattice covolume.

There is no size assumption on the rational scalars. Both the lattice and the ellipse may depend on the configuration.

* [Packing and entropy](packing.md) bounds the sum of the depth contributions of frequent residue classes at all primes together with real directions. The leading constant tends to one. We use a separate estimate with a larger constant to pay for rare triple agreements.
* [Balancing directions](balance.md) chooses a basis and real matrix so no deep class contains too much mass.
* [The minor identity](minors.md) proves Theorem 2. Frequent cells give a strict saving on a subset where each cut crosses many triples. Rare pairs can be charged to the fluctuations of the local scalar sizes.
* [The transfer](labels.md) deduces Theorem 1 using the [arbitrary-height theorem](../dense-planes/divided.md) and [proper box overlaps](../critical-triples/overlap.md).

The theorems count triples of labels. They do not count repeated multiples of one primitive normal.

## 3. Checks

Run with Python 3.10 or newer and assertions enabled.

```sh
python3 -IB check_cells.py
python3 -IB check_minors.py
```

The [cell check](check_cells.py) tests primitive changes of basis and the determinant counts on rational slope intervals. The [minor check](check_minors.py) uses rational triples to test the height identity (10), and checks (11) on finite arrays. The entropy estimates and limiting arguments need mathematical review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
