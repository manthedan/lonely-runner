# Four windows without the upper-even hypothesis

Sprint 5, 26 December 2026. THM_S5_FUSION_BANDS assumes o(n) missing evens in (n/2,n]. This result removes that hypothesis for both finite test families. Proof files in this folder: section_b.md (Steps B1–B5, unchanged) and bands.md (the proof of THM_S5_FUSION_BANDS, Steps 1–10, which B1–B5 modify). Each step states the exact claim and where it is proved.

**Conventions.** n→∞ counts the stationary runner, H=⌊9n/4⌋, V⊆[1,H] a set of integers. Fractions b/q are reduced, 0≤b<q, and indices are counted before identifying equal times. λ(x)=∏_{odd p|x}(1−1/p); Λ is its limit law, D(z)=Pr(Λ≤z) (OBJ_S5_FUSION_BANDS). o(·) is as n→∞.

**Step 1 [THM_S5_FOUR_WINDOWS_ALL_EVENS]:** Let |V|≤n+o(n), with o(n) selected multiples of 4 in (n,2n] and o(n) selected speeds above 2n. Assume one of:
 (Ordinary) o(n²) missed b/q with 1≤q<3n, q≠n,2n, a hit being ‖vb/q‖≤1/n for some v∈V;
 (Indexed) o(n²) missed indices among b/q with q≤2n and (b+1/(jn))/q with q≤n, j=1,3, a hit being a distance <1/n.
Then |V Δ [1,n]|=o(n). (With vanishing clear measure the same conclusion needs neither high sparsity: remove the o(n) speeds above 2n at cost ≤2/n each and apply THM_TWO_SIDED_NEAR_UNIT_SAT at C=2 with THM_CASE2_ALL_HEIGHT; that case is not part of this card.)

**Step 2 [uses THM_S5_FUSION_BANDS; bands.md Steps 2–4]: inherited tools.** Unchanged, and none uses the dropped hypothesis: the cleanup (delete both sparse high sets; all but o(n) pivots have o(n) missed trials), the mark law, the common rows of Step 4, and from Step 3: for all but o(n) x<n/4, x or 2x is selected; for all but o(n) odd x∈(n/2,n) with x∉V, 2x∈V (2x≡2 mod 4 in (n,2n]). The only place bands.md uses the dropped hypothesis is "from n/4 to n/2 use the upper even assumption on 2x" in its Step 3.

**Step 3 [2; section_b.md B1]: budget.** Let E be the missing even x∈(n/2,n), A the missing labels ≤n/2, w a subsequential limit of #(odd v∈V, v>n)/n. Then w≤liminf(|A|+|E|)/n, and w≤1/2 because (n,2n] holds at most n/2 odd integers (added by the second review; |A|+|E| alone could reach 2n/3). No second speed is reserved for an even omission: 3x may equal the double 2y of an odd omission y (n=100, x=58, y=87), which is why |E| stays on the right.

**Step 4 [2; section_b.md B2]: E sits on odd roots.** At order q=x∈E only multiples hit; 2x is a deleted multiple of 4, so off o(n) labels 3x∈V, hence 3x≤2n and x≡2 mod 4. So x=2r, r odd, n/4<r<n/3. For every r<n/3 the small-pair test still works (ordinary orders 2n+2r<q<3n, an interval longer than n/3; S₃ at r, whose nonzero band needs v>3n−3r>2n), so r and 2r are not both missing off o(n). Count x∈E at r: the count |A|+|E| then has at most one event per label ≤n/2, up to o(n).

**Step 5 [2, 4; section_b.md B3]: trials for E.** Fix retained x=2r∈E, t=r/n. For coprime h, 3n−3x<h<3n−2x, invert x at q=h+2x (ordinary) or use S₃ at x with bh≡−1 mod x: the list is x,2x,h and h+x if h+x≤2n. The odd alternatives are distinct across h, and there are xλ(x)/2+O(√n) trials, so λ(r)=λ(x)≤w/t+o(1). For 2n−x<h<3n−2x only h survives, so both class densities satisfy g₁,g₃≥z a.e. on (1−2t,2−4t) for a limiting E event at t with mark z.

**Step 6 [3–5; section_b.md B4]: ceilings.** Let m be the largest mark among limiting odd lower omissions on [1/3,1/2] (0 if none), in class "+". Then g₊≥m on (1/2,1), g₋≥m on (0,1/2), 0≤m≤min(1,4w), and the complementary halves carry total integral ≤R=4w−m. Mark ceilings, capped at 1:

    1/4<t<1/3   either class, either kind of event    min(w/t, R/(1−2t))
    1/3<t<1/2   class +                               min(m, 2w/(1−t), R/(1−2t))
    1/3<t<1/2   class −                               min(m, 2w/(1−t), R)

Every counted label ≤n/2 has mark ≤6w+o(1), so w≤D(6w)/2≤36w², which excludes 0<w≤1/64.

**Step 7 [6; section_b.md B5, verify.py]: scalar check.** Keep the deeper bins and tail of bands.md Step 9; replace the depth-one terms by Step 6 on (k/192,(k+1)/192), 48≤k<96, with w∈((i−1)/1024,i/1024], 17≤i≤512, and m∈[l,l+64]/8192. All 49,584 cells have negative gap; the largest is −25075/3145728 at i=256, l=5440. So w=0.

**Step 8 [2, 7; bands.md Step 10]: end.** w=0 gives |A|+|E|=o(n) by Steps 4–6. For a missing odd x>n/2 the row with h≡x mod 4 in (n+x,2n) leaves only h, so such x number o(n). The size bound gives |VΔ[1,n]|=o(n).

**Scope.** Both high sparsities remain as hypotheses; 2[1,n] has linearly many multiples of 4 in (n,2n]. Not implied by THM_SPRINT2_EVEN_HOLES (needs few missing evens on all of [1,n]) or THM_WITNESS_DENSITY_EQ. No open question is closed.

**Checks.** verify.py (with chain.py, rows.py): 22,389 order-x rows, 2,840 S₃ and 3,940 ordinary pair rows, 2,791 trial rows per convention, the length identities of Step 6 at all breakpoints, and the 49,584 cells. A second independent program reproduced the cell table (same checksum). The weak-limit arguments are not computed.
