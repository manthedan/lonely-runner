<!-- Sprint 9 (27 December 2026) source file round11/chain/REPORT.md, copied on import. Links to files outside this package were reduced to their text. Where it disagrees with blueprint.md, the blueprint wins. -->

# One existing closed point and the two-deletion laws

**Note added on import.** This file records the route of the sprint, which took the majority from its own structural argument with an unspecified constant σ. The packaged proof ([blueprint.md](blueprint.md), Steps 1–10) takes it from the audited repository theorem THM_POLYNOMIAL_HEIGHT_MAJORITY, which supplies both the constant 51/100 and a polynomial height. Remarks below that these two do not follow, or are not used, describe the sprint's route only.

27 December 2026, phase 11 of 14. Independent review of chair ledger §§3–6 on the frozen evidence. **Keep the equivalence as a paper result with the corrected constants.** I found no broken implication in the joined argument, including the passage from arbitrary heights to the structural input. The sole specialist theorem I take as given is classical prime distribution in reduced residue classes, specified in [Inputs §3](inputs.md). No conjectural success at another runner count is assumed. This is a mathematical review, without a formal certificate.

## 1. What passed

For all sufficiently large n, uniformly over n−1 distinct positive integers V of unrestricted height, use B_u={t mod 1 with ‖ut‖<1/n}, K_I the complement of the hits by V∖I and S=K_∅. The following are equivalent.

1. S contains at least one point.
2. At least c n² unordered pairs I, c>0 absolute, each have a single probability μ_I supported on K_I with sup over **all positive integer** u of μ_I(B_u)≤2/5.
3. Some pair passes the finite question at every H≥n² with one law per H paying strictly below 1/2 through H.
4. Some pair has one law on K_I paying strictly below 1/2 on both erased labels.

Only 1→2 is substantive. The proof gives no initial safe point in a general race. A sequence of strict covers at every point would have vanishing safe length. The converse fails even for the consecutive ladder, where equality times survive. The majority argument uses the length statement and cannot supply the anchor.

| Step | Status | Check or qualification |
|---|---|---|
| Majority §§5–6 | Verified | Audit §§1–4. Individual denominator bounds suffice, with dimension ≤log n and no lcm budget. Activation compares probabilities only. |
| Majority §7, line extraction | Verified | Audit §§5–9. Packing, balance, loss of scales, compact angular estimates, positive support probability and the wall contradiction work at the unchanged horizon. |
| Majority §§7–9, pullback and cap | Verified | Audit §10. Exact scalar pullback, subpolynomial log height, margin re-established after trimming. [Inputs §2](inputs.md) gives a second margin test. |
| [One Hit](one_hit.md) | Verified | [Inputs §§1–2](inputs.md). Small-ratio sparsity holds only in the near-constant multiplicity contradiction. |
| [K](kernel.md) | Verified with classical theorem | [Inputs §§3–4](inputs.md). Use the corrected large-denominator convolution. The quoted small-modulus theorem makes the threshold ineffective. |
| [Direct §§1–7](direct.md) | Verified with substitution | Use any fixed σ as below. Neither the literal .51 nor a polynomial bound on height follows from the audited majority proof. |
| Direct §§8–15 | Verified with [corrected costs](ledger.md) | Replace the fixed rejection multiplier by 1/σ. Condition the lifts at each displacement first and reject residual hits inside each position. Distinguish zero from singleton positions. |
| Direct §§16–18 | Verified | Grid selection has fixed positive probability for each chosen pair. The exceptional grids in the estimate can depend on u. The law cannot. |
| Direct §19 and chair ledger §3 | Verified unconditionally for reversal | Test the two erasures together, even on one horizon that includes both. No compactness passage or uniform bound on max V. |
| Higher claims | Outside verdict | Neither a limiting price of 1/3, a rate, a prescribed pair nor an ordinary existence assertion is needed. |

## 2. From a near cover to the exact structural hypothesis

The complete structural audit follows the three-level witness argument from Rational and the original Euler ending of Walls. In particular the rational and planar reconstructions agree at their interface. I rechecked the proof steps across that boundary.

The torus input consists of at most n integral forms evaluated on the same independent Haar coordinates, with all starts zero. The forms themselves need not be independent. Their rows u_v=(D/q_v)a_v satisfy u_v·b=Dv>0. This excludes zeros and duplication up to sign and gives the right common orientation on any selected line. Comparison on the **full** represented sublist suffices. On the line write u_v=k_v z with z primitive integral. The primitive phase is Haar, and k_v and v are proportional positive integer lists. Integer dilation thus gives exact equality of the line and original scalar avoidances. A nonzero column supplies small individual fractions. Recompute their reduced denominators before imposing the cap. The prime-product example at the end of Audit §10 shows why one cannot skip near coverage of that line or infer a small common denominator from the number of rows.

After trimming, log(max U/gcd U)≤4(2+log(nS₁))⁹ with log S₁≤n^o(1) for the individual height parameter S₁. The strict count margin can be recovered by packing, or by forming two disjoint integer dilates of U and applying One Hit after trimming or padding. Thus there is one fixed 0<σ≤1/8. On every sequence with |S|→0 eventually a U⊆V has

    |U|>(1/2+σ)n,       log(max U/gcd U)≤n^(1/3).

The threshold is uniform on |S|<5/n, since a sequence violating that assertion contradicts the preceding implication. Strict and closed avoidance have equal measures for every finite list here. The occasional loss of every actual point under a measure comparison is irrelevant because the anchor taken below is always the original one. Neither the polylogarithmic strengthening at fixed tolerance nor the pinned polynomial-height theorem is used.

## 3. Private labels or many small multiples

Take any t₀∈S, possibly isolated. If |S|≥5/n use normalized length there, charging at most (2/n)/(5/n)=2/5 on every output, for every pair. Otherwise let γ≤1 be from One Hit, α=β=γ/16, M=⌈200/β⌉ and η=α/8. The private sets E_i=K_{ {i} }∩B_i have total length ≥γ−|S| and each has length ≤2/n. Hence at least γn/4 have length ≥β/n eventually. Call these rich. Mark a label w if ‖lwt₀‖≤M/n for some integer 1≤l≤M.

Put H(i,u)=max(i,u)/gcd(i,u). Intersecting the two center grids gives at most gcd(i,u)+2(i+u)/n candidate pairs of intervals, each contributing at most 2/(n max(i,u)). Thus normalized private length on a rich label costs ≤(2/H(i,u)+8/n)/β. Cost >1/20 forces H(i,u)≤M eventually. A test heavy on two private laws implies H(i,j)≤M² by multiplying reduced ratios. At an unmarked i it cannot also hit t₀ since u/i=a/d in lowest terms would give ‖ait₀‖<d/n.

If ≥αn rich labels are unmarked, exclude H(i,j)≤M², at most M⁴ partners per i. The equal mixture of the two private laws and t₀ pays ≤(1+2/20)/3<2/5 for each of the remaining Ω(n²) pairs. Otherwise at least αn original labels are marked. No assumption that they all survive normalization is made. Apply §2 to the full original list and write G=gcd U, H₀=max U.

## 4. A common divisor and scale before either prime

With L=log n choose among integer n^(2/3)≤R≤n/L¹⁰ and put

    B=H₀·2^R,    T=nL⁶/R,    F=R log T.

For primes q≤T reduce the exponent of G by ⌊R/q⌋ down to zero to form the small part of g. This costs O(F) in log by the sum of log q/q over dyadic bands, bounded per band by the central binomial coefficient. For each label w let d_w and e_w be the parts of g/gcd(g,w) at q≤T and q>T respectively. On the large side start from G anew for each R. Divide once by q>T whenever at least T/L³ labels have 1<e_w≤n⁴ divisible by q. Each charged label loses log q from its order and can lose at most 4L in total after first being charged. Thus the log cost is ≤4nL⁴/T. At termination each q>T divides fewer than T/L³ of the orders in (1,n⁴]. Consequently A=B/g has log A=O(F), since log(H₀/G)≤n^(1/3) and R log 2 is absorbed too. Uniformly F=o(n/L). No bound on log g enters.

The values d_w decrease by divisibility. A constant nonunit run has length ≤q for each prime q dividing its value, because within q increments its exponent drops or q leaves the cutoff. At a transition d→d' a lost q≤d/d' therefore gives a contribution ≤1/d' to the sum of run reciprocals. The last run contributes ≤1. Geometric decrease gives Σ_{R with d_w>1} 1/d_w≤2. There are O(L) runs at 1<d_w≤n⁴, each at most n^(1/3)L⁶ long. No cross-scale monotonicity of e_w is required.

Weight the scales by 1/F. Total weight diverges by integrating 1/(R log(nL⁶/R)), the log of the ratio of endpoint logarithms of orders L and log L. With c₀=η/2 choose a single R for which

    #{w with 1<d_w≤n⁴ or B<w≤Bn⁴}=o(n),
    (F/n)(Σ_{d_w>1} 1/d_w + Σ_{w>c₀nB} min(1,4nB/w))=o(1).               (A)

Indeed normalize the first count by n. Its unnormalized weighted sum is o(1) since 1/F≤n^(−2/3) and the real band lasts O(L) steps per w. In the second expression F cancels. The reciprocal estimate and geometric increase of B up to w/(c₀n) cost O_η(1) per label before division by n. Minimize the sum after dividing by the divergent weight.

Fix g,B henceforth and let X={w/g with g|w and w≤B}. All of U after division belongs to X. There are m<(1/2−σ)n outsiders. At s=g t₀ using a fixed real representative, ‖vs‖≥1/n for v∈X. At most (1−α)n of X lack the mark at s, because every unmarked core label was unmarked originally.

## 5. Moving and stationary costs

Use the [ledger §4 correction](ledger.md) with

    D₁=⌈1000/σ⌉,    E₁=⌈1000D₁/σ⌉,    0<b<min(1/(8M),1/(10E₁)).

Choose the K law once at b,η, including a>0 before n. Draw k from that law, p uniformly prime in [(1−η)k,(1−η/2)k], J uniform modulo p. Each prime is comparable to n, with k and conditional p atoms O(L/n), hence marginal p atoms O(L/n) and joint atoms O(L²/n²). At a shifted position use

    Y=(ks+J)/p,    h=1/(4n²A),    t=(Y+δ+K₀)/g,

with δ initially uniform on [−h,h] and K₀ initially independent uniform modulo g. Count core contacts at ‖vY‖≤(1+1/n)/n. Misses remain strict since Ah=1/(4n²). A contact gives a unique integer z with

    |kvs−z|≤p(1+1/n)/n<k/n,    vJ≡−z mod p,    k∤z.

The last fact uses original closed safety, including equality. At a mark |lz−k round(lvs)|≤2bM<1 forces k|z since k>M. Each moving contact p∤v fixes J. By K and p≥(1−η)k their expected count is ≤(1−α)(2+η)/(1−η)<2−α. Thus probability ≥α/2 has at most one moving contact.

On any multiple w=gv≤Bn⁴ with p|v, a stationary contact at radius (1+η/4)/n entails |k(v/p)s−z'|≤(1+η/4)/n. Now k∤z' by (p/k)(1+η/4)<1 and original safety on w. For fixed v,p two k would give distinct reduced fractions closer than 1/(kk') since (k+k')(1+η/4)<n. There are O(F/L) eligible p per v≤An⁴ by divisor counting. Discard all such grids at cost O(n(F/L)(L/n)²)=O(FL/n)=o(1). This covers stationary core contacts and protects w≤c₀nB after shifting, since |vδ|≤c₀/(4n). The proof uses no small bound on the reverse conditional k given p, and applies here only when g|w.

## 6. Two different conditionings

First sample δ and all lift coordinates at primes ≤T. **Given these and the position**, condition the remaining independent uniform prime-power coordinates on avoiding labels with 1<e_w≤n⁴. Each such event sees a translated uniform grid of order e_w, initial cost ≤2/n+1/e_w≤2/T. It uses O(L) coordinates and hence O(T/L²) neighbors by §4. Given avoidance of any subset of other events, omit the neighbors for independence and restore them in succession by shorter induction. The factor is at most (1−4/T)^(−O(T/L²))=1+o(1), so the conditional cost is ≤4/T and all finite avoidance conditions have positive probability. This same factor applies if an extra test has a uniform upper bound after all but O(L) specified large coordinates are fixed. Drop the avoidances meeting those coordinates, average over the rest using the uniform bound, then restore. No lower bound on the full first acceptance probability is needed.

For e_w>n⁴ use full prime-power components until the product of the corresponding order factors exceeds n⁴, taking O(L) coordinates even at unbounded height. This costs ≤(1+o(1))(2/n+n^−4). For e_w=1, d_w>n⁴ use the untouched small-coordinate marginal. At e_w=1, w>Bn⁴ the δ-sweep has length w/(2n²B), giving ≤2/n+4nB/w by complete periods and one remainder. These estimates hold at every position.

Remaining outsiders have e_w=1, d=d_w≤n⁴, w≤Bn⁴ and either d>1 or w>B. Their count is o(n) by (A). Put U'=d w/g≤n⁸A, coprime to d. For p∤U', J+pK₀ is uniform modulo pd **before** position selection, because the unchanged lift mod d is uniform for each J and δ. Multiplication by U' permutes these residues. The cost ≤2/n+1/(pd) sums to o(1). At p|U' pay O(F/n) for that exception by the marginal p bound. For d>1 the conditional hit bound is ≤2/n+1/d. For d=1 after §5 only w>c₀nB need be counted and the bound is ≤2/n+min(1,4nB/w). Their total averaged cost is o(1) by (A), counting discarded grids as zero. Markov discards o(1) further position mass to make this sum uniformly o(1).

Finally **at each retained position** reject all remaining outsider hits. Their union costs at most (2+o(1))m/n+o(1)≤1−2σ+o(1), hence the price factor ≤1/σ. This second restriction may change δ and small coordinates. Neither restriction changes the chosen grid and position weights. Jointly rejecting from the original product at the first stage would require an additional argument and really changes the law in [the finite test §1](test211.md).

## 7. Actual erasures and grid conditioning

At least α/2−o(1) original probability remains with at most one enlarged core contact. If mass ≥α/8 has zero, condition on those positions, use §6 within them and obtain a common law on S for all pairs. Otherwise mass ≥α/4 has exactly one. On a fixed grid (k,p) their J have distinct owners since all contacts are moving. If Z is their number then E(Z/p)≥α/4 and p≥(1−η)an. Hence E Z≥d n with d=(1−η)aα/4, and E binom(Z,2)≥d²n²/4 eventually. Summing over at most n²/2 pairs, each incidence probability ≤1, gives at least d²n²/8 pairs with grid occurrence probability ≥d²/4.

For such divided labels i,j condition the original grid on **joint** occurrence. Mix t₀ and the two conditional position laws in equal thirds. Each nonowner core label is strictly clear at the corresponding position and §6 clears the outsiders. The anchor is unchanged. The owner may itself have become safe. This defines a Borel law on K_{ {gi,gj} } since all tests are measurable, lift choices finite, and the conditioning probabilities positive. No role has been assigned to a zero position in this construction. Costs below are uniform after the grid selection factor ≤4/d² or the zero-position factor ≤8/α.

## 8. All outputs after fixing the laws

Fix u≥1 arbitrary and write f=g/gcd(g,u), U'=u/gcd(g,u). If f≥D₁ the shifted price before the final rejection is ≤(1+o(1))(2/n+1/D₁). For a large-prime part above n⁴ use the crossing product of §6. Otherwise restore on its O(L) large coordinates at fixed δ and small coordinates, then average over the preserved small coordinates for the full f-grid. When f<D₁ a hit forces ‖U'(Y+δ)‖<D₁/n. If U'h>E₁/n the interval bound is ≤2D₁/n+D₁/(nU'h)≤2D₁/n+D₁/E₁. After multiplying by 1/σ both cases cost <1/20 eventually. Even charging the anchor in full gives ≤(1+2/20)/3.

It remains that f<D₁ and U'≤4E₁nA, so log U'=O(F). The probability p|U' is O(F/n)=o(1), including after bounded selection. Otherwise a hit forces ‖U'Y‖<(D₁+E₁)/n, selecting at most one J because 2b(D₁+E₁)<1. For zero positions this costs O(1/n) before bounded selection. In the pair case at most one shifted position can hit. If the anchor also hits, r=round(U's) satisfies |U's−r|<D₁/n because U's=fut₀. The shifted condition forces kr+U'J≡0 mod p by b(2D₁+E₁)<1. Combine with §5 at owner i to get U'z≡ikr mod p.

For fixed i,u,p, two such k,k' would give p|k'z−kz' and

    |k'z−kz'| ≤ (k+k')p(1+1/n)/n < p.

Zero contradicts k∤z and distinct prime denominators. Thus even allowing n choices of p, joint atoms give O(L²/n) per owner, still negligible after selection. Outside these two exceptional sets and p|U', at most one of the three positions can hit for any final lifts and displacements. The remaining price is ≤1/3+o(1) uniformly in u. This proves §1 item 2. Uniformity comes from bounds independent of each fixed u over its indicated range. No single favorable event valid for every u, or union bound over outputs, is asserted.

## 9. Reversal and strongest objections

Items 2→3→4 in §1 follow by restriction and choosing H≥max(n²,i,j) in original speed units. For I={i,j} the same law on K_I gives μ(S)≥1−μ(B_i)−μ(B_j)>0 at every n≥3, proving 4→1. Even if the pair varies with H, take H≥max(n²,max V). If S is empty, half weight on each erased label is a dual obstruction for every pair at this horizon. A weak half, two different laws for the individual tests, or one horizon below an erased label cannot give this union-bound argument. No inference to an all-height law for that prescribed pair follows from the reversal.

The strongest dependency concern was that supports in the planar limit might vanish on rare, highly loaded disks. The positive mean alone gives no ε-uniform probability. Audit §8 checks the separate disjoint-disk estimate, including the whole-disk exceptional set and the order of limits. The other genuine hazard is reweighting the selected grids by lift acceptance and then treating J as uniform. The proof above keeps the marginal fixed and spends uniform-J bounds before selection. I found no remaining defect there. The earlier fixed factor 100 is unsupported with an unspecified σ. The explicit repair in §§5–6 suffices.

[An independent finite test](test211.md) has n=211, an isolated anchor, true erasures 1625,1651, and both conditioning steps active. A law on five grids costs ≤7/18 through n², including both erasures, but costs ≥400562197/758723295>1/2 at u=3146221. A different law on sixteen grids for the **same** pair costs ≤211/528<2/5 at every output by exact interval integration and a tail bound. This tests the distinction between one finite law and all-height success. It is no counterexample to the equivalence or evidence for existence at every race.

## 10. Record and limits

The frozen originals and mirror both passed the 840-item manifest with the specified digest. The two primary PDF editions and hypotheses checked are in [Inputs §§3,5](inputs.md). I used ordinary background analysis and arithmetic, with details for the three less elementary planar transitions in Audit §§8–9. The small-modulus statement is taken as a classical theorem. I did not certify the old polynomial-height argument, the stronger clique and rate claims, or any unrestricted ordinary existence conclusion.

The shared checkout was fetched. Its lint reported the eleven predeclared directories. The pinned export passed lint, graph query and oracle. In the first version of my diagnostic I omitted nJ in the center numerator for v=mn. I restored that term. In the second check I also moved an exact division after multiplication by the residue, since the period alone need not be divisible by g. All 336,000 position integrals then agreed with direct nearest-interval intersection. The maximizing multiplier and the two stated bounds were unchanged. The corrected integer and Fraction verifier passed the strict AST check and two runs produced byte-identical output. The CPU wrapper warned about other declared threads and both short single-thread runs completed. No job was cut off. From the pinned root use

    C=SPRINT/round11/chain
    python3 -OB native/check_verifier_ast.py --strict "$C/verify.py"
    cpu-run -p lonely-runner -t 1 -- python3 -OB "$C/verify.py" | cmp - "$C/results.txt"
    (cd "$C" && sha256sum -c --quiet manifest.sha256)

No repository changes, subdelegation or external posting.
