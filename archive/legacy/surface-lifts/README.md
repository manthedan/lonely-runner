# Quadratic modular lifting from surfaces of ratios

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Suppose small fractions represent ratios of residues on many edges between two lists. We give a sufficient condition for a common rational lift when the modulus exceeds the square of the list size by any fixed power. It tests four columns at a time. In particular it works for fractions parametrized by a surface of bounded degree, with arbitrary complex coefficients in the parametrization.

## 1. The four-column condition

Fix $`\xi>0`$. Let $`Y,Z`$ be lists of at most $`N`$ distinct units apiece modulo an integer $`M\ge N^{2+\xi}`$. On $`N^{2-o(1)}`$ edges assume

```math
y_i B_{ij}\equiv z_j C_{ij}\pmod M,\qquad
a_{ij}=B_{ij}/C_{ij},\qquad
|B_{ij}|,|C_{ij}|\le N^{1+o(1)}
```

with nonzero integers $`B_{ij},C_{ij}`$ prime to $`M`$.

For four distinct columns $`j_0,j_1,j_2,j_3`$ take all rows incident to all four. Form the points

```math
\left(\frac{a_{ij_1}}{a_{ij_0}},
  \frac{a_{ij_2}}{a_{ij_0}},
  \frac{a_{ij_3}}{a_{ij_0}}\right). \tag{1}
```

For each ordered four-tuple of columns one may choose a separate nonzero polynomial in three variables of total degree at most $`D_0`$, where $`D_0`$ is fixed. The polynomial may depend arbitrarily on the tuple and on $`N`$. Assume one can make these choices so that

```math
\#\{(i,j_0,j_1,j_2,j_3):\text{the point in (1) is a zero of the chosen polynomial}\}
  \ge N^{5-o(1)}. \tag{2}
```

Only rows incident to all four distinct columns count. Equivalently one can designate this many incidences so that for each four-tuple, the matrix evaluating the $`\binom{D_0+3}3`$ monomials on its designated points (1) has less than full column rank. The polynomials may be taken over the rationals since (1) has rational coordinates.

**Theorem.** Under the four-column condition there exist rational units $`Y_i,Z_j`$ of polynomial height at $`M`$ and a unit $`h`$ modulo $`M`$ such that on $`N^{2-o(1)}`$ of the original edges

```math
Y_i\equiv y_i/h,\qquad Z_j\equiv z_j/h\pmod M,\qquad
a_{ij}=Z_j/Y_i.
```

A rational unit at $`M`$ is a reduced fraction with numerator and denominator prime to $`M`$. The result also holds with the four-column condition imposed after transposing the two lists and reciprocating the fractions.

**Five-column extension.** There is also a [test on five columns](five.md). With $`t_\ell=a_{ij_\ell}/a_{ij_0}`$, allow an equation

```math
A(t_1,t_2,t_3)t_4+B(t_1,t_2,t_3)=0
```

on $`N^{6-o(1)}`$ incidences in total, using polynomials of bounded degree, not both zero, chosen separately for each ordered five-tuple of distinct columns. This sufficient condition includes (2) by taking $`A=0`$ and extending the witnessed incidences by another column. Indeed all but a power-saving fraction of the witnesses have at least $`N^{1-\delta}`$ incident columns on their row for each fixed $`\delta>0`$, by the trivial fourth-power bound.

**Surface example.** It suffices to have

```math
a_{ij}=w_i F_j(p_i)/G_j(p_i)
```

on the edges, where the $`p_i`$ lie on a complex projective algebraic set of dimension at most two, in fixed ambient dimension and of bounded sum of component degrees. The $`F_j,G_j`$ are pairs of homogeneous forms of the same degree within each pair, of bounded degree and with nonzero evaluations. All the points, nonzero $`w_i`$ and form coefficients may be complex, with repetitions allowed among the points. See [the interpolation argument](parameters.md#3-a-sufficient-condition-using-surfaces-over-the-complex-numbers).

This extends the [curve argument](../marker-lifts/curve.md). The proof uses [projective completion](../marker-lifts/projective.md), which supplies an algebraic model of some bounded dimension, and the [split case](../marker-lifts/projective.md#2-the-split-case). It uses no field-counting assumption. The [conditional result](../field-lifts/README.md) handles all dimensions under its additional arithmetic assumption. In an unresolved sequence here, the two effective spaces of projective ratios must both have dimension at least three and the line bundle on their product must have nonzero mixed Picard class. This leaves the unrestricted quadratic lifting problem and the Lonely Runner Conjecture open.

## 2. Proof

1. [Reduction to a surface](parameters.md) keeps the incidences in (2) through four applications of projective completion. At least one of the resulting graphs has an effective row model of dimension at most two. A curve in either mode suffices by the previous theorem. In the remaining case write $`P,Q`$ for the numerical classes of the moving zero and pole divisors on the surface and $`H=P+Q`$.
2. [Short integral combinations](balanced-block.md) uses a lattice of index at least $`M^7`$ for the six balanced products on four slots. [Products on the surface](surface-blocks.md) combines these sections with ordinary pairs. For $`D=H^2=8`$ the average cost in the determinant is at most $`1929/1024+o(1)`$ in the extremal size case, just below the local gain $`2\sqrt8/3`$.
3. [Small curve families](low-fibres.md) identifies the only curve groups that could lose too much in the local calculation. It uses an [asymmetric rational-line theorem](asymmetric-line.md) for such groups.
4. [The determinant comparison](surface-gain.md) selects successive residue classes, then uses several curves together when the dimension drops. This rules out $`D\ge8`$.
5. [Low degrees](small-surface.md) uses the base of a rational ruling when $`H`$ has fiber degree one. The other low-degree possibilities either give a curve parameter on the opposite side or yield just such a ruling after transposition.

**Additional line bound.** In the [rational-line setting](asymmetric-line.md#1-statement) with $`N^{\rho+o(1)}`$ distinct row labels, at most $`N`$ distinct column labels and $`N^{1+\rho-o(1)}`$ edges, the same lifting conclusion on $`N^{1+\rho-o(1)}`$ edges holds whenever

```math
7\rho+4\xi>3.
```

Here the parameter points and binary linear presentations have rational polynomial-height coordinates as specified there. [The stronger estimate](tensor-line.md) counts the column directions via integral matrices of order two. The surface proof uses only the elementary condition $`2\rho+\xi>1`$.

## 3. Finite checks

The proof is independent of these diagnostics. Run with Python 3.10 or later and assertions enabled.

```sh
for f in check_*.py; do
    echo "$f"
    python3 -IB "$f"
done
```

* [Parameters](check_parameters.py) checks the monomial ranks on a quadric and a three-dimensional example, including every order of four columns, and compares a rational graph in the five-column test with unrestricted data.
* [Blocks](check_surface_blocks.py) computes lattice indices by maximal minors, finds short dual elements for prime and composite moduli, and tests the two-pole and ordinary-pair evaluations.
* [Margins](check_surface_gain.py) integrates the rank and gain expressions over the rationals, checks the low intersection table and compares local order counts.
* [Binary forms](check_tensor_line.py) tests the interpolation identity, content and Cramer divisibilities, and parallel shifts modulo prime powers.
