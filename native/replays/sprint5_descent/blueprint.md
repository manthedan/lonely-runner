# The single condition near 2n at every height ratio below 8/3

Sprint 5 supplement `descent/blueprint.md`, 26 December 2026. It replaces the downward filling step (contact.md Step 7), which needs height ≤5n/2, by propagating a *missing* interval downwards. contact.md and lower.md in this folder are the unchanged Sprint 5 proofs of THM_S5_P2_CONTACT and THM_S5_ZERO_LOWER_TRACE. Steps 2–5 below say exactly which of their steps are reused and with which interval. Steps 6–10 are complete here.

**Conventions.** n→∞ counts the stationary runner. V⊆[1,⌊Cn⌋] is a set of integers, |V|≤n+o(n). A reduced b/q is *hit* if ‖vb/q‖≤1/n for some v∈V. For n∤q this equals ‖vb/q‖<1/n, and all orders used avoid multiples of n. λ(m)=∏_{odd p|m}(1−1/p). Positions are labels divided by n. Selection densities f_e,f_o are weak limits of the selected labels of each parity, mass 2/n per label. "Full" or "empty" on an interval, for a parity, means o(n) exceptions. All o(·) are as n→∞ along the fixed subsequence with all other parameters fixed. Every interval argument is made on compact subintervals with fixed margins and then exhausted by countably many.

**Step 1 [THM_S5_HEIGHT_DESCENT]:** Fix 5/2<C<8/3 and put a=C−2, so 1/2<a<2/3. (For C≤5/2 the statement is THM_S5_ZERO_LOWER_TRACE and THM_S5_P2_CONTACT, valid at every smaller height by lower.md Step 3, last paragraph.) Assume o(n²) reduced b/q are missed among

    (U) all n<q<2n;      (L) even q with 5n/6<q<n, and q≡2 mod 4 with 2n/3<q<3n/4.

On a subsequence where f_e,f_o exist, the condition

    liminf_{h↓0} (1/h)∫_{2−h}^{2} f_o(t)dt = 0                                  (Z)

holds if and only if |V Δ g[1,n]|=o(n) for one g∈{1,2} along that subsequence. With (U) alone, (Z) together with ∫_{1−h}^{1} f_e>0 for all 0<h<1/2 implies the same conclusion. The proof stops at a=2/3 (Step 3). No sharpness of 8/3 is claimed.

**Step 2 [uses THM_S5_P2_CONTACT, THM_S5_ZERO_LOWER_TRACE; contact.md Steps 2–3, lower.md Step 2]: reflection.** Assume (Z), (U). Exactly as in contact.md Step 3 there are odd k∉V with k/n→2 from below, λ(k)→1 and o(n) missed fractions at k. For 1≤h<k/2 coprime to k the lists {h,k−h,k+h,2k−h}∩[1,Cn] are disjoint and contain every possible hit at the inverse of h, since 2k>Cn eventually. There are φ(k)/2=n−o(n) lists and |V|≤n+o(n), so all but o(n) lists contain exactly one selected label and only o(n) selected labels lie outside the lists. For h/n in compact subsets of the core I=(a,2−a) both k+h and 2k−h exceed Cn, so exactly one of h,k−h is selected off o(n) labels, and f_e(t)+f_o(2−t)=1 a.e. on I.

**Step 3 [2; contact.md Steps 4–5, lower.md Step 2]: cutoffs.** contact.md Step 4 uses the height only through "q+h and 2q−h exceed the cap for q=k−s, s≤δn, h/n in a compact J⊂I". For I=(a,2−a) this holds for small δ, because at q/n=2 it reads h/n>a and h/n<2−a. With the scales of lower.md Step 2 (take the 2δ along a sequence realizing (Z), fix J and τ before δ) the conclusion of contact.md Step 5 holds on I: each parity is full up to a cutoff and empty after it, with

    c_e+c_o=2,     a≤c_e,c_o≤2−a.

**Step 4 [3; contact.md Step 6]: seeds.** Choose 0<b<min(a/4,(1−a)/4), and small enough for the margins named below and in Step 5; b depends only on a and the two cutoffs, which are fixed on the subsequence.
(i) If a<c_e<2−a, both parities are empty on (max(c_e,c_o),2−a). Take missing orders q with q/n in a compact subinterval of (max(c_e,c_o,1+a/2),2−a), nonempty **because 3a<2**. For 0<x<bn coprime to q the hits at the inverse of x are among x,q,q−x,q+x, as 2q>Cn and 2q−x>Cn. The last three are in the empty region for small b. By the coprime count of contact.md Step 2, all but o(n) labels of (0,b) are selected. By Step 2 all labels of both parities on (2−b,2+b) are then absent off o(n).
(ii) If c_e=2−a, odds are empty on I. The same argument with odd q, q/n∈(1+a/2,2−a), and even x gives: evens are full on (0,b), odds are empty on (2−b,2+b).
In both cases k−s∉V for all but o(n) even 0<s<bn.

**Step 5 [2–4; lower.md Step 3]: which cutoffs occur.** (i) and c_o<1: take even q∈((2−b)n,2n), absent by Step 4, and odd h with h/n,(q−h)/n close to 1, inside (c_o,2−a). Then h,q−h are absent, q+h and 2q−h are near 3n>Cn. This gives Ω(n²) misses in (U), a contradiction. (i) and c_e<1: take even y with y/n in a compact subinterval of (max(c_e,5/6,C/3,1−b/2),1), nonempty as C/3<8/9. Only multiples of y hit at order y. y is absent (even, above c_e), 2y is absent (in (2−b,2)), 3y>Cn. Each such y costs φ(y) misses in (L), and all but a small proportion have λ(y) bounded below (contact.md Step 2), a contradiction. With (U) alone, c_e<1 contradicts ∫_{1−h}^{1}f_e>0. Hence (i) forces c_e=c_o=1.
c_e=a (evens empty on I, c_o=2−a): take y≡2 mod 4 with y/n in a compact interval (2/3+ε₁,2/3+ε₂), 0<ε₁<ε₂ small. y and 2y are even in I (a<2/3, 4/3<2−a) and 4y>8n/3>Cn, so 3y∈V off o(n) such y. Put r=k−3y/2, an even integer because 3y/2 and k are odd. For small ε₂, r/n lies in a compact subinterval of (max(5/6,C/3,a),1). So r is absent, 3r>Cn, and order r in (L) forces 2r∈V off o(n). But 3y=k+h and 2r=k−h with h=3y−k∈(0,k/2), and gcd(h,k)=1 off o(n) values. Two selected members of one list contradict Step 2. With (U) alone this case contradicts the hypothesis on f_e, since a<1.
So either c_e=c_o=1 (set π∈{even,odd}, both treated) or c_e=2−a (set π=even).

**Step 6 [2, 4, 5]: three indicators.** For integers x of parity π with 0<x<(a+b)n put A(x)=1_V(x), B(x)=1_V(k−x), D(x)=1_V(k+x). As a+b<1, x<k/2 and 2k−x>(4−a−b)n>Cn, so by Step 2

    A(x)+B(x)+D(x)=1   for all but o(n) such x.

Goal: A=1 off o(n) on (0,a). By Step 4 this holds on (0,b). Suppose not and let T∈(0,a] be the essential supremum of {1−f_π>0}∩(0,a). Then T>b, every fixed left neighbourhood of T contains ≥cn missing labels of parity π (c>0 depending on the neighbourhood), and B=0 off o(n) on (T,a+b): on (T,a) because A=1 there, on (a,a+b) because k−x lies in (2−a−b,2−a)⊂I with 2−a−b>max(1,a), where it is above the cutoff 1 (first case) or odd in the empty odd core (second case).

**Step 7 [4, 6]: the row.** Let x,y have parity π, 0<y<x<an, s=x−y<bn. Then q=k−s is odd, n<q<2n,

    q−x=k−(2x−y),     q+x=k+y,     gcd(x,q)=gcd(x,k+y),     2q−x>(4−2b−a)n>Cn,   2q>Cn.

If gcd(x,q)=1, the hits at the inverse of x modulo q are among x, q, k−(2x−y), k+y, and 2x−y=x+s<(a+b)n. Call (x,y) *exceptional* if this fraction is missed or q∈V. The map (x,y)↦(q,x) is injective and only o(n) even s<bn have k−s∈V (Step 4), so the number E of exceptional pairs is o(n²). For every coprime, non-exceptional pair

    A(x)=0 and B(2x−y)=0   ⟹   D(y)=1.                                    (1)

**Step 8 [6, 7]: one strip. Claim.** Let t∈(0,a] be such that (α) every fixed left neighbourhood of t contains linearly many missing labels of parity π, and (β) B=0 off o(n) on (t,a+b). Then D=1, hence A=B=0, off o(n) on (max(0,t−b),t).
*Windows.* For a compact interval J=[j₁,j₂]⊂(max(0,t−b),t) put X=(t−ρ,t) with 0<ρ<(t−j₂)/2. For x/n∈X, y/n∈J: 0<x−y<bn (as t−j₁<b) and t<(2x−y)/n<a+b (as 2(t−ρ)−j₂>t and 2t−j₁<t+b). Let δ=δ(X)>0 with ≥δn missing labels of parity π in nX for large n.
*(a) Missing labels with λ near 1.* Fix η>0. A positive proportion c′=c′(δ,η,J)>0 of the y∈nJ of parity π satisfy λ(k+y)>1−δ/4 and λ(y)>1−η: restrict y to residues ≠0,−k modulo every odd prime ≤P (a proportion ≥∏_{3≤p≤P}(1−2/p)>0, compatible with the parity); on these classes the mean of Σ_{p>P, p|y(k+y)}1/p is ≤2Σ_{p>P}p⁻²+o(1), counting multiples of each p≤3n in a fixed progression with error 1; choose P large and apply Markov, using 1−λ(m)≤Σ_{odd p|m}1/p. For such y, at most (δ/4)(ρn/2)+n^{o(1)}<δn/2 of the x∈nX of parity π share an odd prime with k+y (inclusion–exclusion on an interval of an arithmetic progression of difference 2; the prime 2 never matters, since k+y is odd if π is even and x is odd if π is odd). So ≥δn/2−n^{o(1)} missing x are coprime to q. For fixed y, x↦2x−y is injective into (t,a+b)n, so B(2x−y)=1 for only o(n) of them, uniformly in y, by (β). If D(y)=0, then by (1) at least δn/3 pairs (x,y) are exceptional. Hence D(y)=0 for at most 3E/(δn)=o(n) such y. The others have A(y)=0 by Step 6. So nJ contains ≥(c′−o(1))n missing labels y of parity π with λ(y)>1−η. Since J was arbitrary, this holds in every fixed left neighbourhood of t.
*(b) One good row.* Fix J, X, η. By (a), applied to a compact interval inside X, the set M of missing x∈nX of parity π with λ(x)>1−η has |M|≥c″n, c″=c″(η,X)>0. The exceptional pairs (x,y), x∈M, y∈nJ, number at most E, so the x*∈M with the fewest has at most E/(c″n)=o(n). (A preassigned x would not do: it carries only O(n) pairs.) For this x*: gcd(x*,k+y)>1 for at most η|J|n/2+n^{o(1)} of the y∈nJ of parity π; B(2x*−y)=1 for o(n) of them, by injectivity in y and (β); o(n) pairs are exceptional. For all other y, (1) gives D(y)=1. Therefore

    limsup (1/n)·#{y∈nJ of parity π : D(y)=0} ≤ η|J|/2    for every η>0,

so the left side is 0. Exhausting the strip by compact J proves the claim; A=B=0 follows from Step 6.

**Step 9 [6, 8]: descent.** T satisfies (α),(β) by Step 6. Put t₀=T and t_{m+1}=t_m−b/2 as long as t_m≥2b. If the claim holds at t_m, then A=0 off o(n) on (t_m−b,t_m) and B=0 off o(n) on (t_m−b,a+b). The point t_{m+1} is interior to (t_m−b,t_m), so it satisfies (α) (its left neighbourhoods are entirely missing off o(n)) and (β). T itself is never changed. After finitely many steps b<t_m<2b, and the strip (t_m−b,t_m) on which A=0 meets (0,b), on which A=1 by Step 4, in an interval of positive length. This contradiction proves A=1 off o(n) on (0,a) for parity π.

**Step 10 [3, 5, 9]: the two grids, and the converse.** Case c_e=c_o=1: both parities are full on (0,a) and on (a,1), so |V∩[1,n]|≥n−o(n), and |V|≤n+o(n) gives |VΔ[1,n]|=o(n).
Case c_e=2−a: evens are full on (0,2−a). For even x<an, A(x)=1 gives B(x)=D(x)=0, so odds are empty on (2−a,2) and (2,2+a), and with the core on all of (a,2+a). Let q be a missing even label with q/n in a compact subinterval of (2−a,2), and h odd, coprime to q, |h−q/2|<γn. For small γ, h and q−h exceed an **because 1−a/2>a**. The hits at the inverse of h are among q, h, q−h, q+h, 2q−h and labels above 2q>(4−2a)n>Cn. Here q+h and 2q−h may lie below the cap, but all four are odd and above an, hence absent off o(n) labels. Each exceptional odd label spoils at most four h per q. So each such q with λ(q)≥τ gives ≥γτn−o(n) misses, and a positive proportion of missing q would give Ω(n²) misses (contact.md Step 2). Hence evens are full on (0,2), and the size bound gives |VΔ2[1,n]|=o(n).
The core cutoffs determine g on the whole subsequence. Conversely [1,n] has f_o=0 near 2 by support and 2[1,n] has f_o=0 by parity, and (Z) depends only on f_o, which o(n) edits do not change.

**Limits.** lower.md Step 4 shows (U) alone does not give (Z)⟹stability, and that (n,2n] passes all unshifted tests through 2n with odd rate one at 2. The unrestricted problem with positive lower odd density just below 2n stays open, as does C=8/3.

**Repaired on import.** None in the mathematics. Steps 8–9 are written out in full from the final wording of the supplement (its Steps 4–5), which postdates both reviews: the averaging over linearly many rows before one is chosen, the fixed T with a moving working point, and the parity argument for q+h, 2q−h in Step 10 are the three points the second review asked for. The supplement's sentence that the finite version of the boundary application (THM_S5_BOUNDARY_STABILITY) extends to C<8/3 is not carded here.

**Checks.** verify.py tests the margin inequalities for a=2/3−1/j, the exact rows of Steps 5, 7 and 10 on nine n and four a. No limiting step is computed.
