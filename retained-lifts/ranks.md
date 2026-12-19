# Rank bounds for arbitrary gcd masks

[Main results and proof index](README.md)

We give a version of [Theorem 2](README.md) requiring only a count bound on the exceptions. This permits arbitrary retention masks depending on the label and the gcd. They need not be monotone, and several retained labels can share a center. Thus the theorem also applies where the longest retained interval at a center need not come from a monotone election.

**Proposition.** Suppose $`d(V)\to0`$ for these masks. For a fixed $`\xi>0`$ assume

```math
\#\{v:v>B\}\le(1/2-\xi)N,\qquad
  \sup_p\#\{v:p^{\nu_p(G)}\nmid v\}\le(1/2-\xi)N. \tag{19}
```

Then (2), (3) and [the obstruction at shared centers](obstruction.md) hold. In particular these conclusions always apply with $`B_*,g_*`$ as in [the rank definitions](heights.md#1-weighted-medians-and-the-standard-ranks), taking $`\xi=.01`$. The thresholds exist because ordinary hits almost cover.

## 1. The two comparisons

We explain the changes to the [retained bands argument](../retained-bands/README.md). For disjoint $`S,R`$ whose retained intervals together almost cover and with $`|R|\le(1/2-\xi)N`$, use **ordinary** intervals on $`R`$, electing their smallest label at each center internally. Their summed length is at most $`1-2\xi`$.

If $`\max S/\min R\to0`$ then $`S`$ still almost covers with its actual retained intervals. Indeed the [real separation proof](../retained-bands/comparison.md#2-two-useful-geometries) at displacement zero, with $`F`$ the actual miss on $`S`$, gives

```math
|F|\le \Pr(F\text{ and an ordinary hit on }R)+o(1)
  \le(1-2\xi)|F|+o(1).
```

That proof uses only the $`O(N\max S)`$ boundary points of $`F`$ and the internal election on $`R`$. The empty cases follow by the same length bound.

Likewise if $`F`$ differs by measure $`o(1)`$ from an event measurable in $`Qt\bmod1`$, and

```math
\Pr_{j\bmod Q}(\exists v\in R:Q/\gcd(Q,v)\mid j)=o(1),
```

the [divisor separation proof](../retained-bands/comparison.md#2-two-useful-geometries) at displacement zero gives the same bound. Here [the projection theorem](../projection-cuts/README.md#1-the-projection-theorem) applies to the internal election on $`R`$ with the displayed probability as an upper bound for its parameter $`\omega`$.

## 2. Real and prime tails

The [minimal retained sublist construction](../retained-bands/joint.md#2-a-minimal-retained-sublist) uses no mask assumptions. On such a $`U`$ the upper tail $`v/B`$ and every fixed $`p`$ tail $`p^{\nu_p(G)-\nu_p(v)}`$ are tight, by the same least populated strips as in [the simultaneous argument](../retained-bands/joint.md#3-the-simultaneous-theorem). In each comparison the part $`R`$ to be deleted fails one of (19) and thus has at most $`(1/2-\xi)N`$ labels. At a diverging valuation gap the [mask cap at a single prime](../retained-bands/bands.md#1-one-prime-gap) changes the true miss set only on a union of intervals at numerators divisible by the specified power of $`p`$. This uses only equality away from those numerators.

If a varying set of primes has reciprocal sum $`o(1)`$, only $`o(N)`$ labels in $`U`$ can fail any of its divisibility conditions. In fact imposing all of them simultaneously preserves retained almost coverage by [the small reciprocal sum argument](../retained-bands/joint.md#1-prime-sets-with-vanishing-reciprocal-sum) with the following change. Put $`a=(1/2-\xi)/2`$, reducing $`\xi`$ slightly first if necessary so $`a>0`$. While any single requirement fails on more than $`aN`$ current labels, impose it alone. Once all individual costs are at most $`aN`$, whenever the union of failures exceeds $`aN`$ impose a shortest prefix whose failures exceed $`aN`$. Each step before the last removes more than $`aN`$ and at most $`2aN`$ labels. At the last step impose all remaining requirements. The number of steps is bounded and §1 applies each time, since ignoring numerator valuations at these primes changes the union by at most twice their reciprocal sum.

## 3. The simultaneous weights

The [weights proposition](../retained-bands/weights.md) now applies after a single further change. Its §§1–2 use the individual and small reciprocal sum conclusions just established. If the random exponent argument there gave some $`cN/2`$ labels with a failure, choose in its §3 a shortest prefix with at least

```math
\min(c/4,a/2)N
```

failures. The excess over this level is $`o(N)`$ by the individual bound (12) there. This gives a positive proportion of failures and fewer than $`2aN`$ of them. The boundary strip still costs $`o(N)`$ labels. Capping the numerator valuations on $`S`$ changes its miss by $`o(1)`$ for the same reason as in that proof, independently of any monotonicity. The divisor comparison in §1 therefore gives the contradiction to minimality. The final minimax argument needs no change. This proves (9).

We now have all inputs to [the cut proof](cut.md). Use (1) with the additional $`2\sqrt{\tau_1}`$ allowance from [the arbitrary-mask comparison](perspective.md#3-arbitrary-functions-of-the-gcd). Since $`\delta\to0`$ there, all digit errors still tend to zero. This proves (3) and then (2). The same substitution gives the [shared-center extraction](obstruction.md).
