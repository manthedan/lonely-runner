# Signed counts of modular ratios

[Main results and proof index](README.md)

Let $`d\ge2`$, $`B`$ a real matrix with $`\det B=1/N`$, and $`b=aB`$ an integral row. Use a prime anchor $`v`$, with $`R=v/N\to\infty`$. Assume

```math
\|a\|\ll v,\qquad R^{4+\epsilon}\|B\|\ll 1 \tag{1}
```

for fixed $`\epsilon>0`$. Write

```math
\Lambda_v=\{B j:j\in\mathbb Z^d,\ b j=0\bmod v\}.
```

Assume $`\lambda_1(\Lambda_v)\to\infty`$ for shortest nonzero length. In particular $`b`$ is nonzero modulo $`v`$ eventually and the covolume is $`R`$.

Fix a smooth compactly supported real $`\phi`$ on $`\mathbb R^d`$. Take a unit vector $`e_v`$ perpendicular to a shortest nonzero vector of $`\Lambda_v^*`$, and for fixed $`L>0`$ put

```math
F_v(x)=\phi(x)-\tfrac12\phi(x+L e_v)-\tfrac12\phi(x-L e_v),\qquad
f_v(c)=\sum_{\substack{j\in\mathbb Z^d\\ b j\equiv c\bmod v}}
F_v(Bj). \tag{2}
```

For the next result no sign assumption is made on $`\phi`$.

Let $`W\subset[1,Cv]`$ consist of at most $`N`$ distinct integers and meet every generalized arithmetic progression of fixed rank and volume $`O(N)`$ in $`o(N)`$ elements uniformly at fixed bounds. For arbitrary complex weights $`|u_t|\le1`$ on each set $`\mathcal Q_h`$ of [reduced rational ratios](fourth.md), we claim

```math
\sum_{\substack{h\le C R\\ h\ \mathrm{dyadic},\ h\ge1}}
  \frac1N\sum_{w\in W}
  \left|\frac1h\sum_{t\in\mathcal Q_h} u_t f_v(tw)\right|
  =o(1). \tag{3}
```

Here $`tw`$ is read modulo $`v`$, so the denominator is inverted. All denominators are smaller than $`v`$ for large $`N`$. The bound is uniform under the stated assumptions, with any fixed constants.

## 1. Fourier expansion

Identify the group $`B\mathbb Z^d/\Lambda_v`$ with $`\mathbb Z/v`$ using the row $`b`$. Every $`\xi\in\Lambda_v^*`$ induces a character $`\chi_\xi`$ of this cyclic group by
$`\chi_\xi(bj)=\exp(2\pi i\,\xi\cdot Bj)`$. Its index is zero precisely for $`\xi\in B^{-\top}\mathbb Z^d`$. Poisson summation on $`\Lambda_v`$ gives

```math
f_v(c)=\frac1R\sum_{\xi\in\Lambda_v^*}
\widehat F_v(\xi)\chi_\xi(c).
```

The Fourier weights are uniformly $`O_A((1+|\xi|)^{-A})`$ for any $`A>0`$. Importantly, they vanish identically on the line of the chosen shortest vector, including zero.

Let $`\rho_1\le\cdots\le\rho_d`$ be successive minima of the dual lattice, and choose independent vectors attaining them, beginning with that shortest vector. We have $`\prod\rho_i\asymp_d R^{-1}`$ and $`\rho_d=o(1)`$. The first assertion is Minkowski's second theorem. For the second, the generalized cross product of the first $`d-1`$ vectors times $`R`$ belongs to $`\Lambda_v`$, since its pairing with every dual vector is an integer. It is nonzero of norm $`O_d(1/\rho_d)`$.

The index of the chosen vectors in $`\Lambda_v^*`$ is bounded, again by the product bound. Mapping a dual vector to its list of coefficients in this basis times that index gives an injective linear map into $`\mathbb Z^d`$. For $`|\xi|\le Z`$ with $`Z\ge1`$, the resulting coordinates lie in a box of radii

```math
L_i=C_d Z/\rho_i,\qquad V=\prod_i L_i\asymp_d R Z^d.
```

This follows by Cramer's rule. Enlarge the constant if needed, depending also on the fixed $`C`$ in (3), so $`V\ge h`$. The missing frequency line is exactly the first coordinate axis.

Truncate the Fourier expansion at $`|\xi|\le R^{\epsilon/2}`$. The box count and rapid decay give a uniform error $`O(R^{-3})`$ for $`f_v`$, costing $`O(R^{-2})`$ in (3).

## 2. Fourth moment at large heights

Group the remaining frequencies by dyadic $`Z`$, beginning with $`|\xi|\le1`$ and then $`Z/2<|\xi|\le Z`$. For fixed $`h`$ denote the contribution to the inner ratio average by $`A_Z(w)`$. Take the fourth moment over uniform $`w\bmod v`$. A surviving term requires

```math
\sum_{i=1}^4 \pm a_i \Big(\prod_{j\ne i} b_j\Big)\xi_i
\in B^{-\top}\mathbb Z^d,
  \qquad t_i=a_i/b_i\in\mathcal Q_h.
```

Indeed one may clear all four denominators in the character identity. The left side is $`O(h^4 R^{\epsilon/2})`$, which is smaller than the shortest length on the right by (1). Thus the vector vanishes exactly. The signs are immaterial for (1) of [the counting lemma](fourth.md). Applying that lemma after the coordinate map gives

```math
\frac1v\sum_{w\bmod v}|A_Z(w)|^4
  \ll_A \frac{Z^{-4A}}{h^4 R^4}\ h^{4-\eta} V^3
  \ll_A R^{-1} h^{-\eta} Z^{3d-4A}. \tag{4}
```

In $`W`$ there are boundedly many representatives per residue. Hölder bounds the corresponding average of $`|A_Z|`$ with denominator $`N`$ by $`O(R^{1/4})`$ times the fourth root of (4). Sum over $`Z`$ with $`A>d`$ to obtain $`O(h^{-\eta/4})`$. The tail over dyadic $`h`$ is uniformly summable.

## 3. Fixed heights

For each bounded ratio $`t=a_0/b_0`$ a contribution from $`w`$ implies

```math
a_0 w=b_0 b j+i v,\qquad |Bj|\ll_{\phi,L}1,
```

with $`|i|`$ bounded since $`w,\|a\|\ll v`$. For each $`i`$ split $`j`$ into classes modulo $`|a_0|`$. In each class the possible $`w`$ lie in a translate of the projection by a fixed multiple of $`b`$ of the integer vectors $`j'`$ with $`|Bj'|`$ bounded. These are covered by generalized arithmetic progressions of bounded rank and volume $`O(N)`$. Indeed take independent vectors realizing the successive minima of $`B\mathbb Z^d`$, which are all $`o(1)`$ by the basis assumption. As above they have bounded index and the product of the reciprocal minima is $`O_d(N)`$. On each of the boundedly many cosets use integral coordinates in that basis after choosing a representative in its fundamental parallelepiped, and use the coefficient bounds from Cramer's rule.

The sparse hypothesis now bounds the number of $`w`$ by $`o(N)`$. At each residue the sum in (2) is bounded since distinct terms are separated by $`\lambda_1(\Lambda_v)`$. Thus all bounded heights contribute $`o(1)`$. This proves (3).

## 4. Repetitions of a ratio

Let $`1\le D_0\le C R`$. For arbitrary weights $`|c_{m,n}|\le1`$, (3) implies

```math
\frac1N\sum_{w\in W}
  \left|\frac1{D_0}\sum_{1\le |m|,|n|\le D_0}
c_{m,n} f_v(nw/m)\right|=o(1). \tag{5}
```

In fact each reduced ratio at height in $`[h,2h)`$ occurs at most $`2D_0/h`$ times. The bound is uniform also for weights depending on the anchor.
