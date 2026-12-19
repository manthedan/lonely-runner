# Combining the estimates at arbitrary heights

[Theorems](README.md) · [Relations](relations.md) · [Quadratic range](quadratic.md)

## 1. Rectangles admitting polynomial normalization

Continue with (3) of [Relations](relations.md#1-geometry-and-repeated-centers). Use a fixed $`0<\epsilon<1/10000`$. Suppose a submeasure $`\chi\le\mu`$ of total mass bounded below by a positive constant is supported on

```math
D\le N^4,\qquad
\max(w_x,w_y,w_z)\le N^\epsilon. \tag{17}
```

Then there is a rectangle $`R_*`$ with $`\chi(R_*)`$ bounded below by a positive constant, such that each of its three lists partitions into at most $`N^{\epsilon+o(1)}`$ groups. On every resulting product of three groups a common positive rational multiplier takes all the labels into $`[N^{24}]`$.

We detail this variant of [the common denominator argument](../central-unbounded/anchored.md#1-a-common-denominator-on-a-full-exponent-family). The mass on each fixed pair is $`O(N^{-2})`$ by (4) and the cap. Iteratively remove labels of remaining incident mass below $`a/N`$ until none remain. Take $`a`$ sufficiently small that at least half the original mass remains, possible by the list size bound. Fix a surviving label $`v_*`$ in the first position. It has $`\gg N`$ surviving neighbors in the second position. Keep all remaining triples through these neighbors, still of total mass $`\gg1`$. Every participating label $`v`$ is at distance at most two from $`v_*`$ in the original surviving pair graph. Each edge ratio has reduced height at most $`N^4`$ by (17), so

```math
v/v_*=p_v/q_v,\qquad \gcd(p_v,q_v)=1,\qquad
p_v,q_v\le N^8.
```

Use the labels participating in these triples. For a sufficiently slowly decreasing $`\kappa\to0`$ let $`P`$ be the least common multiple of prime powers dividing at least $`\kappa N`$ of the denominators, with the three positions counted separately. We have $`\log P\ll\kappa^{-1}\log N`$ by summing the logs of the denominators. Take $`\kappa`$ slowly enough that $`\tau(P)=N^{o(1)}`$, by the divisor bound at each fixed $`\kappa`$ and diagonalization.

In any pair of positions the sum over label pairs of the log weights of prime powers dividing both denominators but not dividing $`P`$ is $`O(\kappa N^2\log N)`$. Each power of the first denominator, of weight $`\log p`$ at prime $`p`$, has fewer than $`\kappa N`$ partners if omitted from $`P`$. By the pair cap we can discard $`o(1)`$ mass to make the log weight at most $`\sqrt\kappa\log N`$ on each pair in every remaining triple.

At a prime $`p`$, the exponent in $`q_x`$ is $`(\nu_p(v_*)-\nu_p(x))_+`$. Thus the number of powers of $`p`$ in $`q_x`$ but in neither other denominator is at most $`(\min(\nu_p(y),\nu_p(z))-\nu_p(x))_+=\nu_p(w_x)`$. The same holds cyclically. Hence for every participating label, for example $`x`$,

```math
\frac{q_x}{\gcd(q_x,P)}
  \le w_x N^{2\sqrt\kappa}\le N^{\epsilon+o(1)}.
```

Take the product of the three sets of participating labels as $`R_*`$. In each position there are at most $`\tau(P)N^{\epsilon+o(1)}`$ possible denominators. Group by their exact values. On a product with denominators $`q_1,q_2,q_3`$, multiplication by $`q_1q_2q_3/v_*`$ gives positive integers at most $`N^{24}`$, as claimed. The lower constant for $`\chi(R_*)`$ uses only the original lower mass and the fixed pair and size bounds.

## 2. Use on a normalized rectangle

The comparison (12) in [the quadratic range](quadratic.md#1-statement-at-polynomial-height) holds on $`R_*`$ and every subrectangle with the power error replaced by $`o(1)`$. Indeed partition into the at most $`N^{3\epsilon+o(1)}`$ group products of §1. The power error is summable, and the term $`O_K(\zeta)`$ times the triple count divided by $`N^3`$ adds over disjoint sets.

For precision, multiplying a product by a common positive rational factor $`p/q`$ in lowest terms multiplies $`M,G`$ by that same factor. All labels there are divisible by $`q`$. At new time $`\theta`$ average original scores over the $`q`$ solutions of $`qt=p\theta\bmod1`$. This preserves their means, the pair caps and the different-center condition, since changing the lift translates the numerators by a common integral multiple of the vector of labels divided by $`q`$. It also preserves $`\lambda\ne0`$ and $`M/G`$. Consequently (12) on the scaled labels applies to exactly our part of $`\mathcal Q`$.

## 3. Charging disjoint sets

Suppose (2) fails on one product of single bands. Make the negligible deletions in [Relations §1](relations.md#1-geometry-and-repeated-centers). Fix $`\rho>0`$ small enough that along a subsequence

```math
\mu(\mathrm{all})>\pi(\mathrm{all})+6\rho.
```

Choose $`\epsilon<1/10000`$ small enough for (7) there. Recall $`\mathcal H=\{M/G>N^{2+\delta}\}`$ and $`\mathcal Q=\mathcal H^c`$. We separate rectangles in two steps.

First apply [the arithmetic rectangle lemma](../central-unbounded/cuts.md#1-the-objective) just as in [the disjoint charging argument](../central-unbounded/charge.md#3-removing-whole-rectangles). Start with the whole region $`E`$. As long as $`\mu(E\cap\mathcal E_\epsilon)\ge\rho`$, one of the three violations of $`w_i\le N^\epsilon`$ at $`D\le N^4`$ carries mass at least $`\rho/3`$. Apply that lemma with this restricted measure. We have the elections by §1 of Relations, the pair cap and the interval and size bounds. There is a rectangle capturing at least a fixed positive mass from the violation for which on every subrectangle $`R'`$,

```math
\mu(R')\le\pi(R')+o(1). \tag{18}
```

This charges all scores there. Remove the intersection of this rectangle with $`E`$. The number of steps is bounded by the total mass bound from (4) and the positive gain at each step. Each actual removal is a disjoint union of boundedly many subrectangles of the rectangle just found, by the membership bits for earlier rectangles in each of the three positions. Thus (18) applies with total error $`o(1)`$ on the removed region. We are left with $`E`$ satisfying $`\mu(E\cap\mathcal E_\epsilon)<\rho`$.

On this $`E`$ use (7) once to get

```math
\mu(E\cap\mathcal H)
  \le\pi(E\cap\mathcal H)+2\rho.
```

For the quadratic range, set $`E'=E`$. While $`\mu((E'\cap\mathcal Q)\setminus\mathcal E_\epsilon)\ge\rho`$, use this restriction of $`\mu`$ as $`\chi`$ in §1. It satisfies (17) since $`\mathcal Q`$ implies $`D\le N^4`$ for all large $`N`$. Remove from $`E'`$ its intersection with the resulting rectangle. Again there are boundedly many steps, with each removal a bounded disjoint union of subrectangles by all preceding membership bits. Use §2 on each such subrectangle to charge its **quadratic part only**. The total error is $`O(\zeta)+o(1)`$, since the leading error in (12) is proportional to the number of triples charged. The final remaining quadratic part costs at most $`2\rho`$ in $`\mu`$, including the exceptional set left from the first step. All estimates here are uniform along sequences of the indicated choices, with further subsequences taken when needed.

Taking $`\zeta`$ sufficiently small gives a total upper bound below the supposed excess, a contradiction. This completes the proof of Theorem 3.
