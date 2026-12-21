# Gowers uniformity of grid events on tori and cyclic fibers

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Let $`S_N\subseteq\{1,\ldots,\lfloor C N\rfloor\}`$ be arbitrary for fixed $`C`$. At uniform time on $`\mathbb T=\mathbb R/\mathbb Z`$ let

```math
B_N(t)=\mathbf1_{\{\|jt\|>1/N\ \forall j\in S_N\}},
  \qquad b_N=\int_{\mathbb T} B_N,
```

where $`\|\cdot\|`$ is distance to the nearest integer. For every fixed $`r\ge1`$ we prove

```math
\|B_N-b_N\|_{U^r(\mathbb T)}\to0.
```

There is also uniformity on the fibers of multiplication by **any** integers $`D=D_N\to\infty`$. With $`x`$ uniform on $`\mathbb T`$,

```math
\mathbb E_x\Big\|n\mapsto B_N(x+n/D)-b_N
\Big\|_{U^r(\mathbb Z/D\mathbb Z)}^{2^r}\to0.
```

For instance fix $`\epsilon>0`$. After seeing the fiber one may choose any arithmetic progression of at least $`\epsilon D`$ distinct residues and ask for its avoidance frequency. The largest absolute discrepancy from $`b_N`$ over all such choices tends to zero in mean. This extends to all subsets of the same density cut out by a fixed number of polynomial congruence or arc tests of bounded degree.

## 1. The general result

Let $`G=\mathbb T^d`$ with arbitrary, possibly varying, dimension. Allow any Boolean combination $`B_N`$ of a fixed finite number of events

```math
\{\exists j\in S_i:\ \|j(u_i x+\alpha_i)\|\le1/N\},
  \qquad S_i\subseteq[1,C_i N]\cap\mathbb N.
```

Here $`x`$ is uniform on $`G`$, the $`u_i`$ are arbitrary nonzero integral rows and the $`\alpha_i`$ arbitrary real phases. All data except the number of events and the $`C_i`$ may vary with $`N`$. In particular the rows may repeat.

**Theorem.** For any closed subgroup $`K\le G`$ with $`|u_i K|\to\infty`$ at every observed row, the centered expression satisfies

```math
\mathbb E_x\|B_N(x+\cdot)-\mathbb E B_N
\|_{U^r(K)}^{2^r}\to0
  \qquad(r\ge1\text{ fixed}).
```

Use Haar probability and count a circle image as infinite. Taking $`K=G`$ always works. For $`r=1`$ this says the conditional mean on $`G/K`$ converges in mean square to the global mean. If $`K`$ is the kernel of a list of integral rows then the criterion asks that every $`u_i`$ have growing order modulo the integer span of that list. The single-circle criterion on a subgroup of order $`D`$ is $`D/\gcd(D,u_i)\to\infty`$ for each $`i`$.

The theorem also holds for the full [marked observations](blocks.md#1-phases-and-proportional-rows) with arbitrary horizontal colors in lattice charts and any fixed common principal levels. No convergence of the separate means is required.

## 2. Proofs and applications

1. [Grouping the observations](blocks.md) extends [independence of marked speed grids](../grid-independence/README.md) to products on tori. We first restrict finitely many observables to a carefully chosen circle and then merge commensurate grids with nearby phases.
2. [Uniformity on cosets](uniform.md) proves the theorem by comparing the translates at different cube vertices. It also gives a progression formula with an arbitrary weight of bounded second moment on the starting point. The [shorter proof for one grid](uniform.md#5-a-shorter-route-for-one-grid) needs only fixed rational mixing.
3. [Linear forms and subsets of cyclic fibers](forms.md) proves decorrelation from arbitrary bounded factors in nonparallel directions and the result for dense subsets of fibers. The latter allows the defining polynomials and arcs to depend on the fiber.
4. [A first moment for lists of integral vectors](exterior.md) is an additional application of the restriction to one circle. For the number of hits retained by an arbitrary list of at most $`N`$ integral vectors, we prove conditional first moments at the marked grids assuming only negligible retained mass on certain rational multiples of their rows. This uses [the grid remainder argument](../grid-remainder/moment.md) and its [phase extension](../grid-remainder/shifts.md).

## 3. Finite checks

Run the [diagnostics](check_uniform.py) with Python 3.10 or later.

```sh
python3 -IB check_uniform.py
```

The script checks 324 cube comparisons, 314,720 cyclic progressions, 9,200 finite differences, 23,040 translated subgroup bounds, 239,908 specialized numerator masks and 2,700 column identities. The proofs are independent of these tests.
