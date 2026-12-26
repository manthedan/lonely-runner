# Four intervals suffice to detect a change in the speed pattern

The short argument below arose in Astra's independent review of the stationary profile proof. It uses only elementary counting and requires no limit assumptions on odd prime residues. Base 453570f1.

**Step 1 [claim].** There are absolute η>0 and N with the following property for all n≥N. Let V be a set of at most (1+η)n distinct positive integers up to Cn, C=9/4. A reduced a/q with 0≤a<q is missed if every v∈V has ‖av/q‖≥1/n. Suppose at most ηn² indices are missed among these two families.
- Lower orders q/n∈L=(3/4,1), all reduced numerators.
- Upper orders q/n∈R=(2−1/400,2) divisible by four, with numerator inverse to an odd h coprime to q in nJ, J=(4/5,6/5).

Then some b mod 4 and some I among L, 2L, J, R satisfy
    | #{v∈V : v/n∈I, v≡b mod 4} − (|I|/C) #{v∈V : v≡b mod 4} | ≥ ηn.
This is stronger than the conclusion of stationary/blueprint.md Step 1. It applies to the two larger ordinary bands there as well.

**Step 2 [lower orders].** Otherwise take failures with η→0 and n→∞. Extract limiting fractions of available positions occupied in the odd, 2 mod 4 and 0 mod 4 classes, writing them u,w,t respectively. For each class the same fractions apply on the full interval and on each of the four listed intervals. Put r=1−t. The full mass satisfies
    m=u/2+w/4+t/4≤4/9.
Only q or 2q can hit in the lower band. Apart from o(n) orders one is present, since every exceptional order costs φ(q) misses and Σ_{q≤n}q/φ(q)≤n∏_p(1+1/(p(p−1)))=O(n) by divisor expansion. For the exceptional orders E, Σ_E 1/φ(q)≤(4/(3n))Σ_{q≤n}q/φ(q)=O(1), so |E|²≤(Σ_E φ(q))(Σ_E 1/φ(q))=o(n²). Doubling odd q maps bijectively to class 2 mod 4 in 2L. Doubling even q maps to class 0 mod 4 there. Hence
    u+w≥1,        (w+t)/2+t≥1.
Thus m≥u/2+w/6+1/6≥(1+u)/3, giving u≤1/3. Also m≥(2+u−r)/4 forces r≥u+2/9.

**Step 3 [upper orders].** Use the rectangle of q in nR divisible by four and odd h in nJ. At an absent q the only possible hits at h⁻¹/q are h,q−h when gcd(h,q)=1, since q+h and 2q−h exceed Cn. Inversion is injective on these h. The proportion lost to h∈V is u+o(1). Since J is centered at 1, q−nJ is nJ translated by q−2n, so the proportion lost to q−h∈V is at most u+1/160+o(1), counting all odd positions in the added strip. Thus at least a fraction
    b(u)−o(1),       b(u)=1−2u−1/160
of these h are uncovered for each absent q. Each such pair is a missed index or shares an odd prime.

**Step 4 [shared prime count].** For any fixed odd prime p, the fraction of the whole rectangle with p dividing both coordinates tends to 1/p² by counting residue classes. The tail p>P costs O(n²/P) pairs by summing (2n/p)². Moreover
    Σ_{p≥5}1/p² ≤ 1/25+1/49+1/121+1/169+1/42 < 1/10.
Indeed for k≥3 the sum of (6k−1)⁻² and (6k+1)⁻² is at most 2/((6k−4)(6k+2)), by clearing denominators. The latter series telescopes to 1/42. Hence
    r b(u) ≤ 19/90.
Next discard all q divisible by 3. The residual absent proportion, relative to the original rectangle, is at least r−1/3. Count the remaining common primes p≥5. Each costs only (2/3)/p² relative to the original rectangle by the Chinese remainder theorem. Therefore
    (r−1/3)b(u) ≤ 1/15.
No distribution hypothesis on V modulo 3 enters this step.

**Step 5 [contradiction].** On 0≤u≤1/4 the concave quadratic (u+2/9)b(u) exceeds 19/90 at both endpoints. On 1/4≤u≤1/3 the concave quadratic (u−1/9)b(u) exceeds 1/15 at both endpoints. Since r≥u+2/9, Step 4 is impossible on either interval. This proves the claim.

**Step 6 [consequence and replay].** Under the hypotheses in Step 1, repetition of a word of positive integer length h over the entire length ⌊Cn⌋ gives discrepancy O(h+1) in every tested class since the intersection has period at most 4h. Each edit changes the displayed discrepancy by at most one. Thus even after cn edits, period ≤cn is impossible for some absolute c>0. The internal count D_h in periods.md Step 3 is consequently ≥c′h for all integers 1≤h≤c′n. This order is sharp on the two bands. For V=[1,n−1] every tested fraction is hit, and D_h=h for 1≤h≤n−1.
Run `python3 -OB native/replays/sprint_stationary/elementary.py` from the project root for prime tail arithmetic, endpoint checks and upper-order oracle controls.
