<!-- Sprint 9 (27 December 2026) source file chair/orbits/packing.md, copied on import. Links to files outside this package were reduced to their text. Where it disagrees with blueprint.md, the blueprint wins. -->

# Simultaneous avoidance near specified rational points

27 December 2026, phase 9. Chair draft for review. A stationary base hit by opposite odd speeds must map near a half turn under their average. The loss in doubling that condition is artificial. The integer center after doubling is **odd**. Keep the center in the same counting argument as the missing grid index. This gives a common probability law for a class of targets, with an exact threshold for covering by a prescribed collection. The argument is elementary. It uses the disjoint intervals and divisor estimate from Linear §§5–9, the lift selection in Mixed §§3–8 and the idea of a separate law per missing index as in Packing. The required large-edit estimate is proved again in [Length](orbits_length.md).

## What is being tested

1. Fix an integer r≥1. For n→∞ let W have n−1−r distinct positive integer speeds. Suppose k of them are outside D·[1,n], with D any positive integer. Write
   ~~~
   X = {t in R/Z : ‖w t‖ ≥ 1/n for every w in W}.
   ~~~
   A test uses positive integers v,q with q|v and a fixed real L≥1. Its closed hit is
   ~~~
   B(v,q,L) = {t : |v t−a| ≤ L/n for some integer a with gcd(a,q)=1}.
   ~~~
   This is well defined on the circle. Equivalently, at speed v/q it tests the union of arcs of radius L/(nq) about the fractions of exact order q. Put
   ~~~
   c(q,L) = #{m : 1≤m≤L, gcd(m,q)=1}.
   ~~~
   For q=1 this counts all integers through L. For q=2 it counts the odd ones.

2. **Common law.** There is an absolute ξ>0 such that if k≤ξn, X carries a probability μ with
   ~~~
   μ(B(v,q,L)) ≤ c(q,L)/(r+1) + o(1)                                  (1)
   ~~~
   simultaneously for all q|v of unrestricted heights and all L in any prescribed finite set of fixed widths. The error is uniform, with r and the width set fixed. The law can have atoms. Only the unit n-grid will require them. In particular, taking the centers of the tests into account saves a factor of two in the half-turn question. A test at distance C/n from 1/2 has L=2C and cost ⌊C+1/2⌋ when C≥1/2.

3. **Threshold.** A finite prescribed list of pairs (q,L), now fixed, cannot cover X with those tests for any choices of frequencies when the sum of the costs is at most r. Conversely, if the sum is at least r+1 there are arbitrarily large counts and lists W⊆[1,n] on which the corresponding tests cover X with **strict** inequalities. See Sharp §§1–5. This is a sharp worst-case covering criterion. It does not assert that (1) is an optimal probability bound for each individual cost.

## Reduction to a sparse list of exceptions

4. It suffices to treat k<n/(log log n)². Indeed [Length](orbits_length.md) gives absolute ξ,c>0 for which
   ~~~
   n/(log log n)² ≤ k ≤ ξn     ⇒     |X| ≥ c(k/n)²
   ~~~
   for all large n. Normalized length on X then works in (1), since the unconditional hit has length ≤2L/n. The same argument works in that range even if there are fewer than n−1−r speeds. In the remaining range k/n=o(1/log log n). Throughout put β(d)=φ(d)/d, including β(1)=1. We use β(d)≫1/log log n for d≤n and τ(d)=n^o(1) as proved in [Length §2](orbits_length.md).

5. Among d in [1,n] there are k+r+1 missing grid indices, meaning Dd∉W. For d<n put g=n−d, σ=g/n. Use
   ~~~
   t=(a+Y/n)/(Dd),   a mod Dd,  gcd(a,d)=1.
   ~~~
   For d≥2 let w be the unique integer in (g,n] with aw≡−1 mod d. If 0<Y<1 and wY≤g, no grid index j≤n not divisible by d hits strictly. Indeed jY/n<1 so only the initial residue −1 can give a new hit, and j≤w for that residue. A multiple jd with j≥2 clears when 1≤jY≤n−1. For d=1 only the latter rule is needed. At d=n take Y=0 and every unit a. Each such base clears every other grid index, with some ties.

6. Write A for the largest prescribed L, increased to at least 2. Choose 1/2<b<b'<1 so that b(⌊L⌋+1)>L for every prescribed L. Fix a small δ>0, say 1/(100A). Use these three cases.
   * At g≥δn, take b<Y<b' with w≤g/b' when d≥2. The w range is the entire unit range or has length ≫n with fixed implied constant. In a cut range, d≥(1−b')n, and elementary inclusion-exclusion with error O(τ(d)) gives ≫φ(d) units.
   * At 0<g<δn, take 2Aσ<Y<3Aσ and n/(8A)<w≤n/(4A). This gives ≫φ(d) units and wY≤3g/4. There are no higher grid multiples.
   * At d=n take the atomic choice of §5.

   In all cases there are ≫φ(d) admissible classes modulo d, each with D lifts. Give the real interval its uniform probability when present, and use mass one for Y=0. Write U for the upper end of a real interval, whose length is comparable to U.

7. Here is the estimate for all heights. Write v/D=p/h in lowest terms, h|D. The event ‖v t‖≤L/n requires
   ~~~
   R≡pa mod hd,      |R+pY/n|≤Lhd/n.                                     (2)
   ~~~
   Summed over a, all nonzero R cost O_A(Dd/n) under the Y probability. Indeed with G=gcd(p,hd), there are O_A((hd+pU)/(nG)) candidate nonzero multiples of G. Each allows at most GD/h classes of a and costs O_A(min(1,hd/(pU))) in Y. At d=n use instead O_A(hd/(nG)) such residues and no interval factor. The estimate includes boundary equality. When R=0 we must have d|p and h|a. Writing m=p/d, the width condition is mY≤Lh. In particular if h=1 the integer at the center is ma.

8. Call a missing index charged by an exceptional **input** with h=1 when d|p and mg<n, allowing g=0. One such p cannot charge d<d' since
   ~~~
   p/d ≥ d'/(d'−d) ≥ n/(n−d).
   ~~~
   The last inequality uses d'≤n. In the first window of §6 an input central hit at h=1 would require m=1, which is impossible at a missing index. In the second it would imply mg<n. Thus uncharged rows are free from such hits, also at d=n.

9. If z inputs have h>1 there are at least z+r+1 uncharged indices. On them exclude h|a for these inputs whenever d|p and mY≤h is possible for the indicated window. Charge each restriction weight 1/h. The sum over d from one input is O(1). In the first window m≤2h, and in the other two p/n≤m≤p/n+h, with distinct m at distinct d. We can therefore select r+1 distinct uncharged indices each having bounded weight, including when z=0.

10. On each selected index, also forbid ℓ|a for every prime ℓ≤B dividing D and not d, where B→∞ sufficiently slowly. A restriction h|a in §9 is relevant only if gcd(h,d)=1. For a fixed allowed residue modulo d the valuations at primes of D outside d are independent with their uniform lift distributions. The events h∤a are decreasing in those valuations, so they are positively correlated. For two functions in one coordinate this follows by averaging the product of their differences on independent copies. Condition on one coordinate and induct, then iterate on the events. At bounded weight, the fraction of each set of D lifts that remains is at least
   ~~~
   exp(−O(1)) · ∏_{ℓ≤B prime}(1−1/ℓ) ≥ c'/B.
   ~~~
   Choose for example B=⌊√(log log n)⌋. The estimate follows from 1−1/h≥exp(−2/h) for h≥2 and comparison with all integers from 2 to B. We use also the reverse correlation for one increasing and one decreasing function.

11. On the surviving lifts take uniform counting measure and independent Y as in §6. The total noncentral cost of the k inputs in (2) is O(Bk/(nβ(d)))=o(1). Discard all actual input hits with strict inequality and renormalize. This gives a probability on X per chosen index. For every **output** v with h>1, its noncentral cost remains o(1) by §7. Its central cost is zero if h≤B. For h>B, either it is again impossible or the increasing event h|a costs at most 1/h before the final discard, by §10. Thus all such outputs cost o(1). For h=1 we must only count rows allowing a central hit.

12. Fix one output v=Dp and one q|v. In the first window of §6 a central hit in B(v,q,L) requires
   ~~~
   p=md,    m≤⌊L⌋,    gcd(m,q)=1.
   ~~~
   This uses coprimality of the **actual** center ma. Each eligible m specifies at most one row. Across the other two windows together there can be at most one central row, because mg<n there. If that row exists, p≥d>(1−δ)n for this row, so no first-window row can have m=1. That lost first-window slot pays for the possible top row, since 1 always counts in c(q,L). Averaging the r+1 probabilities with equal weights proves (1).

13. The difference between strict input hits and closed output hits in §§7–11 matters at d=n. A nonzero residual at an input may be exactly on the allowable boundary. Discarding all atomic rows by requiring positive length would lose one of the r+1 terms. The example in Sharp §5 makes that loss decisive.
