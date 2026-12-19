# Prime agreements with a lattice direction

[Overview](README.md)

Use [the hypotheses](README.md#2-hypotheses). For a primitive vector $`u`$ we will prove that either only finitely many primes with $`p\mid a`$ have $`u\in H_p`$, or all but finitely many do. The key step excludes an earlier missed agreement followed by a much later agreement in a long interval of primes.

## 1. Two simultaneous bounds on the flags

Choose a measurable positive basis of $`D`$. Write $`A=10r+10`$ and use dyadic $`T=2^j`$. For almost every sample, for all large $`T`$, the following hold for the primitive vectors whose basis coordinates have absolute value at most $`T^3`$.

* Each such vector belongs modulo $`l`$ to $`U_l`$ for at most $`O_r(\log T)`$ primes $`l\in[T,4T]`$.
* For each prime $`l\ge T^A`$, at most one such direction, identifying opposite signs, belongs to $`H_l`$.

Indeed first work under the flag marginal of Haar law. For a fixed vector the tests in the first assertion are independent with probabilities at most $`1/l`$. The expected number of $`k`$-subsets of successes is at most $`C^k/k!`$ with an absolute constant, so take $`k=\lceil\log T\rceil`$, sum over $`O_r(T^{3r})`$ vectors, and then over the dyadic values of $`T`$. For the second assertion two different directions are linearly independent modulo $`l`$ since some nonzero minor is at most $`2T^6`$ in absolute value. A uniform hyperplane contains both with probability $`O_r(l^{-2})`$. Summing over primes and pairs of directions costs $`O_r(T^{6r-A})`$, again summable. This proves the two assertions by Borel–Cantelli, and the absolute continuity assumption transfers them to our law on each bounded gap window.

We will also use that any two distinct fixed directions in the enumeration by basis coordinates lie together in only finitely many of the $`H_l`$, by the same estimate. For each fixed direction $`u`$ the proportion of primes $`l`$ with $`u\bmod lD\in U_l`$ tends to zero, also within $`[T,(1+\epsilon)T]`$ and any fixed reduced residue class there for fixed $`\epsilon>0`$, by the first bound and the prime number theorem in progressions.


## 2. A missed prime followed by an agreement

Fix $`C>1`$. Work with $`0<s\le C`$, bases whose inverse has operator norm at most $`C`$, and primitive vectors $`u`$ of norm at most $`C`$. Consider the event that for some such $`u`$ there are primes

```math
\begin{array}{ll}
  p\in[T,2T],             &p\mid a,\quad u\notin H_p,\\
  l\in[T^A,\exp T],       &l\mid a,\quad u\in H_l.
\end{array} \tag{5}
```

We prove that this event occurs at most finitely often almost surely. Impose the two good bounds of §1 at this $`T`$, with the constants from that proof.

Let $`Q`$ be the set of primes in $`[3T,4T]`$. For each choice in (5), at least half of $`q\in Q`$ for all sufficiently large $`T`$ have $`u\bmod qD\notin U_q`$. Change variables by (2) of [the overview](README.md#2-hypotheses) using any such $`q`$. Denote the resulting data by primes, so $`h'=(s',a')=(q/p)h`$, and put

```math
u'=p u R_{q/p}\in D'.
```

This is primitive in $`D'`$. At $`p`$ its physical finite coordinate is $`q\lambda(u)`$, a unit there, and the remaining finite coordinates are divisible by $`p`$. At $`q`$ the latter coordinates include a unit by our choice of $`q`$. Everywhere else all coordinate changes are units. Thus the target satisfies

```math
s'\le4C,\quad q\mid a',\quad l\mid a',\quad
\|u'\|\le 4CT,\quad u'\in H'_l,\quad u'\bmod pD'\in U'_p. \tag{6}
```

Two useful properties of the **target** follow from the imposed good bounds. For all its primitive vectors $`v'`$ of norm at most $`4CT`$,
1. at most one direction belongs to $`H'_l`$ for any fixed $`l\in[T^A,\exp T]`$,
2. each belongs modulo $`p_0`$ to $`U'_{p_0}`$ for only $`O_r(\log T)`$ primes $`p_0\in[T,2T]`$.

Indeed $`q v' R_{p/q}`$ lies in $`D`$ by integrality of its finite coordinates. Its basis coefficients are $`O(C^2 T^2)`$, at most $`T^3`$ for large $`T`$. Passing to its primitive part, we preserve the direction and every membership test at primes other than $`p,q`$, since the change of coordinates uses only units there and the original $`v'`$ was primitive. Apply §1, allowing at most two exceptions in the second property.


To bound the measure of the event, sum over $`p`$ and average over $`q\in Q`$, keeping the event with those choices for some $`u,l`$. This bounds the desired measure up to a factor two. After transport each fixed pair $`p,q`$ gives at most one contribution at any target because the change of variables is invertible. By the two target properties each possible $`l`$ in (6) determines at most one candidate direction and then $`O_r(\log T)`$ choices of $`p`$. Thus the bound is at most a constant times

```math
\frac{\log T}{|Q|}
\int_{s'\le4C}
\#\{q\in Q:q\mid a'\}\,
\#\{l\in[T^A,\exp T]\text{ prime}:l\mid a'\}\,d\mu.
```

The prime ranges are disjoint, so Haar independence gives the product of reciprocal sums in this integral times $`4C`$. Those sums are $`O(1/\log T)`$ and $`O(\log T)`$ by the prime number theorem. The bound is $`O_{C,r}((\log T)^2/T)`$, summable over dyadic $`T`$. This proves the assertion. Exhaust by integer $`C`$.

## 3. Propagation and normalization

For Haar almost every $`a`$, for every sufficiently large real $`X`$ there is a prime divisor of $`a`$ in

```math
[X^{2A},\,\exp(X/(4A))].
```

Indeed for each dyadic $`Y`$ test the smaller range $`[(2Y)^{2A},\exp(Y/(4A))]`$. The probability of no prime divisor there is at most the exponential of minus the reciprocal sum on the range. By the prime number theorem and partial summation the sum is at least $`\tfrac12\log Y`$ for large $`Y`$, so the failure probabilities are summable. These ranges suffice for all $`X`$ by taking $`Y\le X<2Y`$.

If a sufficiently large prime $`p\mid a`$ misses $`u`$, meaning $`u\notin H_p`$, every prime divisor of $`a`$ in $`[p^A,\exp(p/2)]`$ also misses $`u`$ by §2, using $`T\le p\le2T`$. Pick a new prime divisor in $`[p^{2A},\exp(p/(4A))]`$ and repeat. The resulting intervals overlap and cover $`[p^A,\infty)`$. This proves the desired finite or cofinite alternative. In particular at most one direction is aligned by §1, since $`a`$ has infinitely many prime divisors.

On this direction $`\lambda(u)/a\in\mathbb A_f`$ almost surely. All entries of $`a`$ are nonzero, and almost surely only finitely many primes have $`p^2\mid a`$. Hence the quotient is integral away from a finite set. Moreover the finite part of (3) of [the overview](README.md#3-the-joint-law) is primitive away from a finite set. Indeed $`u`$ is primitive so its original finite row is primitive everywhere, and division by an integral scalar cannot increase any valuation. This proves the existence and uniqueness of the rational normalization there. It also proves (4), since multiplying the normalized row by $`h`$ on the first coordinate alone returns a positive rational multiple of an ordinary primitive vector, and integrality forces that multiple to be an integer given by the displayed product.


A change by $`q/p`$ preserves the correspondence between rational directions and all agreement tests outside finitely many primes on each direction. Thus the aligned direction, when present, corresponds to the aligned direction after the change. Its primitive representatives correspond up to positive rational scaling. Division by the new displacement cancels the physical scaling, so the normalized $`W`$ is unchanged. These are measurable tests and constructions, using a measurable basis, countably many directions and limits of prime tests.

Finally take the conditional expectation of any bounded measurable function of $`(b,W)`$ given $`h`$. By (2) of [the overview](README.md#2-hypotheses) and invariance of $`(b,W)`$ it agrees almost everywhere with its pullback under each positive rational dilation wherever the input and output finite coordinates are integral. The [one-variable ergodicity argument](../ratio-root/palm.md#2-a-one-variable-ergodicity-argument) makes this conditional expectation constant almost everywhere. Equivalently extend it to all finite adèles by clearing denominators, which is consistent outside a null set by countability, and apply the same result. Using a countable determining family proves the product law claimed there.
