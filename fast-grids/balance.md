# Comparing the probabilities

[Theorem](README.md) · [Counts](counts.md) · [Changes of interval](changes.md)

## 1. A lower bound

All decimals in this proof are exact. We use (2)–(3) of [Counts](counts.md) and (4)–(5) of [Changes](changes.md). For $`0\le T_{ij}\le1`$ with $`\sum_{i<j}T_{ij}=2`$, the indicator of no common sparse winner satisfies

```math
1_{\{X=0\}}\ge1-\sum_i B_i+\sum_{i<j}T_{ij}B_i B_j.
```

Indeed check zero, one, two and three occupied families. Thus $`Q`$ is at least the right side averaged given $`F`$. We use the algebra of [the conditional three-count inequality](../gap-grids/balance.md#1-the-lower-bound), recording the formulas because the domain and costs change.

Put $`U(x)=x-x^2/2+x^3/(6p)`$, $`U_i=U(H_i)`$ and

```math
\begin{aligned}
  z_i&=H_i-h_i,& e_i'&=h_i-h_i^2/2+H_i^3/(6p)-q_i,\\
  D_i&=U_i-q_i=(1-H_i)z_i+z_i^2/2+e_i',&
  W_{ij}&=U_iH_j+U_jH_j-H_j^2-(H_i-H_j)H_j^2/(2p)\quad(i<j).
\end{aligned}
```

Here $`0\le z_i\le H_i`$ and $`0\le e_i'\le H_i^3/(6p)`$. Write $`T_{ji}=T_{ij}`$ and set

```math
B=1-\sum_i U_i+\sum_{i<j}T_{ij}W_{ij},\quad
A_i=1-\sum_{j\ne i} T_{ij}\min(H_i,H_j),\quad
C_i=\sum_{j<i} T_{ji}(H_i-U_j).
```

Expanding the pair bound (3) and discarding $`T_{ij}D_i z_j\ge0`$ gives

```math
Q\ge B+\sum_i(A_iD_i+C_i z_i). \tag{6}
```

For scalar arguments $`A,E,C`$ put

```math
\Phi_i(A,E,C)=
  \min(0,E H_i^3/(6p))
  +\min\big(0,(A(1-H_i)+C)H_i,(A(1-H_i/2)+C)H_i\big).
```

This bounds $`A(D_i-e_i')+E e_i'+C z_i`$ from below. Indeed take endpoints for $`e_i'`$. When $`A\ge0`$ omit the nonnegative quadratic in $`z_i`$ and take endpoints. Otherwise use concavity.

## 2. Three regions

**Small total progression mean.** Suppose $`t=b+c\le .05`$ and take $`p=1-t`$. We have

```math
.4ab+I(b,h)+cs^2
  \le (.16-.4t)b+b^2/2+.16c\le (.16+.1t)t\le t/6.
```

Thus (4) gives $`Q\le M+t/(6p)`$. Put $`f_i=U(H_i+a_i)-U_i`$. In (5) we may bound $`\min(a_i,Q_i^*-q_i)`$ by $`a_i`$ or by $`f_i+a_i z_i+e_i'`$. Let $`l_i=0,1`$ respectively record these choices. Write $`P_*=P_0-\sum_i y_i z_i`$, using all zeros or

```math
P_0=H_{\max(r,k)}a_r^2/6-H_k^3/(72p),\qquad
y_i=1_{\{i=k\}}a_r^2/6.
```

By (6) a sufficient contradiction is

```math
\begin{aligned}
  0<&\ B-\frac{t}{6p}-\frac12\sum_i a_i^2-\sum_i R_i f_i+P_0\\
  &+\sum_i\left(-(1-l_i)R_i(a_i-f_i)
    +\Phi_i(A_i,A_i-l_i R_i,C_i-y_i-l_i R_i a_i)\right).
\end{aligned} \tag{7}
```

The first certificate in §3 gives such choices throughout the region.

**Large one-dimensional mean.** Let $`.05\le c\le.4`$, $`p=1-c`$. By (4) we have $`pQ\le(1+c)(.4-c)^2/2`$. The second certificate gives

```math
pQ\ge p\bigg(B+\sum_i\Phi_i(A_i,A_i,C_i)\bigg)
  > (1+c)(.4-c)^2/2, \tag{8}
```

which excludes this region.

**Remaining region.** Let $`0\le c\le .05`$, $`t\ge .05`$, $`p=1-c`$. Here the second certificate gives

```math
\begin{aligned}
  pQ-.025p(1.6-h)&\ge p\left(B-.025(1.6-\sum_i H_i)+
    \sum_i\Phi_i(A_i,A_i,C_i-.025)\right)\\
  &>.07-.10c.
\end{aligned} \tag{9}
```

On the other hand, (4) gives

```math
pQ\le p a^2/2+.4ab+I(b,h)+cs^2,\qquad s=.4-c,\qquad a=s-b.
```

At fixed $`c,h`$ the upper bound is convex in $`b`$. The integral has increasing integrand and the quadratic part has second derivative $`p-.8>0`$. We compare at the two endpoints.

* At $`b=.05-c`$, use $`a=.35`$ and $`I(b,h)\le b^2/2`$. The difference of $`.07-.10c`$ and this upper bound is $`.0005-.00875c+.3c^2-c^3>0`$, since already $`.0005-.00875c>0`$.
* At $`b=.4-c`$, we have $`a=0`$. On $`.35\le u\le .4`$ the integrand is at least $`.26`$ since $`h\le1.6`$. Therefore the upper bound is at most $`I(.4,h)-.26c+.16c`$.

For $`h\le1.15`$ use $`I(.4,h)\le.08<.07+.025p(1.6-h)`$. For $`1.15\le h\le1.6`$, the absolute derivative in $`h`$ of $`4u/(3+4hu)`$ is bounded by $`(4u/(3+4\cdot1.15u))^2`$. Taking the minimum with $`u`$ preserves this Lipschitz bound. With 100 equal subintervals and right endpoints, the integrals on $`[0,.4]`$ give

```math
I(.4,1.6)<.069,\qquad
\int_0^{.4}\left(\frac{4u}{3+4\cdot1.15u}\right)^2 du<.019.
```

Both integrands are increasing. This gives $`I(.4,h)<.07+.025p(1.6-h)`$ here too. Thus both endpoints contradict (9).

## 3. Exact verification

Use the following cover of the ordered $`H_i`$ simplex cut by $`H_0\le1`$ and $`\sum_i H_i\le1.6`$. In units of $`1/60`$ write

```math
E=(60,36,0),\quad F=(48,48,0),\quad G=(32,32,32),\quad
H=(60,18,18),\quad I=(60,0,0).
```

Cone from zero to the three triangles $`EFG,EGH,IEH`$. Indeed the two facets off zero are $`EFGH`$ on the sum plane and $`IEH`$ on the plane $`H_0=1`$, from the ordering inequalities.

**Small case.** The [first script](check_small.py) uses loss coordinates $`(a_0,a_1,a_2,t)`$ with sum $`.4`$ and $`0\le t\le .05`$, all nonnegative. In the same units let $`R_j=(24\,\mathbf e_j,0)`$ and $`Q_j=(21\,\mathbf e_j,3)`$ for the three unit vectors indexed from zero. Use the three tetrahedra with vertices

```math
R_0,\ldots,R_j,Q_j,\ldots,Q_2,\qquad j=0,1,2.
```

To see coverage write $`60t/3=\lambda`$. Split the three coordinates $`60a_i`$ in order into a total of $`24(1-\lambda)`$ and the remaining $`21\lambda`$. Divide the first pieces by 24 and the second by 21. These give convex coefficients, with at most one index split. Each product of two tetrahedra is covered by the 20 shuffles of their two ordered paths of three steps, by sorting cumulative barycentric weights. Discard a simplex if for some fixed $`i`$ all its vertices have $`H_i+a_i>1`$. Use longest-edge bisection as needed.

The arithmetic is [the conditional certificate](../gap-grids/balance.md#3-verification) with $`a_i`$ as loss coordinates, $`d=5(\sum_i a_i+t)/2`$ at integer input, $`p'=d-t`$ and the term for the extra cost now $`-12td^3`$. Namely multiply (7) evaluated at the input divided by $`d`$ by $`72p'd^3`$. This gives homogeneous degree four for each choice of the terms in the minima. The flags for index two can be fixed at one since $`R_2=0`$ in (7). The script uses tree weights in twelfths on edges $`01,02,12`$.

**Larger cases.** The [second script](check_tree.py) verifies (9) and (8) using just the $`H_i`$ tetrahedra. It takes weights $`(12,9,3)/12`$ for (9) and for (8) up to $`c=.2`$, and $`(12,12,0)/12`$ for the rest of (8). At fixed $`H_i`$ each candidate in the minimum for the explicit lower bound multiplied by $`p`$ is affine in $`c`$. The right side of (9) is affine and that of (8) is convex with second derivative $`.2+3c`$. Thus only the endpoints of each interval in $`c`$ need testing.

Use $`j=20c`$ integral for these endpoints. The fourth coordinate $`d`$ of an integer input is its homogeneous scale, with $`p'=d(20-j)/20`$. Take the lower bound minus the target, at $`H_i/d`$ for the input coordinates, multiplied by $`16000\cdot72d^4`$. In units of $`1/16000`$ the target in (9) is $`1120-80j`$ and in (8) it is $`(20+j)(8-j)^2`$. The correction coefficient in (9) is $`400/16000`$ before multiplying by $`p`$. The script also checks the two right endpoint sums using rational arithmetic.

**Both scripts.** For every quadruple of vertices with repetitions, take the alternating sum over their nonempty subsets of the polynomial evaluated at the subset sum, with sign $`(-1)^{4-k}`$ for size $`k`$. This gives $`4!`$ times the associated symmetric multilinear form. The scripts take the minima after this operation, with a single certificate required to give strict positivity on every quadruple in the simplex. Thus each separate polynomial is positive throughout by expansion on convex combinations. This finishes the proof.
