# THM_DET_DELTA

AI-assisted proof for independent review.

[Card THM_DET_DELTA](../claims.jsonl) · [OBJ_DET_DELTA](../objects.yaml) · [Dense triangle application](THM_DENSE_CONDUCTOR.md)

1. **[OBJ_DET_DELTA]** For primitive integer pairs $`x,y`$ write $`n=\det(x,y)`$. Directions modulo $`d`$ coincide iff $`d\mid n`$. On $`\mathcal P_d`$ use counting measure. The projector onto functions summing to zero on every fiber over $`d/p`$ is $`P_d=\sum_{u\mid d}\mu(d/u)E_u`$, $`E_u`$ averaging over reduction to $`u`$, by CRT. With $`K_1=1`$, the matrix $`K_d`$ in the object is evaluation of $`P_d`$ at the sample directions. Thus $`K_d\succeq0`$ and $`K_d/2\preceq J_d\preceq K_d`$ on samples sharing a direction at every prime $`p\le P_0`$ since $`\prod_{n\ge2}(1-n^{-2})=1/2`$.

2. **[1]** Fix $`0<\tau<1/10`$ and $`P_0\ge3`$. For dyadic $`R\ge1`$ let $`M_R=\sup\|\sum_{R\le d<2R} J_d\|_{\mathrm{op}}`$ on distinct primitive pairs as in Step 1 with determinant-one real coordinates $`(r_x,r_x s_x)`$, $`1\le r_x\le1+\tau`$, slopes in one interval of length $`R^2`$. On length $`L`$ the bound becomes $`(1+L/R^2)M_R`$ by partitioning the output of the evaluation map. The same bound holds for a rectangular block on two such intervals, allowing scalar coefficients of modulus at most one per $`d`$, by factoring through the projections and Cauchy–Schwarz.


3. **[1,2, [Theta Sieve 1](../../archive/legacy/theta-sieve/README.md#1-the-theorem)]** $`M_R\ll R^{7/4+o(1)}`$. For $`\sum_{d\sim R}\|g_d\|_2^2=1`$ evaluate $`\sum P_dg_d`$ on a sector, inside an ellipse of area $`O(R^2)`$ by shearing away the middle slope. Inputs of size $`\le R^{-3/4}`$, projected separately, have sup $`\le R^{-3/4+o(1)}`$ by Step 1, hence squared output $`\le R^{3/2+o(1)}`$ by Theta Sieve. Remaining columns are projected delta functions, $`b_e`$ columns at $`e`$, $`\sum b_e\le R^{3/2}`$. Against one column at $`d`$, their absolute Gram row sum at $`e`$ is $`\le R^{o(1)}\min(R,b_e(d,e))`$. Indeed each $`u\mid d`$ summand has size $`\le u/d`$ at $`O(1+R^2/u)`$ points by slope spacing, and all $`e`$ columns have absolute sum $`\le R^{o(1)}`$ there. Against one $`v\mid e`$ summand the bound is $`O(uv(1+R^2/[u,v])/(de))=O((d,e))`$ using the intersection modulus lcm. Take geometric means and use $`\sum_{e\sim R}(d,e)\le R^{1+o(1)}`$ and Cauchy–Schwarz.

4. **[OBJ_DET_DELTA]** For $`Q\ge1`$, summing the Ramanujan sums $`c_q(n)`$ over $`q\mid l`$ gives $`l1_{l\mid n}`$. Thus

```math
\sum_q q^{-1} c_q(n)(a(q/Q)-W(n/(qQ)))=1_{n=0}\sum_l w(l/Q).
```

Expand and group by $`l=qj`$. For $`n\ne0`$ the terms cancel by $`l\leftrightarrow |n|/l`$. Convergence follows from $`W(t)=O(t^2)`$ at zero.


5. **[1,4]** $`c_q(n)/q=\sum_{de=q,(d,e)=1}\alpha_e J_d(x,y)`$, where $`\alpha_e=\mu(e)/\prod_{p\mid e}p(p+1)`$ if $`e`$ has no primes $`\le P_0`$, zero otherwise. Use $`c_{p^j}(n)/p^j=1_{p^j\mid n}-p^{-1}1_{p^{j-1}\mid n}`$ and the common small-prime directions. Thus $`\alpha_1=1`$, $`|\alpha_e|\le e^{-2}`$.

6. **[4]** $`a(x)=x^2/(4\sinh^2(x/2))`$ is decreasing with $`1-a(x)\ll\min(1,x^2)`$. $`h=1-W`$ has rapid decay with every fixed logarithmic derivative by Poisson summation on $`W(t)=t^{-1}\sum_j\phi(j/t)`$ for $`t>0`$, $`\phi(y)=1_{y>0}y^{-3}e^{-1/y}`$ of integral one. Logarithmic differentiation replaces $`\phi`$ by $`-\phi-y\phi'`$ of integral zero. At zero $`W`$ is twice continuously differentiable with leading quadratic term, also after fixed logarithmic derivatives, by its series. At $`\xi\ne0`$ Fourier transformation with exponent $`-2\pi i t\xi`$ and Poisson give

```math
\widehat h(\xi)=-\sum_{j\ge1}\widehat w(j\xi)
  =2-|\xi|^{-1}\sum_{n\ge1} w(n/|\xi|)
  =2(1-z^3\cosh z/\sinh^3 z)\ge0,\quad z=1/(2|\xi|).
```

The first equality holds against smooth compact tests away from zero by bounded partial sums of $`W`$ and locally uniform convergence of the transforms by two integrations by parts. Positivity follows from nonnegative odd Taylor coefficients of $`\sinh^3 z-z^3\cosh z`$, using $`\sinh(3z)`$. Thus $`h`$ is positive definite.


7. **[2,6]** In a sector of slope length $`D^2`$, sum $`J_d`$ over $`d\sim R`$ with arbitrary scalar coefficients of modulus at most one. Multiplying the entries at each $`d`$ by $`h(n/b_d)`$, $`b\le b_d\le2b`$, costs operator norm

```math
O\big(M_R(1+\min(b,D^2)/R^2)\big).
```

Replacing this multiplier by its difference from $`h((s_y-s_x)/b_d)`$ gives an extra factor $`\tau`$. For $`W(n/b_d)`$ with $`b\ge D^2`$ the extra factor is $`(D^2/b)^2`$.

8. **[proof of 7]** Partition slopes into intervals of length $`\min(b,D^2)`$. On two such intervals of index difference $`j`$, use coordinates $`(r_x-1)/\tau,(r_y-1)/\tau`$ and the two relative slope positions, all in $`[0,1]`$. The multiplier and its mixed derivatives up to one in each variable, also once in $`b/b_d`$, are $`O((1+|j|)^{-4})`$ with the indicated extra factors. Use $`n=r_xr_y(s_y-s_x)`$, Step 6 and the mean value theorem in the radii. At most two ordinary derivatives in the argument at zero are needed in addition to logarithmic derivatives. Smoothly cut off on a slight enlargement. Fourier coefficients on a fixed larger cube have absolute sum bounded by the same order by Parseval with square weights $`\prod_{i=1}^4(1+m_i^2)`$ and Cauchy–Schwarz. This also holds summing their maxima over $`d`$, by integration of the derivative in $`b/b_d`$. Each mode separates, so Step 2 applies per block. For fixed $`j`$ blocks have disjoint inputs and outputs. Sum over $`j`$.


9. **[3–8]** Fix $`0<\eta<1/4`$, $`B\ge1`$, $`H(R)=R^{1+\eta}\max(1,R/B)^{4/5-\eta}`$, $`M=\sup_R M_R/H(R)<\infty`$ by Step 3. In a sector at dyadic $`D`$ apply Steps 4–5 entrywise with $`Q=S D`$, $`S\ge4`$. The right side is $`O(SD)`$ times the identity. For $`d\ge D`$ the scalar $`a`$ terms dominate $`c\sum_{d\sim D}J_d`$ with absolute $`c>0`$, since $`a`$ decreases and $`\sum_{e>1}|\alpha_e|\le1/2`$. By Step 7 the $`W`$ terms cost

```math
\ll\sum_{R\ge D}\sum_e e^{-2}(D^2/(ReQ))^2 M_R
  \ll S^{-2} M H(D)
```

with dyadic sums over $`R`$ by upper growth exponent $`9/5`$.

10. **[2,5–9]** For $`d<D`$ use $`a-1+h`$. The scalar errors cost

```math
\ll\sum_{R<D}(D^2/R^2) M_R \sum_e e^{-2}\min(1,(Re/Q)^2)
  \ll_\eta S^{-1} M H(D)
```

since the inner sum is $`O(R/Q)`$ and $`M_R\le M H(D)(R/D)^{1+\eta}`$. At $`e=1`$ drop the PSD product $`J_d(x,y)h((s_y-s_x)/(dQ))`$ by Fourier inversion. The difference costs $`\ll\tau\sum_{R<D} (Q/R)M_R\ll_\eta \tau S M H(D)`$.


11. **[7,9,10]** For $`e>1`$ the remaining $`h`$ cost is

```math
\ll\sum_{R<D}\sum_{e>P_0} e^{-2} M_R\min(ReQ,D^2)/R^2
  \ll_\eta S P_0^{-\eta/2} M H(D)
```

by bounding the minimum by $`(ReQ)^{1-\eta/2}D^\eta`$. Take the supremum over samples and shells, choose $`S`$ sufficiently large, then $`\tau`$ small and $`P_0`$ large. This gives $`M\ll_\eta 1`$ independently of $`B`$. Send $`B\to\infty`$.

12. **[1,2,11]** Apply a determinant-one normalization to put the original samples in a disk of radius $`\sqrt V`$. If collinear there are at most two primitive vectors. Otherwise every radius is $`\ge V^{-1/2}`$. For each dyadic annulus of radius $`L`$ choose $`O_\tau(1)`$ sectors, rotating to make the first coordinate lie in $`[b,b(1+\tau)]`$, $`b\asymp L`$. Divide that coordinate by $`b`$ and multiply the other by $`b`$. The slope length is $`O(L^2)`$. Split by fixed small-prime directions. Step 2 costs $`O_{\tau,P_0}(\log(2R)+V/R^2)`$ units of $`M_R`$ across annuli by summing squared output norms. Use Step 1 and two shells with $`\eta<\epsilon`$.
