# The agreement dichotomy at unequal valuations

[Statement and proof index](README.md)

We use the real-time root process of [cluster pairs](../cluster-pairs/process.md). Keep a finite-intensity label gate and write $`H=\widehat{\mathbb Z}`$. Restrict finite coordinates to $`H`$ and real times to $`[0,t]`$. The number $`R_t`$ of individual roots here is finite almost surely. Let $`D_t`$ count ordered root pairs at different times. The raw intensity is $`ds\,da\,\rho(db)`$ in the variables of time, finite coordinate and label. Write $`c`$ for the mass of the retained label gate, so $`\mathbb E D_t=c^2t^2`$ by the pair theorem. Assume $`c>0`$. There is no moment assumption on the number of roots at one time.

For clarity first use the notation of [earlier coordinates](../prior-coordinates/README.md) with nonzero finite tags $`u_p(b)`$, integer levels $`v_p=\nu_p(u_p)`$ and shears $`a_p\mapsto a_p+c_pu_p`$. We allow the separated levels in §3 as well.

## 1. Agreement for a pair

For two roots $`i,j`$ at different times in the window, let $`e_p=\min(v_p(i),v_p(j))`$. Say the pair agrees at $`p`$ when for some $`b_p\bmod p`$

```math
a_{r,p}+b_p p^{-e_p}u_p(r)\in p\mathbb Z_p
  \qquad(r=i,j).
```

The choice of $`b_p`$ is unique when it works. At unequal levels one tests divisibility of the higher root's mark. At equal levels one tests equality of the two normalized digits. Under the pair probability of §2 below the indicators $`I_p`$ are independent Bernoulli variables with means $`1/p`$, even given both labels.

The definition extends to arbitrary finite marks by using these tests at the primes where both marks are integral. The remaining finite set of primes does not affect our conclusions. An agreement pattern is unchanged outside finitely many primes by any rational dilation or any shear supported at finitely many primes.

**Dichotomy to be proved.** Almost surely every three roots at different times have a common agreement count, meaning the number of primes through $`P`$ where all three pairs agree, asymptotic to either $`L(P)=\sum_{p\le P}1/p`$ or $`o(L(P))`$ in the sense that its quotient by $`L(P)`$ tends to one or zero.

At a prime where all three pairs agree, the minimum level must be attained at least twice, with finitely many exceptions for every actual triple. Otherwise the two higher roots both have marks divisible by that prime, which occurs only finitely often almost surely by the pair intensity and $`\sum_p1/p^2<\infty`$. For the same reason a joint divisibility test using a shear at the minimum level, even if a higher pair were not required to pass its own agreement test, differs from common agreement only finitely often. All such assertions hold at all triples simultaneously by countable exhaustion.

## 2. Projection and tails

Write $`\mathbb E_t`$ for expectation over the process and ordered pairs $`i,j`$ at different times in the window, normalized by $`c^2t^2`$. For squarefree $`h`$ use the following subset of roots in the window attached to the pair. Require agreement of the pair at every $`p\mid h`$, taking the empty set on failure. Include roots $`z`$ satisfying for all these primes

```math
v_p(z)\ge e_p,\qquad a_{z,p}+b_p p^{-e_p}u_p(z)\in p\mathbb Z_p.
```

All times are allowed for this subset. For any bounded nonnegative test of the subset, including the distinguished ordered pair and requiring the pair to be present, one has the following identity. Apply the indicated shears and divide all coordinates, including real time, by $`h`$ before the test. Its expectation under $`\mathbb E_t`$ equals $`1/h`$ times the expectation under $`\mathbb E_{t/h}`$ using the pair and **every** root in the smaller window above the same level cuts, without any congruence tests.

To see this, split the base pair by the values of its levels at the finitely many primes. Sum over the $`h`$ shear choices. For fixed levels and shear choices the transformation preserves the law. After transformation the original integrality of any retained root follows from its transformed integrality since its level was at least the chosen minimum. The pair is always retained after the level cuts. The normalization of the smaller pair integral contributes $`1/h^2`$ and the sum over shears contributes $`h`$. The uniqueness of the shear on the original pair avoids overcounting.

In particular for a prime $`p`$,

```math
\Pr_{t/p}\{R_{t/p}>A\}
  \le 2p\,\mathbb E_t[I_p 1_{\{R_t>A/2\}}]. \tag{1}
```

Indeed whenever the smaller window contains more than $`A`$ roots, at least half of its distinct-time ordered pairs have at least one member in the lower half by level, rounding the lower half up. This follows because for a submultiset of $`n`$ roots with multiplicities $`n_i`$ at its times, the ratio of the distinct-time ordered pair count to $`n`$ is $`n-\sum_i n_i^2/n`$ and is nondecreasing under adding roots. One may check this by differentiation in the one multiplicity being increased, since the derivative is $`1-2n_i/n+\sum_j n_j^2/n^2\ge0`$. Thus the top half contributes at most half the pairs. On the stated pairs more than $`A/2`$ roots survive the level cut, counting even roots at the two base times. Apply the subset identity.

## 3. Separated levels

When using valuation classes from [the clocks](../profile-clocks/clocks.md), read a level as the ordered pair of its class and integer offset, with classes ordered by eventual size of the centers. In this setup a shear at a given class acts on the marks in that class by their prescribed tags and fixes all higher classes, after restricting to that class and above. Lower classes are never inspected in that shear experiment. The joint law on the restricted classes is invariant by the triangular shear. The subset identity and all ensuing estimates therefore apply. At equal classes use the usual tags and at strictly higher classes the perturbation is zero. The selected pair has a unique passing digit if it agrees. All sums over level choices are countable.

The projection for pairs of times and the full proof of the dichotomy use [the cluster argument](cluster-levels.md). No extra moment condition on the number of roots at one time is required.
