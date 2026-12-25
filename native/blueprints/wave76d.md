# Wave 76D · Two orders on the same grid

Step 1 [THM_W74D_TEN_REDUCTION, THM_W75D_TWO_HEAVIES]. Divide ten distinct positive integer speeds by their gcd by surjectivity on time.
At a corner let h be zero on stationary rows and one on at most one moving row. Write L=max_y min_v ‖vy+h_v/2‖ with distance to the nearest integer.
Assume L<1/11. The cited reductions give exactly one multiple H of 25, stationary and divisible by 125.
The remaining nine lights include at least five units at five. At least seven of the ten speeds are units at eleven.
There are stationary multiples of 55 and 121, possibly coinciding with H. We prove 15125 divides H.

## Repeated slopes and the linked phase test

Step 2 [1]. At any y with Hy a nonzero eleventh and for any unit r modulo 125, put W=rv modulo 125 and X=vy+h/2 on each light.
At ny+ir/125 for 11∤n, H passes and we need a common digit i modulo 125 with

    ‖nX+(1−n)h/2+iW/125‖ ≥ 1/11.

Rows may be signed independently. For arbitrary phases translate all X by i₀W/125 or reverse all X.
These operations preserve existence at each n by reindexing i, since (1−n)h/2 equals its own negative modulo one.

Step 3 [2]. Suppose eight slopes coincide up to sign. They are units at five. Sign and rescale to make them all 1 and the ninth slope
u in 1,…,62 outside 25ℤ. Translate and reverse to put the ninth phase in [0,g/250], g=gcd(u,125).
For arbitrary phases and every bit placement some test through 30 passes. The following replay proves this stronger phase assertion.

Step 4 [3]. In ‘repeated’ sort the other eight labels k for cells [k,k+1]/25 with repetitions. Try all movers after sorting, including none.
On each closed cell of width b mark a digit if the left phase in Step 2 modulo one lies in [1/11,10/11−nb]. This suffices at both endpoints and throughout.
Test odd n≤15, skipping 11 whose mask is zero. While choosing a label i, a common mark at one shared by all possible labels ≥i ends the loop.
Then try even n≤14. Bisect all eight independently and test all allowed n≤30, intersecting two blocks of four at one.
The counts after odd tests, after choosing bits and even tests, then entering the next levels of bisection are

    1539860   2760530   587545   13   0

Thus even the bisection to denominator 400 is unnecessary. This excludes eight equal signed residues modulo 125 on failure.

## Selecting two stationary rows to remove

Step 5 [1, OBJ_W76D_ORDERS]. Suppose 121∤H. Use denominators D and F=5D. Choose a stationary G distinct from H as follows.
The columns B,E bound the number of multiples of five and eleven respectively among the eight remaining rows.

    condition                             G divisible by     D       B  E
    11∤H                                        55          275      3  2
    11∣H, no stationary multiple of 605         121          605      4  1
    11∣H, a stationary multiple of 605          605         3025      3  1

The first line uses the forced 55 and the second the forced 121. In each line G is a multiple of D/5 with quotient prime to five
by uniqueness of H or the middle case condition. H has order eleven at both denominators and G has orders five and 25 respectively.
Hence H passes at all unit numerators and G does too at D. The bounds follow by subtracting H and G from the counts in Step 1.
In particular at least 8−B−E−1≥2 remaining rows are stationary units modulo D.

Step 6 [5]. At modulus d use all unit numerators i up to sign. A row (v,h) passes when the centered magnitude of
2iv+hd modulo 2d is ≥2d/11. Put N=floor(d/2). Encode positive centered magnitudes v by v+hN, signing rows independently.
At D=605 zero can occur only on a mover which passes throughout. At other D forbid multiples of 25.
Thus the eight rows must cover every numerator at D by losses, allowing redundant rows. Common unit scaling permutes the tests.

Step 7 [6]. For two stationary units define their ratio label j as the smaller centered magnitude of their two directed ratios modulo D.
Give labels j≡±1 modulo D/5 rank j and all others rank j+D. Choose a pair of minimum rank, orient and scale it to 1,j.
‘Sieve’ tries all j with ratio label j against 1, including j=1. Exclude any further stationary unit giving lower rank with either fixed row.
Repeated identical codes can only be redundant after their first use. B,E and the mover limit apply to every selected prefix.

Step 8 [7]. Let m be the numerators passing the d selected rows. Empty m ends the search with 8−d free rows.
At d=2 choose the first remaining row in code order spoiling the first bit of m. Branch over that choice, excluding earlier such codes.
Thereafter select a remaining row spoiling the most bits of m among the actual completion, breaking ties in the replay order.
Its score must be at least ceil(|m|/(8−d)) by averaging and cannot exceed the previous selected score from d≥3 since m only shrinks.

Step 9 [8]. At d=3 let M be the maximum score of all eligible codes. Ignore scores below |m|−4M since four other rows cannot make up the difference.
Zero scores can always be left free. Sort decreasingly by score and decreasing code within ties, passing the suffix to descendants.
Later scores are bounded by this initial score, so stop scanning at the first initial score below the current required average.
At d=4,…,6 order qualifying rows by decreasing current score then increasing code, excluding earlier choices on this branch.
At seven require the final row to spoil everything. These rules retain a cover contained in every possible failing eight-row list.

Step 10 [9]. Scan slots from last to first, freeing each if the rest still cover. Sort with zeros for free slots and minimize lexicographically
over the current list and all stationary unit reanchorings. Deduplicate. The replay checks the following counts, with short covering prefixes
and full completions before freeing, then distinct lists by number of free slots. Every list has a stationary 1 and at most two free slots.

    D      short   full      0   1   2
    275       76    862     14  22   3
    605       70   2109    341  12   2
    3025     270  19496     50   1   2

Step 11 [10]. At F lift the scaling to make that stationary 1 exactly 1 by its inverse. Each other retained row lifts independently as
v+Dt for t=0,…,4, centered again, excluding multiples of 25. G has all ten possible centered forms (D/5)c with 1≤c≤12 and 5∤c.
‘prep’ permutes the unit numerators up to sign by the checked unit 7919. Intersect passes of retained rows and G, requiring a nonempty set m.

Step 12 [11]. Each free row can be any centered magnitude outside 25ℤ with either bit, relaxing all other restrictions.
For one free row intersect the sets of codes spoiling each bit of m. For two, one must spoil at least half of m in the first six words.
Try all such rows, then the one-row test on every remaining bit across the full grid. No lift admits a cover, so Step 5 is impossible.

Step 13 [4,12]. All modular inputs are nonnegative. Products and offsets stay below 3·10⁸ in signed 32 bits.
Bit indices use residues modulo 64 or are below 125 in unsigned 128 bits. Trailing-zero inputs are nonzero.
Counts fit unsigned 128 bits by 60·25⁸·10·256⁴ for phases and 3025⁷ per grid stage. The largest lift loop has 10·5⁷ iterations.
Workers have separate counters and lists, read shared masks and join before aggregation.

## Residual doubling orbits

Step 14 [1,4,12, OBJ_W76D_ORBIT]. Now q=11^(1+ord₁₁ H) is one of 11³,…,11¹¹ by the cited height bound.
Take any stationary light u prime to 55, available by Step 1. Set R=u⁻¹ modulo P=125q and r=R modulo 125.
At y=Rj/P with 11∤j the heavy passes. Translation by ir/125 adds iq to j modulo P.
Normalize by translation and reversal to 1≤j≤(q−1)/2. The anchor phase is j/P. Doubling induces j↦min(2j,q−2j).
This is a single cycle on these unit representatives. ‘orbit’ verifies that 2 has order 10q/11 by modular powering and testing
division of the order by each prime factor. Therefore all unit j modulo q up to sign occur.

Step 15 [14]. For each light take A_v=Rv mod P and W_v=A_v mod 125. The exact surviving grid condition is that for every state j
and each i modulo 125 some light has ‖jA_v/P+h_v/2+iW_v/125‖<1/11. This is equivalent to missing all numerators prime to eleven
over P since translation supplies all lifts. It also forces every linked test of Step 2 to miss at each state.

Step 16 [15]. In particular take j=floor((q+1)/3) and k=q−2j, both units strictly between q/4 and q/2 as checked in ‘orbit’.
The latter is the reversal of doubling followed by adding r/125. Thus 2X_v(k)≡2W_v/125−4X_v(j) modulo one.
For every nonanchor at least one state has ‖2X_v‖≥‖2W_v/125‖/3 by the triangle inequality.
One state has this property on at least four rows, and one (possibly different) state has maximum doubled distance ≥M/3,
where M=max over nonanchors of ‖2W_v/125‖. This localizes the missing phase lemma to two specified states per q.

Step 17 [1–16]. OPEN_W76D_DEEP_ORBITS retains the previous necessary conditions, 15125∣H, the repetition exclusion and Step 15.
The replay does not eliminate these orbits. Unrestricted single-start rigidity for ten speeds remains open.
