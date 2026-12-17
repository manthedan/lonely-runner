# The normal covering number of the alternating group in odd degree

[Main results and proof index](README.md)

A normal cover of a finite group consists of proper subgroups whose conjugates together cover the group. The normal covering number $`\gamma`$ counts the minimum number of subgroups in such a family. The proof combines the [new stability theorem](README.md#1-the-maximum) with the group-theoretic reductions and local bounds from earlier papers.

## 1. Formula

**Theorem D.** For all sufficiently large odd $`n`$, the following table gives $`\gamma(A_n)`$. In the two rows $`n=3m`$ assume $`\gcd(m,15)=1`$ and let $`q`$ be the least prime factor of $`m`$. In the rows prime to six let $`\ell`$ be the least prime divisor of $`n`$ congruent to two modulo three, if present.

| Degree | $`\gamma(A_n)`$ |
| --- | --- |
| $`15\mid n`$ | $`4n/15+2`$ |
| $`9\mid n`$, $`5\nmid n`$ | $`(5n+9)/18`$ |
| $`n=3m`$, $`m`$ composite | $`m-m/q+2`$ |
| $`n=3q`$, $`q`$ prime | $`q-1`$ |
| $`\gcd(n,6)=1`$, $`\ell`$ present | $`(2\ell-1)n/(6\ell)+1/2`$ |
| Every prime divisor one modulo three | $`(n-1)/3`$ |

The threshold is absolute and ineffective. As an immediate consequence, the liminf of $`\gamma(A_n)/n`$ over odd degrees is $`4/15`$, attained in the limit along odd multiples of fifteen. The limsup is $`1/3`$. These match the upper endpoint for the odd alternating liminf and the established limsup in [Eberhard and Mellon, Theorem 1.1](https://arxiv.org/pdf/2410.06999#page=2).

The first four rows are [the theorem at multiples of three](../primitive-differences/alternating.md#1-result). For the last two, the case $`7\nmid n`$ is the [result at degrees prime to 42](../coprime-degrees/#1-statements). We show how the new input removes all remaining restrictions, including the earlier bound on the number of small prime factors.

## 2. Reduction of a smaller cover

We can assume $`7\mid n`$ and $`\gcd(n,6)=1`$. Put

```math
B=\begin{cases}(1+1/\ell)n/3&\ell\text{ present},\\
  (n-1)/3&\ell\text{ absent},\end{cases}
\qquad \iota=1_{\{\ell\text{ absent}\}}.
```

The proposed value is $`(n+1-B-2\iota)/2`$. It is an upper bound for composite $`n`$ here by [the two constructions](../coprime-degrees/#2-upper-bounds). Those constructions use only the least-prime bound of seven in the second case. The only prime degree in this branch is $`n=7`$, outside the required range.

Suppose a sequence with $`n\to\infty`$ has smaller covers. Enlarge each member to a maximal proper subgroup and discard redundant members. Write $`b\ge1`$ for the number of transitive members. There is at least one because the full cycles are even. Write $`X=-X`$ for the omitted nonzero subset sizes, so the number of members is $`(n-1-|X|)/2+b`$. Strict improvement gives

```math
|X|\ge B+2b+2\iota. \tag{1}
```

In particular $`\mu X\ge T`$ for the threshold of Theorem B.

We recall the [sparse triple reduction](../coprime-eleven/alternating.md#2-from-a-cover-to-a-sparse-set). A primitive additive triple in $`X`$ gives, up to common sign, a partition of $`n`$ into three positive sizes in $`X`$ with gcd one. The cycle type is even and no proper subcollection of cycles has a selected total size. It must occur in a transitive member. By [Eberhard and Mellon, Lemmas 3.1 and 3.2](https://arxiv.org/pdf/2410.06999#page=7), for $`n>36`$ the following bounds suffice.

* For an imprimitive member, some part $`t`$ has $`(n-t)/\gcd(t,n)`$ dividing both other parts. There are at most $`\gcd(t,n)`$ choices of another part for each $`t`$, giving $`O(n\tau(n))`$ possibilities in all, where $`\tau`$ counts divisors.
* The list from all primitive members has $`O(\log^2 n)`$ possibilities. Besides isolated forms, it suffices to count $`n=1+Q+\cdots+Q^{a-1}`$ and splits of $`a`$. There are $`O(\log n)`$ choices for $`a`$, each fixing $`Q`$ and allowing fewer than $`a`$ splits.

Thus $`X`$ has $`o(n^2)`$ primitive triples and Theorem B applies. Pass to a subsequence with $`\ell`$ fixed, $`\ell\to\infty`$ or $`\ell`$ absent. In the latter two cases it gives

```math
|X\triangle\psi^{-1}(I_m)|=o(n),\qquad
\psi:\mathbf Z/n\twoheadrightarrow\mathbf Z/m,\quad m\to\infty.
```

This is impossible by [the local form of the seven-degree theorem, Theorem 2](../seven-degrees/#1-results). That theorem has no restriction on the number of small primes.

## 3. Fixed comparison prime

In this case Theorem B gives $`S=\psi^{-1}(I_\ell)`$ with $`\psi`$ onto and $`|X\triangle S|=o(n)`$. We give the last argument explicitly, following [the cost of an exception](../coprime-eleven/alternating.md#3-the-cost-of-an-exception) and using a second moment. This uses stability for symmetric sets alone.

Let $`d=|X\setminus S|/n`$ and $`h=|S\setminus X|/n`$. By (1) we have $`h<d=o(1)`$. For a fixed $`x\in X\setminus S`$, take its positive representative and put

```math
g=\gcd(x,n),\qquad m=n/g,\qquad r=x/g,\qquad
W(x)=\prod_{\substack{p\mid g\\p\ne\ell}}(1-1/p)
```

with prime indices. The sum of the interval $`I_\ell`$ with itself is its complement, by adding its endpoints with $`\ell=3k+2`$. Hence there are two nonzero pattern classes $`a,b`$ modulo $`\ell`$ summing to $`-x\bmod\ell`$.

Take $`y`$ in class $`a`$ with $`\gcd(y,g)=1`$ and $`z=-x-y\bmod n`$ in class $`b`$, in positive representatives. For $`y<n-x`$, exclude $`(m-r)\mid y`$. For $`y>n-x`$, negate the partition and exclude $`r\mid(n-y)`$. Equality at the split is impossible. Before exclusion there are $`nW(x)/\ell+O(\tau(n))`$ choices by inclusion-exclusion. In either interval, if the excluded divisor shares a prime with $`\ell g`$, there is no exclusion. Otherwise divide the interval length by the divisor and apply the same inclusion-exclusion, at a cost of at most $`gW(x)/\ell+O(\tau(n))`$ excluded choices in each interval.

These exclusions remove any imprimitive explanation singling out the part $`x`$ or $`n-x`$. Singling out a different part, say $`y`$ in the first interval, requires $`n-y`$ to be a product of a divisor of $`n`$ and a divisor of $`x`$. Together with $`z`$ and the second interval these possibilities cost $`O(\tau(n)(\tau(x)+\tau(n-x)))=n^{o(1)}`$. Primitive members cost another $`O(\log^2 n)`$ choices. In every remaining pair at least one of $`y,z`$ lies in $`S\setminus X`$. Each missing size costs at most two choices, so

```math
2h\ge \frac{1-2/m}{\ell}W(x)-n^{-1+o(1)}. \tag{2}
```

For uniform $`x\bmod n`$, independence of the prime coordinates gives

```math
\mathbb E W(x)^{-2}
  =\prod_{\substack{p\mid n\\p\ne\ell}}
  \left(1+\frac{(1-1/p)^{-2}-1}{p}\right)\le C
```

with $`C`$ absolute by convergence of the product over all primes. Some $`x\in X\setminus S`$ has $`W(x)\ge\sqrt{d/C}`$. Since $`m\ge3`$ and $`d\ge1/n`$, (2) forces $`h\gg_\ell\sqrt d`$, contradicting $`h<d=o(1)`$.

Every sequence of failures has now been excluded, proving Theorem D with a single threshold. The same last argument at equality for fixed $`\ell`$ forces $`d=h=0`$ and $`b=1`$ along any sequence with $`7\mid n`$ and $`\ell`$ fixed, once $`n`$ is large enough. Indeed $`h\le d`$ still holds, which excludes $`d>0`$ exactly as above.
