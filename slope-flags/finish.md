# Integration with the dual sieve

[Main results and proof index](README.md)

We prove [Theorem 2](README.md#1-results) by giving the precise changes to [the dual sieve](../slope-dual/README.md#3-proof-of-theorem-2).

## 1. The long and short axes

Use the [geometric and central cuts](../slope-dual/geometry.md) and [the common-factor bounds](cofactors.md). Take $`\alpha>0`$ sufficiently small, in particular $`\alpha<1/(100s^2)`$. In Geometry §4 permit $`e\le X^{2s\alpha}`$ in place of $`X^{3\alpha}`$. The two conclusions at the end remain valid, also with $`X^{2s\alpha}`$ as the length threshold in the second. Indeed the relation height bound after multiplication for the witness is $`O_{C,\varepsilon}(rP X^{6s\alpha})<X^{1/2}`$ for large $`N`$. The [central estimate](../slope-dual/geometry.md#1-a-central-relation-is-expensive) needs only $`1<\mu\le2`$.

In [Long coordinates](../slope-dual/long.md) retain the division into long and short axes at $`X^\alpha`$, but omit the bound (1) of that chapter and its proof using the horizontal kernel. At least one axis is long, so $`k\le s-1`$. The projection onto the last $`k`$ coordinates has full rank by precisely the small-normal proof there, since the resulting vector has length $`O(X^{k\alpha})`$. The determinant gives $`e\ll X^{k\alpha}\le X^{s\alpha}`$. Thus the enlarged simultaneous geometric cuts apply. Keep the basis after extraction as there and the same full-rank proof in it. An arbitrary fixed number of additional proper linear exclusions on the dual rows is allowed by [Projection §2](projection.md#2-a-fixed-subspace-for-each-tail).

## 2. Order of the constants

Fix the allowed error, $`R,K`$ and the fixed data of Theorem 2. Take the small length and displacement cutoffs and the constants of the [common-factor argument](cofactors.md) to give the desired errors. The exponent $`A`$ for the logarithmic bounds is now fixed. Its choice in the estimate for $`e`$ uses only the size bound $`\log C_*=O(\log X)`$, independent of $`\alpha`$ and of the bin parameters, since $`C_*`$ divides a nonzero long coefficient of size at most $`U`$.

In [Projection](projection.md), [Quotient](quotient.md) and [Rank loss](count.md), all powers of $`T\log X`$ come from a bounded number of additions, products, fixed-dimensional minors, lattice volume bounds, and packing bounds, starting with $`T`$, $`(\log X)^4`$ and $`(\log X)^A`$. They are bounded by a fixed power depending only on $`s,A`$. In particular none depends on the prime cutoff exponent $`B`$, on $`\alpha`$ or on $`q`$. Take $`B`$ sufficiently large for all uses of the prime bound in those chapters, including the last summation. Then take $`\alpha`$ small enough that every power of $`T\log X`$ used there in the bound for a hit numerator error is $`o(N)`$, using $`T\ll X^\alpha`$ and $`X\le N^{1+o(1)}`$. These choices are compatible with §1.

Use the [integer profile parameters](../slope-dual/profiles.md#1-parameters-and-profile) with this $`\alpha`$, enlarging

```math
Y=(\log X)^{B+10}
```

and allowing the fixed block length $`R_0`$ to cover any bins meeting $`(T^{1/2},T^B]`$. This keeps $`m_0/m\to1`$ and the omitted harmonic weight $`O((\log X)^{-9})`$ used in [the concentration lemma](../slope-dual/entropy.md#1-statement). All estimates in those two chapters therefore apply. The power and prime cutoffs on the integer $`D`$ can be taken as there, with the constants chosen before $`q`$. All limits in $`N`$ are taken at each fixed $`q`$, and the lower bounds on the quantities $`T'_i`$ may be arbitrarily large fixed numbers at that $`q`$.

## 3. Completing the proof

Use [the unavailability test](../slope-dual/short.md#3-what-is-left-to-count), replacing its treatment of the last two short axes by the following argument. At a prime in the first $`m_0`$ bins dividing $`C_*r`$ and $`\ell`$, let $`i`$ be its first unit coefficient. On long axes retain the same exceptional-row condition. On short axes we have just excluded $`p>\max((T'_i)^B,(\log X)^B)`$ by [the uniform-time bound](count.md#3-an-estimate-at-uniform-time), with the stated dual exclusions. Since $`p>Y`$, there remain only $`p\le(T'_i)^B`$. For $`p\le(T'_i)^{1/2}`$ we have $`p\le M_i`$ in the box after extraction at large enough $`T'_i`$.

There may now be up to $`s`$ intermediate blocks $`((T'_i)^{1/2},(T'_i)^B]`$, one per short axis. In [the upper block estimate (2)](../slope-dual/profiles.md#1-parameters-and-profile) use $`.03t/s+B_q`$ per block. Its proof is unchanged, with the geometric sum depending on $`s`$. The combined loss in any prefix of length $`t`$ is at most $`.03t+sB_q`$. Thus the two available-prime lower profiles in that proof hold with a dimension-dependent multiple of $`B_q`$. In particular the coefficient $`1.85`$ for the combined prefix is unchanged. This also allows the admissible profile through the final empty bins.

The [box sieve](../slope-dual/finish.md#1-sieve-on-the-box) uses only the first unit coefficient on a long axis for the main sieve and the condition $`p\le M_i`$ for an extra specified prime on a short axis. Uniformity in the shorter coordinates there allows any number up to $`s-1`$. The [remaining summation](../slope-dual/finish.md#2-dividing-a-given-value) continues to give $`O(q^{o(1)}\delta)`$ since the concentration bound holds with arbitrarily small exponential dependence on the profile slack. All discarded masses tend to zero or are arbitrarily small in the stated limits. This proves the required small-window estimate.
