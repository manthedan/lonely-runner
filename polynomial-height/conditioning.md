# Combining global and conditional moment estimates

[Main results and proof index](README.md)

We now combine [the estimates for $`W`$](remainder.md) with [the rational comparison through (25)](transfer.md). Fix the sequence and use the common sampling of the two lists described there. Here $`X`$ denotes the count in $`W`$, and we rename the count of fully masked nonheavy residual hits from the rational argument **$`Y`$**. We write $`F_N`$ for its event $`F`$. The count $`Y`$ need only be used on $`F_N`$, so put $`Y=0`$ outside it. We also put it equal to zero on the exceptional cubes of §1, at cost $`o(1)`$ even in the third moments since their probability is below $`N^{-10}`$.

## Mixed estimates

Take a further subsequence on which the reference probabilities $`p`$ in (24), $`m_N`$ in (W4), the parameter $`\lambda`$ in §7 and the fraction $`r_0`$ of retained rational rows in (25) all converge. Write $`p,m,\lambda,r_0`$ for the limits here. Thus

```math
\Pr(F_N)\to p>0,\qquad 0\le u=m+\lambda\le2,\qquad p\ge u-1.
```

Indeed (25) gives $`p\ge1-2r_0+\lambda`$, and $`0\le m\le 2-2r_0`$, $`0\le\lambda\le 2r_0`$. Also

```math
\Pr(F_N,\ X+Y=0)=o(1).
```

The slowest hitting speed in $`W`$ always survives its mask. On $`F_N`$ any hit on the rational list is counted or covered by another retained hit, apart from probability $`o(1)`$ by §8. All discarded rows, including the initial $`Z`$ in the choice of pivots, cost $`o(1)`$ by the union bound. The whole list had $`p_N(V)\to0`$.

Give the combined list the union of the two graphs, without edges between lists. An ordered tuple is separated if all speeds are distinct and it contains no edge. With $`(b)_0=1`$ and $`(b)_i=b(b-1)\cdots(b-i+1)`$ we have

```math
\mathbb E[\mathbf 1_{F_N}(X)_i(Y)_j]
  =p\,m^i\lambda^j+o(1)
  \qquad(1\le i+j\le2).
```

For $`i+j=3,\ j\ge1`$, the analogous **upper** bound holds on counting only separated tuples.

In fact, fix $`i`$ ordered separated external indices, where $`0\le i\le2`$. For $`i>0`$ apply (24) with the external weight from the end of [the remainder argument](remainder.md), with reference mass $`N^i`$ times the product of the means. Divide by $`N^i`$ and sum over at most $`N^i`$ tuples. Uniform errors remain $`o(1)`$. Products of means on repeats and graph pairs cost $`o(1)`$ since the graph on $`W`$ has $`o(N^2)`$ edges and $`\mu_v\le2/N`$. For $`i=0`$ use (24) directly. The expected count of active graph pairs on $`F_N`$ is $`o(1)`$ on both lists, by the pair bound in the remainder and the distinct-center bound in §3. This restores the ordinary second moments. We have no assertion of this strength for three external indices. Instead (W4) bounds their separated sum **unconditionally**.

## Passage to integer-valued limits

The first moments give tightness. Pass to a limit in law of $`(\mathbf1_{F_N},X,Y)`$ on this discrete state space. For the moment call the limiting event and variables $`F,X_*,Y_*`$. To justify passage of the second moments, let $`D_*`$ count active graph edges and $`I_3`$ ordered separated triples among $`J`$ hits. At most $`6(J-2)D_*`$ ordered triples of distinct speeds contain an edge. For $`J\ge K\ge10`$ either $`D_*\ge J^2/20`$ or $`I_3\ge J^3/3`$, whence

```math
J^2\mathbf1_{J\ge K}\le20D_*+3 I_3/K.
```

Apply this to $`X`$ globally and to $`X+Y`$ on $`F_N`$. In the latter case the all-external triple contribution is bounded by its global estimate by nonnegativity. In both cases the expected graph cost tends to zero and the expected separated triple count is bounded, proving the required tail bounds. For third moments, restrict to bounded counts and no active graph edge, pass to the limit there, then send the bound to infinity. The cost of an active edge at each fixed truncation vanishes. Only upper bounds on the third moments pass by this argument.

Consequently, dropping stars, we have on the **limiting law**

```math
\begin{aligned}
  &\mathbb E(X)_i=m^i\quad (i=1,2),\qquad \mathbb E(X)_3\le m^3,\\
  &\mathbb E[(X)_i(Y)_j\mid F]=m^i\lambda^j \quad (1\le i+j\le2),\\
  &\mathbb E[(X)_i(Y)_j\mid F]\le m^i\lambda^j \quad (i+j=3,\ j\ge1).
\end{aligned}
```

Here $`X+Y\ge1`$ almost surely on $`F`$ and $`\Pr(F)=p`$.

## The cubic argument

Put $`S=X+Y`$. Write $`t=\mathbb E[\mathbf1_F(S)_3]`$ and $`y=\mathbb E[\mathbf1_{F^c}(X)_3]`$. Expanding the third falling factorial and using the global bound on $`(X)_3`$ gives

```math
t+y\le m^3+p(u^3-m^3).
```

The conditional first two factorial moments of $`S`$ on $`F`$ are $`u,u^2`$, so $`u\ge1`$. Equality would imply $`S=1`$ there, contradicting the second factorial moment. Test $`(S-1)(S-u^2/(u-1))^2\ge0`$ on $`F`$. Expanding gives

```math
(u-1)(t-pu^3)\ \ge\ p(2-u)u^2.
```

On the complement the unnormalized first two factorial moments of $`X`$ are $`(1-p)m,(1-p)m^2`$. The integer test $`X(X-2)(X-3)\ge0`$ gives $`y\ge(1-p)(2m^2-2m)`$. Thus

```math
t-pu^3\le(1-p)f(m),\qquad f(z)=z^3-2z^2+2z.
```

The function $`f`$ is strictly increasing, and $`f(u)<u^2`$ when $`1<u<2`$. But $`(u-1)(1-p)\le p(2-u)`$, so this range is impossible. It follows that $`u=2`$, $`p=1`$, $`t=8`$. Hence the nonnegative cubic $`(S-1)(S-4)^2`$ integrates to zero. This forces $`S\in\{1,4\}`$ almost surely.

[Conditioning.lean](Conditioning.lean) verifies the algebra with unnormalized factorial moments and the final support test. It takes positivity against cubics on the specified integer supports as an assumption. Here that positivity is supplied by the limiting probability law.

Returning to the sequence with the original meaning of $`X,Y`$, we have

```math
S_N=\mathbf1_{F_N}(X+Y),\qquad \mathbb ES_N\to2,\qquad
\Pr(S_N\in\{1,4\})\to1.
```

The mean follows from the order-one estimates. The probability follows from convergence of masses on the discrete state space.

## Returning to the time circle

Retain the sampled lift $`t\in[0,DM)`$ in [§1](denominators.md), with $`M`$ divisible by the required moduli. Write $`gt/D=x_0+y`$ and draw $`x`$ uniformly in the cube of $`x_0`$, retaining $`t,y`$ and all external tests. Passing from uniform lift to equal cube weights multiplies this joint law by the ratio of ideal to actual cube mass. This is $`1+O(N^{-10})`$ uniformly by taking the box accuracy sufficiently high relative to cube volume. The same sample can therefore be returned to uniform lift with $`o(1)`$ error for any count bounded by $`N`$ and for the probabilities in question. No coupling of a continuous $`x`$ to an identical $`x_0`$ is required.

On the exceptional cubes of §1 set $`S_N=0`$, at cost $`o(1)`$ in its mean by prescribing probability below $`N^{-10}`$. Else every active rational label agrees with the original one. For fixed $`y`$ the boundary hyperplanes determine each possible $`k`$ in (8), hence $`\ell=(a u\cdot y+k)/d`$ itself. All full-mask decisions on this label then agree. The event $`F_N`$ can still depend on the extra draw. We only need that $`S_N`$ counts a subset of raw hits of distinct speeds on this enlarged probability space.

Reusing the letter $`Z`$ from the initial deletion, write $`Z`$ for the global longest-interval count, including the speeds omitted in forming $`S_N`$. Let $`P`$ be the number of unordered pairs in $`S_N`$ at the same circle center. For two different speeds the total raw common-center hit probability is $`2/(NH)`$, since the common grid has $`\gcd(v,w)`$ centers. All pairs with $`H>N^2`$ therefore contribute at most $`1/N`$ in total. For $`H\le N^2`$ there are three cases.

1. In $`W`$, the ordinary mask excludes common centers for $`H\le N`$. Between $`N`$ and $`N^2`$ there are $`o(N^2)`$ pairs by (W1) with one pivot and exponent 2. Their cost is at most $`2/N^2`$ each.
2. Between $`w\in W`$ and a presented $`v=\mathbf a_v\cdot g/M_v`$, a relation $`h w=h'v`$ with $`h,h'\le N^2`$ contradicts singleton exclusion by clearing $`M_v`$. The required bound is $`N^{A+2}`$ for the **final** exponent $`A`$ after pivot elimination.
3. For two counted rational speeds, $`hv=h'w`$ gives $`hM_w\mathbf a_v=h'M_v\mathbf a_w`$ by pivot independence through $`N^{2A+3}`$, as the difference has norm at most $`2N^{2A+2}`$. In (4) of the denominator argument the primitive directions thus coincide, with common orientation $`u\cdot g>0`$. For raw hits write $`\ell,\ell'`$ for the integer labels on the common lift. The centers $`\ell/v,\ell'/w`$ are within $`1/N`$ of $`t`$, so equality modulo one implies equality on the line. With $`v=(a/d)(u\cdot g)/D`$ and the corresponding primed expression, this says $`d\ell/a=d'\ell'/a'`$. Subtracting $`u\cdot y`$ gives the very same $`z`$ in (8), even when $`d\ne d'`$. The full residual mask removes the faster hit. A same-denominator mask alone would leave a gap here.

The two extra polynomial cutoffs in cases 2–3 were included in the finite recursion in the [pivot choice](remainder.md). Thus $`\mathbb EP=o(1)`$. A center represented in $`S_N`$ contributes to $`Z`$ because the longest interval contains the hit, even if the slowest speed there was omitted from $`S_N`$. Therefore $`(S_N-Z)_+\le P`$ and

```math
\mathbb E|S_N-Z|
  =\mathbb EZ-\mathbb ES_N+2\mathbb E(S_N-Z)_+
  \le 2-\mathbb ES_N+2\mathbb EP=o(1).
```

Integrality transfers the support assertion, and the first moment transfers as well. This contradicts the [displacement lemma](displacement.md), since $`Z`$ is obtained by a fixed rule selecting at most one interval per circle center. This proves Theorem 2. There is no need to pass any moment of the raw count beyond its first.
