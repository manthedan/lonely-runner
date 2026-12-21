# A conditional probability of divisibility

[Main results and proof index](README.md)

For a finite set $`\mathcal H\subset[T,2T)`$ of distinct positive integers and a positive integer $`L`$, take a uniform profinite integer $`Z`$ and set $`X=Z\bmod L`$. Define

```math
f(X)=\Pr\left(\{\exists h\in\mathcal H:\ h\mid Z\}\,\middle|\, X\right),\qquad
W=\sum_{h\in\mathcal H}1/h
```

where the inner event in $`f`$ means that some $`h`$ divides $`Z`$. Only finitely many independent residues are needed.

There exist dyadic $`T`$, sets $`\mathcal H`$ and moduli $`L`$ with $`\min_{h\in\mathcal H}h/(h,L)\to\infty`$ but

```math
\mathbb E f(X)^2\gg W>0.\tag{1}
```

In fact, for any fixed $`m\ge1`$ the quotients $`h/(h,L)`$ can all be products of exactly $`m`$ distinct primes larger than every prime dividing $`L`$. Constants in the estimates may depend on $`m`$. The case $`m=1`$ already gives (1). The freedom to use $`m>1`$ will give the full range of the [speed example](obstruction.md).

## 1. Prime pools and dyadic shells

Take $`P=2^n\to\infty`$. Use all primes in the two disjoint pools

```math
\mathcal P=[P,P^2),\qquad \mathcal P_1=[P^3,P^4),
```

writing these symbols for the prime sets. Take $`\mathcal D`$ to consist of all products of $`m`$ distinct primes from $`\mathcal P_1`$. Put $`\lambda=\sum_{p\in\mathcal P}1/p`$, $`\lambda_1=\sum_{p\in\mathcal P_1}1/p`$ and $`\mu=\sum_{d\in\mathcal D}1/d`$. Then

```math
\lambda,\lambda_1,\mu\asymp1,\qquad
\max_{n\le j<2n}\sum_{p\in\mathcal P\cap[2^j,2^{j+1})}1/p\ll1/n .\tag{2}
```

For completeness, the primes between $`k`$ and $`2k`$ divide $`\binom{2k}{k}`$, so $`\sum_{p\le x}\log p=O(x)`$ by dyadic summation. This proves the dyadic bound and gives $`\sum_{p^a\le x}\log p=O(x)`$ by summing over $`a\ge1`$. Expanding $`\log(u!)`$ as $`\sum_{p^a\le u}\lfloor u/p^a\rfloor\log p`$ and replacing floors by real arguments gives
$`\sum_{p\le u}(\log p)/p=\log u+O(1)`$, since the contributions of $`a\ge2`$ after division by $`u`$ are bounded. Subtract at the pool endpoints and bound $`\log p`$ between fixed multiples of $`\log P`$ to get the prime estimates in (2). The product estimate follows since $`m!\mu/\lambda_1^m`$ is the probability of no repetition when sampling $`m`$ independent primes from $`\mathcal P_1`$ with probabilities $`1/(p\lambda_1)`$. The probability of a repetition is $`O_m(P^{-3})`$.

Take $`L=\prod_{p\in\mathcal P}p`$, $`r=\lfloor c n\rfloor`$ with a sufficiently small fixed $`c>0`$. Write $`g_R=\prod_{p\in R}p`$ for a subset $`R\subseteq\mathcal P`$ and $`E_j=\sum_{|R|=j}1/g_R`$. Form every integer

```math
h=g_R d,\qquad |R|=r,\quad d\in\mathcal D.
```

They are distinct and have $`h/(h,L)=d`$. Partition these integers into dyadic shells $`\mathcal H_i`$ with $`T_i=2^i`$, and let $`f_i,W_i`$ denote the corresponding quantities. Then

```math
\sum_i W_i=\mu E_r.\tag{3}
```

## 2. An extra prime creates many opportunities

The random subset $`S=\{p\in\mathcal P:p\mid X\}`$ has independent inclusion probabilities $`1/p`$. For each specified $`S`$,

```math
\Pr(\{p\in\mathcal P:p\mid X\}=S)=\frac1{g_S}\prod_{p\in\mathcal P\setminus S}(1-1/p)\gg 1/g_S.
```

We use just the $`S`$ with $`|S|=r+1`$ having at least $`(r+1)/2`$ occupied dyadic intervals. Their total probability is

```math
\gg E_{r+1}\gg E_r/n.\tag{4}
```

Indeed sample $`r+1`$ primes independently with probabilities $`1/(p\lambda)`$. Repeated primes occur with probability $`O(n^2/P)=o(1)`$. By (2) the expected number of unordered pairs in a common dyadic interval is $`O((r+1)^2/n)`$, so for $`c`$ small, with probability at least $`3/4`$ it is at most $`(r+1)/2`$. Conditional on distinct primes the unordered subset has law proportional to $`1/g_S`$. This proves the first bound. For the second use

```math
(r+1)E_{r+1}=\sum_{|R|=r}\frac1{g_R}
\sum_{p\in\mathcal P\setminus R}\frac1p
  \ge (\lambda-r/P)E_r.
```

Fix such an $`S`$. Choose a set $`Q\subset S`$ of size $`\gg n`$ with pairwise prime ratios outside $`[1/2,2]`$, by taking one prime in each occupied interval of the more numerous parity of interval indices. For each $`q\in Q`$, the product $`g_S/q`$ is a permitted $`g_R`$ dividing $`X`$. Let

```math
\mathcal D_{i,q}=\{d\in\mathcal D:2^i\le (g_S/q)d<2^{i+1}\}.
```

For fixed $`i`$ these sets are disjoint as $`q`$ varies in $`Q`$. Conditional on $`X`$, the primes of $`\mathcal P_1`$ divide $`Z`$ independently with their original probabilities. For each $`d\in\mathcal D_{i,q}`$ consider the event that the primes in $`\mathcal P_1`$ dividing $`Z`$ are exactly those dividing $`d`$. This supplies a divisor $`(g_S/q)d`$ from $`\mathcal H_i`$. Its probability is at least $`d^{-1}\prod_{p\in\mathcal P_1}(1-1/p)\gg1/d`$. The events are disjoint for different $`d`$. Consequently

```math
f_i(X)\gg \sum_{q\in Q}\sum_{d\in\mathcal D_{i,q}}1/d.
```

Summing gives $`\sum_i f_i(X)\gg |Q|\mu\gg n`$. There are only $`O(n)`$ relevant indices since all possible divisors here lie between $`g_S P^{3m-2}`$ and $`g_S P^{4m-1}`$. Thus $`\sum_i f_i(X)^2\gg n`$ by Cauchy–Schwarz.

By (4), $`\sum_i\mathbb E f_i(X)^2\gg E_r`$. Comparison with (3) gives a nonempty shell satisfying (1). Moreover we can insist that $`W\gg E_r/n^2`$ in that shell. Indeed there are $`O_m(n^2)`$ shells since $`h\le P^{2r+4m}`$. As $`\mathbb E f_i(X)^2\le W_i`$, discarding all shells with $`W_i<c_m E_r/n^2`$ loses at most half the lower bound if $`c_m>0`$ is sufficiently small.

A useful consequence is a set of residues of positive relative mass. Choose a constant $`\gamma>0`$ small enough that $`\mathbb E f^2\ge2\gamma W`$ on the chosen shells. Since $`\mathbb E f\le W`$, the part with $`f<\gamma`$ contributes at most $`\gamma W`$. Thus

```math
\Pr(f(X)\ge\gamma)\ge\gamma W.\tag{5}
```
