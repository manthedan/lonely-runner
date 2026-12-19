# Quadratic coefficients from primitive evaluations

[Main results and proof index](README.md)

Fix $`k\ge1`$ and $`t>\tau\ge0`$. Work on a product of $`k`$ integer intervals of lengths $`N^{t+o(1)}`$, each with absolute coordinates at most $`N^{t+o(1)}`$. Let $`F,G,H`$ be integer polynomials of polynomial height in these variables, with joint coefficient gcd one, degrees at most $`2,2,1`$ respectively, $`H`$ nonconstant, and $`(F,H)=1`$ over the rationals. Suppose on at least $`N^{kt-\tau-o(1)}`$ points $`x`$ that

```math
(F(x),G(x),H(x))=d_x(a_x,b_x,c_x), \tag{1}
```

where $`d_x`$ is a nonzero integer, the triples on the right are primitive, and each of their coordinates has magnitude at most $`N^{\alpha+o(1)}`$. Then outside a vanishing proportion of these points we have

```math
|d_x|\le N^{3\tau+o(1)}.
```

Every coefficient of total degree $`j`$ in any of the three polynomials has magnitude at most

```math
N^{\alpha+5\tau-jt+o(1)}. \tag{2}
```

## 1. A uniform bound for simultaneous roots

For a fixed finite list of integral polynomials of degree at most two in $`k`$ variables and a positive modulus $`D=N^{O(1)}`$, suppose the gcd of $`D`$ and all their coefficients together is one. Then the proportion of the box at which they all vanish modulo $`D`$ is at most

```math
N^{o(1)}\big(D^{-1/2}+N^{-t}\big). \tag{3}
```

In one variable, for each $`p^e\Vert D`$ use a polynomial with at least one coefficient a unit modulo $`p`$. Its roots modulo $`p^e`$ lie in at most two classes modulo $`p^{\lceil e/2\rceil}`$. Otherwise interpolate on three roots in distinct classes. The three Lagrange denominators have valuations at most $`2(\lceil e/2\rceil-1)<e`$, forcing every coefficient to be divisible by $`p`$. The Chinese remainder theorem thus confines the common roots to at most $`2^{\omega(D)}=N^{o(1)}`$ classes modulo an integer at least $`\sqrt D`$, giving (3).

For the inductive step fix the first $`k-1`$ coordinates. Let $`d`$ be the gcd of $`D`$ with all coefficients in the last variable after this specialization. By the one-variable case after division by $`d`$, the last-coordinate proportion is at most

```math
N^{o(1)}\big((D/d)^{-1/2}+N^{-t}\big).
```

The coefficient polynomials before specialization satisfy the induction hypothesis at modulus $`d`$, because $`d\mid D`$. The proportion of prefixes giving this $`d`$ is therefore at most $`N^{o(1)}(d^{-1/2}+N^{-t})`$. Multiply the bounds and sum over the subpower many divisors $`d`$ of $`D`$ to obtain (3).

## 2. Evaluation gcds

Use a coordinate $`u`$ with $`H(x)=h u+H_0(x')`$, $`h\ne0`$, writing $`x'`$ for the remaining coordinates. Since $`H`$ does not divide $`F`$,

```math
R(x')=h^2 F(x',-H_0(x')/h)
```

is a nonzero integer polynomial. The prefixes with $`R(x')=0`$ account for a proportion $`O(N^{-t+o(1)})`$ of the box, by the bounded-degree zero count, or none if $`k=1`$. On every other prefix any $`d_x`$ in (1) divides $`R(x')`$, by substituting $`hu\equiv-H_0(x')\bmod |d_x|`$. There are at most $`N^{o(1)}`$ signed possibilities on this prefix. For each of them the congruence for $`H`$ restricts $`u`$ to one residue modulo $`|d_x|/(d_x,h)`$ if soluble. Thus for any fixed $`\epsilon>0`$ the points with

```math
|d_x|/(d_x,h)>N^{\tau+\epsilon}
```

have proportion at most $`N^{o(1)}(N^{-\tau-\epsilon}+N^{-t})`$ in the full box.

For $`D=(d_x,h)`$, all three polynomials vanish at $`x`$ modulo $`D`$. There are at most $`N^{o(1)}`$ possible $`D`$ globally, since they divide $`h`$. The points with $`D>N^{2\tau+\epsilon}`$ have proportion at most $`N^{o(1)}(N^{-\tau-\epsilon/2}+N^{-t})`$ by (3). Both bounds are negligible relative to the assumed density. Take $`\epsilon`$ to zero sufficiently slowly, proving the bound for $`d_x`$.

## 3. Interpolation

At the remaining points all three values are bounded by $`N^{\alpha+3\tau+o(1)}`$. For each direction $`e_i`$ or $`e_i+e_j`$ with $`i<j`$, using the coordinate vectors, the box meets at most $`N^{(k-1)t+o(1)}`$ parallel integer lines. One line thus carries at least $`N^{t-\tau-o(1)}`$ remaining points. Choose three of them at pairwise parameter distances at least $`N^{t-\tau-o(1)}`$.

The quadratic coefficient on the line is bounded by $`N^{\alpha+5\tau-2t+o(1)}`$ by interpolation. It equals the homogeneous quadratic part evaluated at the direction. Taking all the listed directions proves (2) for every quadratic coefficient. At the retained points, subtract this quadratic part at a cost at most $`N^{\alpha+5\tau+o(1)}`$. More precisely, on the chosen coordinate lines the original three-point interpolation bounds the linear coefficient in the parameter, based at one chosen point, by $`N^{\alpha+5\tau-t+o(1)}`$. This follows by using the same two differences in each Lagrange denominator and a numerator of size at most $`N^{t+o(1)}`$. The quadratic part contributes at most this much to the linear coefficient because the base point also has size at most $`N^{t+o(1)}`$. This proves (2) for the linear terms. Evaluating at any one retained point now bounds the constant term as required.

## 4. Bounds with a specified scale

Take $`\tau=\eta`$ and $`F=P,G=R,H=Q`$ as in [the interpolated patch](interpolate.md#1-a-patch). By §2 and dyadic pigeonholing we may retain at least $`N^{kt-\eta-o(1)}`$ points with $`|d_x|=N^{f+o(1)}`$ for a scale $`0\le f\le3\eta+o(1)`$, allowed to vary with the patch. Then §3 with the new value bound $`N^{\alpha+f+o(1)}`$ shows that the coefficients of degree $`j`$ of $`P,R`$ have magnitudes at most

```math
N^{\alpha+f+2\eta-jt+o(1)}.
```

For $`Q`$ the two-point interpolation on a coordinate line gives the sharper bound

```math
N^{\alpha+f+\eta-jt+o(1)}.
```

Indeed divide a difference of two values by a separation at least $`N^{t-\eta-o(1)}`$, then subtract the linear part at one argument. All losses are uniform for fixed input exponents, including a uniform subpower loss in the number of points.
