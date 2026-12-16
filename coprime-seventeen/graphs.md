# Sharp costs from finite bipartite graphs

We prove [Theorem 3 of Part I](alternating.md#1-statements). Keep its notation with $`\ell\ge11`$ and assume the stability input of [Section 2](alternating.md#2-input-and-counting). We only use this input for degrees prime to $`R`$ and divisible by $`\ell`$, including all such degrees in the constructions. The results here are unconditional at eleven and seventeen. Equation numbers (1)–(8) refer to Part I.

## 5. Which exceptions matter?

Consider a sequence with at least $`b\ge1`$ exceptions and

```math
e\log\log(1/d)\le(1-\eta)c_\ell
```

for some fixed $`\eta>0`$, where $`e=o(1)`$. Then $`nd`$ is bounded by the unbounded-count estimate of Section 3, so we may replace $`\log\log(1/d)`$ by $`\log\log n`$ at a cost $`o(1)`$ in the bound.

Take any exceptional size $`x`$. By (3), (6) and (7),

```math
e\log\log n\ge c_\ell B(x)(1-2/m)-o(1),
  \qquad m=n/\gcd(x,n).
```

As $`m\ge5`$, a factor $`B(x)\ge2`$ is impossible eventually. Thus the exceptional sizes come in pairs with representatives $`x\equiv ak\bmod\ell`$. Their orders $`m`$ are bounded, with $`m\le2/\eta`$ eventually, by integrality. Every order is a multiple of $`\ell`$.

Select $`b`$ such representatives and write their orders $`m_i`$. Passing to a subsequence, fix the following finite data:

```math
M=\operatorname{lcm}_i m_i,\quad g=n/M,\quad
x_i=A_i g,\quad s_i=\gcd(A_i,M),\quad
r_i=A_i/s_i,\quad m_i=M/s_i.
```

Here $`g`$ varies and tends to infinity. We have $`\ell\nmid g`$, $`(M,R)=1`$, $`0<A_i<M`$, and the distinct $`A_i`$ have a common nonzero residue $`A`$ modulo $`\ell`$. In particular $`\ell\nmid s_i r_i(m_i-r_i)`$. The pattern multiplier satisfies $`a\equiv gA/k\bmod\ell`$.

Let $`H`$ be the lcm of all the integers $`s_i,r_i,m_i-r_i`$. Let $`J`$ be the primes dividing $`H`$ and not dividing $`g`$. Pass to a further subsequence to fix $`J`$. All primes dividing both $`H`$ and $`R`$ belong to $`J`$. Write $`H_J`$ for the largest divisor of $`H`$ supported on $`J`$, with the same subscript convention on other integers.

## 6. A graph for each residue

Put $`D=M/\ell`$. For each $`\xi\bmod\ell H_J`$ use two vertex sets of size $`D`$. Their labels are integers from $`0`$ to $`M-1`$, on the left satisfying

```math
t+\xi\equiv A(k+1)/k\bmod\ell
```

and on the right satisfying the same condition with $`1-\xi`$ in place of $`\xi`$. For every $`i`$ and left label $`t`$, consider the edge to the right label

```math
t'\equiv-A_i-1-t\bmod M.
```

It is a valid right label by $`3k+2=\ell`$. Keep the edge if both of these tests hold.

* $`\gcd(\xi+t,(s_i)_J)=1`$.
* If $`t<M-A_i`$, put $`v=m_i-r_i`$ and $`w=\xi+t`$. Otherwise put $`v=r_i`$ and $`w=\xi+t-M`$. Require either $`v_J\ne v`$ or $`v\nmid w`$.

Write $`\tau_\xi`$ for the minimum number of vertices meeting all edges. Define the rational cost

```math
K(M,(A_i),J)=
  \left(\prod_{\substack{p\in J\\p\nmid R}}\frac p{p-1}\right)
\mathbb E_\xi\frac{\tau_\xi}{D} \tag{9}
```

using uniform residues.

**Lower bound.** Along the chosen subsequence,

```math
e\log\log n\ \ge\ c_\ell K-o(1).
```

To see this, take all $`y\equiv a(k+1)\bmod\ell`$ coprime to $`g`$, writing $`y=tg+\beta`$ with $`1\le\beta<g`$. Group the reductions $`\beta`$ into pairs $`\beta,g-\beta`$. For each oriented choice of $`\beta`$ put

```math
\xi\equiv\beta g^{-1}\pmod{\ell H_J}.
```

Then $`y`$ is a left vertex and its potential partner $`z=-x_i-y\bmod n`$ is the right vertex with reduction $`g-\beta`$ and label $`t'`$ above. The first graph test is $`\gcd(y,gs_i)=1`$. For the second, $`y<n-x_i`$ is precisely $`t<M-A_i`$. If $`v`$ has any prime in common with $`g`$, neither $`y`$ nor $`n-y`$ is divisible by $`v`$. Otherwise reducing after division by $`g`$ gives the stated test. Thus the edges are exactly the pairs (4). These tests are symmetric in $`y,z`$.

For each $`i`$ only $`n^{o(1)}`$ edges may lack a hole, by Section 2. Deleting this many edges changes the minimum vertex cover size by at most the number deleted. Summing over both orientations counts the same graph twice. On the other hand all the holes counted have distinct negatives in the opposite class. We obtain

```math
hn\ge
  \sum_{\substack{1\le\beta<g\\(\beta,g)=1}}
\tau_{\beta/g}-n^{o(1)}.
```

The subscript denotes the residue just defined. For each $`\xi`$ the number of $`\beta`$ in the sum giving $`\xi`$ is $`gW(g)/(\ell H_J)+O(\tau(g))`$ by inclusion-exclusion, where $`\tau(g)`$ is the divisor count. All graph parameters are fixed. Consequently

```math
h\ge \frac{W(g)}{\ell}\mathbb E_\xi
  \frac{\tau_\xi}{D}-n^{-1+o(1)}.
```

Apply (3) and (7) with $`J`$ stripped of primes dividing $`R`$ to prove the lower bound.

**Realization.** Conversely, take any such finite data. Equivalently take $`M`$ prime to $`R`$ and divisible by $`\ell`$, and $`b`$ distinct $`A_i`$ as above with $`\gcd(M,A_1,\ldots,A_b)=1`$, which enforces the lcm convention. Take any $`J`$ among the primes of $`H`$ containing all its primes dividing $`R`$. Use (8) omitting the primes of $`J`$, and put $`n=Mg`$. For large $`Y`$ the primes of $`H`$ absent from $`g`$ are exactly $`J`$.

Take the pattern determined by $`a=gA/k\bmod\ell`$, adjoin the pairs $`\pm x_i`$ and delete, for each unordered pair of reductions $`\{\beta,g-\beta\}`$ as above, a minimum vertex cover and its negatives. This gives exactly $`b`$ exceptions. The estimate for $`h`$ is now an equality up to $`n^{-1+o(1)}`$.

Take the block stabilizers for primes dividing $`n`$ as in Section 4, and also one for each block size $`gs_i`$. As there, only three cycles remain to be checked. With at least two exceptional sizes the three lengths share the factor $`g`$. With just one, take the lengths or their complements so that the exceptional one is $`x_i`$. The other two, $`y,z`$, have class $`a(k+1)`$, since the only two normalized pattern residues adding to $`-k`$ are $`k+1,k+1`$. If $`\gcd(y,gs_i)>1`$, the original three lengths have a common prime factor, since $`gs_i\mid n,x_i`$. Otherwise they survived deletion only if the divisibility exclusion in (4) applies. For the actual exceptional cycle of length $`r_i gs_i`$ or $`(m_i-r_i)gs_i`$, assign it $`r_i`$ or $`m_i-r_i`$ blocks of size $`gs_i`$ respectively and interleave the remaining two cycles on the other blocks. Their lengths are divisible by the number of these other blocks. This is a cover. Formulas (3), (7) and (8) give

```math
e\log\log(1/d)\longrightarrow c_\ell K.
```

## 7. A finite search for every fixed count

We first construct a cost below one. Let $`A_i=2^{(i-1)(\ell-1)}`$ for $`1\le i\le b`$, let $`M_0`$ be a power of $`\ell`$ larger than $`A_b`$, and set $`M=M_0`$. The common residue is one. Take only the mandatory primes in $`J`$. If

```math
\xi\equiv1+(k+1)/k\bmod\ell,\qquad
\xi\equiv1\bmod A_b,
```

the left vertex $`t=M-1`$ is isolated. Indeed $`r_i=A_i`$ divides $`\xi-1`$ for every $`i`$. The congruences have probability $`1/(\ell A_b)`$ since $`A_b\mid H_J`$. Taking all left vertices except this one when possible gives

```math
K\le1-\frac1{M_0 A_b}.
```

Therefore enumerate just orders $`m_i\le 2M_0 A_b`$, using only multiples of $`\ell`$ prime to $`R`$. Form their lcm, list all admissible $`A_i`$ and $`J`$ and minimize (9). This is a finite algorithm. A strictly smaller limiting cost would contradict Sections 5–6 with $`\eta=1/(M_0 A_b)`$. The realization proves sharpness with exactly $`b`$ exceptions.

Monotonicity follows from the problem with **at least** $`b`$ exceptions. If $`\kappa_b\le 1-\eta`$, an attaining choice has $`m_i\le 2/\eta`$, by the individual bound of Section 5 on its realizing sequence. There are at most $`\sum_{m\le2/\eta}m`$ residues of those orders in a cyclic group. This proves $`\kappa_b\to1`$.

## 8. Two exceptions

We give the smaller enumeration used by [penalties.py](penalties.py). Take $`\ell=11,17`$ and the corresponding candidate

```math
K_*=\begin{cases}226/231&(\ell=11),\\4707/4760&(\ell=17).\end{cases}
```

We only need a subsequential limit at most $`K_*`$. In either case

```math
1-K_* > \max\{2/(\ell q),1/(7\ell)\},
```

where $`q=11,13`$ respectively is the next integer after seven prime to $`R`$. The individual estimate in Section 5 forces both orders to be $`\ell`$ or $`7\ell`$. They cannot both be $`\ell`$, since then there is only one representative of order $`\ell`$ in the specified class. Thus $`M=7\ell`$.

Consider an order $`M`$ representative $`A_i g`$, so $`s_i=1`$. Both $`A_i`$ and $`M-A_i`$ have all their prime factors in $`R`$. Indeed, if some prime $`p\nmid R`$ divides either, it differs from $`\ell`$. If $`p\mid g`$, then $`j\le1`$ in (5). Otherwise use (7) with $`p`$ omitted. In either case the normalized limiting cost is at least

```math
\min\left\{1-1/M,\ (1-2/M)\frac p{p-1}\right\}
  \ge 1-1/M>K_*,
```

since $`p\le M-1`$. Also every prime $`p<\ell`$ not dividing $`R`$ must divide $`g`$, by the same (7) applied at order $`M`$, since $`(1-2/M)p/(p-1)>1`$ for these primes.

It follows that $`J`$ consists of just the mandatory primes. For order $`\ell`$ the factors $`r_i,m_i-r_i`$ are smaller than $`\ell`$ and $`s_i=7`$. For order $`M`$ the assertion follows from the preceding paragraph. Thus enumerate two distinct integers in $`[1,M-1]`$ with the same nonzero residue modulo $`\ell`$, at least one prime to $`M`$. Require the stated factorization for each integer prime to $`M`$. Up to simultaneous negation and permutation the candidates are as follows. Negation replaces the two exceptional sizes by their complements and the multiplier by its negative, leaving the pattern unchanged. The two tests in (4) exchange roles, so the cost is unchanged as well.

| $`\ell`$ | $`(A_1,A_2)`$ | $`K`$ |
| ---: | ---: | ---: |
| 11 | $`(2,35)`$ | $`226/231`$ |
| 11 | $`(5,27)`$ | $`17279/17325`$ |
| 11 | $`(5,49)`$ | $`62/63`$ |
| 11 | $`(21,32)`$ | $`27211/27720`$ |
| 11 | $`(27,49)`$ | $`2273/2310`$ |
| 17 | $`(7,75)`$ | $`4707/4760`$ |
| 17 | $`(9,77)`$ | $`19489/19635`$ |
| 17 | $`(11,28)`$ | $`3193/3213`$ |
| 17 | $`(14,99)`$ | $`116533/117810`$ |
| 17 | $`(21,55)`$ | $`52007/52360`$ |

The checker evaluates (9) using a maximum matching. It checks 585,156 graphs, with 748 distinct adjacency matrices. For each graph it verifies a vertex cover of the same size, proving minimality directly. Run `python3 -IB penalties.py` in this directory. The lowest entries prove the two claimed values by the realization of Section 6.

An independent [block-system test](examples.py) constructs 20 sample covers from Sections 4 and 6 and checks all 1,686 remaining cycle partitions, including full cycles, directly by partitioning cycles into block orbits. Run `python3 -IB examples.py`. These finite examples do not enter the asymptotic proofs.

OpenAI Codex and collaborating AI agents developed these arguments under human direction. The proofs and finite arithmetic are offered for independent review.
