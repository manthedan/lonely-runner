# Strict clearance for a repeated pattern, including translations

Corollary of the stationary profile proof and the translation lemma. No effective constants are asserted.

**Step 1 [claim].** There exist c,η>0 and N such that for n≥N the following holds. Let H=⌊9n/4⌋, a,g positive integers, and U a subset of {0,…,H−1} obtained by repeating a binary word of length h≤ηn and clipping its final copy. Let V be any set of ≤(1+η)n distinct positive integers differing from {a+gk : k∈U} by at most ηn insertions and deletions in total. Then
    measure {t∈[0,1) : ‖vt‖>(1+c)/n for every v∈V} ≥ c.
No bound on a, g or the edited speeds is needed. The condition is on the entire length H. A pattern on an arbitrarily short prefix would allow the ordinary grid.

**Step 2 [proof].** If false choose failures with η=c=1/i, n≥i as i→∞. The measure p_n(V) with strict threshold 1/n tends to zero since changing the threshold costs at most 2c|V|/n by the union bound. Replacing V by the unedited repeated list still gives p_n=o(1), as each speed costs ≤2/n. Adding all the omitted terms in the length-H progression can only reduce p_n. By archive/legacy/bounded-height/replacement.md §9, g|a eventually and a/g=o(n).
Divide the unedited repeated list by g. Its measure is unchanged by Haar invariance. Clip to [1,H], extending the periodic membership pattern backwards into the missing prefix. This costs o(n) edits since the shift of the window is a/g−1. The resulting list has size ≤n+o(n), miss measure o(1) and period h=o(n). By the spacing argument in Step 5 below, only o(n²) reduced ordinary indices through denominator 3n miss, contradicting stationary Step 10.

**Step 3 [smallest possible order of internal change].** For a list V⊆[1,H] meeting the size and two-band miss bounds of stationary Step 1, put
    D_h= #{1≤v≤H−h : 1_V(v)≠1_V(v+h)}.
There is an absolute b>0 such that D_h≥bh simultaneously for every integer 1≤h≤bn, for all sufficiently large n. Indeed at most D_h residue chains are nonconstant, so repeating the first h bits costs ≤D_h⌈H/h⌉ edits. Choosing b sufficiently small contradicts stationary Step 10 if the bound fails. Boundary effects from translating the whole word are absent in this count.

**Step 4 [checks and boundary].** The examples V=2[1,n−1] at length 2n, with a one-position edit of the even pattern, have p_n=0. At length H=⌊9n/4⌋ the ordinary grid itself is a single word of length H with p_n=0. Thus both the window and the shortness of the period matter. Run python3 -OB on periods.py for exact checks of the edit and strict margin bounds.

**Step 5 [dependency detail].** The elementary four-window version implies stationary Step 1. For the translation in Step 2 one can use archive/legacy/bounded-height/replacement.md §9 directly, padding the full progression to positive terms a+gk for 0≤k≤3n. Padding only decreases p_n. For the rational spacing step, discard orders within εn of n,2n,3n, costing O(εn²+n) indices. At a missed reduced l/q with q≤3n outside those strips, every distance is ≥⌈q/n⌉/q≥1/n+ε/(3n). Radii ε/(20n²) around these fractions are disjoint by reduced spacing and retain strict clearance by the height bound. Vanishing measure then gives o(n²) misses by first fixing ε and then sending it to zero. See provenance.md for earlier project implications.
