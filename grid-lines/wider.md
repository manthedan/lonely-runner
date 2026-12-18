# Three possible lines at height $`17/6`$

[Main results and proof index](README.md)

## 1. Statement

Use the separated grids, limiting populations $`\rho_i`$ and tightness assumptions of [the two-line estimate](extended.md#1-setup-and-result), now with

```math
C=\frac{17}{6}.
```

**Proposition.** If the lists $`\bigcup_i g_i S_i`$ almost cover, then some $`\rho_i>1/2`$.

We will allow hits on up to three lines in each grid. We use [the pair law](pairs.md) for any two distinct lines, including in a single grid. By [joint independence](independence.md), any three distinct lines occupying two or three grids have mutually independent marks given the ordinary observations. We will bound separately the probability of a triple within one grid.

As in [the setup there](extended.md#1-setup-and-result), the horizontal selection profile $`F_i`$ in grid $`i`$ has integral $`\rho_i`$ for Lebesgue measure times Haar probability on $`\mathbb R\times\widehat{\mathbb Z}`$. In this grid we will find positive-measure patches of ordinary observations on which the **sum** $`t_i`$ of the conditional probabilities of occupancy of the possible lines satisfies

```math
t_i\le u\rho_i+\eta,\qquad u=\frac{20}{13}, \tag{1}
```

for any $`\eta>0`$. The bound uses only the ordinary data of this grid.

## 2. The primary multiples

Use [the basis geometry](extended.md#2-at-most-two-lines-in-a-grid). Write $`p=(x,z)`$ with $`0<x,z<1`$ and use a partner $`q=(y,(zy-1)/x)`$ of determinant $`-1`$. Write $`\xi`$ for the horizontal residue of $`p`$. Keep all $`(x,\xi)`$ with even $`\nu_2(\xi)`$ except the strip

```math
13/24<x<17/30.
```

Ignore all real endpoints throughout. This domain has mass $`(2/3)(1-1/40)=13/20`$. Use the primary multipliers $`1,2`$, and also

* $`3`$ for $`x>1/3`$,
* $`4`$ for $`7/18<x<17/24`$ with $`3\nmid\xi`$.

As in [the disjointness argument](extended.md#3-disjoint-integration), these primary images are pairwise disjoint. Only the second has odd 2-adic valuation. The third and fourth are above one and separated by divisibility by three.

The ranges needing partners are

```math
A_1=(1/12,1/6),\qquad A_2=(1/6,1/3),\qquad
B=(7/18,17/24)\ \text{with }3\mid\xi,
```

always intersected with the retained domain. Outside these ranges use one-line choices with $`z<(1-x)/(C-x)`$ and $`x+Cz<2`$. For $`x<1/12`$ take $`z`$ just above $`1/3`$, for $`1/3<x<7/18`$ just above $`1/4`$, and for $`7/18<x<13/24`$ just above $`1/5`$. Above $`17/30`$ take $`z`$ sufficiently small, since $`5x>C`$. Thus all possible hits are among the primary multiples in these one-line choices.

## 3. The partners

On each remaining range let $`q`$ denote the partner with the larger horizontal coordinate when there are two. For small $`\epsilon>0`$ choose

```math
\begin{array}{c|c|c|c}
  &z&y&\text{possible partners}\\ \hline
  A_1 &\text{just above }1/3 &3-2x-\epsilon&q\\
  A_2 &\text{just above }1/3 &C-x+\epsilon&q,\ q-p\\
  B,\ x<7/12 &\text{just above }1/4 &C-x+\epsilon&q\\
  B,\ x>7/12 &\text{just above }1/4 &C-x+\epsilon&q,\ q-p
\end{array} \tag{2}
```

Indeed $`x+Cz<2`$ in every case, so aside from primary multiples we need only consider $`q+np`$ with

```math
L=(1-x)/z\le y+nx\le C.
```

On $`A_1`$ we have $`y-x<L<y`$ and $`y+x>C`$ by first taking $`\epsilon`$ small, then the increase of $`z`$ sufficiently small. On $`A_2`$ and $`B`$, $`y+x>C`$ again. At the limiting values of the parameters $`y-2x=C-3x`$, strictly below $`3-3x`$ and also below $`4-4x`$. On $`B`$ when $`x<7/12`$ we additionally have $`C-2x<4-4x`$, excluding $`q-p`$. These checks and the prescribed $`z`$ give the claimed lists of lines. The columns $`p,q,q-p`$ are primitive and pairwise independent.

We apply a union bound on each line. For every listed candidate column charge its horizontal data against the profile $`F_i`$. Our aim is to bound the sum of the resulting measures on horizontal data by the reference measure. This already holds for the primary images because multiplication by a positive integer preserves measure onto its image.

## 4. Distributions of the partners

Use these three distributions of a horizontal residue, each normalized Haar on the indicated set. The right column gives its unnormalized mass.

|Distribution|Set|Mass|
|---|---|---:|
| $`O`$ | units at two and three | $`1/3`$ |
| $`E`$ | odd 2-adic valuation | $`1/3`$ |
| $`E^*`$ | odd 2-adic valuation and unit at three | $`2/9`$ |

The following table gives the required distributions. The real ranges are listed at $`\epsilon=0`$ before removing the omitted strip. The mass per unit length includes the restriction on $`\xi`$ and the reciprocal of the absolute slope in (2).

|Range and column|Real interval|Mass per unit length|Distribution|
|---|---|---:|---|
| $`A_1,\ q`$ | $`(8/3,17/6)`$ | $`1/3`$ | $`O`$ |
| $`A_2,\ q`$ | $`(5/2,8/3)`$ | $`2/3`$ | $`(O+E)/2`$ |
| $`A_2,\ q-p`$ | $`(13/6,5/2)`$ | $`1/3`$ | $`(3O+E)/4`$ |
| $`B,\ q`$ | $`(17/8,22/9)`$ | $`2/9`$ | $`(O+3E^*)/4`$ |
| $`B,\ q-p`$ | $`(17/12,5/3)`$ | $`1/9`$ | $`O`$ |

No partner meets a primary image. The partners above two exclude the first two multiples by size and the other two by their compact distributions. The last row is above one and has units at two and three.

In the table only the third and fourth real intervals overlap. There the total coefficient of $`O`$ is $`1/4+1/18<1/3`$. On residues of odd 2-adic valuation the density relative to Haar is bounded by

```math
\frac{1/12}{1/3}+\frac{1/6}{2/9}=1.
```

All rows separately obey the measure bound as well. Restrict $`x`$ to compact subintervals away from endpoints before choosing $`\epsilon`$, so no new overlaps occur for small $`\epsilon`$.

We construct the joint law needed for the table. Write $`\upsilon`$ for the residue at $`q`$, so $`\upsilon-\xi`$ belongs to $`q-p`$. Require $`(\xi,\upsilon)`$ primitive, retaining the specified marginal of $`\xi`$.

At primes $`p\ge5`$ give $`(\xi,\upsilon)`$ density relative to two Haar coordinates equal to

```math
\begin{cases}
  0& p\mid \xi,\ p\mid \upsilon,\\
  p/(p-1)&p\text{ divides just one of }\xi,\upsilon,\upsilon-\xi,\\
  p(p-3)/((p-1)(p-2))&p\text{ divides none}.
\end{cases}
```

Each of the three forms has Haar distribution, since each vanishes modulo $`p`$ with probability $`1/p`$, the nonzero residues are symmetric and the higher digits are uniform. The $`L^1`$ distance to one is $`6/p^2`$, so the product over these primes is absolutely continuous by telescoping.

At two and three we make the following choices, independent of the larger primes. When conditioning a coordinate to be odd, a unit, or of a specified valuation type, use its normalized Haar distribution unless determined by the other two forms.

* On $`A_1`$ take $`\upsilon`$ a unit at two and three, independent of $`\xi`$ there.
* On $`A_2`$, $`\xi`$ is even with probability $`1/4`$. Then take $`\upsilon`$ odd, so $`\upsilon-\xi`$ is odd as well. Otherwise $`\xi`$ is odd. In this case give $`\upsilon`$ odd 2-adic valuation with conditional probability $`2/3`$ and give $`\upsilon-\xi`$ odd 2-adic valuation in the remaining case. Sample the even member independently of $`\xi`$ at two. Its odd counterpart is uniform on the odds. Thus $`\upsilon`$ is odd with probability $`1/2`$, and $`\upsilon-\xi`$ with probability $`3/4`$.
* At three on $`A_2`$ keep $`\xi`$ unrestricted conditional on the choices at two. When only one of $`\upsilon,\upsilon-\xi`$ is odd, take that member to be a unit at three independently of $`\xi`$, making the other unrestricted there. When both are odd, take both to be units. Specifically, for $`3\mid\xi`$ choose $`\upsilon`$ a uniform unit, and otherwise choose $`\upsilon\equiv-\xi\bmod 3`$ with uniform higher digits. Both members then have uniform unit distribution after averaging over $`\xi`$.
* On $`B`$ the same $`1/4`$ probability of even $`\xi`$ applies. When $`\xi`$ is even take $`\upsilon`$ odd, and when $`\xi`$ is odd take $`\upsilon`$ of odd valuation at two, in either case sampling independently conditional on the parity. Thus $`\upsilon-\xi`$ is uniform odd. At three take $`\upsilon`$ a uniform unit independently of $`\xi`$, so $`\upsilon-\xi`$ is also a uniform unit.

These choices are absolutely continuous at the finite primes and yield the stated marginals. As in [the two-line construction](extended.md#3-disjoint-integration), choose $`\epsilon`$ and the permitted $`z`$ with densities after restricting the intervals of $`x`$. The resulting measure on basis patches is absolutely continuous in ordinary charts. The measure bounds hold for each small fixed $`\epsilon`$ and hence after averaging it. Integrating the union bounds costs at most $`\int F_i=\rho_i`$. Since the tested mass tends to $`13/20`$, this proves (1) on a set of positive measure.

## 5. Allowing a triple in one grid

Take finitely many grids with up to three indicators each. Assume pairwise independence and mutual independence for each triple meeting more than one grid. In each grid write $`a\ge b\ge c`$ for its probabilities, appending zeros when necessary. Let $`t_i=a+b+c`$ in grid $`i`$ and suppose

```math
t_i\le u/2,\qquad \sum_i t_i\le u,\qquad u=20/13.
```

We claim the probability of a complete miss is at least $`103/19773`$.

Apply the third Bonferroni inequality. In the expression with independent probabilities a triple in one grid contributes $`-abc`$. We can use $`-bc`$ instead by pairwise independence, so subtract $`bc(1-a)`$ from the independent expression at each grid. Append extra probabilities to the independent expression to reach total $`u`$, decreasing it by the second Bonferroni inequality. Take these extra probabilities sufficiently small that $`\phi`$ below is nonnegative there. The independent expression at total $`u`$ is

```math
f(u)+\sum_r\phi(r),\qquad
f(u)=1-u+u^2/2-u^3/6,\qquad
\phi(r)=r^2\big((u-1)/2-r/3\big),
```

where the sum uses all probabilities.

For a single grid with $`t=t_i`$ the possible deficit from $`f(u)`$ is bounded by

```math
D=bc(1-a)-\phi(a)-\phi(b)-\phi(c)
  =-\phi(a)-\phi(t-a)+(u-t)bc.
```

At fixed $`t,a`$ this is maximal when $`b=c=(t-a)/2`$. The derivative in $`a`$ of the resulting function is

```math
(2a-t)(t-u+1)-(u-t)(t-a)/2.
```

This is affine with value $`-t/3`$ at $`a=t/3`$. The maximum on $`[t/3,t]`$ is therefore at an endpoint. At $`a=t`$ we get $`-\phi(t)\le0`$, since $`t\le u/2`$ and $`u\ge3/2`$. At $`a=t/3`$ the value is $`(1-3(u-1)/2)t^2/9\le t^2/36`$. Thus the probability of a complete miss is bounded below by

```math
f(u)-\frac1{36}\sum_i t_i^2
\ \ge\ f(u)-\frac{u^2}{72}
  =\frac{103}{19773}.
```

If every $`\rho_i\le1/2`$, apply this result conditionally on the intersection of the chosen patches for the first $`K`$ grids. This intersection has positive ordinary probability by the product law. With $`K`$ fixed take $`\eta`$ in (1) sufficiently small that the bound still gives at least half this constant, by continuity on the compact probability domain. As in [the tail argument](extended.md#5-finishing-the-argument), choose $`K`$ first with $`2\sum_{i>K}\rho_i`$ below a quarter of the constant. Conditional first moments in the tail and tightness contradict almost coverage. This proves the proposition.

[Exact checks](check_wider.py) test the geometry, compact distributions, overlap bounds and probability calculations on finite examples. The proof is independent of them.
