# Few odd speeds in (n,2n] force one of two grids

Sprint at 453570f1. The point is to permit unrestricted odd speeds above 2n. They can answer two disjoint ranges of missing orders, so we have to account for reuse. Compare Sprint 1 odd-exterior Steps 2–12. The new argument is in Steps 3–10. No assumptions about divisibility patterns or complete doubling.

**Step 1. Statement.** Suppose n→∞, H=⌊9n/4⌋ and V⊆[1,H] integral, |V|≤n+o(n). Assume all but o(n²) reduced a/d, n<d≤2n, have some v∈V with ‖av/d‖<1/n, and V contains o(n) odd integers in (n,2n]. Then min_{j=1,2}|V Δ j[1,n]|=o(n). Thus for all sufficiently large n, a set V⊆[1,H] of size ≤n−1 hitting all reduced fractions through order 2n has Ω(n) odd speeds in (n,2n]. We need orders ≤n only for this exact corollary.
For d>n through 2n test inverse s with 1≤s≤n, gcd(s,d)=1. The possible speeds have residues 0,±s. The order and numerator recover s. Any o(n) exceptional speeds account for o(n²) ordered pairs (s,d) provided the candidate is not s itself, by the bounded number of nonzero multiples of d in the formulas.

**Step 2. Even labels through n.** All but o(n) are selected. For missing even s, t=s/n<1/2, take coprime odd d with

    max(1+t,9/8+t/2)<d/n<2−t.

For 1/2<t<1 take max(1+t,9/8+t/2,9/4−t)<d/n<2. These intervals have length bounded below off fixed small neighborhoods of 1/2 and 1. After s only d,d±s can hit, all odd in (n,2n] after clipping. A linear number of missing s gives ≫n² pairs, impossible. Here and below, a fixed interval of positive scaled length contains its expected count of integers coprime to s up to O(√n) by inclusion-exclusion, and a positive fraction of any linear-sized set has φ(s)/s bounded below since Σ_{s≤n}s/φ(s)=O(n) by squarefree expansion.

**Step 3. Three densities.** Pass to weak limits in real intervals and all fixed residue classes, by diagonal subsequences. Keep the following real densities normalized by 2/n, so all are in [0,1]. These are densities within each indicated parity class. With mass 1/n the corresponding densities on the full integer scale are half as large.
* f(x), missing odd s≤n at x=s/n.
* g(y), even d∈(n,2n] with d,2d both absent at y=d/n−1.
* r(z), selected odd speeds above 2n at z=v/n−2. Extend by zero outside (0,1/4).

Each answered even d costs a distinct even speed above n since the pairs d,2d are disjoint. Step 2 and the size bound therefore give

    ∫₀¹(f+g−1) ≥ ∫r.                                                  (1)

**Step 4. Local inequalities.** For almost every 0<x<y<1, when s and d are of the indicated parities and coprime, the only odd alternatives above 2n after s are d+s,2d−s,2d+s, with respective shifted coordinates x+y−1, 2y−x, 2y+x. Indeed d−s>n, 3d−s>H. On open regions of fixed eligibility we have

    f(x)+g(y)−1 ≤ r(x+y−1)+r(2y−x)+r(2y+x).                             (2)

On regions with none of the three alternatives, a stronger inequality holds:

    f(x)+g(y)+3f(x)g(y) ≤ 1.                                             (3)

For 0<y<1/4 and 5/8<x<3/4, the only odd possibilities outside (n,2n] are s and d−s. Here d+s<2n, 2d−s<2n, 2d+s>H and 3d−s>H. Thus

    g(y) ≤ (1−f(x)) + (1−f(1+y−x)).                                    (4)

**Step 5. Justification of (2),(4).** Apply native THM_ALL_RAYS Step 1 to the unary failure bits at the indicated forms on the integer inputs (s,d), restricting to s odd, d even. The failure bit at d is absence of both d and 2d. The bit at each other form is absence of that speed. Forms with image in (n,2n] of odd parity may be dropped by Step 1. Only o(n²) primitive pairs can have all remaining failure bits one. The forms left in (2) are s,d and either d+s or a subset of 2d±s, since x+y>1 implies 2y−x>1/2. In (4) they are s,d,d−s. They are primitive and pairwise nonparallel.
For almost every fixed real pair and fixed allowed 2-adic inputs, the complementary means thus have one full value or sum ≥2 almost everywhere on primitive inputs at the odd primes. Their unrestricted odd-prime means sum to ≥1 by native THM_ONE_PUNCTURE Step 7's argument. Keep the prime 2 fixed in this step. Among at most four forms only the prime 3 could exhaust all projective directions over the odd primes. Use Step 1 of THM_ONE_PUNCTURE there and THM_PROJECTIVE_MARGINAL above 3. Averaging the two independent 2-adic inputs of the stated parities makes each indicated output uniform on its parity class. This gives exactly (2),(4). Real positions for the limit theorem are s/n and d/n, so no translation of the integer inputs by n is involved.

**Step 6. Justification of (3).** In a rectangle without alternatives the two sets defining f and g have o(n²) coprime pairs across them. Write u,v for their limiting densities relative to their respective parities on the rectangle. Retain divisibility bits at odd primes through P. Each side has limiting product law with probabilities 1/p by CRT, and conditional membership functions F,G in [0,1]. Couple the two bit patterns independently across p, with joint probabilities 1/p,1/p,1−2/p,0 at 10,01,00,11. On the mean-zero subspace the conditional expectation operator has norm ≤1/2, since its eigenvalues are nonempty products of −1/(p−1) on the centered product basis.
The density of this coupling relative to independence has squared L² norm ∏(1+1/(p−1)²)=O(1). Under independence the expectation of FG restricted to no common small prime is O(1/P) for fixed rectangle by counting common multiples of primes above P (≤4n²/P pairs) and using the coprime bound. Thus by Cauchy–Schwarz

    uv−√(u(1−u)v(1−v))/2 ≤ E_coupled FG = O(P^(−1/2)).

Let P→∞ and square to get u+v+3uv≤1, also true if uv=0. Shrink rectangles to Lebesgue points.

**Step 7. Two possible sources of excess.** Pass to y=x in (2),(3) using small squares cut to x<y at Lebesgue points. Each linear argument has density O(1/side length) on a shrinking interval about its limiting value, and one-dimensional exceptional sets for f,g,r pull back to null sets on the diagonal. The original two-dimensional inequalities are averaged on the triangles, never evaluated directly on a null line. Set

    L=(0,1/4), M=(1/2,5/8), N=(1/4,3/4), J=(1/4,3/8).

Only L and M can have f+g>1. Write I,K for 8 times the integrals of (f+g−1)₊ on L,M respectively, D for 8 times the integral of (1−f−g)₊ on (0,1), and C=8∫r. On L the two images are r(x),r(3x); on M only r(2x−1). Hence I≤4C/3, K≤C/2. By (1),

    D ≤ min(I/4+K, I−K).

Let a=ess sup_L f, b=ess sup_M g, h=ess sup_L (f+g−1)₊. Then h≤a, I≤2h and K≤b, so

    D ≤ min(h/2+K,2h−K) ≤ 5h/4.                                        (5)

If h=0 then I=K=D=C=0. Suppose h>0 below.

**Step 8. Deficit forced in the middle.** Write F(a)=(1−a)/(1+3a), G(a)=1−a−F(a), k=3a/(1+3a). By (3) on L×N we have g≤F(a) throughout N up to null sets. In particular b≤F(a). On J×M, (3) also gives f≤F(b) on J.
On N outside M, diagonal (3) and g≤F(a) give

    1−f−g ≥ k(1−f).

Indeed if f≥a use g≤F(f); otherwise g≤F(a). On M we have 1−f≤(1−f−g)₊+b−(f+g−1)₊. Integrating (4) over 5/8<x<3/4, the two intervals of arguments are disjoint within N. On the part of M not reached, the unused amount of the b bound covers the unused integral of the positive excess since (f+g−1)₊≤g≤b there. Since ess sup_L g≥1−a+h we conclude

    D ≥ k(1−a+h−b+K).                                                   (6)

Also D≥min(G(a),G(b)). To see this on J, if f≤a the deficit is ≥G(a). Otherwise f∈[a,F(b)] and the deficit is ≥G(f)≥min(G(a),G(F(b))) by concavity, with G(F(b))=G(b). Recall 8|J|=1.

**Step 9. Incompatibility.** If a≤1/4 and b≥a, then b≤F(a) gives G(b)≥G(a), and G(a)>5a/4. If a≤1/4 and b<a, (6) already exceeds 5h/4, since its lower bound with b=a,K=0 exceeds 5h/4 at h=a by the same inequality, and k<5/4.
For a≥1/4 compare (5) and (6). The difference between the upper and lower bounds is largest in K at K=min(b,3h/4), since k<1. For 1/4≤a≤1/3 we have k≤1/2 so the difference is nondecreasing in h up to a. Even allowing K=3a/4 there, the difference is negative since

    k(1−F(a)+3a/4)>5a/4.

After clearing denominators the difference has sign −18a²+27a−5, positive at both endpoints and concave. If a>1/3 then k>1/2. The difference is affine for 0≤h≤4b/3 and decreasing thereafter. At h=0 it is −k(1−a−b)<0 if a<1 since b≤F(a)<1−a. At h=4b/3 the desired strict inequality is 3k(1−a)>(5−4k)b, which follows from b≤F(a) and 9a>5−4k when a<1. At a=1 we have b=0 and the difference is strictly negative for h>0.

**Step 10. Return to the grids.** We have C=0, so all selected odd speeds above n are negligible. Now (3) holds on the entire ordered triangle using the same proof. On the diagonal f+g≤1, so (1) forces equality and fg=0 a.e. The triangle inequality (3) excludes f=1 followed by g=1. Hence f=1 on (u,1) and g=1 on (0,u) up to null sets for some u∈[0,1]. If 0<u<1 choose max(0,2u−1)<y<u and u<x<(1+y)/2. Both x,1+y−x lie in (u,1), while g(y)=1. Small open rectangles retain these inequalities, giving ≫n² coprime pairs (Step 6) with both odd labels absent. The other possible odd blockers are above n, a contradiction.
When u=1 the first grid follows. When u=0 all but o(n) selected speeds are even. Almost every i≤n/2 has 2i present, and for almost every n/2<i≤n at least one of 2i,4i is present. A missing 2i thus requires i≤9n/16 up to o(n) exceptions. For n/2<i≤9n/16 choose odd q coprime to i in (7n/4,2n] and invert 2i. The only even candidate is 2i since 2q−2i>H. Thus only o(n) such missing 2i are possible. This argument applies on every subsequence.

**Step 11. Exact covers.** For the first grid see high/ Step 7. For the second, let m>0 speeds 2i, 1≤i≤n, be missing; there are <m speeds outside the grid. If i>15n/16 then at order 2i all φ(2i) numerators must be covered by odd speeds, each covering at most two, since 4i>H. This gives m≥φ(i)/2. Otherwise take odd q coprime to i in (n+i,2n] and invert 2i. No retained 2j hits since q>i+j. Each outside speed v covers at most a bounded number of these q, by divisors above n of v,v±2i, all nonzero of magnitude ≤5n. Thus m≫nφ(i)/i−O(√n) (meaning m≥c nφ(i)/i−O(√n)). Use φ(i)/i≥1/(1+log₂ n) then Σ(i/φ(i))²=O(n) as in high/ Steps 6–7 to force m≫n.

**Step 12. Scope.** The exact checks test ordinary rows, reflection ranges, scalar inequalities and constants. The weak limit argument uses the cited project results. No mixed-parity conclusion is assumed.
