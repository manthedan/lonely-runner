# Four omissions detected by ordinary denominators alone

Sprint 3, written against commit fd415a45. A finite packing is lifted by arithmetic progressions of centers. The proof uses no shifted rows, integrality gap, or unproved assumption on the distribution of primes.

**Step 1. Statement.** Set H=⌊9n/4⌋, e=1/100000 and λ(x)=∏_{p odd prime dividing x}(1−1/p). Take V⊆[1,H] in the positive integers. Put S=[1,n]∖V, A=S∩[1,n/2], B=S∖A. For each pair (i,p) below count x∈S with
     
    |x/n−i/16|≤e,    x≡p mod 8,    λ(x)≥1−e.
    (i,p)∈{(1,1), (2,5), (2,7), (8,4)}.
     
Let r be the least of the four counts. One may also multiply all four residues p by the same odd unit mod 8. Write Z for the labels of V above n except multiples of eight in (n,2n]. If |Z|≤(1/3+1/1000)n, then for all sufficiently large n there are at least rn/1000 distinct reduced a/q, n<q<2n, with ‖va/q‖>1/n for every v∈V. The measure of times on the circle satisfying those strict inequalities is at least r/(40000000n). We may assume r>0.

**Step 2. Certificate.** Pick one such missing x of each type. A pair j.s in its line means that the denominator h is ≡s modulo 8, with s multiplied by the same unit if used. Take all h coprime to this x satisfying
     
    j/16+4e < h/n < (j+1)/16−4e.
     
The following table was found by integer optimization. Only direct verification of the table is used.
     
    1,1   23.3 24.2 24.5 24.6 26.3 27.3 27.5 27.6 31.7
    2,5   18.6 18.7 19.1 19.7 20.1 20.6 20.7 23.7 29.7 30.7 31.2 31.6
    2,7   19.2 19.6 21.3 28.5 30.2 31.1 31.3 31.5
    8,4   24.1 24.3 24.7 25.1 25.5 26.1 26.7 27.1 27.7 28.1 29.3 30.1 30.3 30.5
     
We have n+x<h<2n since j−i≥16 and j≤31. At a/h with ax≡1 mod h, the labels with distance **at most** 1/n have residues 0,±x mod h. These are precisely x and the following high labels clipped at H, as 3h−x>3n:
     
    h−x, h, h+x, 2h−x, 2h, 2h+x.

**Step 3. Distinctness.** For a high expression dh+bx with d=1 or 2 and b=−1,0,1, mark slots
     
    (dj+bi+l, ds+bp mod 8),    l=0,…,d−1,
     
omitting first coordinates ≥36. The first coordinate m denotes the half-open interval [mn/16,(m+1)n/16). The image lies in the union of the indicated intervals before clipping since 4d>|b|. If all are omitted, the expression is strictly above H. In fact all boundaries of the combined interval have strict slack. Directly enumerating the 43 entries gives 128 marks, all distinct, all with m≥16 and none with m<32 and second coordinate zero. An odd unit permutes the residue coordinates. For one expression within one entry the image is injective in h. This proves that the high parts are disjoint and that only Z can meet them.

**Step 4. Count and measure.** The last line uses only odd h. In every entry the count of h is at least n(1/16−8e)(1−e)/8−O(√n), by inclusion-exclusion over odd prime divisors of x. The rounding cost is O(2^ω(x))=O(√n), separating the primes below four. The total coefficient 13420165797/40000000000 exceeds 1/3+1/500. Thus strictly more than n/1000 trials clear for sufficiently large n.

Use r disjoint choices of four labels, by listing r labels of each type and matching positions. All successes are distinct since h and the numerator recover x. Each of 4r pivots can give at most one fraction per h. At a success the margin is at least (2n−h)/(2n²). Arcs of radius (2n−h)/(20n³) are strictly clear and disjoint by reduced-fraction spacing ≥1/(4n²). For M successes the positive values 2n−h repeat at most 4r times each and sum to ≥M²/(8r). The measure is therefore at least M²/(80rn³). In fact the margin allows radius (2n−h)/(10n³), since 9/40<1/2 and 2/10<1/4. This gives M²/(40rn³) as claimed.

**Step 5. A second density deficit.** Suppose n→∞, |V|≤n+o(n), only o(n) odd elements in B, only o(n) y∈B divisible by four with 2y∉V, and only o(n) pairs u,2u both in S for u≤n/2. If just o(n²) ordinary P2 tests (all reduced fractions with n<q≤2n) clear at ≥1/n, or the strictly clear measure tends to zero, then for some absolute c>0 eventually
     
    L=|A|+#{b∈B : b≡2 mod 4} ≤ (1/3−c)n.

Indeed, |Z|≤L+o(n) by subtracting selected doubles of upper multiples of four. Delete the lower endpoint of every exceptional pair from S, losing o(n). All labels counted by L belong to the disjoint pairs (4^j u,2·4^j u) for odd u and 4^j u≤n/2. There are n/3+O(log n) pairs from summing the geometric series, each contributing at most one. Step 1 now gives r=o(n).

**Step 6. Why saturation forces four types.** If L/n approaches 1/3 almost every such pair contributes one counted element. For odd u∈(n/16,n/8] the pairs (u,2u), (4u,8u) must therefore both contribute except on o(n) roots. But 8u is above n/2 and divisible by four, hence uncounted. Thus 4u and then u must be omitted, by doubling exclusion.

Every fixed open subinterval of (1/16,1/8) contains a positive density of u/n in each odd residue mod 8 with λ(u)≥1−e. Indeed exclude odd primes up to fixed P>2/e by CRT. Conditional on this positive-density set, the limiting mean of ∑_{p>P,p|u}1/p is ∑_{p>P}1/p²≤1/P by CRT for each fixed p and the summable bound from counting all multiples. Use Markov and the product inequality. Taking intervals near 1/16 and 1/8 of width e/5 gives all four counts ≫n, since 4u≡4 mod 8 and λ(4u)=λ(u). This contradicts r=o(n). All density gains are uniform, since a failure of uniformity gives a diagonal sequence tending to saturation with the normalized errors tending to zero.

**Step 7. Scope.** This deficit concerns L. The stronger sum counting every positive odd 2-adic valuation in B is treated in half/ Step 11 with first shifts. The deficit in saturation/ Step 2 concerns all omissions together under different hypotheses. None implies a solution for arbitrary mixtures of upper omissions.
