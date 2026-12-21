# Sampling a bounded number of directions

[Main results and proof index](README.md)

Let $`d\ge2`$, $`k\ge1`$, $`r=\max(k-d+1,1)`$ and define

```math
\Psi_d(w)=\frac1{d!}
  \left(\min\left\{1-\max_i w_i,\,
  \frac{d-\sum_i w_i}{r}\right\}_+\right)^d
  \qquad(w\in[0,1]^k). \tag{1}
```

## 1. A sampling rule

For every sufficiently large prime $`p`$ let $`L_1,\ldots,L_k`$ be linear forms on $`\mathbb F_p^d`$ such that any at most $`d`$ of them are independent. Take random tables $`Y_{i,j}\in[0,1]`$, $`1\le i\le k`$, $`j\in\mathbb F_p`$, which may be dependent. Suppose

```math
p^{-1}\sum_j Y_{i,j}\longrightarrow w_i
  \quad\text{in probability}
```

for each $`i`$. Then

```math
\liminf_{p\to\infty}
\mathbb E\left[\frac1{p^d}
  \sum_{x\in\mathbb F_p^d}\prod_i (1-Y_{i,L_i(x)})\right]
  \ge \Psi_d(w). \tag{2}
```

Conditionally on the tables, include $`j`$ in $`A_i`$ with probability $`Y_{i,j}`$, independently over all pairs. Then $`|A_i|/p\to w_i`$ in probability by the variance bound. The left side before the limit is the expected fraction missing these strips. For $`k\ge d`$ apply [the finite estimate](finite.md) and pass to the limit using boundedness. For $`k\le d`$ the missing fraction is $`\prod_i(1-|A_i|/p)`$, giving even the product of the individual miss probabilities in the limit.

## 2. Compact connected abelian groups

Use $`m\ge d`$ independent Haar variables in a compact connected abelian group $`G`$ and integral forms $`A_i`$ on them such that every at most $`d`$ coefficient vectors are independent over $`\mathbb Q`$. Let $`f_i:G\to[0,1]`$ be measurable functions of means $`w_i`$. Then

```math
\int_{G^m}\prod_i (1-f_i(A_i x))\,dx
  \ge\Psi_d(w). \tag{3}
```

If $`G`$ is a torus, choose a fixed integral $`m`$ by $`d`$ matrix $`B`$ such that the $`A_i B`$ have the same independence property. This avoids finitely many proper algebraic conditions. Their reductions $`L_i`$ modulo $`p`$ still work at sufficiently large primes.

Take $`x`$ Haar in $`G^m`$ and $`v`$ independently uniform in the $`p`$-torsion of $`G`$. Set

```math
Y_{i,j}=f_i(A_i x+jv).
```

The average in (2) has expectation exactly the left side of (3), by the substitution $`x\mapsto x+(Bz)v`$ for each $`z\in\mathbb F_p^d`$. The table means converge in probability. Indeed $`A_i x`$ is Haar. For fixed $`i`$ and distinct $`j,j'`$ the points $`A_i x+jv,A_i x+j'v`$ have uniform first marginal and independent uniform $`p`$-torsion difference. Against fixed trigonometric polynomials the averages of the paired values therefore equal the product of means for every sufficiently large $`p`$. Bounded approximation in $`L^1`$ and the two Haar marginals give the limiting identity for $`f_i`$, uniformly in $`j\ne j'`$. This proves the variance convergence required in §1.

For general $`G`$ use the standard character separation theorem for compact abelian groups and approximate the functions in $`L^1`$ by continuous functions of finitely many characters, taking values in $`[0,1]`$. Indeed continuous functions are dense for Haar measure, and one can approximate them uniformly by trigonometric polynomials before clipping. The common image in a finite torus is closed and connected, hence a torus, possibly trivial. Every $`A_i x`$ has Haar law by surjectivity of each nonzero integer multiplication on $`G`$, also immediate by character duality and connectedness. Thus the approximations cost at most the sum of their $`L^1`$ errors in the product integral. This proves (3).

## 3. Freezing low-degree polynomial coefficients

Use [the coefficient notation of the line calculation](../line-blocking/fibers.md#1-restricting-a-polynomial-to-a-line). Take a Haar point of $`U/\Lambda`$, the group of polynomial coefficients in frame coordinates modulo its lattice. In logarithm coordinates the Lie algebra is

```math
\bigoplus_{b\ge1}\mathcal P_b(F)\otimes V_b
```

with finitely many nonzero spaces, where $`\mathcal P_b(F)`$ denotes homogeneous polynomials of degree $`b`$ on $`F=\mathbb R^n`$. Use the rational basis and lattice of that reference with coordinate scaling $`D`$. Products use the pointwise bracket, which adds homogeneous degrees. Use the representative with all coordinates divided by $`D`$ in $`[0,1)`$, which has independent uniform coordinates. Reduction may proceed in increasing order of homogeneous degree by triangularity.

Fix the coordinates of degrees $`b<d-1`$. Conditional on them, let $`f_i`$ take values in $`[0,1]`$ and depend only on the polynomial restriction along $`X=u c_i`$, where $`c_i\in\mathbb Z^n`$ are primitive, on pairwise different rational lines. An arbitrary dependence on the fixed data is allowed as well. Write $`w_i`$ for the conditional mean of $`f_i`$. We claim

```math
\mathbb E\left[\prod_i(1-f_i)
  \,\middle|\, b<d-1\right]\ge\Psi_d(w). \tag{4}
```

Thus a certain hit needs some full conditional probability or total conditional mass at least $`d`$.

Choose integral linear forms $`a_0,a_1`$ on $`F`$ whose pairs of evaluations $`(a_0(c_i),a_1(c_i))`$ are nonzero and pairwise nonproportional, again by avoiding finitely many proper algebraic conditions. Use degree $`d-1`$ instead of the linear forms in [the two-parameter sampling argument](../line-blocking/fibers.md#2-a-plane-of-samples). Namely, for $`0\le l<d`$ put

```math
Q_l(X)=a_0(X)^{d-1-l} a_1(X)^l.
```

The vectors $`(Q_l(c_i))_l`$ are independent in every subfamily of size at most $`d`$ by the Vandermonde determinant, also modulo sufficiently large primes. This remains true when one point is at infinity, as is seen by expanding in the final coordinate.

For each $`b\ge d-1`$ take $`W_b(X)`$ homogeneous of degree $`b-d+1`$ with values in $`V_b`$ and independent coefficients uniform in $`\{0,\ldots,p-1\}`$, independently also of the conditioned Haar point with representative $`g`$. Thus all $`Q_l W`$ for $`W=\sum_b W_b`$ are in the coefficient Lie algebra. They commute, being scalar multiples of the same vector pointwise. Take for $`z\in\mathbb F_p^d`$ the points

```math
g\exp\left(\frac{D}{p}\sum_l z_l Q_l W\right)\Lambda.
```

The points are independent of the choice of integer representatives by commutation and the integral lattice condition. Each has the conditioned Haar law, since right multiplication followed by reduction fixes the low coordinates and adds to each later block a function of the previous blocks and $`W,z`$.

Upon restriction to $`c_i`$, the point depends only on $`j=\sum_l z_l Q_l(c_i)\bmod p`$. It becomes

```math
R_{c_i}(g)\exp\left(\frac{D j}p
  \sum_{b\ge d-1}u^b W_b(c_i)\right)
\Lambda'
```

in the group and lattice of one-variable coefficients. Evaluate $`f_i`$ at this restriction to define $`Y_{i,j}`$. The expectations in (2) thus equal the left side of (4).

Here is the dispersion check on this conditional fiber. For distinct $`j,j'`$ consider the two restrictions to line $`i`$. In every block of degree $`b\ge d-1`$, given earlier blocks of $`g,W`$, the relevant pair of coordinate vectors has the form

```math
A+j Z/p+\alpha,\qquad A+j' Z/p+\alpha'
\pmod1
```

with fixed shifts $`\alpha,\alpha'`$, uniform torus variable $`A`$ and independent uniform residue vector $`Z`$ modulo $`p`$. Indeed $`A`$ comes from the coefficients in $`g`$ evaluated at $`c_i`$. The evaluation has an integral right inverse by taking a power of an integral linear form equal to one on $`c_i`$. For $`Z`$ evaluate $`W_b`$ at $`c_i`$, using any monomial nonzero modulo $`p`$. All lower blocks of the restrictions are fixed.

For a character of the pair of unfrozen cubes take the largest degree with a nonzero frequency pair $`(\nu,\nu')`$. Integration forces $`\nu+\nu'=0`$ and $`(j-j')\nu=0\bmod p`$, impossible at sufficiently large $`p`$. Consequently products of any fixed trigonometric polynomials on the two cubes average to the product of means for large $`p`$. Both individual cube marginals are uniform, so bounded $`L^1`$ approximation gives the same limiting assertion for measurable tests, uniformly for $`j\ne j'`$. This proves convergence in probability of the table means to $`w_i`$ and establishes (4) by (2).
