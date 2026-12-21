# A strict deficit in the average over primes

[Main theorem](README.md) · [Projective components](geometry.md) · [Sampling](sampling.md)

Fix $`q\ge2`$ and keep the rank-law hypothesis (1) of [Stars](stars.md) on the initial family $`V=W_0`$, with $`O(n)`$ points. For a subset $`E\subseteq V`$ let $`\Theta(E)`$ be the number of ordered triples of different points of $`E`$ of rank two.

## 1. A deterministic theorem

Choose a small fixed $`\eta=\eta_q>0`$ and take the primes

```math
\mathcal P=\{p:|p/\ell^j-1|>\eta
\text{ for all primes }\ell\le q,\ j\ge0\}.
```

Write

```math
H(Y)=\sum_{p\in\mathcal P,\ p\le Y}1/p,\qquad
[b_p]_Y=H(Y)^{-1}\sum_{p\in\mathcal P,\ p\le Y}b_p/p.
```

Then $`H(Y)\to\infty`$. Indeed the [binomial coefficient argument](../panel-fourier/primes.md#1-divergence) with $`1+\eta,3\eta`$ in place of $`1.001,.003`$ bounds the reciprocal sum lost about $`x=\ell^j`$ by $`O(\eta\log(1/\eta)/\log x)`$ for large $`x`$. Summing over the finitely many $`\ell`$ costs $`O_q(\eta\log(1/\eta))\log\log Y+O_{q,\eta}(1)`$, while the full sum is at least $`\log\log Y-O(1)`$.

The [finite-field sampling theorem](../panel-fourier/fourier.md#1-a-sampling-theorem) holds for this family and every characteristic $`\ell\le q`$, with a fixed $`\epsilon_q>0`$. Indeed the [strict convolution estimate](../panel-fourier/primes.md#2-a-strict-form-of-the-elementary-convolution-estimate) uses only a contradiction to separation by a fixed positive distance, here $`\eta`$. The rest of the proof uses only that estimate and divergence, so we can take a common positive minimum over the finitely many characteristics.

**Theorem.** For $`p\in\mathcal P`$ take arbitrary subsets $`Z_p\subseteq V`$ with

```math
|V|/n\to d,\qquad |Z_p|/n\to d/p,\qquad
|Z_p\cap Z_s|/n\to d/(ps)\quad(p\ne s). \tag{7}
```

Suppose also that $`b=\lim \Theta(V)/n^2`$ and $`b_p=\lim p^2\Theta(Z_p)/n^2`$ exist for each fixed prime under consideration. Then

```math
\limsup_{Y\to\infty}[b_p]_Y
  \le (1-\epsilon_q)b. \tag{8}
```

Apply [the construction of projective components](geometry.md), retaining also the internal sets $`Z_p\subseteq V`$. In its notation write

```math
B(E)=\int_{E^2}|E\cap(xy\setminus\{x,y\})|\,d\lambda(x)d\lambda(y)
```

for $`E\subseteq V`$. By bounded-fiber counting on the original points, $`B(V)=b`$ and $`p^2 B(Z_p)=b_p`$. New points on a line do not change its incidences with the original points. Also $`B(E)`$ is the sum of $`B(E\cap X)`$ over the components $`X`$, since almost every rich pair and its full line belong to a single component.

## 2. One component

Fix $`X`$ with $`D=V\cap X`$ of positive measure $`d_0`$. Apply the [sampling lemma](sampling.md#1-statement) to $`D`$ and all the restrictions $`D_p=D\cap Z_p`$, including their pairwise intersections. Use its notation for a deterministic realization of the limiting data. We claim

```math
\limsup_{Y\to\infty}[p^2 h_{D_p}]_Y
  \le (1-\epsilon_q) h_D. \tag{9}
```

The case where some $`d_i=0`$ is immediate, so assume all three are positive. View each finite additive group used there as a vector space over its prime field $`\mathbb F_\ell`$, $`\ell\le r\le q`$. Give the three sets $`B_i`$ fixed additional vector coordinates

```math
e_1,\qquad e_2,\qquad e_1+e_2
```

respectively, where $`e_1,e_2`$ are two new basis vectors. In the union, every ordered additive triple uses all three roles. The count of solutions $`x+y=z`$ in the union is $`2T_D`$ if $`\ell\ne2`$ and $`6T_D`$ if $`\ell=2`$, and similarly with $`D_p`$ in each role. This follows by first checking just the extra coordinates. In characteristic two the three possible output positions give the same equation.

To apply the finite-field theorem, the relative sizes in this component need not be the global ones. Add points on fresh independent basis vectors in a complementary summand, one per vector, with no new additive triples. Indeed no summand point is zero and any triple involving a fresh vector would require its coordinate to cancel with the same vector on the other side, leaving a zero point. Two copies on the left in characteristic two would likewise require a zero point.

Set $`c=(d_1+d_2+d_3)/d_0`$. On those extra points prescribe the memberships in the prime sublists to match, after dividing counts by $`L`$, the measure $`c\lambda`$ on $`V\setminus D`$ with its memberships in $`Z_p`$. This is possible by rounding the masses times $`L`$ down to integers for each pattern on the first $`j`$ primes, taking $`j\to\infty`$ slowly with $`2^j=o(L)`$. The tagged points already give the same scaling $`c\lambda`$ on $`D`$ for total mass, individual memberships and pairwise intersections, by the sampling lemma. Thus the full sizes divided by $`L`$ now have limits

```math
cd,\qquad cd/p,\qquad cd/(ps),
```

as required in [finite-field sampling](../panel-fourier/fourier.md#1-a-sampling-theorem). Apply that theorem in the form from §1. The fixed multiplicity two or six cancels. Multiplying by $`3/(d_1d_2+d_2d_3+d_3d_1)`$ yields (9).

For upper Fatou over the random limiting data in the sampling lemma, observe that

```math
p^2 h_{D_p}\le p^2\big(\lambda(D_p)/d_0\big)^2
  \le (d/d_0)^2.
```

Indeed use the least of the pair products of the three sampled sizes to bound the triple count, then the limiting relative sizes. Taking expectations in (9) and using the formula of that lemma gives

```math
\limsup_{Y\to\infty}[p^2 B(D_p)]_Y
  \le(1-\epsilon_q)B(D).
```

## 3. Sum over the components

For any measurable $`U\subseteq V`$,

```math
\sum_{p\in\mathcal P}\frac{
(p\lambda(U\cap Z_p)-\lambda(U))^2}p
  \le d\lambda(U).
```

This is Bessel applied to $`1_U`$, since the vectors $`1_{Z_p}-1_V/p`$ are orthogonal with squared norms at most $`d/p`$ by (7). Thus $`[p\lambda(U\cap Z_p)]_Y\to\lambda(U)`$ by Cauchy. For $`U`$ the part of $`V`$ in the components beyond the first $`J`$, their total contribution to $`b_p`$ is

```math
p^2 B(U\cap Z_p)\le (q-1)d\,p\lambda(U\cap Z_p)
```

by the line size bound. Its upper average tends to zero with $`J`$, since $`\lambda(U)\to0`$. Summing §2 over the first $`J`$ components and then exhausting them proves (8).
