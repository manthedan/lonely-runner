# Averaging a Fourier sum over prime lifts

## 1. Setup

Take a large parameter $`H`$, fixed $`0<\tau<1/10`$ and a fixed $`C>2`$. Use

```math
H^\tau\le P\le H^{2\tau},\qquad H^{3\tau}\le M\le H,\qquad
1\le h\le H,\qquad H^{4\tau} h M\le N\le H^C.
```

Write $`Y=Nh`$, $`X=YM`$ and take a set $`V\subset[1,Y]`$ of at most $`N`$ integers with complex coefficients $`|c_v|\le1`$. A smooth compactly supported function $`\psi`$ on the real line and its derivatives are uniformly bounded, with support in a fixed compact set. Write

```math
e(t)=e^{2\pi i t},\qquad
\widehat\psi(u)=\int_{\mathbb R}\psi(x)e(-u x)\,dx.
```

For every prime $`P\le p\le2P`$ define

```math
B_p(t)=\frac1N\sum_{\substack{v\in V\\p\nmid v}} c_v
\sum_{\substack{m\in\mathbb Z\\p\nmid m}}
\psi(m/M)e(mv t).
```

At a real $`s`$ take the $`p`$ lifts $`(s+j)/p`$ with $`0\le j<p`$, allowing a further shift $`\xi/X`$ with $`|\xi|\le1`$. For each $`(v,a)\in\mathbb Z^2`$ set

```math
T_s(v,a)=(x,u)=\left(\frac vY,\frac M P(a-vs)\right).
```

The shortest line $`\ell_s`$ is the line through zero and any nonzero integer vector of shortest image under $`T_s`$, as in [Theorem 1](moments.md#1-estimate).

Poisson summation gives

```math
B_p\left(\frac{s+j}{p}+\frac{\xi}{X}\right)
  =\frac M N\sum_{\substack{v\in V\\p\nmid v}} c_v
\sum_{a\in\mathbb Z}
\widehat\psi\big((P/p)u-\xi x\big)
  \left(1_{a+jv\equiv0\bmod p}-\frac1p\right).
\tag{1}
```

Indeed, first sum over all $`m`$, changing the dual variable $`n`$ to $`a=pn-jv`$. Then subtract the sum with $`m`$ a multiple of $`p`$, which uses all $`a`$ with coefficient $`1/p`$. Denote by $`R_{p,j}(s,\xi)`$ the right side restricted to $`(v,a)\notin\ell_s`$.

**Theorem 2.** There exist $`c>0`$ and an exceptional set $`\mathcal E\subset\mathbb R/\mathbb Z`$ with

```math
|\mathcal E|\ll H^{-c}\frac M{NP},\qquad
\#\{\text{cells meeting }\mathcal E\}
  \ll H^{-c}\frac{h M^2}{P^2}, \tag{2}
```

using any partition into intervals of lengths comparable to $`P/X`$. Outside $`\mathcal E`$ one has

```math
\frac1{P^2}\sum_{P\le p\le2P}\sum_{j=0}^{p-1}
  \sup_{|\xi|\le1}|R_{p,j}(s,\xi)|\ll H^{-c}. \tag{3}
```

All sums over $`p`$ here use primes. The comparison constants may depend on $`\tau,C`$, on the smooth bounds above and, for cells, on the interval length constants. One can take $`c=\tau/(20k)`$ with $`k=\lceil 2/\tau\rceil`$.

## 2. The exceptional set

Let $`K(u)=(1+u^2)^{-3}`$ and put

```math
A(s)=\sum_{v\in V}\sum_{a\in\mathbb Z}K\left(\frac M P(a-vs)\right),
  \qquad m_0=\frac{NP}M.
```

Then

```math
\int A\ll m_0,\qquad
\int\left| A-\int A\right|^2\ll m_0 H^{o(1)}.
```

Use probability measure on the circle. The periodic kernel at $`vs`$ has Fourier coefficient $`(P/M)\widehat K(n P/M)`$ at index $`n`$. These coefficients are $`O_A((P/M)(1+|n|P/M)^{-A})`$ for any fixed $`A>1`$, by integration by parts. Truncate at $`|n|\le H^2`$ with arbitrarily small power error. Every nonzero frequency $`nv`$ has subpower multiplicity by the divisor bound. Parseval and Cauchy–Schwarz give the second estimate since the kernel's sum of squared coefficients is $`O(P/M)`$.

Take $`\mathcal E=\{A>H^{2c}m_0\}`$. The same bound on measure as in (2) holds for any fixed positive multiple replacing the threshold, by Chebyshev. Changing $`s`$ by $`O(P/X)`$ changes each argument by $`O(1)`$ and hence each summand by at most a constant factor in both directions. This proves the cell estimate too.

## 3. Projective tests

Fix $`s`$ outside the exceptional set. In (3) take shifts $`\xi_{p,j}`$ and sum the corresponding terms with coefficients $`\alpha_{p,j}`$ of modulus at most one. It suffices to bound any such sum. Write the kernel with these factors as

```math
\alpha_{p,j}\widehat\psi((P/p)u-\xi_{p,j}x)
  = K(u)\int_{\mathbb R^2}
b_{p,j}(\omega)e(\omega_1 x+\omega_2 u)\,d\omega
  \qquad(0\le x\le1),
```

where $`|b_{p,j}(\omega)|\le C_0 (1+\|\omega\|_2)^{-4}`$. Divide by $`K`$, insert a smooth compact cutoff in $`x`$ equal to one on $`[0,1]`$ and use Fourier inversion. All needed derivatives decrease rapidly in $`u`$ uniformly because $`P/p\ge1/2`$.

For fixed $`\omega`$ rescale the coefficients $`b_{p,j}`$ to magnitude at most $`1/2`$, writing $`b'_{p,j}`$ for the result and retaining the integrable factor $`2C_0(1+\|\omega\|_2)^{-4}`$ outside. Set

```math
f_p(v,a)=
\begin{cases}
  b'_{p,-a/v}-\dfrac1p\sum_{j\bmod p} b'_{p,j}&\text{if }p\nmid v,\\
  0&\text{if }p\mid v.
\end{cases}
```

The index in the first case is computed modulo $`p`$. These functions satisfy all conditions of [Theorem 1](moments.md#1-estimate). In particular, at each nonzero $`v\bmod p`$ the sum over $`a\bmod p`$ vanishes.

Use $`F=P^{-1}\sum_p f_p`$, and $`W=YP/M`$ corresponding to $`T_s`$. By Theorem 1,

```math
\sum_{\substack{v\in V,\ a\in\mathbb Z\\(v,a)\notin\ell_s}}
K(u)|F(v,a)|^{2k}\ll_k W/P^k+P\sqrt W.
```

Indeed $`0\le x\le1`$ and the dyadic regions $`|u|\le2^d`$ for $`d\ge0`$ use $`2^{-d}T_s`$, preserving the excluded line and changing $`W`$ to $`2^{2d}W`$. The decay of $`K`$ makes this summable. Thus by Hölder and the bound on $`A(s)`$, the left side of (3) is at most

```math
\begin{aligned}
  &\ll_k \frac M{NP}
    (m_0 H^{2c})^{1-1/(2k)}
    (W/P^k+P\sqrt W)^{1/(2k)}\\
  &\ll_k H^{2c}\left(\frac h{P^k}
    +\sqrt{\frac{hMP}N}\right)^{1/(2k)}
    \ll_k H^{-c}.
\end{aligned}
```

Here we used $`P^k\ge H^2`$ and $`h M P/N\le H^{-2\tau}`$. Integration in $`\omega`$ costs a constant. This proves (3).

## 4. A rational alternative for the original sums

Suppose also $`V\subset[Y/2,Y]`$. For $`q\ge1`$ put

```math
\mu_q=N^{-1}\#\{v\in V:q\mid v\}.
```

If $`s\notin\mathcal E`$ and

```math
\frac1{P^2}\sum_{P\le p\le2P}\sum_{j=0}^{p-1}
\min\left(1,\sup_{|\xi|\le1}
  \left|B_p\left(\frac{s+j}{p}+\frac{\xi}{X}\right)
\right|\right)\ge H^{-c/2}, \tag{4}
```

then for all sufficiently large $`H`$ the shortest line has a primitive generator $`(q,b)`$ with $`q>0`$ satisfying

```math
\mu_q\gg H^{-c/2}\frac P M,\qquad
q\ll H^{c/2}\frac{hM}P,\qquad
|s-b/q|\ll H^{c/2}\frac P X. \tag{5}
```

Use any real representative of $`s`$, choosing the line for that representative.

Indeed (3) forces the missing line in (1) to contribute. It cannot be vertical. For primes dividing $`q`$, the line contributes nothing. For all other primes the indicated congruence on this line with $`p\nmid v`$ requires $`j\equiv-b/q\bmod p`$. Such lifts cost $`O(1/P)`$ altogether in (4). At each other lift the line contributes only through the subtracted $`1/p`$. For $`(v,a)\in\ell_s`$, $`Y/2\le v\le Y`$, we have

```math
|u|\ge \frac X{2P}|s-b/q|.
```

Thus rapid decay gives

```math
H^{-c/2}\ll_D \frac M P\,
\mu_q (1+(X/P)|s-b/q|)^{-D}
```

for each fixed $`D`$. Since $`\mu_q\le\min(1,h/q)`$, this proves (5) by choosing $`D`$ sufficiently large.

In particular a family of points with property (4), separated by at least $`P/X`$ and of cardinality at least $`hM^2 H^{-c/2}/P^2`$, must have the approximations (5) except for a vanishing fraction. This follows directly by (2).
