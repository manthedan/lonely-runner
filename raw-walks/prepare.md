# The two endpoint residues

[Main results and proof index](README.md)

Use a [critical family and the assignments (3)](README.md#1-critical-families). We assume $`h>0`$, since otherwise (5) is immediate.

## 1. Restrictions

We may assume on a full restriction

```math
[a]=[b]=[c]=h,\qquad
(a,b),(b,c),(c,a)\le N^{o(1)}. \tag{6}
```

Here parentheses denote gcd. For the first assertion, use the [three row degrees](../raw-relations/rows.md#2-rows-of-completions) at excess zero, which is maximal by the raw count. If any coefficient has exponent strictly below $`h`$, the corresponding row degree exponent is positive by (5) there. Then [the projection comparison](../raw-relations/rows.md#3-a-projection) gives equality of all coefficient exponents, a contradiction. The second assertion is the [pair gcd bound for the coefficients](../critical-rows/README.md#1-statements). These arguments at fixed exponent cutoffs allow us to send the cutoffs slowly to zero. Also

```math
(bc,x)\le N^{o(1)}. \tag{7}
```

For example $`(b,x)`$ divides $`c z`$ by (2), so it is at most $`(b,c)(x,z)`$.

The maximum in (4) exists. Given a sequence of choices approaching the supremum, take one sufficiently late instance from each to make all errors in exponents, including the costs of specified lists, tend to zero. Use further subsequences for the finitely many exponents required. Both the families and assignments are still admissible. After achieving the maximum, no positive-exponent divisor of $`B_*`$ or $`C_*`$ can be specified by either vertex on any full restriction, since it could be included in the corresponding factor in (4).

Keep one value of the specified factors at each vertex, taking a most productive one there, first on the left and then on the right. This loses at most subpowers. We may use disjoint lists at the three positions by independently coloring labels and retaining a positive fraction in expectation. We also require

```math
(b_1,c_2)\le N^{o(1)}
  \quad\text{for any two retained edges}. \tag{8}
```

To see this color primes red and blue independently. Retain an edge if all primes dividing $`bc`$ are red at a tie or greater valuation in $`b`$, and blue at greater valuation in $`c`$. A polynomial-size integer has $`o(\log N)`$ distinct prime factors by the factorial lower bound on their product. Hence a full restriction survives for some coloring. The blue part of every $`b`$ and the red part of every $`c`$ are subpower by (6), proving (8).

Use the equations as edges between their two vertices. There is at most one edge between given vertices because the triple determines the equation up to sign, since $`2h<\mu`$ by (1). On a full restriction arrange that the degrees of the occupied vertices have limiting exponents $`w_L,w_R`$ according to their side. This is the same [degree regularization](../raw-relations/rows.md#2-rows-of-completions) used above, now with two partitions. In detail take common dyadic ranges of initial degrees retaining a full restriction, then remove vertices where the current degree drops below $`N^{w_i-\epsilon}`$ for its side $`i`$. There are at most $`N^{2+h-w_i+o(1)}`$ original vertices in each range, so we can let $`\epsilon`$ decrease slowly to zero. By the number of possible vertices

```math
w_L\ge h-t,\qquad w_R\ge h-u. \tag{9}
```

## 2. Counting representations

At a left vertex use $`l=y,\ U=b_L,\ W=c_L`$. At a right vertex use $`l=z,\ U=c_R,\ W=b_R`$. The associated key is

```math
\left(x,d,\frac{U l}{W/d}\bmod x/d\right),
  \qquad d=(W,x).
```

Here $`W/d`$ is a unit modulo $`x/d`$ and $`d`$ is subpower by (7).

Among the current left vertices let $`m`$ denote the multiplicity of each key. Then

```math
\sum m^2\le N^{2+t+o(1)}. \tag{10}
```

Indeed two vertices at the same key give

```math
U_1 W_2 l_1-U_2 W_1 l_2\equiv0\pmod x.
```

For different labels $`l_1,l_2`$ this is an equation of height exponent $`t`$. The quotient is integral and has magnitude at most $`N^{t+o(1)}`$. It is nonzero by the reduced height of $`l_1,l_2`$ in (1). Ordered pairs of vertices are recovered from such an equation up to subpowers, by factoring the two coefficients. Hence (10) for this part follows from [the raw count](../raw-relations/README.md#1-statements), including the nonprimitive case.

For equal labels $`l_1=l_2`$ we get $`U_1 W_2=U_2 W_1`$ since $`t<\mu`$ and $`(x,l_1)`$ is subpower. This leaves subpower choices of the second vertex from the first since $`(U_i,W_i)`$ is subpower. The left vertices number at most $`N^{2+t+o(1)}`$. This proves (10). The right side has the same estimate with $`u`$ in place of $`t`$.

At the vertices of a uniformly chosen edge, outside probability tending to zero the two key multiplicities are at most

```math
N^{w_L-h+t+o(1)},\qquad N^{w_R-h+u+o(1)}. \tag{11}
```

For the left side, replacing the exponent error by fixed $`\epsilon>0`$, the number of vertices above this threshold is at most $`N^{2+h-w_L-\epsilon+o(1)}`$ by (10). Multiply by the upper degree. The same proof on the right and a slow choice of the error give (11).

## 3. Recovering a neighboring key

Given one vertex of an edge, and $`B,C`$ of (3) with the two signs, we can recover the other key up to subpowers. Indeed from a known left vertex we have

```math
\pm B b_L y b_R\equiv C c_L c_R z\pmod x.
```

Guess $`d=(b_R,x)`$ by $`d\mid x`$. On dividing by the unit $`b_R/d`$ modulo $`x/d`$ we get

```math
C c_L \frac{c_R z}{b_R/d}\equiv \pm d B b_L y\pmod{x/d}.
```

The coefficient $`C c_L`$ has subpower gcd with $`x`$ by (7). Hence the key has only subpower choices. From a known right vertex the same calculation uses $`d=(c_L,x)`$.
