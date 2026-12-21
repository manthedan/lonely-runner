# Countermodel to deterministic slices of the broad tests

[Statements and proof index](README.md)

The simultaneous divisibility tests in [the reduction](broad.md) are not enough when d,h are all deterministic. Here this means that, before the model is chosen, we specify any countable list of pairs of sequences $`d,h`$ obeying the indicated growth conditions in (2),(3). The tests for the covering law (1) still allow arbitrary distributions on the divisors. Nothing here produces a near-covering finite-field quotient of a low-energy list.

Let $`N,p,K,T,\sigma`$ be as there. There exists a random integer set $`U\subset[1,TK]`$ such that

* uniformly in each $`e\le T`$, the probability of failure to meet $`e[1,K]`$ tends to zero,
* for each prescribed $`d,h`$ with $`h\ge N^\epsilon`$ and $`dh\le T`$, we have $`|U(d,h)|/h\to2`$ and $`E_+(U(d,h))/h^3\to0`$ in probability.

Here $`\epsilon`$ may differ from test to test. Include $`d=1,h=T`$. This gives a model for all the corresponding qualitative tests and allows the tests for additive energy down to every fixed positive power scale.

## 1. A thin set of admissible labels

Take $`L=\exp((\log\log N)^2)`$. Uniformly for $`N^\epsilon\le h\le T`$ the set

```math
C_h=\{r\le hK:r=fm,\ f\le hL,\ m\le K\}
```

occupies a vanishing proportion of $`[1,hK]`$.

Here is a direct proof. Discard $`r\le hK/L`$ at negligible cost. Of the rest, discard also $`\Omega(r)>1.2\log\log N`$, with $`\Omega`$ the count of prime factors with multiplicity. Indeed for $`1<z<2`$,

```math
\sum_{r\le x}z^{\Omega(r)}\ll_z x(\log x)^{z-1}
```

follows by writing $`z^{\Omega(n)}=\sum_{d\mid n}g(d)`$ with $`g\ge0`$ multiplicative, and applying the Euler product to $`\sum_{d\le x}g(d)/d`$. Take $`z`$ a little larger than one.
Conversely for $`0<z<1`$ the same estimate follows from

```math
\sum_{r\le x} z^{\Omega(r)}\log r
  \le \sum_{m\le x} z^{\Omega(m)}
\sum_{p^j\le x/m}\log p
  \ll x\sum_{m\le x} z^{\Omega(m)}/m\ll_z x(\log x)^z,
```

discarding $`r\le\sqrt x`$ and using the elementary Chebyshev and Mertens estimates. On each dyadic band $`f\sim F`$ in $`[h/L,hL]`$ count pairs $`f,m`$ with $`m\le hK/F`$ by weighting with $`z^{\Omega(f)+\Omega(m)-1.2\log\log N}`$. All retained pairs have weight at least one. Since both lengths are polynomial this bounds their number by

```math
O_{z,\epsilon}(hK(\log N)^{2z-2-1.2\log z}).
```

Take $`z=.8`$. Multiplying by $`O(\log L)`$ bands still gives $`o(hK)`$, as asserted.

## 2. Implanting a divisibility cover

Take $`A_0=[1,N]`$ and $`U_0=y(\pm A_0)\cap[1,TK]`$, with $`y`$ uniform in the multiplicative group. For every $`e\le T`$ choose $`r_e\le K`$ with $`e r_e\in U_0`$. This is always possible by the pigeonhole principle applied to $`0,y/e,\ldots,Ny/e`$ on the circle of length $`p`$, since $`p/(N+1)<K+1`$. For each $`e`$ the law of $`r_e`$ is bounded by $`2N/(p-1)`$ per value by a union bound.
From these witnesses retain $`e r_e`$ when $`(r_e,d)\le L`$ for every $`d`$ among the first $`\lfloor\sqrt{\log\log N}\rfloor`$ tests. For every fixed $`d\le T`$ the expectation of $`\log(r_e,d)`$ is

```math
\ll\sum_{p\mid d}\frac{\log p}{p-1}\ll\log\log N,
```

by separating primes below and above $`\log N`$. Therefore every $`e`$ loses its witness with probability $`o(1)`$ uniformly. Call the retained set $`U_*`$.

Fix a prescribed test $`d,h`$. Once it is included, if $`d\mid e r_e`$ then $`g=d/(e,d)`$ divides $`r_e`$, so $`g\le L`$. We need to count only witnesses with $`e r_e\le d h K`$. If $`e\le d h`$, write

```math
e r_e/d=(e/(d,e))(r_e/g)\in C_h.
```

For $`e>dh`$ the first factor here is too large. We address this by retaining witnesses only under one further condition, $`r_e\ge K/L`$. The additional failure probability is $`O(1/L)`$. Then $`e\le dhL`$ in every retained case above, so the first factor is at most $`hL^2`$. The preceding estimate for $`C_h`$ is unchanged on replacing $`L`$ by $`L^2`$. Hence the expected number of members of $`U_*(d,h)`$ is $`o(h)`$ by uniformity of each $`yr`$ modulo $`p`$, $`r\in\pm A_0`$.

## 3. Restoring the exact counts

Partition $`[1,TK]`$ into at most $`2^{\sqrt{\log\log N}}`$ atoms by membership in the first test sets $`d[1,\lfloor hK\rfloor]`$. On each atom $`J`$ keep $`U_*\cap J`$, filling in the rest uniformly from $`J\setminus U_*`$ to restore the count $`|U_0\cap J|`$ exactly. Make these choices independently on separate atoms. The resulting $`U`$ now satisfies even the quantitative variance estimate (2) of the reduction, since $`E_\times(A_0)\le N^{2+o(1)}`$ by the divisor bound and the bounded number of possible integer lifts of each residue product. We can include arbitrary further prescribed arithmetic progression count tests in the partition.

For the energy fix one test $`d,h`$. Atoms of size at most $`h\sqrt K`$ inside that test contribute $`o(h)`$ points in probability, by the atom count and the $`O(1/K)`$ pointwise probability of membership in $`U_0`$. The retained witnesses contribute $`o(h)`$ points by §2. Restrict to the event $`|U_0(d,h)|\le 3h`$, whose probability tends to one. Conditional on $`U_0`$ and on these witnesses, expected additive energy among the random points contributed by larger atoms is

```math
O(h^3/\sqrt K+h^2).
```

Indeed the first three positions determine the fourth. When distinct from these three, it has conditional probability $`O(1/\sqrt K)`$ even after fixing their inclusion, since its eligible atom has that bound on the sampling proportion. Quadruples with a repeated position cost $`O(h^2)`$. Adding the omitted $`o(h)`$ labels changes energy by $`o(h^3)`$ in probability, proving the assertions.
