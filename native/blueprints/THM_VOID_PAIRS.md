# Two returns given a diffuse miss and centered lattices

[THM_VOID_PAIRS](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_VOID_CUT, THM_PACKET_PAIRS].** Use the [prime-power shift setup](LEM_VOID_PROJECTION.md). Suppose $`Y`$ has at most $`N`$ distinct speeds and meets each translated progression of length $`O(N)`$ in $`o(N)`$ speeds, uniformly at fixed length constant. Let $`H`$ be diffuse, $`|H|\le CN`$. Use the packet process of $`Y`$, its limiting intensity $`\kappa`$, and the centered observations $`\mathcal L`$ at all principal levels of a countable family. Extract jointly with $`F_H`$ and $`m(H)\to l`$. For bounded nonnegative packet scores $`f,g`$ supported on meeting fixed gates,

```math
\mathbb E\left[F_H\sum_{A\ne B} f(A)g(B)\mid\mathcal L\right]
  \le e^{-l}\kappa(f)\kappa(g). \tag{1}
```

This permits a different sequence $`H`$ for each fixed test of the theorem. The two roles may use different gates. The comparison is one-sided.

**Step 2 [uses LEM_ADELIC_PREFIX, INPUT_VOID_EXCHANGE].** As in Joint Records Step 2, first delete labels of negligible internal length so that all but $`o_J(N^2)`$ ordered pairs of $`Y`$ have reduced height $`>JN`$ for each fixed $`J`$. Use a common enlarged gate, replacing the speeds $`v`$ by $`dv`$ for its denominator $`d`$. This preserves the reduced heights and progression sparsity, since the integral preimage of a progression again lies in one of no greater length. The error and numerator are both multiplied by $`d`$. Thus use integral numerators and bounded error intervals without changing the time of $`H`$ or the lattices.

It suffices to test the last letter of a word of fixed length $`j+1`$ in this gate. As anchor $`a/v`$ it must have exactly $`j`$ earlier members of its fiber. The earlier letters and residues are determined by the labels, the earlier membership pattern and the anchor data, as in [Prefix](LEM_ADELIC_PREFIX.md). Mesh the absolute and signed error $`z=N(vt-a)`$ within the gate. At fixed mesh value require that no later fiber member $`w`$ have $`|z|w/v`$ within the gate. This condition only tests a fixed list of later labels for absence. Approximating it from the smaller absolute value loses at most one mesh interval on either side per numerator, since there is just one threshold for the first later member. The integrated error is $`O(\text{mesh})`$ by summing over anchors. For fixed length the other coordinates use ratios at most one, so continuous scores can be meshed uniformly with fixed residue precision. All approximations pass by the enclosing square uniform integrability, first truncating word lengths by Prefix Step 2.

**Step 3 [uses 2].** Each role now has an interval per label and a zero-one test, at most one label per center, by its prescribed rank. Approximate bounded weights by finite positive sums of indicators. Each such test uses just $`v,\gcd(a,v)`$ and the reduced numerator $`a/\gcd(a,v)`$ modulo a fixed common level $`m`$. These determine even the other residues at a fiber, by dividing out the reduced denominator before multiplying. This is [the assignment convention](../../archive/legacy/pair-amplification/README.md#1-the-lists). Moreover, each test is a difference of two downward prefix tests. Combine absence of later specified members with the test

```math
|P|<j\quad\text{or}\quad (|P|=j\text{ and the prescribed predicate holds}),
```

then subtract the same absence times $`1_{|P|<j}`$, where $`P`$ consists of the earlier members. Each term has bounded multiplicity per center and the same unconditional product calculation as [Joint Records Step 3](THM_PACKET_PAIRS.md). The extra absence is read by the very same gcd data. We use this subtraction **only** to transfer through lifts with vanishing absolute error. In all one-sided comparisons the original nonnegative rank test is used.

**Step 4 [uses 3, INPUT_VOID_EXCHANGE].** Let $`D_s(R)`$ count ordered pairs at different centers with the role intervals divided by $`s`$, restricted to any fixed finite Boolean combination $`R`$ of label rectangles. Write $`w(R)=\lim |R|/N^2`$ on extraction. For nonnegative frame products $`F`$ at level $`m`$ as in the shift setup we prove

```math
\mathbb E[D_1(R) F_H F]\le e^{-m(H)}\,\mathbb E D_1(R)\,\mathbb E F+o(1). \tag{2}
```

Induct on the number of frames. With none use [Diffuse Exchange Theorem 3](../../archive/legacy/diffuse-exchange/README.md#2-conditional-pairs), with size parameter $`N/K`$ for the void radius $`K/N`$ as in the shift setup, and time modulo the fixed common level. All observation periods divide $`N!`$ eventually. We have $`\mathbb E D_s(R)\ll |R|/(sN)^2`$ by the distinct-center bound and $`s^2\mathbb E D_s(R)=\mathbb E D_1(R)+o_s(1)`$ by the marked product calculation.

**Step 5 [uses LEM_VOID_PROJECTION].** Fix $`\delta\in(0,1/2)`$. Use primes $`p\equiv1\bmod m`$ above a large cutoff, each fixed before the list limit. For such a prime put

```math
e=\min_i\nu_p(g_i),\qquad b(v,w)=\min(\nu_p(v),\nu_p(w)).
```

These values can depend on $`N`$. Split a cell of pairs $`R`$ as follows, sending only the pairs satisfying the cut to its selected child.

* If $`b>e`$ holds on at least a $`\delta`$ fraction of this cell, select those pairs and use shift (2) of [Prime-power shift](LEM_VOID_PROJECTION.md) at $`h=e+1`$. A frame factor is removed, with its Haar mean paid. Apply the induction hypothesis on that child.
* Otherwise, if for some $`1\le h\le e`$ more than $`\delta N`$ members of $`H`$ have valuation below $`h`$ and $`b\ge h`$ on at least a $`\delta`$ fraction, select those pairs. Use the same shift at $`h`$. All frames stay, while the selected child keeps only $`H'=H\cap p^h\mathbb Z`$ and pays $`e^{-m(H\setminus H')}`$.

In both cases $`m(H)\le m(H')+m(H\setminus H')`$, giving the right sign for (2). The sibling keeps the original tests. Each split is by a rectangle. At a node one only needs the least $`h`$ with the required population loss, if any. Pass to limits of the fractions, for countably many fixed primes and finite histories; zero-mass cells cost nothing.

**Step 6 [uses 5].** Stop a path at depth $`L`$. Unfinished paths have at most $`J=\lfloor C/\delta\rfloor+1`$ selected edges because each continuing selection removes $`>\delta N`$ labels. Their total normalized mass is bounded by

```math
\sum_{j=0}^J\binom Lj(1-\delta)^{L-j}
```

for $`L\ge J`$, which tends to zero. Thus take $`L`$ large first, then the prime cutoff large enough that all $`2^{L+1}`$ possible shift errors together cost at most $`\delta`$. Induction is applied only finitely many times at fixed primes. At a terminal cell where no cut works take, for each large $`p`$, the largest $`0\le h_p\le e`$ with $`|H\setminus p^{h_p}\mathbb Z|\le\delta N`$, and put $`H_p=H\cap p^{h_p}\mathbb Z`$. Then

```math
w(R\cap\{b>h_p\})\le\delta w(R).
```

Indeed use the first cut for $`h_p=e`$ and the second at $`h_p+1`$ otherwise. Here $`H`$ is the list currently at the node.

**Step 7 [uses 3,6].** Average over finite prime blocks with lower endpoint and reciprocal mass tending to infinity, with weights proportional to $`1/p`$, taking $`N`$ to infinity first. Denote this average by brackets. At the terminal cell the [simultaneous lift](../../archive/legacy/cusp-pairs/lift.md#3-a-common-restriction-for-one-product-of-tests) gives

```math
\mathbb E[D_1(R) F_H F]\le
  \left\langle p^2\mathbb E[D_p(R) F_{H_p}(pt) F(pt)]\right\rangle
  +O(\delta w(R))+o(1). \tag{3}
```

Here $`F(pt)`$ evaluates the frames at $`pt`$. We detail the transfer, since using the wrong side of a void comparison could reverse the bound.

Insert the displacement divisibility weights of [Cusp Pairs §2](../../archive/legacy/cusp-pairs/lift.md#2-a-narrow-count-tail) at the target. Omitting $`b>h_p`$ costs $`O(\delta w(R))+o(1)`$ by its CRT second moment on label-dependent prime subsets and the per-pair bound. On $`b\le h_p`$, the shift $`mu/p^b`$ preserves the frame tests and all tests in $`H_p`$. Drop the low labels from the target miss. This is an upper bound, and its new multiplier on the lift is exactly $`F_{H_p}(pt)F(pt)`$ at the source.

**Step 8 [uses 7].** For precision, the averaged transport works with an arbitrary multiplier between zero and one on these retained lifts. For each pair of downward masks in Step 3 the target pair indicator is bounded by the source one off the bad numerator set of Joint Records Step 5. Its exceptional cost is $`o(1)`$ there, also for the extra absence tests, since *all* co-labels are preserved from source to target off that set. With multiplier one the two masses agree up to $`o(1)`$ in the block average: apply the CRT argument with $`b\le h_p`$ and the unconditional marked product calculation to this rectangle restriction at fixed $`p`$. Thus the integrated absolute difference on lifted pairs tends to zero. Sum the finitely many differences to transport the exact rank tests. The source restriction can now be dropped inside $`R`$ by positivity, proving (3).

**Step 9 [uses THM_DIFFUSE_PACKETS].** Replace $`F(pt)`$ in (3) by its mean over the new prime lines given the old frames. Apply the [centered remainder argument](../../archive/legacy/cusp-pairs/lift.md#4-the-prime-means) with the following addition. In each fixed block record the membership bits of all $`H_p`$ on the diffuse labels. Each $`F_{H_p}(pt)`$ is a function of their packet process, reading $`pn\in\widehat{\mathbb Z}`$ and $`|pz|\le K`$. These bits are independent **as a vector from the frames** at all the required prime levels by [Diffuse Packets](THM_DIFFUSE_PACKETS.md), with the fixed size convention of Prime-power shift Step 4. Thus after additionally conditioning on this vector the centered prime differences multiplied by the corresponding bits remain independent, centered and bounded in the limiting frame law. Their maximal partial sums on $`[Q,2Q)`$ still have sixth norm $`O_F(\sqrt Q)`$.

Use the cap on enclosing distinct centers and the narrow tail exactly as in Joint Records Step 6. Restricted label pairs and retention tests are now independent of the prime, and the error intervals cut out intervals of primes. This gives the summable $`O_{F,B}(Q^{-1/6})`$ estimate at cap $`B`$. For the remaining prime means subtract the product Haar mean of $`F`$. After expansion into centered products each term costs $`o(1)`$ by [Grid Witness §§2–3](../../archive/legacy/grid-witness/conditional.md#2-prime-averages): in this absolute estimate we may discard the diffuse bit, using the ordinary cap and the grid-witness escape estimate. It suffices throughout to take continuous compact tests and constants for frame approximation.

**Step 10 [uses 4,9].** The multiplier left outside the bracket is the nonnegative product Haar mean. For every fixed prime the new list $`pH_p`$ is diffuse with the same internal mass as $`H_p`$. By the unconditioned-frame case of (2) at the narrowed intervals,

```math
p^2\mathbb E[D_p(R)F_{H_p}(pt)]
  \le e^{-m(H_p)}\mathbb E D_1(R)+o_p(1).
```

Since $`m(H_p)\ge m(H)-2K\delta`$, this proves (2) on terminal cells up to $`O(\delta w(R))`$ in upper limit. Sum over disjoint leaves and send $`\delta`$ to zero, completing the induction. By Steps 2–3 the result holds for packet scores. The inequality for nonnegative products extends by measure comparison on finite frame rectangles and exhaustion, and to the packet sigma field by the same finite-window argument as in Joint Records. This proves (1).
