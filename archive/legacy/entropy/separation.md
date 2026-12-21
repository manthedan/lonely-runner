# Combining layers with separated valuations

[Main results and proof index](README.md)

We finish [Theorem B](README.md#3-the-progression-case). Retain distinct tags for any finite collection of the layers in [Layers](layers.md), together with their $`p`$-adic speed coordinates. Take joint limits on the prescribed subsequence, refining it if necessary. All finite joint processes and their projections have the exact pair law by [Cluster pairs, Theorem 2](../cluster-pairs/README.md#1-the-theorems). We may take limits of all pairwise differences between the integer valuations $`m_N`$ of §2 there in $`\mathbb Z\cup\{-\infty,+\infty\}`$.

## 1. Classes with bounded differences

Group the finitely many layers by bounded differences of these valuations. Within one class use their smallest $`m_N`$ as the common valuation. All the differences in the class are eventually fixed integers. Consequently this replaces each speed coordinate $`u`$ by a fixed power of $`p`$ times that coordinate, retaining nonvanishing and integrality at the finite prime. Within the class the resulting process has a common value of $`\lambda`$ at each time and the shear law by the same finite calculation as [Layers §2](layers.md#2-normalizing-the-speeds-at-one-prime). Its full ordinary projection has finite entropy by the finite join bound over the layers. Tagging and grouping the ordinary roots at equal times are measurable operations on this join. Thus each class has all the conclusions of Theorem A. Its restrictions to disjoint $`\lambda`$-balls are independent given the Pinsker factor of any larger stationary system containing the class, by [Cells §2](cells.md#2-independence-over-zero-entropy-observations).

## 2. The smallest class and the other classes

Take the joint system of the finite collection of classes, with its time-one Pinsker factor $`\mathcal P`$. Let the smallest class have common valuation $`m_N`$. For every other class its common valuation $`m'_N`$ satisfies $`m'_N-m_N\to+\infty`$. In the joint limit the finite shear by $`b\in\mathbb Q_p`$ on the smallest class, acting as the identity on all other classes, preserves the law. Indeed shift the solenoid coordinate $`\beta_p`$ by $`p^{-m_N}b`$ at finite $`N`$. On a higher class this adds $`p^{m'_N-m_N}b\,u_N`$ to the root coordinate, tending uniformly to zero in $`\mathbb Q_p`$. On the smallest class it adds $`b\,u_N`$. This proves the joint assertion on compact windows by passage to the limit. The resulting transformations commute with real shifts, and hence preserve $`\mathcal P`$ as a sigma field.

Let $`f`$ be a bounded function of the smallest class restricted to one bounded $`\lambda`$-ball, and $`g`$ a bounded function of all the other classes. Put

```math
f^\circ=f-\mathbb E[f\mid\mathcal P],\qquad
F=\mathbb E[f^\circ g\mid\mathcal P].
```

Choose as many translates of the ball as desired, pairwise disjoint, by shears $`T_i`$. The functions $`f_i=f^\circ\circ T_i`$ are conditionally centered and pairwise orthogonal given $`\mathcal P`$. Moreover

```math
\mathbb E[f_i g\mid\mathcal P]=F\circ T_i
```

since $`g`$ is unchanged. For real functions, conditional Bessel's inequality gives

```math
\sum_{i=1}^k |F\circ T_i|^2
  \le 4\|f\|_\infty^2\,\mathbb E[g^2\mid\mathcal P].
```

For example subtract the conditional orthogonal projection of $`g`$ onto the $`f_i`$, using zero coefficient where a conditional square norm vanishes, and bound every such square norm by $`4\|f\|_\infty^2`$. Taking expectations and then $`k\to\infty`$ yields $`F=0`$. Exhausting the $`\lambda`$-balls shows that the smallest class is independent of the others given $`\mathcal P`$.

Apply the same argument in the subsystem of the remaining classes. Its conditional independence over its own Pinsker factor is also valid over the joint Pinsker factor, since the projection onto a subsystem of a zero entropy observation is measurable in the subsystem's Pinsker factor, as proved in [Defect §2](defect.md#2-the-conditional-law). Induction gives joint conditional independence of the classes.

## 3. Real times and the countable family

Within each class the restrictions to disjoint real time intervals are conditionally independent given its Pinsker factor by Theorem A, and the same projection argument permits conditioning on the joint Pinsker factor. Together with the independence of classes this proves independence across disjoint real time intervals for the finite collection. The conditional intensity in each class is supported on countably many times. Consequently the aggregate process has this same support property, using the union of these time sets and grouping roots with coincident times.

For the countable collection work with the tuple of layer processes on a common extraction. Finite systems retain the conclusions just obtained on conditioning on the Pinsker factor of the tuple. Exhaustion by finite systems therefore gives conditional independence for disjoint real time intervals of the entire tuple. For example first test finite products of bounded functions of finitely many coordinates, then use the monotone class theorem for the restrictions to the respective intervals. The union of all the supporting time sets is still countable.

The prescribed untagged return process is recovered by grouping the union of the layer processes and projecting away the extra labels. Indeed on any fixed compact range of speed, real time and finite coordinates, the expected number of omitted entries at finite $`N`$ is bounded by a fixed multiple of the omitted label fraction, by the raw intensity formula. This is arbitrarily small with finitely many bands and progressions. The same approximation works in the limit, first using continuous compact tests or continuity windows, by joint convergence with the given process. In particular there are no additional points outside the layer union. One may also retain the finite tags of the theorem.

The restriction of the resulting process to a real time interval uses only the tuple on that interval. Thus it inherits conditional independence across intervals and the countable time support given the tuple's Pinsker factor. Conditioning instead on its own Pinsker factor leaves this conditional law unchanged by [the projection argument](defect.md#2-the-conditional-law). Conditional independence of disjoint time restrictions and simplicity give the independent marked Bernoulli law on this countable support. To see this at each fixed value of the conditioning field, take the simultaneous conditional independence on disjoint rational intervals and shrink such intervals to finitely many distinct prescribed times, using finite mark windows. Then exhaust the time atoms and mark windows. The [tail argument](tail.md#1-the-two-tails) and [coverage conclusion](tail.md#3-conditional-coverage) apply verbatim. This proves Theorem B.
