# A large common divisor in the reduced labels

[Main results and proof index](README.md)

We work in the [local notation](local.md#3-pairs). Fix any $`\tau>0`$ and consider

```math
L^\tau\le\beta\le L^{B_*}. \tag{1}
```

We keep both winner restrictions. Their dependence on all prime digits will enter through a Fourier bound on one orbit of simultaneous lifts.

## 1. The signed count

Fix smooth compactly supported nonnegative $`\phi,\psi`$ on $`\mathbb R^d,\mathbb R`$ with nonnegative Fourier transforms and support radii at most $`A_0`$. Use the chosen dual basis in [the dual coordinates](local.md#4-dual-coordinates). For $`e`$ a unit normal to the span $`E`$ of the first $`d-1`$ dual basis vectors and $`T>2A_0`$ put

```math
F(x)=\phi(x)-\tfrac12\big(\phi(x+Te)+\phi(x-Te)\big).
```

Use the [signed count](../slope-palm/anchor.md#2-a-signed-sum)

```math
S(m)=\sum_{(x,y)\in\mathcal L(m)\setminus\{0\}} F(x)\psi(y),
  \quad
\mathcal L(m)=\{(Bj,qN((bj)m/v+n')):j\in\mathbb Z^d,\ n'\in\mathbb Z\}.
```

It is at least $`-\phi(0)\psi(0)`$ by Poisson summation and $`\widehat F`$ vanishes on $`E`$. The cases $`(m,C)=D>L^{o(1)}`$ are discarded as in (5) of the local estimates, using a specified slowly growing bound. Put $`S(m)=0`$ outside the chosen $`D`$ bound in this chapter.

With $`R=C/D`$, $`r=(m/D)^{-1}\bmod R`$,

```math
S(m)=\frac D U\sum_{1\le |u|\le A_0 U/(Dq)}\psi(q D u/U)
\sum_{\xi\in\Lambda_{v,D}^*}
\widehat F(\xi)\, e^{2\pi i(\eta_\xi/D)u r/R}. \tag{2}
```

Indeed the vertical coordinate is $`q D u/U`$ with $`b_v j\equiv u r\bmod R`$, and at $`u=0`$ only the omitted origin could be in the supports for fixed $`q,T`$ and large $`N`$. Apply Poisson summation on $`\Lambda_{v,D}`$. As in [the lift estimate](../slope-large/lifts.md#3-proof-of-the-lift-bound), truncating at $`|\xi|\le R_0^{\epsilon/4}`$ has error $`O(R_0^{-H})`$ for any fixed $`H`$ by rapid Fourier decay and the basis bounds.

## 2. A projected norm

For a divisor $`P`$ of $`C`$ let $`\mathcal E_P`$ average over the subgroup of order $`P`$ in $`\mathbb Z/C`$. Uniformly at fixed $`q,T`$ we claim

```math
\mathbb E_{m\bmod C}|S(m)|^2\ll L^{o(1)},\qquad
\mathbb E_{m\bmod C}|\mathcal E_P S(m)|^2\ll L^{-\kappa}
  \quad(L^{\tau/2}\le P\le L^{B_*},\ P\ll R_0) \tag{3}
```

for some $`\kappa=\kappa(d,\tau)>0`$.

Work on a single stratum $`D`$. There are $`L^{o(1)}`$ possibilities. For an upper bound on its projected norm it suffices to use the subgroup of shifts preserving the multiples of $`D`$. This acts on $`m/D\bmod R`$ with order $`Q=(P,R)\ge P/D`$.

Inversion on units permutes the intersections of units with the cosets, so the norm is bounded by the analogous norm averaging in $`r`$ with the unit restriction. Drop that restriction after projection at primes dividing $`R/Q`$, where it is constant on each coset. At the other primes impose it by inclusion-exclusion. Each term uses $`r=t r'`$ with $`t\mid Q`$ and $`(t,R/Q)=1`$, giving coefficient $`1/t`$ and projection over shifts of order $`Q/t`$ in $`\mathbb Z/(R/t)`$, evaluated on the corresponding quotient. This follows by counting the $`Q/t`$ multiples of $`t`$ on the coset.

Write $`Y=Q/t`$. A surviving character has

```math
Y\mid (\eta_\xi/D)u.
```

In the squared norm orthogonality gives $`t(u\xi-u'\xi')\in B^{-\top}\mathbb Z^d`$, hence $`u\xi=u'\xi'`$ by the shape assumption since $`t\le P\le C`$ and, in the application to (1), $`P\le\beta\ll R_0`$.

On a dyadic frequency ball of radius $`Z\ge1`$ let $`H_0=A_0 U/(Dq)`$. The total number of collisions off $`E`$ is

```math
O(H_0 Z^d U). \tag{4}
```

This is [the dual ray estimate](../slope-large/lifts.md#1-a-dual-ray-estimate) on $`\Lambda_v^*`$, using that all vectors outside $`E`$ have length $`\gg1/T_d`$ by the coordinate bounds. Explicitly, primitive lines outside $`E`$ with maximum multiplier between $`K`$ and $`2K`$ inside the ball number $`O((Z/K)^d U)`$. Each costs $`O(H_0 K\log(2K))`$ collisions, by grouping the two multipliers by their reduced ratio. Summing dyadic $`K`$ gives (4).

For a power gain suppose $`P\ge L^{\tau/2}`$, put $`\sigma=\min(\tau/32,1/32)`$ and first allow $`t\ge L^\sigma`$, when its prefactor suffices. Otherwise $`Y\ge L^{8\sigma}`$ eventually. Group the surviving terms by $`f=(Y,u)`$, with $`L^{o(1)}`$ choices, and use the triangle inequality for the norms. If $`f\ge L^{2\sigma}`$, divide both multipliers $`u,u'`$ by $`f`$ in (4) and gain $`1/f`$. Else $`Y/f\mid\eta_\xi`$. The tail $`K\ge L^\sigma`$ already saves a power. On the other lines the primitive generator $`\xi_*`$ has index divisible by a divisor $`B_1`$ of $`Y`$ of size at least $`L^{4\sigma}`$, since $`\xi`$ is a multiple of order at most $`2K`$. There are only $`L^{o(1)}`$ such divisors. In the ball of radius $`Z/K`$ the index restriction saves a power of $`L`$ in the number of possible primitive generators. Indeed among the long coordinates in [local (9)](local.md#4-dual-coordinates) one has

```math
\frac{B_1}{(B_1,\eta_{\xi_i})}\ge B_1^{1/d},
```

since the least common multiple of these orders is $`B_1`$. Fix all other coordinates and count one residue class of this order, on a side of length $`\gg ZL/K`$. This gives at least the saving $`L^{\sigma/d}`$, which suffices. At these lengths $`Z/K\gg 1/T_d`$ on nonempty lines, so the product of the side bounds is $`O((Z/K)^d U)`$ as used above.

Multiply the square roots of the resulting counts by $`D/U`$ and the rapid Fourier bound on each dyadic range, and sum the norms. The losses $`D`$, divisor counts and the number of strata are $`L^{o(1)}`$, giving (3). We may take $`\kappa=\sigma/(4d)`$.

## 3. Winner masks on a single orbit

For each $`v,\beta`$ in (1) write

```math
P_*=\beta\prod_{p\mid\beta} p^{\nu_p(\gamma)}.
```

This divides $`G`$ for every partner in this group. On an orbit

```math
m\longmapsto m+j v/P_* ,\qquad n\longmapsto n+j w/P_*,
  \qquad j\in\mathbb Z/P_*,
```

the displacement $`m w-v n`$ is constant. Condition (7) of the local estimates gives at most one $`n`$ per $`w,m`$ by $`v\asymp M`$. Let $`H(m)`$ count these partners in the group with both winners and the two cuts (5), including the bound on $`D`$. All label restrictions can be included. Denote its orbit mean by $`\bar H`$.

We claim that the normalized Fourier coefficients on this orbit satisfy

```math
|\widehat H(\chi)|\le L^{o(1)}\bar H / l,\quad
l=\operatorname{ord}\chi,\qquad
\widehat H(\chi)=0\text{ unless }l\mid P_*,\ l\le \beta L^{o(1)}.
\tag{5}
```

Indeed one may treat a single partner and prescribe the valuations of $`(m,v)`$ and $`(n,w)`$ at each prime dividing $`\beta`$. All others are constant along the orbit. Write $`r_p,s_p`$ for the prescribed valuations. Since $`p\mid C_v,C_w`$, the product $`\prod p^{r_p+s_p}`$ is $`L^{o(1)}`$.

At one prime the allowed $`j`$ form a cylinder modulo $`p^u`$ for some $`u\le r_p+s_p`$, with at most two subcylinders modulo $`p^{u+1}`$ removed. This follows by solving the lower valuation inequalities in $`j`$, then failing the next ones when required. On a nonempty cylinder the coefficient at order $`p^{u+1}`$ has size at most $`6/p`$ times the mean, by summing the deleted classes, and higher orders vanish. Lower orders cost at most the mean. Thus at order $`p^a`$ the ratio is at most $`6p^{r_p+s_p}/p^a`$. Multiply these bounds, using $`6^{\omega(\beta)}=L^{o(1)}`$, then sum the prescribed cases and partners with nonnegative coefficients. This proves (5).

## 4. Averaging

The weighted mass at anchor $`v`$ of these pairs equals

```math
\frac{2q}{N}\mathbb E_{m\bmod v} H(m),
```

by the time length $`2/(qNv)`$. The elementary bound gives $`\mathbb E H\ll1/q`$. Fix a large constant $`B_1`$ and omit entire orbits with $`\bar H>B_1`$. Over all the groups the omitted mass is bounded by a constant times the winning pair mass with total winning count above $`B_1/2`$ in the enlarged fixed error window. Indeed on a discarded orbit $`\mathbb E H\le2\mathbb E[H1_{\{H>B_1/2\}}]`$ with expectations on that orbit. Every counted partner persists throughout the interval of the first hit with that fixed enlargement. This cost tends to zero on taking $`B_1\to\infty`$ after the bracket limits by [the narrowed count tail](../cusp-pairs/lift.md#2-a-narrow-count-tail).

It remains to bound $`\mathbb E H S`$ on the kept orbits, putting $`H=0`$ on the others. For $`l>L^{\tau/4}`$ the sum of squares in (5) is $`O(B_1^2 L^{-\tau/4+o(1)})`$. There are at most $`l`$ characters per order and only $`L^{o(1)}`$ possible orders by (5), as $`l`$ divides $`\beta`$ times a product of powers with primes from $`\beta`$ of total size $`L^{o(1)}`$. Thus the high orders cost $`o(L^{-c})`$ in the correlation by (3) and Cauchy, for some $`c>0`$.

The lower orders of $`H`$ have total squared norm at most $`B_1^2 L^{o(1)}`$ after averaging the orbits. For each possible order $`l`$ the corresponding part of $`S`$ is bounded in norm by projection onto characters of orders dividing $`l`$, hence by averaging over shifts of step $`l v/P_*`$. Modulo $`C`$ this subgroup has order $`\beta/(\beta,l)\ge L^{\tau/2}`$, and $`\beta\ll R_0`$ in (7). Use (3) and Cauchy again. The result saves a power even summed over the $`L^{o(1)}`$ possible $`\beta`$ at this label by (3) of the local estimates. Thus the total weighted signed contribution of the kept groups tends to zero at fixed $`q,T,B_1`$ before any bracket averages.
