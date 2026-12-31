# Rare double hits transfer between the circle and the survivors of a grid (Sprint 10, 29 December 2026)

Proof file in this folder: `transfer.md` (§ numbers below refer to it). Where it and this blueprint disagree, the blueprint wins.

**Notation.** N≥2 is the scale (runners counting the stationary one). R=R_N is a set of at most N distinct positive integers of any height, t uniform on ℝ/ℤ. X=X_1(R), M=E X, B={X>0} are as in OBJ_S10_DOUBLES at radius 1/N with the least speed of R owning each centre (internal election: the grid below takes no part). g=g_N≥1 are integers, m=m_N integers with m/N→θ, 0<θ<1 fixed, and

    U = {t: ‖jgt‖>1/N for 1≤j≤m}

is the set of times strictly clear of the grid g{1,…,m}. Separation hypothesis, for every fixed C>0:

    #{v∈R: v/g=a/b in lowest terms, a≤CN, b≤C} = o(N).                               (S)

**Step 1 [statement: THM_S10_TRANSFER].** Under (S): Pr(U and X≥2)→0 ⇔ Pr(X≥2)→0. In that case both E[X(X−1)] and E[X(X−1)|U] tend to 0, E[X|U]=M+o(1), and limsup E[X|U]≤6/π² (uses THM_S10_PACKING). The implication ⇐ is inclusion. Only the vanishing transfers: no comparison of the two factorial moments relative to M² is claimed, and the sprint has examples where it fails. Without (S) the implication ⇒ is false (Step 9). Also liminf|U|>0: for θ/2<a_0<b_0<min(θ,1/2), coprime q,r in [a_0N,b_0N] give ≫N² Farey gaps of order m, each containing a piece of U of length (N−q−r)/(Nqr)≫N⁻² (in time gt).

**Step 2 [uses THM_RETAINED_GRIDS; §2].** The winning masks of R are Boolean, decreasing under divisibility of the numerator gcd, unique per centre, of total fraction ≤N, and (S) bounds the retained fraction in every fixed rational window at g. With intervals (−1,1), no phases and the single step g, THM_RETAINED_GRIDS gives

    E[1_U X] = |U|·M + o(1).                                                          (1)

Assume from now on Pr(U,X≥2)→0, pass to a subsequence on which M converges; if M→0 then Pr(X≥2)≤M→0. So let lim M>0. E X²≤6 as in sprint10_packing Step 2.

**Step 3 [uses INPUT_AFFINE_COLORS; §3: a centred piece].** Suppose that on a further subsequence some A⊂R∩d{1,…,⌊CN⌋} has |A|≥εN (d=d_N integers, C,ε fixed). By (S) the reduced height of d/g tends to infinity. |B(A)|≫1: M(A)≥(2/N)Σ_{dq∈A}φ(q)/q≫1 and E X(A)²≤6. The two centred grids at steps g and d are separated, with arbitrary marks on the indices and no offsets, so Pr(U∩B(A))=|U||B(A)|+o(1)≫1.

**Step 4 [2,3; uses THM_RETAINED_GRIDS, THM_RETAINED_PAIRS; §4: the rest has negligible mean].** Let R_j={v∈R: j!v/d∈ℤ, v/d≤jN}, take limits of |R_j|/N and j_N→∞ slowly attaining their supremum, W=R∖R_{j_N}. W satisfies (S) at g and at d. THM_RETAINED_GRIDS for W against the event U∩B(A) (two separated steps) gives E[X(W)1_{U∩B(A)}]=M(W)Pr(U∩B(A))+o(1). At a simultaneous hit of W and A either two centres of R are active, or the two hits share a centre; the latter has probability o(1) by the coincidence estimate of THM_RETAINED_GRIDS Step 3 against the full grid d{1,…,⌊CN⌋} (a shared active centre stays active there). With Cauchy–Schwarz and E X²≤6 the left side is o(1). So M(W)→0, and since |R_{j_N}∖R_j|/N→0 as j→∞ after N,

    lim_{j→∞} limsup_N |B(R)∖B(R_j)| = 0.                                              (2)

**Step 5 [2,3,4; §5: conclusion with a centred piece].** For fixed j, R_j is a marked selection on the grid of step d/gcd(d,j!) and length ≤j!·jN, still separated from g, so Pr(U∩B(R_j))=|U||B(R_j)|+o(1); with (2), Pr(U∩B(R))=|U||B(R)|+o(1). Subtract from (1): |U|(M−|B(R)|)=E[1_U(X−1)_+]+o(1)≤√(6Pr(U,X≥2))+o(1)→0. As |U| is bounded below, M−|B|→0 and Pr(X≥2)≤E(X−1)_+=M−|B|→0.

**Step 6 [§§8–11: lemma on a short translated interval].** Fix 1<z_0<z_1<min(2,1/θ) and 0<δ<min(θ,1−θz_1). Let A,B be coprime positive integers with B|g and A/N+B→∞, I⊂[0,δN]∩ℤ with |I|≥ηN, and v_i=(g/B)(A+iB) for i∈I. Then liminf Pr(U and two of the v_i hit with errors of opposite signs, both of absolute value <1/N)>0; opposite signs mean distinct centres. Proof: for ≫N² pairs i,i+l (l≥ρN) put T=A+iB, u=(g/B)t and test lBu=a+z/N with z_0<z<z_1, gcd(a,l)=1, which forces U. Both speeds hit with opposite signs when an integer b≡−Ta mod lB lies in ((T+lB)z/N−lB/N, Tz/N+lB/N); such a exists when gcd(b,l)=gcd(T,l)=:f. Pairs with f>H number O(N²/H). For the others there are ≫A/N+B admissible b for most pairs (sieve the primes ≤P of l/f, proportion ≥c/√P; larger primes cost ≪Σ_{p>P,p|l}1/p, of average O(1/P)), each of z-measure ≫B/(A/N+B). Each good pair contributes ≫N⁻², and on U three selected phases cannot lie in an arc of length 2/N, so pairs are not overcounted.

**Step 7 [6; uses INPUT_AFFINE_COLORS; §6: a translated piece only].** Suppose every centred grid d{1,…,⌊CN⌋} meets R in o(N) labels uniformly in d, but some translated progression of O(N) terms contains ≫N labels. Restrict to a subinterval of length δN starting at a selected speed v_0, step d, v_0/d=A/B reduced; A/N+B→∞ (otherwise d/B is a centred grid with ≫N labels). If the reduced height of d/g tends to infinity, apply Step 6 with the auxiliary grid at step d; its event depends on the translated factor only and is asymptotically independent of U (one offset, with A/N+B→∞; the other factor has none), so Pr(U,X≥2) is bounded below: contradiction. If d/g=a/b stays fixed on a subsequence, a dense class of indices modulo b is a translated selection at step g; apply Step 6 with g directly.

**Step 8 [uses THM_COMPLETE_FIBERS, INPUT_DISTINCT_UI; §7: fully sparse].** Otherwise every translated progression of O(N) terms meets R in o(N) labels uniformly. THM_COMPLETE_FIBERS (constant score, internal election, the one ordinary lattice at step g, open errors in (−1,1)) gives E[X(X−1)|U]→(lim M)²>0; U is an ordinary observation of that lattice with null window boundary, and INPUT_DISTINCT_UI controls the moment on events of vanishing probability. This contradicts Pr(U,X≥2)→0. Steps 5, 7, 8 cover all subsequences, proving ⇒. Finally Pr(X≥2)→0 gives E[X(X−1)]→0 by INPUT_DISTINCT_UI, E[X(X−1)|U]≤E[X(X−1)]/|U|→0, and E[X|U]=M+o(1)=|B|+o(1) by (1), to which THM_S10_PACKING applies.

**Step 9 [§13: (S) cannot be dropped].** g=1, m=⌊N/2⌋, R the odd r with 4N/3<r<3N/2, about N/12 speeds at bounded height (EX_S10_ODD_BAND). At distinct active centres j/r, l/w the integer h=wj−rl has 0<|h|<3; q=(w−r)/h is a non-zero integer with |q|<N/6 and qj≡1 mod r, so N‖qt‖≤(N+|q|)/r<7/8 and t∉U. Hence X≤1 on U, while Pr(X≥2)≫1 (≫N² coprime pairs, each with overlap ≫N⁻²) and E[X 1_U]≫1. The list can be padded to N−1 speeds that clear strictly at 1/(N−1). The exact script confirms Pr(U,X≥2)=0 and Pr(X≥2)=1283820260014634/247222539707108875 at N=120.

**What is not proved.** No relative transfer; nothing for a shifted grid, for a grid with a positive proportion of indices deleted, or for conditioning on several grids. The sprint's sparse examples (`chair/pairs/probes.md`) and the full-race extension proposed in its review are not packaged.
