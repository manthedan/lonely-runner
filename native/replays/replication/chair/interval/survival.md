# Existence persists beyond the loss of a typical lift

This is a second draft about the [same setup W1](blueprint.md). The high-order tail here may have arbitrary exponents and heights. We construct a distribution for sampling k rather than lower-bounding the uniform fraction by a constant. See [examples C1–8](copies.md) for the need to distinguish these tasks.

## S. Almost every base in a window admits a strict lift

**S1.** Assume $`s\le 1/N,\ M=N\sqrt s\to\infty`$, and either of the following two conditions for some fixed c.
* $`0<c<1/\sqrt8`$ and $`m\le M\exp(c\sqrt{\log M\log\log M})`$.
* Every order b has at most r distinct prime factors for fixed $`r\ge1,\ 0<c<1/(2r-1)`$, and $`m\le M^{1+c}`$.

Then except for a set of normalized length $`o(1)`$ in I, at least one of the Q lifts clears all m added speeds **strictly**. In both cases any exterior W clearing on a fixed positive fraction of I gives a strictly clear time upstairs for the whole race. This includes $`m\le N^{1-\epsilon}`$ for prime powers and $`m\le N^{2/3-\epsilon}`$ for two prime factors at $`s\asymp1/N`$, for fixed $`\epsilon>0`$ in the nontrivial ranges. We do not claim sharpness of these sufficient conditions.

**S2.** In the corresponding bound for m replace c by a slightly larger fixed $`c'`$ still in range and call the resulting bound T. Thus $`m\log^2 T=o(T)`$ and $`T=o(M^2)`$, hence $`T=o(N)`$. Put $`\Lambda=T/M^2`$ and $`B=1/(8\Lambda)`$. Fix x. We first handle rows with $`H=\max(b,Nsa)\le T`$. For each contact $`|ax-j|\le b/N`$ the forbidden congruence is $`ak+j=0\bmod b`$. At orders $`b<B`$ all such contacts share the same reduced fraction $`j/a=c_0/d_0`$, by the determinant bound $`2Tb/M^2`$ with b replaced by the larger order. Choose, for each such b, one of its primes. On these primes forbid $`d_0 k+c_0=0\bmod p`$ once, even if chosen several times. The initial product law $`\nu`$ chooses all prime-power coordinates of k uniformly subject to these restrictions. It already passes the orders below B among the handled rows.

**S3.** For any fixed $`B\le b\le T`$ there are $`O(\Lambda b)`$ contact directions. If $`d_0'\mid b`$ and k has been fixed modulo $`d_0'`$, at most $`O(1+\Lambda b/d_0')`$ directions are compatible with those digits. Indeed the vectors $`(aNs/T,N(j-ax)/b)`$ have bounded norm. For two distinct compatible directions $`aj'-a'j`$ is a nonzero multiple of $`d_0'`$. Angular separation gives the bound, including the first assertion with $`d_0'=1`$. Keep at most one congruence per direction and b. This geometry uses the same x for every contact.

**S4.** Reveal the coordinates modulo the full prime powers in Q, in increasing prime order. We use a cutoff y below. At primes $`p\le y`$ use $`\nu`$ unchanged. At $`p>y`$ let $`R_p`$ be the conditional $`\nu_p`$ probability of hitting any retained congruence with largest prime p, given the actual prefix. If $`R_p\le1/\log T`$, sample from $`\nu_p`$ conditioned on passing these congruences. Otherwise sample from $`\nu_p`$ unchanged and count a possible failure. The resulting law is denoted $`\mu_x`$. For any product of prime powers d dividing Q, a specific class modulo d, conditional on history prior to its first prime, has probability at most

```math
\frac{1}{d}\frac{d}{\varphi(d)}(1-1/\log T)^{-\omega(d)}. \tag{4}
```

This follows by bounding each prescribed coordinate given all earlier ones, integrating over the intervening ones. Only S2 restrictions and the conditional choices at its own primes can cost factors. For d with $`O(\log T)`$ distinct primes the last factor is bounded.

**S5. Arbitrarily large orders and frequencies.** Ignore rows $`H>T`$ while constructing the law. If $`b>T`$, take d to be the shortest suffix product of full b-prime powers in reveal order reaching T. Then $`\omega(d)\le 1+\log_2 T`$, and $`d/\varphi(d)\ll\log T`$ (even $`\prod_{i=1}^l (1+1/i)=l+1`$ suffices). Conditional on the earlier coordinates, the phases form a d-point equally spaced grid because $`(a,b)=1`$. Thus by (4) the cost is $`O(\log T(2/N+1/T))`$, whatever the remaining prime exponents. If $`b\le T`$, integrate in x. The average number of j with $`|ax-j|\le b/N`$ is $`O((as+1)b/(Nas))`$ by interval lengths. Each pays $`O(\log T/b)`$ by (4) even though the law changes with x. As $`Nsa>T`$, the total of these two errors over m rows is $`o(1)`$. This justifies ignoring unbounded heights in the main calculation.

## Unbounded number of primes

**S6.** Write $`S=\sqrt{\log M\log\log M}`$. Set $`y=\exp(\beta S)`$ with $`2c'<\beta<1/(4c')`$. The y-smooth b (all primes at most y) among the retained rows have union cost at most

```math
O(\Lambda\log T)\#\{b\le T:P^+(b)\le y\}=o(1)
```

under $`\mu_x`$, using S3 and (4). To see the count, take $`\delta=\log\log M/(2\beta S)`$. It is at most $`T^{1-\delta}\prod_{p\le y}(1-p^{\delta-1})^{-1}`$. The log of the product is $`o(S)`$: split at $`\log p=1/\delta`$, using E2 below that split, then sum over blocks $`j<\delta\log p\le j+1`$. Each block contributes $`O(e^{j+1}/j)`$ by partial summation of the prime count, and $`y^\delta=\sqrt{\log M}`$. Higher powers contribute $`O(1)`$. Now $`\log(\Lambda T)=2c'S`$ and $`\delta\log T\sim S/(2\beta)`$.

**S7.** For $`p>y`$, bound $`R_p`$ by summing over retained congruences of modulus $`p^e d`$, with $`P^+(d)<p`$ (including $`d=1`$). Each term is at most $`2p^{-e}`$ times the indicator of matching the already exposed class mod d. At each modulus there are at most $`C\Lambda T`$ terms by S3. Expand the j-th power for a fixed positive integer j. The simultaneous matches for $`d_1,\ldots,d_j`$ have probability zero if inconsistent, otherwise at most $`O_j(1/\varphi([d_1,\ldots,d_j]))`$ by (4), since their least common multiple is at most $`T^j`$. Hence

```math
\mathbb E_{\mu_x} R_p^j \ll_j
(\Lambda T/p)^j \prod_{q<p,\ q\ {\mathrm{prime}}}\left(1+
  \sum_{a\ge1}\frac{(a+1)^j-a^j}{\varphi(q^a)}\right)
  \ll_j (\Lambda T/p)^j(\log p)^{C_j}.
```

Here the product extends the finite d sum after the bound has been applied. The positive-power sum at q is $`O_j(1/q)`$. By Markov and summation through T, failure costs at most $`(\log T)^{O_j(1)}(\Lambda T)^j y^{1-j}=o(1)`$ by taking j large enough. This finishes the unrestricted-order case.

## Bounded number of primes

**S8.** Let $`T=M^{1+c'}`$ and take $`y=M^\eta`$ with $`0<r\eta<1-c'`$. Smooth orders up to T using at most r primes number $`O_r(y^r(1+\log T)^r)`$ by enumeration, so S3 and (4) again make their cost $`o(1)`$. For the larger primes we refine the moment expansion, grouping by the already matched part. Constants may now depend on r and the fixed moment j.

**S9.** Expand as in S7, adding one congruence at a time to a tuple of compatible classes on the earlier prime coordinates. Let l be the least common multiple of the d's already in the tuple (initially 1). Their common target mod l is fixed. For a next $`b=p^e d`$, write $`d_0'=(d,l)`$, $`d_1=d/d_0'`$, so the enlarged least common multiple is $`l d_1`$, also when d and l share powers to different depths. At most $`O(1+\Lambda p^e d)`$ directions could be present, and by compatibility at most $`O(1+\Lambda p^e d_1)`$ can continue this specific tuple by S3. The factor due to increasing the least common multiple in the bound $`1/l`$ is exactly $`1/d_1`$. We use (4) only once at the end of each j-tuple, replacing its right side by $`O_{j,r}(1/l_{\mathrm{final}})`$ as $`\omega(l_{\mathrm{final}})\le jr`$. This avoids any assumption of independence after earlier matches.

**S10.** For the sum over all continuations, there are at most $`(1+\log_2 T)^{jr}`$ choices for $`d_0'\mid l`$ and $`O(\log T)`$ for e. Holding these fixed, the new contribution to the expansion is bounded by

```math
\sum_{d_1}\frac{C(1+\Lambda p^e d_1)}{p^e d_1}
  \ll_{j,r} (\log T)^{O_{j,r}(1)}
  \left(\frac1p+\Lambda\min\{T/p,p^{r-1}\}\right).
```

Indeed $`d_1\le T/p`$, supported on at most $`r-1`$ smaller primes with exponents $`\le\log_2 T`$. The sum of reciprocals is at most $`1+\log T`$. For $`p>y`$ the parenthesis is bounded by

```math
M^{-\eta}+\Lambda T^{1-1/r}
  =M^{-\eta}+M^{((2r-1)c'-1)/r}.
```

This is a fixed power saving. Raise the continuation bound including the polylogarithmic choices to the j-th power, using the uniformity for every earlier tuple. Markov at $`1/\log T`$ and summation over at most T primes finish the argument for sufficiently large fixed j.

**S11.** Except with $`o(1)`$ probability for x uniform on I and $`k\sim\mu_x`$, no handled constraint fails and no omitted row hits. Any x without a lift has conditional failure probability one. This proves S1. The CRT law need not be uniform on good lifts. No comparison of its full density with uniform is used.

**S12. Credit and boundary.** The method of changing the distribution one prime at a time is inspired by the distortion method for covering systems, in particular [Klein, Koukoulopoulos and Lemieux, Theorem 3 and Lemmas 3.2–3.3](https://dms.umontreal.ca/~koukoulo/documents/publications/covering-systems.pdf#page=3). Their Theorem 3 concerns the minimum modulus at bounded multiplicity. Applying that theorem alone would not handle the high-speed tail or the repeated compulsory small orders. S3 and S9 use the two-dimensional contact geometry to bound multiplicity *after* fixing arbitrary earlier digits. No covering theorem is required as a black box. S1 is a sufficient result. The examples for W3 show why a positive *fraction* is harder but give no failure of existence. A real counterexample to replacing almost every x by every x appears in C10.
