# An index obstruction

Fix a prime $`\ell`$. Use the set $`\mathcal P`$ of primes $`p`$ satisfying

```math
|p/\ell^i-1|>10^{-3}\qquad(i=0,1,2,\ldots).
```

Only this separation and divergence of $`\sum_{p\in\mathcal P}1/p`$ will be used.

## 1. Divergence

Here is an elementary verification. For a large power $`x=\ell^i`$ the omitted primes in its indicated interval divide

```math
\binom{\lceil1.001x\rceil}{\lceil.003x\rceil}.
```

Indeed they divide the numerator product and exceed every factor in the factorial in the denominator. The logarithm of this binomial coefficient is at most $`.03x`$ for large $`x`$, by $`\binom nk\le(en/k)^k`$. Each prime is at least $`.999x`$. Thus their reciprocal sum is at most $`.04/\log x`$ for large $`x`$. Summing over $`\ell^i\le 2P`$ costs at most $`.04(\log\log P)/\log\ell+O_\ell(1)`$. The full sum over primes up to $`P`$ is at least $`\log\log P-O(1)`$ by expanding the Euler product up to $`P`$, which includes the harmonic sum to $`P`$, and taking logarithms. This proves divergence.

## 2. A strict form of the elementary convolution estimate

Let $`W`$ be any finite vector space over $`\mathbb F_\ell`$, including dimension zero. Write $`\mathbb E`$ for uniform averaging and put

```math
t(u,v,w)=\mathbb E_{x,y\in W}u(x)v(y)w(x+y).
```

There exists an absolute $`\epsilon>0`$ such that for every $`p\in\mathcal P`$ and $`u,v,w:W\to[0,1]`$,

```math
\max(\mathbb E u,\mathbb E v,\mathbb E w)\le (1+\epsilon)/p
  \quad\Longrightarrow\quad t(u,v,w)\le(1-\epsilon)/p^2. \tag{1}
```

Suppose instead that one can take a sequence with $`\epsilon\to0`$ violating (1). Each of the three means then equals $`(1+o(1))/p`$, since any two give an upper bound by their product. Also

```math
t(u,v,w)\le (\mathbb E u)\|v\|_2\|w\|_2
```

by Cauchy–Schwarz at each $`x`$. Apply this with each possible singled-out variable, changing signs of arguments when necessary. As $`\|u\|_2^2\le\mathbb E u`$ and likewise for the others, all three squared norms equal $`(1+o(1))/p`$. Replacing each function by the indicator of its level set above $`1/2`$ costs $`o(1/p)`$ in $`L^1`$ by $`|u-1_{u>1/2}|\le 2u(1-u)`$. The change in $`t`$ is $`o(1/p^2)`$ by telescoping and using one other mean in each term.

Call the three sets $`A,B,C`$, and put $`s=|W|/p`$. Their sizes are $`(1+o(1))s`$. For all but $`o(s)`$ points $`x\in A`$ we have $`|(x+B)\mathbin\triangle C|=o(s)`$ uniformly, by the lower bound on $`t`$. Call the good set $`A'`$. Each $`h\in S=A'-A'`$ then satisfies $`|B\cap(B+h)|=(1+o(1))s`$. Summing this intersection over $`h`$ gives $`|B|^2`$, so $`|S|=(1+o(1))s`$.

In particular $`|S|<3|A'|/2`$. This implies that $`S`$ is a subgroup. For $`h=a-b`$ in $`S`$, the sets $`A'-a,A'-b`$ both lie in $`S`$, so $`|A'\cap(A'+h)|>|A'|/2`$. Two such intersections meet, proving $`h-h'\in S`$ for every $`h,h'\in S`$. The index $`|W|/|S|`$ is a power of $`\ell`$ and equals $`(1+o(1))p`$. This contradicts the choice of $`\mathcal P`$ and proves (1).
