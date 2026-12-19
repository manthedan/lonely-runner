# Several valuation ranges and a slow observation

[Main results and proof index](README.md)

The separation argument allows lower parts at several scales or primes. It also permits two kinds of extra information. In the finite application these correspond to slower speeds and to labels measurable from a common time projection.

## 1. The process statement

Work under the assumptions of [Theorem 2](README.md#2-the-process-theorem) on the model of marked processes, the joint real shifts and rational dilations and the marginal Poisson process $`Z`$. In place of the one process $`Y`$ use a finite ordered family $`Y_1,\ldots,Y_k`$. Allow also another marked process $`F`$ and a standard Borel random variable $`J`$, with $`J`$ fixed under all real shifts and transforming by measurable maps under rational dilation. All statements regarding the joint shifts and dilations include $`F,J`$.

* Assume $`Z`$ is independent of $`F`$ in their marginal law.
* For each $`i`$ use a prime $`p_i`$ and a label $`u_i`$ giving the common-coordinate property $`\lambda_i=a_{p_i}/u_i`$ on $`Y_i`$ as in Theorem 2. Suppose the law of

```math
(Y_i,Y_{i+1},\ldots,Y_k,F,Z)
```

is invariant under the shear of $`Y_i`$ alone at $`p_i`$. There is no requirement here involving $`J`$ or the earlier processes.

**Theorem 3.** The process $`Z`$ is independent of the entire tuple $`(Y_1,\ldots,Y_k,F,J)`$.

One may omit any of $`J,F`$, and use $`k=0`$. A countable collection of lower processes is also allowed if every finite subcollection can be ordered as above, by exhaustion.

## 2. Information rates

The proof of [absolute continuity](absolute.md) applies with a change to its information bound. Observe $`J`$, a finite window of $`F`$ of the same kind as the green mark window, and one window of each $`Y_i`$ with centered $`\lambda_i`$ ball as in [the entropy argument](information.md), writing $`\nu_i`$ for its mean number of points per unit of time. Retain the green observation. Use all times in these windows and write $`\xi`$ for the resulting tuple. As before, for a prime $`q`$ away from the finitely many $`p_i`$, $`\Psi_q`$ restricts each process to the $`q`$-multiple of its window and scales by $`1/q`$. On $`J`$ use its dilation action by $`1/q`$. The scaling and shift identities, including (10), still hold.

In the rare test (11) permit arbitrary finite tests of $`J`$. Keep the red symbol $`W`$. For each of the other processes **including** every $`Y_i`$, use a unit-interval symbol constructed as for the green points in §2 of the absolute continuity proof. Denote the symbols for the $`Y_i`$ by $`C_i`$ and the combined symbol for the green points and $`F`$ by $`C_0`$. The count and flags use their respective observation windows. In each $`q`$-flag store the answers for all the fixed mark tests of that process on the divided mark. The rounded tests now use the integer-bin midpoints for every observed process and use $`J`$ exactly.

All these symbols have entropy $`O_h(1+L)`$ without a Poisson assumption on $`Y_i`$ or $`F`$. Indeed the point count has finite mean, hence finite entropy. For the ordered symbols given the count compare with a reference code of independent flags with probability $`1/q`$ per point, and a uniform choice from a fixed finite alphabet on success. The expected negative logarithm bounds the entropy. The mean number of flags at $`q`$ equals the mean number of points divided by $`q`$, by dilation. Summing again gives the claimed bound.

For symbols $`A,D`$ of finite entropy use

```math
\mathcal M(A,D)=h(A)+h(D)-h(A,D),
```

the mutual information rate. It is the limit of the finite-word mutual informations divided by word length. For $`1\le i\le k`$ put $`D_i=(C_{i+1},\ldots,C_k,C_0)`$ and put $`D_0=(C_1,\ldots,C_k,C_0)`$. By the chain rule and nonnegativity,

```math
\mathcal M(W,D_{i-1})
  \le \mathcal M(W,D_i)+ \mathcal M((W,D_i),C_i).
```

The last term is at most

```math
\frac{H(W)+H(D_i)}{m_i}+\nu_i\log m_i,\qquad m_i=p_i^{j_i}.
```

To see this, take the $`m_i`$ translates for $`Y_i`$ as in [the entropy estimate (4)](information.md#1-entropy-across-translates), carrying $`C_i`$ to each of them. The common symbol $`(W,D_i)`$ has the same joint law with each translate. Apply the sum-of-information inequality of §2 there to words of this common symbol and the translated words. Divide by $`m_i`$ and the word length and take limits. The deficit estimate (4) extends to a countable finite-entropy partition by truncation, since the change of rate under truncation is bounded by the one-symbol conditional entropy lost.

Since $`Z,F`$ are independent in their marginal law and the two colors of $`Z`$ are independent, $`\mathcal M(W,C_0)=0`$. Moreover, writing $`D_0^\infty`$ for the full sequence of translates,

```math
I(W;D_0^\infty,J)\le \mathcal M(W,D_0).
```

Indeed first keep a finite block of translates of $`D_0`$ and a finite partition of $`J`$. By independence of successive $`W`$, the single-symbol information is bounded by the word mutual information per step as in (5). The fixed block changes the word rates only by bounded ends. The extra partition of $`J`$ costs zero in the rates since its translates agree. Then exhaust both the observations.

Choose each $`m_i`$ between $`L`$ and $`p_i L`$. Thus

```math
\limsup_{L\to\infty} T^{-1} I(W;D_0^\infty,J)
  \le \sum_i \nu_i.
```

This is exactly the replacement for (12). The two score estimates (13), (14) hold with the same proofs. All rounded times differ from the corresponding exact times by at most $`1/q`$ after scaling, and real shifts do not change $`J`$. The red counts in successive time units remain independent under the marginal law. The reference-product argument now gives absolute continuity for this $`\xi`$. The remainder of [the independence proof](independence.md) goes through, including shift continuity by bounded cylinder approximation with arbitrary $`J`$ tests. In removing the colors use independence of the coloring variables from the entire original coupling. This proves Theorem 3.

## 3. A finite extension

Retain the hypotheses on $`H`$ and the scale $`B`$ in [Theorem 1](README.md#1-a-finite-consequence), including (2). Let the rest of the list be a disjoint union of

```math
S,\ A,\ L_1,\ldots,L_k
```

with total size including $`H`$ at most $`N`$. Require the following.

1. $`\sup_{v\in S} v/B\to0`$. All other lists are tight in $`v/B`$ as in that theorem.
2. All $`w\in A`$ have $`G/\gcd(G,w)`$ dividing a **common** $`D_N=N^{o(1)}`$.
3. For each $`i`$ use (1) at a fixed prime $`p_i`$ with $`L=L_i`$ and with the higher list in (1) replaced by $`H\cup A\cup\bigcup_{j>i}L_j`$. The primes need not be distinct.

Then (3) holds with $`L=S\cup A\cup\bigcup_i L_i`$. Conditions on empty lists are vacuous.

First replace $`G`$ by $`G'=G/\gcd(G,D_N)`$, so $`G'`$ divides every $`w\in A`$. The denominator condition (2) persists since the previous denominator divides the new one times $`\gcd(G,D_N)`$. Take joint limits on the tight lists as in [the arithmetic argument](arithmetic.md), denoting the process on $`A`$ by $`F`$. Use the integral tag for each lower process at its own prime. For the shear at $`p_i`$ only the indicated marginal of the finite lists matters. The finite translation at that prime acts trivially in the limit on the higher lists by (1).

To see independence of $`F,Z`$, at fixed level $`M=d^2`$ use the [conditional Poisson law](../poisson-rows/levels.md#1-the-level) for $`H`$ with $`G'`$. At every $`w\in A`$ the root tests (18) are measurable from $`G'T\bmod M`$ since changing $`T`$ by $`M/G'`$ shifts the numerator by an integer multiple of $`M`$. The law for $`H`$ conditions on $`H'T\bmod M`$ for a divisor $`H'`$ of $`G'`$, which gives at least this information. Thus each void event of a finite union of cells for $`H`$ factors up to $`o(1)`$ against any bounded test of a finite observation on $`A`$. Take common levels, then use the same inclusion-exclusion and time subdivision as in [the proof of the marked law](arithmetic.md#2-poisson-law-of-the-higher-process). This proves the independence in the joint limit.

For the slow list $`S`$ include a random variable $`J_N`$ recording its ordinary miss indicator at the compact quotient sample after every positive rational dilation. It takes values in the compact countable product of binary spaces and dilations act by permuting the coordinates. Pass jointly to a subsequential limit $`J`$. On the coordinate for dilation $`r`$ a real shift of the original process by $`h`$ changes the indicator with probability at most

```math
\frac{2|rh|}{NB}\sum_{v\in S}v=o(1)
```

by the lengths of the translated symmetric differences. Hence the joint law is invariant under real shifts leaving $`J`$ fixed. Theorem 3 applies, and the undilated coordinate of $`J`$ gives the required slow miss event. The same limiting argument as for (3) finishes the proof.

The conclusion also allows $`o(N)`$ exceptional speeds in any hypothesis since their hit probability is $`o(1)`$ and even the sum of lengths at elected centers changes by at most $`2/N`$ per speed added or removed. One may use countably many lower parts if each fixed finite collection admits the required ordering after discarding the other parts, and the total number discarded divided by $`N`$ tends uniformly to zero as the collection increases. Apply the finite result before taking this last limit.
