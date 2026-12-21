# The pair comparison with winners

[Main results and proof index](README.md)

## 1. The unconditioned integral

We prove [Theorem 1](README.md#1-two-lists). In the second line of (3), rectangles have the stated formula by [the marked pair estimate](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers). In more detail the intersection at a specified numerator displacement has the kernel of overlap of two intervals. After rescaling by the longer length and dividing by the shorter, using the enclosing intervals at radius $`R`$ for these scales, the kernels are uniformly bounded in supremum, support and variation. Thus the partial summation proof applies on either side of displacement zero. The allowed factors depending on the ordered labels do not affect the error bound. The contribution from pairs of small reduced ratio is negligible by (2) and the raw distinct-center bound. See also [the arbitrary interval argument](../joint-moments/prime.md#6-arbitrary-intervals-and-sublists). Approximating continuous functions by rectangle sums gives the result for equicontinuous families. Conversely it suffices to prove the upper comparison for equicontinuous nonnegative functions, since any allowed rectangles have such majorants with arbitrarily small fixed area error, uniformly over the rectangles.

The comparisons extend by the same approximation to uniformly bounded nonnegative functions admitting uniformly equicontinuous majorants and minorants on a fixed box with arbitrarily small uniform integral difference. For example one can allow uniformly Lipschitz pieces separated by boundedly many straight lines in the box, with arbitrary values between zero and a fixed bound on the lines, by using upper and lower continuous envelopes on a small fixed mesh.

## 2. Projecting the slow test

First take all $`h/B`$ in a fixed compact interval. Fix $`\epsilon>0`$ and take subsequences with the limiting slow process in [Rectangles §2](rectangles.md#2-the-slow-process-and-deleting-influential-points). Use the schedules and types of [Transport §1](transport.md#1-a-schedule-for-each-ordered-pair). Errors below denoted $`o(1)`$ vanish with $`N`$ and then $`k`$, for fixed $`\epsilon`$.

Omit the discarded pairs at cost $`o(1)`$. Work in the source coordinates of [Transport §2](transport.md#2-the-lift-identity) separately for each ordered pair of labels and each schedule. In these coordinates, for every source pair, take the uniform average over products $`Q\in\mathcal Q'`$ and then over $`j\bmod M_Q`$. The further multiplier is $`|\mathcal Q'|Q`$. Up to total error $`o(1)`$ we may use instead $`|\mathcal Q'|Q_0`$ and the common test

```math
\Phi_{vw}(Q_0 e_1,Q_0 e_2),
```

where $`e_1,e_2`$ are the scaled source errors. Indeed use $`1\le Q/Q_0\le e^{1/k}`$ and uniform continuity. Work throughout on the enclosing box with source radius $`(R+1)/Q_0`$. The source mass with the displayed common multiplier and without tests is bounded in total by Transport §2.

By [Transport §3](transport.md#3-what-happens-to-the-two-numerator-tests) replace the two retention tests in the source formula by

```math
c_w\,w^*_Q,
```

where $`c_w`$ is the unchanged source test of the lower or second label, independent of $`Q`$, and the other array is determined by the first label and its source gcd. The total error is $`o(1)`$. Now the only function of $`j`$ is the slow miss indicator. Thus the integrand in the uniform product average, omitting the common factors, is

```math
w^*_Q P_{M_Q}F_H(Qu).
```

By [the projection inequality](projections.md#2-many-cuts) it is bounded above in this integral, up to total error $`o(1)`$, by

```math
w^*_Q e^{-m(H)} e^{m(H_Q)}F_{H_Q}(Qu), \tag{4}
```

where $`H_Q`$ is formed at thresholds $`a_p=\nu_p(g)`$, with $`g=\gcd(v,w)`$.

For the exceptional event in this step, observe that if the projection bound fails at $`Qu`$, **every** lift $`t=Qu+j/M_Q`$ lies in the common exceptional event of that result. Charge the loss with its factor $`c_w w^*_Q`$. Restore the original two retention tests at cost $`o(1)`$, using the bounded size of the loss. The inverse lift then bounds the charge by a constant times the target retained pair count on that exceptional event, with an enlarged fixed error box. This is negligible by [uniform integrability](../cluster-pairs/README.md#1-the-theorems). In particular the cost is taken once over all the schedules.

## 3. Comparing the product averages

For a fixed source pair use [Rectangles (2)](rectangles.md#1-statement) on (4) at time $`u`$ with the full array $`w^*`$. This bounds its product average by

```math
e^{-m(H)}\mathbb E_{Q\in\mathcal Q'} w_Q^*
  +O_C\left(\epsilon+b_*+
  \mathbb E_{Q\in\mathcal Q'}[w_Q^*]\,J_{w^*}(u)\right). \tag{5}
```

This bound is pointwise. The array can vary with the source pair. The cost of $`\epsilon`$ is $`O_{C,R}(\epsilon)`$ by the source mass bound, and $`b_*`$ costs $`o(1)`$ by [the schedule estimate](transport.md#1-a-schedule-for-each-ordered-pair).

For the last term in (5), restore the common factors including $`c_w`$. The branch once more has the two tests $`c_w w_Q^*`$. At total cost $`o(1)`$, exclude the exceptional source numerators of Transport §3, restore the actual target retention tests, and bound by the sum over retained target pairs in a fixed enlarged error box. On each remaining branch the array is recovered from the target as in Transport §4. Consequently the exceptional cost is negligible by [the estimate for all the arrays](exception.md#2-all-arrays-needed-at-the-target).

Finally the main term of (5), integrated with the common factors, gives at most

```math
e^{-m(H)}\mathbb E D+o(1)
```

by reversing the lifts with no slow test. This uses the same replacements of the two retention tests, common multiplier and common error test, and nonnegativity for the omitted pairs. Send $`\epsilon`$ to zero. The [slow Poisson law](../poisson-rows/README.md#1-the-law) gives $`p_N(H)=e^{-m(H)}+o(1)`$.

For general tight slow lists restrict first to $`[B/L,LB]`$ and increase $`L`$. The restricted miss indicator bounds the original from above, and the difference of the probabilities is at most $`2/N`$ per omitted label. Since $`\mathbb E D`$ is bounded, this proves (3).
