# A sharp bound for reciprocal additive orders

[Main results and proof index](README.md)

Let $`f`$ be nonnegative, finitely supported and nonzero on $`\mathbb Q/\mathbb Z`$. Write $`d(x)`$ for the least positive integer with $`d(x)x=0`$, so $`d(0)=1`$. Put

```math
B=\sum_x f(x)^2,\qquad
R=\frac{(\sum_x f(x))^2}{B},\qquad
\mathcal Q(f)=\sum_{x,y}\frac{f(x)f(y)}{d(x-y)}.
```

We prove

```math
\boxed{\displaystyle
  \frac{\mathcal Q(f)}{B}
  \le\exp\left((\log 2+o(1))\frac{\log R}{\log\log R}\right)}
  \qquad(R\to\infty). \tag{1}
```

All logarithms here are natural. The leading constant is best possible.

## 1. Reduction to one prime power

Use counting measure in every norm. For $`0<\eta\le1/3`$ set

```math
q=\frac2{1+\eta},\qquad q'=\frac2{1-\eta}.
```

These are conjugate exponents. By Hölder,

```math
\|f\|_q^2\le\|f\|_1^{2\eta}\|f\|_2^{2(1-\eta)}=B R^\eta. \tag{2}
```

The support lies in a finite cyclic subgroup, whose order can be arbitrarily large. Split it into cyclic groups of prime power order by the Chinese remainder theorem. The order of a group element is the product of its orders in these components, so the kernel $`1/d(x-y)`$ factors over them.

On $`G=\mathbb Z/p^s\mathbb Z`$, let $`C_{p,s}`$ be the maximum of $`\mathcal Q(a)`$ on nonnegative $`a`$ of $`q`$-norm one, using the additive order in $`G`$. For nonnegative $`a,b`$ we have

```math
\sum_{x,y\in G}\frac{a(x)b(y)}{d(x-y)}
  \le C_{p,s}\|a\|_q\|b\|_q. \tag{3}
```

Indeed the kernel is positive semidefinite. It is a positive combination of the kernels $`\mathbf1_{p^j(x-y)=0}`$ for $`0\le j\le s`$, with coefficients $`p^{-j}-p^{-j-1}`$ for $`j<s`$ and $`p^{-s}`$ for $`j=s`$. Each gives a sum of squares of sums over cosets. Thus the bilinear bound follows by Cauchy.

Apply (3) successively, at each step fixing the other coordinates and replacing the functions by their $`q`$-norms in the current coordinate. Iterating these norms gives exactly the original $`q`$-norm. Therefore

```math
\mathcal Q(f)\le\|f\|_q^2\prod_{p^s\parallel |G_*|} C_{p,s}, \tag{4}
```

where $`G_*`$ is the finite cyclic subgroup chosen above.

## 2. A bound according to the sizes of the entries

Fix $`0<\delta<1`$ and a nonnegative $`a`$ on $`G=\mathbb Z/p^s\mathbb Z`$ with $`\sum a(x)^q=1`$. Define $`\ell_x=-\log_p(a(x)^q)`$ at its positive entries.

For each $`1\le j\le s`$, the ordered pairs with $`d(x-y)=p^j`$ have weight $`p^{-j}`$ in the kernel. Each $`x`$ has at most $`p^j`$ such partners. Call a positive entry large at this level if $`\ell_x<(1-\delta)j`$. There are at most $`p^{(1-\delta)j}`$ large entries. Since $`\|a\|_2\le1`$, the contribution from pairs with at least one large endpoint is at most

```math
2 p^{-j} p^{(1-\delta)j/2} p^{j/2}=2p^{-\delta j/2}.
```

Here the middle factors bound the sum at the large endpoints and the sum over the partners of any one endpoint, by Cauchy.

On the remaining pairs apply $`2a(x)a(y)\le a(x)^2+a(y)^2`$. The contribution is at most the sum of $`a(x)^2`$ over the positive entries with $`\ell_x\ge(1-\delta)j`$. Including the diagonal and summing the levels gives

```math
\mathcal Q(a)\le
  \sum_{x:a(x)>0} a(x)^q p^{-\eta\ell_x}
  \left(1+\left\lfloor\frac{\ell_x}{1-\delta}\right\rfloor\right)
  +\frac{2}{p^{\delta/2}-1}. \tag{5}
```

In particular $`C_{p,s}\ll_\delta1/\eta`$ uniformly in $`p,s`$. Indeed for $`j=\lfloor\ell_x/(1-\delta)\rfloor`$ the factor after $`a(x)^q`$ is bounded by

```math
(1+j)p^{-\eta(1-\delta)j}
  \le\sum_{k\ge0}p^{-\eta(1-\delta)k}\ll_\delta1/\eta.
```

## 3. Large primes

Fix $`\tau>0`$. Choose $`\delta>0`$ so that

```math
(1-\delta)(\log 2+\tau)\ge\log 2+\tau/2.
```

Take $`\eta>0`$ sufficiently small depending on $`\tau`$ and consider

```math
p>Y=\exp((\log 2+\tau)/\eta).
```

For each entry with $`j=\lfloor\ell_x/(1-\delta)\rfloor\ge1`$, the factor after $`a(x)^q`$ in (5) is at most $`e^{-\tau j/2}`$ by $`1+j\le2^j`$. For $`j=0`$ it is $`a(x)^{q\eta}\le1`$. Thus (5) gives $`C_{p,s}\le1+o_\tau(\eta)`$ uniformly over these primes and all $`s`$, since $`2/(Y^{\delta/2}-1)=o_\tau(\eta)`$. If $`\max_x a(x)^q\le3/4`$, the factor at $`j=0`$ is at most $`(3/4)^\eta`$, so the sum is at most $`1-c_\tau\eta`$ for some $`c_\tau>0`$. The error can then be absorbed, giving $`\mathcal Q(a)\le1`$.

It remains to consider a large atom $`a(x_0)^q>3/4`$. Write $`t=1-a(x_0)^q<1/4`$. The diagonal term at $`x_0`$ and all terms avoiding $`x_0`$ have total at most

```math
(1-t)^{1+\eta}+(1+o_\tau(\eta))t^{1+\eta}
  \le 1-c\eta t
```

for an absolute $`c>0`$ and sufficiently small $`\eta`$. This uses $`t^\eta\le4^{-\eta}`$ and the preceding crude estimate for $`C_{p,s}`$ applied after removing $`x_0`$.

The remaining terms are bounded by

```math
2t^{1/q}
  \left(\sum_{j\ge1}p^{j(1-q')}\right)^{1/q'}
  \le 4t^{1/q}p^{-1/q}
```

by Hölder. Maximizing $`4p^{-1/q}z-c\eta z^q`$ over $`z\ge0`$ at $`z=(4p^{-1/q}/(cq\eta))^{1/(q-1)}`$ proves

```math
C_{p,s}\le1+O_\tau\left(\eta^{-2}p^{-1/(q-1)}\right). \tag{6}
```

Here $`1/(q-1)=(1+\eta)/(1-\eta)`$ lies between $`1+2\eta`$ and $`2`$.

## 4. The product and sharpness

Set $`\eta=(\log2+2\tau)/\log\log R`$ for sufficiently large $`R`$. The contribution to the logarithm of the product in (4) from $`p\le Y`$ is

```math
O_\tau\!\left(Y\log(1/\eta)\right)
  =o_\tau\!\left(\frac{\log R}{\log\log R}\right),
```

since $`Y=(\log R)^{(\log2+\tau)/(\log2+2\tau)}`$. For the remaining primes, (6) gives a contribution of at most

```math
O_\tau\!\left(\eta^{-2}\sum_{n\ge2}n^{-1-2\eta}\right)
  =O_\tau(\eta^{-3}).
```

Combine (2) and (4) and let $`\tau`$ decrease to zero to prove (1). In particular for every $`\epsilon>0`$ the bound $`\mathcal Q(f)\ll_\epsilon B R^\epsilon`$ holds uniformly, using $`\mathcal Q(f)\le B R`$ for bounded $`R`$.

For a matching example take all the elements of a cyclic subgroup of order $`P_k`$, the product of the first $`k`$ primes, with unit weights. The order of a difference in a prime component is one or that prime. Summing at each fixed first endpoint gives

```math
\frac{\mathcal Q(f)}{B}
  =\prod_{p\mid P_k}(2-1/p)
  =\exp((\log2+o(1))k).
```

Also $`\log P_k\sim k\log k`$. Indeed the $`i`$th prime is at least $`i+1`$ and at most $`O(i\log(i+1))`$. The latter bound follows by comparing $`\binom{2n}{n}\ge4^n/(2n+1)`$ with $`(2n)^{\pi(2n)}`$, where $`\pi`$ counts primes. Each prime contributes at most $`2n`$ to the binomial coefficient since each prime power at most $`2n`$ contributes at most one to its valuation. This gives $`\pi(2n)\gg n/\log n`$.

Thus $`k\sim\log P_k/\log\log P_k`$ and the example proves sharpness. For any prescribed integer list size $`R`$ one can take the largest $`P_k\le R/\log R`$, use disjoint translates of this subgroup to fill all but fewer than $`P_k`$ positions and add arbitrary distinct further points. Then $`k\sim\log R/\log\log R`$ and within-translate contributions alone give the same lower bound.
