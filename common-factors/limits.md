# Which triples have a common divisor escaping to infinity?

[Main results and proof index](README.md)

## 1. Sampling and the dichotomy

Use any sequence of the [finite problems](README.md). At a given time select finitely many individual returns at different centers, using any rule, allowing a missing value at unused indices. One can also keep a countable enumeration with all unused entries blank. The time law can be uniform or have a uniformly integrable family of densities against uniform time. Extra randomization is allowed.

For each triple record $`d`$ in the one-point compactification of the positive integers and for each pair record its set of displacement primes as a $`0,1`$ sequence. Use separate missing symbols. Pass to any subsequential limit in law of these data, with discrete presence flags. Such limits exist by compactness. Write $`\Pi_{ij}`$ for the limiting prime set of a pair and $`\Pi_{ijk}=\Pi_{ij}\cap\Pi_{ik}\cap\Pi_{jk}`$. All assertions below apply to the present entries.

**Corollary.** Almost surely and simultaneously, each triple has exactly one of the following two properties.

1. The recorded divisor $`d`$ is finite and $`\Pi_{ijk}`$ consists of the primes dividing that integer.
2. The recorded divisor is infinite. For $`U(P)=\sum_{q\le P,\ q\ {\mathrm{prime}}}1/q`$,

```math
|\Pi_{ijk}\cap[1,P]|\sim U(P),\qquad
|(\Pi_{ij}\setminus\Pi_{ijk})\cap[1,P]|=O(U(P)^{9/10}) \tag{1}
```

as $`P\to\infty`$, with the same estimate for the other pairs.

The first case excludes escape even via prime factors moving with the index of the finite problem. For example, if triples are sampled with weight at most a fixed constant times $`X_T^2`$ **in total at each time** and total mass bounded below, the time densities have the required uniform integrability by [the distinct-center estimate](../distinct-tails/README.md). This includes the sampling in which each pair is allowed a bounded total weight of third centers.

## 2. Proof

Finite $`d`$ is an isolated value, so the first claim follows directly from convergence on finite sets of coordinates. For the other case one must first check that escape by powers of fixed primes causes no difficulty. For every positive integer $`m`$,

```math
\Pr\{\exists\text{ individual pair at different centers}:m\mid D\}
  \ll 1/m \tag{2}
```

at uniform time. This follows by counting multiples in $`[1,W]`$ in [comparison §1](comparison.md#1-counting-prime-factors-on-one-pair), summing over speed pairs and restoring $`T^2`$. Thus for fixed $`P_0`$ the probability that a triple has $`d>H`$ but no prime factor above $`P_0`$ tends to zero uniformly as $`H\to\infty`$. Otherwise one of the finitely many prime powers in its factorization at primes through $`P_0`$ must exceed $`H^{1/\pi(P_0)}`$ for $`P_0\ge2`$.

Apply [Theorem 1](README.md#1-the-estimates) to any finite run of dyadic blocks with parameters $`2^j`$, $`j_0\le j\le j_1`$. For the condition $`d>H`$, use the previous argument with $`P_0=\exp(\exp(16\cdot2^{j_1}))`$. The failure probability at uniform time is $`O(2^{-j_0/4})+o_{H\to\infty}(1)`$. All events using the threshold $`d>H`$ and these finite blocks are cylinder events for any specified triple. Pass to the sampling laws by uniform integrability, then to the limit in law, and then let $`H`$ tend to infinity. The resulting bound tends to zero with $`j_0`$, uniformly in $`j_1`$. Send $`j_1`$ to infinity. Almost surely on $`d=\infty`$ the bounds in Theorem 1 hold at every sufficiently large dyadic parameter. Summing the differences, including a whole last block for a possible partial block, proves the second estimate in (1).

For the asymptotic at all $`P`$, the pair count itself has the reciprocal-prime asymptotic when $`d=\infty`$. Indeed choose cutoffs $`P_j`$ with $`U(P_j)=j^2+o(1)`$. For fixed $`j`$, once $`H>P_j^4`$ the displacement range $`W`$ for each pair of a triple with $`d>H`$ exceeds $`P_j^4`$. The variance calculation in [comparison §1](comparison.md#1-counting-prime-factors-on-one-pair) gives uniform-time probability $`O(j^{-8/5})`$ of any such pair deviating by more than $`j^{9/5}`$ from $`U(P_j)`$. The same finite-run argument applies, since these bounds are summable. Interpolation between consecutive cutoffs by monotonicity proves the claim. Subtract the second estimate of (1) and take a countable intersection over the indices.

## 3. Closure of the triples on overlap

Call three different centers collinear in the sampled data if their recorded $`d`$ is infinite. This defines lines in the precise sense that if $`a,b,c`$ and $`a,b,f`$ are collinear, all triples of $`a,b,c,f`$ are collinear. Indeed both triples share all but $`O(U(P)^{9/10})`$ of the primes of $`\Pi_{ab}`$ through $`P`$. Outside finitely many common primes of these two triples, $`c,f`$ also agree at those primes.

To justify the last assertion in the limit, at a finite stage use the selection rule of [projection §2](projection.md#2-the-choice-at-a-prime) with distinguished centers $`a,b`$. If both triples agree and $`c,f`$ do not, two distinct centers have divisible returns at that prime. The probability at uniform time of any such exception at a prime above $`Q`$ is $`O(\sum_{p>Q}p^{-2})`$. Pass to the limit using finite ranges of primes as before. The new triple intersections are now infinite and the corollary gives their collinearity.

Thus two centers determine a unique maximal set containing them in which every triple is collinear. This set may consist of just those two centers. The assertion is about the arithmetic incidence relation defined here and makes no claim that the finite centers lie in a prescribed rational progression.
