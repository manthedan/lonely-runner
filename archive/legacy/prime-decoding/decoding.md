# Recovering characters from many short queries

[Main results](README.md) · [Characters](characters.md) · [Conditional means](means.md)

We prove that within almost every marked component in [the setting](setting.md), the phase of $`C`$ is independent of the entire observed tuple $`D`$.

## 1. A test for dependence

Suppose independence fails on a set of positive probability. Use orthogonality of characters in the Haar phase of $`C`$. There exists a fixed nonzero rational row in the component bases, and a fixed test $`f(D)`$ with $`|f|\le1`$, such that the mean over components of

```math
\left|\mathbb E_\omega
\big[\overline{\chi(\Phi_C)} f(D)\big]\right| \tag{6}
```

is $`\delta>0`$. Here $`\omega`$ denotes the component, with its phase extension, and $`\chi`$ the character for the given row. One may use an indicator from a countable generating algebra of the observed configuration, using a fixed window $`[-R,R]`$ and finitely many tests of the extra marks $`x`$. Indeed the countable row and test families detect any failure of independence by Fourier uniqueness and measure determination. The positions and labels $`\lambda`$ in this test may be read without approximation.

Project to $`j\bmod p`$, putting $`D_{p,j}`$ for the resulting tuple. Write $`b_{p,j}`$ for the pulled back row of [the character lemma](characters.md), so that in (6) we now use $`\chi_{b_{p,j}}(\Phi_C)`$ and $`f(D_{p,j})`$. The mean in (6) is still $`\delta`$ for each $`p,j`$. The projected component has the same law, and the possible translation of its phase multiplies the inner expectation by a constant of modulus one. Choose a scalar $`u_{p,j}`$ of modulus one from the component data so as to turn the inner expectation into a real nonnegative number.

Call $`(p,j)`$ good if it satisfies [(3)](characters.md) for the $`M`$ supplied with $`\epsilon=\delta/16`$ and $`p>M`$. Put $`u_{p,j}=0`$ on the other indices. The loss in the mean averaged over uniform $`j`$ and reciprocal prime weights has upper limit at most $`\delta/16`$.


## 2. Candidate lists for the tests

We allow as side information the component data and the tuple of phases for the members of $`D`$. In particular this gives all of their candidates, with positions $`s,y`$, labels $`F(y)`$ and mean occupancies $`e(y)`$ as in [the list construction](setting.md#3-lists-of-candidates). It does not specify actual occupancy. Fix $`\eta>0`$ and retain as candidates only positions with $`e(y)\ge\eta`$, taking arbitrary measurable representatives of the functions and ignoring null sets. In a window of length $`L_0`$ the expected number of retained candidates over the tuple is at most $`c L_0/\eta`$ by integration on the Haar phases. The expected number of occupied points omitted there is $`\epsilon_\eta L_0`$ with $`\epsilon_\eta\to0`$, by dominated convergence using the first intensities. These bounds average over components.

To compute $`f(D_{p,j})`$ it suffices to query the states of the candidates in $`[-Rp,Rp]`$ with label $`j\bmod p`$ if all observed points in this sublist were retained. Here the state of a candidate belongs to a fixed finite alphabet, consisting of absence or occupancy with the finite tests of $`x`$ used by $`f`$. All other data for making the projection are known from the side information. For each $`p`$ these lists of candidates for different residues are disjoint.

Let $`f_{p,j}^*`$ be the value from this computation, returning zero if the list would require more than a fixed $`k\ge1`$ queries. Then

```math
\frac1p\sum_{j\bmod p}\mathbb E|f_{p,j}^*-f(D_{p,j})|
  \le 4R\big(\epsilon_\eta+c/(\eta k)\big). \tag{7}
```

Indeed bound the error by two on any residue with a missing point or too many candidates. Summing the expected numbers over residues uses the single window of length $`2Rp`$ and gives (7). Fix $`\eta`$ sufficiently small and then $`k`$ sufficiently large that (7) is below $`\delta/16`$.


There is a deterministic set of primes of divergent reciprocal sum on which

```math
\frac1p\sum_{j\bmod p}\operatorname{Re}\mathbb E
[u_{p,j} f_{p,j}^*\overline{\chi_{b_{p,j}}(\Phi_C)}]
\ \ge\ \delta/2. \tag{8}
```

Indeed the summands are bounded by one in modulus and the lower limit of the reciprocal-weighted prime averages is at least $`7\delta/8`$. For arbitrarily large dyadic $`P`$ we may take a subset $`\mathcal P\subset[P,2P)`$ of these primes with

```math
n=|\mathcal P|\ge P/(\log P)^2.
```

Otherwise the sum of their reciprocals would converge by dyadic summation.

## 3. Reading a sparse common list

For all $`p\in\mathcal P`$ use a common list of retained candidates in $`[-2RP,2RP]`$. Independently keep each candidate for reading with probability

```math
\rho=P^{-1/(2k)}.
```

The random choices are made independently of the process. At each $`p`$ and residue pad the query for $`f_{p,j}^*`$ to exactly $`k`$ positions by using fresh dummy positions with known values, using only dummies for a returned zero on an overlong list. Use independent keep decisions of the same probability for all dummies. For a fixed $`p`$, conditional on all the original data, the events that an entire query is kept are independent over $`j`$ and each has probability $`\rho^k`$. Hence with failure probability at most

```math
(1-\rho^k)^p\le e^{-\sqrt P}
```

some complete query is available. Choose one such residue $`j_p`$ uniformly at random, or a fixed residue on failure.

Enlarge the side information by the keep decisions and the randomness for these choices, but do not include the queried states. All of $`j_p`$, success or failure and the query locations are given by this information. Conditional on the original data and on success at $`p`$, the chosen residue is uniform, since the lists for that prime were disjoint and padded to the same size. We need no independence between the choices at different primes.


Let $`W`$ be the finite word of the actual states at the kept positions on the common list, omitting dummies. Its expected length is at most $`4RP c\rho/\eta=o(n)`$. Thus there is a deterministic bound $`N_P=o(n)`$ with $`\Pr(|W|>N_P)=o(1)`$. On success at $`p`$ compute $`d_p(W)=u_{p,j_p} f_{p,j_p}^*`$ from this word and the side information. Use zero on failure. By (8),

```math
\frac1n\mathbb E\sum_{p\in\mathcal P}
\operatorname{Re}\left(d_p(W)
\overline{\chi_{b_{p,j_p}}(\Phi_C)}\right)
  \ge\delta/2-o(1). \tag{9}
```

## 4. Too many independent characters

By [phase independence](setting.md#2-lattice-phases), conditional on all the side information $`\Phi_C`$ is still uniform. Enlarge the information once more by its real representative and all finite coordinates outside $`\mathcal P`$. Conditional on this, the remaining coordinates are independent with their original Haar laws. The good-index characters

```math
\chi_{b_{p,j_p}}(\Phi_C)
```

have mean zero and are independent, since each depends only on the $`p`$ entry among these coordinates and is nontrivial there by [(3)](characters.md). Every bad index has decoder output zero.

For a fixed word $`w`$ of the indicated length the resulting real summands in (9), with $`w`$ substituted, are thus independent and centered conditional on the information, each bounded by one in absolute value. The probability their sum exceeds $`\epsilon n`$ is at most $`\exp(-\epsilon^2 n/2)`$ for each fixed $`\epsilon>0`$. Indeed a centered variable in $`[-1,1]`$ has exponential moment at $`t>0`$ at most $`\cosh(t)\le e^{t^2/2}`$ by convexity. If a word gives an inconsistent state description, set any undefined decoder outputs to zero.

For length at most $`N_P`$ there are only $`\exp(o(n))`$ words, so a union bound gives the same vanishing probability for the actual word, allowing also the $`o(1)`$ event of excessive length. As the normalized sum is bounded by one, the upper limit of (9) is at most $`\epsilon`$ for every $`\epsilon>0`$, a contradiction. This proves independence of $`\Phi_C`$ and $`D`$ within almost every marked component.
