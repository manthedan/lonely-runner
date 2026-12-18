# Comparison with ordinary frames

[Main results and proof index](README.md)

[Statement](README.md#1-the-shifted-test)

Fix $`I=[a,b]\subset(0,1)`$ of positive length. Assume $`\Pr(E)>0`$ and take the transported limit of [horizontal transport §2](transport.md#2-the-shifted-array) conditional on $`E`$ and $`s\in I`$. Adjoin independent uniform $`t`$ on $`[0,1]`$, and write $`\beta=\upsilon`$. The aim is to prove (3) of the statement under this law.

## 1. Absolutely continuous approximations

Use independent uniform $`s,t`$ on $`I,[0,1]`$. Independently use a pair $`(\alpha,\beta)`$ at finite parameter $`P`$ as in [the tail estimate](tail.md#1-laws-of-the-two-residues). Sample $`z`$ according to the transported conditional law given $`s,\alpha`$ from (4) of [horizontal transport](transport.md#2-the-shifted-array), **before** conditioning on $`E`$. The law of $`\alpha`$ is absolutely continuous at every $`P`$, and converges in total variation to the law conditional on $`E`$. In fact the low prime unit conditions increase to the defining restrictions of $`E`$ and the high prime primitive conditions on two uniform entries have probability tending to one. Also $`\beta\to\upsilon`$ in the profinite topology. Thus the joint laws of $`(s,t,\alpha,\beta,z)`$ converge weakly to the desired law, even for a merely measurable sampling kernel for $`z`$.

At stage $`P`$ of the coefficient observations multiply the sampled point on the left by an independent group element with smooth compactly supported probability density near the identity. Choose the support small enough that all projections to the first $`P`$ stages move by at most $`1/P`$ in fixed compatible metrics. Complete the higher stages by the Haar conditional law over this point. The new $`z`$ is absolutely continuous relative to the original compatible Haar law on $`\mathcal U`$ conditionally on the ordinary inputs. It still gives the claimed weak convergence.

Importantly, the law of $`R_c z`$ for each $`c=(m,n)`$ with $`m>0`$, conditional on the ordinary inputs, remains exactly $`\nu`$. At the chosen stage this follows from (4), the homomorphism on coefficient groups and left Haar invariance. For all finer stages use the [restriction-fiber argument](../diagonal-frames/diagonal.md#3-concentrating-a-coefficient-fiber). Here are details for a primitive $`c`$. If $`\sigma`$ projects a finer group onto the chosen one, it maps the finer restriction kernel onto the coarser kernel. Lift an element, then correct on the right by the inverse of the integral section applied to its restriction. The correction projects to the identity since the section commutes with $`\sigma`$. Each kernel is transitive on every corresponding restriction fiber in the quotient, since the restriction maps the lattice onto the corresponding one-variable lattice. Under finer Haar law, conditional on the finer restriction the projected point therefore has the uniform measure on its coarse restriction fiber. Indeed disintegration is invariant under a countable dense subgroup of the finer kernel and hence under that kernel. The conditional average of the new coarse density is one since it preserved the coarse restriction law. This proves the assertion in every finer quotient, hence in the inverse limit. At multiples apply $`T_r`$.

Independently take $`h`$ uniform on $`(0,a/(2P))`$ and use the ordinary real frame

```math
c=(m,n)\longmapsto (x_c,z'_c),\qquad
z'_c=(mt+n)/s,\qquad x_c=ms+h z'_c. \tag{5}
```

These are smooth coordinates on an open part of $`\mathrm{SL}_2(\mathbb R)`$, with inverse given by the lower right entry $`1/s`$ and the two off-diagonal entries $`h/s,t/s`$. Use the first profinite row $`(\alpha,\beta)`$, so $`J_c=m\alpha+n\beta`$, and complete the remaining ordinary levels by their conditional law. Use the displayed basis throughout, splitting into local charts if necessary. This procedure changes the ordinary and structured frame law absolutely continuously. On this law take the bits by the original conditional distribution in [transport (1)](transport.md#1-reading-a-horizontal-index).

Under the original frame law almost surely some point with $`x_c>0`$ and $`|z'_c|\le1`$ has bit one. Indeed the prelimit cost of labels outside $`[\delta N,CN]`$ is at most twice their number divided by $`N`$, arbitrarily small in upper limit by tightness and the trivial count near zero. The fixed window passes to the marked limit since its boundary is null for the Haar lattice law. Exhaust the positive axis. By absolute continuity this conclusion holds under each modified law. In (5) the candidate positions are exactly

```math
m\ge1,\qquad |mt+n|\le s.
```

Here $`m=0`$ would force $`n=0`$ and $`x_c=0`$.

## 2. Missing the first candidates

Use primitive $`c=(m,n)`$ with $`m>0`$, and for $`T\in\mathbb N`$ put

```math
D_c(T)=\{r\in\mathbb N: rm\le T,\ |r(mt+n)|\le s\}.
```

Only finitely many of these sets are nonempty. For them $`x_c>0`$. Use factor one for empty sets. Under every modified law

```math
\mathbb E\prod_c H_{D_c(T)}(x_c,m\alpha+n\beta,R_c z)
  \le \tau_T,\qquad
\tau_T=C_I\rho^{-1}\int_{x>aT/2} f(x,J)\,dx\,dJ. \tag{6}
```

Indeed the left side is the probability of missing the candidates with first coordinate index at most $`T`$, by conditional independence across the lines. This requires a hit at a larger index. By preservation of the restriction laws and [transport (3)](transport.md#1-reading-a-horizontal-index), each bit has conditional mean $`f(x_c,m\alpha+n\beta)`$ given ordinary data, also at nonprimitive positions. Now use [tail (2)](tail.md#3-position-weight) at $`\lambda=0`$.

For fixed $`T`$ take $`P\to\infty`$. The left side tends to

```math
\mathbb E\prod_c H_{D_c(T)}(ms,m\alpha+n\upsilon,R_c z)
\tag{7}
```

under the desired transported law. For each nonempty choice of $`D_c(T)`$ the arguments of the factor have uniformly bounded density relative to $`dx\,dJ\,d\nu`$ on a compact horizontal interval. For $`x`$ this follows from the change $`(s,t)\mapsto(x_c,z'_c)`$ with $`|z'_c|\le1`$ in [tail §3](tail.md#3-position-weight), for $`J`$ from [tail §1](tail.md#1-laws-of-the-two-residues), and for $`R_c z`$ from its exact conditional marginal. This holds at the limit too. Thus we can replace each factor in $`L^1`$ by a continuous function with values in $`[0,1]`$, uniformly in the changes of law. For continuous approximants the convergence follows from §1 since the choices of the lists have null discontinuity sets. This proves (7) is at most $`\tau_T`$.

## 3. A compulsory line

Write $`D_c(\infty)=\bigcup_T D_c(T)`$ and $`H_{D_c(\infty)}`$ for the decreasing limit of the corresponding probabilities. The product of these limiting probabilities in (7) is zero almost surely since $`\tau_T\to0`$. On the other hand

```math
\sum_c \left(1-H_{D_c(\infty)}(ms,m\alpha+n\upsilon,R_c z)\right)
  <\infty
```

almost surely. Indeed expand each deficit by the union bound over its individual multiples. By [transport (4)](transport.md#2-the-shifted-array), the expected sum is bounded by the expected number of candidate bits equal to one, finite by [tail (2)](tail.md#3-position-weight) with $`h=T=\lambda=0`$.

A product of positive numbers at most one with summable deficits is positive. Hence there is almost surely a line with zero limiting probability of missing. For each fixed $`c`$ the event of this zero is determined by $`s,t,\alpha,R_c z`$. By (4) of horizontal transport, on that event the **actual array** misses every candidate on $`c`$ with probability zero. To apply (4), adjoin independent $`t`$, take the finite choices of $`D_c(T)`$ and let $`T`$ increase by conditional monotone convergence. The conditioning on $`s\in I`$ and $`E`$ uses only $`s,\alpha`$. Taking the union over the countably many possible $`c`$ proves success almost surely. Fubini and exhaustion by $`I`$ give (3) in [the statement](README.md#1-the-shifted-test).
