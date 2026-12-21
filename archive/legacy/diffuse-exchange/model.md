# A Poisson representation using the actual list

[Main theorems and proof index](README.md)

## 1. A finite set of observations

Use the hypotheses of [the shifted comparison](shifts.md), initially with no event and a single copy. Let $`\mathbb A_f`$ be the finite adeles with additive Haar measure giving $`\widehat{\mathbb Z}`$ mass one. Its elements are tuples of $`p`$-adic numbers integral except at finitely many primes. On $`\mathbb R\times\mathbb A_f`$ use Lebesgue times this measure, denoted by $`\nu`$. For a sublist $`T\subseteq H`$ put

```math
U_T=\bigcup_{h\in T}\{(s,c): |N h s|\le1,\ h c\in\widehat{\mathbb Z}\}.
```

The set depends on $`N`$. Its measure is **exactly** $`m(T)`$. Indeed the cosets modulo $`\widehat{\mathbb Z}`$ are indexed by $`\mathbb Q/\mathbb Z`$, each of mass one. This identification follows by clearing a common denominator and using the Chinese remainder theorem. In the coset of $`z`$ the eligible $`h`$ are precisely those with $`hz\in\mathbb Z`$. The union of the corresponding real intervals has length $`2/(Nh)`$ at the least eligible $`h`$, or zero if there is none.

Write

```math
A_n(s,c)=(s,nc),\qquad R_y(s,c)=(ys,c),\qquad D_n=R_n A_n
```

for positive rational $`n`$ and positive real $`y`$. The first two maps scale measure on images by $`1/n`$ and $`y`$, respectively, so $`D_n`$ preserves it. For each positive integer $`n`$,

```math
D_n^{-1}U_T=U_{nT}.
```

Let $`Z`$ be a Poisson process of intensity $`\nu`$. For any fixed finite collection of positive integers $`n_i`$ and any sublists $`T_i\subseteq H`$, the two vectors

```math
\big(F_{T_i}(n_i t)\big)_i,\qquad
\big(1_{\{Z(D_{n_i}^{-1}U_{T_i})=0\}}\big)_i
```

differ in law by $`o(1)`$ in total variation. Indeed the probability of all ones on any subset on the right is exactly the exponential of minus $`m`$ of the union of the corresponding $`n_i T_i`$. On the left it is this value plus $`o(1)`$ by [the void law](shifts.md#4-several-ranges). Use inclusion-exclusion. This works along all sequences of sublists, so the error is uniform. Only a fixed finite number of bits is compared at a time. The process need never converge as $`N`$ varies.

## 2. The influence estimate with a moving window

Use $`U=U_H`$ and $`u=\nu(U)\le2C`$. For the upper comparison in (6) it suffices to consider sequences with $`u`$ bounded below away from zero. If $`u\to0`$, then $`p_N(H)\to1`$ and the unconditioned pair means are bounded. We can always pass to one of these cases on a further subsequence.

For the [influence estimate](../prime-exchange/influence.md#1-a-mark-and-an-integral-window) take the entire point $`z=(s,c)`$ as the mark, the measure $`\nu`$ in place of $`\tau`$ and $`A_n`$ for mark multiplication. We have

```math
A_n U\subseteq U\quad(n\text{ a positive integer}),\qquad
\nu(A_n E)=\nu(E)/n.
```

For the required divisibility estimate select the first witnessing $`h`$ at $`z\in U`$, in any fixed order, and put $`a_0(z)=hc`$. Its law under $`\nu|_U`$ is dominated by $`2C`$ times Haar probability on $`\widehat{\mathbb Z}`$. For a fixed $`h`$, allowing its full window, the finite gate has mass $`h`$, the real width is $`2/(Nh)`$, and $`hc`$ is Haar on the integer subgroup. Sum over $`h`$. Moreover if $`a_0(z)`$ is divisible by $`r`$, then $`z\in A_r U`$ using the same witness.

In detail, for sets of primes $`B`$ use $`K_B(z)=\sum_{r\in B}1_{A_r U}(z)`$ on $`U`$, $`L_B(z)`$ the number dividing $`a_0(z)`$ and $`H_B=\sum_{r\in B}1/r`$. For disjoint blocks with $`H_B\le2`$ and $`H_*=\sum_B H_B`$, the preceding domination and CRT give

```math
K_B\ge L_B,\qquad
\sum_B\int_U (K_B-L_B)\,d\nu=O_C(\sqrt{H_*}),\qquad
\int_U L_B^2\,d\nu=O_C(H_B).
```

For the middle estimate use $`\int_U K_B=uH_B`$ and the variance of the total divisibility sum under Haar. Thus (1) of the influence estimate holds uniformly for this moving $`U`$. The transition calculation in [§§3–4 there](../prime-exchange/influence.md#3-one-more-block) uses just these bounds, the two scaling properties and the bounds above and below for $`u`$. In particular its conclusion (2) is uniform here, including the subblock version proved in [Rectangles §2](../prime-exchange/rectangles.md#2-the-slow-process-and-deleting-influential-points).

## 3. The rectangular estimate

We give the modifications to [the proposition on rectangular averages](../prime-exchange/rectangles.md#1-statement). Use the same notation for schedules, splitting the slots into halves and writing $`Q=Q_1Q_2`$. The parameter $`k`$ is fixed before sending $`N`$ to infinity. Now $`b_*`$ can depend on the finite list and $`N`$, with the required average bound uniform by §2. Boundary counts in the proposition will be $`O_{k,\epsilon,C}(N\max H)`$.

Let $`Q^\circ`$ be the product of the lower endpoints of all full blocks of the schedule, so $`1\le Q/Q^\circ\le e^{1/k}`$. For $`I=1,2,12`$ put

```math
g_I(z)=\mathbb E_{Q_I} 1_U(A_{Q_I}z)
```

with full-block choices in those slots, and use $`g'_I`$ for subblock choices. For a point $`z`$ put $`z_0=R_{Q^\circ}z`$, **the same for every choice from the blocks**. Monotonicity of the real interval in $`|s|`$ gives

```math
D_Q z\in U\quad\Longrightarrow\quad A_Q z_0\in U.
```

For observation $`Q`$ keep the point only if

```math
g_{12}(z_0)\le\theta,\qquad
g_1(A_{Q_2}z_0)\le\theta,\qquad
g_2(A_{Q_1}z_0)\le\theta,\qquad \theta=e^{-Ak}.
```

Here $`A`$ is the constant in the rectangular estimate. Define $`b_*`$ to be the subblock average of the intensity deleted inside $`D_Q^{-1}U`$.

For each test $`I`$, fixing the complementary product $`Q_{I^c}`$, the intensity lost on average over $`Q_I`$ is at most

```math
\frac{Q_{I^c}}{Q^\circ}\int g'_I 1_{\{g_I>\theta\}}\,d\nu.
```

Indeed use the preceding implication and change variables to $`A_{Q_{I^c}}R_{Q^\circ}z`$. Since $`\int g'_I\,d\nu=u\,\mathbb E' Q_I`$, this is at most $`e^{1/k}u`$ times the ratio of the displayed integral to $`\int g'_I`$. These ratios are small on average by §2 using exactly the full-to-subblock threshold comparison in Rectangles §2. This proves the bound on $`b_*`$ with no real-scale factor.

For any retained point the proportion of full products reading it is at most $`\theta`$, and so is the proportion with one half fixed to its current choice and the other resampled. This follows from the three tests, since $`z_0`$ does not change. The integral of the full reading proportion is at most $`u`$ by invariance of $`D_Q`$. These are precisely the overlap, individual influence and total intensity bounds used for the fourth-power estimate and concentration in [Rectangles §3](../prime-exchange/rectangles.md#3-a-rectangle-estimate-in-the-poisson-law). The normalized means before deletion are one, because the observation $`Q`$ on $`T`$ has mean $`e^{-m(T)}`$. This proves (5) there for our representation with the same choices of constants.

Use the sample of labels and inclusion-exclusion in [Rectangles §4](../prime-exchange/rectangles.md#4-sampling-the-threshold-tests) unchanged. For each fixed sample the bad event before deletion is a function of finitely many ordinary miss bits, with the number bounded in terms of $`C,k,\epsilon`$. Its probability transfers with error $`o_{C,k,\epsilon}(1)`$ by §1, uniformly in samples, schedules and weights, even if the event as a subset of the finite cube varies with $`N`$. Each bit has $`O_{C,k}(N\max H)`$ boundary points by direct counting. We obtain (2)–(3) there. We will use also the fact that $`J_w`$ there is the sample average of indicators which are functions of the miss bits just described.

## 4. Completing the comparison with a faster list

For any prime $`p`$, exponent $`a`$ and sublist with all valuations below $`a`$, use (7) on subsets of the $`p`$ shifted copies, one in each residue class. This gives exactly the independent Bernoulli approximation in [Projections §1](../prime-exchange/projections.md#1-a-single-prime). Jensen's inequality, the maximal inequality and the finite approximations in §§1–2 there prove (3) there, allowing arbitrary exponents and simultaneous choices.

Suppose $`\max H=o(\min Y)`$. The [transport identities](../prime-exchange/transport.md) use (5) on $`Y`$ and impose no other requirements on $`H`$. The [exceptional set estimate](../prime-exchange/exception.md#1-a-projected-exceptional-function) uses the boundary counts established in §3, taking $`B=\max H`$. This is the only use of the slow speed bound there. Thus the [pair proof](../prime-exchange/pairs.md) applies with §§1–3 above and the projection result in this section in place of its slow process arguments. In its application of the schedule estimate, the possible $`N`$ dependence of $`b_*`$ is harmless because it is uniformly bounded by $`2C`$, and the estimates averaged over the schedules are uniform. The resulting upper comparison, the unconditioned calculation there and the [extension to fixed levels](../prime-exchange/residues.md) give (6) on the stated faster list. Multiplying the two lists by a fixed period $`D`$ preserves the hypotheses.

Equality on separated observed ranges in this case follows by [the separated two-count calculation](../pair-amplification/speeds.md#2-a-separated-pair-of-ranges). Indeed $`F_H`$ has $`o(N\min Y)`$ boundary points. Apply that calculation to the full box, then use the upper comparison for the given test and its complement as in §3 there.
