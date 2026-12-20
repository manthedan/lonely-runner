# Interchanging the real frequencies

[Theorem](README.md) · [Coordinates](blocks.md) · [Kernel](kernel.md)

## 1. Two real coordinates

Use (6) without $`c_0`$ and the variable $`\eta`$, and add a real
coordinate $`s`$ with Lebesgue measure. We construct a self-adjoint
contraction $`A`$ on

```math
L^2(ds\,e^{2\rho}d\rho\,d\lambda)
```

commuting with bounded multipliers in $`s`$ and all the operators

```math
U_p F(s,\rho,k)=p^{-1/2} F(s+\log p,T_p(\rho,k)). \tag{10}
```

Here $`T_p`$ is (7). The key is a second real coordinate
$`-\rho`$ whose change under a prime depends on the sign of $`k_p`$.

Use

```math
u=s+\rho,\qquad v=-\rho,\qquad
h(u,v,k)=e^\rho F(s,\rho,k).
```

This change is unitary to $`L^2(du\,dv\,d\lambda)`$. The operator
$`U_p`$ increments $`k_p`$ by one in the argument, shifts $`u`$ by
$`\log p`$ when $`k_p\ge0`$ and $`v`$ by $`\log p`$ otherwise, and has
multiplier
$`\sqrt{\lambda_p(k_p+1)/\lambda_p(k_p)}`$.
Take the unitary Fourier transform in $`u,v`$ using positive
exponents $`e^{i(\tau u+\sigma v)}`$.

At $`p`$ use the orthonormal basis $`e_j`$ of normalized atoms in
$`\ell^2(\lambda_p)`$ for $`j\in\mathbb Z`$. At $`(\tau,\sigma)`$ put

```math
\alpha=p^{-i\tau},\qquad\beta=p^{-i\sigma},\qquad
\xi=\sigma-\tau,\qquad \zeta=\beta/\alpha=p^{-i\xi},\qquad
r=p^{-1/2}.
```

In this basis (10) has output coefficient at $`j`$ equal to the
input coefficient at $`j+1`$ times $`\alpha`$ for $`j\ge0`$ and times
$`\beta`$ for $`j<0`$. On the unit circle with probability Haar
measure take the unitary

```math
B_{\alpha,\beta} e_j=
  \alpha^{\max(j,0)}\beta^{\min(j,0)} z^{-j}.
```

It turns this shift into multiplication by $`z`$. The image of
the unit vector $`\mathbf 1`$ is

```math
b_{\alpha,\beta}(z)=
  \sqrt{c_p}\,\frac{1-r^2\alpha/\beta}
{(1-r\alpha/z)(1-rz/\beta)} \tag{11}
```

by summing a geometric series on either side of zero.

## 2. The local unitary

The functions $`b_{\alpha,\beta}`$ and $`b_{\beta,\alpha}`$ have
the same modulus everywhere. Thus

```math
D_{\alpha,\beta}=
  B_{\alpha,\beta}^{-1}
M_{b_{\alpha,\beta}/b_{\beta,\alpha}}B_{\beta,\alpha}
\tag{12}
```

is unitary, fixes $`\mathbf 1`$ and intertwines the shift at
$`(\sigma,\tau)`$ with that at $`(\tau,\sigma)`$. Here $`M`$ denotes
multiplication by the subscript. Its adjoint is $`D_{\beta,\alpha}`$.

The entries depend on the two frequencies only through $`\xi`$.
For $`j,k\in\mathbb Z`$ put

```math
h(j,k)=
\begin{cases}
  \min(|j|,|k|),&jk>0,\\
  0,&jk\le0.
\end{cases}
```

Writing $`a=1/p`$, the entries in the normalized basis are

```math
(D_{\alpha,\beta})_{jk}=
\zeta^{h(j,k)}
\begin{cases}
  (1-2a+a\zeta)/(1-a\zeta), & j=k,\\
  r^{|j-k|}(1-\zeta)(1-a)/(1-a\zeta), & j\ne k.
\end{cases} \tag{13}
```

Indeed put $`w=z/\alpha`$. The ratio in (12) is

```math
\frac{1-a/\zeta}{1-a\zeta}
  \frac{(1-r\zeta/w)(1-rw)}{(1-r/w)(1-rw/\zeta)}.
```

For $`n>0`$ its coefficients at $`w^{-n},w^n`$ are respectively
$`r^n(1-\zeta)(1-a)/(1-a\zeta)`$ and that value times
$`\zeta^{-n}`$ by geometric expansion, with constant coefficient
as in (13). The basis changes multiply the coefficient at
$`w^{-(j-k)}`$ by $`\zeta^{\max(k,0)-\min(j,0)}`$, giving (13).

## 3. Adjustment at large primes

Fix $`P_0`$ large, to be chosen later. At $`p\le P_0`$ leave (12)
unchanged. At $`p>P_0`$ multiply only its off-diagonal entries by
$`(1+1/p)^{-1}`$. Call the resulting operator $`D_p(\xi)`$ in both
cases. It is a contraction since it is a convex combination of
(12) and its diagonal part. It still intertwines the two shifts,
because the shift operation on the two indices simultaneously
preserves equality and inequality. Equivalently if $`B,B'`$ are
the two weighted shifts and $`BD=DB'`$, the entry equation relates
$`D_{j+1,k}`$ to $`D_{j,k-1}`$. They are on the same diagonal.
Also $`D_p(\xi)^*=D_p(-\xi)`$.

The local cost on the original unit vector is

```math
\|D_p(\xi)\mathbf 1-\mathbf 1\|
  \ll p^{-3/2}\qquad(p>P_0). \tag{14}
```

In fact in the diagonal part the entry at zero differs from one
by $`O(1/p)`$ by (13), and all other coordinates have total
squared mass $`O(1/p)`$ in $`\mathbf1`$. Thus the diagonal part
changes this unit vector by $`O(p^{-1/2})`$ in norm. It receives
weight at most $`1/p`$, and (12) preserves the vector exactly.

## 4. Acting on the product

Let $`D(\xi)`$ be the strong limit of the products of $`D_p(\xi)`$
on increasing finite sets of primes, acting on $`L^2(d\lambda)`$.
It exists on functions of finitely many coordinates by (14)
and telescoping, hence on the whole space by contractivity.
It is strongly measurable, $`D(\xi)^*=D(-\xi)`$ by taking matrix
elements, and it intertwines all the shifts at the swapped and
original frequencies. Uniformly in $`\xi`$,

```math
\|D(\xi)\mathbf 1-\mathbf 1\|
  \ll \sum_{p>P_0}p^{-3/2}=o_{P_0\to\infty}(1).
\tag{15}
```

Take the real function $`\psi(t)=1_{[0,1]}(t)`$ and use
$`\widehat\psi(\xi)=\int e^{-i\xi t}\psi(t)\,dt`$. Define $`A`$ in
the Fourier variables of §1 by

```math
\widehat{A h}(\tau,\sigma)
  =\widehat\psi(\sigma-\tau)\,
D(\sigma-\tau)\widehat h(\sigma,\tau). \tag{16}
```

Here the notation for $`A`$ includes the unitary change to $`h`$.
This is a self-adjoint contraction by the adjoint identity, reality
of $`\psi`$ and $`\|\psi\|_1=1`$. It commutes with (10) by the shift
intertwining, and with multiplication by $`e^{i b s}`$, $`b\in\mathbb R`$,
because $`s=u+v`$ and joint translation of both frequencies preserves
$`\sigma-\tau`$. Thus it commutes with all bounded multipliers in $`s`$.
The next chapter computes an actual kernel at each $`s`$ after the
adjustment in §3.
