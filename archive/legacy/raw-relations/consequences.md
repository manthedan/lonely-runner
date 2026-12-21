# Examples and harmonic sums

[Main results and proof index](README.md)

## 1. The scale of the count

For every fixed $`\mu>2`$, [the raw bound (3)](README.md#1-statements) is sharp up to subpowers at each $`L=N^\sigma`$ with $`0<\sigma\le1`$. Take an interval of $`N`$ consecutive integers inside $`[N^\mu,3N^\mu]`$ containing at least a constant times $`N/\log N`$ primes. Such an interval exists by the prime number theorem and averaging. Take $`V`$ to consist of the primes in the interval.

Put $`K=\lceil(\log N)^2\rceil`$. Use progressions of length $`K`$ and positive integer step $`d\le N/K`$ meeting the interval, allowing the progressions to extend beyond it. At a fixed step there are at most $`2N`$ such progressions, and each selected prime belongs to $`K`$ of them. Their mean occupancy is at least a constant times $`K/\log N`$. Hence the total number of ordered triples of distinct selected primes in the progressions, with the progression recorded, is at least

```math
\gg (N/K)\, N(K/\log N)^3.
```

Indeed use convexity of the third power after subtracting two from each occupancy and taking the positive part, and the fact that at least $`N`$ progressions meet the interval at each step.

A fixed triple determines the step up to subpowers by taking divisors of a nonzero difference, and it leaves at most $`K`$ starts at each step. So at least $`N^{2-o(1)}`$ distinct triples occur. Each such triple has a relation of height at most $`K`$, using the three cyclic differences of its indices in a progression. Take positive multiples up to $`L/K`$ to prove the sharpness assertion.

## 2. A cubic Fourier sum

Use (1) and let

```math
F_j(t)=\sum_{v\in V}\ \sum_{0<|k|\le L}
u_{j,v,k}\exp(2\pi i k v t),\qquad
|u_{j,v,k}|\le1/L
```

for $`j=1,2,3`$ and $`1\le L\le N^{1+o(1)}`$. Write $`F_{j,v}`$ for a single label's sum. Then

```math
\left|\int_0^1\left(F_1 F_2 F_3-
  \sum_{v\in V} F_{1,v}F_{2,v}F_{3,v}\right)dt\right|
  \le N^{2+o(1)}L^{-2}. \tag{17}
```

Under the hypotheses of [Theorem 2](README.md#1-statements), restrict the first sum $`F_1`$ to $`P^+(k)\le N^{A-\epsilon}`$. The right side in (17) becomes $`N^{2-\delta}L^{-2}`$ for some $`\delta>0`$. When $`\mu>3`$ the power saving holds with no restriction on the sums, still assuming the energy bound.

Indeed a surviving triple with exactly two distinct labels is impossible by their reduced height, since opposite frequencies on the repeated label would leave a single nonzero frequency. All other terms remaining on the left are bounded in absolute sum by (3) or (4) times $`L^{-3}`$.

## 3. Against one untruncated count

Hereafter assume the hypotheses of Theorem 2, and $`|V|/N\to\lambda`$. Fix $`\varpi\in(1/2,\min(A,1))`$ and put $`s=1+\log\varpi`$. Let $`I(t)`$ be the periodic indicator of $`\|t\|\le 1/N`$, with the norm denoting distance to the integers. For any $`B=B_N\to\infty`$ of subpower size use

```math
X=\sum_{v\in V}I(vt),\qquad
Y=\sum_{v\in V}\sum_{\substack{0<|k|\le BN\\P^+(k)\le N^\varpi}}
\widehat I(k)\exp(2\pi i k v t).
```

Expectations are for uniform $`t\in[0,1]`$. Then

```math
\mathbb E[Y^2]=\mathbb E[XY]\longrightarrow 2\lambda s,\qquad
\mathbb E[(X-\mathbb E X)Y^2]\longrightarrow 2\lambda s^2. \tag{18}
```

The exact equality is for all sufficiently large $`N`$.

To see this put $`f(r)=\sin(2\pi r)/(\pi r)`$, with $`f(0)=2`$. Then $`\widehat I(k)=f(k/N)/N`$. On any bounded interval in $`r`$ the measures

```math
\frac1N\sum_{k\ne0,\ P^+(k)\le N^\varpi}\delta_{k/N}
```

converge weakly to $`s\,dr`$. Indeed every positive integer up to $`C N`$ has at most one prime divisor above $`N^\varpi`$ for fixed $`C`$. Counting multiples and using the prime number theorem and Mertens' theorem for primes gives the claimed limit. The floor errors sum to $`O_C(N/\log N)`$ before division by $`N`$.

A harmonic in $`Y`$ can only match a harmonic of the same speed in $`X`$ by (1). Thus the first equality follows by orthogonality. The limit follows from the measures above, square integrability with tail $`O(1/C)`$ outside $`[-C,C]`$ for the sums of $`|f|^2`$, and $`\int_{\mathbb R}|f|^2=2`$.

Discard empty lists, for which (18) is immediate with $`\lambda=0`$ along that subsequence. In the cubic expression replace $`X-\mathbb E X`$ by its Fourier series restricted on each speed to nonzero harmonics at most

```math
L=2 B N\max(V)/\min(V)
```

in absolute value. This is exact in the integral. By (1), $`L=N^{1+o(1)}`$. All coefficients are $`O(1/N)`$, so (17) gives $`o(1)`$ outside the single-label terms, since rescaling the three sums costs just $`N^{o(1)}`$. The subtracted mean of each label costs $`o(1)`$ in total by the first assertion of (18).

It remains to integrate each squared sum for one label against the hit on that same label. In the variable $`v t\bmod1=u/N`$ for $`-1\le u\le1`$, the corresponding sum converges in $`L^2(du)`$ to the constant $`s`$. Indeed cut first to $`|k|\le C N`$. On this interval of $`u`$ the convergence to

```math
s\int_{-C}^C f(r)\exp(2\pi i u r)\,dr
```

holds by the measure limit and dominated convergence. The squared $`L^2(du)`$ error in cutting is at most $`O(1/C)`$ by orthogonality on a full period of length $`N`$. Now use Fourier inversion in $`L^2`$, since the transform of the indicator of $`[-1,1]`$ is $`f`$. Multiplying the limiting integral $`2s^2`$ by $`|V|/N`$ proves (18).
