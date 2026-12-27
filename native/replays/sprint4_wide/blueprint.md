# The upper odd omission theorem without complete doubling

External sprint four draft at fd415a45. The case analysis has been checked with integer certificates. The argument uses the notation and local proofs of [Profile](../../blueprints/sprint4_profile.md) and [Unpaired](unpaired.md). In particular it **does not** import the conditional budget from Unpaired Step 5.

**Step 1. Proposed result.** Use either test convention of Unpaired Step 1 at H=⌊9n/4⌋ on V⊆[1,H], |V|≤n+o(n). Let S=[1,n]∖V, A=S∩[1,n/2], B=S∖A. Write U={x∈S:2x∉V}. Assume only |Bₒ|=o(n), and that o(n²) test indices are missed. Then |V Δ [1,n]|=o(n).

Consequently, for all sufficiently large n every indexed cover of size <n omits at least cn odd integers in (n/2,n], for some absolute c>0. The corresponding assertion for ordinary strict clearance has precisely the exceptions in Step 10 below. The question here concerns the distribution of the omissions through n, with no assumption on the presence of their doubles.

**Step 2. Base system.** Use Unpaired Steps 3–4 on the unrestricted set U. Their proof only uses the missed-index assumption. Thus apart from o(n) exceptions U lies in (3n/8,3n/4), and on this interval the second local test only allows h,h+x besides x,2x for coprime h with max(n,3n−3x)<h<3n−2x. Profile Step 3 gives the other two local tests for every omission. All three constructions tolerate o(n) exceptional pivots by bounded index reuse.

Let a,T,O,Z have the meanings in Unpaired Step 5. For p=0,2 write b_p for the limiting density, divided by n, of U∩B in residue p mod 4. The budget used in rich.py is

    T≤a+lim |Bₑ|/n,     Z≤a+b₀+b₂,     O+b₂≤Z,     O≤a+b₀.

The first comes from size. Each paired omission in Bₑ supplies a distinct label outside Z. Each unpaired y≡2 mod 4 in B has a selected 3y or 4y except for o(n) exceptions by the multiple test. Every selected candidate from this pair is an even speed counted in Z. When 4y exceeds H, only 3y is possible. The labels 3y are 2 mod 4, while the labels 4y are multiples of eight above 2n. Both maps are injective and their ranges are disjoint. This proves the middle inequalities, and subtraction gives the last. In particular we cannot cancel b₂ from the bound on Z itself.

**Step 3. Localizing the budget.** Take N=24 bins per unit. Use the mean variables of Profile Steps 7–10 and Unpaired Steps 6–7. Write L_{i,p}, K_{i,p} for bin means of the densities and marks of omissions, d_{i,p}, k_{i,p} for their U counterparts, and F_{j,r} for bin means of the high occupancies, normalized by class, with F zero outside N≤j<H'=9N/4. For N/2≤i<3N/4 the same multiple count gives

    d_{i,2} ≤ Σ_{j=3i}^{3i+2} F_{j,2} + Σ_{j=4i}^{4i+3} F_{j,0}.

Indeed all bin counts have the same normalization, and each image is used at most once. The L and K variables for upper odd classes vanish. Each low x≤n/4 with x,2x missing belongs to the o(n) exceptions, so a≤1/3 and lim |Aₑ|/n≤13O/15 as in Unpaired Step 5. The remaining base rows are exactly those of Unpaired, with the budget replaced by Steps 2–3 above. In particular there is no free-G restriction. The base system has 10,456 rows and 364 columns.

**Step 4. Four ranges.** Split 1000O at 0,180,200,225,1000 using closed intervals. Initialize each system with its own upper and lower bounds. Apply the upper endpoint mark caps for evens of Unpaired Step 8, using Profile Steps 5, 7 and 11. Thus for upper even unpaired x the normalized price is k_p(t) min(t,2−2t)≤2O, where t=x/n and k_p is the pointwise mark, since the high pair h,h+x in Step 2 is odd and the h interval has length at most x.

**Step 5. Six decisions.** For each of bins i=12,…,17 independently, put a zero if the essential supremum of the two pointwise unpaired marks k₀,k₂ on this bin is at most r=5161/8192. Put a one otherwise. These choices are properties of the limit, unaffected by o(n) exceptional labels. A zero allows the same three cap rows as in Profile Step 12 with upper bound r on each unpaired mark. A star ignores the decision and covers either value.

For a one choose one good t inside that bin with k_p(t)>r for some even p. Step 4 implies

    2NO ≥ r min(i,2N−2i−2).

In addition, for odd h-residues u, Unpaired Step 6 gives k_p(t)≤F_u(h)+F_{u+p}(h+t) for almost all h in the open interval of Step 2 scaled by n. The high speed occupancy on a whole bin can therefore be forced by omissions in just part of a different bin.

**Step 6. Forced intervals.** For every integer j with H'−i≤j<3N−2i−2 the entire open bin Nh∈(j,j+1) lies in that test interval. Indeed H'−i≥max(N,3N−3i) since i≥12. There h+t is above the height and F_{j,1}, F_{j,3} are each at least r.

For max(N,3N−3i)≤j<3N−2i−2 the open bin is again allowed, and the translated bin lies in bins j+i,j+i+1. Summing the two odd classes (addition of p permutes them) and integrating gives

    2r ≤ Σ_{u=1,3} (F_{j,u}+F_{j+i,u}+F_{j+i+1,u}).

These are all the additional inequalities for a one. No claim is made about disjointness between different decisions.

**Step 7. Joint distribution along doubling.** Use the pivot and restrictions of Unpaired Step 8. In addition, each time an odd-bin cap k/M is proved with 6≤i≤8, consider odd x in bin i, and y=2x in bins 2i,2i+1 of residue 2. At most one is missing outside o(n) exceptions. Also λ(x)=λ(y). If the two upper-bin caps on the pointwise omission mark in that residue and k/M are jointly at most l/M<1, we obtain

    L_{i,1}+L_{i,3}+L_{2i,2}+L_{2i+1,2} ≤ 2D(l/M).

There are two odd classes for the roots, hence the factor two. The same statement holds replacing both upper terms by d and using the unpaired caps on them. To see the count formally, push the two relevant limiting submeasures to the root coordinate (t,λ) via y↦y/2 for even labels. Their sum is dominated by the full odd-root distribution, since this domination holds before passing to limits up to the deleted o(n) pairs. Both submeasures are supported on λ≤l/M. Use the directed upper bound c[l]/M in place of D. This also explains why caps on mean marks alone would not suffice.

**Step 8. Exact verification.** Each branch uses only consequences established on it. The linear certificates are checked by the upper-bound formula in Profile Step 12 with integer multipliers. For each intermediate entry the one-location pivot LP bounds K₁(t) throughout the specified low bin up to null sets, and K₃(t) has the same bound by residue negation. Insert its three cap inequalities and Step 7 when applicable. For an entry of type −2 replace each row a·x≤b with b<0 by a·x−b v≤0 where 0≤v≤1 is shared. Proving v<1 excludes the branch, since a point satisfying all earlier conditions would permit v=1. Type −1 instead certifies a<1/1000 on the first range. The checker must establish that every combination of the four ranges and six decisions is covered. Exploratory solver status has no role in this inference.

The 193 systems in duals.json.gz cover all 256 combinations once using one six-star system for the first range. The verifier checks 2,765 pivot bounds and 193 final certificates with a total of 700,979 positive multipliers. The first range gives a≤56417/10¹⁰. The greatest certified v in the next three ranges is at most 9995148737/10¹⁰, 9983239181/10¹⁰ and 9993756203/10¹⁰ respectively. All are strictly below one. The scale v is an auxiliary variable only for the final contradiction, so no earlier bound depends on that contradiction.

**Step 9. Final step at low O.** In the surviving range O≤0.18 and a<1/1000. As in Unpaired Step 6, each b_p≤2O². Therefore O≤a+2O² implies O≤2a. Hence Z≤a+4O²≤a+16a²≤10a/9. The odd low price c(t)≥15/64 and D(z)≤2z² give

    (1−(13/15)(10/9)) a ≤ lim |Aₒ|/n ≤ (1/2)((64/15)(10/9)a)².

This forces a=O=0. The even terminal price away from n gives |Bₑ|=o(n), hence Step 1.

**Step 10. Exact consequences.** Unpaired Steps 10–11 and [the equality proof](../../blueprints/sprint4_equality.md) apply verbatim after replacing the smallness assumption on J by that on |Bₒ|. Thus for some absolute c>0 and all sufficiently large n, among sets of size <n with fewer than cn upper odd omissions the only sets without a strict witness at an ordinary tested fraction are ([1,n−1]∖D)∪2D, D⊆(15n/16,n), for which every y∈D has no coprime z in [n−y,2(n−y)). Each has weak clearance at 1/n and no strict time anywhere. The same stability conclusion as Step 1 holds when the strictly clear measure tends to zero by Unpaired Step 10. This statement follows by contradiction with c→0, so no explicit threshold or value of c is asserted.
