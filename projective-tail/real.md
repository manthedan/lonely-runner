# Balancing real directions

[Main results and proof index](README.md)

Let $`\mu`$ be a finite measure of bounded support on $`\mathbb R^2`$ assigning mass zero to each line through zero. Assume initially $`\mu\ne0`$. Put

```math
E=\int|\det(x,y)|\,d\mu(x)\,d\mu(y)>0.
```

We use a coordinate on the projective circle chosen for the measure $`|\det(x,y)|\,d\mu(x)\,d\mu(y)`$. Its two marginals become uniform after normalization, and its mass close to the diagonal satisfies a stronger bound.

## 1. A circle coordinate

Write $`\theta(x)\in[0,\pi)`$ for direction modulo $`\pi`$. Let $`f`$ be the image of $`|x|\,d\mu(x)`$ under $`\theta`$, using Euclidean length. It is nonatomic. Define the positive $`\pi`$-periodic function

```math
h(\theta)=\int|\sin(\theta-\phi)|\,df(\phi).
```

Then $`\int h\,df=E`$. We need

```math
E\int_0^\pi h^{-2}\le\pi^2/2. \tag{1}
```

We include an elementary proof. The function $`h`$ is Lipschitz, bounded away from zero by compactness, and satisfies $`h''+h=2f`$ in the sense of distributions on the circle of length $`\pi`$. The factor two is the jump of the derivative of $`|\sin|`$ at zero. Hence

```math
2E=\int_0^\pi (h^2-(h')^2)\,d\theta.
```

For example one may test the equation by smooth periodic approximations to $`h`$ converging uniformly and with first derivatives converging in $`L^2`$.

Set $`D=\int_0^\pi h^{-2}`$ and let $`\psi(\theta)=(\pi/D)\int_0^\theta h^{-2}`$. The function $`F=h e^{i\psi}`$ satisfies $`F(\theta+\pi)=-F(\theta)`$. Its Fourier series on the circle of length $`2\pi`$ thus has only odd frequencies. By Parseval,

```math
\int_0^\pi h^2\le\int_0^\pi |F'|^2
  =\int_0^\pi(h')^2+\pi^2/D,
```

which proves (1).

For $`0<\beta-\alpha<\pi`$ we also have

```math
\frac{\sin(\beta-\alpha)}{h(\alpha)h(\beta)}
  \le\int_\alpha^\beta h(\theta)^{-2}\,d\theta.
\tag{2}
```

In fact, with $`e_\theta=(\cos\theta,\sin\theta)^T`$, the set

```math
\left\{x:\int|\det(x,e_\phi)|\,df(\phi)\le1\right\}
```

is convex with radial function $`1/h`$. The triangle with vertices zero and the boundary points at $`\alpha,\beta`$ lies in the indicated sector. Comparing twice the two areas gives (2).

Use the coordinate

```math
u(\theta)=E^{-1}\int_{[0,\theta)}h\,df
```

modulo one. It takes $`h\,df/E`$ to uniform measure and is one-to-one up to a null set for that measure since the latter on directions is nonatomic. Write $`\theta(u)`$ for a nondecreasing quantile inverse on $`[0,1)`$ and extend by $`\theta(u+1)=\theta(u)+\pi`$. From now on call $`u(\theta(x))`$ the coordinate of $`x`$.

Under the determinant measure normalized by $`E`$, the density of the two coordinates $`u,v`$ is

```math
\frac{E|\sin(\theta(v)-\theta(u))|}
{h(\theta(u))h(\theta(v))}.
```

Thus the forward difference $`s=(v-u)\bmod1`$ has density at most $`\pi^2s/2`$ on $`[0,1)`$. To see this, integrate the displayed density at $`v=u+s`$ in $`u`$. By (2) the integral is at most

```math
E\int_0^1\left[\int_{\theta(u)}^{\theta(u+s)} h^{-2}\right]du
  =EsD\le\pi^2s/2.
```

The equality follows because $`\int_0^{\theta(u)}h^{-2}-uD`$ is periodic. Endpoint cases in (2) follow by nonnegativity. In particular for any $`0<a<1`$ the mean cost $`(a-s)_+`$ is at most

```math
\pi^2 a^3/12. \tag{3}
```

## 2. Groups with a common linear functional

Consider a random finite list of points $`(x,z)\in\mathbb R^2\times\mathbb R`$. Suppose its ordered distinct-pair measure is bounded above by $`\rho\otimes\rho`$ where

```math
d\rho(x,z)=g(x,z)\,d\mu(x)\,dz,\qquad w=\int d\rho
```

for a bounded nonnegative measurable density $`g`$ with bounded support. As before $`\mu`$ is finite with bounded support and no mass on any line through zero. Form groups with at most one group using any given unordered pair, such that in each group some row $`t\in\mathbb R^2`$ satisfies $`z=t x`$ throughout. The groups can be chosen measurably using any additional data.

For real $`u\ge0`$ set

```math
B_a(u)=\sum_{j\ge1}(a u-j)_+.
```

We claim that with $`n_G`$ the group sizes,

```math
\mathbb E\sum_G B_a(n_G)\le\frac{\pi^2 a^3}{12}w^2. \tag{4}
```

Indeed almost surely every distinct pair has a unique common row $`t`$. In the product majorant change the two vertical variables to $`t`$ by $`(z,z')=(t x,t y)`$. The result is

```math
|\det(x,y)|\,d\mu_t(x)\,d\mu_t(y)\,dt,\qquad
d\mu_t(x)=g(x,t x)\,d\mu(x).
```

Use the circle coordinate for $`\mu_t`$ to price this pair at $`(a-s)_+`$, with $`s`$ the forward difference as in §1. The price is a measurable function of the pair, since the defining integrals are measurable in $`t`$ and the endpoints. Use zero cost at $`t`$ with $`\mu_t=0`$. The expected sum of prices over all pairs is at most the right side of (4) by (3) and the change of variables. Almost surely no distinct pair lies at a row of zero mass or has coinciding circle coordinates, by the product majorant.

All members of one group of size $`n\ge2`$ use the same coordinate map. Order their coordinates cyclically. For each $`1\le j<n`$ the forward differences to the $`j`$-th successors have sum $`j`$, since each consecutive gap occurs $`j`$ times. Thus their total cost is at least $`(a n-j)_+`$. Sum over $`j`$ and use disjointness of the groups' pairs. This proves (4).

Two useful consequences follow. First, for $`r>1`$ take $`a=1/r`$. Since $`2B_a(u)\ge (au)(au-1)_+`$ by linear interpolation between consecutive integers of $`au`$,

```math
\mathbb E\sum_G n_G(n_G-r)_+
  \le \frac{\pi^2}{6r}w^2. \tag{5}
```

Second, for integer $`k\ge2`$ take $`a=3/(2k)`$. In a group of size $`n\ge k`$ the prices on any $`k`$ points sum to at least $`B_a(k)=1/2`$. Every ordered pair is counted with probability $`k(k-1)/(n(n-1))`$ in a uniform subset of size $`k`$. Therefore (3) gives

```math
\mathbb E\sum_{G:\ n_G\ge k} n_G(n_G-1)
  \le\frac{9\pi^2(k-1)}{16 k^2}w^2. \tag{6}
```

This uses only the comparison for ordered distinct pairs. There is no bound on the number of groups through a point.
