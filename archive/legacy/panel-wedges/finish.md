# The weighted comparison

[Main theorem](README.md) · [Transport](transport.md) · [Wedge estimate](wedges.md)

Recall $`F_A=z^{\Omega(D_A)}`$ at the target, $`z=\sqrt3`$. Count all raw pairs of different centers regardless of any tests. By the [pair divisor bound](preliminaries.md#3-pair-and-triple-displacements),

```math
\mathbb E\sum_A F_A^2
  \le 4R^2\prod_{p\in\mathcal P}
  \left(1+\sum_{j\ge1}\frac{3^j-3^{j-1}}{p^j}\right)
  \le 4R^2\exp(2H+o(1)).
```

Indeed expand the weights into divisibility conditions with nonnegative coefficients. Each factor is $`1+2/(p-3)`$ and $`P_0\to\infty`$. The estimate holds directly on the finite lists.

Apply Cauchy–Schwarz over the ranges, times and left vertices, with measure weighted by $`R^{-2}`$. Use [Transport (10)](transport.md#3-the-transport-graph) as the lower bound and the last estimate and [the wedge bound (13)](wedges.md#5-the-independent-sixth-point) as upper bounds. Including the number $`\exp(H+o(H))`$ of ranges gives

```math
z^{2(1-\eta)H} E_h^2
  \ll \exp((3+o(1))H)\left(E_h+o(1)\right)
```

in the successive limits, extracting at each fixed pool to give $`E_h`$ a limit if needed. But [the source estimate (7)](multipliers.md#4-total-mass) has lower exponent $`2-4\eta`$, and

```math
2-4\eta+(1-\eta)\log 3>3,\qquad \eta=1/1000.
```

This contradiction proves the theorem.
