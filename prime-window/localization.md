# A localization lemma for prime sums

[Main results and proof index](README.md)

Suppose $`L\ge c_0D`$, where $`D=H^{\gamma+o(1)}`$, $`\gamma>0`$, $`L=H^{\ell+o(1)}`$ with $`\ell`$ bounded. Let $`\mathcal D`$ be the primes in some interval in $`[D,2D]`$, with at most $`O(D H^{-c})`$ exceptions, $`c>0`$. Uniformly in these choices and in bounded families of smooth compactly supported tests inside $`(0,\infty)`$, we have the following implication:

```math
\left|\frac1L\sum_{\pi\in\mathcal D}\sum_{m\ge1}
\psi(\pi m/L)\mathrm e(\pi m\theta)\right|
  \ge H^{-o(1)}
  \quad\Longrightarrow\quad
\|b\theta\|\le L^{-1}H^{o(1)}
  \quad\text{for some }1\le b\le H^{o(1)}. \tag{1}
```

The $`o(1)`$ convention is sequential. In particular for a prescribed subpower lower level one can use a common subpower bound on the output over all angles and tests. Otherwise choose a violating angle and test along a subsequence. The omitted primes alone cost $`O(H^{-c})`$.

## 1. Two elementary sums

If $`(a,q)=1`$ and $`|\theta-a/q|\le q^{-2}`$, then

```math
\sum_{1\le n\le X} \min(Y,\|n\theta\|^{-1})
  \lesssim XY/q+X+q
  \qquad (X,Y\ge1). \tag{2}
```

Here all lengths and moduli are polynomially bounded in $`H`$. On blocks of length $`\lfloor q/2\rfloor`$ the fractional parts are separated by $`1/(2q)`$, so all but the nearest cost $`O(q\log(2q))`$ per block.
For $`X\le q/2`$ the nearest also has distance at least $`1/(2q)`$. Otherwise the nearest terms contribute $`O(XY/q)`$ altogether. The case $`q=1`$ is immediate.

For intervals at scales $`A,B\gg1`$, coefficients $`|u_n|,|v_m|\lesssim1`$, and any interval $`I`$, Cauchy gives

```math
\left|\frac1{AB}\sum_{nm\in I} u_n v_m\,\mathrm e(nm\theta)\right|^2
  \lesssim \frac1A+\frac1B+\frac1q+\frac q{AB}. \tag{3}
```

The two sums are restricted to the respective intervals. Indeed, remove $`u_n`$ by Cauchy and expand the square. For each $`m,m'`$ the remaining $`n`$ are in an interval, so a geometric sum costs $`\ll\min(A,\|(m-m')\theta\|^{-1})`$. Use (2) for the nondiagonal terms. Any additional smooth cutoff of bounded variation in the product is allowed by ordinary partial summation.

Given any small fixed $`\varepsilon>0`$, choose a reduced Dirichlet approximant

```math
q\le L H^{-\varepsilon},\qquad
\|q\theta\|\ll H^\varepsilon/L,
  \qquad |\theta-a/q|\le q^{-2}.
```

If $`\ell>\gamma`$, (3) with $`A=D`$, $`B=L/D`$ proves $`q<H^\varepsilon`$ eventually under the premise of (1). This proves (1) by decreasing $`\varepsilon`$ slowly.

## 2. When $`L/D`$ is subpower

There are subpower many values of $`m`$. Choose one giving at least $`D H^{-o(1)}`$ in a prime sum at phase $`\varphi=m\theta`$, removing the smooth weight by partial summation. It suffices to treat this prime sum, since $`m\le H^{o(1)}`$.
Another partial summation and removal of higher prime powers, at cost $`O(\sqrt D\log^2 D)`$, give some interval $`I\subset[D,2D]`$ with

```math
\left|\sum_{n\in I}\Lambda(n)\mathrm e(n\varphi)\right|
  \ge D H^{-o(1)}
```

where $`\Lambda`$ is the von Mangoldt function. Choose the preceding Dirichlet approximant with phase $`\varphi`$ and $`L`$ replaced by $`D`$. Suppose $`q\ge H^\varepsilon`$.

For the Möbius function $`\mu_{\mathrm{Mob}}`$ and the constant function $`\mathbf1`$, use subscripts $`s,b`$ for restriction to arguments at most and above $`D^{1/4}`$ respectively. The elementary convolution identity

```math
\Lambda=(\mu_{\mathrm{Mob}})_s*\log
  -(\mu_{\mathrm{Mob}})_s*{\mathbf{1}}*\Lambda_s
  +\Lambda_s
  +(\mu_{\mathrm{Mob}})_b*{\mathbf{1}}*\Lambda_b
```

follows from $`\log={\mathbf{1}}*\Lambda`$ and $`\mu_{\mathrm{Mob}}*{\mathbf{1}}={\mathbf{1}}_{n=1}`$. The third term vanishes on $`I`$. For the first two terms group the small factors, giving an outer variable of dyadic size $`X\ll D^{1/2}`$ with divisor bounded coefficients. The inner geometric sum over the remaining interval, possibly with a logarithm removed by partial summation, gives a bound $`\lesssim D/q+X+q`$ by (2). For the last term group $`\mathbf1*(\mu_{\mathrm{Mob}})_b`$ as one factor. Both factors exceed $`D^{1/4}`$ with divisor bounded coefficients, so (3) on dyadic intervals with $`AB\asymp D`$ gives a fixed power saving. This contradicts the lower bound. Thus $`q<H^\varepsilon`$ and $`b=mq`$ supplies (1) as $`\varepsilon`$ decreases.
