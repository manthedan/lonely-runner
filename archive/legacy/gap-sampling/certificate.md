# A regularized sampling inequality

[Statement and proof index](README.md)

## 1. Gaps and the finite matrix

Take $`N\ge3`$ and disjoint lists $`A,B`$ of distinct positive integer speeds, with at most $`N`$ speeds in total. Let $`F`$ be the set of times missed by $`A`$ at radius $`1/N`$. More generally take any measurable $`F\subseteq\mathbb T`$ of positive measure $`\gamma`$. Write $`\mathbb E_F`$ for integration on $`F`$ divided by $`\gamma`$.

At uniform time $`t`$ let $`X`$ count hits by $`B`$. A hit means a label $`v\in B`$ and an integer $`m`$ with $`|vt-m|\le1/N`$, understood on periodic lifts. Use the raw count or count just once per distinct center $`m/v`$, retaining the least speed at each center, which has the widest interval. In either case $`X=0`$ at the same times. Put

```math
p=\Pr_F(X=0),\qquad
\mu=\mathbb E_F X,\qquad b=\mathbb E_F X(X-1).
```

For $`\lambda>0`$ and finite $`D\subseteq\mathbb Z`$ containing zero take the sampling constant

```math
S_D=\sup_f\frac{|\mathbb E_F f|^2}{\mathbb E_F[(\lambda+X)|f|^2]},
  \qquad f(t)=\sum_{j\in D}c_j e(jt),\quad f\ne0,
  \qquad e(u)=\exp(2\pi i u).
\tag{1}
```

All the input can be computed using one speed at a time after the center election. With $`a_j=\mathbb E_F e(-jt)`$, set

```math
G_{jk}=\lambda a_{j-k}+
  \sum_{v\in B}\sum_{m\in W_v}
  \frac1\gamma\int_{F\cap I_{vm}}e(-(j-k)t)\,dt,
  \quad
I_{vm}=\{t:\|t-m/v\|\le1/(Nv)\},
```

where $`W_v\subseteq\{0,\ldots,v-1\}`$ lists the retained numerators. Then $`S_D=a^*G^{-1}a`$ with $`a`$ restricted to $`D`$. Indeed the denominator is $`c^*Gc`$, strictly positive for nonzero $`c`$ because a nonzero trigonometric polynomial has only finitely many zeros. The numerator is $`|a^*c|^2`$. This proves the formula by Cauchy–Schwarz.

For raw counts and $`F=\mathbb T`$ the second term in $`G_{jk}`$ simplifies to

```math
\frac2N\sum_{\substack{v\in B\\v\mid(j-k)}}
{\mathrm{sinc}}\!\left(\frac{2(j-k)}{Nv}\right),
  \qquad {\mathrm{sinc}}(x)=\frac{\sin(\pi x)}{\pi x},\quad {\mathrm{sinc}}(0)=1.
```

This follows by summing the translated integrals. The full matrix requires only the single-speed Fourier coefficients on $`D-D`$.

## 2. A finite inequality with second moments

For each integer $`j\ge2`$ set

```math
U_j=
  \frac{(\lambda+j)(\lambda+j+1)
  -(\mu-1)(\lambda+2j+1)+b}
{(\lambda+1)(\lambda+j)(\lambda+j+1)}.
```

Then

```math
S_D\le S_\infty:=\mathbb E_F\frac1{\lambda+X}
  \le U_j+\frac{j(j+1)p}{\lambda(\lambda+1)(\lambda+j)(\lambda+j+1)}.
\tag{2}
```

The first bound is Cauchy–Schwarz. The second follows by averaging the exact identity

```math
\frac1{\lambda+x}
  =\frac1{\lambda+1}
  -\frac{(x-1)(\lambda+2j+1-x)}
{(\lambda+1)(\lambda+j)(\lambda+j+1)}
  -\frac{(x-1)(x-j)(x-j-1)}
{(\lambda+1)(\lambda+j)(\lambda+j+1)(\lambda+x)}.
```

The last term is nonpositive on the positive integers. When $`p=0`$ and $`\mu>1`$, choosing $`j=\lfloor b/(\mu-1)\rfloor`$ is sharp among all integer laws with these moments. Indeed $`b/(\mu-1)\ge2`$ is the mean under the weights $`X-1`$. Replacing the resulting probability law by the mixture on $`j,j+1`$ of the same mean minimizes the mean of any convex function. Apply this to $`1/(X-1)`$ to see that on undoing the weights the masses at $`j,j+1`$ sum to at most one. Put the rest at $`1`$. The final term then vanishes.

At $`\lambda=1`$ and $`j=3`$ this gives

```math
p\ \ge\ \frac{10}3
  \left(S_D-\frac{28-8\mu+b}{40}\right).
\tag{3}
```

In particular the threshold at $`\mu=2,b=4`$ is $`2/5`$. The law on $`1,4`$ with masses $`2/3,1/3`$ saturates the scalar inequality at these moments. For a Poisson law of mean $`0\le\mu\le2`$ one has

```math
S_\infty=\int_0^1 e^{-\mu u}\,du
  >\frac{28-8\mu+\mu^2}{40}+\frac1{32}.
\tag{4}
```

Indeed the difference before subtracting $`1/32`$ has positive second derivative, since the integral's second derivative is at least $`(1-5e^{-2})/4>1/20`$. The difference has negative first derivative at $`2`$ and value $`1/10-e^{-2}/2>1/32`$ there, using $`e^2>80/11`$.

For the distinct-center count one always has $`b\le4/\gamma`$. To see this, let $`v,w`$ be different speeds, $`g=\gcd(v,w)`$ and $`l=vw/g`$. Differences of centers modulo one range over the points $`k/l`$, each with multiplicity $`g`$. Let $`J`$ be the convolution on the real line of the indicators of the two centered intervals of half-widths $`1/(Nv),1/(Nw)`$. For the distinct centers the integral of the product of the two counts is at most

```math
g\sum_{k\in\mathbb Z\setminus\{0\}}J(k/l)
  \le gl\int_{\mathbb R}J = 4/N^2.
```

The estimate uses that $`J`$ is even and nonincreasing on the positive half-line, and includes all periodic lifts. Summation over ordered labels and restriction to $`F`$ give the claim. Also $`b\le\mu^2+o(1)`$ can be used directly in (3) whenever that stronger estimate is available.

## 3. Uniform bandwidth

For $`D=[-M,M]\cap\mathbb Z`$, $`M\ge1`$, an absolute constant $`C`$ gives

```math
0\le S_\infty-S_D
  \le \frac{C\sum_{v\in B}v}{\gamma\lambda^2 M}.
\tag{5}
```

There is no moment assumption on $`X`$, and no boundary assumption on $`F`$. In particular a fixed multiple of the total number of speed centers suffices for fixed precision, $`\gamma`$ bounded below and $`\lambda`$ bounded below.

For the proof put $`h(t)=1/(\lambda+X(t))`$. By completing the square in
$`2\operatorname{Re}\mathbb E_F f-\mathbb E_F[(\lambda+X)|f|^2]`$, whose maximum on this linear space is $`S_D`$, the difference in (5) is

```math
\inf_f \mathbb E_F[(\lambda+X)|f-h|^2].
```

Let $`m=\lfloor M/2\rfloor+1`$ and take the probability density $`K`$ proportional to $`|\sum_{j=0}^{m-1}e(jt)|^4`$. It has frequencies in $`[-M,M]`$ and $`\int\|s\|K(s)\,ds\ll1/M`$. Indeed the normalizing integral is $`\gg m^3`$ by restricting to $`\|t\|\le1/(10m)`$ and the geometric sum is bounded by $`\min(m,1/(2\|t\|))`$. Take $`f=K*h`$. For nonnegative $`x,y`$,

```math
(\lambda+x)\left|\frac1{\lambda+x}-\frac1{\lambda+y}\right|^2
  \le \frac{|x-y|}{\lambda^2}.
```

By Jensen, an upper bound on the error is

```math
\frac1{\gamma\lambda^2}\int_{\mathbb T}K(s)
\int_{\mathbb T}|X(t+s)-X(t)|\,dt\,ds.
```

Each retained center contributes at most $`2\|s\|`$ to the inner integral. This proves (5).

## 4. Sparse frequencies adapted to the labels

One can remove the dependence of (5) on the largest speed in the raw-count version. More generally let $`r_v\mid v`$ be any positive integer such that the chosen centers at $`v`$ are invariant under translation by $`1/r_v`$. One can always use $`r_v=1`$, use $`r_v=v`$ for raw counts, or use $`r_v=\gcd B`$ for the least-speed election in $`B`$.

Let $`h_1,\ldots,h_s`$ be positive integers and $`m_i`$ positive integers. Use the dictionary of all sums $`\sum_i k_i h_i`$ with $`|k_i|\le 2(m_i-1)`$. For each $`v`$ choose any representation $`r_v=\sum_i n_{vi}h_i`$ with integer coefficients. A missing representation means infinite cost in the second entry of the minimum below. Then

```math
S_\infty-S_D
  \le \frac{2}{\gamma\lambda^2}
\sum_{v\in B}
\min\left(\frac2N,\ \frac{\sqrt2\,v}{r_v}
  \sum_i\frac{|n_{vi}|}{m_i}\right).
\tag{6}
```

In particular the estimate tolerates any $`o(N)`$ outliers at cost $`o(1)`$ if $`\gamma,\lambda`$ are bounded below. In the raw case one can sample an entire progression of rank $`s`$ and bounds $`|n_{vi}|\le L_i`$ by taking $`m_i=\lceil RNsL_i\rceil`$ for $`L_i\ge1`$. This costs $`O((\gamma\lambda^2 R)^{-1})`$ in (6), irrespective of the sizes of the generators or any relations among them.

To prove (6) normalize the nonnegative kernel

```math
\prod_{i=1}^s |D_{m_i}(h_i t)|^4,
  \qquad D_m(t)=\sum_{j=0}^{m-1}e(jt)
```

to integral one. Call the resulting density $`K`$. We have

```math
\int\|h_i t\|^2K(t)\,dt\le2/m_i^2.
```

Indeed $`\|t\|^2|D_m(t)|^4\le |D_m(t)|^2/4`$. The Fourier coefficients $`\phi(k)=(m-|k|)_+`$ of $`|D_m|^2`$ satisfy $`\phi*\phi\ge (m^2/8)\phi`$. For $`0\le k\le m`$ retain $`0\le j\le m/2`$ in the convolution, so $`\phi(j)\ge m/2`$ and $`\phi(k-j)\ge\phi(k)/2`$. Use symmetry at negative $`k`$. The Fourier coefficients of all other factors are nonnegative. Multiplying and integrating proves the claimed bound after normalization.

Returning to the Jensen estimate of §3, the cost of a shift $`t`$ at label $`v`$ is at most $`2(v/r_v)\|r_vt\|`$ by periodicity, and always at most $`4/N`$ by total length. Average these two estimates, using Cauchy–Schwarz on each generator in the first. This gives (6).
