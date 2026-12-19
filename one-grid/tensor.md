# A tensor with one grid position

## 1. Statement

Use [the projected sampling hypotheses](projected.md#1-proposition), with $`H\to\infty`$, $`N=H^{\nu+o(1)}`$, $`\nu>14/5`$ fixed and $`b\asymp_*H`$. Write $`\lesssim`$ for factors $`H^{o(1)}`$. Take at most $`N`$ positive integer labels in each of the three lists

```math
\mathbf v=(x,y,w),\qquad x\asymp_*NH,\qquad
y\lesssim NH,\qquad w=b z,\qquad z\asymp_*N.
```

All labels within a list are distinct. Assume that every triple is primitive and every gcd between two positions is $`\lesssim1`$. In particular $`(x,b),(y,b)\lesssim1`$. For some fixed $`\epsilon>0`$ require

```math
\begin{aligned}
  \max_{a\bmod b}\#\{x:x\equiv a\bmod b\} &\le N^{1-\epsilon},\\
  \sup_{g\ge1}\#\{x:x\in g[1,N^{1+\epsilon}]\}
  &\le N^{1-\epsilon}.
\end{aligned} \tag{1}
```

Use complex label weights $`|f_i|\lesssim1`$. Take smooth functions $`\psi_i`$ with all fixed derivatives $`\lesssim1`$, supported in $`H^{-o(1)}\le|t|\le H^{o(1)}`$. Thus the supports exclude zero. Write $`\mathbf m=(m,n,p)`$ with integer components, and $`\mathbf v_*=\mathbf v/(NH)`$. Use a real parameter $`T=H^{o(1)}`$ tending to infinity sufficiently fast as specified below.

**Proposition.** With $`\mathcal H^2`$ Euclidean area,

```math
\begin{aligned}
  &\frac1{N^2 H}
    \sum_{\mathbf v,\mathbf m:\ \mathbf m\cdot\mathbf v=0}
    1_{(m,w)\le T}\,1_{(n,b)\le T}
    \prod_i f_i(v_i)\psi_i(m_i/H)\\
  &\qquad =
    \frac1{N^3}\sum_{\mathbf v}
    \frac{\prod_i f_i(v_i)}{|\mathbf v_*|}
    \int_{\mathbf v_*^\perp}\prod_i\psi_i(t_i)
    \,d\mathcal H^2(\mathbf t)
    +O(T^{-1/20}).
\end{aligned} \tag{2}
```

To choose $`T`$, first take $`W=H^{o(1)}`$ sufficiently large for the scalar cutoffs in §2 and the Fourier tails in §4. Then take $`W`$, all initial subpower losses in this statement, $`\log H`$ and all divisor counts through any of the polynomial ranges used here to be $`T^{o(1)}`$. These choices can be made uniformly on any collection of data satisfying the subpower bounds uniformly, including at each fixed derivative order. We may split the smooth functions at zero, so in estimates we use positive multipliers, allowing either sign on the phases.

For the proof set $`e(t)=\exp(2\pi i t)`$,

```math
\begin{aligned}
  G_X^d(\theta)&=\frac1N\sum_x f_1(x)
    \sum_{m:\ d\mid m}\psi_1(m/H)1_{(m,b)\le T}e(m x\theta),\\
  G_Y(\theta)&=\frac1N\sum_y f_2(y)
    \sum_n\psi_2(n/H)1_{(n,b)\le T}e(n y\theta),\\
  V_d(t)&=\frac1N\sum_{z:\ d\mid b z} f_3(b z)
    \sum_p\psi_3(p/H)e(p z t).
\end{aligned}
```

Define $`\kappa(d)=\sum_{h\mid d,\ h\le T}\mu(d/h)`$, using the arithmetic Möbius function $`\mu`$. Then $`\sum_{d\mid k}\kappa(d)=1_{k\le T}`$. Since $`(m,w)\le T`$ implies $`(m,b)\le T`$, the left side of (2) is exactly

```math
\frac N H\sum_d\kappa(d)
\int G_X^d(\theta)G_Y(\theta)V_d(b\theta)\,d\theta,
\tag{3}
```

where integrals use the probability circle unless otherwise specified. We only need $`d\le H T^{o(1)}`$ with $`(d,b)\le T`$.

## 2. The scalar cutoff

Use arcs

```math
t=a/q+u/(NH),\qquad (a,q)=1,\quad
q\le H^{8/5},\qquad |u|\le W.
```

They are disjoint by $`H^{16/5}\ll NH/W`$ with power saving. On such an arc keep the terms of $`V_d`$ with $`q\mid z`$ as $`Z_d`$ and use $`Z_d=0`$ off the arcs. Put $`U_d=V_d-Z_d`$ and $`d'=d/(d,b)`$. We have

```math
\|U_d\|_\infty\le T^{o(1)}
  \left(1/d'+H^{-3/5}\right),\qquad
|Z_d|\le T^{o(1)} H/q\quad\text{on the arc}. \tag{4}
```

The latter bound follows by counting multiples of $`q`$. We include details of the former since a long divisor may occur in (3).

By Poisson summation the individual multiplier sum over $`p`$ is bounded by $`H^{1+o(1)}(1+H\|z t\|)^{-j}`$ for each fixed $`j`$. Thus we may keep only $`\|z t\|\le L/H`$ with $`L=H^{o(1)}`$ sufficiently large, making an error negligible to any fixed power, by diagonal choice of $`j`$ and $`L`$. Take $`A=H^{o(1)}`$ with $`N/A\le z\le N A`$ and $`W\ge A L`$. The terms retained in $`U_d`$ are some of these labels with $`z=d' i`$. Count integer points

```math
|i|\le N A/d',\qquad |d' i t-j|\le L/H.
```

If they span two dimensions their number is $`O(N A L/(d'H))`$. Indeed triangulate their convex hull using all points, with each triangle of area at least $`1/2`$. Multiplying by the individual bound $`H T^{o(1)}/N`$ gives (4) in this case.

Otherwise, if any contributing label remains, take a primitive generator $`(q_0,a_0)`$ of the line with $`q_0>0`$. All relevant labels are multiples of $`d' q_0`$. Moreover $`t`$ is within $`W/(NH)`$ of $`a_0/(d' q_0)`$ by the lower bound on $`z`$. Write $`a/q`$ for this fraction in lowest terms. If $`q\le H^{8/5}`$ the terms have all been subtracted. If $`q>H^{8/5}`$ counting multiples costs at most $`T^{o(1)}H/(d' q_0)\le T^{o(1)}H^{-3/5}`$. This proves (4).

## 3. The residual contribution

By Parseval and the divisor bound on representations of the nonzero frequencies,

```math
\int|G_X^d|^2\le T^{o(1)}H/(dN),\qquad
\int|G_Y|^2+\int |V_d|^2\le T^{o(1)}H/N.
```

Consequently substituting $`U_d`$ into (3) for $`d>T^{20}`$ costs at most

```math
T^{o(1)}
\sum_{T^{20}<d\le H T^{o(1)}} d^{-1/2}
  \left(T/d+H^{-3/5}\right)
  \ll T^{-8}.
```

Here we used $`|\kappa(d)|\le T^{o(1)}`$ and $`d'\ge d/T`$.

For $`d\le T^{20}`$ each residual term in (3) saves a fixed power of $`H`$. Suppose otherwise, so that along a sequence

```math
\frac N H\int|G_X^d(\theta) G_Y(\theta)U_d(b\theta)|
\,d\theta\gtrsim1.
```

By the square bounds and (4) we may restrict to $`t=b\theta`$ with $`|U_d(t)|\gtrsim1`$ and to lifts with $`|G_X^d|\lesssim|G_Y|`$, retaining the lower bound. Indeed the part with $`|U_d|`$ below any fixed inverse power costs a power saving, as does the part with $`|G_Y|/|G_X^d|`$ below such a power. Use diagonal choice. By (4) the restricted $`t`$ belong to

```math
\{|V_d|\gtrsim1\}\ \cup\
\{ t=a/q+u/(NH),\ q\max(1,|u|)\lesssim H\}.
```

This set has measure $`\lesssim H/N`$ by the square estimate and direct summation of arc lengths.

Apply Cauchy with the $`G_Y`$ square integral and (4). The $`G_X^d`$ square integral on our restriction must be $`\gtrsim H/N`$. Changing variables to $`t`$ and summing over the indicated lifts gives a lower bound $`\gtrsim H^3`$ for the left side of (5) of [Projected sampling](projected.md#1-proposition), with the extra multiplier condition $`d\mid m`$. This contradicts that proposition. The fixed power saving thus obtained absorbs all the terms for $`d\le T^{20}`$.

## 4. The scalar central term

Substitute $`Z_d`$ in (3). The condition $`q\mid z`$ in the definition of $`Z_d`$ is independent of $`d`$. Hence we can sum $`\kappa(d)`$ back, replacing $`G_X^d`$ by

```math
G_{X,w}(\theta)=\frac1N\sum_x f_1(x)
\sum_m \psi_1(m/H)1_{(m,w)\le T} e(m x\theta),
  \qquad w=b z.
```

Use the lift calculation of [Blocks §1](blocks.md#1-arithmetic-of-the-lifts), and set $`M=Bq`$ so that $`M\mid b z`$. The central term is

```math
\begin{aligned}
  \frac1{b H^2}\!
    \sum_{\substack{q\le H^{8/5},\, B\mid b\\(b/B,q)=1}}
    \int_{|u|\le W} \frac1N\sum_{z:\ q\mid z} f_3(b z)
    \left(\sum_p\psi_3(p/H)e(p z u/(NH))\right)
    \sum_{a\in\mathcal U_M}
    G_{X,w}(\theta_a)G_Y(\theta_a)\,du,
    \qquad \theta_a=\frac a M+\frac{u}{N H b}.
\end{aligned} \tag{5}
```

Here the front factor uses $`d\theta=du/(N H b)`$.

First suppose $`M\le T^{1/5}`$. Ignoring the two multiplier gcd cutoffs costs $`O(H T^{-1+o(1)})`$ in each individual factor by counting multiples of divisors. In (5) the total error is

```math
\ll T^{-1+o(1)}
\sum_{\substack{B\mid b\\B q\le T^{1/5}}}
  \frac{B q}{q}
  \ll T^{-4/5+o(1)}.
```

This uses $`N^{-1}\#\{z:q\mid z\}\le T^{o(1)}/q`$ throughout. The unrestricted smooth sum over $`m`$ is negligible to any fixed power of $`H`$ unless $`M\mid x`$, by Poisson summation since $`|u|\le W`$ and $`H/M`$ grows as a positive power. Likewise $`M\mid y`$ is needed. Since $`M\mid w`$ and all triples are primitive, only $`M=1`$ remains.

At $`M=1`$ change to $`s=H u/b`$, so $`du/(b H^2)=ds/H^3`$. Each multiplier sum after division by $`H`$ equals

```math
J_i(s)=\int_{\mathbb R}
\psi_i(t)e(s v_{*,i}t)\,dt
```

to arbitrary power accuracy by Poisson summation. The third coordinate $`v_{*,3}`$ is bounded below by a reciprocal subpower. Choose $`W`$ sufficiently large in §1 that the tail for $`|s|>H W/b`$ is negligible to every fixed power after integrating $`\prod_i J_i(s)`$, by repeated integration by parts and diagonal choice. Fourier inversion normal to the plane gives

```math
\int_{\mathbb R}\prod_i J_i(s)\,ds
  =\frac1{|\mathbf v_*|}
\int_{\mathbf v_*^\perp}\prod_i \psi_i(t_i)
\,d\mathcal H^2(\mathbf t).
```

This gives the desired main term.

For $`M>T^{1/5}`$ write each factor $`G_{X,w}(\theta_a),G_Y(\theta_a)`$ as its arithmetic mean on $`\mathcal U_M`$ plus the part with that mean subtracted. The mixed terms sum to zero. For either position the mean has magnitude at most

```math
T^{o(1)} H/M. \tag{6}
```

Indeed at fixed $`x`$ use the absolute Ramanujan bound

```math
\left|\sum_{a\in\mathcal U_M} e(a m x/M)\right|
  \le \sum_{j\mid (M,m x)}j.
```

Summing this over all nonzero $`m`$ in the support costs at most
$`H T^{o(1)}\sum_{j\mid M}(x,j)\le H T^{o(1)}`$,
since $`(x,M)\le(x,w)\le T^{o(1)}`$. This estimate is independent of the multiplier gcd cutoff. Divide by $`\varphi(M)\ge M T^{-o(1)}`$ to prove (6), and similarly for $`y`$.

Consequently the product of means costs at most

```math
T^{o(1)}
\sum_{\substack{B\mid b,\ q\le H^{8/5}\\ Bq>T^{1/5}}}
  \frac1{q\,Bq}
  \ll T^{-1/5+o(1)}.
```

In the remaining product, both factors have arithmetic mean subtracted. Its contribution saves a fixed power of $`H`$ by [the arithmetic estimate](central.md#1-estimate). This completes the proof of (2).

## 5. Stable changes in the gcd cutoffs

In (2) we may replace the two indicators by

```math
1_{(a_1 m,w)\le T_1}
\,1_{(a_2 n,b_*)\le T_2}, \tag{7}
```

where $`a_i`$ are positive integers at most $`T^{o(1)}`$, $`T_i=T^{1+o(1)}`$, and $`b_*`$ is any fixed multiple of $`b`$ for the list product, of polynomial size. Require its divisor count also to be $`T^{o(1)}`$.

Indeed expand the first condition using $`\kappa`$ with threshold $`T_1`$. Retain the redundant restriction $`(m,b)\le T_1`$. For each $`d`$ replace $`d\mid m`$ by $`d/(d,a_1)\mid m`$, leaving $`d\mid w`$ in $`V_d`$. We have $`d\le H T^{o(1)}`$ and $`(d,b)\le T^{1+o(1)}`$. This costs a $`T^{o(1)}`$ factor in the Parseval estimate and the bound for the long tail in §3 remains valid. The second weight in (7) is supported on $`(n,b)\le T_2`$ and expands in subpower many divisibility tests with subpower coefficients. These are permitted in the projected estimate. Thus the small-$`d`$ residual estimate is also unchanged.

Recombining as in §4, the cost of ignoring the two cuts for small $`M`$ remains $`O(H T^{-1+o(1)})`$ per individual factor since failure forces $`(m,w)>T_1/a_1`$ or $`(n,b_*)>T_2/a_2`$. The mean estimate (6) is independent of these cuts. In [the nonconstant estimate](central.md#2-summing-over-one-fiber) the first condition still gives $`(m,w)\lesssim1`$ for (3) there, and the second gives $`(n,b)\lesssim1`$. All remaining multiplier expansions still use subpower many divisors. This proves (2) also with (7).
