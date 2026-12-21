# Iterating the translations

[Setup](README.md) · [Proof](operator.md) · [Application](hits.md)

## 1. A bound for arbitrary starting measures

Assume $`W>0`$. Define the step distribution, counting multiplicities, by

```math
\mu=\frac1{WM}\sum_z w\sum_{m=1}^M\delta_{s_{zm}},
  \qquad d=(1+H/M)D_*/W,\qquad b=H/X.
```

**Corollary 2.** For any finitely supported function $`A`$,

```math
\|\mu*A\|_2^2\ll_C d\|A\|_2^2+b\|A\|_1^2.
\tag{10}
```

Indeed on supports of size at most $`l`$ we have $`\|\mu*A\|_2^2\ll_C(d+bl)\|A\|_2^2`$ by (3), taking the dual test function arbitrary and applying Cauchy–Schwarz in $`z,m`$. Order the entries of $`A`$ by decreasing magnitude and split into successive blocks of $`l`$ entries, the last possibly shorter. Each block after the first has $`\ell^2`$ norm at most the preceding block's $`\ell^1`$ norm divided by $`\sqrt l`$. Thus

```math
\|\mu*A\|_2\ll_C\sqrt{d+bl}
  \left(\|A\|_2+l^{-1/2}\|A\|_1\right).
```

Take $`l=\max(1,\lceil d/b\rceil)`$, using also $`\|A\|_2\le\|A\|_1`$ when $`d<b`$. This proves (10).

For $`k`$ choices of the data on the same group, with possibly different pairs, records and homomorphisms, suppose $`d_i\le d\le1,\ b_i\le b`$. Start with a finitely supported probability $`\nu`$. Repeated application gives

```math
\|\mu_k*\cdots*\mu_1*\nu\|_2^2
  \ll_{C,k} d^k\|\nu\|_2^2+b.
\tag{11}
```

This bounds the probability that two independent samples of the final sum coincide. In particular, for uniform $`\nu`$ on a nonempty finite set $`U`$, any set carrying at least a fraction $`\beta>0`$ of the output has size

```math
\gg_{C,k}\frac{\beta^2}{d^k/|U|+b}
```

by Cauchy–Schwarz. The same assertion holds with each step law conditioned on any event in the record and multiplier of probability at least $`\delta>0`$, at a cost $`\delta^{2k}`$ in this lower bound by comparison with the unconditioned product.

## 2. Rounding and additive energy

Take $`Q=\lceil X/R\rceil`$ and $`\Gamma=\mathbb Z/Q\mathbb Z`$ with $`\phi(v)=v/Q`$. Here a direct proof gives another version of (3) with an energy term. Normalize $`A,B`$ to have counting $`\ell^2`$ norm one. Then

```math
\sum_z w\sum_{m=1}^M|\langle A,T_{s_{zm}} B\rangle|^2
  \ll_C (M+H)D_*+\frac{WMH}{X}\|A*\widetilde B\|_2^2,
  \qquad\widetilde B(v)=\overline{B(-v)}.
\tag{12}
```

Use $`\widehat A(r)=\sum_v A(v)e(-rv/Q)`$. The correlation, up to conjugation, is the Fourier sum at $`s_{zm}/Q`$ with coefficients $`\rho_r=\widehat A(r)\overline{\widehat B(r)}/Q`$ for $`0\le r<Q`$. Parseval and Cauchy–Schwarz give

```math
\|\rho\|_1\le1,\qquad
\|\rho\|_2^2=\|A*\widetilde B\|_2^2/Q.
```

Use (5) with $`D=Q-1<X/R`$ and expand the perturbations as in (7), since $`rCR/X\le C`$ throughout. This proves (12). For normalized indicators the energy term is the number of equal differences between the sets divided by the product of their sizes. It can be much smaller than the smaller cardinality.

## 3. A limit for the iterated estimate

The scale $`X/H`$ cannot in general be raised in (11) for the allowed rounded steps, even with polynomial heights and a small divisor term. Take $`H\to\infty`$, $`M=H,\ x=H^3,\ y=1`$. For every integer $`H/2<c\le H`$ choose

```math
z=\lfloor x/c\rfloor,\qquad a=-1,\qquad b=x-cz,\qquad w=1.
```

Then $`f=c`$ and $`D_*/W\le H^{-1+o(1)}`$ by the divisor bound for integers up to $`H^3`$. Round to the nearest point of the cyclic grid in §2. Every output from a point mass has squared norm at least $`1/Q=H/X`$ by Cauchy–Schwarz. With three identical step laws, the first term of (11) is $`H^{-3+o(1)}`$. This example concerns the finite operator hypotheses alone.
