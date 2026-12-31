# A marked lattice at a single primitive denominator

<!-- Sprint 10 (29 December 2026) source file chair/marked/frames.md, copied on import. Links to files outside this package were reduced to their text and replay commands removed. Where it disagrees with blueprint.md, the blueprint is the packaged statement. -->

Research draft. Read [the polynomial estimates](polynomial.md) first. The normalization follows Grid §§9–13. The argument here includes its own proof of the estimates needed for the comparison. It works on a single grid. Fixed rational horizontal information is retained even if the sampling denominator is highly composite.

## 1. The comparison

For $`t\in\mathbb R/\mathbb Z`$ use the lattice
$`\Lambda_N(t)=\{(q/N,N(qt+a)):q,a\in\mathbb Z\}`$.
On an oriented determinant-one frame write the top row as $`Q=q/N>0,R=v/N`$, and the bottom row as $`z=N(qt+a),w=N(vt+b)`$, so $`qb-va=1,\ w=(1+Rz)/Q`$. For a fixed smooth compactly supported $`f(Q,R,z)`$ inside $`Q>0`$ and real polynomial $`P_N(q,v)`$ of bounded degree with arbitrary coefficients, sum over all such frames to make

```math
F_N(t)=\sum_{qb-va=1,\ q>0} f(q/N,v/N,N(qt+a))e(P_N(q,v)).
```

Each lattice has a bounded number of bases in the compact support, by discreteness of the integral basis changes and boundedness of the chart matrices and inverses.

Let $`D\ge1`$ be integral, $`\beta>0`$ real, $`j`$ uniform on units modulo $`D`$ (zero for $`D=1`$), $`u`$ independent uniform on $`[-1,1]`$. Put

```math
s=(j+\beta u/N)/D,\quad \lambda=D/N,\quad H=\lambda+\beta.
```

For $`N,H\to\infty`$ and intervals $`I\subset[-1,1]`$ we claim

```math
\mathbb E[1_{u\in I}F_N(s)]-\frac{|I|}{2}\int_0^1 F_N(t)\,dt=o(1). \tag{F}
```

The convergence is uniform over the coefficients, the interval and the two parameters in this sequential regime. We can fix $`I`$ throughout by taking limits of its endpoints and using the uniform bound.

## 2. High $`H`$

Choose an integer $`l\ge2`$ greater than the degree and put $`\sigma=2^{-l-3}`$. Use this argument for $`H\ge N^{1-\sigma}`$. Completing $`a=-\bar v\bmod q`$ and integrating over the lifts gives

```math
\widehat F_N(h)=N^{-2}\sum_{q>0,v\in\mathbb Z,\ (q,v)=1}
e(P_N(q,v)-h\bar v/q)
\int f(Q,R,z)e(-hz/(Nq))\,dz/Q.
```

Here $`q\asymp_f N,\ |v|\ll_f N`$. The integral and its variation in $`R`$ are $`O_f((1+|h|/N^2)^{-2})`$, using integration by parts in $`z`$ also after differentiating in $`R`$. This gives the same trivial bound on the Fourier coefficient. For $`0<|h|\le N^8`$, [Polynomial §1](polynomial.md) and partial summation improve the bound by $`N^{-2\sigma+o(1)}`$, splitting the $`v`$-interval into $`O_f(1)`$ pieces. The exceptional $`N^{3/4+o(1)}`$ moduli are included.

By Möbius inversion of the primitive numerator condition, the absolute multiplier for frequency $`h\ne0`$ in the average in (F) is at most

```math
\frac{\sum_{a\mid(D,h)}a}{\varphi(D)}
\min(1,ND/(\beta|h|)).
```

If $`D\ge N^3`$, summing the trivial Fourier bound on nonzero multiples of $`a`$ costs $`O_f(N^2/a)`$, giving total error $`O_f(N^2\tau(D)/\varphi(D))=o(1)`$. Otherwise discard $`|h|>N^8`$ at cost $`O_f(N^{-4})`$ using multiplier at most one. Summing either the decaying Fourier bound or the harmonic sum from smoothing, the rest costs at most

```math
N^{-2\sigma+o(1)}\frac{\tau(D)\log N}{\varphi(D)}\min(N^2,ND/\beta)
  \ll N^{-2\sigma+o(1)}N/H=o(1).
```

The zero frequency is exactly the integral term in (F).

## 3. Low $`H`$, two primitive pairs

Suppose $`H<N^{1-\sigma}`$. Put $`c=\lambda/H`$. At $`s`$ set

```math
x=bD+vj,\qquad y=-aD-qj,\qquad xq+yv=D,\quad ax+by=-j.
```

The matrix of the last two equations is unimodular, so $`\gcd(x,y)=1`$. Conversely given primitive $`(x,y)`$ and primitive $`(q,v)`$ with $`xq+yv=D`$, all completions of $`qb-va=1`$ differ by multiples of $`(q,v)`$. Thus exactly one completion gives $`0\le j<D`$, automatically a unit. Set $`X=x/H,\ Y=y/H`$. The sampling average becomes

```math
\frac1{\varphi(D)}\sum_{(x,y)\ {\mathrm{primitive}}}
\sum_{\substack{(q,v)\ {\mathrm{primitive}}\\xq+yv=D}}
e(P_N(q,v)) K(X,Y;Q,R),
  \quad
K=\tfrac12\int_I f\left(Q,R,\frac{Q(1-c)u-Y}{c}\right)\,du, \tag{1}
```

with $`f=0`$ outside its chart. On the supporting line $`XQ+YR=c`$, $`Y=Q(1-c)u-cz,\ X=cw-R(1-c)u`$, so $`|x|,|y|\ll_f H`$.

Along every line the sup and total variation of $`K`$ are $`O_f(c)`$. For $`c\ge1/2`$ differentiate in $`Q,R`$ on the compact chart. For $`c<1/2`$ substitute $`z`$ to get

```math
K=\frac{c}{2Q(1-c)}
\int f(Q,R,z)1_{(Y+cz)/(Q(1-c))\in I}\,dz.
```

At fixed $`z`$ the indicator has bounded variation along the line because $`Q>0`$ is affine in the line parameter and the numerator is fixed.

## 4. A large contribution forces rational coefficients

Let $`r_0=\sqrt{x^2+y^2}`$ and $`L=N/r_0\gg_f N^\sigma`$. The solutions have step $`(y,-x)`$, and we can choose a base solution so the relevant parameters have absolute value $`O_f(L)`$. On the line $`(q,v)`$ is primitive precisely when the parameter $`t`$ avoids one residue at each prime dividing $`D`$. This is a single translate of $`(t,D)=1`$ by CRT, also when a coordinate of $`(x,y)`$ is zero. Indeed modulo each such prime the affine line contains the origin and the step is nonzero.

The number of allowed parameters on this range is $`O_f(L\varphi(D)/D)`$, by inversion with error $`O(\tau(D))`$, since $`D<N^{2-\sigma}\le L^{O_f(1)}`$ eventually. By §3 the normalized absolute contribution of this line is at most $`O_f(cL/D)=O_f(1/(H r_0))`$. Hence $`r_0\le\rho H`$ costs $`O_f(\rho)`$ by shells. If the absolute average in (1) stays away from zero, there must be $`\gg H^2`$ lines with $`r_0\asymp H`$ and absolute contribution $`\gg H^{-2}`$. On each, partial summation produces a sieved exponential sum of size $`\gg L\varphi(D)/D`$ on an interval.

If $`P`$ has degree $`d\ge1`$ and homogeneous top part $`P_d`$, the leading line coefficient is $`P_d(y,-x)`$. [Polynomial §2](polynomial.md) gives

```math
\|mP_d(y,-x)\|\ll (H/N)^d
```

on these lines, with a common bounded $`m`$ by taking a fixed lcm. [Polynomial §3](polynomial.md) in two variables now puts every degree-$`d`$ coefficient within $`O(N^{-d})`$ of a bounded-denominator rational.

For $`d\ge2`$, pass to a subsequence on which the rational parts modulo one are fixed and the residual coefficients multiplied by $`N^d`$ converge. Absorb the residual polynomial phase into $`f`$, at $`o(1)`$ cost by the absolute estimates, and expand the rational phase as a finite Fourier series in $`q,v`$ modulo a fixed integer. Some new average remains large with degree at most $`d-1`$. The added linear frequencies are bounded rationals. Descending through $`d=1`$ proves that every nonconstant coefficient of original degree $`i`$ is within $`O(N^{-i})`$ of a bounded-denominator rational. This argument also works if some top coefficients vanish. A constant phase is immaterial.

## 5. Uniform time has the same rational restriction

The time integral in (F) has the formula in §2 at $`h=0`$. Möbius inversion on $`(q,v)`$ has absolute tail $`O_f(1/M)`$ above a fixed divisor cutoff $`M`$, by bounding multiples in the chart. Thus if the integral stays large, a bounded divisor $`b`$ gives a large two-variable average on $`q=bq',v=bv'`$. There are $`\gg N`$ values of $`q'`$ for which a $`v'`$ sum has size $`\gg N`$, after removing the smooth weight by partial summation. Apply Polynomial §2 with $`D=1`$ on each such slice to every positive-degree coefficient in $`v'`$. After a bounded common multiplier, the degree-$`i`$ coefficient as a polynomial in $`q'`$ is within $`O(N^{-i})`$ of integers on those slices. Polynomial §3 gives precision $`O(N^{-i-j})`$ on its $`q'^j`$ term. Swap the coordinates to include pure powers of $`q'`$. Undo the bounded dilation to obtain the same restriction as in §4.

## 6. Fixed residue tests

If (F) fails, at least one of its two averages stays large on a subsequence. By §§4–5 pass to a further subsequence and absorb all residual phases into $`f`$ as before. It suffices to compare with the restriction of $`(q,v)`$ to one residue pair modulo a fixed $`M`$. Call a pair primitive modulo $`M`$ if its entries together with $`M`$ have gcd one. Only such pairs matter.

For a primitive line $`(x,y)`$, among primitive residue pairs $`(q,v)\bmod M`$ with $`xq+yv=D\bmod M`$, let $`\pi_{x,y}`$ be the fraction satisfying the restriction. There are exactly

```math
M\prod_{p\mid(M,D)}(1-1/p)
```

such primitive residue pairs before the restriction. The line parameter visits each pair on the unrestricted modular line once modulo $`M`$, with one forbidden class at each $`p\mid(M,D)`$. Other primes of $`D`$ act independently by inversion. Therefore in the line sum of (1) we can replace primitivity and the residue test by the factor $`\pi_{x,y}\varphi(D)/D`$ multiplying the integral in the real line parameter, with error $`O_{f,M}(c\tau(D))`$ before normalization. This follows by summing a function of bounded variation on arithmetic progressions. Summing over lines costs $`O_{f,M}(c H^2\tau(D)/\varphi(D))=o(1)`$.

Write $`d\ell`$ for Euclidean arclength. Since the parameter spacing on the scaled line is $`r_0/N`$, the result is

```math
H^{-2}\sum_{(x,y)\ {\mathrm{primitive}}}\pi_{x,y} J_c(x/H,y/H)+o(1),
  \qquad J_c(X,Y)=\int_{XQ+YR=c}\frac{K\,d\ell}{c\sqrt{X^2+Y^2}}. \tag{2}
```

## 7. The mesh and both degeneracies

The $`J_c`$ have bounded support and majorant $`O_f(1/\sqrt{X^2+Y^2})`$. Within radius $`\rho`$ this costs $`O_f(\rho)`$ also on any normalized mesh omitting the origin. After extraction $`c\to c_0\in[0,1]`$. Use $`Y\ne0`$ and integrate in $`Q`$, eliminating $`R`$ with factor $`1/|Y|`$. At $`c_0>0`$ convergence holds along moving mesh points by the original expression for $`K`$. At $`c_0=0`$ use the transformed expression in §3, with limiting restriction $`Y/Q\in I`$. Its boundary in $`Q`$ is null for $`Y\ne0`$. Hence mesh step functions converge almost everywhere off the origin, on any fixed residue class. The same proof allows fixed dilations of that mesh. Moreover for every $`c>0`$,

```math
\int J_c(X,Y)\,dX\,dY=\frac{|I|}{2}\int f(Q,R,z)\,\frac{dQ\,dR\,dz}{Q}.
```

Indeed for fixed $`Q,R`$, eliminate $`X`$ with factor $`1/Q`$ using the line constraint, then integrate in $`Y`$ with Jacobian $`c`$. This is just Fubini after one linear change of variables.

By inversion, each primitive residue class modulo $`M`$ has the same asymptotic share of the primitive sum. For a primitive class the common-divisor variable must be coprime to $`M`$, so the density is $`M^{-2}\sum_{(b,M)=1}\mu(b)/b^2`$. The absolute tail past $`b>L_0`$ is $`O_f(\sum_{b>L_0} b^{-2})`$ by the same shell estimate with mesh $`b/H`$, including coarse meshes. Taking $`D\bmod M`$ fixed on a subsequence, the uniform average of $`\pi_{x,y}`$ over primitive residue pairs equals the fraction of all primitive pairs satisfying the restriction. Indeed the count preceding (2) is constant on primitive $`(x,y)`$, and by symmetry the same count holds with the two pairs exchanged. This is also the fraction in the uniform-time mesh from §2 with $`h=0`$. Both total primitive densities are $`1/\zeta(2)`$. This proves (F).

## 8. Passing to grid events

Without the polynomial, the uniform-time frame integral in §2 gives the lattice measure with chart density $`\zeta(2)^{-1}dQ\,dR\,dz/Q`$. Here are the needed compactness details. For uniform time the chance of a nonzero vector shorter than $`\epsilon<1`$ is at most $`2\epsilon^2`$, by the union bound over $`1\le q\le\epsilon N`$. A shortest vector has bounded length by pigeonholing the first $`\lceil N\rceil+1`$ multiples. Off the short-vector exception it has a basis partner of bounded length by reducing the partner along this primitive vector and using area one. Thus the laws are tight. Compact sets of lattices can be covered by finitely many charts admitting local choices of a frame with $`Q>0`$. This follows by discreteness of integer basis changes and compactness. A smooth partition of unity subordinate to these charts gives the comparison for compact functions of the lattice, and mass one in the limiting measure. The sampled law is tight by (F) applied to such cutoffs with $`I=[-1,1]`$. Bounding a restricted sample by the full sample suffices for other $`I`$.

On a fixed compact chart any vector in a bounded rectangle is among a fixed finite set of integer combinations of the basis columns, by bounded inverses. Its horizontal index is $`a q+b v`$ for fixed integers $`a,b`$. A nonzero such vector has no atom on any specified horizontal or vertical coordinate, by the chart density. Therefore the comparison applies to Boolean tests on its real coordinates in intervals, even varying intervals by extraction of endpoints. Finite products of continuous functions of polynomial phases of the horizontal indices follow by trigonometric approximation and (F), since each Fourier term is a polynomial in $`q,v`$ of bounded degree.

To allow intervals in these phase coordinates without falsely assuming atomlessness, consider the polynomial $`P(q,v)`$ of a single such coordinate on this chart. Pass to subsequences. If all nontrivial Fourier modes vanish against smooth chart functions, its marginal is uniform modulo one on the chart and the boundary is harmless in both laws. Otherwise §§4–5 (using §5 for high $`H`$ by §2) applied to a nonzero fixed mode give a fixed rational polynomial modulo one plus a polynomial in $`Q,R`$ with bounded real coefficients, including the constant reduced modulo one. Split into finitely many residue pairs. On each cell the interval test becomes a bounded number of real polynomial inequalities in $`Q,R`$. Normalize each nonzero comparison polynomial by its largest coefficient and extract limits. The limiting nonzero polynomials have null zero sets in the continuous chart. Identically zero comparisons are decided exactly by the endpoint convention along the subsequence. These tests can thus be approximated by continuous ones, using (F) with rational linear phases to identify the measure on each residue cell. This treats atoms, shrinking intervals and exact congruences. Boundedly many tests can all be handled along the same subsequence, with the error in their Boolean combination bounded by the sum of the individual errors. Remove the compact cutoff. No bound depending on a growing number of marks has been shown.
