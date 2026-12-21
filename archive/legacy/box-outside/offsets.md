# The nonzero offsets

[Theorem](README.md) · [Rational vectors](arcs.md) · [Remaining integral](remainder.md)

We work on (17) with $`k\ne0`$. Recall the parameters and bounds from [Rational vectors](arcs.md). On each dyadic part set

```math
q\asymp Q,\qquad 1+|\Delta|\asymp R,\qquad
B_*=\frac M Q,\qquad A=\frac{B_*}R\gg H^\tau,\qquad
0<|k|\ll H/A.
```

For $`i=1,2`$ consider the squared integral

```math
\frac N M\int A |G_i(u;M)|^2\,du. \tag{21}
```

The integral here is over just this dyadic part. We prove it is $`\lesssim1`$ in either role and saves a fixed power in the first role. These bounds hold for every choice of signs in [the pair condition (10)](transfer.md#3-divisibility-data). Hence by (18), Cauchy–Schwarz and $`0\le E_d\le1`$, the nonzero offsets in (12) save a fixed power. This remains true after all dyadic sums and after summing $`|\alpha_\ell|/d`$.

## 1. Writing the phase

Use $`W`$ for the current list of distinct labels $`w=w_i`$, $`b_w`$ for their coefficients, and $`\phi`$ for the multiplier test, so the harmonic index $`m`$ has $`|m|\asymp_*M`$. Choose $`J_w\in\mathbb Z^2`$ with $`s\cdot J_w=w`$. By adding a multiple of $`K`$ we may write

```math
J_w=i_w K/H+Y_w,\qquad i_w\in\mathbb Z,\quad |i_w|\ll H,\qquad
|Y_{w,l}|\lesssim L_l.
```

Indeed in coordinates divided by $`L_l`$, the distance of the line from zero is $`|w|/|(s_l L_l)_l|\lesssim1`$. The kernel vector has scaled length comparable to $`H`$. Choose the representative nearest the perpendicular foot along the line and round the coefficient of $`K/H`$ to an integer.

Reduce $`m/q=r/f`$ with $`f>0`$, and work dyadically with $`f\asymp D_*`$. Thus $`f\mid q`$ and $`|r|\asymp_* B_* f`$. Write

```math
b=r a\bmod f,\qquad T=(m/M)\Delta,\qquad n=r k.
```

The vector $`b`$ is primitive modulo $`f`$, meaning $`(b_1,b_2,f)=1`$. We have

```math
\sigma\cdot T=\frac n{fH},\qquad n\equiv-K\cdot b\bmod f,\qquad
e(mwu)=e\left(\frac{b\cdot J_w}{f}\right)
e\left(\frac{i_w n}{fH}\right)e\left(T\cdot\frac{Y_w}L\right).
\tag{22}
```

This follows on substituting (17) and $`k=qH\sigma\cdot\Delta/M`$. The common integer $`n`$ is nonzero. Let $`V_{f,b,n}(T)`$ be the sum of the rightmost product in (22) against $`b_w/N`$ over the labels.

## 2. A squared integral

Write $`\mathcal E_{D_*}`$ for (21) with the sum defining $`G_i`$ restricted to this band of $`f`$. We can add the square roots of these quantities. We claim

```math
\mathcal E_{D_*}\lesssim\frac{1}{H D_* R}
\sum_{f\asymp D_*}\ \sum_{b\bmod f\ {\mathrm{primitive}}}
\sum_{\substack{0<|n|\lesssim f H R\\ n\equiv-K\cdot b\bmod f}}
\int_{\substack{\sigma\cdot T=n/(fH)\\ |T|\lesssim R}}
|V_{f,b,n}(T)|^2\,dT_\parallel. \tag{23}
```

In ranges with $`\lesssim`$ we use fixed subpower enlargements sufficient for the supports just described. The line coordinate $`T_\parallel`$ is measured in a unit direction orthogonal to $`\sigma`$.

Indeed at each $`q`$ the number of possible $`m`$ costs $`\lesssim B_* D_*`$ by the divisor bound. Apply Cauchy–Schwarz in $`m`$. At fixed $`a\bmod q,k`$ the line in $`\Delta`$ is traversed at most once as in [the exceptional set count](cells.md#1-two-rational-neighborhoods), with $`du\asymp d\Delta_\parallel/(NH M)`$. Passing to $`T_\parallel`$ costs at most a subpower. For fixed $`f,b,r,k`$ at each $`q`$ divisible by $`f`$, the possible $`a`$ cost at most $`q/f`$. In fact $`a\bmod f`$ is fixed and $`K\cdot a\bmod q`$ is prescribed, with $`K`$ primitive. Summing over $`q`$ gives $`O((Q/D_*)^2)`$. The number of pairs $`r,k`$ with $`rk=n`$ is subpower by the divisor bound at the nonzero integer $`n`$. The resulting prefactor in (23) is

```math
\frac{A}{H M^2}\, B_* D_*
  \left(\frac Q{D_*}\right)^2=\frac1{H D_* R}.
```

## 3. Orthogonality across the parallel slices

At fixed $`f,b,T_\parallel`$ use $`z=\sigma\cdot T`$ as the other real variable. In each unit interval in $`z`$ the relevant points $`n/(fH)`$ have spacing $`1/H`$. Write

```math
V_{f,b,n}(T)=\sum_j e(jn/(fH))\,C_j(T),\qquad
C_j(T)=\frac1N\sum_{i_w=j} b_w\,e(b\cdot J_w/f+T\cdot(Y_w/L)).
```

For each such $`n`$ bound the squared value at $`z=n/(fH)`$ by a constant times the integral over the unit interval of the squared function and its squared first derivative in $`z`$, **holding the phase involving $`n`$ fixed**. This is the one-dimensional Sobolev evaluation bound. Sum in $`n`$. At each fixed $`T`$ the sampled sum of squares of the trigonometric polynomial is at most a constant times $`H\sum_j |C_j(T)|^2`$, and likewise for the derivative coefficients. Indeed use the evaluation bound on intervals of length $`1/H`$ about the sample points, then Parseval and $`|j|\ll H`$ to pay for differentiation of the polynomial in its phase variable. The intervals have bounded overlap on the circle, also for nonintegral $`H`$.

Integrate the result over $`T`$, including the unit intervals meeting the support. The change of coordinates costs a bounded factor since $`|\sigma|\asymp1`$. For $`C_j`$ and for its $`z`$ derivative, the absolute value is that of a Fourier polynomial in $`b/f+T/L`$ with frequencies $`J_w`$ at $`i_w=j`$ and coefficients $`\lesssim1/N`$. For the derivative the extra factors are bounded by a constant times $`|Y_w/L|`$. The common phase has modulus one in both cases.

The boxes $`b/f+[-R',R']^2/L`$ with $`R'\lesssim R`$ have overlap

```math
\lesssim 1+D_*^2 R/L_{\min}. \tag{24}
```

To see this, take one center $`b_0/f_0`$ at a shared point and use compatible lifts. The integral differences $`b f_0-b_0 f`$ have size at most $`J\ll D_*^2 R'/L_{\min}\ll D_*`$. They belong to the lattice $`\mathbb Z b_0+f_0\mathbb Z^2`$ of index $`f_0`$ by primitivity. In a box of radius $`J`$ the number of points is $`O(1+J+J^2/f_0)`$. For a direct count use parallel lines along a shortest nonzero lattice vector of length $`l`$. When $`l\ll J`$, the number is $`O((1+J/l)(1+Jl/f_0))`$ by the determinant spacing. Otherwise only boundedly many points occur. Each difference prescribes $`f\bmod f_0`$ by primitivity of $`b_0`$ modulo $`f_0`$, giving boundedly many $`f`$ and then a unique lift. This proves (24).

Since $`dT=N\,d(T/L)`$, Parseval now bounds the sum-integral in (23) by $`\lesssim H(1+D_*^2R/L_{\min})`$. Here the squared coefficients summed over the slices are $`\lesssim1/N`$ because the $`J_w`$ are distinct. We get

```math
\mathcal E_{D_*}\lesssim
  \frac1{D_*R}+\frac{D_*}{L_{\min}}. \tag{25}
```

The second term saves a fixed power since $`D_*\ll Q\ll H`$.

## 4. A saving from the first label

It remains to save a power for the first list when $`D_* R\le H^\nu`$ for a sufficiently small fixed $`\nu>0`$. Choose $`0<\xi<\min(\omega/4,1/4)`$. The exclusion (6) inherited by $`w_1`$ with exponent $`\omega/2`$ implies

```math
\left\|l\, i_w/H\right\|\ge H^{\xi-1}
  \qquad (1\le l\le H^\xi). \tag{26}
```

The norm here denotes distance to an integer. Otherwise subtract the nearest integral multiple of $`K`$ from $`l J_w`$. The resulting coordinates have size $`\lesssim H^\xi L_j`$ and represent $`lw`$, contrary to the exclusion.

At each arc, fix $`f`$ and a reduced class $`r\bmod f`$. Then $`m=q(l+\beta)`$ for a fixed fractional part $`\beta`$ and all integers $`l`$. The phase from $`a/q`$ is constant for the class. Poisson summation in $`l`$ bounds the absolute value of this sum at each label by

```math
\lesssim B_*
  \left(1+B_*
  \left\|\frac qM\Delta\cdot(J_w/L)\right\|\right)^{-J}
```

for each fixed $`J`$. The expression inside the norm equals $`k i_w/H+O(H^{o(1)}/A)`$. Fix $`0<\delta<\xi/2`$ and write

```math
U_k=\frac1N\#\{w:\|k i_w/H\|\le A^{-1+\delta}\}.
```

Since $`A\gg H^\tau`$ we can take $`J`$ sufficiently large, giving a bound $`\lesssim B_* D_*^2(U_k+A^{-10})`$ after summing over classes and labels with their weights. At each $`q,k`$ there are at most $`q`$ numerators by primitivity of $`K`$, and each line has length $`O(R)`$ in the $`\Delta`$ variables. Using $`U_k\ll1`$ in the square gives

```math
\mathcal E_{D_*}\lesssim R D_*^4
  \left(A^{-10}+
  \frac A H\sum_{0<|k|\ll H/A} U_k\right). \tag{27}
```

Indeed the factor before the sum over $`k`$ is $`A Q^2 R B_*^2 D_*^4/(H M^2)`$.

For each $`w`$ count the lattice points $`(k,k i_w/H-l)`$ with $`0<|k|\ll H/A`$ and second coordinate of modulus at most $`A^{-1+\delta}`$. If they span the plane, their number is bounded by a constant times the area of this rectangle, since the lattice is unimodular. For example, triangulate their convex hull using all points, each nondegenerate triangle having area at least $`1/2`$. If they lie on a line through zero, use the primitive generator with positive first coordinate $`r`$. For $`r>H^\xi`$ the number is $`O((H/A)H^{-\xi})`$. For $`r\le H^\xi`$ the second coordinate has modulus at least $`H^{\xi-1}`$ by (26), giving at most $`O(A^{-1+\delta}H^{1-\xi})`$ points. Hence

```math
\frac A H\sum_{0<|k|\ll H/A}U_k
  \ll A^{-1+\delta}+A^\delta H^{-\xi}.
```

This saves a fixed power uniformly by $`H^\tau\ll A\le H`$. Taking $`\nu`$ sufficiently small, (27) saves a power for $`D_*R\le H^\nu`$, while (25) does so for larger $`D_*R`$. This proves both assertions about (21).

We turn to the [remaining integral](remainder.md) off (17).
