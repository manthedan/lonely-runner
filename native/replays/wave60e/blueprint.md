# Wave 60E · Harmonic taper and weighted extension

Step 1 [definitions]. Write $`\|x\|`$ for circle distance to zero, $`e(x)=\exp(2\pi i x)`$ and
$`\lambda(v)=\min_{0\ne b\in\mathbb Z^k,\ b\cdot v=0}|b|_1`$ for positive integer speeds (empty minimum infinite).
In the quotient by $`\mathbb Rv`$ the unit ball is the image of $`[-1,1]^k`$, giving dual lattice norms $`|b|_1`$ by maximization.
Minimizing over lifts gives distance $`1/2-\max_t\min_i\|v_it+\alpha_i\|`$ from the image of $`\mathbf1/2-\alpha`$ to the projected integer lattice.
Its maximum over shifts is the covering radius. Speeds $`(1,3)`$ attain clearance $`1/2`$ at zero shift but cannot at $`(0,1/2)`$.

## THM_HARMONIC_TAPER

Step 2 [uses 1]. For $`m`$ coordinates take integers $`B,D,M\ge1`$ and $`0\le r_i<1/2`$. For $`1\le j\le D`$ set

```math
H=\sum_{j=1}^D1/j,\quad p_j=1/(jH),\quad a_0=1,\quad a_{\pm j}=-p_j/2,\quad Z=\sum_{j=-D}^D a_j^2,\quad G=B-m/(2HZ).
```

For any coordinate subset $`S`$ use $`a_j=0`$ outside the range and define

```math
T_S(b)=\sum_{n\in\mathbb Z^S}(b-|n|_1)_+\prod_{i\in S}a_{n_i}e(n_i x_i),\qquad T=T_{[m]}(B).
```

Step 3 [uses 2]. Let independent $`X_i`$ have probabilities $`a_j^2/Z`$, so $`\mathbb E|X_i|=1/(2HZ)`$ and $`\mathbb E X_i^2=D/(2H^2Z)`$.
By Parseval and convexity $`\int T^2=Z^m\mathbb E(B-|X|_1)_+^2\ge Z^mG^2`$ for $`G>0`$.
For $`S=[m]\setminus\{i\}`$ put $`U_j=T_S(B-j)`$ and $`V_j=U_0-U_j`$. Their squared integrals are at most $`Z^{m-1}B^2`$ and $`Z^{m-1}j^2`$ by the Lipschitz cutoff.

Step 4 [uses 3]. On $`\|x_i\|\le r_i`$ expand $`T=\sum_{j=1}^D p_j(V_j+(1-\cos(2\pi jx_i))U_j)`$.
With $`h_j=20j^2r_i^2`$ bounding the cosine loss, weighted Cauchy gives $`T^2\le R_i`$ where

```math
C_i=\sum_j p_j(j+Bh_j)=\frac{D+10Br_i^2D(D+1)}H,\qquad
R_i=C_i\sum_j p_j(V_j^2/j+h_j U_j^2/B),\qquad \int R_i\le C_i^2 Z^{m-1}.
```

Step 5 [uses 4]. Put $`W_M(x)=|\sum_{l=0}^{M-1}e(lx)/M|^2`$. It has mean $`1/M`$ and on that arc is at least $`q_i=1-4(M^2-1)r_i^2`$
by averaging $`1-20(l-l')^2r_i^2`$ (mean squared difference $`(M^2-1)/6`$).
For $`G,q_i>0`$ the following test has positive mean under the displayed condition since $`R_i`$ omits $`x_i`$.

```math
P=T^2-\sum_i W_M(x_i)R_i/q_i,\qquad \sum_i C_i^2/(M q_i)<ZG^2.
```

Step 6 [uses 1,5]. This real polynomial is nonpositive on every bad slab, with total Fourier degree at most $`d=2B+M-1`$.
If $`\lambda(v)>d`$, integration along $`x=tv+\alpha`$ kills every nonconstant mode for every shift, proving simultaneous strict clearance.
For $`m=226,D=8,B=51,M=12,r_i=1/227`$ the test passes with $`H=761/280`$, $`Z=11501927/10424178`$ and $`d=113`$.
Dividing by its mean gives a member of $`C_{226,113}(0)`$, refuting part (2) of OPEN_W20B_HIGHER_DEGREE_RESIDUAL (proposed minimum at least 114).

Step 7 [uses 5–6]. Fix $`c,\epsilon>0`$. For $`r_i\le c/m`$ take $`D=M=\lfloor m/\log^2 m\rfloor`$ and $`B=\lceil(1+\epsilon/2)m/(2\log m)\rceil`$ (natural logs).
Then $`H\sim\log m`$ by integral comparison, $`Z=1+O(H^{-2})`$, $`G\sim\epsilon m/(4\log m)`$, $`q_i\to1`$ and $`C_i/G=O(\log^{-2}m)`$ uniformly.
Thus Step 5 passes eventually at degree $`\le(1+\epsilon)m/\log m`$.

Step 8 [uses 2,5–7]. This leading constant is sharp for the following budget. Take any $`L^2`$-normalized polynomial $`A`$ of total degree at most $`B`$,
subtract nonnegative polynomials $`Q_i`$ from $`|A|^2`$ with $`Q_i\ge |A|^2`$ on $`x_i=0`$ and positive remaining mean, charging $`d=\max(2B,\max_i\deg Q_i)`$.
For $`d=o(m)`$ one has $`\sum_i\|A|_{x_i=0}\|_2^2\le(2d+1)\sum_i\int Q_i\le 2d+1`$ by bounding each one-variable Fourier coefficient by its mean.
The zero modes in each coordinate have summed squared norms at least $`m-B`$ by Parseval. The other modes evaluated at zero have summed squared norms at most $`2H_B B`$
by Cauchy with weights $`|j|`$, since $`\sum_n |n|_1|\widehat A(n)|^2\le B`$ and $`H_B=\sum_{j=1}^B1/j`$.
Thus $`\sqrt{m-B}\le\sqrt{2d+1}+\sqrt{2H_B B}`$ by the direct sum triangle inequality, forcing $`d\ge(1-o(1))m/\log m`$.
Steps 5–7 attain this budget after normalization. This lower bound applies only to the stated budget.

## THM_WEIGHTED_SPARSE_EXTENSION

Step 9 [definitions]. Fix $`c,\epsilon>0`$, $`0<\gamma<1/2`$. For all sufficiently large $`m`$ use nonnegative radii and take a core of $`m`$ positive integer speeds with
$`\lambda(v)>(1+\epsilon)m/\log m`$, radii $`\le c/m`$, and at most $`cm`$ further positive integer speeds of total radius $`\le1/2-\gamma`$.
All phases are arbitrary. We prove simultaneous strict clearance with density $`T^2/N`$, $`N=\int T^2`$, evaluated along the shifted core orbit.

Step 10 [uses 2–6,9]. Choose $`0<\eta<1`$ so $`(1-\eta)^{-1}<1+\epsilon/3`$,
$`D=\lfloor m^{1-\eta}\rfloor`$, $`B=\lceil(1+2\epsilon/3)m/(2\log m)\rceil`$ and $`M=\lfloor m/\log^2m\rfloor`$.
Then $`G\asymp B`$, $`\lambda-2B\gg B`$, $`C_i/G=O(m^{-\eta})`$ and $`2B+M-1<\lambda`$ eventually.
The density has orbit mass one and gives the union of core bad events mass $`o(1)`$ by the subtractions in Step 5.
For $`S`$ omitting boundedly many coordinates, $`\int T_S(B)^2=(1+o(1))N`$ by Step 3 since $`Z\to1`$,
the mean of $`B-|X_S|_1`$ is $`G+O(1)`$ and its variance is $`O(mD/H^2)=o(G^2)`$ (squeeze between squared mean and second moment).

Step 11 [uses 9–10]. For one extra speed $`u`$ collect all $`b\in\mathbb Z^m`$ with $`b\cdot v=qu`$, $`1\le q\le m^3`$, entries at most $`2D`$ in absolute value
and support at most $`L=\lceil 20\log m\rceil`$. Their rank is bounded in terms of $`\eta`$.
Indeed take a fixed integer $`p>10/\eta`$ and suppose there are $`p`$ independent rows. For $`J=\lfloor m^{\eta/2}\rfloor`$, the $`(J+1)^p`$ integer tuples in $`[0,J]^p`$ give at most $`pJm^3+1`$ sums of their associated harmonics.
A collision gives a nonzero core relation of length at most $`2pJDL=o(B)`$, impossible. Delete a set $`F`$ of pivot coordinates injective on this span. Write $`S=[m]\setminus F`$.

Step 12 [uses 3,10]. Under the product law of $`X_S`$ two sets at $`\ell^1`$ distance $`\gg B`$ cannot both have probability at least $`m^{-24}`$ for large $`m`$.
Indeed the distance to one set is 1-Lipschitz. Expose coordinates successively and take differences of its conditional expectations.
Each difference is conditionally centered, bounded by $`2D`$, and has conditional variance at most $`D/(2H^2Z)`$ by comparing the conditional function to its value at zero.
At either sign of $`s=1/(2D)`$ its conditional exponential moment is at most $`\exp(s^2D/(2H^2Z))`$ by $`\exp(z)\le1+z+z^2`$ for $`|z|\le1`$.
Iteration and Markov bound either tail at fixed $`aB`$, $`a>0`$, by $`\exp(-saB+ms^2D/(2H^2Z))=o(m^{-24})`$.
The mean distance lies at least half the separation away from one of the two ranges.

Step 13 [uses 10–12]. Fix $`q`$ as above. On $`|n|_1,|n'|_1\le B`$ in $`[-D,D]^S`$ the pairs with $`(n-n')\cdot v_S=qu`$ form a partial matching since $`2B<\lambda`$.
Group by difference $`b=n-n'`$. First endpoints from different groups have distance at least $`\lambda-2B`$ by subtracting the two differences.
Consequently all but at most one group together have first-endpoint probability at most $`3m^{-24}`$.
Indeed a group of mass at least $`m^{-24}`$ excludes that much remaining mass, and otherwise accumulating groups to that threshold leaves less than another threshold.

Step 14 [uses 11–13]. For any real coefficients $`|w_n|\le A`$ let $`Y=\sum_n w_n\prod_{i\in S}a_{n_i}e(n_i x_i)`$ on the same ball.
For $`1\le q\le m^3`$ the orbit coefficient of $`|Y|^2`$ at $`qu`$ is $`O(m^{-12}A^2 Z^{|S|})`$ uniformly.
For the small groups this follows by Cauchy on matching endpoints and Step 13.
For the possible remaining group extend the absolute sum to the full product. Each nonzero displacement $`l`$ costs a factor
$`\sum_j|a_j a_{j-l}|/Z=O(1/H)`$ by separating the zero indices and applying Cauchy to the rest.
There are more than $`L`$ such displacements by Step 11, so their product is $`o(m^{-12})`$.

Step 15 [uses 14]. Let $`E=\{t:\|ut+\beta\|\le r\}`$ for this extra speed. Enlarge the phase arc by $`h=m^{-2}`$ on each side and convolve its indicator with $`m^3W_{m^3}`$.
The kernel has mass one and mass outside $`[-h,h]`$ at most $`1/(2m^3h)`$ by the geometric sum and $`|\sin\pi x|\ge2\|x\|`$.
Divide by $`1-1/(2m^3h)`$ to majorize the indicator. All coefficients are bounded by its mean $`b\le(2r+2h)/(1-1/(2m))`$.
By Step 14 and orbit orthogonality at zero,

```math
\int_E |Y|^2\,dt\le b\left(\int_{\mathbb T^S}|Y|^2+O(m^{-9}A^2 Z^{|S|})\right).
```

Step 16 [uses 10,15]. The individual factor $`f(x)=\sum_j a_j e(jx)`$ lies in $`[0,1+O(1/H)]`$.
Indeed in $`\sum_{j\le D}\cos(2\pi jx)/j`$ the terms through $`1/(4\|x\|)`$ are nonnegative, and the remaining sum is bounded by summation by parts
since every interval exponential sum has modulus at most $`1/(2\|x\|)`$ (zero phase immediate).
Expand $`T`$ in frequencies $`l`$ on $`F`$. Replacing $`T_S(B-|l|_1)`$ by $`T_S(B)`$ gives $`T_S(B)\prod_{i\in F} f(x_i)`$.
Each difference has weights bounded by $`|F|D=o(B)`$, so its $`L^2(E)`$ norm is $`o(\sqrt{bN})`$ by Step 15 and Parseval.
The absolute coefficient sum on $`F`$ is $`2^{|F|}=O(1)`$. Applying Step 15 with $`A=B`$ to the replacement's core factor gives
$`\int_E T^2\,dt\le(1+o(1))bN`$ by the triangle inequality, uniformly in the extra runner.

Step 17 [uses 9–16]. Summation gives total bad probability at most $`1-2\gamma+o(1)`$, proving the extension.
For $`k`$ speeds at radius $`1/(k+1)`$, a missed strict shifted target therefore forces every subset of size $`m=\lceil(1/2+\rho)k\rceil`$,
$`0<\rho<1/2`$ fixed, to contain a relation of length $`\le(1+\epsilon)m/\log m`$ for large $`k`$.
Their span has rank at least $`k-m+1`$ since otherwise deleting pivot columns leaves at least $`m`$ coordinates supporting no nonzero vector of that span.
For each $`0<\xi<1/2`$, taking $`\rho,\epsilon`$ sufficiently small gives at least $`(1/2-\xi)k`$ independent relations of length $`\le(1/2+\xi)k/\log k`$.
Thus larger first minimum forces strict shifted LRC and projected covering radius $`<1/2-1/(k+1)`$ by compactness.

Step 18 [sharpness]. For every fixed $`k\ge2`$ the sharp unconditional sum guarantee for weak clearance is $`1/2`$.
At equality a finite union of open bad arcs of total length one cannot cover the connected circle without overlap. Below it use measure.
On speeds $`1,\ldots,k`$ take $`r_1=1/2-s`$ and $`r_i=3s`$ otherwise, $`0<s<1/6`$, with zero phases.
Clearing the first forces $`\|2t\|\le2s`$, so failure occurs at sum $`1/2+(3k-4)s`$, even below $`k/(k+1)`$ for small $`s`$.
Appending just this pair also forbids any larger constant external budget in Step 9, even with distinct speeds (core powers $`R,\ldots,R^m`$ for $`R>m^2`$ have $`\lambda>m^2`$ by reduction modulo $`R`$).

Step 19 [finite screen]. For $`(1,3,4,7)`$ the periodic coloring $`(0,1,0,1,2,3,2,3)`$ is proper by checking eight translates per speed.
Yet on that period no $`t=a/8`$ gives clearance $`1/5`$ (check residues). Thus one cannot transfer a proper coloring to a linear witness on its own grid in general.
