# Rational witnesses through denominator 6n for lists that miss part of every half-prefix (Sprint 9 follow-up)

Follow-up experiment to Sprint 9, 27 December 2026. Throughout, n counts the stationary observer and V is a set of n−1 distinct positive integer speeds with V⊆[1,3n] and gcd V=1. A *strict witness* is a reduced fraction a/q, 0≤a<q, with n·min(av mod q, −av mod q)>q for every v∈V, i.e. a time a/q at which every runner is strictly farther than 1/n from the observer. K(V) is the number of strict witnesses with q≤6n; a/q and (q−a)/q count separately. For an integer d≥1, V is *d-admissible* if for every step G≥1 at least d of the numbers G, 2G, …, ⌊n/2⌋G are absent from V. The rate ε corresponds to d=⌈εn⌉.

**Step 1 [THM_S9_WITNESS_MINIMA, statement]:** For 8≤n≤21 the minimum of K(V) over d-admissible V is as follows (columns: d=⌈n/8⌉, ⌈n/6⌉, ⌈n/4⌉; the fourth column is the minimum at d=⌈n/8⌉ over lists with no strict witness of denominator ≤3n; the last counts the minimizing lists at d=⌈n/8⌉).

| n | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| K at ⌈n/8⌉ | 0 | 4 | 10 | 6 | 8 | 2 | 10 | 14 | 12 | 20 | 20 | 22 | 16 | 20 |
| K at ⌈n/6⌉ | 0 | 4 | 10 | 6 | 8 | 6 | 10 | 20 | 18 | 20 | 20 | 24 | 22 | 24 |
| K at ⌈n/4⌉ | 0 | 14 | 10 | 6 | 10 | 18 | 18 | 20 | 24 | 40 | 36 | 34 | 24 | 48 |
| none through 3n | 0 | 28 | 50 | 70 | 20 | 88 | 118 | 70 | 156 | 214 | 232 | 172 | 284 | 218 |
| minimizers | 1 | 2 | 2 | 1 | 1 | 1 | 13 | 2 | 1 | 1 | 2 | 3 | 2 | 1 |

So the minimum is positive for 9≤n≤21 in all three classes and zero at n=8, where {1,4,5,6,7,11,13} has only the equality times a/8, a odd. At n=13, d=2 the unique minimizer {1,2,3,5,7,8,9,10,11,12,17,19} has exactly the witnesses 6/25 and 19/25.

**Step 2 [upper bounds of Step 1]:** `minima.txt` and `blocked.txt` list the minimizing lists (fields: kind, n, d, K, search nodes, speeds). `verify.py` checks every list for admissibility, recomputes K from the definition and through the project oracle, and checks the fourth-column lists have no witness through 3n.

**Step 3 [lower bounds of Step 1: an exhaustive search]:** `race.hpp` builds, for each q≤6n and each reduced inverse numerator h mod q up to sign, the *row* of speeds v∈[1,3n] with v≡jh (mod q), |j|≤⌊q/n⌋; the two fractions ±h⁻¹/q are strict witnesses iff V avoids the row (the same computation as Step 5). K(V) is the total weight of rows avoided. `exact.cpp` minimizes this by branch and bound: each branch either selects the first not-yet-excluded speed of an outstanding row, or avoids the whole row and pays its weight, which partitions all completions; prefix caps ⌊n/2⌋−d are enforced when a speed is selected and rechecked, with size and gcd, on completed lists. Pruning uses only valid lower bounds (rows with no selectable speed must be paid; of p pairwise disjoint outstanding rows at most as many as there are free slots can be hit; a fractional charge bound). Ties are kept, which gives the last row of the table. For the fourth column every row of denominator ≤3n gets weight 36n²+1.

**Step 4 [what was checked twice]:** The whole search was run once by its author and rerun once on import from the same source with identical output. A separate direct-numerator search without the inverse rows or the charge bound (`crosscheck.py`, output `crosscheck.txt`) excludes every smaller value for n=9,…,13 in the first and fourth rows only. On audit a second program by another author (a pseudo-Boolean satisfiability check with z3, built from direct numerators and sharing no code with the search) re-proved the lower bounds in these cases: d=⌈n/8⌉: n=8–14; d=⌈n/6⌉: n=8–14; d=⌈n/4⌉: n=8–14; the no-witness-through-3n row: n=8–17. The remaining entries (d=⌈n/8⌉: n=15–21; d=⌈n/6⌉: n=15–21; d=⌈n/4⌉: n=15–21; the no-witness-through-3n row: n=18–21) rest on the one program.

**Step 5 [THM_S9_WITNESS_WINDOWS, the exact residue test]:** Here V is any set of positive integers ≤3n (no condition on size or gcd). Let K_j be the number of strict witnesses with jn<q<(j+1)n, X_j={1≤x≤⌊n/2⌋ : x,2x,…,jx∉V}, m_j=|X_j|, and B₁, B₂, B₃ the numbers of v∈V in (5n/4,5n/2), (3n/2,3n], (5n/2,3n]; B₄=0, (c₁,…,c₄)=(3,5,1,0). Let I₁(x)=((3n+x)/2,2n), I₂(x)=(2n+x,3n), I₃(x)=(3n+2x,4n), I₄(x)=(4n+2x,5n) and C_j(x)=#{q∈I_j(x) : gcd(q,x)=1}. Then

    K_j ≥ 2·Σ_{x∈X_j} max(0, C_j(x) − c_j·B_j)      (j=1,2,3,4).

Proof. Fix x∈X_j, q∈I_j(x) coprime to x, and a with ax≡±1 (mod q). Since jn<q<(j+1)n, a/q fails to be strict iff some v∈V has av≡r (mod q) with |r|≤j, i.e. v≡±rx (mod q). In [1,3n] these v are: rx for 1≤r≤j (absent, as x∈X_j), and q+rx for −j≤r≤j, since 2q−jx>3n in every row. For j=3, q−2x>3n leaves only q−3x; for j=4, q−4x>4n−2x≥3n leaves none. The remaining blockers lie in (5n/4,5n/2) for j=1 (q−x>(3n−x)/2≥5n/4, q+x<5n/2), in (3n/2,3n] for j=2, in (5n/2,3n] for j=3. For fixed x one speed equals q+rx for at most c_j values of q, so at least C_j(x)−c_jB_j orders q give two strict witnesses ±x⁻¹/q (distinct as q>2). The fraction determines x as the residue of ±a⁻¹ below q/2, so nothing is counted twice.

**Step 6 [5, density form]:** With an absolute implied constant,

    K₁ ≥ m₁²/3 − 6m₁B₁ − O(n log n),   K₂ ≥ 2m₂²/3 − 10m₂B₂ − O(n log n),
    K₃ ≥ m₃³/(3n) − m₃B₃ − O(n log n),  K₄ ≥ m₄³/(3n) − O(n log n).

Proof. An open interval of length L has at least Lφ(x)/x−τ(x) integers coprime to x, and Σ_{x≤n/2}τ(x)=O(n log n). Also Σ_{x≤n/2} x/φ(x) ≤ (n/2)·Π_p(1+1/(p(p−1))) < 3n/2 (expand x/φ(x) over squarefree divisors; the logarithm of the product is below Σ_{i≥2}1/(i(i−1))=1), so by Cauchy–Schwarz any k indices x≤n/2 have Σφ(x)/x ≥ 2k²/(3n). The intervals I₁, I₂ have lengths ≥n/4, n/2. For j=3,4 use only the ⌈m_j/2⌉ smallest x∈X_j; each has n−2x≥m_j−1. Insert into Step 5; the rounding costs O(n).

**Step 7 [6, necessary conditions for few witnesses]:** Along any sequence of sets V⊆[1,3n] with Σ_jK_j=o(n²): B₁≥m₁/18−o(n), B₂≥m₂/15−o(n), B₃≥m₃²/(3n)−o(n), m₄=o(n). (Divide Step 6 by n² and pass to convergent subsequences of the bounded ratios.) In particular a ⌈εn⌉-admissible sequence with K=o(n²) has at least εn/18−o(n) speeds strictly between 5n/4 and 5n/2, and almost every x≤n/2 has one of x,2x,3x,4x in V.

**Step 8 [6, the two-multiple condition alone is not enough]:** For 24|n let V=[1,n−1]∖{even x : n/4≤x<n/2} ∪ (3n−n/8, 3n]. Then |V|=n−1, 1∈V, every x≤n/2 has x or 2x in V, and V is n/8-admissible: step 1 misses exactly n/8 positions; steps 2 and 3 meet no inserted speed inside the tested prefix and miss at least n/8; a step G≥4 has fewer than n/4 positions below n and at most n/8 inserted ones among its ⌊n/2⌋. Here m₁=n/8 and B₁=0, so K(V)≥K₁≥n²/192−O(n log n).

**Step 9 [OPEN_S9_HALF_PREFIX_DENSITY, the question]:** Fix 0<ε<1/2 for which admissible lists exist for all large n. Is there c_ε>0 such that for all sufficiently large n every ⌈εn⌉-admissible V (n−1 speeds in [1,3n], gcd 1) has K(V)≥c_εn²? By the project's two-sided comparison between K at this height and the strict safe length (THM_S8_FAREY_LINEAR), this is the same as a positive lower bound for the strict safe length on this class. Steps 1, 7, 8 are the evidence and the known necessary conditions; they decide nothing for large n. Larger searched lists (n up to 480, K/n² down to 481/7200) are upper bounds from a heuristic search and are not part of this package. The project's later fixed-cutoff work counts a different statistic (capped triples at a fixed cutoff) and does not settle this question.

## Review record
The experiment and Steps 5–8 have one author and no independent reader in the sprint. On import the proofs of Steps 5–8 were checked line by line, the exhaustive search was rerun from source (identical output, about five minutes), and `verify.py` recomputed every stored value. Left out: the classification of denominator bands at n=13 and the heuristic values for n≥24.
