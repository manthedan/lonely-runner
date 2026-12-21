# The high range and a matrix estimate

[Theorems](README.md) · [Geometry](geometry.md) · [Intermediate speeds](intermediate.md)

## 1. Inverse matrix bound

Put $`\mathrm e(t)=\exp(2\pi i t)`$ and $`\mathrm e_D(t)=\mathrm e(t/D)`$. For arbitrary integers $`a,b`$ and $`D\ge2`$ let

```math
T_{u,v}=1_{\{\gcd(v-u,D)=1\}}\,\mathrm e_D((a+b u)\overline{v-u}),
  \qquad u,v\bmod D.
```

Only units are inverted, and other terms are zero. For the Euclidean operator norm we use

```math
\|T\|\le 2^{1/4}D^{3/4}\tau(D)^{1/2}\gcd(b,D)^{1/4},\tag{11}
```

where $`\tau`$ counts positive divisors.

Here is the calculation. Bound $`\|T\|^4`$ by $`\operatorname{tr}((TT^*)^2)`$. For a row difference $`j`$,

```math
(TT^*)_{u,u-j}=\sum_{\substack{w\bmod D\\(w(w+j),D)=1}}
\mathrm e_D\left((a+bu)\bar w-(a+b(u-j))\overline{w+j}\right).
```

Square in absolute value and sum over $`u`$. For two terms $`w,w'`$ the coefficient of $`u`$ must vanish, so

```math
(w-w')(w+w'+j)\equiv0\bmod D',\qquad
D'=D/\gcd(bj,D).
```

Modulo $`D'`$ the number of pairs with product zero is at most $`D'\tau(D')`$ by grouping the first factor by its gcd with $`D'`$. The linear change to the two factors has fibers of size at most two. Lifting to $`D`$ gives at most $`2D\tau(D)\gcd(bj,D)`$ choices for $`w,w'`$. Sum over $`j`$ using

```math
\sum_{j\bmod D}\gcd(bj,D)\le\gcd(b,D)D\tau(D).
```

The factor $`D`$ from orthogonality completes (11).

## 2. Truncation for large speeds

We prove the estimate left in [Geometry §3](geometry.md#3-uniform-mean) when

```math
M\ge N^{1.97}.
```

Fourier expansion of $`P`$ in (9) gives, for the discrepancy at $`\theta`$,

```math
\sum_{n\ne0}\mathrm e_Q(-n\ell X\bar H)
\int_{\mathbb R^2}\Psi\left(s,e,\tfrac HQe-\tfrac{N\ell}Q\right)
\mathrm e\left(-\frac{nBs}{N}+\frac{nXe}{NQ}\right)\,ds\,de. \tag{12}
```

This follows by substituting $`s`$ in the Fourier coefficient of the periodized function. All functions are smooth with compact support before periodization.

If $`g>N^{1.01}`$, then $`B\ge g`$, so integrating in $`s`$ by parts to any fixed order gives a subpower factor times arbitrarily fast polynomial decay in $`|n|N^{.01}`$. The sum is negligible even after all triples and parameters, using (8). Otherwise $`g`$ has polynomial size. Since $`X\ge M/(dR_1)`$ and $`d\le c`$, we have

```math
X/(NQ)\ge N^{-.03-o(1)}.
```

Integrations by parts in $`e`$ now restrict to $`1\le|n|\le N^{.06}`$ up to a negligible error. The derivatives on $`\Psi`$ cost subpower factors at every fixed order since $`0<H/Q<1`$.

Before majorizing the scores remove $`q`$ with $`\gcd(g,q)>N^{.05}`$. There are at most $`N^{.95+o(1)}`$ such integers by counting multiples of divisors of $`g`$. Each uses at most $`N^{1+o(1)}`$ pairs $`x,y`$. Their cap cost is $`N^{-.05+o(1)}=o(1/R_0)`$.

## 3. Summing the phases

Fix $`q,c,\ell,n`$ in the remaining range and a common residue $`x_0`$ of $`x,z`$ modulo $`c`$. Write

```math
x=x_0+c u,\qquad z=x_0+c v,\qquad
H=v-u,\quad X=X_0+B u,\quad X_0=(A+g x_0)/d.
```

Here $`d`$ and $`B`$ are fixed by this residue. The two sublist tests at $`x,y=x+q`$ form one bit in $`u`$. The third gives a bit in $`v`$. Other than the ordering, the remaining joint conditions are exactly $`\gcd(H,Q)=1`$. At fixed $`s,e`$ the exponential in the integral of (12) depends only on $`u`$.

The ordering and the dependence of $`\Psi`$ on $`H/Q`$ give a function of $`v-u`$ of subpower supremum and total variation. Expand its values on the possible range on a cyclic group of order $`10(L+1)`$, setting it to zero off $`0<v-u<Q`$. The Fourier coefficients have subpower sum of absolute values by summation by parts, which bounds the coefficient at a nonzero least absolute frequency $`j`$ by the variation times $`O(1/|j|)`$. Each term now separates into weights of modulus at most one at $`u`$ and $`v`$, multiplied by its coefficient.

For a separated term fold $`u,v`$ modulo $`Q`$. Each residue occurs at most $`1+L/Q=N^{o(1)}`$ times per position by (8), so the product of the two Euclidean norms is at most $`N^{1+o(1)}`$. Apply (11) with

```math
a=-n\ell X_0,\qquad b=-n\ell B,\qquad D=Q.
```

The gcd factor satisfies $`\gcd(b,Q)\le |n\ell| c\gcd(g,q)\le N^{.11+o(1)}`$. Hence the sum at the fixed parameters is at most

```math
N^{1+3/4+.11/4+o(1)}
```

also after integrating in $`s,e`$ over their subpower support. The number of parameter choices is at most $`N^{1+.06+o(1)}`$ by (8), including the products of sublists. With the prefactor $`1/(N^2 Q)\le N^{-3+o(1)}`$ in (9) this gives $`N^{-.1625+o(1)}`$. We have contradicted (7) throughout the high range.
