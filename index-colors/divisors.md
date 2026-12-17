# A divisor window from bounded congruence information

[Results and proof index](README.md)

The ordinary divisor-window estimate in [Progressions, Coincidence §1](../progressions/coincidence.md#1-a-divisor-window) uses a uniform random integer in natural density. Here it is enough to know the residue laws up to a fixed power above the largest candidate.

**Lemma.** Fix $`\delta>0`$. Let $`G,N`$ be positive integers and let $`k`$ have a probability law on integers uniform modulo each $`d\mid G`$ with $`d\le N^{1+\delta}`$. Let $`q,c`$ be any integers. For $`1<X\le N`$ put $`Y=c+qk`$. Then uniformly in these data

```math
\lim_{\xi\downarrow0}\limsup_{X\to\infty}
\Pr\left(\exists d\mid G:\ (d,q)=1,\quad
X\le d\le\min(X^{1+\xi},N),\quad d\mid Y\right)=0. \tag{1}
```

The lcm of all the candidate divisors need not lie within the assumed range.

**Proof.** Call a prime power eligible if it divides $`G`$, is coprime to $`q`$ and is at most $`N`$. Each eligible prime power $`p^a`$ divides $`Y`$ with probability $`1/p^a`$. Joint divisibility for distinct eligible primes has the product probability whenever their product is at most $`N^{1+\delta}`$.

We use the prime sums $`\sum_{p\le Z}(\log p)/(p-1)\ll\log Z`$ and $`\sum_{p\le Z}1/p=\log\log Z+C+O(1/\log Z)`$. To recall an elementary derivation, $`\prod_{n<p\le2n}p\le\binom{2n}{n}\le4^n`$ gives $`\sum_{p\le Z}\log p\ll Z`$ by dyadic summation. Summing over higher prime powers also gives $`\sum_{p^a\le Z}\log p\ll Z`$. Expand $`\log(\lfloor Z\rfloor!)`$ as $`\sum_{p^a\le Z}\lfloor Z/p^a\rfloor\log p`$ and remove the floors at cost $`O(Z)`$. Integral comparison for the factorial and $`\sum_{p,a\ge2}(\log p)/p^a<\infty`$ give $`\sum_{p\le Z}(\log p)/p=\log Z+O(1)`$. Partial summation yields the second formula, including the stated error since $`\int_Z^\infty dt/(t\log^2t)=1/\log Z`$.

For fixed small $`\xi>0`$ take $`X\to\infty`$. The expected sum of $`\log p`$ over eligible prime powers $`p^a\mid Y`$ with $`p\le X^b`$ is $`O(b\log X)`$ for every fixed $`b>0`$, using $`\sum_{p\le Z}\log p/(p-1)\ll\log Z`$. Thus except with probability $`O(\xi^{1/10})`$ the following facts hold for any candidate divisor.

* It has a prime factor $`p\ge X^{\xi^{1/10}}`$.
* Its prime factors $`\le X^\xi`$ contribute at most $`\xi^{9/10}\log X`$ to its logarithm, with multiplicity.

Apply Markov with $`b=\xi^{1/10}`$ and $`b=\xi`$ respectively. Repeated prime factors $`>X^\xi`$ cost $`o_X(1)`$ by the sum of $`1/p^2`$ over eligible squares.

Set $`L=\log(1/\xi)`$, $`\beta=\min(1,\delta)/(100L^2)`$, $`J=\lceil1.05L\rceil`$, $`h=\lceil30 L\rceil`$. Assume $`\xi`$ small enough that $`\xi<\beta`$ and $`\beta h<\delta`$. Partition eligible primes in $`(X^\xi,X^{1+\xi}]`$ into $`P`$ up to $`X^\beta`$ and $`Q`$ above it. Put $`T=\{p\in P:p\mid Y\}`$. The indicators on $`P`$ are pairwise independent since $`X^{2\beta}\le N^{1+\delta}`$, and $`\mathbb E |T|\le L+O(1)`$ by Mertens' prime reciprocal sum. Thus $`|T|\le J`$ except for probability $`O(1/L)`$ in upper limit by Chebyshev. We discard this exceptional event and the earlier exceptional events **once**, before summing over subsets of $`Q`$.

For a possible subset $`S\subset Q`$ of candidate factors put $`R=\prod_{p\in S}p\le N`$. Consider the event that $`R\mid Y`$, $`|T|\le J`$ and some subset $`U\subseteq T`$ satisfies

```math
\max(S\cup U)\ge X^{\xi^{1/10}},\qquad
1-\xi^{9/10}\le \frac{\log R+\sum_{p\in U}\log p}{\log X}
  \le 1+\xi.
```

Require $`S\cup U\ne\varnothing`$. Every surviving candidate gives such an event by taking its prime factors above $`X^\xi`$. Once $`R\mid Y`$ is fixed, the displayed test and the size cutoff depend only on $`T`$. We need no independence conditional on the events discarded earlier.

The event $`R\mid Y`$ has probability $`1/R`$. Conditional on it, the indicators on $`P`$ are $`h`$-wise independent, with the same marginals, since $`R X^{\beta h}\le N^{1+\delta}`$. On events restricted to $`|T|\le J`$ one may replace $`T`$ by the set $`T_0`$ of fully independent Bernoulli selections with the same marginals, at conditional cost $`O(e^{-10L})`$. Indeed for any specified $`A\subset P`$ with $`|A|\le J`$, expand the exclusion of all primes outside $`A`$ by Bonferroni up to total order $`h`$, including $`A`$ itself. The discrepancy in the probability of $`T=A`$ is at most twice

```math
\sum_{A\subseteq B\subseteq P,\ |B|=h}\prod_{p\in B}1/p.
```

Sum over $`A`$. The total is at most $`2^{h+1}(L+O(1))^h/h!`$, which gives the bound. The weighted sum of these errors over $`S`$ is negligible since

```math
\sum_S \frac1R\le\prod_{p\in Q}(1+1/p)
  \ll\frac1\beta. \tag{2}
```

In the independent model for $`P`$, charge the event for $`S`$ to a witnessing prime of $`S\cup U`$ with $`p\ge X^{\xi^{1/10}}`$. If $`p\in S`$ remove it to get a subset $`S'`$ and a weight $`1/p`$ times the reciprocal product weight for $`S'`$. If $`p\in P`$, take $`S'=S`$, charge its independent probability $`1/p`$ and realize the other selected primes in $`P`$ using $`T_0\setminus\{p\}`$. In the latter case the original count restriction $`|T|\le J`$ allows $`|T_0|\le J+1`$ in this coupling. In either case, with $`S'`$ and one realization of $`T_0`$ fixed, one needs a subset of $`T_0`$ which together with $`S'`$ has normalized logarithmic sum $`z`$ satisfying

```math
1-\xi^{9/10}\le z+\frac{\log p}{\log X}
  \le 1+\xi.
```

Here the normalization is by $`\log X`$. For each of at most $`2^{J+1}`$ possible subsets the sum of $`1/p`$ is $`O(\xi^{4/5})+o_X(1)`$ by the prime reciprocal sum and $`\log p/\log X\ge\xi^{1/10}`$. Integrate in $`T_0`$ and sum by (2). The upper limit is $`O(\beta^{-1}2^{J+1}\xi^{4/5})`$, tending to zero since $`1.05\log2<4/5`$. This proves (1).

## Ordinary divisor windows

Taking $`G=\operatorname{lcm}(1,\ldots,N)`$, $`k`$ uniform modulo $`G`$, $`q=1`$, $`c=0`$ and $`N=\lceil X^{1+\xi}\rceil`$ gives the ordinary density estimate. Namely the upper limiting natural density of integers with a divisor in $`[X,X^{1+\xi}]`$ tends to zero as $`\xi\downarrow0`$. The event is periodic modulo $`G`$, which shows that the probability equals the density at each fixed $`X,\xi`$.
