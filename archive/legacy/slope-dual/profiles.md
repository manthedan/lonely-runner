# Prime factors on the two marginals

[Main results and proof index](README.md)

Continue with the [displacement and dual integer](geometry.md). The following conditions cost arbitrarily little in the limits of Theorem 2. We use $`q`$ sufficiently large, then $`N`$ sufficiently large depending on $`q`$. All logarithms are natural.

## 1. Parameters and profile

Take the constants

```math
\xi=\alpha/100,\qquad
\eta=\eta_0/(1+\log q),\qquad
Z=X^\eta,\quad L=\log Z,\quad Y=(\log X)^{10}.
```

Choose $`\eta_0>0`$ sufficiently small in terms of $`\xi`$. For a sufficiently large fixed $`W_0`$ use bins

```math
\mathcal P_i=\{p:L e^{-i}<\log p\le L e^{1-i}\},
  \quad 1\le i\le m=\lfloor\log(L/W_0)\rfloor.
```

Letters $`p`$ in these sets denote primes. Let $`m_0`$ be the largest index with $`L e^{-m_0}\ge\log Y`$. Thus $`m_0/m\to1`$ for fixed $`q`$. Write $`\omega_{\mathcal A}(a)`$ for the number of distinct primes of $`\mathcal A`$ dividing $`|a|`$, for $`a\ne0`$. In a prefix count include bins $`1`$ through $`t`$ in this order.

For each of $`D,|\ell|`$ we require the following.

```math
\begin{aligned}
  \prod_{p\le Z,\ p\mid a}p&\le X^\xi,\\
  \omega_{\mathcal P_1\cup\cdots\cup\mathcal P_t}(a)
  &\ge .94t-B_q\qquad(1\le t\le m_0).
\end{aligned} \tag{1}
```

Here $`B_q=C_1(1+\log q)`$ with a sufficiently large fixed $`C_1`$. We also require for $`|\ell|`$ that in every interval of at most $`R_0`$ consecutive bins in this prefix the count is at most

```math
.03t+B_q. \tag{2}
```

Use a fixed $`R_0`$ large enough to include every collection of bins meeting $`(T^{1/2},T^{100s}]`$ for any $`T>1`$. Such a constant exists by the geometric bin widths in the logarithm.

On $`D`$ require in addition

```math
\begin{gathered}
p^2\nmid D\quad(p>P_0),\qquad \nu_p(D)\le B_0\quad\text{for all }p,\\
\omega_{\{p>Z\}}(D)\le B_0(1+\log(1+\log q)).
\end{gathered} \tag{3}
```

Here $`P_0,B_0`$ are large constants depending on the permitted error. We may enlarge $`W_0`$ to ensure $`\exp W_0>P_0`$.

## 2. Integer estimates

Consider a uniform integer $`1\le a\le F`$, where $`F\ge X^{.8}`$. For (3) take also $`F\le C X`$. The probability of divisibility by any positive integer $`l`$ is at most $`1/l`$. Consequently

```math
\mathbb E\exp\left(\sum_{p\le Z,\ p\mid a}\frac{\log p}{\log Z}\right)
  \le\prod_{p\le Z}\left(1+\frac{p^{1/\log Z}-1}{p}\right)\ll1,
```

by expansion with nonnegative coefficients and the [elementary prime estimates](../grid-pairs/entropy.md#elementary-prime-estimates-and-fourier-decay). This gives the first part of (1) at exceptional probability $`O(q^{-10})`$ by the choice of $`\eta_0`$. The prime powers in (3) cost at most $`\sum_{p>P_0}p^{-2}+\sum_{p\le P_0}p^{-1-B_0}`$. The expected count above $`Z`$ there is at most $`\sum_{Z<p\le C X}1/p\ll1+\log(1+\log q)`$, so large fixed $`B_0`$ suffices.

For the lower profile, after the small-product restriction in (1), a specified support $`T`$ among the primes through $`Z`$ has probability at most

```math
C_2\prod_{p\in T}\frac1p
\prod_{\substack{p\le Z\\p\notin T}}(1-1/p).
```

Indeed divide by the product of $`T`$ and use the [elementary upper sieve](../grid-witness/sieve.md#2-proof-of-the-sieve-bound) on the remaining interval, of length at least $`X^{.8-\xi}/2`$. The sieve only needs the excluded primes at most the interval length to power $`1/100`$. Thus one may bound the exceptional events by the law of independent Bernoulli variables of means $`1/p`$, up to a fixed factor. The sum of the means through bin $`t`$ is $`t+O(1)`$ by the prime estimates. For sufficiently small fixed $`u>0`$, using the exponential moment at $`-u`$ bounds the probability of falling below $`.94t-B_q`$ by

```math
\ll \exp(-u B_q-c_2 t)
```

for a fixed $`c_2>0`$, since $`1-e^{-u}>.94u`$. Summation over $`t`$ costs $`O(q^{-10})`$ by the choice of $`C_1`$. The positive exponential moment at one for a block of at most $`R_0`$ bins is $`O_{R_0}(1)`$ by the same product estimate. Summing the corresponding upper tails at $`.03t+B_q`$ over the possible last bins $`t`$ and block lengths proves (2), with the same error. The constants in the error estimates may depend on the dimension and the fixed geometric parameters.

## 3. Using the two marginals

For $`D`$ use $`F=\lfloor2H\rfloor`$ in §2 and the [counting of lifts](geometry.md#3-displacements-and-common-lifts). The discarded mass from (3) can be made arbitrarily small, and that from (1) tends to zero in the prescribed limits.

For $`\ell`$ we can simultaneously require (1) and (2) for **all** nonzero dual vectors of $`\mathcal L(t)^*`$ of length at most $`c_0\delta`$. Such a vector has

```math
0<|\ell|\le c_0 qN,\qquad
\|B^{-\top}(u-\ell b^\top t)\|\le c_0
```

for large $`N`$, since $`B`$ shrinks. At any one nonzero $`\ell`$ the probability of the latter event for some $`u\in\mathbb Z^d`$ is $`O_{c_0}(1/N)`$. To see this take a nonnegative Schwartz majorant of the ball with compactly supported Fourier transform. Sum the majorant over $`u`$ and integrate over time. By Poisson summation only terms indexed by $`j`$ with $`b j=0`$ and $`\|Bj\|`$ bounded survive. The kernel hypothesis leaves just the zero term, of size $`O_{c_0}(\det B)`$.

Now use $`F=\lceil c_0 qN\rceil`$ in §2, admissible since $`X=N^{\mu-1+o(1)}`$ with $`\mu\le2`$. A union bound over exceptional integers costs $`O(q^{-9})`$ in probability. Even multiplying by $`q^2K^2`$ for the capped pair mass gives a negligible error. This argument uses only the unconditional probability for one vertical integer. In particular it does not condition the law of its prime factors on either sparse hit.
