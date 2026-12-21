# Rigidity from one multiplicity bound

[Main results and proof index](README.md)

Use the [normalized setting](normalization.md#2-the-reduced-data) and suppose rational numbers $`x',y',z'`$ of fixed polynomial height are attached to the respective labels. They satisfy

```math
Ax'+By'+Cz'=0
```

on the same full-exponent edge family. We prove that the three ratios $`x'/x,y'/y,z'/z`$ cannot be pairwise distinct on such a family. This suffices for the [rigidity step](charts.md#2-the-final-argument).

## 1. The denominator at the third position

Suppose they are distinct. Set $`\delta=1/1000`$. We may assume the positive reduced denominators $`m_x,m_y,m_z`$ of $`x',y',z'`$ have pairwise gcds at most $`N^\delta`$ on the retained edges. Use the [denominator normalization](../cube-charts/rigidity.md#1-controlling-the-denominators) with this fixed $`\delta`$.

In detail, whenever a violating pair of positions, say $`x,y`$, occurs on a full exponent of edges, prune that family to minimum degree $`N^{2-o(1)}`$ on used labels, by removing degrees below the original family size divided by $`6N`$. Fix a used $`y_0`$ and retain all edges of this pruned family incident with the $`N^{1-o(1)}`$ or more neighbors of $`y_0`$ in the first mode. Scale all replacement labels by $`m_{y_0}`$. The maximum denominator in that mode drops by a factor greater than $`N^\delta`$, and the other maxima do not increase. The distinct ratios stay distinct. This operation can occur only boundedly often, with all heights still polynomial. Pass to subsequences in the full-exponent cases as needed and then discard the remaining violations at a power saving.

Elimination gives

```math
C(z'x-zx')=B(x'y-xy').
```

The differences are nonzero. Thus $`C/(C,m_z)`$ divides $`B m_xm_y(x'y-xy')`$, using positive gcds. Its gcd with $`B`$ is subpower by (3) of [Normalization](normalization.md#2-the-reduced-data). Hence at given $`x,y`$ it has subpower many choices, by the divisor bound on the fixed nonzero integer $`m_xm_y(x'y-xy')`$. If $`m_z<N^{\gamma-\delta}`$ there are at most $`N^{\gamma-\delta+o(1)}`$ possible $`C`$ at that pair. Their multiplicity bound $`N^{1-\gamma+o(1)}`$ discards this case at a power saving. Now

```math
\frac{m_z}{(C,m_z)}\le N^{2\delta},\qquad
  \frac{|C|}{(C,m_z)}\le N^{3\delta+o(1)}.
```

Indeed $`m_z\mid C m_x m_y`$ by the replacement equation and the reduced expression for $`z'`$. Thus there are at most $`N^{5\delta+o(1)}`$ ratios $`C/m_z`$.

Retain a single such ratio on at least $`N^{3-6\delta}`$ edges. This fixes $`C=C(z)`$ at each used $`z`$. Write $`T_z=C(z)z`$. Each nonzero value of $`T_z`$ occurs at most a subpower number of times by the divisor bound. We will use no more information from the replacement equation.

## 2. Collisions in a row

For each $`x`$ count all ordered pairs $`z,z'`$ of the used third labels with

```math
T_z\equiv T_{z'}\pmod x.
```

The sum over $`x`$ is at most $`N^{2+o(1)}`$. Indeed equal values contribute at most this much by their multiplicities. For unequal values, $`x`$ divides their nonzero difference, which has polynomial size. Thus at most $`N^{1-8\delta+o(1)}`$ labels $`x`$ have count exceeding $`N^{1+8\delta}`$.

Discard those labels and all rows $`x,y`$ with fewer than $`N^{1-8\delta}`$ incident $`z`$. At least $`N^{3-7\delta}`$ edges remain. Each used row has at least $`N^{1-24\delta}`$ distinct values of $`B`$. Indeed each gives just one residue of $`T_z`$ modulo $`x`$ by the equation. Cauchy–Schwarz gives at least $`N^{2-16\delta}/N^{1+8\delta}`$ such residues.

By the replacement equation $`m_y/(B,m_y)\le N^{2\delta}`$, using the pairwise bounds on denominators. Hence every $`B`$ at this row is divisible by $`m_y/d`$ for some $`d\mid m_y`$ with $`d\le N^{2\delta}`$. Since $`B`$ is nonzero with $`|B|\le N^{1+o(1)}`$ and $`d`$ has subpower many possibilities, counting multiples yields

```math
m_y\le N^{26\delta+o(1)}.
```

## 3. Few columns

Fix $`x,z`$ instead. Eliminating $`A`$ gives

```math
B(y'x-yx')=C(zx'-z'x).
```

Thus $`B/(B,m_y)`$ divides $`C m_xm_z(zx'-z'x)`$. Its gcd with $`C`$ is subpower by (3). Since the remaining integer $`m_xm_z(zx'-z'x)`$ is fixed, nonzero and of polynomial size, this quotient has subpower many choices. Consequently $`B`$ has at most $`N^{26\delta+o(1)}`$ choices.

For each such $`B`$, we have $`By\equiv-T_z\bmod x`$, with $`(B,x)`$ subpower since it divides $`Cz`$ and (3) applies. As $`\psi\le\chi`$, there are at most a subpower number of possible positive $`y`$ in this residue class modulo $`x/(B,x)`$. This bounds the number of remaining edges by $`N^{2+26\delta+o(1)}`$, contrary to §2.
