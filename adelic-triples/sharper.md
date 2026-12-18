# A sharper mixed norm on the prime shells

[Main results and proof index](README.md)

Use the notation and duality reduction of [the shell calculation](shells.md). Below we prove that its bound holds with

```math
1+\widetilde C_{p,k,d},\qquad \widetilde C_{p,k,d}=O_k(Q^{-1/k}),\qquad Q=p^d.
```

This gives the range $`d>k`$ in [the transfer theorem](README.md#1-a-transfer-principle). In particular the adelic trilinear inequality holds also in dimension four.

## 1. Analytic family

Take $`k\ge3`$, $`q=k/(k-1)`$, $`\theta=2/k`$ and $`c=1-\theta`$. As in that calculation use a finite set of shells and arbitrary measure-preserving maps $`v_j`$ from $`(0,L)`$ onto the unit shell in the measure sense. In the dual test write $`f=h^{1/q}A`$ and $`g_j=w^{1/q}B_j`$, with $`h,w`$ probability densities, $`|A|=1`$ and $`\sum_j|B_j|^k=1`$ on their supports. Use the same reductions to simple functions. Put

```math
\beta_j=|B_j|^k,\qquad \zeta_j=B_j/|B_j|
```

where the terms with $`B_j=0`$ are omitted. Define

```math
F(z)=\sum_j\int\chi(p^j x\cdot v_j(t))
(h(x)w(t))^{1-z/2}
(\beta_j(t)Q^{-j})^{z/2} A(x)\zeta_j(t)\,dx\,dt.
```

At $`\theta`$ this gives the desired pairing. On $`\Re z=1`$ the absolute value is at most one, by Plancherel on the disjoint shells and Cauchy with $`\int w\sum_j\beta_j=1`$. The contribution of this boundary to the strip Poisson formula is therefore at most $`\theta`$.

Use the same harmonic measure $`\omega_0`$ on $`\Re z=0`$ and its Fourier transform

```math
K(s)=\int e^{iys}\,d\omega_0(y)
  \le \min(c,e^{-\theta|s|})
```

which is nonnegative with $`K(0)=c`$. We now estimate the other boundary contribution.

## 2. A second use of Plancherel

Partition the positive support of $`h`$ by $`E_a=\{x:2^a\le h(x)<2^{a+1}\}`$ for integers $`a`$. Put $`m_a=\int_{E_a}h`$, omitting zero masses. For $`w(t)>0`$ set

```math
\begin{aligned}
  u_{a,j}(t)&=2^a w(t)Q^j,\\
  L_{a,j}(t)&=\zeta_j(t)\int_{E_a} h(x)A(x)\chi(p^j x\cdot v_j(t))
    K\!\left(\tfrac12\log\frac{Q^j h(x) w(t)}{\beta_j(t)}\right)\,dx.
\end{aligned}
```

Set $`L_{a,j}=0`$ when $`\beta_j=0`$. All integrands over $`t`$ below are taken as zero where $`w(t)=0`$, including those with $`u_{a,j}`$ in the denominator. Since $`K`$ is even, the left contribution is $`\sum_{a,j}\int w L_{a,j}`$. In particular for $`d_{a,j}=|L_{a,j}|/m_a`$ we have

```math
d_{a,j}\le \min\big(c,(\beta_j/u_{a,j})^{1/k}\big). \tag{1}
```

We also have

```math
\sum_{a,j}\int w(t)\frac{|L_{a,j}(t)|^2}{u_{a,j}(t)}\,dt
  \le 2 c^2. \tag{2}
```

Indeed insert the representation of $`K`$ by $`\omega_0`$ and use Cauchy in that measure of mass $`c`$. At each fixed $`a,y`$ the Fourier input is $`1_{E_a}h^{1+iy/2}A`$, common to the shells. Thus by Plancherel and the measure-preserving property of $`v_j`$,

```math
\sum_j Q^{-j}\int |L_{a,j}(t)|^2\,dt
  \le c^2\int_{E_a}h^2
  \le 2c^2 2^a m_a.
```

Multiply by $`2^{-a}`$ and sum to obtain (2).

## 3. A numerical inequality

Use the thresholds

```math
\tau_1=1/4,\qquad
\tau_r=\frac{1}{4r(r+1)}\quad(r\ge2).
```

For finitely many $`d_i\in[0,c]`$, indexed by integers, we claim

```math
\left(\sum_i d_i-c\right)_+
  \le\frac4c\sum_{i<j}d_i d_j
1_{\{\max(d_i,d_j)\ge c\tau_{j-i}\}}. \tag{3}
```

By homogeneity take $`c=1`$, and put $`S=\sum d_i\ge1`$. If the largest entry is at least $`1/4`$, its pairs alone give at least $`(S-1)/4`$ inside the sum. Otherwise the sum of all products is at least $`S(S-1/4)/2`$ by expanding $`S^2`$. The omitted pairs cost at most $`S\sum_{r\ge1}\tau_r=3S/8`$. The difference is at least $`S(S-1)/2`$.

## 4. Summation

Apply (3) for fixed $`a,t`$ to $`d_{a,i}(t)`$. Multiply by $`m_a`$ and integrate against $`w(t)\,dt`$, summing over $`a`$. The main contribution is at most $`c`$. For the excess, fix $`r=j-i>0`$ and put

```math
D_i(t)=(c\tau_r)^{-k}(\beta_i(t)+Q^{-r}\beta_{i+r}(t)).
```

For a contributing pair, (1) implies $`u_{a,i}\le D_i`$. Also by (1),

```math
m_a d_{a,i}d_{a,i+r}
  \le Q^{-r/k}|L_{a,i}|(\beta_{i+r}/u_{a,i})^{1/k}.
```

Summing the latter expression on the indicated range costs at most

```math
Q^{-r/k}\sqrt2\,c
  \left(\sum_{a,i}\int w(t)\,
\beta_{i+r}^{2/k}u_{a,i}^{c}
1_{\{u_{a,i}\le D_i\}}\,dt\right)^{1/2}
```

by Cauchy and (2). For each $`t,i`$ the $`u_{a,i}`$ form a geometric progression in $`a`$. Hence the quantity in parentheses is at most

```math
\frac{1}{1-2^{-c}}\int w\sum_i\beta_{i+r}^{2/k}D_i^c
  \le \frac{(c\tau_r)^{-(k-2)}(1+Q^{-r})^c}{1-2^{-c}},
```

using Hölder and $`\sum_i\beta_i=1`$, padding with zero entries as needed.

On combining both strip boundaries, (3) therefore gives the asserted estimate with

```math
\widetilde C_{p,k,d}=4\sqrt{\frac{2}{1-2^{-c}}}
\sum_{r\ge1}Q^{-r/k}(c\tau_r)^{-(k-2)/2}
(1+Q^{-r})^{c/2}. \tag{4}
```

The series is $`O_k(Q^{-1/k})`$ uniformly for $`Q\ge2`$ by geometric decay. The reductions to decreasing rearrangements and the adelic transfer remain unchanged. One may use the smaller of this bound and the earlier bound separately at each prime.

## 5. Order in $`Q`$

The exponent $`1/k`$ in a uniform estimate for this mixed norm cannot be increased. Take $`f=1_{\mathbb Z_p^d}+Q^{1/q}1_{p\mathbb Z_p^d}`$. Its input norm to power $`q`$ is

```math
1-Q^{-1}+(1+Q^{-1/q})^q=2+O_k(Q^{-1/q}).
```

On the shells $`j=-1`$ and $`j=0`$ the normalized absolute transforms are constant, respectively $`1`$ and $`1+Q^{-1/k}`$. These alone give the mixed norm to power $`q`$ at least

```math
(1-Q^{-1})^{q/k}\left(1+(1+Q^{-1/k})^q\right)
  =2+qQ^{-1/k}+o_k(Q^{-1/k}).
```

Thus the norm ratio is at least $`1+(\tfrac12+o_k(1))Q^{-1/k}`$. This lower bound concerns the local mixed norm only.
