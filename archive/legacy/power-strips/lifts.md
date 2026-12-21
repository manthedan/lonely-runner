# Lifting a band at full conductor

[Theorems](README.md) · [Grouping the harmonics](bands.md)

## 1. The estimate

Use the [notation of the theorem](README.md#1-the-theorem). Throughout this chapter suppose the weights vanish except at primitive pairs $`j`$. We need no Fourier supremum hypothesis here. Fix $`0<\kappa<\min(10^{-6},\epsilon/2000)`$, and use the constants and family $`\mathcal R(R,C)`$ of [the squarefree plane sieve](../rough-planes/README.md#1-results). Take

```math
H^\delta\le R\le 2M_0,\quad M_0\le H^{1+o(1)},\qquad
\mu_0=M_0/N
```

for some fixed $`\delta>0`$. For $`r\in\mathcal R(R,C)`$ define

```math
U_r(v)=\sum_{(m,r)=1}\psi(m/M_0) F(mv),
  \qquad E_r(u)=\mathbb E_{a\bmod r}
\min(1,|U_r((u+a)/r)|^2).
```

The average is over pairs of residues and does not depend on the representative for $`u\in\mathbb T^2`$. We claim that

```math
\int_{\mathbb T^2}\left(\sum_r E_r\right)^2
  \lesssim \mu_0 R^{1-\kappa/4}. \tag{5}
```

For an individual modulus, $`\int E_r\lesssim\mu_0`$ by Parseval, since the content of $`m j`$ is the positive integer $`m`$.

## 2. The lifted congruence

At $`u\in[0,1)^2`$ use the map

```math
T(j,n)=\big(j_1/L_1,j_2/L_2,(M_0/R)(j\cdot u-n)\big).
```

Take a unimodular integer matrix $`B`$ and real $`A_1\ge A_2\ge A_3>0`$ such that

```math
|T B x|\asymp\max_i |x_i|/A_i,\qquad
A_1 A_2 A_3\asymp W=R/\mu_0.
```

This is the [reduced basis construction](../lift-radial/lifts.md#1-coordinates-and-congruences), for which ties can be broken measurably. In particular

```math
W\ge R^{2+1000\kappa},\qquad
A_2 A_3\ge R^{1+1000\kappa} \tag{6}
```

eventually. Indeed a nonzero vector has transformed length at least $`1/L_1`$, by a horizontal coordinate if $`j\ne0`$ and by $`M_0/R\ge1/2`$ otherwise. Thus $`A_1\ll L_1`$ and $`A_2A_3\gg R L_2/M_0`$.

Write $`(j,n)=B x`$, extend $`b`$ by zero and let $`\widehat\psi(y)=\int\psi(t)e(-ty)\,dt`$. For $`1\le w\le2`$ put

```math
f_w(x)=w^{-1} b(j)
\widehat\psi\left(\frac{M_0}{Rw}(n-j\cdot u)\right).
```

The weights are supported on primitive $`x`$. Then with $`c_r`$ the Ramanujan sum,

```math
U_r((u+a)/r)=
  \frac1W\sum_x f_{r/R}(x)
c_r\big(B^{\mathsf T}(a,1)\cdot x\big). \tag{7}
```

Indeed, split $`m`$ into unit classes modulo $`r`$ and apply one-dimensional Poisson summation on each progression. The transform has prefactor $`M_0/r`$ and the phases sum to $`c_r(n+j\cdot a)`$. The vectors $`B^{\mathsf T}(a,1)`$ represent distinct directions modulo $`r`$ since the matrix is invertible there.

## 3. Applying the sieve

Suppose $`A_3\ge R^{-\kappa}`$ and truncate to $`|x_i|\le T_0 A_i`$ with $`T_0=R^{\kappa/1000}`$. The value of $`f_w`$ and its first derivative in $`w`$ are bounded for each fixed $`J`$ by

```math
\lesssim_J (1+\max_i |x_i|/A_i)^{-J}
```

by the support of $`b`$ and integration by parts. The number of vectors up to scaled radius $`t\ge1`$ is $`O(W t^3 R^{2\kappa})`$.
Since $`|c_r|\le r`$, the tail in (7) is $`O(R^{-10})`$ on taking $`J`$ sufficiently large.

Set $`\Psi(z)=\min(|z|^2,|z|)`$. It bounds the capped square, is comparable to the convex function $`|z|^2/(1+|z|)`$, and satisfies $`\Psi(Kz)\le K^2\Psi(z)`$ for $`K\ge1`$. Write

```math
f_{r/R}=f_1+\int_1^2 1_{\{w\le r/R\}}\partial_w f_w\,dw.
```

By Jensen's inequality it suffices to bound the sum of the $`\Psi`$ averages for $`f_1`$ and for each $`\partial_w f_w`$ separately. In the latter case the cutoff can be dropped in the nonnegative estimate. The triangle inequality for this bound up to constants also absorbs the truncated tails at total cost $`O(R^{-9})`$.

Apply [Theorem 1 on planes](../rough-planes/README.md#1-results) using (6) and the inclusion of the directions in (7) in the full projective space. Replacing $`W`$ by the enlarged volume and normalizing the weights costs at most $`\lesssim T_0^6`$. Thus

```math
\sum_r E_r\lesssim
\begin{cases}
  R^{-\kappa/3}, & A_3\ge R^{0.29},\\
  R^{0.52}, & R^{-\kappa}\le A_3<R^{0.29}.
\end{cases}
```

## 4. Exceptional shapes

For $`0<t\le R^{0.29}`$,

```math
\Pr(A_3\le t)\ll t^3\mu_0/R.
```

Indeed the functional giving the third basis coordinate supplies a nonzero dual vector of length $`O(t)`$, so there are integers $`q,h_1,h_2`$, not all zero, with

```math
|q|\ll t M_0/R,\qquad |q u_i-h_i|\ll t/L_i.
```

The side lengths force $`q\ne0`$. Sum over these $`q`$ using uniformity of $`q u`$ on the torus.

For $`A_3<R^{-\kappa}`$ use $`\sum_r E_r\ll R`$, giving a contribution $`O(\mu_0 R^{1-3\kappa})`$ to the square integral. The middle range costs at most $`\lesssim\mu_0 R^{3(0.29)-1+2(0.52)}=\mu_0 R^{0.91}`$. In the ordinary range multiply the supremum by the integral $`\lesssim R\mu_0`$. This proves (5).
