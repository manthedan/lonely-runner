# The two ends of a prime exchange

[Results](README.md) · [Local changes](local.md)

## 1. An observation supported on finitely many primes

Fix any event $`B`$ unchanged by real translations, by translations in $`K`$ and by all $`D_\ell`$ for primes $`\ell`$ outside a fixed finite nonempty set $`S`$. Count ordered distinct pairs with both times in a fixed bounded interval and labels in $`K`$, including the restriction to $`B`$. Imposing agreement of labels modulo $`p`$ multiplies this expected count by **exactly** $`1/p`$ for each $`p\notin S`$.

Indeed, count first on the whole group in the places outside $`S`$ and only on integral labels in $`S`$. Integrate out the coordinates in $`S`$ and any extra marks. The restricted pair density on the remaining group, including real time, is bounded by the original product law. The event is invariant under all translations in this group by conjugation. Thus the density depends only on the displacement. It is invariant under simultaneous positive rational dilations supported outside $`S`$, since they preserve the integral conditions at $`S`$ and preserve Haar measure on the remaining group. By [the invariant function lemma](../prime-entropy/white.md#1-invariant-functions) with modulus one this density is constant on each sign of the real displacement. This proves the assertion.

In particular this works on a failure of goodness at the place $`q`$ of [Local changes §1](local.md#1-definitions-in-one-coset), after specifying the value of $`J_q`$ and with $`S=J_q\cup\{q\}`$. It also works with the roles reversed. On the event specifying just invariant lists and invariant restrictions from the statement, product pairs hold up to a constant given by its probability, by [the invariant pair identity](../prime-layers/change.md#1-pair-measure).

## 2. The two marginals

In the weighted comparison (2) use uniform $`j'\bmod q`$ with any fixed lifts. This does not affect any lattice test. As in [the prime transfer](../finite-neighbors/transfer.md#1-the-exact-weights), the new ordered pair has weight

```math
\frac{a_{pq}}{A}\frac pq 1_{\{z_{y'}-z_{x'}\in qK\}}
\tag{5}
```

against the original pair law in the target variables, on the transformed window. This follows by summing over the $`p`$ root residues and averaging over the $`q`$ target residues. For upper bounds take the same fixed enlarged window throughout. We have $`p\asymp q`$, $`a_{pq}\ll(\log p)/p`$ and $`\sum_p a_{pq}\ll 1`$ by the prime number theorem, with constants depending on $`u,v`$.

An event on the source sample alone with probability tending to zero costs $`o(1)`$ in (2), and likewise in the target sample in (5). Indeed the sums of the weights over primes on each side differ in $`L^2`$ of Haar displacement in $`K`$ by $`o(1)`$ from bounded constants, by [the independent prime calculation](../finite-neighbors/transfer.md#2-restricting-the-tests). Use product pairs for this error, then integrability of the pair count on a fixed window.

The choices with $`p\in J_q`$ or $`q\in J_p`$ cost $`o(1)`$. Condition on the invariant lists and use their bounded sizes and the invariant pair identity, giving at most a constant times $`A^{-1}\sum_{n\ge\min(1,u)T}(\log n)/n^2`$. For the remaining choices we may assume both

* goodness at $`q`$ for the source,
* goodness at $`p`$ for the target.

For the first sum §1 over the possible $`J_q`$. The cost of failure is bounded by

```math
\frac{1}{A}\sum_{p,q}\frac{a_{pq}}{p}\,
\mathbb E\big[\text{pair count on failure at }q\big]=o(1),
```

using the harmonic bound on the $`q`$ marginal, [Local changes §2](local.md#2-an-ordinary-prime-step) and integrability. For the other use (5) and §1 with $`p,q`$ interchanged. The resulting weights are $`a_{pq}p/(Aq^2)\ll a_{pq}/(Ap)`$. These two estimates concern the **upward** prime at each end.

## 3. The other places and the lattice

Apply [the simultaneous enlargement lemma](../prime-layers/choices.md#2-large-primes-appearing-together) at the source for the entire possible set of $`q`$, and at the target for the entire set of $`p`$. These are typical events on samples alone, so §2 permits both. Take the cutoff $`M`$ there tending to infinity sufficiently slowly, with $`M\le\log T`$. The discarded primes in each dyadic interval $`[R,2R)`$ number $`O(M+\sqrt R)`$ for each list of users. These deletions depend only on invariant lists and cost $`o(1)`$ by the invariant pair identity and harmonic marginal bounds.

At the source the lemma says for $`D_q X`$ that $`K_\ell^+=qK_\ell`$ except possibly at one finite place, and the real body scales by $`q`$. The exception must be $`q`$ by goodness, since the module there has enlarged by index $`q`$ after undoing the scalar. Similarly for $`D_p X'`$ the only exceptional place is $`p`$. These two enlarged samples differ just by translation in $`K`$ by (3), so all their modules and real bodies coincide. In these common units,

```math
qK_\ell=pK'_\ell\quad(\ell\ne p,q),\qquad
qK_p=K_p^+\supset pK'_p,\qquad
qK_q\subset K_q^+=pK'_q.
```

The first strict inclusion has index $`p`$ and uses the majority hyperplane of the enlarged sample at $`p`$, by goodness at the target. This is the source hyperplane transported under multiplication by $`q`$ since $`q\notin J_p`$. Likewise the second strict inclusion has index $`q`$ and uses the target hyperplane transported by $`p`$. The enlargement of $`qK_q`$ is precisely the one specifying the source line.

Thus the target lattice divided by $`t`$, in source rational units, has the old local conditions except for restriction by the hyperplane at $`p`$ and enlargement by the line at $`q`$. Clearing a denominator $`q`$ gives the set inside braces in (4). Real vectors in these units have the same metric in the compensated frames before covolume normalization, since $`h'=th`$ and the real bodies compare by $`t`$. The index ratio is $`p/q`$, giving (4). The old vectors surviving at $`p`$ obey the indicated hyperplane test in the target by the second inclusion.
