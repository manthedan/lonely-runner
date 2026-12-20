# Progressions with a common neighbor

[Main results and proof index](README.md)

Use factors $`P^{o(1)}`$ in the symbols $`\lesssim,\gtrsim,\asymp_*`$ and suppose for a contradiction that

```math
\sum_{L\in\mathcal L}|Y\cap L|\gtrsim P^{J+\tau}
```

in [the lattice problem](README.md#1-incidences). Thus $`J\ge1`$, $`0<\tau\le\omega<2/3`$, the centered parallelogram has area at most $`\lesssim P^{1+\omega}\det\Lambda`$, and $`|\mathcal L|\lesssim P^J`$, $`|Y|\lesssim P^{2\tau}`$. The vectors of $`Y`$ are primitive in $`\Lambda`$ with no two proportional. The lattices in $`\mathcal L`$ are distinct, of prime indices $`\asymp_*P`$.

## 1. Restriction

As in [the determinant argument](../anchor-determinants/incidences.md#1-a-neighborhood-with-one-prime-per-lattice), distinct lattices contain at most one common point of $`Y`$. Put $`\lambda=J-\tau>0`$. Two preliminary cuts will be useful.

* After a linear transformation the parallelogram is the unit square $`[-1,1]^2`$. Discard lattices meeting $`Y`$ in at most one point and choose a single dyadic shell retaining the incidence bound. Indeed any point retained before the shell choice has a nonproportional partner in a lattice of determinant $`\gtrsim P^{-\omega}`$, hence norm $`\gtrsim P^{-\omega}`$. Dilate the whole configuration so that $`Y`$ is now in $`[-1,1]^2`$ at norms between $`1/2`$ and $`1`$ in maximum norm. We still have $`\det\Lambda\gtrsim P^{-1-\omega}`$.
* At points $`x`$ of this shell, the incident counts $`d_x`$ satisfy $`\sum_x d_x(d_x-1)\le|\mathcal L|^2`$. We can therefore retain $`d_x\asymp_* P^\lambda`$ while preserving $`\gtrsim P^{J+\tau}`$ incidences. Indeed the lower tail beneath $`P^\lambda/C`$ costs at most $`|Y|P^\lambda/C`$, and the upper tail beyond $`C P^\lambda`$ costs at most $`2|\mathcal L|^2/(CP^\lambda)`$, for sufficiently large subpower $`C`$.

Now keep just the lattices containing $`\gtrsim P^\tau`$ of the remaining points, still with $`\gtrsim P^{J+\tau}`$ incidences. Such a cut uses a sufficiently small subpower fraction of $`P^\tau`$ as threshold. Take the resulting shell and lattice family as $`Y,\mathcal L`$. Every point has degree $`\lesssim P^\lambda`$ in this family, and deleting points of degree below a sufficiently small subpower fraction of $`P^\lambda`$ leaves a subset $`Y_0`$ carrying $`\gtrsim P^{J+\tau}`$ incidences. Use as targets the lattices $`T`$ with

```math
A_T=Y_0\cap T,\qquad |A_T|\gtrsim P^\tau,
  \qquad \sum_T |A_T|\gtrsim P^{J+\tau},
```

by one further threshold, keeping the family $`\mathcal L`$ unchanged. The ordered pairs of different points of $`Y_0`$ in a common target number at most $`|Y|^2`$. Thus

```math
J\le 2\tau,
```

since each occurrence in the sum has $`\gtrsim P^\tau`$ partners.

## 2. Neighboring auxiliary lattices

At a target $`T`$ and $`x\in A_T`$ set

```math
S_x=\bigcup_{\substack{L\in\mathcal L,\ L\ne T\\ x\in L}}
((Y\cap L)\setminus\{x\}).
```

The union is disjoint, lies outside $`T`$, and has size $`\gtrsim P^{\lambda+\tau}=P^J`$. For distinct $`x,y\in A_T`$, each point of $`S_x\cap S_y`$ gives an ordered pair of lattices through $`x,y`$ respectively. Those lattices are distinct since otherwise they would both equal $`T`$. Different points yield different pairs by the intersection bound, so

```math
|S_x\cap S_y|\lesssim P^{2\lambda}.
```

Within each pair the two prime indices are different since a common primitive point specifies its line at any given prime.

Put $`\zeta=\omega-\tau`$ and take an integer $`B\asymp_*P^\zeta`$ with a sufficiently large subpower factor, common to all targets. In [a reduced basis](../paired-lattices/lattices.md#1-choosing-the-two-basis-directions) of $`T`$ write $`A=A_T`$ in a box of side parameters $`I\ge I'\ge1`$, with

```math
V=I I'\lesssim P^\omega.
```

Here $`I\gtrsim P^{\tau/2}`$ by the point count, so $`I/B`$ grows by a power since $`\tau\ge1/2`$ and $`\omega<2/3`$. Put $`C=B\min(B,I')`$. For each integer $`Z\in[B,2B]`$ divide $`A`$ into classes $`E`$ by its two residues modulo $`Z`$ in this basis. There are $`O(C)`$ classes. For each class,

```math
\sum_{x,y\in E}|S_x\cap S_y|
  \ge \frac{(\sum_{x\in E}|S_x|)^2}{|Y|}
\gtrsim |E|^2P^{2\lambda}.
```

On summing over classes the diagonal costs $`\lesssim |A|P^{2\tau}`$ by the trivial bound for $`S_x`$. This is negligible against $`|A|^2 P^{2\lambda}/C`$ since

```math
2\lambda-\tau-2\zeta=2J-\tau-2\omega>0.
```

Summing over $`Z`$ and writing $`h=(y-x)/Z`$, we have $`\gtrsim B|A|^2 P^{2\lambda}/C`$ ordered choices of $`x,y,Z`$ and a common neighbor, with $`x\ne y`$ and $`h\in T`$.

## 3. A third point

Require some $`x+t_3h\in A`$ with $`|t_3|\le 2B`$ integral and $`t_3\ne0,Z`$. The possible steps lie in a box of side parameters $`O(I/B),O(I'/B)`$, hence there are $`O(V/C)`$ of them. If no third point exists then $`x,h`$ allow just one possible $`Z`$ over the entire interval, since a second such $`Z`$ would provide another point. Consequently the discarded choices number at most

```math
\lesssim (V/C)|A|P^{2\lambda}.
```

This is negligible by the choice of the subpower factor in $`B`$, since $`V/|A|\lesssim P^\zeta`$ uniformly. The subpower losses in the preceding counts come only from the earlier restrictions, so the choice can be made after them.

For each surviving choice put $`x_1=x,\ x_2=y,\ t_1=0,\ t_2=Z`$ and choose one third point $`x_3=x+t_3h`$ as above. Take the two auxiliary lattices $`L_1,L_2`$ given by the common neighbor and choose any third lattice $`L_3\in\mathcal L`$ through $`x_3`$ with prime index different from those two and from the index of $`T`$. There are $`\gtrsim P^\lambda`$ choices by the definition of $`Y_0`$ and primitivity. Thus the records

```math
(t_2,t_3,L_1,L_2,L_3,x,h),\qquad
x_i=x+t_i h\in Y\cap L_i,\qquad \|h\|_\infty\le2/B
```

have three distinct prime indices and $`L_1,L_2`$ share a point of $`Y`$. Each record determines its target from $`x_1,x_2`$ and determines the neighbor from $`L_1,L_2`$. Since $`B/C\ge1/B`$, the total number of distinct records is at least

```math
\gtrsim \sum_T |A_T|^2 P^{3\lambda}/B
\gtrsim P^{J+2\tau+3\lambda-\zeta}
  =P^{4J-\omega}.
```
