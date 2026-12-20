# Allowing imprimitive numerators at one place

[Main results and proof index](README.md)

## 1. Scales

We prove Theorem 1. Use $`0<\delta<\min(1/20,\epsilon/6)`$, put $`L=K^{1-\delta}`$ and recall [the variance estimate for rows](../projection-cuts/scales.md),

```math
\operatorname{Var} X\ll_\delta M(1+M)^\delta. \tag{8}
```

In particular if $`M\ge L/128`$, the left side of (1) is bounded by four times this variance since $`K\ge2M`$. This implies (1). For $`K`$ bounded in terms of $`\delta`$, use $`X^2\le 2X(X-1)`$ on the tail, then (2).

We can therefore work at large $`K`$ and

```math
P=L/(32 M)>4.
```

Fix a prime $`P\le p\le 2P`$. Group the original rows $`q`$ by $`j=\nu_p(q)`$. At class $`j`$ temporarily drop coprimality with $`p`$, counting all centers $`n/q`$ with $`(n,q/p^j)=1`$ that meet the radius test. Let $`Y_j`$ be this count. The centers are distinct within a class, since the part of the reduced denominator away from $`p`$ recovers $`q/p^j`$. Across classes take the union and call its size $`Y`$. Then $`Y\ge X`$. It is an ordinary reduced-row count as in Theorem 1, assigning to each reduced denominator the largest radius available upon reduction. In fact every reduced numerator is available on reducing from any row that offers this denominator.

By the mean of each $`Y_j`$,

```math
M\le\mathbb E Y\le\sum_j\mathbb E Y_j\le M/(1-1/p),
  \qquad
\mathbb E[Y(Y-1)]\ll M^2\log(2+B_M) \tag{9}
```

using (2) for this union. Assign each center to the largest available class at the current time. Let $`Z_j`$ be the number assigned to class $`j`$ capped at $`L`$, and put $`Z=\sum_j Z_j`$. We will bound the chance of $`Z\ge K/2`$ by projection. The rest of the event $`X\ge K`$ will be tested by [dilating the large classes](dilation.md).

## 2. The projected counts

Let $`\mathcal F_j=\sigma(p^j t\bmod1)`$. Reading in descending order of $`j`$, the counts $`Y_j,Z_j`$ are $`\mathcal F_j`$-measurable. A shift of time by $`1/p^j`$ translates all class-$`j`$ centers together with those of every higher class and preserves all tests, also when some centers have several integer translates in range. For $`Z_j`$ one can take the increment in union size when class $`j`$ is added and cap that increment.

Write $`C_j=\mathbb E[Y_j\mid \mathcal F_{j+1}]`$. This counts with weight $`1/p`$ the following rows before reduction,

```math
m/(p q),\quad \nu_p(q)=j,\quad (m,q/p^j)=1,
  \quad |pqt-m|\le p\psi(q).
```

Indeed when averaging over the shifts $`i/p^{j+1}`$ with $`0\le i<p`$, the numerators $`m=pn-i(q/p^j)`$ cover the integers once.

Put $`C_*=\sum_j C_j`$ and split this sum at

```math
d=\min(\nu_p(m),j+1)
```

using $`\nu_p(0)=+\infty`$. The reduced denominator $`p q/p^d`$ together with $`d`$ determines the row $`q`$. Thus each piece is $`1/p`$ times a reduced-row count. Its mean $`M_d`$ is at most $`2M p^{-d}`$ since imposing $`p^d\mid m`$ costs that fraction in the mean of the unreduced numerator list already coprime to $`q/p^j`$. By (8) the variance of this weighted piece is at most

```math
O_\delta\left(p^{-1}M_d(1+p M_d)^\delta\right)
  \ll_\delta M^2 L^{-1+\delta} p^{-d}.
```

Sum centered norms to obtain

```math
\mathbb E C_*\le 2M,\qquad
\operatorname{Var} C_*\ll_\delta M^2 L^{-1+\delta}. \tag{10}
```

## 3. The capped part

By convexity on $`[0,1]`$,

```math
\mathbb E[\exp(Z_j/L)\mid\mathcal F_{j+1}]
  \le \exp((e-1)C_j/L)
```

where $`e=\exp(1)`$. Stop the first time the sum of capped counts reaches $`L`$. The chance of stopping is at most $`O(M^2\log(2+B_M)/L^2)`$ by (9), and the sum so far is then at most $`2L`$. Conditional on the observations through this step, for the remaining sum of $`(Z_j-(e-1)C_j)/L`$ the exponential has expectation at most one, by successive conditioning and partitioning by the stopping index.

On $`Z\ge K/2,\ C_*\le K/8`$ the remaining sum is at least $`K/(8L)`$ for large $`K`$. By (10) and the conditional bound we have

```math
\begin{aligned}
  \Pr(Z\ge K/2)
  &\ll_\delta M^2 L^{-1+\delta} K^{-2}
    + M^2\log(2+B_M)L^{-2}\exp(-K/(8L))\\
  &\ll_\delta B_M M^2 K^{-3+2\delta}.
\end{aligned} \tag{11}
```

The stopping step retains the factor $`M^2`$ for arbitrarily small $`M`$.
