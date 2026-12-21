# Repeated rectangles

[Results](README.md) · [Common primes](agreement.md) · [The linear graph](graph.md)

## 1. The roots of one gap

Use the ordered process and $`A=R\cap C`$. Suppose $`A`$ is nonempty and work in its real component and ordinary cell. Recall that $`A`$ has positive rate there by [Ordering §1](order.md#1-the-selections). For any positive gap $`h`$ observed in $`A`$, let $`T_h`$ be the sublist of roots in $`A`$ with a partner in $`A`$ at this gap. This sublist has positive rate by countability of the gap space $`U=U_R`$ in the component. Its time differences span $`U`$ over the rationals almost surely.

To see the last assertion, lift to the [stationary hidden positions](rules.md#1-the-best-simultaneous-prediction) of $`R`$. One may do this in an ergodic extension over the present component. Indeed join the ergodic lift of the marked coset with the full component over that marked factor, then take ergodic components. Both specified marginals are unchanged. Some bounded ball of the real hidden quotient contains a positive rate of the roots in $`T_h`$. Their times are unbounded almost surely by the ergodic theorem. For any two of these roots, their time gap $`k`$, viewed as a vector in $`U_\mathbb R`$, satisfies

```math
k=k_{\mathrm{time}}u+O(1). \tag{10}
```

Here $`k_{\mathrm{time}}`$ is its physical value. In fact the difference between the two sides without the error lies in the kernel of physical evaluation and has bounded image modulo $`\mathbb R u`$. The quotient map on that kernel is an isomorphism.

Thus if a rational linear form vanished on all these gaps it would vanish on $`u`$, impossible for a nonzero form by rational independence of the drift coordinates. This proves the span assertion, including on the original process on forgetting the lift. The same proof applies to $`A`$ itself. All tests for the roots of a gap can be made together by countable exhaustion within the component.

## 2. Opposite edges

Two occurrences of the same time gap within $`A`$ have rationally proportional finite displacements. Indeed they agree at infinitely many common primes by [Lemma 3(1)](agreement.md#3-synchronization-and-a-span-restriction). Both displacements lie in $`U_C`$, so [the common-prime criterion](../finite-frames/README.md#2-consequences) applies to the single finite coset $`C`$.

Write $`x`$ for a time in $`T_h`$ and $`z(x)`$ for its finite position. In particular all the differences

```math
v(x)=z(x+h)-z(x)
```

lie in one rational line $`L\subset U_C`$. For two distinct roots $`x,y`$, apply the same observation to the two occurrences of the signed time gap $`y-x`$. The two differences

```math
z(y)-z(x),\qquad z(y+h)-z(x+h)
```

are rationally proportional. Their difference belongs to $`L`$, as it is $`v(x)-v(y)`$. Thus $`v(x)=v(y)`$ whenever $`z(y)-z(x)\notin L`$.

The finite positions of the roots cannot all lie in one translate of $`L`$. Otherwise all their differences are nonzero rational multiples of each other, so the prime agreement sets agree up to finite differences. By §1 finitely many of these pairs have time gaps spanning $`U`$. This contradicts [Lemma 3(2)](agreement.md#3-synchronization-and-a-span-restriction). Consequently, even when $`z(y)-z(x)\in L`$, we can compare both to a third root outside that translate. Thus all values $`v(x)`$ are equal.

## 3. Exact recurrence

In a real component, for fixed observed $`h`$ the common value of $`v(x)`$ is a measurable translation-invariant variable, hence constant almost surely. One may read it at the first root of $`T_h`$ after zero. Since these roots have positive rate, the displacement $`(h,v(x))`$ is recurring as an exact displacement. This holds simultaneously for all the observed gaps within $`A`$. The real component projects to a real component of the original process in the cell, so the very same displacement is an atom there too by domination of the sublist count by the full count.

Every member of $`Y_R\cap Y_F`$ lies in one of the countably many intersections under consideration. Each occupied intersection has infinitely many points in the ordinary cell. This gives the reverse inclusion to (3). The same result applies on every ordinary translate and on each enlarged cell by scaling, completing the proof of [Theorem 1](README.md#1-the-three-recurrence-tests).
