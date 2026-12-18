# Counting by exponential tilting

[Main results and proof index](README.md)

## 1. The distribution

Use [the sample](sampling.md#2-a-sample-for-all-small-tolerances) from the preceding argument. Take an integer $`H`$ with

```math
X\sqrt{A\log N/r}\le H\le X.
```

We may enlarge $`A`$ as required, independently of $`r,H`$. Write $`H_S=H\sum_{v\in S}v`$. Take an integer $`n`$ divisible by $`d=\gcd S`$ and satisfying $`|n|\le(1-\alpha)H_S`$.

For real $`\tau`$ use independent variables $`a_v`$ with

```math
\Pr_\tau(a_v=a)=\frac{\exp(\tau a v)}
{\sum_{j=-H}^H\exp(\tau j v)},\qquad -H\le a\le H.
```

Write $`Y=\sum_{v\in S}a_v v`$. With $`F`$ as in [the statement](README.md#2-counting-the-representations), differentiation gives

```math
\mathbb E_\tau Y=F'(\tau),\qquad
\operatorname{Var}_\tau Y=F''(\tau)>0.
```

The mean increases continuously from $`-H_S`$ to $`H_S`$. Choose $`\tau`$ uniquely by $`F'(\tau)=n`$. For positive $`\tau`$, the variable $`H-a_v`$ has a geometric distribution truncated at $`2H`$, and

```math
\mathbb E_\tau v(H-a_v)\le v/(e^{\tau v}-1)\le1/\tau.
```

The deficit $`H_S-n`$ is at least $`\alpha H_S\gg_\alpha r H B`$ by [the size estimates (4)](sampling.md#2-a-sample-for-all-small-tolerances). By symmetry the same argument works for negative $`\tau`$. Thus

```math
|\tau|\ll_\alpha 1/(H B).
```

Since $`v\le DB`$, the probability of each value of $`a_v`$ is bounded above and below by fixed positive multiples of $`1/(2H+1)`$. Consequently $`\operatorname{Var}_\tau(a_v)\asymp H^2`$ by using two independent copies. The variance $`\sigma^2=F''(\tau)`$ satisfies

```math
\sigma^2\asymp r H^2 B^2.
```

All constants may depend on $`\epsilon,\alpha`$ and the setting. In particular they can be taken independent of the later choice of how large $`A`$ must be.

## 2. Controlling the characteristic function

Write $`e(t)=\exp(2\pi i t)`$ and

```math
\varphi_v(t)=\mathbb E_\tau e(a_v t),
  \qquad \Phi(\theta)=\mathbb E_\tau e((Y-n)\theta).
```

Uniformly in $`v,t`$, for some fixed $`c>0`$,

```math
|\varphi_v(t)|\le \exp\big(-c\min(1,H^2\|t\|^2)\big),
  \qquad |\varphi_v(t)|\ll\frac1{H\|t\|}
  \quad(t\notin\mathbb Z). \tag{1}
```

Indeed $`1-|\varphi_v|^2`$ is a weighted sum of $`1-\cos(2\pi(a-a')t)`$ with weights bounded below by a fixed multiple of $`(2H+1)^{-2}`$. When $`\|t\|\le1/H`$, take differences in $`[H/4,H/2]`$. They account for a positive fraction of pairs and the summand is $`\gg H^2\|t\|^2`$. When $`\|t\|\ge1/H`$, the uniform average of the characters over $`[-H,H]`$ has magnitude at most $`1/(2(2H+1)\|t\|)\le1/4`$ by the geometric sum. This gives a fixed positive lower bound on the weighted sum. These estimates prove the first inequality. The second follows by summation by parts, since the weights are monotone with maximum $`O(1/H)`$ and every partial character sum is $`O(1/\|t\|)`$.

Let $`z=B\operatorname{dist}(\theta,(KG)^{-1}\mathbb Z)`$. When $`z>0`$ use [the sample condition (3)](sampling.md#2-a-sample-for-all-small-tolerances) with $`\rho=\min(z/(2K),1/X)`$. At least $`\gamma r`$ factors have $`\|v\theta\|>\rho`$. Applying (1), using $`H\le X`$ and decreasing $`c`$ if necessary, gives

```math
|\Phi(\theta)|\le
\begin{cases}
  \exp(-c r H^2 z^2)&z\le 2K/X,\\
  \exp(-c r H^2/X^2)&z>2K/X.
\end{cases} \tag{2}
```

It also holds at zero. The same bound with another fixed $`c`$ holds after omitting any one factor, since $`r\to\infty`$.

## 3. Integrating the arcs

Fourier inversion gives $`\Pr_\tau(Y=n)=\int_{\mathbb T}\Phi(\theta)\,d\theta`$. The second part of (2) costs at most $`N^{-cA}`$ in absolute value. This is $`o(d/\sigma)`$ upon choosing $`A`$ large enough. Indeed $`d\ge q\ge G/D`$, $`B/G\le N^{C_0}`$, $`r\le N`$ and $`H\le N^2`$ eventually.

The arcs $`z\le 2K/X`$ around the $`KG`$ grid points modulo one are disjoint for large $`N`$ because $`B/G\gg N`$. Exactly $`d`$ of the points are common periods of $`S`$ since $`d\mid KG`$. If a grid point $`\theta_0`$ is not a common period, there is a $`v\in S`$ with $`\|v\theta_0\|\ge 1/(KD)`$ since $`q\mid v`$ and $`KG/q\le KD`$. On its entire arc $`\|v\theta\|\ge1/(2KD)`$ for large $`N`$ by $`v\le DB`$. Use the second bound of (1) for that factor and (2) for the rest. Integration of the Gaussian gives a cost $`O(1/(H\sigma))`$ per arc. As $`KG/d\le KD`$ and $`H\to\infty`$, this too costs $`o(d/\sigma)`$.

At each of the $`d`$ common periods the integral equals the one near zero since $`d\mid n`$. In this arc put $`u=\sigma\theta`$. Its half-length in $`u`$ is $`2K\sigma/(XB)\gg\sqrt{A\log N}`$, and (2) bounds the integrand by $`\exp(-c' u^2)`$ for some $`c'>0`$. For bounded $`u`$ we have

```math
\begin{aligned}
  \Phi(u/\sigma)
  &=\prod_{v\in S}
    \left(1-\frac{2\pi^2 u^2 v^2\operatorname{Var}_\tau(a_v)}{\sigma^2}
    +O_u\big((HB/\sigma)^3\big)\right)
    \longrightarrow e^{-2\pi^2 u^2}.
\end{aligned}
```

Here we center each summand at its own mean, which together sum to $`n`$. The quadratic terms are individually $`O_u(1/r)`$ and sum to $`-2\pi^2u^2`$. The absolute remainders sum to $`O_u(r^{-1/2})`$. This proves convergence uniformly on every bounded interval.

Integrating and using the Gaussian tail bound proves

```math
\Pr_\tau(Y=n)=(1+o(1))d/(\sqrt{2\pi}\,\sigma)
```

uniformly in the stated range. Each representation counted in this probability has the same probability $`\exp(\tau n-F(\tau))`$. This proves [the counting formula and interval theorem](README.md#2-counting-the-representations).
