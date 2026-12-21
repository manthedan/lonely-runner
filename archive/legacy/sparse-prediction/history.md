# Extra observations with zero entropy

[Main results and proof index](README.md)

A process of return times is stationary in the real variable. We want to test its predictable probabilities against lattice coordinates available to the analyst. These coordinates will be absent from the actual prediction rule.

## 1. No new information about the future

Let $`R`$ be a stationary marked point process with locally finite counts in bounded time intervals on a countable exhaustion of its mark space. Assume standard Borel spaces throughout. Suppose $`Z`$ is another observation in a joint stationary law of $`(R,Z)`$, where subtraction of $`t`$ from the point times acts on $`Z`$ by a measurable invertible flow. Assume the time-one transformation $`S`$ on $`Z`$ has zero measure entropy. This means that for each finite measurable partition $`\mathcal Q`$ of the observation space, the Shannon entropy of the word of length $`n`$ observed along $`Z,SZ,\ldots,S^{n-1}Z`$ is $`o(n)`$.

**Lemma 1.** For any bounded measurable $`b`$, the conditional expectation

```math
\mathbb E[b(Z)\mid R]
```

belongs, modulo null sets, to the strict past of $`R`$ before every deterministic time. In particular the predictable compensator of $`R`$ in its natural filtration is unchanged if the entire observation $`Z`$ is supplied from the start. Both filtrations use the usual augmentation.

**Proof.** Write $`R_i`$ for the configuration on $`[i,i+1)`$ shifted back by $`i`$. First partition each $`R_i`$ by the same finite partition, obtaining $`P_i`$, and partition $`S^i Z`$ by $`\mathcal Q`$, obtaining $`Q_i`$. The pair sequence is stationary. The entropy rate of any finite stationary sequence $`P`$ equals $`H(P_0\mid P^-)`$, where the minus sign means all indices below zero. This follows by the entropy chain rule and convergence of the conditional probabilities given increasing lengths of past. In particular $`Q_0`$ is determined by $`Q^-`$, hence so is the entire sequence $`Q`$ by induction.

The entropy rate of $`(P,Q)`$ lies between that of $`P`$ and the sum of the two rates. Consequently

```math
H(P_0\mid P^-,Q)=H(P_0,Q_0\mid P^-,Q^-)=H(P_0\mid P^-).
```

The same identity holds for the block $`P_0,\ldots,P_{k-1}`$ in place of $`P_0`$ on the two outside terms, by stationarity and the chain rule. Equality of these conditional entropies implies conditional independence of the block and $`Q`$ given $`P^-`$, by strict concavity of the finite probability entropy. Thus

```math
\mathbb E[b(Q_0)\mid P]=\mathbb E[b(Q_0)\mid P^-].
```

Take increasing finite partitions generating the single-block observation space of $`R`$ and use convergence of conditional expectations. The partition $`\mathcal Q`$ can test any measurable set. We obtain the first claim before zero. Applying it at every negative integer with $`b`$ composed with the appropriate inverse transformation proves the assertion before every deterministic time.

Write $`A`$ for the natural compensator and $`M=R-A`$. To see the second claim, multiply any natural predictable test of bounded time and finite expected variation against $`M`$ by $`b(Z)`$. Its expectation still vanishes, since we can replace $`b(Z)`$ in this expectation by the natural past variable just proved. This gives the compensator identity for elementary predictable rectangles with the enlarged history by a monotone class argument. More explicitly, for a time interval $`(a,c]`$ it suffices first to use the unaugmented history through $`a`$ together with $`Z`$. For a test from the augmented history through $`a`$, use versions from the original enlarged history through $`a+1/n`$ on $`(a+1/n,c]`$. The omitted deterministic interval costs $`o(1)`$ by the stationary mean measure on finite windows. Complete and exhaust the windows. The measure $`A`$ remains predictable in the larger filtration, proving the lemma.

## 2. Entropy of the lattice observations

We use countably many coordinates on spaces

```math
G/\Gamma(m),\qquad G=\mathrm{SL}_D(\mathbb R)\ltimes\mathbb R^{D\times r},
```

as in [the local flow](../principal-sparse/flow.md#1-observations), and countably many fixed flags. Time one acts on each homogeneous space by left multiplication by a fixed unipotent matrix in the displayed extended matrix representation. The coordinate dimensions, matrices and levels may differ. For any invariant law on this product, the time-one transformation has zero entropy.

Here is a direct verification. Consider first any finite subsystem. Equip each group with a right-invariant Riemannian metric and each quotient with the corresponding quotient metric. Left multiplication by $`g^j`$ has Lipschitz constant at most the norm of $`\mathrm{Ad}(g^j)`$ in these coordinates. For a unipotent $`g`$ this is $`O((1+|j|)^b)`$ for a fixed exponent $`b`$, since both $`g^j`$ and $`g^{-j}`$ have polynomial entries. A polynomial bound therefore works for the whole finite subsystem.

Given a partition into $`k`$ sets and $`\epsilon>0`$, take disjoint compact cores in the sets of total measure at least $`1-\epsilon`$. Distinct nonempty cores are separated by a positive distance. Cover their union by $`n^{O(1)}`$ balls so small that each ball's images at times $`0,\ldots,n-1`$ have diameter below the separation. This is possible by the polynomial Lipschitz bound and finite-dimensional charts on the compact union. A single nonempty core requires no separation estimate. Record one initial ball for a starting point in the cores, and a default symbol otherwise. At each time the recorded ball determines the partition symbol whenever both the initial point and the current point are in the cores. Thus a symbol guessed from that record has error at most $`2\epsilon`$ by invariance. For $`2\epsilon<1/2`$, the word entropy is at most

```math
O(\log n)+n\big(H_2(2\epsilon)+2\epsilon\log k\big),
```

where $`H_2`$ denotes binary entropy. Indeed use the initial record, then the error indicator at each time, and the actual symbol in case of error. Divide by $`n`$ and let $`\epsilon`$ decrease to zero.

Finally any finite partition of the countable product can be approximated in probability by one on a finite subsystem. The same error-indicator estimate bounds its entropy rate by an arbitrarily small amount. Neither independence of the factors nor any assumption on entropy of the return process is used.
