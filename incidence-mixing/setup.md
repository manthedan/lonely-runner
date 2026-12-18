# A sparse count paired with one marked lattice point

[Main results and proof index](README.md)

## 1. Presentations

We use [the lattice observations](../progressions/bases.md#1-presentations) for one presentation. Let $`B`$ be a basis matrix in dimension $`d`$ of determinant $`1/N`$ whose columns tend to zero. Write $`a`$ for a nonzero real linear functional. Use either

* a centered presentation with $`d\ge2`$ and no offset, or
* one offset $`h`$, with $`d\ge1`$, and a fixed nonzero integer layer $`k`$.

In the first case omit the layer throughout, writing $`hk=0`$ and $`k=0`$ by convention. In the second case observe the entire one-offset lattice, even when only one layer is used for the marked point. Assume $`aB`$ has integral coefficients, $`h`$ is integral when present, and the shortest nonzero relation $`aB j+h k'=0`$ has length tending to infinity in the scaled coordinates $`(Bj,k')`$. Here $`k'`$ ranges over all integral layers in the offset case.

With $`D=d+1`$ and $`r`$ the number of offsets, the lattice observation at level $`m`$ is

```math
\begin{aligned}
  M_N(t)&=\begin{pmatrix}B&0&0\\ Nt aB&N&Nt h\\ 0&0&I_r\end{pmatrix}
    \pmod{\Gamma(m)},\\
  G&=\mathrm{SL}_D(\mathbb R)\ltimes\mathbb R^{D\times r},
\end{aligned}
```

where the reduction is by the right action of the integral principal subgroup. Time is uniform modulo $`m`$ when testing at this level. Equivalently we can use uniform time modulo $`N!`$ for all sufficiently large $`N`$. A marked point has original integral coordinates $`q=(j,n,k)`$ and

```math
M_N(t)q=(b,z,k),\quad b=Bj,\quad
v_j=aBj+hk,\quad z=N(v_jt+n).
```

We observe only primitive points, meaning that $`\gcd(j,n,k)=1`$ including all components. The actual point is defined using the displayed original matrix, and in another frame the column index changes accordingly. The old level retains the original residue $`\rho=q\bmod m`$. All nonzero points in bounded windows have $`v_j\ne0`$ eventually, by the absence of bounded relations and the escape of pure vertical vectors.

Let $`F`$ be a bounded continuous test of the level-$`m`$ observation and a distinguished primitive point in layer $`k`$, supported over a compact lattice range and on a compact range of positions $`(b,z)`$. The point residue is part of the observation. For any array of marks $`0\le f_N(j)\le1`$ put

```math
X_N(f,F;t)=
  \sum_{q=(j,n,k)\ {\mathrm{primitive}}} f_N(j)
F(M_N(t),M_N(t)q).
```

This sum is uniformly bounded by compact support. The marks may depend also on $`\rho`$, by splitting tests according to the finitely many residues.

## 2. Sparse winners

Let $`W`$ be a set of at most $`N`$ positive integers with $`E_+(W)=o(N^3)`$, where $`E_+`$ counts ordered solutions of $`w_1+w_2=w_3+w_4`$. This is [equivalent to progression sparsity](../progressions/README.md#1-separating-the-speeds). In particular $`W`$ has $`o(N)`$ elements in each grid of the first $`CN`$ multiples of one integer, uniformly at every fixed $`C`$.

Retain intervals for the least label at each rational center in $`W`$ or in a larger list. Write $`r_w(\ell)`$ for the indicator that $`w`$ wins at $`-\ell/w`$, with period $`w`$. It depends only on $`\gcd(\ell,w)`$ and can only increase if this gcd is replaced by a divisor. Indeed the reduced denominator of the center can only increase in divisibility, leaving fewer competing labels. For $`p\ge1`$ put

```math
A_p(t)=\sum_{w\in W}\sum_{\ell\in\mathbb Z}
r_w(\ell)\mathbf1_{\{|N(wt+\ell)|\le1/p\}},\quad
A=A_1,\qquad \mu_N=\mathbb E A.
```

Then $`\mathbb E A_p=\mu_N/p`$ and $`\mathbb E A_p^2\le2/p+4/p^2`$, by [the distinct-center estimate](../progressions/external.md#1-reducing-to-a-conditional-prime-step). The centered first moment theorem of [External](../progressions/external.md), with [the affine extension in dimension one](../polynomial-marks/plane.md), gives

```math
\mathbb E[A\,J(M_N)]=\mu_N\mathbb E J(M_N)+o(1) \tag{1}
```

for each fixed bounded continuous test of the ordinary level observation. We use also the joint Haar limit on higher levels of [Bases §2](../progressions/bases.md#2-joint-haar-law).

**Mixed incidence theorem.** Under these hypotheses,

```math
\mathbb E[A X_N(f,F)]=\mu_N\mathbb E X_N(f,F)+o(1). \tag{2}
```

The error for fixed $`F`$ is uniform over all the marks $`f_N`$. The marks need not admit polynomial, nilmanifold or interval descriptions. We allow arbitrary speed heights with no covering assumptions.

It is enough to prove the upper bound for nonnegative $`F`$. Indeed applying this bound to $`1-f_N`$ and using (1) for the unmarked sum gives the lower bound. The unmarked sum is continuous on the level space by local finiteness and compact support. Real and imaginary parts of general tests follow by splitting into positive and negative parts.

## 3. Pair estimates used in the proof

Fix $`K\ge1`$ bounding the horizontal and vertical positions on the support. The indices with $`|Bj|\le K`$, $`v_j\ne0`$ give $`O_K(N)`$ signed labels, all distinct for large $`N`$. The count follows by the shrinking mesh, and a repeated label would give a bounded relation. Their absolute values have multiplicity at most two. This list is covered by boundedly many bounded-rank progressions of volume $`O_K(N)`$ by [the lattice window estimate](../progressions/coincidence.md). All implicit constants can also depend on the fixed presentation dimensions and layer.

For a simultaneous hit at a point $`q`$ and at a label $`w`$, call the centers distinct if

```math
v_j\ell-wn\ne0.
```

For bounded errors and large $`N`$ this agrees with distinctness modulo one, since both real centers are within $`O_K(1/N)`$ of the chosen lift of time. By [Shared rational centers](../progressions/coincidence.md), the probability of an $`A`$ hit sharing a center with one of these points contributes $`o(1)`$ to the left side of (2). Indeed the event of such a retained coincidence has probability $`o(1)`$ for this fixed window, the sum defining $`X_N`$ is bounded, and $`\mathbb E A^2`$ is bounded. We may use just the distinct-center part of the left side.

For distinct centers we have the following estimates.

1. For each pair of labels and any positive $`p`$, bounded below by one, simultaneous hits of phase radii $`K/(pN),1/(pN)`$ cost at most $`4K/(p^2N^2)`$. If the second numerator must be divisible by the prime $`p`$ and $`p\mid w`$, replace that label by $`w/p`$ and its phase radius by $`1/(p^2N)`$. The resulting bound is $`4K/(p^3N^2)`$. Both follow by comparing the nonzero-displacement lattice sum with the integral of the overlap function.
2. We may first discard labels of $`W`$ of total winning mass $`o(1)`$ so that among the displayed $`j`$ and the remaining $`w`$,

```math
\#\{(j,w):H(v_j,w)\le C N\}=o_C(N^2)
  \quad\text{for every fixed }C,\qquad
H(v,w)=\max(|v|,w)/\gcd(v,w). \tag{3}
```

3. For these remaining labels and each fixed $`p`$, take any continuous test $`\phi(b,z,\rho)`$ supported in $`|b|,|z|\le K`$ and any marks $`0\le f_N\le1`$. Write $`A_p^{\ne}(t,q)`$ for the count omitting equal centers with $`q`$. Then

```math
\begin{aligned}
  &\mathbb E\sum_{q\ {\mathrm{primitive}}} f_N(j)
    \phi(Bj,pz,q\bmod m)\, A_p^{\ne}(t,q)\\
  &\qquad=\frac{\mu_N}{p^2}
    \mathbb E\sum_{q\ {\mathrm{primitive}}} f_N(j)\phi(Bj,z,q\bmod m)+o(1).
\end{aligned} \tag{4}
```

The layer is fixed in these sums. The error may depend on $`p`$, and we keep the original winner masks on the remaining labels.

Here are details for the second and third assertions. For (3) use the proof of [Scale mass §§1–2](../scale-mass/README.md#1-a-weighted-gcd-graph-estimate-with-structure) on the bipartite graph between $`W`$ and the absolute labels. The summation over dyadic parts there uses only an $`O_K(N)`$ total on the two sides. If a fixed positive multiple of $`N^2`$ edges survives at bounded $`C`$, its dense case gives on the $`W`$ side $`\gg N`$ speeds of the form $`z_0 a/b`$, with $`a\ll N/D_0`$, $`b\mid z_0`$ and $`b\asymp D_0`$. Bounded $`D_0`$ is impossible by sparsity, since fixing $`b`$ gives one short grid. Otherwise these speeds have arbitrarily small total winning mass for sufficiently large $`D_0`$ by the divisor-window proof in [Scale mass §2](../scale-mass/README.md#2-reduction-to-large-reduced-ratios). Iterate and diagonalize as there. This does not require a height assumption on the other side of the graph. The omission has negligible cost in (2) since $`X_N(f,F)`$ is uniformly bounded. From now on use this pruned $`W`$, keeping the same masks and denoting its mean again by $`\mu_N`$.

For (4), split by signs of $`v_j`$ and write $`t=m t'`$ with $`t'`$ uniform modulo one, so the speeds are now $`m|v_j|,mw`$. Their heights are the same. For the first speed the mark $`\gcd(j,n,k)=1`$ depends only on $`\gcd(n,m|v_j|)`$ because the gcd of the horizontal and layer coordinates divides $`v_j`$. The condition on $`n\bmod m`$ is a fixed congruence, and the second mask is a gcd mark. Apply [the marked pair estimate](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) with [its fixed congruence extension](../scale-mass/README.md#appendix-fixed-congruences-and-rational-changes-of-time). Its proof uses just (3) on the pairs tested. Indeed the bounded-ratio deletion uses exactly those pairs, the exceptional weighted graph estimate still applies to the two lists, and the estimates for all remaining displacements are pair by pair. Marks and overlap tests may be specified separately for each pair.

To see the correspondence explicitly, approximate the dependence on $`pz`$ by step functions on a common finite mesh, using uniform continuity. For an interval of errors the overlap of the two individual intervals is a translated trapezoid at the signed displacement. After division by the shorter full interval length and scaling displacement by the longer full interval length, its supremum, variation and support are bounded in terms of $`K`$. Split the two signs, as in the marked estimate. The main term is the product of the two independent averages with independent numerator residues. Rescaling $`z`$ by $`p`$ in the first test supplies exactly a factor $`1/p`$ in its average, since each numerator class modulo $`m|v_j|`$ has density $`dz/(mN|v_j|)`$ in the error variable. The second average sums to $`\mu_N/p`$. The approximation error tends to zero by the pair bound in item 1 and the ordinary first moment. This proves (4).
