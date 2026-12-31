# From half a progression to one safe time

Final reading version, 27 December 2026. Chair assessment after the four independent closing reviews. This is a paper argument in an external research dossier. Its review was divided across modules. No single reviewer has independently rederived this entire endpoint chain. The longer-than-half result (sprint9_prefix/position.md) stands separately with a position check and a cost check.

## 1. Proposed ordinary theorem

There exist $`\eta>0,n_0`$ such that whenever $`n\ge n_0`$, V consists of n−1 distinct positive integers, G is a positive integer and

```math
|\{G,2G,\ldots,\lfloor n/2\rfloor G\}\setminus V|\le\eta n,
```

there is a real t with $`\|vt\|\ge1/n`$ for every $`v\in V`$. No height bound on G or any other speed, no smaller counts and no assumed safe point. The argument gives no numerical $`\eta,n_0`$. The error counts every missing position. For example it covers an unbroken prefix shorter than n/2 by a sufficiently small fixed fraction of n.

**Why there are two possible steps.** For odd n, both V=[1,n−1] and V=2[1,n−1] contain the entire prescribed part 2,4,…,2⌊n/2⌋. For even n the first list misses just n from this prefix, within the omission allowance. The standalone check includes both parities. They have only isolated good times. Either list is missing a positive fraction of the other one. The first requires switching from G to G/2, the second requires keeping G. The distinction appears before any numerical error estimate. One need only allow G/2 when it is integral. The conclusion concerns integer speeds. Integer labels repeated or opposite in sign can be collapsed after taking absolute values for the original existence question, with padding and the original n if necessary.

## 2. Proof map and checks

Write $`p_n(W)`$ for the length of the set strictly above $`1/n`$ at every w. If the theorem fails, choose a sequence with $`n\to\infty`$ and $`o(n)`$ omissions, but no closed safe time. Then $`p_n(V)=0`$ for each member. The first four steps below require only convergence to zero.

1. **Reduce the unbounded remainder.** Put $`v/G=u/b`$ in lowest terms. The [revised reduction §§1–10](reduction.md) proves

```math
\lim_{H\to\infty}\limsup_n p_n\{v\in V:b\le H,\ u\le Hn\}=0. \tag{R}
```

   The independent review checks the margin from the window argument followed by both cuts. The prefix supplies $`n/2-o(n)`$ labels in $`G[1,2n]`$. The first step gives a strict majority at a bounded divisor loss and bounded multiple of that height. Both cuts use that same majority. One external theorem is the [variance estimate of Koukoulopoulos, Maynard and Yang, Theorem 2, version 2, p. 3](https://arxiv.org/pdf/2404.14628v2#page=3), used for intervals of a common profile at all reduced numerators of each denominator. Its statement, hypotheses and use at exponent 1/2 were checked. Its proof is an external input. [Windows §8 needs the diverging-size condition](corrections.md). In the divisor cut assign each short row to its group before inspecting its exposed product S. Different groups can have S=1. See Compact §11 for an explicit example and the revision. No appeal to the two alternative unreviewed global reductions in Fresh §4 is needed here.

2. **Pass to the rational data at half.** Use [Rows §§1–12](rows.md) and [Anchors §§1–7](anchors.md), checked step by step. At each fixed b, count present numerators u by position u/n and residue classes. Each limiting density is at most one. The known half already occupies mass 1/2. Vary the inverse residue trials $`t=(A+z/n)/(Gq)`$ with q/n close to 1/2. The remaining mass has just enough capacity to account for the necessary hits at the limiting order. It is used in full, and distinct directions cannot both contribute there. First eliminate the central terms on the appropriate event, then pass to all-prime unit orders by finite restrictions. Reversing these operations can fail. The slope comparison is on the whole line in the varying index. Its use is almost everywhere and integrated, even when individual finite trials behave differently.

3. **If an ordinary positive upper portion remains**, [Upper §§1–5](upper.md) bounds the denominators and uses several lifts to eliminate alternatives. [Integer §§1–6](integer.md) recovers the full first interval in units of G. See the arithmetic review. The possibility of an integer numerator occurring outside the first interval is part of the proof.

4. **If that portion has zero mass**, [Tail §§1–9](tail.md) and [Angles §§1–13](angles.md) use the extra interval of angles for which the noncentral cost is fixed. The review checks the conditional collision, exclusion of parallel directions from the Fourier estimate, and the large-denominator tail as the angular interval shrinks. The angular calculation forces a constant slope in the interior. The change across the boundary can be supplied only by denominator two with the specified negative representative, giving the odd positions in units of G/2. This is the most delicate branch. The first-order assertion is integrated. Review §§24–29 exhibits why it cannot be read pointwise or on arbitrary lifts. In particular at $`n=240,\ G=2,\ q=123`$, the wrong lift leaves only a central hit at an order above half.

5. **Recover actual indices, then equality.** In either branch the limiting densities fill a whole template. Counting on compact subintervals away from endpoints and then letting the lost strips shrink gives

```math
\min_{D\in\{G,G/2\}\cap\mathbb N}|D[1,n-1]\setminus V|=o(n).
```

   A subsequence on which both template errors stay bounded below would contradict the dichotomy, so switching the choice with n is allowed. Apply the matching proof §§1–7 (sprint9_equality/matching.md), reconstructed from the pinned project's earlier replacement theorem, and its endpoint check. It uses the count n−1 and the absence of a safe point. Every insertion would have to be matched to a distinct omission, with no multiple of Dn. The large-edit subcase is impossible. In the matched case every reduced n-grid lift $`t=a/(Dn),\ (a,n)=1`$ works, contradicting the assumed failure. The equality case is genuine. Merely recovering small length or even the template in measure would not finish this step.

## 3. Scope

The reviews support retaining this as a **newly checked proof proposal**, with the [original argument](claim.md), revised reduction and all four challenges attached. There is also a restricted finite-height proof. The longer-than-half proof has had more independent scrutiny. This distinction should survive the council's choice of what to lead with.

A list of n speeds 1,…,n is a strict cover at the same target by spacing n+1 multiples. It too has the prefix and a vanishing strict safe length. This is why a statement permitting n+o(n) labels in the classification has no such freedom in the final pointwise argument. Conversely a list of n−1 speeds may have vanishing strict length and many equality times. Nothing above forces a long initial segment of a progression in an unrestricted strict cover. That is an additional inverse problem.
