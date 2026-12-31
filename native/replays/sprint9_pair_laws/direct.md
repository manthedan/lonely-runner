<!-- Sprint 9 (27 December 2026) source file round8/threecheck/direct.md, copied on import. Links to files outside this package were reduced to their text. Where it disagrees with blueprint.md, the blueprint wins. -->

# From a single safe time to many pair laws, without smaller races

27 December 2026. Research draft for independent attack. This uses Combined, §§4–11 and Tilt, §§5–14 for the two primes, and the conditioning idea of Height, §§7–9. The change is to choose a divisor and real cutoff by a weighted average **before** drawing either prime. Only the shifted times get random lifts and displacements. The given safe time need not have any controlled denominator, margin or nearby safe point.

## Statement

1. Let n be sufficiently large, V any n−1 distinct positive integers, and S the set of t modulo one with ‖vt‖≥1/n for all v in V. If S is nonempty, then **at least c n² unordered pairs** each admit one probability on the actual closed safe set after their deletion at the unchanged radius 1/n, with mass ≤2/5 on ‖ut‖<1/n simultaneously for every positive integer u. Here c>0 is absolute. No induction, height bound on V, or common bound on u is assumed. This proof uses three inputs.

   * [One hit, §§1–10](one_hit.md), reviewed in the verdict, gives absolute γ>0 for the length of the set with at most one strict hit.
   * [K, §§1–8](kernel.md) supplies the prime law in §8, including the proportional interval prime count. See the verdict for the source check.
   * Polynomial Height, Theorem 1, 17 December 2026, pinned c87e930c, applied once at N=n and tolerance 1/2 on the original V. I take this internal theorem as an input, without re-auditing it. The proof below only needs a set of >.51n multiples of G up to H with H/G≤n^C when |S|<5/n. Strict and closed safety differ in length by zero, since there are only finitely many tie points.

2. Fix **any** t₀∈S. If |S|≥5/n use normalized length there for all pairs. Otherwise apply the argument in Three times, §§4–6 to V at t₀. With β=γ/16, M=⌈200/β⌉ it either supplies the conclusion directly, or for an absolute 0<α<1/8 at least αn labels satisfy
       
       ‖l w t₀‖ ≤ M/n   for some integer 1≤l≤M.                          (1)

   Indeed at least γn/4 labels have private length ≥β/n and fewer than γn/16 of those can have all these norms ≥M/n in the latter branch. Take α=γ/16 with γ≤1. Obtain G,H from §1 and put η=α/8.

## Choosing g dividing G and B at least H

3. Write L=log n. Vary an **integer** R in [n^(2/3),n/L^10]. Put

       B=H·2^R,    T=n L^6/R,    F=R log T.

   For each prime q≤T, keep in g the power with exponent max(0,ν_q(G)−⌊R/q⌋). Write d_w for the part on these primes of g/gcd(g,w), and e_w for its part on primes >T. The latter is determined in §4. The log cost on primes ≤T is ≤R Σ_{q≤T} (log q)/q = O(F). Indeed the primes in (2^(j−1),2^j] divide the central binomial coefficient of order 2^j, giving O(1) in the sum per band.

4. For the part of g above T start with that part of G. Whenever some prime q>T divides e_w for at least T/L³ labels with 1<e_w≤n⁴, divide this part of g once by q and recompute the orders. The cost is ≤4L in logarithm per division. Charge the labels counted at the division. Each loses a prime factor of its nonincreasing e_w and can be charged only O(L) times after it first enters e_w≤n⁴. Thus the log cost is O(n L⁵/T)=O(R/L). This operation starts afresh at each R and never alters d_w. At termination, for every q>T,

       #{w : 1<e_w≤n⁴, q|e_w} < T/L³.                                    (2)

   In particular A=B/g satisfies log A=O(F), with F=o(n/log n) uniformly. No estimate on log g is needed.

5. For fixed w the sequence d_w(R) decreases weakly by divisibility, since T decreases and ⌊R/q⌋ increases. Every constant run of value d>1 lasts at most q steps for any prime q|d. In q increments either that prime leaves the cutoff or its exponent drops. If the successive distinct nonunit values are d₁,…,d_j, each ratio d_i/d_{i+1} is ≥2. For i<j a prime q whose exponent falls at that transition gives run length ≤q≤d_i/d_{i+1}. The final run contributes ≤1 to the reciprocal sum. Thus, including truncation at both ends,

       Σ_{R : d_w>1} 1/d_w ≤ 1 + Σ_{i=2}^j 1/d_i ≤ 2.                      (3)

   Moreover 1<d_w≤n⁴ holds for at most O(n^(1/3)L⁷) values of R, since there are O(L) such runs and q≤max T≤n^(1/3)L⁶. This estimate uses only the small-prime part. Monotonicity of e_w across choices of R is neither assumed nor needed.

6. Put c₀=η/2. There is a single R with

       #{w : 1<d_w≤n⁴ or B<w≤Bn⁴} = o(n),
       (F/n) [ Σ_{w : d_w>1} 1/d_w
                 + Σ_{w : w>c₀ n B} min(1,4nB/w) ] = o(1).               (4)

   Give each R weight 1/F. Their total tends to infinity by comparison with the integral, which is the log of the ratio of the endpoint values of log T, of orders L and log L respectively. For the first line each w costs o(1) in unnormalized weight by §5, the fact that the real band lasts O(L) steps, and 1/F≤n^(−2/3). For the second line F cancels. The first summand is controlled by (3), and each w contributes O_η(1) to the second by geometric summation in B up to w/(c₀n). Divide the first count by n and minimize the sum of the two nonnegative quantities. This proves (4) with uniform errors. Fix this R, g and B for the rest of the proof.

7. Let X be the set of v=w/g with w in V, g|w and w≤B. These integer labels include the majority after division. The chosen g need not be their original common gcd. There are m<.49n outsiders w, meaning all members of V outside gX. Put s=g t₀ using any real representative. Then ‖v s‖≥1/n on X. By (1) at most (1−α)n of X lack that property (1) at s in divided units, even if many of the original witnesses to (1) were omitted.

## Two primes and a lift at a shifted position

8. Set D=10⁵ and E=10⁴ D. Fix 0<b<min(1/(8M),1/(10E)). Choose k prime by K with parameters b,η, hence an<k≤bn for a fixed 0<a<b. Draw p prime uniformly in [(1−η)k,(1−η/2)k]. Each k atom and each conditional p atom is O(L/n). Choose J uniformly modulo p, independently of the later lift variables. Define

       Y=(k s+J)/p,        h=1/(4n²A),        t=(Y+δ+K₀)/g,               (5)

   where δ is uniform on [−h,h]. The lift K₀ is a residue modulo g. Its initial law is uniform, independent of δ. We specify the later conditioning below. This formula is used only at shifted positions.

9. Count core hits by ‖vY‖≤(1+1/n)/n. Every miss clears even after displacement. A hit requires an integer z with |kvs−z|≤p(1+1/n)/n<k/n and vJ≡−z mod p. Thus k∤z by safety. For v satisfying (1) at s, the integer lz−k round(lvs) has absolute value ≤2bM<1, impossible since k>l. If p∤v a hit fixes J, so the mean number of moving core hits is at most

       (1−α)(2+η)/(1−η) < 2−α,

   by K, which bounds the expectation in k of (n/k) times the indicator of an integer z not divisible by k within k/n of kvs. In particular at least α/2 of the probability has at most one moving core hit.

10. For any w in V divisible by g with v=w/g, p|v and ‖vY‖≤(1+η/4)/n, there is an integer z' with |k(v/p)s−z'|≤(1+η/4)/n. We have k∤z', since otherwise ‖vs‖≤(p/k)(1+η/4)/n<1/n, contrary to t₀∈S. For fixed v,p at most one k works, as two distinct reduced fractions z'/k would differ by at least 1/(kk') and (k+k')(1+η/4)<n. Among w≤Bn⁴ the number of eligible p per such w is O(F/L), since v≤A n⁴. Discard all these grids for all such w at cost O(n·(F/L)·(L/n)²)=o(1). Among multiples of g, this takes care of all stationary core hits and stationary displaced hits when w≤c₀ nB, because |vδ|≤c₀/(4n).

11. Fix k,p,J. First draw δ and the coordinates of K₀ at primes ≤T uniformly and independently. **Given these**, draw its remaining prime-power coordinates independently uniformly, conditioned on avoiding the strict hits at every label with 1<e_w≤n⁴. There is always positive probability of avoidance for large n, and the initial distribution of δ and the first coordinates is preserved by this order of sampling.

   Indeed before conditioning, each such event uses ≤C₁L prime coordinates, for an absolute C₁, and has probability ≤2/n+1/e_w≤2/T. The phase increment is uniform on a translated grid of order e_w by the Chinese remainder theorem. Each coordinate occurs in <T/L³ events by (2). Conditioning on avoidance of any subset of the other events gives probability ≤4/T. Induct on subset size, first omitting neighbors so independence applies and restoring at most C₁T/L² neighbors using smaller cases. The factor is at most (1−4/T)^(−C₁T/L²)=1+o(1), and positivity follows by imposing avoidances one at a time. The same restoration factor, enlarging C₁ by an absolute constant if needed, applies to any further test whose probability is bounded after fixing all but ≤C₁L specified coordinates. Omit all avoidances involving those coordinates, use the bound uniformly in the others and restore. In particular if e_w>n⁴, select successive full prime powers of e_w until their product exceeds n⁴, requiring O(L) coordinates even for unbounded e_w. Such a label costs ≤(1+o(1))(2/n+n^(−4)).

12. After §11 the same bound holds for e_w=1, d_w>n⁴ by the untouched small coordinates. For e_w=1 and w>Bn⁴ average first in δ, whose w-phase ranges over length w/(2n²B), giving cost ≤2/n+4nB/w≤2/n+4/n³. These bounds hold at **each** position. The remaining outsiders, called boundary labels here, have

       e_w=1,    d=d_w≤n⁴,   w≤Bn⁴,   and either d>1 or w>B.

   There are o(n) by (4). We next bound their total conditional hit probability, summed over these labels and averaged over k,p,J before any owner selection. Count discarded grids of §10 as zero.

13. For a boundary label put U=w/gcd(g,w)=d w/g≤n⁸A. If p∤U, average over J and K₀ at fixed δ. Since e_w=1, the conditioning of §11 has no effect. The phase increment U(J+p K₀)/(pd) is uniform on a pd-grid, by coprimality with pd and uniform K₀ modulo d. The cost ≤2/n+1/(pd) sums to o(1). If p|U, its marginal probability is O(F/n) by divisor counting. For d>1, the cost given the grid and J is ≤2/n+1/d. For d=1 only w>c₀ nB remains by §10, with cost ≤2/n+min(1,4nB/w) by averaging δ. Thus the total cost tends to zero by (4). In particular discard a further o(1) of the original positions so the sum at each remaining position is o(1), by Markov's inequality.

14. At each remaining position condition the law of §11 on avoiding all remaining outsiders. The cost of rejection is ≤(2+o(1))m/n+o(1)<.99 for large n by §§12–13. Thus this **final** conditioning costs a factor ≤100, position by position. It does not change the grid or position probabilities. There is no lower bound needed on the joint probability of the earlier avoidances in §11.

## Owners and outputs

15. A probability ≥α/2−o(1) of original positions survives the discards with at most one core hit. If a probability ≥α/8 has zero, condition on those and use (5) with §§11,14 for every pair. Otherwise a probability ≥α/4 has exactly one. In each grid collect the remaining such J. Their owners are distinct by §9. The expected count of these positions is ≫n as p≫n, so the expected unordered pair count is ≫n² by Cauchy–Schwarz. Since individual pair incidence probabilities are ≤1, Ω(n²) pairs each occur on a probability ≫1 of grids. For each such pair i,j condition the grid on its occurrence. Take equal masses at **the unchanged actual t₀** and the two laws (5) at the corresponding positions with §§11,14. The actual erasures are gi,gj. All sampled points are legal for the pair, including equality. No extra position with an arbitrary owner enters this branch.

16. Test any positive integer u. Write f=g/gcd(g,u), U=u/gcd(g,u). For f≥D, at either shifted position the hit cost before §14 is ≤(1+o(1))(2/n+1/D). Indeed if the part of f above T exceeds n⁴ use the selection at the end of §11. Otherwise the event uses O(L) large coordinates. Apply the factor from §11 at each fixed δ and small coordinates and then integrate, recovering the uniform f-grid bound times 1+o(1). For f<D, a hit implies ‖U(Y+δ)‖<D/n. If Uh>E/n, integration in δ before §14 gives ≤2D/n+D/(nUh)≤2D/n+D/E. In either case the shifted load after §14 is below 1/20. This suffices even charging t₀ in full.

17. Now f<D and Uh≤E/n, so log U=O(F). The probability p|U is O(F/n)=o(1), even after the constant-factor selection of §15. For the other primes a hit requires ‖U Y‖<(D+E)/n, which selects at most one J as 2(D+E)/n<1/p. In the zero case its cost is O(1/n) before the constant-factor conditioning. In the pair case at most one shifted position can hit. If also the original anchor hits, write r=round(U s), so |U s−r|<D/n. Then p divides kr+UJ by integrality and (kD+p(D+E))/n<1.

18. For the position of i, with z as in §9, this gives U z≡i k r mod p. For fixed i,u,p there is at most one k, since two would imply p|k'z−kz' and |k'z−kz'|≤(k+k')p(1+1/n)/n<p. Vanishing is impossible because k∤z and the denominators k,k' are distinct primes. The argument for j is identical. There are at most n possible p, so this exceptional set costs O(L²/n) even after the selection in §15. Outside it and p|U at most one of the three positions can hit, regardless of the final lifts and displacements. Thus the load in the remaining range is ≤1/3+o(1), uniformly in u. All parameters and laws were chosen before u. This proves §1 on the stated inputs.

19. **Scope and next test.** Even a single pair with loads strictly below half on its two erased speeds gives a safe time by the union bound. Hence for sufficiently large n the finite-horizon question and ordinary safety agree on each original list under the inputs of §1. This is no existence proof in the absence of a safe time. The next independent check should try to force many stationary hits with d_w>1 by putting prime divisors of size comparable to n in the numerators U at every scale. It must defeat (3)–(4) after the separate large-prime divisions, or exhibit a dependence missed in §§11–14. A common multiple of all denominators of a finite set of rational atoms would indeed break an unsmoothed construction.
