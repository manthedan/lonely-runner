# Why continuity under small changes of the phases is insufficient

[Results and proof index](README.md)

The phase tests used above include functions that correlate with sparse winners under weaker relation hypotheses. It remains open here whether actual index colors can induce such tests in the limit.

Use one horizontal step $`g=1`$, scale $`L=N`$, and one offset $`h=N^2`$. This is allowed in [Progressions, Bases §1](../progressions/bases.md#1-presentations). A nonzero relation $`j+h k=0`$ requires $`|j|/N\ge N`$. The phase torus in [Observations §3](observations.md#3-tests-on-the-phase-torus) at level one has curve $`P(t)=(t,N^2 t)`$ and distance

```math
D((x,y),(x',y'))=N^2\|x-x'\|+N\|y-y'\|.
```

Every $`[0,1]`$-valued function $`f_N`$ on the time circle with Lipschitz constant $`C N^3`$ is the restriction of a uniformly Lipschitz function on this torus in the indicated distance. Indeed if $`D(P(t),P(s))<1/2`$, then $`N^2\|t-s\|<1/2`$, so $`D(P(t),P(s))\ge N^3\|t-s\|`$. Otherwise use boundedness. With $`C'=\max(2,C)`$, an extension is the infimum over $`t`$ of $`f_N(t)+C'D(\cdot,P(t))`$, clipped to $`[0,1]`$. Thus all these tests satisfy Observations (2).

Here are sparse lists with positively correlated tests of this kind. Take odd primes $`p\to\infty`$, $`N=10p`$ and

```math
W=\{D_0+2pj+(j^2\bmod p):0\le j<p\},\qquad N^2\le D_0<2N^2.
```

This is a Sidon set. An equality of two sums gives equality of the sums of the $`j`$'s and of the sums of the residues separately, by using radix $`2p`$. Over $`\mathbb F_p`$ equality of sums and sums of squares determines an unordered pair. Consequently the energy is $`O(p^2)`$ and the list is progression-sparse by Cauchy–Schwarz. Any subset of size $`\gg N`$ in a progression of fixed rank and volume $`O(N)`$ has a sumset of size $`O(N)`$, hence energy $`\gg N^3`$.

Take internal winners and error radius one, with count $`A`$ and mean $`M`$. Choose the integer $`D_0`$ to ensure $`1/20\le M\le1/5`$ for all large $`p`$. In fact every numerator coprime to its label is retained. For each $`j`$, averaging $`D_0`$ over the indicated interval of integers, the mean fraction of numerators lost to noncoprimality is at most

```math
\sum_{2\le n\le3N^2} \frac1n\left(\frac1n+\frac1{N^2}\right)
  \le \pi^2/6-1+o(1)
```

by a union bound over possible common divisors. The upper bound on $`M`$ follows from the raw mass $`2p/N`$.

Let $`f_N`$ be the convolution of $`\mathbf1_{A\ge1}`$ with uniform probability on $`[-1/(100N^3),1/(100N^3)]`$. Its Lipschitz constant is at most $`100N^3`$. For each retained arc $`f_N=1`$ away from the two endpoints by at least $`1/(100N^3)`$, losing at most $`3/100`$ of that arc since $`v\le3N^2`$. Thus

```math
\mathbb E[(A-M)f_N]\ge (0.97-M)M>0.03.
```

This contradicts the extension of the [torus-test conclusion](quadratic.md#1-statement) to the separate relation assumption of Progressions, even for a single step and a single offset. It says nothing about whether these particular tests can arise from joint limits of deterministic index colors. Any proof for the original assumption using this phase description would need a property of color tests beyond the modulus of continuity in Observations (2).
