# Missing odd speeds above the halfway point, allowing unpaired omissions divisible by four

External draft on fd415a45. Use the common high-speed distribution of ../sprint4_profile/blueprint.md, here called Profile. Only the local arguments cited by [Wide](blueprint.md) are used here. The conditional certificate is outside this package. The two proofs have separate hypotheses. The later proof in blueprint.md eliminates the extra restriction on unpaired omissions with a different budget and additional tests of the limiting distribution. This one uses the actual speed set and permits unpaired omissions below n/2 and in the upper class 0 mod 4.

**Step 1. Statement.** Let n tend to infinity, H=⌊9n/4⌋, V⊆[1,H] consist of distinct positive integers, |V|≤n+o(n). Write S=[1,n]∖V, A=S∩[1,n/2], B=S∖A. Subscripts o,e mean odd and even. Test reduced b/q, 0≤b<q. Use either family.

* Indexed. For q≤2n use b/q. For q≤n use (b+1/(jn))/q, j=1,3. A blocker has ‖vt‖<1/n.
* Ordinary. Use b/q for q<3n except q=n,2n. A blocker has ‖vt‖≤1/n.

Put U={x∈S:2x∉V} and J=|Bₒ|+|{y∈U∩B:y≡2 mod 4}|. We require J=o(n). The earlier attempted bound Z≤a+d₀ without this hypothesis was invalid, since 3y and 4y may themselves count in Z. This draft checks the conditional result only.

If J=o(n) and o(n²) indices have no blocker in V, then |V Δ [1,n]|=o(n). The same conclusion holds if J=o(n) and the measure p(V) of times on the unit circle with all ‖vt‖>1/n is o(1). In particular for each ε>0 there are c>0,N₀ such that for n≥N₀, |V|≤n, |V Δ [1,n]|≥εn and J≤cn imply at least cn² misses in each family and p(V)≥c. This follows by taking a sequence with c tending to zero, using one failing conclusion on a subsequence.

**Step 2. Exact consequences.** For all sufficiently large n, every indexed cover of size <n has J≥cn, with c>0 absolute. For the ordinary family the same is true apart from lists

    V=([1,n−1] ∖ D) ∪ 2D,    D⊆(15n/16,n)∩ℤ.

These exceptional lists always have weak clearance at time 1/n. Thus every list below size n with J<cn has a time with weak clearance among the indexed tests. Step 12 describes exactly when the exceptional lists lack strict clearance. Constants here are existential.

**Step 3. Unpaired omissions.** Let U={x∈S:2x∉V}. Apart from o(n) exceptions all x≤n have a multiple in V. Otherwise we miss φ(x) ordinary indices at order x<n. A positive fraction of all orders would cost Ω(n²) misses, by x bounded below on a positive fraction and the reciprocal second moment for λ(x)=∏_{odd primes dividing x}(1−1/p) from Profile Step 7, since φ(x)≥xλ(x)/2. Hence all but o(n) members of U are ≤3n/4.

Likewise all but o(n) are >3n/8. For indexed tests consider the third shift at order x, numerator b. A blocker either equals x or 2x, or satisfies v>3n−3x and bv≡−1 mod x. Indeed |v/3−in|<x for some integer i with bv≡−i, allowing only 0,1. For x≤(3/8−ε)n in U every unit h modulo x in the last min(x,εn) places up to 3n−3x gives a missed test via bh≡−1. The next representative exceeds H. For x≤εn the full period contributes φ(x) units for x≥2, and x=1 can be counted among O(1) exceptions. For the ordinary family take H+2x<q<3n coprime to x and invert x at order q. Blockers have residues 0,±x,±2x, so only x,2x are possible. There is length ≥2εn before rounding. In both constructions a positive density of such omissions would again cost Ω(n²) misses by inclusion-exclusion and the reciprocal moment. The inverse at order q recovers x. Let ε↓0. These conclusions use only o(n²) exceptions.

**Step 4. A second set of local tests.** Besides the P,L tests of Profile Step 3 applied to every omission, use for each x∈U, 3n/8<x<3n/4, all coprime h in

    max(n,3n−3x)<h<3n−2x.

The possible blockers after x,2x are h,h+x, clipped at H. For the third shift use bh≡−1 mod x as above. The previous representative is below 3n−3x and h+2x>3n−x≥H. In the ordinary convention take q=h+2x, so H<q<3n and q−2x=h. Invert x. The same list follows since 2q−2x>H. Each construction recovers x and h from its index, since the h interval has length ≤x. After deletion of o(n) exceptional pivots, each remaining x has o(n) misses uniformly for each applicable construction. The deleted set is immaterial to every limiting count.

**Step 5. Global accounting.** Pass to subsequences. As in Profile let a,T,O,Z be limiting densities divided by n of A, high speeds (v>n), odd high speeds, and high speeds outside the multiples of four in (n,2n]. Let d₀ be the limiting density divided by n of y∈U∩B divisible by four. Then

    T≤a+lim |Bₑ|/n,    O≤Z≤a+d₀,    a≤1/3,    lim |Aₑ|/n≤(13/15)O.

The first inequality is the size bound. For the second, each paired upper even omission uses a distinct speed 2y outside Z. All remaining upper omissions have density d₀ by the hypothesis on J. Also A contains only o(n) internal pairs by Step 3. Counting independently along chains with odd root gives a≤1/3 by summing maximum counts at levels 0,2,4,… . Profile Step 6 applies to Aₑ using only this same condition and the even prices of Profile Step 5.

**Step 6. Extra profiles.** In addition to the omission limits in Profile Step 8, take the submeasures restricted to U. Write d_p(t), k_p(t) for their density and mark supremum. Then d≤D(k)≤k, d≤L and k≤K. Applying the same local interval count to Step 4 gives

    k_p(t) ≤ F_r(h)+F_{r+p}(h+t)

for every compatible residue r and Lebesgue images, with h in the scaled interval of Step 4. Boundary endpoints can be taken by averaging from within the interval. For t>1/2 and p even, both images are odd, and disjoint across coprime h since the interval length is min(t,2−2t)≤t. Hence k_p(t) min(t,2−2t)≤2O. In particular d₀≤(1/16)·2(4O)²=2O² by the second moment, since only the single residue on the interval (1/2,3/4) contributes.

**Step 7. Matrix.** Use N=24 bins per unit. System.base replaces Profile Step 4 by Step 5 here, omits all free-G rows and the 5t/6 terminal charge, and otherwise keeps Profile Steps 3, 5–11. For each i and parity p in the doubling constraint subtract the two means for U from the left side. This counts only omissions whose doubles are present. U columns exist only for 3N/8≤i<3N/4, with odd p omitted above half. System.third integrates Step 6 for Nt=i+u and Nh=j+su with s=−3,−2,1 on 0<u<1 and endpoints in the closed allowed range. Both images have nonzero slope. All constraints are symmetric under simultaneous residue negation.

**Step 8. Splitting on the odd high count.** Use branches with 1000O in [0,180], [180,200], [200,225], [225,1000]. In each branch use the upper endpoint to cap even marks by Profile Step 5 and Step 6 here. Take the smallest price coefficient on the bin, then round each such cap up in units 1/8192. Each cap below 1 also gives two density bounds as in Profile Steps 11–12. For low odd pivots use Profile Step 10 and the prices tλ≤T and c(t)λ≤Z. Each of the 150 exact certificates is checked in verify.py. The last certificate in a positive-lower-endpoint branch deletes **only** the lower bound on O, retaining all consequences proved under the branch hypotheses. It then bounds O strictly below that lower endpoint, a contradiction. The respective upper bounds for the last three branches are 1791866709, 1987744966 and 2218981913 in units of 10⁻¹⁰. The first branch gives a≤35733/10¹⁰<1/1000.

**Step 9. Collapse.** In the first branch O≤0.18<1/4. Thus O≤Z≤a+2O² implies O≤2a and 2O<1/10, whence Z≤(10/9)a. Profile Steps 5–7 give

    (1−(13/15)(10/9)) a ≤ lim |Aₒ|/n ≤ (1/2) ((64/15)(10/9)a)².

Since a<1/1000 this implies a=0. Then O=0, so the even terminal bound of Profile Step 5 gives |Bₑ|=o(n) by excluding a small interval near n and using that λ has no limiting atom at zero. This proves the finite-index conclusion.

**Step 10. Time measure.** For ordinary tests, discard denominators below ηn or within ηn of n,2n,3n for small fixed η, losing O(ηn²+n) indices. A strict miss of any remaining order has margin ≥η/(3n) above 1/n, by the integer numerator of the distance. Arcs of radius η/(20n²) remain strictly clear and are disjoint by separation of distinct reduced fractions. Letting η↓0 gives the missed-index hypothesis when p(V)→0.

**Step 11. Below size n.** Apply the reserve proof of Profile Step 15 with one change. P₁ ensures 2y is present for every omitted y>15n/16, except possibly y=n in the ordinary convention. Reserve their doubles when forced. With m omissions remaining at or below 15n/16, the number u of unreserved high speeds is ≤m−1 in the indexed case and ≤m in the ordinary case. If m>0 the very same argument gives u≫n, contradicting Step 9. When m=0 only the ordinary case with n missing and no unreserved high speed survives, as in Step 2.

**Step 12. Strict equality cases.** See the separate arithmetic argument in ../sprint4_equality/blueprint.md.
