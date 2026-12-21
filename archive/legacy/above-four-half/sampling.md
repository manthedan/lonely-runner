# Estimates from shifted sampling

[Main results and proof index](README.md)

Take the selection array and constants from the [main theorem](README.md).

## 1. Two counts of multiples

Put $`n=\lfloor C/s\rfloor`$ and $`c(s)=\min(n,\lfloor sn/(1-s)\rfloor)`$ for $`0<s<1`$. Then

```math
\text{for all but }o(N)\text{ indices }1\le j<N,\quad
mj\in A_N\text{ for some }1\le m\le c(j/N). \tag{1}
```

This is the [shifted sampling theorem](../rough-grid/transfer.md#1-the-test) with shift one, taking the progression cutoff tending to infinity sufficiently slowly, summing over its classes and exhausting $`(0,1)`$ as in [the height-four argument](../wider-grid/README.md#1-a-finite-family-of-multiples). Indeed at $`s=j/N`$ take $`t`$ just below $`(1-s)/n`$, so $`0<mt<1-s`$ for $`1\le m\le n`$ and only the zero integer offset is possible. We have $`4\le c(s)\le8`$ off $`s=1/2`$ by $`C-s<sn\le C`$ below $`s=1/2`$, and $`c(s)=n`$ above it. In particular $`c(s)=4`$ for $`s<1/10`$.

The point $`s=1/2`$ gives $`c(s)=9`$, also supported on the four small primes below. Discard this isolated case in all counts below, at a cost $`o(N)`$. First take $`1/48<u<1`$. For every $`d\ge1`$ with $`du<1`$ supported on primes $`2,3,5,7`$ form the set $`\{d,2d,\ldots,c(du)d\}`$. Let $`b(u)`$ be the minimum number of elements meeting all these sets. We use

```math
\frac8{35}\int_{1/48}^1 b(u)\,du
  =\frac{735334211}{1991578050}
  >\delta,\qquad \delta=\frac{369}{1000}. \tag{2}
```

For $`j\le2N`$ coprime to six, define

```math
W_j=\frac1N\#\{w\in A_N:\gcd(w,j)=1\},\qquad
\phi_j=\frac{\varphi(j)}j,\qquad
H_P(j)=\prod_{\substack{p\mid j\\p\le P}}(1-1/p).
```

For any fixed $`P\ge293`$ the [argument for sieved multiples](../wider-grid/README.md#2-the-mass-lost-by-avoiding-a-prime) gives uniformly in these $`j`$

```math
W_j\le R-\delta+\lambda_e\delta H_P(j)+o(1),\qquad
e=1_{\{5\mid j\}}+1_{\{7\mid j\}},\quad
\lambda_0=\lambda_1=1,\quad\lambda_2=7/6. \tag{3}
```

Indeed the proof uses just (1), (2) and the support of all $`m\le c(s)`$ on the four small primes. Group indices as $`p r d`$ with $`r`$ coprime to 210 and to every larger prime being sieved, taking $`u=pr/N`$. The labels counted after dividing by $`p`$ have part prime to 210 equal to $`r`$. Thus they are distinct between groups, yielding the lower bound $`\delta/p`$ times the density of this further sieve for selected multiples of $`p`$ that avoid the larger primes. Sum these bounds on the primes up to $`P`$ dividing $`j`$, omitting seven when both five and seven occur. All larger primes used in each further sieve then exceed seven. The counts are disjoint and the sum telescopes to $`\delta(1-\lambda_e H_P(j))`$.

For a second count, on $`1/96<u<1`$ use $`d\ge1`$ supported on two and three with $`du<1`$, and now form the sets $`\{d,2d,3d,4d\}`$. Write $`b_0(u)`$ for the corresponding minimum. We use

```math
\frac13\int_{1/96}^1 b_0(u)\,du=\frac{3935}{7776}>\frac12.
```

For each fixed $`0<y\le1/10`$, uniformly over $`j\le2N`$ coprime to six, this gives

```math
\frac1N\#\{w\in A_N:w\le4yN,\ \gcd(w,j)=1\}
  \ge \frac y2\phi_j-o(1). \tag{4}
```

Indeed use positive integers $`r`$ coprime to $`6j`$ with $`u=r/(yN)`$ in this interval. Apply (1) at indices $`rd<yN`$, so $`c(rd/N)=4`$. Discarding at most $`o(N)`$ choices of $`r`$ handles all exceptions, since there are boundedly many $`d`$. For each remaining $`r`$ we count at least $`b_0(u)`$ selected labels $`mrd`$ with $`m\le4`$, necessarily coprime to $`j`$ and distinct between groups. On each fixed interval of $`u`$, the count of admissible $`r`$ is its length times $`yN\phi_j/3`$ up to $`O(\sqrt N)`$, by inclusion-exclusion over the divisors of $`6j`$. This proves (4).

[The first checker](check_45groups.py) computes both minima by recursion. For a nonempty list of sets choose an element of the last set and delete all sets it hits. The cost is one plus the minimum remaining cost over these choices, with zero for an empty list. For $`b`$ use the cuts $`1/d`$, $`1/(10d)`$, $`C/(nd)`$ and $`m/((m+n)d)`$ for the indicated $`d\le48`$, $`4\le n\le45`$, $`4\le m\le9`$. These cover every relevant change of floor since $`c(du)=4`$ below $`du=1/10`$ and $`\lfloor C/(du)\rfloor\le45`$ above it. For $`b_0`$ only the $`1/d`$ cuts are needed. Midpoint evaluation gives the integrals on 756 and 19 open cells respectively.

## 2. Shifted samples with larger common factors

Use [the diagonal rows](../wider-grid/diagonal.md#1-positions-and-residue-classes), with $`1\le a<L`$, $`0\le t\le1/2`$ rational and

```math
\mathcal A=\{(m,n)\in\mathbb Z^2:m\ge1,\ am<B,\ |mt-n|<(a+1)/L\}.
```

For a position write $`g=\gcd(m,n)`$, $`v=(m/g,n/g)`$. We require $`g\le10`$ at every position and at most ten distinct primitive directions $`v`$. As before choose one projective direction at each of $`p=2,3`$ represented by $`(1,h_p)`$ if $`0\le h_p<p`$ and $`(0,1)`$ if $`h_p=p`$. Let $`c_{m,n,d}`$ be the probability of $`\gcd(mr+nh,72)=d`$ when $`(r,h)`$ is uniform modulo 72 subject to reducing to nonzero vectors on these directions.

Call $`p\ge5`$ saturated if every nonzero pair modulo $`p`$ is orthogonal to at least one of the $`v`$ modulo $`p`$. This needs $`p+1`$ distinct directions and can occur only at five and seven. Put

```math
T=\prod_{p\ {\mathrm{saturated}}}(1-1/p^2).
```

For the position $`(m,n)`$ define

```math
D_{m,n}=\left(\prod_{p\ge5} p^{v_p(g)}\right)
\prod_{p=2,3} D_p,
```

where $`p`$ runs over primes. For $`p=2,3`$ write $`e=v_p(g)`$ and $`f=v_p(72)`$ and set

```math
D_p=
\begin{cases}
  1 & e<f,\\
  p^{e+1-f} & e\ge f,\ v\text{ orthogonal to the chosen direction modulo }p,\\
  p^{e-f}/(1-1/p) & e\ge f,\ \text{otherwise}.
\end{cases}
```

Then the row inequality is

```math
\sum_{(m,n)\in\mathcal A}D_{m,n}
\sum_{d\mid72} c_{m,n,d}Y_{a,m,d}\ge T. \tag{5}
```

For the proof use $`P\ge 11`$ and $`Q=72\prod_{5\le p\le P}p`$. Extend the law of $`(r,h)`$ independently at each remaining prime of $`Q`$. At a saturated prime use the full uniform law including $`(0,0)`$. At any other such prime give mass $`1/p`$ to each distinct projective direction orthogonal to some $`v`$ and place any remaining mass on one unused direction, uniform on nonzero pairs in each direction. This makes the primitive form $`v\cdot(r,h)`$ uniform modulo $`p`$ for each $`v`$ individually at every $`p\ge5`$ dividing $`Q`$.

Lift $`h`$ to a uniform $`u`$ modulo $`mQ`$ and independently lift $`r`$ in the same way, which leaves $`mr`$ unchanged modulo $`mQ`$. At any $`p\ge5`$ dividing $`mQ`$, the primitive form is uniform to the full precision available since it has a unit coefficient and the higher digits are uniform. Restoring $`g`$ increases the maximal probability relative to the uniform law by at most $`p^{v_p(g)}`$. At two and three the primitive form is uniform on multiples of $`p`$ or on units according as $`v`$ is orthogonal to the chosen direction or not. Restoring $`g`$ therefore gives either the uniform distribution on multiples of $`p^{e+1}`$ or the uniform distribution at exact valuation $`e`$. These precisions are available since $`p^{e+1}\mid mQ`$. When $`e<f`$ the resulting law is uniform inside each gcd class of positive probability. When $`e\ge f`$ it is in the class of multiples of $`p^f`$, with probability relative to that uniform law bounded by $`D_p`$. Consequently each residue of class $`d`$ has probability at most $`D_{m,n}c_{m,n,d}/(mQ\pi_d)`$ under $`mr+nu\bmod mQ`$.

Now use [the shifted sample count](../wider-grid/diagonal.md#3-applying-sampling) at height $`C`$, summing on $`j\equiv r\bmod Q`$ with $`j/N`$ in the bin and averaging on $`u\equiv h\bmod Q`$ in $`[1,U]`$. Take $`N\to\infty`$ first, then $`U\to\infty`$. The normalized count on the left is bounded above by the left side of (5) by the residue bound just proved. At primes through $`P`$ the probability that no prime divides both entries is exactly $`T`$. Larger primes cost at most $`\sum_{p>P}p^{-2}`$ as in the cited count, so the right side is at least $`T-\sum_{p>P}p^{-2}`$. Sending $`P\to\infty`$ proves (5).
