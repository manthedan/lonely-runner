# Preventing concentration on the contact set

[Main results and proof index](README.md)

## 5. Producing contacts and a conserved matrix

For positive integers $`m`$ let $`J_m`$ consist of the retained rows with $`1/m\le l_i\le m`$ and $`k_{L_i}\le m`$. Put a unit atom at each direction represented by at least one of their center lines meeting the closed unit disk about a uniform base point. Denote the expectation of this random measure by $`\xi_{m,N}`$. Its mass is at most $`2m`$ by the raw center means. Pass to weak limits $`\xi_m`$ simultaneously for all $`m`$. They are increasing in $`m`$.

In the case $`\sup_m \xi_m(\mathrm{all})=\infty`$, compactness of the direction circle gives a direction $`e`$ such that $`\sup_m\xi_m(V)=\infty`$ in every open neighborhood $`V`$ of $`e`$. Otherwise choose any $`e`$. Take a compact length interval $`[1/K,K]`$, $`K>1`$, a fixed bound on $`k_{L_i}`$, and a set of directions bounded away from the perpendicular to $`e`$, so that the collection $`P`$ of rows in this window satisfies

```math
M_P=\frac2N\sum_{i\in P}b_i b_i^T\succeq aI,\qquad 0<a<1 \tag{11}
```

for large $`N`$. This is possible using continuity cutoffs, nonatomicity, and two distinct directions in the support away from that perpendicular. Fix a small neighborhood $`V`$ of $`e`$, oriented toward $`e`$, and $`\tau>0`$ such that for every $`i\in P`$ and every unit $`b`$ in this neighborhood, $`|b_i\cdot b|\ge\tau`$, with sign independent of $`b`$ for fixed $`i`$.

Fix a parameter $`0<\epsilon<1/4`$, to be chosen small, and put $`d_i=1-\epsilon\mathbf1_{i\in P}`$. On the plane take a $`C^{1,1}`$ function $`f`$ satisfying

```math
D^2 f=I-\sum_i d_i Y_i b_i b_i^T,\qquad
A=\mathbb E D^2 f=(1-n/N)I+\epsilon M_P.
\tag{12}
```

It can be written as $`\tfrac12 x^T A x`$ plus a periodic function. Indeed subtract the mean $`2/N`$ from each one-variable strip indicator in its unit normal coordinate, integrate twice with periodic boundary conditions, and subtract the resulting functions with weights $`d_i`$. For each fixed $`\epsilon`$ and all sufficiently large $`N`$,

```math
a\epsilon I\preceq A\preceq 2\epsilon I.
```

Let $`v`$ be the convex envelope of $`f`$, that is, the largest convex minorant on the whole plane, and set $`H=D^2v`$. We give details of the properties used below.

* The quadratic growth is coercive. At each $`x`$ a supporting plane of $`v`$ touches $`f`$ on a compact set whose convex hull contains $`x`$. In fact, for its slope $`p`$, the intercept is $`\min_y(f(y)-p\cdot y)`$ by maximality. If $`x`$ were separated from the convex hull of the minimizers, perturbing $`p`$ slightly toward the separating direction would raise the value of the resulting minorant at $`x`$. This follows by taking minimizers for the perturbed slopes, which stay bounded and accumulate on the old minimizers. By the planar convex hull theorem at most three contact points suffice to express $`x`$ as a convex combination.
* Translating the envelope by a period adds the same affine function as for $`f`$. Thus $`v-\tfrac12 x^T A x`$ is periodic. At a convex combination as above, translate all the contact points by $`\pm h`$ and use $`D^2 f\preceq I`$. It follows that $`0\le v(x+h)+v(x-h)-2v(x)\le |h|^2.`$ In particular $`v`$ is $`C^{1,1}`$ and $`0\preceq H\preceq I`$ almost everywhere. For example convolution gives these Hessian bounds for smoothings, with uniformly Lipschitz gradients which converge locally to the gradient of $`v`$.
* Away from contact, $`v`$ is affine along a nontrivial segment through the point, by the convex combination. Hence $`\det H=0`$ there almost everywhere. On the contact set $`H=D^2 f`$ almost everywhere, since the two gradients agree there and derivatives of Lipschitz functions agreeing on a measurable set agree at almost every density point of that set.
* We have $`\mathbb E H=A`$ and $`\mathbb E\det H=\det A`$. For the determinant, expand about $`A`$. The integral of the determinant of a periodic Hessian is zero by integration by parts. Smooth first and pass to the limit in $`L^2`$ for the second derivatives.

Define

```math
S=\epsilon^{-1}\operatorname{cof}H,\qquad
m=\operatorname{tr}S,\qquad
\rho=\epsilon^{-2}\mathbf1_{D^c}\det H.
```

The symmetric matrix $`S`$ is positive semidefinite and divergence free in the distributional sense by commutation of partial derivatives. Cofactors in dimension two are linear, so

```math
\mathbb E m\le4,\qquad \mathbb E\det S\le4,\qquad
\mathbb E\rho\ge a^2-|D|/\epsilon^2. \tag{13}
```

At almost every point with $`\rho>0`$ there is a supporting plane to $`f`$ and a hit of a row $`i\in P`$. Indeed the point is a contact and a hit from outside $`P`$ would give $`b_i^T H b_i\le0`$. For any active $`i`$, write $`t_i`$ for a unit tangent to its strip. Then $`b_i^T H b_i\le\epsilon`$ and hence

```math
t_i^T S t_i\le1,\qquad
\rho\le b_i^T S b_i\le m. \tag{14}
```

The middle inequality uses $`\det H\le (b_i^T H b_i)(t_i^T H t_i)`$. We can select a retained active row at every such point, up to null sets. In particular the bound on $`\rho`$ involves the normal of an actual strip through the point.

## 6. If a disk sees too many directions

In this section only assume $`\sup_m\xi_m(\mathrm{all})=\infty`$.

For every fixed $`R<\infty`$ and $`\delta>0`$, one can choose $`\epsilon>0`$ so that, for all sufficiently large $`N`$,

```math
\Pr\left\{\int_{B(x,R)}\rho>0\right\}<\delta. \tag{15}
```

To prove this let $`s=1/K`$. At a point $`y`$ of (14) choose $`q=\pm b_i`$ so that the segment $`y+tq`$ for $`0\le t\le s`$ stays within the closure of the active strip. At least one choice works since its half-width is at least $`s`$. Integrating the second derivative along the segment and using the supporting plane gives, for any other row $`j`$,

```math
0\le f(y+sq)-f(y)-s\nabla f(y)\cdot q
  \le \epsilon s^2/2 -d_j(q\cdot b_j)^2
\int_0^s (s-t)Y_j(y+tq)\,dt. \tag{16}
```

This also follows term by term in the one-variable primitives, including segments tangent to a strip.

Consider retained rows in $`V`$ from $`J_T`$ with $`L_0\le l_j\le T`$ where $`L_0>16/(\tau s)`$ is fixed and $`T`$ is large but fixed. Take $`T`$ integral and $`V`$ open. For $`q`$ as above, the projections $`q\cdot b_j`$ all have the same sign and absolute value at least $`\tau`$. A center at signed offset from $`y`$, in that sign, of magnitude in $`[\tau s/8,\tau s/4]`$ forces a crossing in the first half of the segment. More precisely its center time is between $`\tau s/8`$ and $`s/4`$, and the half-time spent in the strip is $`w_j/|q\cdot b_j|\le s/16`$, with $`w_j\le \tau s/16`$ also ensuring the full crossing lies ahead. The last integral in (16) is at least $`s w_j/|q\cdot b_j|`$. Since $`d_j\ge1/2`$, this is impossible if $`\epsilon<\tau/(2sT)`$.

Thus at least one of two fixed signed offset windows at $`y`$ must be empty. Take a fixed mesh in $`B(x,R)`$ with covering radius $`\tau s/64`$ and shorten each window by $`\tau s/64`$ at each end. At a mesh point near $`y`$ the corresponding shortened window is empty too. For each mesh point and each sign, count the **directions** represented by these centers in the shortened window. The indicators for distinct directions are independent in pairs, so the variance of this count is at most its mean. Its limiting lower mean tends to infinity with $`T`$. Indeed the open angular restriction gives lower limit at least $`\xi_T(V)`$ in the offset interval $`[-1,1]`$ before deleting lengths below $`L_0`$, which cost at most $`2L_0`$ in expectation. Cover that interval by a fixed number of translates of the shortened window. The probability for an individual direction to be represented is invariant under translating its offset window, by uniformity of its primitive phase. This proves the divergence of the lower means, and Chebyshev bounds the emptiness probability by their reciprocals in the limit. First take $`T`$ large for the finite mesh, then $`\epsilon`$ small, and finally $`N`$ sufficiently large. This proves (15), also for all sufficiently small fixed $`\epsilon`$.

## 7. Two estimates for large disks

Write $`B_R=B(x,R)`$ in this section, with center arbitrary. All integrals over disks use ordinary area.

**Lemma 1 (normal flux).** For any strip of half-width $`w`$ and normal $`b`$,

```math
\int_{B_R\cap\mathrm{strip}} b^T S b
  \le \frac{Cw}{R}\int_{B_{2R}} m. \tag{17}
```

Take a primitive of its interval indicator in the normal variable, bounded by $`2w`$. Test the equation $`\operatorname{div}(Sb)=0`$ with this primitive times a nonnegative cutoff equal to one on $`B_R`$, supported in $`B_{2R}`$, of gradient norm at most $`C/R`$. The product rule gives (17) since $`|Sb|\le m`$. Lipschitz tests follow by approximation.

Write $`\operatorname{avg}_B`$ for integration with respect to normalized area on $`B`$.

**Lemma 2 (direction at high density).** Let $`H_0>1`$ and $`0<\beta<1`$. Suppose

```math
\operatorname{avg}_{B_r}m\le H_0\qquad(r\ge R).
```

If $`\lambda_{\min}(\operatorname{avg}_{B_{5R}} S)\ge\beta H_0`$, then

```math
\operatorname{avg}_{B_{C_\beta R}}\det S\ge c_\beta H_0^2 \tag{18}
```

for constants depending only on $`\beta`$.

*Proof.* Write $`B_R`$ in scaled coordinates as the unit disk, and put

```math
g(z)=\frac{v(x+Rz)-v(x)-R\nabla v(x)\cdot z}{\epsilon H_0 R^2}.
```

This is convex and nonnegative. In two dimensions $`\operatorname{cof}H`$ is an orthogonal conjugate of $`H`$ by a right angle rotation. Thus $`\operatorname{avg}_{B(0,5)}D^2 g\succeq\beta I`$ and $`\int_{B(0,20)}\Delta g\le400\pi`$.

The gradients on $`B(0,5)`$ are bounded by an absolute constant. In detail, by the divergence theorem the integral of the outward derivative on the circle of radius 20 is at most $`400\pi`$. The derivative there is at least $`g/20`$ by convexity. For $`|z|\le5`$ put $`p=\nabla g(z)`$. The supporting plane at $`z`$ gives $`g(y)\ge p\cdot(y-z)`$ on that circle. On the arc where $`p\cdot y\ge10|p|`$ this is at least $`5|p|`$, giving the bound.

The range of $`\nabla g`$ on the closed disk of radius five has width at least $`c\beta`$ in each unit direction $`u`$. Integrate $`u^T D^2g\,u`$ on the parallel chords in direction $`u`$, using the difference of the endpoint derivatives on each chord. The integral is at least $`25\pi\beta`$ and at most ten times that width. Two points realizing the diameter of the gradient range and a third at distance at least $`c\beta/2`$ from their line therefore form a triangle of inradius at least $`c'\beta`$. Indeed the other two sides are bounded by its diameter.

Let $`p_0`$ be the incenter. For every $`|p-p_0|<c'\beta/2`$ the supporting planes producing the three vertices give

```math
g(y)-p\cdot y\ \ge\ (c'\beta/2)|y|-C.
```

Their constant terms are bounded below by the gradient bound and $`g\ge0`$. On a circle of sufficiently large radius $`C_\beta`$ the right hand side is positive. Thus $`\nabla g`$ on the interior disk contains a disk of radius $`c'\beta/2`$. Its determinant integral there is at least the area of this disk by the area formula for a Lipschitz map. Alternatively smooth $`g`$ on a neighborhood of the disk and add a positive quadratic tending to zero. The strict boundary comparison persists for a slightly smaller disk of slopes. Ordinary change of variables and convergence of the Hessians in $`L^2`$ give the same conclusion. Scaling back proves (18). $`\square`$

We use the centered maximal average $`\mathcal M h(x)=\sup_{r>0}\operatorname{avg}_{B(x,r)}|h|`$. For periodic integrable $`h`$ the bound

```math
\Pr\{\mathcal M h>\lambda\}\le C\mathbb E|h|/\lambda \tag{19}
```

is uniform in the lattice. For bounded radii this follows by selecting disjoint disks whose fivefold dilates cover the level set inside a large square, then dividing by the area of that square and taking its size to infinity. Pass to unbounded radii by monotone convergence. The same estimate holds with $`\ge\lambda`$ by taking levels increasing to $`\lambda`$ from below.

## 8. Few strips with almost the same normal

For any $`\eta>0`$ there is an angular tolerance $`0<\alpha<1/4`$ with the following property. For every $`\xi>0`$ there is a fixed $`R_0\ge K+1`$ so that outside a set $`E`$ of probability at most $`\xi`$, for every $`R\ge R_0`$ and every unit $`e'`$,

```math
\#\left\{\begin{array}{l}
  \text{retained strips from }P\text{ meeting }B(x,5R)\\
  \text{with }|\det(b_i,e')|\le\alpha
\end{array}\right\}\le\eta R. \tag{20}
```

The count includes every lifted center line. We may arrange that the whole disk $`B(x,R)`$ is contained in $`E`$ whenever the indicated count at $`x,R,e'`$ exceeds $`\eta R`$.

To prove this, take a finite covering of all such angular windows by slightly larger fixed windows, each of limiting mass as small as desired and with boundary of mass zero. This is possible by nonatomicity on the compact projective circle. For each larger window let $`J`$ consist of its rows in $`P`$ and let $`W=W_{J,[-R_0,R_0]}`$. By (8), $`\mathbb E(W/R_0)`$ can be made less than $`c\eta/2`$ by the choice of windows, and

```math
\operatorname{Var}(W/R_0)\ll_{P} 1/R_0+o(1).
```

Each strip counted at $`x`$ has its center line within $`6R`$ of $`x`$. Its $`R_0`$-neighborhood in $`B(x,9R)`$ has area at least $`c_1 R R_0`$. Hence failure of the count gives $`\operatorname{avg}_{B(y,10R)} W/R_0\ge c\eta`$ for every $`y\in B(x,R)`$, for an absolute $`c>0`$. Choose $`E`$ to be the union over the windows of the sets

```math
\left\{\mathcal M\left((W/R_0-\mathbb E(W/R_0))^2\right)
  \ge (c\eta/2)^2\right\}.
```

The claimed containment follows by Cauchy–Schwarz. By (19) its probability is as small as desired by choosing $`R_0`$ sufficiently large after the windows, then taking $`N`$ large. This handles all larger disk sizes without summing errors over an unbounded set of scales.

## 9. Ruling out concentration

We prove that contacts cannot be rare on every fixed scale. This section applies in both cases. Fix a small $`\eta`$, choose $`\alpha`$ by Section 8, and let $`\beta>0`$ be small relative to $`\alpha^2`$. Fix a large threshold $`H_0>8`$, then $`\xi`$ and $`R_0`$ as in Section 8. Finally fix $`\delta`$. Consider an arbitrary $`0<\epsilon<1/4`$ and take $`N`$ sufficiently large after these parameters. Suppose for a contradiction at this $`N`$ that

```math
\Pr\left\{\int_{B(x,R_0)}\rho>0\right\}<\delta.
```

Put

```math
U=\left\{x:\sup_{r\ge R_0}\operatorname{avg}_{B(x,r)}m>H_0\right\}. \tag{21}
```

The contribution from its complement is small. Indeed

```math
\mathbb E(\rho\mathbf1_{U^c})
  =\mathbb E_x\operatorname{avg}_{B(x,R_0)}\rho(y)\mathbf1_{U^c}(y)\,dy
  \le 4H_0\delta. \tag{22}
```

By this supposition the inner average is zero except with probability less than $`\delta`$. On a disk where the average is positive take any $`y_0\in U^c`$ in the disk. Its full integral of $`m`$ is bounded by the integral on $`B(y_0,2R_0)`$. Use (21), $`\rho\le m`$ and the area ratio four.

For each $`x\in U`$ choose the largest radius $`R\ge R_0`$ with $`\operatorname{avg}_{B(x,R)} m=H_0`$. This exists by continuity and (13), since large disk averages tend uniformly to the mean for a fixed periodic bounded function. The radii are bounded for fixed $`N,\epsilon`$, with no uniform bound needed. The averages at larger radii are at most $`H_0`$.

In a large square select disjoint disks $`B_R`$ from this family so their fivefold dilates cover $`U`$ in the square. Their total area divided by the area of the square is at most $`4/H_0+o(1)`$ by (13). Here and in the next estimates the error from the boundary of the square tends to zero at fixed $`N,\epsilon`$. We bound the integral of $`\rho`$ on the fivefold dilates.

1. If (20) fails for any $`e'`$ at the center and scale of a selected disk, that disk is contained in $`E`$. On the fivefold dilate the integral is at most $`25H_0|B_R|`$. By disjointness their total normalized contribution is at most $`25H_0\xi`$ in the limit of large squares.
2. If the mean of $`S`$ on $`B_{5R}`$ has smaller eigenvalue at least $`\beta H_0`$, (18) shows that the whole original disk lies in $`\{\mathcal M(\det S)\ge c'_\beta H_0^2\}`$, enlarging the disk of (18) around any point in $`B_R`$. By (13) and (19) this set has probability at most $`C_\beta/H_0^2`$. The contribution is at most $`C'_\beta/H_0`$, again by disjointness and the bound on the fivefold dilate.
3. In a remaining disk take $`e'`$ a principal eigenvector of the average of $`S`$ on $`B_{5R}`$ and $`t'`$ a perpendicular unit vector. First consider those points of positive $`\rho`$ with at least one retained active row $`i`$ as in (14) satisfying $`|\det(b_i,e')|>\alpha`$. For any such row, positivity of $`S`$ gives $`\alpha^2\rho\le2(t')^TS t'+2t_i^TS t_i \le2(t')^TS t'+2.`$ Indeed express $`(b_i\cdot t')b_i=t'-(t_i\cdot t')t_i`$ and apply the squared seminorm of $`S`$. This part of the integral over $`B_{5R}`$ is at most $`2(\beta H_0+1)|B_{5R}|/\alpha^2`$.

   At the other points, (20) leaves at most $`\eta R`$ possible strips. For each one, (14) and (17) bound the integral by $`(CK/R)\int_{B_{10R}}m`$. Their combined contribution is at most $`C K\eta H_0 |B_R|`$.

Dividing by the area of the original square, summing, and letting its size go to infinity gives

```math
\mathbb E\rho\le
  C K\eta+C\frac{\beta+1/H_0}{\alpha^2}
  +\frac{C_\beta}{H_0}+25H_0\xi+4H_0\delta. \tag{23}
```

All constants here are independent of the perturbation $`\epsilon`$. Choose $`\eta`$ small, then $`\alpha`$ as required, then $`\beta`$ small, then $`H_0`$ large, then $`\xi,\delta`$ small to make this less than $`a^2/2`$. Choose $`R_0`$ as required after $`\xi`$. The upper bound contradicts (13) as soon as $`|D|<a^2\epsilon^2/2`$. We have proved that there are fixed $`R_0<\infty`$ and $`\delta>0`$ such that for every fixed $`0<\epsilon<1/4`$ and all sufficiently large $`N`$,

```math
\Pr\left\{\int_{B(x,R_0)}\rho>0\right\}\ge\delta. \tag{24}
```

By Section 6 this excludes the case of unbounded direction counts. We conclude that

```math
\sup_m \xi_m(\mathrm{all})<\infty.
```
