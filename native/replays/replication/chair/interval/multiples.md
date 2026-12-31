# Which sparse subset of a divisor interval hits most often?

Research draft. This is the arithmetic ingredient behind [the construction](copies.md). Here the hit probability of a set of integers is the natural density of their multiples, equivalently divisibility of one uniform integer modulo their least common multiple. We give the logarithmic exponent, with no claim of priority or optimal lower order factors. See [the common estimates E and P](blueprint.md).

## D. A tradeoff with two counts

**D1.** Let $`F(X,\rho)`$ be the largest hit probability over subsets of $`[X,2X]`$ with size at most $`X/(\log X)^\rho`$, at fixed $`\rho\ge0`$. Write $`J(z)=1-z+z\log z`$, $`E(t,u)=(t+u)\log(t+u)-t\log t-u\log u`$. Put $`t_*=1/(2\log 2)`$ and define $`t_0\in(0,t_*)`$ by $`E(t_0,1)=1`$. Then

```math
F(X,\rho)=(\log X)^{-D(\rho)+o(1)},\qquad
D(\rho)=
\begin{cases}
  J(2t_*),&0\le\rho\le J(t_*),\\
  J(t+u),&J(t_*)\le\rho\le J(t_0),\quad t_0\le t\le t_*,\
    J(t)=\rho,\ E(t,u)=1,\\
  \rho,&\rho\ge J(t_0).
\end{cases}
```

In the middle range $`t\le u\le1`$ and $`v=t+u>1`$. Indeed E increases in either argument, $`E(t_*,t_*)=1`$, and $`E(t,u)\le (t+u)\log 2`$. The lower bounds can use only squarefree numbers with every prime exceeding any prescribed fixed power of $`\log X`$, while avoiding any prescribed set of at most a fixed power of $`\log X`$ primes. In this last claim fix the powers in advance and take X sufficiently large.

**D2. Upper.** For the middle range with $`u<1`$, put $`\alpha=-\log u/(\log v-\log u),\ \beta=-\alpha\log v/\log t,\ \lambda=1-\alpha-\beta\ge0`$. Use the product (3) of G3 to dominate ordinary divisibility. For a hit select one b. Use the three weights on that selection

```math
v^{i+j},\qquad t^i u^j G(b)^{\lambda/\beta},\qquad u^j/G(b),
```

where i,j,G are as in P2 with $`T=X`$. Their geometric mean with exponents $`\alpha,\beta,\lambda`$ is 1. The respective expectations with the hit indicator are

```math
\ll(\log X)^{v-1},\qquad\ll(\log X)^{v-2},\qquad
  \ll(\log X)^{u-1-\rho}.
```

For the first use all primes through $`2X`$. For the others sum over b winning, with factors bounded by $`G(b)(\log X)^{u-1}/b`$ before multiplying in the weights other than $`u^j`$. Apply E2 over the whole interval for the second and the size limit for the third. Hölder gives exponent $`-J(v)`$ since $`J(t)+J(u)=J(v)`$ and $`J(t)=\rho`$. For smaller $`\rho`$ take $`t=u=t_*`$, when $`\lambda=0`$ and the third estimate is unnecessary. For $`\rho\ge J(t_0)`$ use the union bound.

**D3. Lower family.** Fix $`t,u`$ on the middle arc, including either endpoint. Write $`L=\log\log X,\ n=\lfloor vL\rfloor,\ k=\lfloor tL\rfloor`$. Let $`\mathcal P`$ consist of the primes between $`(\log X)^B`$ and $`Y=X^{1/L^2}`$, after discarding the forbidden primes, with B a fixed constant at least 4 greater than both exponents in D1. Thus $`S=\sum_{p\in\mathcal P}1/p=L-O(\log L)`$ up to a bounded additive error, by E2. Take all

```math
b=d p,\qquad d\ \text{a product of k different primes in }\mathcal P,
  \quad X/d\le p\le2X/d\ \text{prime, not forbidden}.
```

Here $`d\le Y^n=X^{o(1)}`$, so p is distinguished by size. The count is at most

```math
\ll X(\log X)^{-1} S^k/k!
  = X\exp((-J(t)+o(1))L),
```

using the elementary factorial estimate $`\log k!=k\log k-k+O(\log(2k))`$.

**D4. Selecting a set of prime hits.** Model divisibility by independent indicators with probabilities $`1/p`$ over all primes through $`2X`$. First reveal primes in $`\mathcal P`$. For a specified n-element set U in that pool the probability that exactly U appear is

```math
\prod_{p\in\mathcal P}(1-1/p)\prod_{p\in U}\frac1{p-1}
\ \ge\ \exp(-L+o(L))\prod_{p\in U}1/p
```

with a uniform factor. Sample n primes independently with probabilities $`1/(Sp)`$. They are distinct with probability $`1-o(1)`$, by the maximum atom bound. Any property of the unordered distinct sample holding with probability $`1-o(1)`$ then occurs as the exact hit set with probability at least

```math
\exp(-L+o(L))\,S^n/n!=\exp((-J(v)+o(1))L).
```

We need many distinct possible log sizes of k-subproducts in that set.

**D5. Uniform spacing in rank.** Sort the sample $`p_1<\cdots<p_n`$. With probability $`1-o(1)`$ we have $`\log\log p_j\ge j/v-o(L)`$ simultaneously. In fact the distribution functions of $`(\log\log p)/L`$ converge uniformly to the uniform distribution on $`[0,1]`$ by E2. For each fixed mesh count the samples below its finitely many endpoints by Chebyshev. Monotonicity and a slowly refined mesh give the assertion with a deterministic $`o(L)`$ allowance. Similarly take a deterministic family $`\mathcal S`$ of k-subsets S' of the ranks $`[1,n]`$, with

```math
|\mathcal S|=\exp(L+o(L)),\qquad
  \left||S'\cap[1,j]|-(t/v)j\right|=o(L)
```

uniformly over S' and j. For uniform k-subsets each fixed prefix count has variance at most n by negative pair covariance. The same mesh argument applies, and $`\log {n\choose k}=E(t,u)L+o(L)`$.

**D6. Last different rank.** Count ordered pairs of these subsets with log products differing by at most $`\log 2`$. On average, counting only distinct draws enjoying D5's prime spacing, this is at most $`|\mathcal S|\exp(o(L))`$. To see this, fix the first subset and let j be the last differing rank. The second agrees above j; inside $`[1,j]`$ it has prescribed size $`(t/v)j+o(L)`$. Thus it has at most $`\exp(j/v+o(L))`$ choices, uniformly, by the factorial estimate, continuity of binary entropy and $`E(t,u)=1`$. For each pair, sum over the n possible original draws that could be the j-th prime. Fix the other draws; their sorted ranks omitting j are now fixed. The remaining prime must lie in one multiplicative interval of ratio 4, since its log occurs with coefficient $`+1`$ or $`-1`$ in the difference. It also satisfies $`\log p\ge\exp(j/v-o(L))`$. By the upper prime count in E2 the reciprocal mass there is $`O(\exp(-j/v+o(L)))`$, even after clipping to the pool. Divide by S and multiply by n. This cancels the exponential number of choices. Sum over j and add the diagonal. This argument never supposes the sorted primes are independent.

**D7. A fresh large prime.** By Markov's inequality, outside probability $`o(1)`$, the count in D6 is at most $`\exp(L+o(L))`$, allowing a further factor $`\exp(\sqrt L)`$. There are then at least $`\exp(L-o(L))`$ k-subproducts with pairwise log distances greater than $`\log2`$. For example, in the graph of close pairs select vertices earlier than all their neighbors in a uniform ordering. The expected size is at least the squared vertex count divided by the number of ordered close pairs including diagonals. For these d, the intervals $`[X/d,2X/d]`$ are disjoint. Each contains allowed primes of reciprocal sum $`\gg1/\log X`$ by E2, even after the omissions. None has been revealed. The conditional probability of at least one successful large prime is at least $`\exp(-o(L))`$, by the product bound $`1-\prod(1-1/p)\ge1-\exp(-\sum1/p)`$. Together with D4 this gives the claimed lower estimate at $`\rho=J(t)`$.

**D8. Exact size budget.** If necessary thin uniformly to the allowed integer size. Given any hit, one specified witness is retained with the sampling fraction, so some deterministic thinning loses at most that factor. This is $`\exp(-o(L))`$ on the arc by D3. Below the arc use $`t=t_*`$. Above it use $`t=t_0`$ and lose at worst $`\exp(-(\rho-J(t_0))L-o(L))`$, as $`J(t_0+1)=J(t_0)`$. This proves D1.

**D9. Context.** For the complete interval the exponent is classical. [Ford, The distribution of integers with a divisor in a given interval](https://annals.math.princeton.edu/2008/168-2/p01) gives a finer estimate with secondary factors. D5–7 adapt the strategy of bounding close divisors and isolating a large prime, see [Ford §§4, 6–7](https://arxiv.org/pdf/math/0401223#page=24). Here the chosen denominators have a prescribed prime count, and we separate the count paid for by a row from the extra count paid for by an integer it divides. [De la Bretèche, Munsch and Tenenbaum, Theorem 1.1](https://arxiv.org/pdf/1906.12203#page=2) also optimize with a prime-count rate function, for small Gál sums. Our objective is a union probability. The proof uses none of the conclusions on Gál sums or the order of the multiplication table. See also [the fixed-r comparison](copies.md).
