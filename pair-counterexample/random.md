# Matching energies with Poissonian pair correlation

[Main results and proof index](README.md)

For either function $`\psi`$ in [(9)](sequence.md#1-block-parameters), put $`\delta(x)=\tfrac32\psi(x)`$ for large $`x`$. Include each positive integer $`n`$ independently with probability $`\delta(n)`$, with arbitrary probabilities for the finitely many initial exceptions. Almost surely the increasing sequence of selected integers is metric Poissonian and has energy

```math
E(W_N)\sim N^3\psi(N). \tag{12}
```

For the logarithmic power in (9) we allow every $`b>1`$. We give an elementary argument for this random assertion.

## 1. Uniform differences

Write $`A_X`$ for the set selected up to an integer $`X`$, $`N_X=|A_X|`$, and $`r_X(d)`$ for its number of pairs with positive difference $`d`$. Almost surely

```math
N_X\sim X\delta(X),\qquad
r_X(d)=\delta(X)^2(X-d)+o(X\delta(X)^2)
  \quad\text{uniformly in }1\le d<X. \tag{13}
```

Indeed the corresponding expectation estimates follow since $`\delta(y)\sim\delta(X)`$ uniformly on $`[X/(\log X)^4,X]`$, while the number of terms lost by discarding smaller first entries is $`o(X\delta(X)^2)`$ for both profiles. Changing one inclusion bit changes $`N_X`$ by at most one and each $`r_X(d)`$ by at most two. Thus deviations larger than $`X^{2/3}`$ from the mean have probability $`O(\exp(-c X^{1/3}))`$ each. To see this, reveal the $`X`$ independent bits in turn and take successive conditional expectations of the count. Each increment has conditional mean zero and absolute value at most two.
By convexity its conditional exponential moment at $`\lambda\in\mathbb R`$ is at most $`\cosh(2\lambda)\le e^{2\lambda^2}`$. Iterate and use Markov at $`\lambda=\pm X^{-1/3}/4`$. A union bound followed by Borel–Cantelli proves (13).

It follows that

```math
E(A_X)=N_X^2+2\sum_{d=1}^{X-1}r_X(d)^2
  \sim \tfrac23 X^3\delta(X)^4
  \sim N_X^3\psi(N_X).
```

Here $`\psi(N_X)\sim\psi(X)`$ by the formulas in (9) and $`\log N_X=\log X+O(\log\log X)`$. Every prefix is obtained by such a cutoff. Also $`a_N=N^{1+o(1)}`$ for the $`N`$-th selected integer.

## 2. Rotation counts in short intervals

For this step only, let $`\delta`$ be any positive eventually nonincreasing function with $`\sum_{q\ge1}\delta(q)/q<\infty`$. For almost every $`t`$ on the circle we have

```math
q\|qt\|/\delta(q)\longrightarrow\infty.
```

This follows from Borel–Cantelli for each fixed positive integer threshold. Fix any such irrational $`t`$. For each fixed $`C>0`$ we claim that for all intervals $`I`$ of length at most $`C/(X\delta(X))`$ modulo one,

```math
\sup_{0\le Y\le X,\ Y\ {\mathrm{integer}}}
  \left|\#\{1\le d\le Y:dt\in I\}-Y|I|\right|
  =o(1/\delta(X)), \tag{14}
```

uniformly over $`I`$.

Fix $`0<\epsilon<1`$ and let $`M=\lfloor\epsilon X\rfloor`$. By the pigeonhole principle there are coprime $`a,q`$ with $`1\le q\le M`$ and $`|qt-a|\le 1/M`$. One can reduce an initial fraction without increasing the error. Then $`q\to\infty`$ and

```math
\frac{X\delta(X)}q\le
  \frac{X}{M}\frac{\delta(q)}{q\|qt\|}\longrightarrow0.
```

In any $`q`$ consecutive terms, the points are within $`1/M\le1/q`$ of a translate of the $`q`$-grid in some order, by comparing each successive increment with $`a/q`$. Hence that block has $`q|I|+O(1)`$ hits. Split the first $`Y`$ terms into complete blocks and at most one remainder. Using a full block to bound the remainder gives an error

```math
O(X/q+1+q|I|)
  =o(1/\delta(X))+O(C\epsilon/\delta(X)).
```

Take the upper limit after multiplying by $`\delta(X)`$, then let $`\epsilon\downarrow0`$. This gives (14).

## 3. The pair count

The functions $`\delta`$ in §1 meet the summability hypothesis. For the first profile, substituting $`u=\log\log x`$ in the integral test gives a tail bounded by the integral of $`\exp(-u^{1/3})`$ for sufficiently large $`u`$. For the second the resulting integrand is $`u^{-b}`$.

Take a realization satisfying (13) and any $`t`$ as in §2. For each fixed $`s>0`$ let $`I`$ be the centered interval of length $`2s/N_X`$ for large $`X`$. It satisfies the hypothesis of (14) with $`C=4s`$. There are $`O_s(1/\delta(X))`$ hits among the first $`X`$ multiples, so the uniform error of (13) summed over those hits is $`o(X\delta(X))`$. Summing (14) over $`Y=1,\ldots,X-1`$ also gives

```math
\sum_{d=1}^{X-1}(X-d)\mathbf1_I(dt)
  =\tfrac12 X(X-1)|I|+o(X/\delta(X)).
```

Thus

```math
F_{A_X}(t,s)
  =\frac{2}{N_X}\sum_{d=1}^{X-1}r_X(d)\mathbf1_I(dt)
  \longrightarrow 2s.
```

The exceptional set of $`t`$ is independent of $`s`$. This proof applies to every deterministic sequence satisfying (13) for either profile.
