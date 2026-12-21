# Conditioning on all the other frequencies

[Main result](README.md) · [Original profile theorem](../divisor-profiles/README.md#2-the-profile-theorem) · [The extension identity](../divisor-profiles/absence.md#2-testing-the-closure)

Work in the limiting record of [Divisor profiles](../divisor-profiles/marks.md), with mark intensity $`\rho`$. The divisibility probability of a hit is its frequency. Use the one-time record, or the union of two times with all expectations conditional on the displacement parameter as there. Call the subrecord of frequency one $`J`$. By a record on any other frequency set we mean its points, marks, inherited order and all induced subset probabilities. We state two consequences.

1. The conditional expected count of frequency-zero hits of any specified type given **the entire record of all positive frequencies** is its original mean. This holds also on the union of two times.
2. At **one** time let $`P`$ be the interior frequencies $`a`$ for which $`1/a`$ is not a prime power. The counts in disjoint Borel subsets of $`P`$ have independent Poisson laws of their respective means, conditional on the entire record of all other **positive** frequencies.

Thus the second assertion gives independence from the complementary positive frequencies, with no claim of independence from the frequency-zero counts. The first assertion makes no prime-power exclusion.

## 1. Expanding a test of the full record

Let $`M`$ be the matroid on any Borel set $`U`$ of interior frequencies, including all types at these frequencies. It is a direct summand by [the profile rank argument](../divisor-profiles/absence.md#1-a-direct-sum-over-frequencies). For a subset $`F`$ write $`b(F)`$ for the number of unordered bases of its restriction, counting the empty basis once. Use the inherited order. A broken circuit is a circuit with its least element removed.

For any measurable $`H(M,J)`$ of absolute value at most one we have the finite identity on each record

```math
H(M,J)=
  \sum_{\substack{A\subseteq M\\ A\ \mathrm{independent}}}
  \frac{H(F,J)}{b(F)}
\sum_{\substack{B\subseteq M\setminus F\\ B\ \mathrm{contains\ no\ broken\ circuit\ of}\ M/F}}
(-1)^{|B|},\qquad F=\operatorname{cl}_M(A). \tag{C1}
```

Here $`M/F`$ means the matroid contracted by $`F`$, with ground set $`M\setminus F`$. It has no loops, since $`F`$ is closed. For any nonempty loopless finite matroid the inner alternating sum vanishes. Indeed in the alternating sum over all subsets, cancel those containing a broken circuit by toggling the greatest possible head of such a broken circuit, as in [the absence identity](../divisor-profiles/absence.md#3-conditioning-on-absence). Eligibility at or above that head is unchanged. This works with parallel elements too. Thus only $`F=M`$ contributes in (C1) and the factor $`b(M)`$ cancels.

Each summand for a pair $`A,B`$ uses an independent set $`S=A\cup B`$ of $`M`$. The set $`B`$ is independent after contraction, since a circuit contains a broken circuit. For given $`S`$ and $`A\subseteq S`$, every test and weight in (C1) can be read from $`\operatorname{cl}_M(S)`$ and $`J`$. In particular any possible head of a broken circuit in $`B`$ belongs to the closure of $`B`$ after contraction, so it is visible there. Group the terms by $`S`$, using the order or symmetrizing over its $`|S|!`$ orderings. The sum of absolute values is bounded by

```math
\sum_{S\ \mathrm{independent}}2^{|S|}.
```

Its expectation is $`\exp(2\rho(U))`$ by the independent tuple formula. Here $`\rho(U)`$ includes all types.

## 2. Appending points

By [the extension identity (7)](../divisor-profiles/absence.md#2-testing-the-closure), any term of (C1) can be tested against one count at frequency zero, multiplying its expectation by the corresponding intensity. It can also be tested against counts of ordered independent tuples with given mark requirements at interior frequencies outside $`U`$, multiplying by the respective product of intensities. Indeed sequentially adjoin the new points as independent extensions, with the old closure in $`U`$ still recoverable inside the combined closure by the direct sum. The absolute bound in §1 with the corresponding mean factor or product gives integrability of all these expansions. This proves the same identities with $`H(M,J)`$ itself. Taking all interior frequencies as $`U`$ proves assertion 1.

For assertion 2, at one time the restriction to $`P`$ is almost surely free, meaning all its subsets are independent. Indeed each circuit has constant frequency. Equal frequencies in any pair come almost surely from atoms of the intensity by the pair formula. For each such atom in $`P`$ take a slowly shrinking actual band as in [the limiting construction](../divisor-profiles/marks.md#1-limiting-records). The labels there satisfy the homogeneous single and pair hypotheses of [the main theorem](README.md). Any original winner in the band remains elected on restricting to the band, so all the dependence tests of that theorem are absent in the limit. This excludes circuits simultaneously at the countably many atoms concerned.

Now take as $`U`$ the remaining interior frequencies. Ordered independent tuple counts on $`P`$ give the mixed falling factorial moments for disjoint mark sets. Conditional on $`M,J`$ all these moments agree with the independent Poisson moments by the preceding expansion. They determine the joint law by the nonnegative power series argument in [the proof of the main theorem](README.md#3-counts-and-colors). This proves assertion 2.
