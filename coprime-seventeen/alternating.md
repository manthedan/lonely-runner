# How many subgroups does a misplaced omission cost?

**AI-assisted preprint for independent review, 16 December 2026.** The [six-seventeenths bound](README.md) determines the normal covering number of $`A_n`$ at large multiples of seventeen prime to 330. We also find the sharp cost of changing an optimal omission pattern. At eleven and seventeen there is a rational constant for each prescribed number of exceptions. A finite graph gives these constants. [Part II](graphs.md) evaluates the second one.

## 1. Statements

Let $`\ell=3k+2`$ be prime, $`\ell\ge5`$. Let $`R`$ be the product of $`2,3`$ and all primes $`p<\ell`$ with $`p\equiv2\bmod3`$, each included once. In this paper the degree $`n`$ tends to infinity with

```math
\ell\mid n,\qquad \gcd(n,R)=1.
```

A pattern is a set of residues modulo $`n`$ given by

```math
S=\{x:x\bmod\ell\in a\{k+1,\ldots,2k+1\}\},
  \qquad a\ne0\bmod\ell.
```

Use the [cover conventions of the paper at eleven](../coprime-eleven/alternating.md#1-results). A normal cover consists of proper subgroups whose conjugates cover the group. We take intransitive members to be full subset stabilizers, and count representatives up to conjugacy. A cover by maximal subgroups has this form. The minimum size over all normal covers is $`\gamma(A_n)`$. The omitted sizes are the $`x\in\{1,\ldots,n-1\}`$ whose subset stabilizers do not occur. They form a set $`X=-X`$.

**Theorem 1.** For $`\ell=5,11,17`$ and sufficiently large $`n`$ in the indicated family,

```math
\gamma(A_n)=\frac{(2\ell-1)n}{6\ell}+\frac12.
```

Every minimum cover of the stated form omits precisely one pattern and contains one transitive member. Every pattern works with any proper subgroup whose conjugates cover the full cycles. At seventeen this gives

```math
\gamma(A_n)=(11n+17)/34.
```

Also $`\gamma(A_n)\ge(11/34+1/40000000)n-o(n)`$ as $`n\to\infty`$ through degrees prime to 330 and **not** divisible by seventeen.

Write $`e`$ for the number of members over the minimum, divided by $`n`$. If $`e=o(1)`$, there is a unique asymptotically close pattern, meaning $`|X\triangle S|=o(n)`$. A pair $`\{x,n-x\}\subseteq X\setminus S`$ counts as one **exception**. Put

```math
d=|X\setminus S|/n,\qquad
c_\ell=\frac{e^{-\gamma_E}}{2(\ell-1)}\,\frac R{\varphi(R)},
```

where $`\gamma_E`$ is Euler's constant and all logarithms are natural.

**Theorem 2.** For the same primes, along any sequence with $`e=o(1)`$ and at least one exception,

```math
\liminf e\log\log(1/d)\ \ge\ c_\ell(1-2/\ell). \tag{1}
```

If $`nd\to\infty`$, the sharp lower bound is $`c_\ell`$. Both bounds occur as limits. The first can be attained with exactly one exception. Thus the first misplaced omission requires at least

```math
\big(c_\ell(1-2/\ell)-o(1)\big)n/\log\log n
```

extra subgroups, sharp on a sequence of degrees.

**Theorem 3.** For $`\ell=11,17`$ and each fixed integer $`b\ge1`$, the sharp lower bound in (1) with at least $`b`$ exceptions is $`c_\ell\kappa_b`$, where $`\kappa_b`$ is a computable rational number strictly less than one. It occurs as a limit with exactly $`b`$ exceptions. The sequence is nondecreasing and tends to one. In particular

| $`\ell`$ | $`e^{\gamma_E} c_\ell`$ | $`\kappa_1`$ | $`\kappa_2`$ |
| ---: | ---: | ---: | ---: |
| 11 | $`3/16`$ | $`9/11`$ | $`226/231`$ |
| 17 | $`33/256`$ | $`15/17`$ | $`4707/4760`$ |

The computability assertion uses finite enumeration, with no practical running-time claim for general $`b`$. The [proof in Part II](graphs.md) applies at any fixed $`\ell\ge11`$ given the stability input below. The first two theorems at eleven appeared [here](../coprime-eleven/alternating.md). At five the exact covering formula and minimum patterns appeared [here](../coprime-six/).

## 2. Input and counting

The stability input for a fixed $`\ell`$ is that every coprime-sum-free subset of $`\mathbf Z/n\mathbf Z`$ of size at least $`(\ell+1)n/(3\ell)-o(n)`$ differs from a pattern by $`o(n)`$ elements. This is required along every subsequence. Coprime-sum-free means there is no triple $`x,y,x+y`$ with $`\gcd(x,y,n)=1`$. We have this input at [five](../coprime-six/), [eleven](../coprime-eleven/) and [seventeen](README.md).

By the [fixed-prime transfer](../coprime-eleven/alternating.md#6-transfer-at-other-fixed-primes) this proves the formula and minimum-cover assertion in Theorem 1. We recall its use of [Eberhard and Mellon, Lemmas 3.1 and 3.2](https://arxiv.org/pdf/2410.06999#page=7). Among ordered triples of positive sizes $`x+y+z=n`$ in $`X`$ with gcd one, all but $`O((\log n)^2)`$ must have a part $`t`$ such that

```math
\frac{n-t}{\gcd(t,n)}
\text{ divides both other parts}. \tag{2}
```

Indeed these permutations are even and need transitive members. This gives $`O(n\tau(n)+(\log n)^2)`$ triples, with $`\tau`$ the number of positive divisors. Since $`X=-X`$, [uniform removal](../coprime-finite-primes/primitive-removal.md) makes $`X`$ coprime-sum-free at a cost of $`o(n)`$ sizes. The cover has $`(n-1-|X|)/2+t_0`$ members, where $`t_0\ge1`$ counts the transitive ones. At orders prime to 330 without seventeen the [stability bound](README.md) gives $`|X|/n\le6/17-1/20000000+o(1)`$, proving the extra assertion.

In the family $`\ell\mid n`$, for $`e=o(1)`$ the same count and stability give the close pattern. Distinct patterns differ on at least $`n/\ell`$ sizes. Write $`h=|S\setminus X|/n`$. Then

```math
2e=h-d+2(t_0-1)/n. \tag{3}
```

We call the members of $`S\setminus X`$ holes.

Fix an exceptional size $`x`$. Put

```math
g=\gcd(n,x),\quad m=n/g,\quad r=x/g,\qquad
W(g)=\prod_{\substack{p\mid g\\p\ne\ell}}(1-1/p).
```

For an ordered pair of pattern classes $`u,v`$ modulo $`\ell`$ with $`u+v=-x\bmod\ell`$, take $`y\equiv u`$, $`z=-x-y\bmod n`$, in positive representatives. Require

```math
\gcd(y,g)=1,\qquad
\begin{cases}
  m-r\nmid y& (y<n-x),\\
  r\nmid(n-y)& (y>n-x).
\end{cases} \tag{4}
```

Except for $`n^{o(1)}`$ such pairs at fixed $`x`$, at least one endpoint $`y,z`$ must be a hole. In fact use $`x,y,z`$ in the first case and their complements in the second. The gcd is one and (4) prevents (2) at the fixed part. For (2) at another part $`y`$, $`n-y`$ must be the product of a divisor of $`n`$ and a divisor of $`x`$, giving at most $`\tau(n)\tau(x)`$ choices. The other cases follow by exchanging $`y,z`$ or taking complements.

By [inclusion-exclusion as at eleven](../coprime-eleven/alternating.md#3-the-cost-of-an-exception), the number of ordered pairs in (4) is

```math
(1-j/m)nW(g)/\ell+O(\tau(n)), \tag{5}
```

where $`j`$ counts how many of $`r,m-r`$ are coprime to $`\ell g`$. Indeed the two intervals before divisibility exclusions contribute $`(n-x)W(g)/\ell`$ and $`xW(g)/\ell`$ up to the same error. Each exclusion removes $`gW(g)/\ell`$ up to that error when its divisor is prime to $`\ell g`$, and nothing otherwise.

For $`x\not\equiv0\bmod\ell`$ the two classes cannot be opposite. If $`u=v`$, a hole in that class accounts for at most two pairs. Each hole also has a negative outside the class. For $`u\ne v`$ each accounts for at most one, and the negatives are outside both classes. Only $`x\equiv\pm ak`$ can fail to have a distinct-class representation, as is seen by adding the interval to itself. For $`x\equiv0`$ use all $`k+1`$ ordered choices with $`v=-u`$. Each hole serves at most two pairs in total. Thus

```math
h\ge B(x)(1-j/m)W(g)/\ell-n^{-1+o(1)},\qquad
B(x)=\begin{cases}
  1&x\equiv\pm ak,\\
  (k+1)/2&x\equiv0,\\
  2&\text{otherwise}
\end{cases} \tag{6}
```

with congruences modulo $`\ell`$. When $`x`$ is nonzero modulo $`\ell`$, we have $`\ell\mid m`$. Otherwise $`m\ge5`$, and $`B(x)\ge2`$ for $`\ell\ge11`$. In all cases $`B(x)(1-j/m)\ge1-2/\ell`$.

## 3. The sharp scale

Write $`C=2\ell c_\ell`$. The [inverse-moment estimate](../coprime-eleven/alternating.md#4-choosing-an-exception-with-a-large-product) gives some exceptional $`x`$ with

```math
W(\gcd(n,x))\ge(C-o(1))/\log\log(1/d).
```

Indeed repeat that argument with primes dividing $`R\ell`$ omitted in the Mertens product. For $`nd\to\infty`$ we can simultaneously require $`m\to\infty`$, since fewer than $`nd/2`$ sizes have order at most $`\lfloor(nd)^{1/3}\rfloor`$ for large $`nd`$. Equations (3) and (6) now give both lower bounds in Theorem 2. We use $`d\log\log(1/d)=o(1)`$ and $`\log\log(1/d)\le\log\log n`$.

We also record the bound for each $`g\mid n`$. For any fixed finite set $`J`$ of primes not dividing $`R\ell`$ or $`g`$ we have

```math
W(g)\ge\frac{C-o(1)}{\log\log n}
\prod_{p\in J}\frac p{p-1}. \tag{7}
```

Apply [Mertens' product formula](../primitive-matching/matching-stability.md#6-the-elementary-product-estimate) up to $`\log n`$, excluding these primes as well as those dividing $`R\ell`$. At most $`\log n/\log\log n`$ larger primes divide $`g`$, contributing a factor $`1-o(1)`$ or more. Conversely, take

```math
g=\prod_{\substack{p\le Y,\ p\nmid R\ell\\p\notin J}}p
  \qquad (Y\to\infty). \tag{8}
```

Then (7) is attained to first order when $`n`$ is a fixed multiple of a fixed positive power of $`g`$, since $`\log\log g\sim\log Y`$ by the [elementary estimates used at eleven](../coprime-eleven/alternating.md#5-sharp-examples).

## 4. Sharpness for one and for many

Take (8) with $`J`$ empty. We prescribe $`X`$ and include the stabilizers for all complementary pairs outside $`X`$. For each prime $`p\mid n`$ add one stabilizer of a block system of block size $`p`$. These cover all full cycles and all cycle types with a common prime factor, by interleaving the elements of each cycle on a cyclically permuted collection of $`p`$-element blocks. The systems of a fixed block size form a single orbit under $`A_n`$ by adjusting parity inside one block. All block systems used here are proper for large $`g`$. The $`O(\log n)`$ additional subgroups have negligible cost on the scale $`n/\log\log n`$.

All sizes in $`X`$ have residues in $`a[k,2k+2]`$ modulo $`\ell`$. In an uncovered cycle type all nonempty proper subsums must lie in $`X`$. Thus the partial sums of the cycle lengths, including zero and excluding the full sum, after division by $`a`$ modulo $`\ell`$ have pairwise circular distance at least $`k`$. For $`\ell\ge11`$ this allows at most three cycles. Even sign and odd $`n`$ require an odd number of cycles.

For $`\ell=5`$ we may have five cycles. In this case all five lengths have equal residue modulo five. Indeed for any ordering the five partial sums exhaust the residues. Swapping two adjacent lengths changes just one partial sum and must leave it unchanged. In our examples all exceptional sizes are multiples of $`g`$ and have normalized residues $`\pm1`$ in this case. Thus either all five lengths are exceptional or every pair sum is exceptional. In the latter case $`g`$ divides all the lengths too, since $`g`$ is odd. This leaves only three cycles to check.

**One exception.** Take $`n=\ell g`$, $`a`$ with $`ak\equiv g`$ and add $`g,n-g`$ to the pattern. For each unordered pair

```math
y+z=(\ell-1)g,\qquad y,z\equiv a(k+1)\bmod\ell,\qquad
\gcd(y,g)=1,\quad \ell-1\nmid y
```

of positive integers, remove one endpoint and its negative. Both tests are symmetric. These pairs are disjoint, and the negatives are in a different class. Since $`\ell-1`$ has only prime factors dividing $`R`$ for $`\ell=5,11,17`$, (5) gives

```math
d=2/n,\qquad h=(1-2/\ell)W(g)/\ell+o(W(g)).
```

A diagonal affects this estimate by at most $`1/n`$.

Add a block stabilizer of block size $`g`$. Three lengths all in $`X`$ and summing to $`n`$ include an exceptional size by sum-freeness of $`S`$. With two such sizes, all lengths have a common factor. A cycle of length $`n-g`$ can use $`\ell-1`$ blocks, leaving one block for the other two cycles. With a cycle of length $`g`$, the other two nonexceptional lengths must have residue $`a(k+1)`$ by the endpoint sum in the interval. By construction, either all three lengths share a factor or the other two are divisible by $`\ell-1`$. In the latter case put the $`g`$-cycle in one block and interleave the remaining cycles on the other $`\ell-1`$ blocks. This proves the cover assertion.

**Unboundedly many exceptions.** Take $`n=\ell g^2`$ and $`a=1`$. Adjoin every multiple of $`g`$ in the classes $`\pm k`$ to $`S`$. Choose one element of each opposite pair of units modulo $`g`$. Delete all sizes congruent to $`k+1\bmod\ell`$ with chosen reduction modulo $`g`$, and their negatives. Then

```math
d=2/(\ell g),\qquad h=W(g)/\ell.
```

For three cycles with just one exceptional size in class $`k`$, the other two have class $`k+1`$ and are opposite modulo $`g`$. If both remain they are nonunits, giving a common prime factor of all three. The negative classes work identically, and two exceptional sizes give a common factor immediately. This is a cover.

In both cases (3) gives the asserted limits, proving Theorem 2. The argument for unboundedly many exceptions applies to any $`\ell`$ under the stability input of Section 2.

[Part II](graphs.md) proves Theorem 3 and computes the sharp two-exception constants.
