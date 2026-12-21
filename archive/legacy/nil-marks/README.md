# Nested floor tests and a sparse majority in Lonely Runner

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

Suppose the bad intervals almost cover the circle and no short grid captures a positive proportion of the speeds. Split the list into a part selected from progressions by tests that allow nested floor functions and a remainder of small additive energy. We prove that the remainder contributes more than half the speed budget even after discounting intervals lost at shared centers.

This extends [Polynomial tests](../polynomial-marks/README.md). A new ingredient is a first moment theorem for lattice observations with marks in compact nilmanifolds. For example an admissible selection from an arithmetic progression can keep precisely the indices $`j`$ for which

```math
\{\alpha_N j\lfloor\beta_N j\rfloor\}
  \le\{\gamma_N j^2\}.
```

Here $`\{u\}=u-\lfloor u\rfloor`$. Coefficients may vary arbitrarily with $`N`$.

## 1. A sparse majority

Let $`V=S\sqcup W`$ consist of at most $`N`$ distinct positive integers, and let

```math
\begin{aligned}
  p_N(V)&=\Pr_t(\|vt\|>1/N\ \text{for all }v\in V),\\
  E_+(W)&=\#\{(a,b,c,d)\in W^4:a+b=c+d\},
\end{aligned}
```

where $`t`$ is uniform on the circle. At each rational center $`j/v`$ retain only the interval from the smallest speed having that center. It contains the others there. Write $`\omega_v`$ for the fraction of the centers of $`v`$ that it wins in this way in the **full** list $`V`$. Put

```math
M_V(W)=\frac2N\sum_{v\in W}\omega_v,\qquad
g[L]=\{gj:1\le j\le L,\ j\in\mathbb Z\}.
```

**Theorem 1.** Suppose

```math
\begin{gathered}
p_N(V)\to0,\qquad
  \sup_{g\ge1}|V\cap g[CN]|=o_C(N)\quad\text{for every fixed }C,\\
E_+(W)=o(N^3).
\end{gathered}
```

If $`S`$ has the descriptions below, then

```math
\liminf_N M_V(W)>1+\frac1{2500},\qquad
  \liminf_N |W|/N>\frac12+\frac1{5000}.
```

A generalized polynomial here is a finite expression formed from real constants and the input coordinates by addition, multiplication and $`u\mapsto\lfloor u\rfloor`$. The tests may use arbitrary Boolean combinations of strict or weak inequalities between these expressions.

Use the [presentations of Polynomial tests](../polynomial-marks/README.md#polynomial-descriptions). More explicitly, for each $`\eta>0`$, on a further subsequence of every subsequence, approximate $`S`$ to within $`\eta N`$ terms in symmetric difference by the union of finitely many selected sets of positive speeds. Each comes from

```math
(j,k)\in\mathbb Z^d\times\mathbb Z^r,\quad
x=Bj,\quad |x|,|k|\le C,\quad v=a x+h^T k.
```

Here $`d\ge1`$, $`r\ge0`$ and $`C`$ are fixed. The basis matrix $`B`$ has determinant $`1/N`$ and columns tending to zero. The functional $`a`$ is nonzero, the speed formula is integral on the whole index lattice, and the shortest nonzero relation in the scaled coordinates $`(Bj,k)`$ tends to infinity. The horizontal bases are pairwise noncomparable in the sense of [Bases (1)](../progressions/bases.md#1-presentations), also on further subsequences. Within each presentation select the labels passing tests on $`(j,k)`$ of bounded total expression size. All complexity bounds can depend on the tolerance and subsequence.

In particular bounded unions of arithmetic progressions of length $`O(N)`$ with tests of this kind on their original indices are allowed. The changes of coordinates in [the ordinary progression example](../polynomial-marks/README.md#ordinary-arithmetic-progressions) use affine maps and fixed congruence conditions, both available here. The theorem allows arbitrarily large speeds. It still imposes a restriction on the selected part and does not settle the Lonely Runner conjecture.

## 2. A conditional expectation theorem

**Theorem 2.** Consider the linear and affine lattice observations of [Bases](../progressions/bases.md) on any fixed finite family of pairwise noncomparable presentations as above. Allow all principal levels and any finite collection of marks on the original indices of the form

```math
g_N(j,k)\Gamma
```

in fixed compact nilmanifolds equipped with rational Mal'cev bases. The coordinates of $`g_N`$ are ordinary polynomials of bounded degree and arbitrary coefficients. Retain the marks jointly at all lattice points, also allowing rational columns with fixed denominators.

If $`E_+(W)=o(N^3)`$, then in every joint limit the conditional expectation of the count of winning hits of $`W`$ given these observations is the limiting mean of that count. One may use the winners in a containing list and clip the normalized error intervals separately at each speed. See [the exact statement](prime.md#1-statement) and [the clipping argument](prime.md#4-completing-the-first-moment-argument). Neither an almost cover nor the grid assumption of Theorem 1 is needed.

## 3. Proof map

1. [Collecting nilmanifold marks](reduction.md) separates convergent physical terms and rational residues from independent scalar polynomials along rational Lie algebra directions.
2. [A group of polynomial coefficients](coefficients.md) gives a homogeneous space for the remaining observations. The earlier polynomial calculation applies to the abelianization. Brackets recover the entire nilpotent fiber.
3. [The first moment with nilpotent coefficients](prime.md) studies time multiplication by primes. A nontrivial Fourier mode on the last central layer can persist only in a small lattice window. Quotienting by that layer and repeating proves Theorem 2.
4. [From nested floors to selections](floors.md) expresses the fractional parts in an upper unitriangular matrix coset. Exact local representatives handle discontinuities, even for inequalities degenerating to equality. Theorem 2 then gives the joint moment input of the [sparse majority argument](../polynomial-marks/application.md), proving Theorem 1.

Run the [finite checks](check_marks.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_marks.py
```

They check the triangular reduction of floor products, last-column recovery after changes of representative and the central translation calculation in a nonabelian example. The limiting measure and first moment results are proved separately.
