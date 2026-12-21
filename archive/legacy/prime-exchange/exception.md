# The exceptional sets after a pair lift

[Main results and proof index](README.md)

## 1. A projected exceptional function

Use both lists of [Theorem 1](README.md#1-two-lists), still with the slow labels in $`[B/L,LB]`$ for fixed $`L`$. Let $`J`$ be an average of indicators on the time circle with $`O_{k,\epsilon}(NB)`$ boundary points and

```math
0\le J\le1,\qquad \int J\le\eta.
```

Fix a schedule with product $`Q`$. Write

```math
Z_J(t)=Q\sup_M P_{QM}J(t/Q),
```

where $`M`$ runs over all integers with prime factors among those of $`Q`$. This is periodic in $`t`$ with period one. At fast labels count any selection $`X`$ from the retained hits, still selected by label and numerator gcd, in the centered box of phase radius $`R/N`$. We show

```math
\int X Z_J\le
  Q\,2^k\sqrt{\eta}\ \mathbb E X+o_{k,\epsilon}(1). \tag{1}
```

All implied constants may depend on $`C,L,R`$.

In fact choose $`\Delta`$ with $`N\Delta\min Y\to\infty`$ and $`NB\Delta\to0`$, possible by (2) of Theorem 1. The average $`\widetilde X`$ over translates of size at most $`\Delta`$ satisfies
$`\|\widetilde X-\mathbb E X\|_2=o(1)`$ by the [small boundary averaging proof](../scale-mass/README.md#4-averaging-inside-a-set-with-few-boundary-points). This uses the condition on the fast pairs and the cap at common centers. Enlarge the sets in $`J`$ by $`\Delta`$ to form $`J^+`$, increasing the integral by $`o_{k,\epsilon}(1)`$. Then $`Z_J(t)\le Z_{J^+}(t+s)`$ for $`|s|\le\Delta`$.

The supremum as a function before substitution $`t/Q`$ has period $`1/Q`$. Its $`L^2`$ norm is at most $`2^k\|J^+\|_2`$ by the [iterated maximal inequality](projections.md#2-many-cuts). Thus

```math
\int X Z_J\le\int \widetilde X Z_{J^+}
  \le (\mathbb E X+o(1))\,Q2^k\sqrt{\eta+o_{k,\epsilon}(1)}.
```

This proves (1), taking $`N`$ to infinity first.

## 2. All arrays needed at the target

At a fixed full schedule, type and product $`Q`$ in that schedule use the [array recovery](transport.md#4-reading-the-array-back-at-the-target) on each retained fast label and its numerator. Write $`J_{w^*}`$ for the resulting function in [the rectangle estimate](rectangles.md#1-statement). Let $`X`$ count all the retained fast hits in a fixed centered box $`[-R,R]`$ in scaled error. Then

```math
\lim_{k\to\infty}\limsup_N
\mathbb E\sum_{v\ {\mathrm{counted\ in}}\ X}
\min\left(1,\sum_{\mathrm{schedules,\ types,\ products}} Z_{J_{w^*}}(t)\right)=0.
\tag{2}
```

For each term in the inner sum, first split $`X`$ by the full zero-one array, a finite partition for fixed $`k`$ independent of $`N`$ in its number of parts. Each part still uses only label and numerator gcd. Use (1) with (3) of the rectangle estimate, summing the leading terms with the means of the parts. These means sum to $`\mathbb E X=O(1)`$.
The upper limit for that term is therefore $`O(Q\,2^k\exp(-e^{15k}/2))`$. The logarithms of the largest $`Q`$ and of the number of schedule, type and product choices are $`O(e^{12k})`$, proving (2).

The same vanishing holds after multiplying the outer sum in (2) by $`X`$. Indeed on $`X\le T`$ this follows for every fixed $`T`$, and otherwise the product is at most $`X^2`$ on $`X>T`$, handled by [uniform integrability at distinct centers](../cluster-pairs/README.md#1-the-theorems). This proves that assigning one array to each target **pair** instead of each single hit still gives negligible cost if we use only one schedule, type and product for each pair and the cost is the branch average of $`J_{w^*}`$. The branch average is at most one and also at most the corresponding $`Z_{J_{w^*}}(t)`$ by [Transport §4](transport.md#4-reading-the-array-back-at-the-target). Either label can be used for recovery as specified there, so we allow a factor two for the two orders.
