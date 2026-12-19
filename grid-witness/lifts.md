# Averaging common lifts of a grid witness

[Main results and proof index](README.md)

## 1. The bound

Take fixed $`C,K>0`$, real $`q\ge1`$, integer $`U\ge1`$, real $`\lambda`$, and $`G`$ coprime to $`U`$. For uniform $`m`$ modulo $`U`$ consider the primitive grid hits

```math
1\le j\le CN,\qquad (j,n)=1,\qquad
|j(\lambda+Gm)-Un|\le KU/(qN). \tag{1}
```

All bounds here are pointwise in $`\lambda`$. With $`f=(j,U)`$ put

```math
R=U/f,\qquad l=j/f,\qquad z=Rn-G l m.
```

Then $`(l,R)=1`$ and $`(l,z)=1`$. In particular $`(l,z)`$ is a primitive point of $`\mathbb Z^2`$ satisfying

```math
1\le l\le CN/f,\qquad |\lambda l-z|\le KU/(qN f). \tag{2}
```

For fixed $`f,l,z`$ with $`(l,R)=1`$ the proportion of lifts $`m`$ giving an integral $`n`$ is exactly $`1/R=f/U`$.

**Lemma.** For each $`0<\kappa<1`$ and $`D\ge1`$, the probability that some primitive hit in (1) has

```math
f<U^{1-\kappa}/D \tag{3}
```

is

```math
\ll_{C,K,\kappa} q^{-1/2}+D^{-1}.
```

The estimate is uniform in $`N`$ and in all choices of the integers.

## 2. The two-dimensional part

Apply a linear map sending the rectangle of (2) with $`f=1`$ and $`|l|\le CN`$ to a unit square centered at zero. A reduced basis of the image lattice gives an integral basis $`e_1,e_2`$ before the map, with

```math
(l,z)=a e_1+b e_2,\qquad
|a|\le F_1/f,\quad |b|\le F_2/f,\qquad
F_1\ge F_2>0,\quad F_1 F_2\asymp_{C,K} U/q. \tag{4}
```

Here one may use a Euclidean shortest nonzero vector in the image lattice, complete it to a basis and reduce the component of the second along the first to at most half the first length. The second has at least the first length, so their angle has sine bounded below. The reciprocal lengths times a large absolute constant give (4) by the determinant formula. This argument applies also when one or both bounds are less than one.

Write $`l=A a+B b`$, with $`(A,B)=1`$ by unimodularity. Split $`U=U_0 U_1`$ into coprime parts, $`U_0`$ supported on primes dividing $`A`$ and $`U_1`$ coprime to $`A`$. Factor $`f=f_0 f_1`$ accordingly and write $`R_i=U_i/f_i`$. We bound the probability for $`b\ne0`$ without (3). The condition $`(l,R)=1`$ requires $`(b,R_0)=1`$. At any fixed $`f,b`$ the number of $`a`$ in (4) with $`(A a+B b,R_1)=1`$ is

```math
\frac{2F_1}{f}\frac{\varphi(R_1)}{R_1}+O(\tau(U))
```

by inclusion-exclusion, where $`\tau`$ is the divisor count. Multiply by the lift cost $`f/U`$. The error summed over all $`f\mid U`$ and $`0<|b|\le F_2/f`$ is

```math
\ll F_2\tau(U)^2/U\ll_{C,K} q^{-1/2},
```

using $`F_2^2\ll_{C,K}U/q`$ and the elementary estimate $`\tau(U)=U^{o(1)}`$ as $`U\to\infty`$.

For the main term write $`h=f b`$. At a fixed $`h\ne0`$, the restriction $`(b,R_0)=1`$ forces

```math
f_0=(h,U_0).
```

Indeed at each prime of $`U_0`$ either $`f_0`$ has the full exponent of $`U_0`$ or $`b`$ is a unit. Thus for fixed $`f_1\mid U_1`$ at most one $`f_0`$ is possible, and $`f_1\mid h`$. The main term after summing is at most

```math
\frac{4F_1 F_2}{U}\sum_{f_1\mid U_1}
  \frac{1}{f_1}\frac{\varphi(U_1/f_1)}{U_1/f_1}
  =\frac{4F_1 F_2}{U}\ll_{C,K} q^{-1}.
```

We used $`\sum_{d\mid U_1}\varphi(d)=U_1`$. Tracking the product $`f b`$ prevents any loss from primes dividing the long-coordinate coefficient $`A`$, regardless of the shape of the rectangle.

## 3. The remaining line

If $`b=0`$, primitivity gives $`a=\pm1`$. For the lifts satisfying (3) the union bound costs at most

```math
2\sum_{\substack{f\mid U\\ f<U^{1-\kappa}/D}} f/U
  \le 2\tau(U)U^{-\kappa}/D\ll_\kappa 1/D.
```

This proves the lemma. The surviving row in (1) may vary with the common lift. We will only use the lower bound on $`f`$, which holds outside the exceptional event just estimated.
