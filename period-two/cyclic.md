# Cyclic averages for arbitrary slowly growing shift ranges

[Main results and proof index](README.md)

Let $`V\subset[1,N^C]`$ consist of at most $`N`$ distinct speeds, $`C`$ fixed. Retain winning centers with masks $`r_v`$ as in [the global comparison](../translated/combine.md), permitting any monotone gcd masks in $`[0,1]`$ with total weight at each rational center at most one. Let $`C_V=\sum I_v`$ count masked hits with phase radius $`1/N`$. Use integer $`H\to\infty`$, $`H=N^{o(1)}`$, and $`Y\to\infty`$ arbitrarily slowly with $`Y\le H`$. Assume

```math
|v\theta-a/q|>Y/(NH)\quad(1\le q\le Y).\tag{1}
```

Assign to $`v`$ its rational $`r`$, if any, with $`\operatorname{den}(vr)\le N^{1/20}`$ and $`|v(\theta-r)|\le N^{-1+1/20}`$. It is unique by spacing. Assume the gap

```math
|v(\theta-r)|\le1/(NYH)
  \quad\text{or}\quad
|v(\theta-r)|>Y/(NH).\tag{2}
```

Group the labels in the first alternative by identical $`r`$. Write $`C_r`$ for their part of $`C_V`$, $`\mu_r=\int C_r`$. Other labels have count $`C_0'`$ and mean $`\mu_0'`$. For $`r=r_0/s`$ reduced define the full cyclic average

```math
M_r(t)=\mathbb E_{y\bmod s}C_r(t+y/s).
```

**Claim.** With $`t,x`$ independently uniform on $`[0,1)`$ and $`m`$ uniform on the integers in $`[0,H)`$,

```math
\left\|\mathbb E_m C_V(t+(x+m)\theta)
  -\mu_0'-\sum_r M_r(t+xr)\right\|_{L^2(t,x)}=o(1).\tag{3}
```

The approximating functions are periodic in both $`t,x`$, one per rational direction. There is no hypothesis relating $`Y`$ to $`\log N`$. The gap (2) can be achieved by the usual disjoint stages in $`H`$ when a list is prepared for this purpose.

## 1. A projected center

Use $`t=(x'+y)/s`$ in a group of rational $`r`$, with $`x'`$ uniform on $`[0,1)`$ and $`y`$ uniform modulo $`s`$. Write

```math
v/s=a_v/q_v,\qquad (a_v,q_v)=1.
```

The projected centers are $`z=j/a_v`$ with integer $`j`$. The profile at a real center is

```math
f_{r,z}(x',y)=
  \sum_{v\in V_r:\ a_v z\in\mathbb Z}
\mathbf1_{|x'-z|\le q_v/(Na_v)}
\mathbf1_{q_v\mid a_v(y+z)}
r_v\!\left(a_v(y+z)/q_v\right),
```

with the mask evaluated only at integers. The actual center, when the congruence holds, is $`(y+z)/s`$, so $`0\le f_{r,z}\le1`$. Use real lifts throughout. At exact shifts by $`mr`$ one replaces $`y`$ by $`y+m r_0`$. One has $`M_r(t)=\sum_z\mathbb E_y f_{r,z}(x',y)`$. Put

```math
J_r=\int_0^1\sum_z\big(\mathbb E_y f_{r,z}(x',y)\big)^2\,dx'.
```

These are the identical projected center terms in $`\int C_r M_r=\int M_r^2`$ and $`\sum_r J_r\le\sum_r\mu_r\le 2`$.

For each $`x',z`$, the function of $`y`$ is a translate of a gcd mask modulo $`s`$, without any monotonicity requirement here. Indeed write $`e=\nu_p(s)`$ and $`b=\nu_p(v)`$. The valuation of the tested numerator is

```math
b-e+\nu_p(y+z),
```

where a negative value forbids the test, and only the valuation capped at $`b`$ matters otherwise. If the denominator of $`z`$ is divisible by $`p`$ then $`\nu_p(y+z)=\nu_p(z)<0`$ is fixed. Otherwise only $`\min(\nu_p(y+z),e)`$ matters. By CRT translate $`y`$ at every prime in the latter case by the residue of $`z`$ there. This translation works simultaneously for every participating label. In particular all Fourier coefficients at characters of the same order have the same magnitude.

For any such function $`f`$ on $`y\bmod s`$,

```math
\left\|\mathbb E_m f(y+m r_0)-\mathbb E_y f\right\|_2^2
  \le o_{H\to\infty}(1)\|f\|_2^2,\tag{4}
```

uniformly in $`s,r_0`$ with $`(s,r_0)=1`$. Indeed on characters of order $`b>1`$ the ratio is bounded by

```math
\frac1{\varphi(b)}
\sum_{\substack{a\bmod b\\(a,b)=1}}
  \left|\mathbb E_m e(ma/b)\right|^2.
```

It tends to zero for bounded $`b`$, and uniformly as $`b,H\to\infty`$ it is
$`O(H^{-1/2}+\tau(b)/\varphi(b))=o(1)`$. To see this, use the geometric sum outside $`\|a/b\|\le H^{-1/2}`$ and inclusion-exclusion on the reduced residues inside. The divisor bound gives $`\tau(b)=b^{o(1)}`$ and $`\varphi(b)\ge b/\tau(b)`$.

Consequently the total same-center second moment after exact shifts on all these groups is at most $`\sum_r J_r+o(1)`$ by (4), since $`\sum_{r,z}\int f_{r,z}^2\le 2`$. Replacing exact shifts by $`m\theta`$ shifts the profile argument $`x'`$ by $`ms(\theta-r)`$. At each $`m`$ the integrated absolute change over all bins is $`O(1/Y)`$ by (2) and the symmetric differences of the hit intervals. Both versions are bounded by one per bin, so the same estimate holds for the second moments.

For a label in the second alternative of (2), membership at a projected center before exact averaging requires

```math
|x'+ms(\theta-r)-z|\le s/(Nv),
```

restricting $`m`$ to a window of length $`2H/Y`$ with the same midpoint for all labels in that bin. Therefore the sum of their squared averaged bin counts is $`O(1/Y)`$ after integration, by Cauchy and the unit bound at each bin. The mixed contribution between the two alternatives is $`o(1)`$ by Cauchy. Covariances from equal bins at nonzero differences $`m'-m`$ are precisely the aligned terms of [the global comparison](../translated/combine.md#2-omitting-aligned-overlaps). It follows from that comparison that for

```math
A(t,x)=\mathbb E_m C_V(t+(x+m)\theta),\qquad \mu=\int C_V,
```

we have

```math
\mathbb E A^2\le\mu^2+\sum_r J_r+o(1).\tag{5}
```

Here $`t+x\theta`$ is uniform given $`x`$.

## 2. Unshifted products with a projected label

For grouped $`w`$ denote its part of $`M_r`$ by $`M_w^*`$ and its version with interval radius multiplied by $`\lambda\in[1/2,1]`$ by $`M_{w,\lambda}^*`$. This is a weighted count on centers $`k/(wq_w)`$ with weights at most $`1/q_w`$ and mean $`\lambda\mu_w`$. Indeed a single shift orbit projects the same intervals as in §1. The weights depend only on the gcd of the numerator with $`wq_w`$. Multiplying the numerator by a unit modulo a suitable multiple of $`wq_w s`$ permutes the shifts and preserves each actual gcd, and any unit modulo $`wq_w`$ has such a lift.

Let $`D_{v,w}(\lambda)`$ denote the contribution to
$`\int I_v(t)M_{w,\lambda}^*(t)\,dt`$ of *distinct* real centers in these two grids. We claim

```math
\sum_{v\in V,\ w\ \mathrm{grouped}}
(\lambda\mu_v\mu_w-D_{v,w}(\lambda))_+=o(1)\tag{6}
```

uniformly in $`\lambda`$. The terms at coincident centers are not included. We give details since a projected label may have a large denominator, and its masks need not be monotone.

Write $`v=GA_1`$, $`w=GA_2`$ with $`(A_1,A_2)=1`$, and set

```math
Q=\frac{q_w}{(A_1,q_w)}=\operatorname{den}(\ell r_w),\qquad
R'=\frac{h(v,w)}N Q,\qquad \ell=\operatorname{lcm}(v,w).
```

Here $`r_w`$ is the assigned rational for $`w`$. For the two grids $`v,wq_w`$ the gcd is $`G'=G(A_1,q_w)`$, the lcm $`\ell'=\ell Q`$, and the product of reduced labels

```math
D'=\frac{A_1 A_2 Q}{(A_1,q_w)}.
```

Scale the second mask by $`q_w`$ to lie in $`[0,1]`$. With the overlap kernel $`\Phi`$ of radii $`1/(Nv),\lambda/(Nw)`$, the normalized weights of the determinant $`n`$ are now

```math
w_n=N^2(G'/q_w)\Phi(n/\ell')\mathbf1_{n\ne0}.
```

The unpunctured real kernel has integral $`4\lambda`$, peak at most $`2/R'`$, variation at most $`4/R'`$ and support in $`[-2R',2R']`$. Hence $`D_{v,w}(\lambda)\ll N^{-2}`$ even if $`R'`$ is small. At $`R'\to\infty`$ every residue modulo $`b`$ has weight $`4\lambda/b+O(1/R')`$ by variation. In addition, for every prime $`p`$ the weight on multiples of $`p`$ is $`O(1/p)`$ by counting nonzero multiples. This bound uses the omission of the origin.

Pairs with $`h<\eta N`$ cost $`O(\eta^{4/5})`$ by [Scale mass (5)](../scale-mass/README.md#1-a-weighted-gcd-graph-estimate-with-structure), for fixed $`\eta>0`$. For $`h\ge\eta N`$ first consider $`R<R'\le2R`$ with $`R`$ large. Then $`h\le2RN`$ and $`Q\le2R/\eta`$. With $`W`$ as in [Power §1](../period-grid/power.md#1-reduced-prime-factors), we have

```math
W(D')\le W(A_1 A_2)W(Q)\le R^{1/1000}
```

except on $`O(N^2 R^{-5})`$ pairs, for $`R`$ sufficiently large depending on $`\eta`$. Indeed $`W(Q)=O_\epsilon(Q^\epsilon)`$, and the proof of (P3) with exponent $`1/2000`$ in place of $`1/1000`$ works after replacing $`20000`$ by $`40000`$ in the auxiliary power.

Apply the large-height calculation of [Power §2](../period-grid/power.md#2-a-conditional-determinant-estimate) to these determinant weights. The main term is $`4\lambda`$ instead of four. The only use of monotonicity there is to discard the reduced primes $`p>R^{1/10}`$. Here replacing their valuations by zero costs

```math
O\left(\sum_{p\mid D',\ p>R^{1/10}}1/p\right)\ll R^{-0.024}
```

in both the model and the actual normalized sum. Indeed a reduced-prime divisibility event either forces $`p\mid n`$ or has probability $`1/p`$ among the gcd representatives, and the preceding bound on nonzero multiples applies. All other parts of the proof require only the displayed residue estimates for $`w_n`$ and the stated bound on $`W(D')`$. The common-prime tensor argument (P6) and the Möbius truncation are unchanged. We obtain

```math
D_{v,w}(\lambda)=\lambda\mu_v\mu_w+O(N^{-2}R^{-1/50})
```

on the nonexceptional pairs, since the mean of the scaled second mask at a uniform numerator is $`N\mu_w/2`$. Including the exceptional pairs costs $`O(R^{-5})`$ per dyadic range. The summed error at large $`R'`$ tends to zero as the lower cutoff tends to infinity.

It remains to treat $`R'\le T`$ fixed with $`h\ge\eta N`$. Suppose their contribution in (6) does not vanish. There are then $`\gg N^2`$ such pairs with both $`\mu_v,\mu_w\gg1/N`$. Here $`Q\le T/\eta`$, and

```math
\|Q\ell\theta\|\le Q\ell|\theta-r_w|\le T/(YH).
```

Use the dyadic extraction in [the global comparison §1](../translated/combine.md#1-heights-bounded-below-by-a-fixed-multiple-of-n) on these edges. Its alternatives with total endpoint mass $`o(1)`$ are impossible since the retained edges have $`\gg N`$ endpoints and each has mass $`\gg1/N`$. Thus $`\gg N^2`$ edges have both endpoints in $`g[CN]`$ for a fixed constant $`C`$. Pigeonhole $`Q`$ and $`e=(v/g,w/g)\le C/\eta`$. Then for $`\gg N^2`$ pairs $`a,b\le CN`$ we have

```math
\|ab Qg\theta/e\|\le T/(YH).
```

By [the bilinear phase bound](../translated/grid.md#1-bilinear-phases), there is a bounded integer $`q\ge1`$ with $`\|q Qg\theta\|\ll 1/(YHN^2)`$. Multiplication by any of the normalized labels $`\le CN`$ contradicts (1). This proves (6) by letting first $`T\to\infty`$ and then $`\eta\downarrow0`$.

## 3. The full approximation

Put $`M^*(t,x)=\sum_r M_r(t+xr)`$ and $`\mu_M=\sum_r\mu_r`$. Since $`M_r`$ has period $`1/s`$ for $`r=r_0/s`$, the summands are functions of distinct primitive torus forms $`st+r_0x`$ and are pairwise independent. Thus

```math
\|M^*\|_2^2=\mu_M^2+\sum_r(\|M_r\|_2^2-\mu_r^2).
```

For each $`r`$, the identity $`\|M_r\|_2^2=\int C_r M_r`$ holds by orthogonal projection. Its coincident-center contribution is $`J_r`$, as seen in §1. Using (6) with $`\lambda=1`$ on the rest gives

```math
\sum_r(\|M_r\|_2^2-\mu_r^2)\ge\sum_r J_r-o(1).\tag{7}
```

In fact equality up to $`o(1)`$ holds in (7). For this it suffices to bound the excess in (6) in the opposite direction for pairs within a common group when $`\lambda=1`$. Large $`R'`$ and small $`h`$ were already controlled in absolute value. On the remaining range repeat the dense-edge argument for a contrary positive excess. The low-mass alternative on either endpoint set $`S`$ now costs $`o(1)`$ by Cauchy. Indeed if $`S`$ is on the first side the sum is bounded by

```math
\sum_r\int C_{r,S} M_r
  \le \Big(\sum_r\|C_{r,S}\|_2^2\sum_r\|M_r\|_2^2\Big)^{1/2}
  \le \Big\|\sum_{v\in S}I_v\Big\|_2\,\|C_V\|_2=o(1),
```

using nonnegativity, contraction of each cyclic projection and the [weighted variance bound](../fixed-height/scales.md) for the small-mass set. Here $`C_{r,S}`$ is the contribution of $`S`$ to $`C_r`$. For $`S`$ on the second side, put the sublist restriction on $`M_r`$ and use the same bounds. Thus the genuine progression alternative is forced and contradicts (1) exactly as before.

Finally by changing the first time variable, a pair of terms in $`\langle A,M^*\rangle`$ is

```math
\int I_v(t) M_w^*\big(t-(x+m)(\theta-r_w)\big)\,dt
```

averaged over $`m,x`$. The discrete part $`m r_w`$ dropped out by periodicity. The remaining displacement is at most $`1/(NYw)`$ by (2), so this is bounded below by the unshifted product with $`M_{w,\lambda}^*`$ at $`\lambda=1-1/Y`$. On the distinct centers use (6). On coincident centers within groups retain just the same-group terms, whose overlap lengths are at least $`\lambda`$ times the original. Thus

```math
\langle A,M^*\rangle\ge\mu\mu_M+\sum_r J_r-o(1).
```

Use this with (5) and equality in (7) to obtain (3) by expanding the squared distance, since $`\mu_0'=\mu-\mu_M`$.
