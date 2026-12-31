# Four windows without the upper-even hypothesis

Sprint 5, 26 December 2026. This is Section B of the review of the four-window theorem, unchanged. "A1"–"A6" are the sections of that review, which correspond to Steps 1–10 of bands.md (the proof of THM_S5_FUSION_BANDS, copied here): A1=Step 1, A2=Step 2, A3=Step 3, A4=Step 4, A5=Steps 5–6, A6=Steps 7–10. A second independent reader checked B1–B5 afterwards.

**Step B1 [uses A1–A6].** Keep the height, size, two high sparsities and any one of the three alternatives in A1. **Drop the assumption on even omissions in (n/2,n].** Then |V Δ [1,n]|=o(n). Use the same cleanup, mark law and retained pivots. Work after deleting both high sparse sets. Let E be all missing evens x in (n/2,n), and A the omissions through n/2. Upper odd omissions are still paired with distinct high evens off o(n) exceptions by A3. Hence

    w ≤ liminf (|A|+|E|)/n.

No attempt is made to reserve a second speed for an even omission. Its triple might coincide with an odd omission's double.

**Step B2 [uses A2–A3].** At q=x for x∈E, only multiples hit. Since 2x is a deleted high multiple of four, outside o(n) exceptions 3x must be selected, forcing x≡2 mod 4 and x≤2n/3. Drop equality. Thus x=2r for an odd r with n/4<r<n/3. For every r<n/3 the small-pair proof still works. The ordinary interval 2n+2r<q<3n has length >n/3. In S₃ at r the nonzero band would require v>3n−3r>2n. Therefore r and 2r cannot both be missing off o(n) exceptions. This also retains all lower adjacent-pair exclusions needed at depths j≥2. Count each remaining E event at its odd root r instead of x. The resulting count is |A|+|E| up to o(n) and has at most one event per label through n/2.

**Step B3 [uses B2].** Fix a retained x=2r∈E, t=r/n. For each coprime h with 3n−3x<h<3n−2x use ordinary inversion of x at q=h+2x or S₃ at x with bh≡−1 mod x. We have n<h<2n, 2n<q<3n. The ordinary residues give exactly x,2x,h,h+x clipped at 2n. The shifted zero band gives x,2x. Its next band requires v>3n−3x congruent to h mod x, so h−x is excluded and h+2x>2n. Higher bands cannot occur. Both maps are injective within the construction since the h interval has length x. After deleting x,2x the alternatives are odd and distinct across h. There are xλ(x)/2+O(√n) trials, so the root mark λ(r)=λ(x) is at most w/t+o(1).

For 2n−x<h<3n−2x only h survives. This interval lies within the trial range since 2x>n. Thus for a limiting E event at t with mark z, both g₁ and g₃ are ≥z almost everywhere on (1−2t,2−4t), by A5 applied separately to each odd class of h.

**Step B4 [uses A5, B3].** Among limiting support points of odd lower omissions in [1/3,1/2], let m be the largest mark, or zero if none. One may take the limit separately on this closed position range. Interchange the two odd classes so the maximizing layout is called +. Its windows imply g₊≥m on (1/2,1) and g₋≥m on (0,1/2). Hence 0≤m≤min(1,4w), and the total integral on the complementary halves is at most R=4w−m.

For an odd omission in class + at 1/4<t<1/2, its A5 layout occupies length 1−2t summed over those complementary halves. A class − omission occupies min(6t−1,1) there, at least 1−2t. An E event in B3 occupies 1−2t there since it forces the same interval in both classes. Thus the following mark ceilings apply, capped at one.

    1/4<t<1/3    either class, either event       min(w/t, R/(1−2t))
    1/3<t<1/2    class +                         min(m, 2w/(1−t), R/(1−2t))
    1/3<t<1/2    class −                         min(m, 2w/(1−t), R)

The w/t ceiling for odd omissions follows from A5. The larger range contains no E events. Counting an E event at r costs no Jacobian since the injection in B2 uses the original discrete odd roots r. Thus on each class the limiting density of all counted events on this depth-one interval is bounded by D of its ceiling divided by four. The two types are disjoint there after the o(n) exclusions. Every counted label through n/2 has mark ≤6w in the limit, so the same small-w argument as A6 applies, including w=0.

**Step B5 [uses A6, B4].** The exact check (verify.py) keeps the deeper bins and tail unchanged. Replace only the depth-one terms with B4 on the 48 intervals (k/192,(k+1)/192), 48≤k<96. Use w's upper endpoint i/1024 as in A6. Cover m by [l,l+64]/8192 for multiples l of 64 from zero through min(8192,32i). Round m up in its own ceiling and down in R. Use the smaller denominator endpoint in every quotient, dropping a term with zero denominator. Round mark arguments upward to multiples of 1/8192, then multiply each class bound by 1/(4·192). All 49,584 cells have negative gaps versus (i−1)/1024. The worst is **−25075/3145728**, at i=256 and l=5440. Therefore w=0, and B2–B4 force |A|+|E|=o(n). The terminal odd argument of A6 and the size bound finish B1. The two high sparsity assumptions remain. This depends on the bands proof (bands.md).
