# Weighted intervals at primitive rational centers

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

An interval at every primitive point of denominator $`q`$ can be longer than $`1/q`$ or even longer than a period. We count every translate on the real line. Two sums of the radii and weights control the second moment, with the same constants for arbitrary lengths, numbers of intervals per denominator and sizes of weights.

## 1. A square-sum estimate

Take a finite collection of bounded real intervals $`I_{qi}\subseteq[-s_{qi},s_{qi}]`$ indexed by positive integers $`q`$ and an auxiliary index $`i`$. With complex weights $`b_{qi}`$ put

```math
\begin{aligned}
  A_q(I;x)&=\sum_{a\in\mathbb Z:\,(a,q)=1}1_I(x-a/q),
  & A(x)&=\sum_{q,i}b_{qi}A_q(I_{qi};x),\\
  R_q(t)&=\sum_i |b_{qi}|1_{[0,s_{qi}]}(t),
  & H&=\sum_q\phi(q)\int_0^\infty R_q(t)\,dt,\\
  J_*&=\sum_q\phi(q)\int_0^\infty R_q(t)^2\,dt,
  & D_0&=\sum_q\phi(q)\int_{\mathbb R}
    \left|\sum_i b_{qi}1_{I_{qi}}(t)\right|^2dt.
\end{aligned}
```

Here $`\phi`$ is Euler's totient. The term $`D_0\le2J_*`$ is the contribution from using exactly the same rational number twice.

**Theorem.** For uniform $`x`$ on the circle and any $`0<\epsilon<1`$,

```math
\operatorname{Var} A\ll_\epsilon
J_*+H^{2\epsilon}J_*^{1-\epsilon}.
```

For nonnegative weights on $`I_{qi}=[-s_{qi},s_{qi}]`$, this yields the two-sided bound with absolute constants

```math
\mathbb E A^2\asymp H^2+J_*.
```

The two-sided bound holds also with arbitrary decreasing nonnegative profiles $`R_q`$ at the primitive centers, by monotone convergence.

1. [The overlap estimate](overlaps.md) combines the bilinear propositions of [Koukoulopoulos, Maynard and Yang](https://arxiv.org/pdf/2404.14628v2#page=10) with independent radius choices. An exact formula for the displacements over the whole line gives bounds for absolute errors after the coincident centers are removed.
2. [The variance proof](variance.md) splits the weights into layers. It also bounds the probability of at least one hit from a set of distinct primitive grids with small total mean.
3. [The two-list version](bilinear.md) uses the bipartite argument in [§§8–9 of the same paper](https://arxiv.org/pdf/2404.14628v2#page=13). It gives the stronger conclusion

```math
\left|\operatorname{Var} A-D_0\right|
  \ll_\epsilon H^{2\epsilon}J_*^{1-\epsilon}
```

throughout the range, even on summing absolute errors for individual pairs. The variance upper bound and its application below need only the first two chapters.

## 2. Arithmetic progressions in the Fourier sum

Use [the count of weighted intervals at centers of integer speeds](projection.md). Each original center has total weight at most one. At speed $`v\ge B>0`$ an interval of scale $`1/(Nv)`$ has weight $`f_v(m)`$ at numerator $`m`$ depending only on $`v`$ and $`\gcd(v,m)`$. Write $`X`$ for the count and $`r`$ for the sum of the mean weights over the speeds divided by $`N`$. For integers $`Q\ge1`$ and real $`K\ge1`$ let

```math
\tau=\Pr_{j\bmod Q}(\exists v:\ Q/\gcd(Q,v)\mid j),\qquad
\lambda=\min(1,KQ/(NB)).
```

With the enclosing radius at most $`C/(Nv)`$ and $`0<\epsilon<1`$,

```math
\sum_{0<|k|\le K}|\widehat X(Qk)|^2
  \ll_{C,\epsilon}\lambda\tau r+(\lambda\tau)^{1-\epsilon}r^{1+\epsilon}.
```

Thus the frequency cutoff and the divisibility probability act simultaneously. At $`K\to\infty`$ this improves the exponent of $`\tau`$ in [the arithmetic projection estimate](../center-frequency/support.md) from any exponent below $`1/2`$ to any exponent below one when $`r\le1`$. There is a corresponding estimate using [the average over projected centers](projection.md#2-the-combined-estimate).

As one [application to rough moduli](rough.md), the decay exponent of the least allowed prime in [the defect cutoff](../defect-cutoff/projections.md) can be any fixed number below $`1/2`$.

## 3. Exact checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_grids.py
python3 -IB check_profiles.py
```

[The grid check](check_grids.py) compares direct counts on circular cells with the full displacement sum and verifies residue densities, Riemann errors and the radius choices. [The profile check](check_profiles.py) tests weight layers, retained masses, projected square sums and smoothing on exact rational examples. Both use the standard library.
