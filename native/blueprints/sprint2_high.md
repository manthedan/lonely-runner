# Missing speeds cannot concentrate in the lower half

Use n for the total runner count. The ordinary test here has no shifts. The proof combines disjoint terminal rows with the optimal count on each doubling chain. Compare Sprint 1 doubling-revised Steps 3–9 and short-orders Steps 3–5. The argument is self-contained.

**Step 1. Statement.** Let n tend to infinity and V⊆[1,3n] be sets of positive integers. Put T=|V∩(n,3n]|, A=[1,n/2]∖V, B=(n/2,n]∖V and D=#{x≤n/4:x,2x∉V} (integer labels throughout).
Suppose at most o(n²) reduced a/q in [0,1) with n<q≤2n satisfy ‖va/q‖≥1/n for all v∈V. Then

    |A| ≤ D + (91/92)T + o(n).

In particular, if |V|≤n+o(n) then |B|+D≥T/92−o(n). Under the same size bound with D=o(n), on every subsequence with |V Δ [1,n]|≫n we have |B|≫n.

**Step 2. Price of one gap.** For x∈A, let t=x/n. Test orders n+x<q≤2n coprime to x, with a the inverse of x modulo q. The only blockers are x and

    q−x, q, q+x, 2q−x, 2q, 2q+x

clipped at 3n. This follows from the residues 0,±x, since 3q−x>3n. The six labels exceed n. The first triple is at most 2n+x, the second strictly larger. A speed therefore pays at most three times as q varies. In the terminal range 2n−x<q≤2n, the first three images have disjoint intervals. Of the second triple, only 2q−x can occur since 2q>4n−2x≥3n. Hence no reuse there.
The indices (q,a) recover x. Thus off o(n) exceptional x there are o(n) failed tests per x, uniformly, by Markov. Inclusion-exclusion counts coprime q in any interval of length L with error ≤2^ω(x)≤2√x. Consequently with λ(x)=∏_{p odd prime, p|x}(1−1/p),

    max(t,(1−t)/3) λ(x) ≤ (1+1_{2|x})(T/n+o(1)).

This is a constraint on each gap separately. A speed may be used again at every other x.

**Step 3. Delete defects and truncate primes.** Delete from A the D lower members of offending pairs and the o(n) exceptions above. The survivors contain no x,2x. Fix a cutoff P≥3 and 0<θ<1. Discard those x with Σ_{p>P,p|x}1/p>θ. This costs at most n/(2Pθ) by counting multiples. For each divisibility pattern at odd primes through P write L for its partial product for λ, and w for its density (product of 1/p for divisors and 1−1/p otherwise). Then λ≥(1−θ)L on surviving labels. Every m odd with this pattern has all its doubles in the same pattern. The number of such m in any interval of length R is wR/2+O_P(1) by the Chinese remainder theorem.
For an upper bound use α=(T/n+ε_n)/((1−θ)L) in this pattern, with ε_n≥0 tending to zero dominating Step 2's errors. Even survivors have t≤2α, and odd survivors require 1−3α≤t≤α.

**Step 4. Joint chain count.** When α<1/4 no odd root qualifies. The even survivors through N=min(n/2,2αn) number at most wN/3+O_P(log n). Indeed the chain 2m,4m,… through N of length l has at most ⌈l/2⌉ members selected, the number of indices 1,3,5,…≤l. Count m≤N/2^{2j+1} and sum the geometric series.
When α≥1/4 the even-only bound is wn/6+O_P(log n). Allowing the root m can increase the chain maximum by one only if the number of even descendants through n/2 is even, zero included. The normalized root m/n then belongs to

    ⋃_{j≥0}(1/(4·4^j),1/(2·4^j)].

The first interval has eligible length at most min(α,1/2)−1/4. The others have total length 1/12 and lie below 1/8, so at most min(1/12,(3α−7/8)₊) is eligible. Truncating at m≥1 leaves O(log n) intervals.
Thus the pattern contributes at most wn μ(α)+O_P(log n), where

    μ(α)=2α/3                                          for 0≤α<1/4,
    μ(α)=1/6+[min(α,1/2)−1/4+min(1/12,(3α−7/8)₊)]/2    otherwise.

Checking the linear pieces at 0,1/4,7/24,23/72,1/2 gives μ(α)≤(35/46)α, with equality at 23/72. This is a bound on the relaxed chain count.

**Step 5. Return to the total.** The sum Σw/L is ∏_{3≤p≤P}(1+1/(p(p−1))) over primes. This is less than 13/10. Multiply the exact product through 401 by 401/400 to bound the full product, since the omitted increments sum to at most Σ_{k>401}1/(k(k−1))=1/401 and ∏(1+a_i)≤1/(1−Σa_i) for nonnegative increments of sum <1. Hence

    |A|/n ≤ D/n + 1/(2Pθ) + (91/92)(T/n+ε_n)/(1−θ) + o_P(1).

Take the upper limit first in n, then P→∞, then θ↓0 using T/n≤2. This proves Step 1 by |V|=n−|A|−|B|+T.

**Step 6. Applications at H=⌊9n/4⌋.** If the third shifts (a+1/(3n))/q, q≤n, fail to have a strict blocker at only o(n²) reduced indices, then D=o(n). For q≤n/4 the condition |v/3−in|<q, av≡−i mod q forces i=0 and v=q or 2q. Thus Σ_{defects}φ(q)=o(n²). This implies the assertion by discarding q≤εn and Cauchy–Schwarz on the rest, since Σ_{q≤n} q/φ(q)=O(n) by the squarefree expansion of Step 5's product including 2.
For exact covers of all ordinary rows through 2n with |V|≤n−1, T cannot be o(n). If x∈[1,n]∖V exceeds 3n/4 its ordinary multiple row requires 2x. For the next step use Σ_{x≤n}(x/φ(x))²=O(n), proved by the same squarefree expansion with convergent increments O(1/p²), and φ(x)/x≥1/(1+log₂ n) by ordering the prime divisors.

**Step 7. Reservation.** Reserve the speed 2y for each missing y>15n/16 through n. Let M be all remaining gaps in [1,n], m=|M|. Write u for the number of unreserved exterior speeds. We have u≤m−1, so m≥1. For x∈M use odd q∈(n+x,2n). A reserved speed can only appear as q±x. Indeed q is odd and 2q−x>2n. Remove the two intervals where q±x∈(15n/8,2n]. For x≥n/2 neither can occur since q+x>2n and q−x<3n/2. For smaller x this removes length at most n/4. In either case at least n/16 of length remains. The first multiplicity bound of Step 2 works also for x>n/2 since q>n+x, 3q−x>3n, and the two triples still have disjoint ranges. Counting coprime odd q in at most three intervals gives nφ(x)/(32x)−O(√n) trials, so φ(x)/x≤96u/n+O(n^{-1/2}). The pointwise bound forces u≫n/(1+log₂ n), absorbing the square-root error. Then m(n/u)²=O(n) by the second moment. Thus T≥u≫n since m>u. With D=o(n), Step 1 and |A|+|B|≥T imply |B|≫n, for if |B|=o(n) then T=o(n) and |A|=o(n). This includes the proposed test even without its first shifts. Under complete doubling it forces linearly many selected 2y corresponding to absent upper-half y. No all-n threshold or exclusion of mixed covers follows.

**Step 8. Replay.** Run `python3 -OB native/replays/sprint2_high/verify.py` from the project root. It checks the row and multiplicity rules, finite chains and rational constants. The analytic estimates are in the proof.
