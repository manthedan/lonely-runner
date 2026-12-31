# A criterion for any increasing requirement on the safe positions

Chair draft, 27 December 2026. The advantage of keeping the common integer at the center is that an entire orbit can be tested at once. The criterion below retains the **positions** of all its successes. Counting them is one special case.

1. Use the notation of [Orbits §1](orbits.md). For an orbit with base x put
   ~~~
   S_x = {j mod D : (x+j)/D clears all speeds}.
   ~~~
   Let F be any collection of subsets of Z/D closed under translation and taking supersets. The requirements can involve several patterns at once. For example one can prescribe a minimum number of translates of each of a list of shapes. Given a finite pattern of [Orders §1](orders.md), write
   ~~~
   C_d = {j mod D : h∤j for every h placed on d}.
   ~~~
   Test the following statement.

   **For every finite pattern, at least one of its rows has C_d∈F.**             (U)

2. For each fixed D, (U) is necessary and sufficient for the existence of some c>0 such that every sufficiently large n and every V with k≤c n/log log n admits x with S_x∈F. A single failing finite pattern gives arbitrarily large counterexamples with a bounded number of exceptional speeds. In the positive direction the same conclusion holds even for varying D and F satisfying (U), provided
   ~~~
   k D³ log log n ≤ c₀ n                                                     (1)
   ~~~
   for a sufficiently small **absolute** c₀ and n sufficiently large. The fixed-D result can use c=c₀/D³. This criterion has an unbounded finite quantifier. It does not give a terminating algorithm for deciding (U).

3. For fixed D, follow [Orders §§3–5](orders.md). At **each** row the construction produces a base where all noncentral losses vanish on every lift. On that row d is prime to the lcm Q of the placed orders, so choose b with db≡a mod Q, taking b=0 for Q=1. Every central hit requires h|a+dj for some placed order. Thus
   ~~~
   S_x ⊇ C_d−b.
   ~~~
   Choosing the row in (U) suffices. Conversely, for the actual race of [Orders §6](orders.md) every x with a surviving lift comes from some row d with base denominator Ld. Take b solving Ldb≡a mod Q. The inclusion is now S_x⊆C_d−b by the strict central hits of all placed orders. A pattern failing (U) rules out all these orbits. It also rules out an empty orbit since ∅∈F would imply that all sets belong. The two inclusions justify the precise quantifier in (U).

4. To see the uniformity in (1), k=0 gives every lift at x=1/n and (U) applied to one empty row forces the whole group to be in F. For k≥1 take
   ~~~
   b=1−1/(4D),     b'=1−1/(8D),     δ=1/(100(D+1))
   ~~~
   as the window parameters of Orders §3, independent of the translation variable in §3 here. Now D≤n^(1/3) for large n. In the first continuous window the permitted inverse integers w either run through the full residue range or occupy length ≥c₁ n/D² for an absolute c₁>0, since g≥δn. In the upper windows length n/(8D) suffices. By inclusion-exclusion the number of permitted a modulo d in a cut range is at least a constant times the length times β(d), using τ(d)=n^o(1) and β(d)≫1/log log n. At d=n all φ(n) classes are available.


5. The average fraction of lifts lost to noncentral hits of one exceptional speed is
   ~~~
   O(D²/(n β(d)))                                                           (2)
   ~~~
   with an absolute constant. For the top windows and the atom this follows at once from [Packing §7](packing.md), since the real interval, if present, has length comparable to its upper endpoint. The first window needs an extra argument, since both the inverse range and the Y-range can be short.

6. Write v/D=p/h reduced, G=gcd(p,d), M=d/G and u=p/G. For the first window let W be the length of the permitted w range, capped at d. Thus W=d or W≫n/D². Put Δ=b'−b=1/(8D). Count the nonzero integers r satisfying
   ~~~
   r ≡ u(a+d j)  mod hM,      |nr+uY|≤hM.
   ~~~
   Since u is a unit mod hM, one such r fixes a mod M and hence w mod M whenever feasible. For each eligible w (equivalently a mod d), at most D/h lifts j work since gcd(d,hM)=M. There are at most W/M+1 inverse integers in this residue class. For d=1 take one possible numerator and W=M=1. Divide by the ≥cWβ(d) eligible choices of a and by D. The probability from each r is at most
   ~~~
   C (1+M/W) / (hM β(d)) · min(1, 2hM/(uΔ)).
   ~~~
   The number of r is ≤(2hM+uΔ)/n+1 by the translated interval, and O((hM+u)/n) by comparison with an interval about zero, using r≠0. After multiplication by the minimum, these bounds give respectively O(hM/n+1) and O(DhM/n). Combining, the loss is bounded by
   ~~~
   C'/(n β(d)) · (1+M/W) · min(D, 1+n/(hM)).
   ~~~
   When W=d, use M≤d. In a cut range bound the first part by D, and the contribution of M/W by (M+n/h)/W=O(D²). This proves (2). Both estimates for the count of r matter here.

7. By (1), (2) and β(d)≫1/log log n, the average number of lost lifts across all k exceptions at every row is strictly below 1 for a sufficiently small c₀. Thus a base with no noncentral loss exists on each row. The integral inequalities in Orders §4 hold with the new parameters, so §3 applies. This proves the growing-D assertion. The arithmetic criterion is often stronger than testing every pattern separately on a different orbit. For bounded-size patterns alone, Patterns (sprint file not copied here) removes the D-dependence in (1) by retaining a positive fraction of good placements.
