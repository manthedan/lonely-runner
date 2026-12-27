# A positive fraction or a single free order below height four

**1. Theorem.** Let 2≤C<4 and 0<α<1 be fixed. Take distinct positive integer speeds V=V_n through Cn+o(n), |V|≤n+o(n), n→∞. Assume o(n²) misses among the reduced a/q in the two bands

    2−α < q/n < 2,          3−α < q/n < 3,

where a hit means ‖av/q‖≤1/n for some v∈V. An order is free if it divides no selected speed. For U the orders (2−δ)n<q<2n avoiding primes through P, let β be the limsup in P→∞ of the limsup in δ↓0 of the liminf in n of the fraction of U free. The following conditions are equivalent.

* β>0.
* β=1.
* The symmetric difference from the nearest integer grid g[1,n], 1≤g≤C, has size o(n).

With o(n²) additional misses in **2<q/n<2+α**, they are also equivalent to existence of free orders k/n→2 from below with φ(k)/k→1 and o(n) missed reduced trials at k, or to existence of a unit tiling direction for each weak limit. Thus the one-order criterion applies in particular to ordinary testing through 3n at every fixed height below four. No shifted trials or orders near n are needed. This result gives a dichotomy. It does not prove that a sequence must have β>0.

**2. Reduction to integer lengths.** Work on any extraction with a weak limit. If β>0, [gap Steps 1–10](../../blueprints/sprint7_gap.md) give a signed interval model on a finite period L up to o(n) edits, with the zero interval active and the cells 2i−I_i in order after multiplying labels by a unit. [Asym Steps 1–7](../../blueprints/sprint7_asym.md) give centering for C<4 using just the two bands. Write R_i for the radius of I_i, or 0 for an empty class. Thus R_{−i}=R_i, g=R₀>0, and the cells of length R_i centered at the active integers i tile the real line. All the coordinates in what follows are in the relabeled classes.

In direction 1 a multiple m q cannot account for orders just below 3n. Indeed R_m≤2m−g for m>0 active by disjointness with the zero cell. Inverting h≡0 mod L at q≡1 mod L, and taking q/n↑3, the line must be covered by x or 2x in the union of the closed intervals centered at i of radius R_i/3 for active i. Here x=h/q. This is exactly [asym Step 2](../../blueprints/sprint7_asym.md), with failure on any open rectangle impossible by counting coprime pairs. Apply [radii Steps 2–3](../../blueprints/sprint7_radii.md) **in this one direction**, which use only that tiling and the doubled-gap condition. The first positive center is g. In particular g is integral. Consecutive positive lengths sum to twice the center distance, so all positive lengths have the same parity as g and are integers. For even g all equal 2 since C<4, giving the grid of step 2. Otherwise they belong to {1,3}.

**3. A Fourier bound with missing directions.** In the odd case put H_i=1_{R_i=3} and B_i=1_{R_i>0}. At every integer exactly one tile contains that integer in its interior. Hence

    H_{i−1}+H_{i+1}=1−B_i,        H_i+H_{i+1}+H_{i+2}≤1.              (1)

For every unit u mod L with H_u=0, no multiple can hit in its class just below 2n. Indeed R_u≤1 and all other multipliers are too large. This direction tiles by gap Step 9. Therefore H_{i−u}+H_{i+u}=1−B_i at every i. At any nonzero Fourier coefficient of H of character order m with value ζ on 1 this forces ζ^u+ζ^{−u}=ζ+ζ^{−1}, or u≡±1 mod m. In particular **every** unit failing this congruence has H_u=1.

Suppose a prime power p^a dividing m exceeds the corresponding power allowed by 60. This means p^a≥8 at two, ≥9 at three, ≥25 at five, or p≥7. Choose u=3 mod p^a for p=2 and u=2 mod p^a otherwise. Both u and u+2 are units at p and neither is ±1 mod p^a. At every other prime dividing L choose a residue avoiding 0 and −2, possible also at two. By CRT we have units u,u+2 modulo L, both forced long. This contradicts (1). Thus every Fourier order divides 60. By Fourier inversion and (1), H,B and R have period 60. This conclusion used only the good directions, which were unknown.

**4. Eight patterns.** To apply the unit identities modulo 60, first pass to a common multiple of L and 60. Every unit modulo 60 lifts to this common period. The identities in Step 3 therefore hold on the 60-cycle. The following finite enumeration uses only symmetry H_i=H_{−i}, the spacing bound in (1) and the identities for units with H_u=0. The entries are R, written with least period, starting at index zero.

    word           b   c   Y    X
    1              grid of step 1
    110301         0   1   3   5/4
    1103010301     5   4   2   1/4
    1030           0   1   2   1/4
    301110         2   1   2   1/4
    3010           2   1   2   1/4
    3003010300     5   1   2   1/4
    300            grid of step 3

For reproducibility, append bits 0 through 30 inclusive, starting with the empty word. Always branch to zero and branch to one exactly if the preceding at most two bits are zero. Reflect using indices 29,…,1 to make length 60. Reject any cyclic triple of sum >1. At every unit u with H_u=0 check that the entire array of sums H_{i−u}+H_{i+u} equals the array for u=1. Recover R_i=1−H_{i−1}−H_{i+1}+2H_i. The accompanying exact verifier implements this exhaustive procedure.

**5. Kill the six other words.** For a row of least period d, take q,h in classes b,c mod d respectively. A unit relabeling can be implemented modulo d by lifting the original relabeling to the common period, then reducing. We have gcd(b,c,d)=1 in every row. Approach q/n=Y from below and h/n=X. Each possible hit would require a nonzero pair (t,j) with 0≤t<Y and

    R_{tc+jb}>0,           |tX+jY| ≤ R_{tc+jb}.

For t=0 require j>0. It suffices to take |j|≤3 since 0<X<Y/2 and all radii are ≤3. Direct substitution in each row leaves no possibility. Every strict exclusion persists on an interior rectangle in the indicated band. Coprime pairs there have positive density by CRT and the reciprocal-square tail. The primitive numerator is inverse to h, and o(n) edits cost only o(n²) pairs as in asym Step 2. This contradicts the test hypothesis. The word 300 requires C≥3 and gives the grid of step 3. A unit relabeling preserves the grid words. Every subsequence has now been reduced to grids on a further extraction.

**6. Converse and role of the extra band.** A grid of step g has free orders in U for P≥g and δ<1, since q>n is prime to g. Each edit can block only O_C(1) of these orders. For fixed P,δ the population is linear in n. Hence β=1. The additional equivalences follow by [fan Steps 1–7](../../blueprints/sprint7_fan.md).

The band above 2 is genuinely needed in that one-order argument if only the left band at 2 is available. For odd primes p let n=(p+1)/2 and take all odd labels through 2n except p. This has n−1 speeds, hits every reduced trial at n<q<2n strictly, and k=p is free with no misses. Even q uses an odd smaller signed inverse, odd q other than p is selected, and at p exactly one of h,p−h is odd for 0<h<p. Nevertheless β=0 since only p is free among the filtered odd orders, and the signed odd profile on (−2,2) tiles for all odd directions by parity. This last control makes no claim about the band below 3.
