# How many runners disrupt a whole interval?

**Research draft, 31 December 2026.** See the [review map](../../blueprint.md) for the scope of subsequent checks. The theorem is about shrinking windows and actual cyclic lifts. It does not infer safety at any preassigned time. All constants below are absolute unless subscripted or qualified. All logarithms are natural. See [the reverse construction](copies.md), [the extremal divisor question](multiples.md) and [tests](results.txt).

## W. Statement

**W1.** Let $`N\to\infty`$, $`Q\ge1`$ integer, $`I\subset\mathbb R`$ any interval of length $`s\le1`$, $`M=N\sqrt{s}\to\infty`$. Give $`x\in I`$ normalized length and $`k\bmod Q`$ uniform mass. The time upstairs is $`(k+x)/Q\bmod1`$. There are $`m`$ positive integer speeds outside $`Q\mathbb Z`$. Write each as $`Qa/b`$ in lowest terms, so $`1<b\mid Q`$. No upper bound on Q or the speeds. A hit means distance at most $`1/N`$ from an integer.

**W2.** Define the size of a row to be $`H=\max(b,Nsa)`$. Call it small if $`H<M/8`$. Such a row is active at x if $`|ax-j|\le b/N`$ for an integer j. All small rows active anywhere on I have the *same* reduced fraction $`j/a=c/d`$, if any. At x they forbid precisely the events

```math
b\mid dk+c.
```

Thus with $`\mathcal B_x`$ the active small denominators, their avoidance probability $`P(x)`$ is the probability that no member divides one uniform integer. Let $`p(x)`$ be the chance that all m outsiders clear strictly. Always $`P(x)>0`$.

**W3.** Assume $`m\log(2M)=o(N)`$. Under either budget below,

```math
\frac1s\int_I\left(1-\frac{p(x)}{P(x)}\right)dx=o(1). \tag{1}
```

* Unrestricted orders, $`m=O(M(\log M)^\gamma)`$, with $`\gamma`$ in E1 below.
* At most r distinct prime divisors of each b, r fixed positive, $`m=o(M\sqrt{\log M/(\log\log M)^{r-1}})`$.

All estimates are uniform over the data. The extra little-oh hypothesis is automatic for $`s\le1/N`$. For the weaker error $`P(x)-p(x)`$ averaged in (1), it suffices that $`m=o(N)`$. For intervals at the scale $`1/N`$, [C1–C10](copies.md) show the first logarithmic exponent is sharp and the second threshold is sharp up to constants. Neither bound describes the exact number that can destroy every lift.

**W4.** More strongly the probability of a hit by any nonsmall row, averaged over I after conditioning k *at each x* to avoid any chosen subset of the common divisibility tests from W2, is $`o(1)`$. These tests may even be taken from other points in I. So one can condition once on avoiding all the small rows throughout I. Selecting one prime from each such b and avoiding its residue has probability $`\gg 1/\log(2+m)`$, by the prime reciprocal estimate in E2 applied to the first m primes. Alternatively, the first m prime reciprocals sum to at most $`\sum_{p\le m}1/p+1`$. Any chosen prime is coprime to d. The surviving k clear all rows on average on $`1-o(1)`$ of I.

**W5.** In particular take any $`N-1`$ distinct integer speeds $`QW`$ and the m outsiders together. If W clears strictly at the unchanged radius $`1/N`$ on a fixed positive proportion of I, then the full list has strictly clear length $`\gg s/\log(2+m)`$, with constant depending on that proportion. This follows from W4 and the time change. The fraction of I may be spread over arbitrary components. W3 also gives the more precise additive prediction $`\int_{I\cap\{W\ {\mathrm{clear}}\}}P(x)\,dx+o(s)`$ for the upstairs length above I. There is no assertion of a relative error for this last integral if it is very small. E.g., a first ordinary failure with such a divisibility split must have vanishing normalized clear length on *every* window at the stated scale. We do not know that every possible first failure has the split and a thick window. Isolated points are outside (1).

## E. Constants and standard estimates

**E1.** Write $`J(z)=1-z+z\log z`$. Choose $`0<\alpha<1/3,\ \beta=1/3-\alpha,\ \lambda=2/3`$, with

```math
t=v^{-\alpha/\beta},\qquad u=v^{-\alpha/(1-\alpha)},\qquad
v=t+u,\qquad v\log v-t\log t-u\log u=1.
```

For each $`\alpha`$ the first three equations give a unique $`1<v<2`$ by strict monotonicity, continuously. At the left limit $`(t,u,v)\to(1,1,2)`$, at the right $`(0,1,1)`$, since a limiting $`v>1`$ would force $`t=0`$ and $`u<1`$. Thus the last equation has a solution. Put

```math
h=J(v)/2,\qquad \gamma=h+J(u)=3h-J(t).
```

Indeed $`J(t)+J(u)=J(v)`$. The formulas use any solution and the matching examples imply the same exponent for any choice. We have $`0<t<u<1,\ 0<h<1,\ 0<\gamma<2`$. The three vectors $`(\log v,\log v),(\log t,\log u),(0,\log u)`$ span the plane with zero in the interior of their triangle, with weights $`\alpha,\beta,\lambda`$. Consequently

```math
\alpha(v-1)+\beta(v-2)+\lambda(u-1)=-\lambda\gamma. \tag{2}
```

**E2.** Use $`\sum_{p\le X}1/p=\log\log X+O(1)`$, $`\sum_{p\le X}\log p\ll X`$, and $`\#\{p\in [X,2X]\}\asymp X/\log X`$ for large X. These follow, for instance, from the estimates in [Ford, Lemma 2.2](https://arxiv.org/pdf/math/0401223#page=15) by partial summation. Also $`b/\varphi(b)\ll\log\log(10b)`$ by splitting at $`\log(10b)`$. Write $`\omega`$ for the number of distinct prime factors. For fixed $`z>0`$ and any multiplicative nonnegative f with $`f(p^j)=z+O(1/p)`$ uniformly for $`j\ge1`$, we have

```math
\sum_{b\le X} f(b)\ll X(\log X)^{z-1}\qquad(X\ge3).
```

Indeed $`\sum_{b\le X} f(b)/b\ll(\log X)^z`$ by Euler products. For the logarithmically weighted sum, split $`\log b`$ over the exact prime powers and use $`\sum_{p^j\le Y} j(\log p) f(p^j)\ll Y`$ to bound it by $`O(X\sum_{b\le X} f(b)/b)`$. Split at $`\sqrt X`$. Similarly $`\#\{b\le X:\omega(b)\le r\}\ll_r X(\log\log X)^{r-1}/\log X`$ for fixed $`r\ge1`$ and large X, since after removing one whole prime power the required reciprocal sum is $`O_r((\log\log X)^{r-1})`$, by expansion. Include b=1 separately.

## G. Geometry, conditioning, and the first boundary

**G1.** A hit is exactly $`|ax-j|\le b/N,\ b\mid ak+j`$ for some integer j. For two contacts anywhere on I we have $`|aj'-a'j|\le ab'/N+a'b/N+aa's`$. For small rows this is at most $`3/64`$, proving W2 since cancellation is by a factor coprime to b. The joint uniform law holds modulo the least common multiple of the active denominators, which is coprime to d. Every conditioning event in W4 has probability $`\gg1/\log(2M)`$ by avoiding all primes up to $`M/8`$ in its denominators.

**G2.** Fix a dyadic band $`T\le H<2T`$, $`M/8\le T`$, and restrict for now to $`H<N/4`$. Each row has at most one j over I since $`2b/N+as<3/4`$. Group rows by the reduced fraction $`j/a=c'/d'`$. The number of directions is $`O((T/M)^2)`$. Indeed for a fixed endpoint $`\xi`$ of I the vectors $`(Nsa,N(j-a\xi))`$ have norm $`O(T)`$, and the determinant of two nonparallel ones has magnitude at least $`N^2s=M^2`$. Use angular separation and $`T/M\ge1/8`$. For each direction and b, the x intervals of contact are nested before clipping to I. Keep the largest. Its normalized length is at most $`2b/T`$, using either $`b\ge T`$ or $`Nsa\ge T`$. The lift restriction is $`b\mid d'k+c'`$.

**G3.** For one direction, even conditional on W4, the probability at x of a hit by any of its currently active rows is bounded by the following *one* independent product law. For all primes $`p\le 2T`$ use independent nonnegative integer levels with tails

```math
\Pr(Z_p\ge j)=\frac{p}{p-1}p^{-j},\qquad j\ge1. \tag{3}
```

A row wins if $`Z_p\ge v_p(b)`$ at every prime of b. To prove domination, reveal the CRT coordinates of k one prime at a time. For a prime in the direction's denominators, $`d'`$ is a unit. Given all other coordinates, W4 either imposes no restriction or excludes a single residue class modulo a power of p, since the excluded classes on the common line are nested at p. For feasible conditioning the remaining fraction is at least $`1-1/p`$. Thus each target tail is at most (3), also after averaging over unrevealed coordinates. Couple successively by uniform quantiles, capping true levels at $`v_p(Q)`$. Unused primes can be added independently. Only coordinatewise increasing events are compared. No independence across directions is needed. In particular a row has conditional cost at most $`1/\varphi(b)`$ on contact.

**G4.** For $`H\ge N/4`$ the unconditional averaged cost per row is $`O(1/N)`$. For $`b\ge N/4`$ use the mesh $`2/N+1/b`$; otherwise $`as\ge1/4`$ and the relative length with $`\|ax\|\le b/N`$ is $`O(b/N)`$, at cost $`1/b`$. W4 inflates by at most $`O(\log(2M))`$. Over the remaining heights above $`M(\log M)^2`$ the conditional cost is $`O(\log\log(10H)/H)`$ per row by G2–3. Both tails are negligible under W3. Use dyadic bands beginning at $`M/8`$, keeping through the one crossing $`M(\log M)^2`$. All retained bands have $`\log T\sim\log M`$. For the additive assertion of W3 the discarded tails need only the unconditional estimates.

**G5.** In the fixed-r setting a row costs $`O_r(1/T)`$ by G2–3. Summing E2 over directions up to $`T_0=M\sqrt{\log M/(\log\log M)^{r-1}}`$ gives $`O_r(\sum_{T\le\epsilon T_0}(T/T_0)^2)=O_r(\epsilon^2)`$ for the bands ending at this smaller cutoff. Larger bands cost $`O_r(m/(\epsilon T_0))`$. Let $`\epsilon\downarrow0`$ after the large-N limit. This proves the fixed-r assertion.

## P. Three simultaneous costs for arbitrary orders

**P1.** Let $`L=\log\log T`$ in a retained band. Under (3), $`D=\#\{p\le2T:Z_p>0\}`$. Its generating function at fixed $`z>0`$ is $`O_z((\log T)^{z-1})`$ by E2. Every individual value i has

```math
\Pr(D=i)\ll_z z^{-i}(\log T)^{z-1}/\sqrt L.
```

Indeed tilting by $`z^D`$ leaves independent Bernoulli variables of parameters $`z/(p-2+z)`$, with total variance $`zL+O_z(1)`$. The maximum point mass is $`O_z(1/\sqrt L)`$ by Fourier inversion, since the absolute characteristic function is bounded by $`\exp(-2\operatorname{Var}(D)\sin^2(\theta/2))`$. Removing the primes dividing any $`b\le2T`$ preserves this point-mass bound under the tilted law since $`\sum_{p\mid b}1/p=O(\log(2+L))`$.

**P2.** For each direction under its own law (3) choose just one active winning denominator if possible, breaking ties in fixed order. Sum the probabilities of such choices over directions, integrated over x. This upper bounds the desired union. Sort choices by

```math
i=\omega(b),\quad j=D-i,\quad l=\lfloor\log G(b)\rfloor,\qquad
G(b)=\frac b{\varphi(b)}\prod_{p\mid b}\left(1+\frac{u-1}{p-1}\right)^{-1}.
```

There are at most n direction-denominator pairs if n original rows are in this band. For a fixed cell $`i,j,l`$ the mass is bounded by a constant times $`L^{-1/2}`$ times the minimum of

```math
A v^{-i-j},\qquad B e^{-(1+\lambda/\beta)l}t^{-i}u^{-j},
  \qquad C e^l u^{-j},
```

```math
A=(T/M)^2(\log T)^{v-1},\quad B=(T/M)^2(\log T)^{v-2},
  \quad C=(n/T)(\log T)^{u-1}.
```

**P3.** The first estimate uses P1 once per direction with $`z=v`$. For the other two, a single b wins with probability $`1/\varphi(b)`$ before requiring contact and j. Conditional on that win the remaining j indicators use the remaining primes. P1 with $`z=u`$, including the deleted Euler factors, and the contact length $`2b/T`$ give the third estimate after summing n pairs. For the second estimate sum instead over *all* $`b\le2T`$ per direction. On the cell,
$`G(b)\le e^{-(1+\lambda/\beta)l}G(b)^{2+\lambda/\beta}`$.
Insert $`t^{\omega(b)-i}=1`$ and apply E2 with $`f(b)=t^{\omega(b)}G(b)^{2+\lambda/\beta}`$. This gives B.

**P4.** For fixed l and nonempty band extend the sum over i,j to the whole integer plane. At the real intersection where all three expressions are equal, their common value is $`A^\alpha B^\beta C^\lambda e^{-\beta l}`$ by E1. Away from the intersection their minimum drops at least exponentially in Euclidean distance, since the negative log slope vectors contain zero strictly in their convex hull. Thus the lattice sum costs only a constant times that value. Sum the geometric series over $`l\ge0`$. By (2) and $`2(1-\lambda)=\lambda`$ the band costs

```math
\ll L^{-1/2}\left(\frac{n}{M(\log M)^\gamma}\right)^{2/3}.
```

There are $`O(\log\log M)`$ bands, with total n at most m. Hölder gives $`O((\log\log M)^{-1/6})=o(1)`$ under W3. This completes (1) and W4. The additive statement follows by keeping the same middle-band estimate, bounding the *unconditional* loss on discarded rows by G4.
