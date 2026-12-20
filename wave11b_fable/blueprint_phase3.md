# Wave 14C / Phase 3: the m = 3 -> 2 bridge (mean-index law, separating square, split cells, evaders)

**Verdict.** No new case of LRC is proved. Strike 1 gets an exact structural answer (Steps 1-7). Strike 2 gets a
negative answer with an explicit family for every k (Step 8). Parts of my first draft were already merged cards
(Step 0) and are cited, not re-claimed. Everything below is replayed exactly by `verify_phase3.py` (Q1-Q5).

## 0. Prior art found in the merged DAG (172 claims when read)
- "A gap jump forces full width 2/q, a jump-free labelling gives a binary witness": `BARRIER_W13A_FLIP_COMPRESSION`.
- `t = 1/p + eta` on pairwise-coprime sets: `THM_COPRIME_DIV_REDUCTION`. Its residual core (unique even A divisible
  by D_*, heavy tail): `THM_COPRIME_PRIME_POWER_TAIL`. Large n: `THM_COPRIME_SHELLS`.
- Balanced-cycle duality: `THM_W13A_BALANCED_CYCLES`. Palette: `THM_W13A_PALETTE`. I have only the card texts of
  Wave 13A (no local files), so Steps 4 and 8 use their hypotheses exactly as written on the cards.
New here: Steps 1-3 (law, corollaries), Step 5 (split cells), Step 6 for non-coprime V, Step 8 (evasion).

## Setting
V finite set of positive integers, k = |V|, integers q >= 2p >= 2, d = p/q. For e in Y_V(q,p;a,m), any m >= 1:
S_v(n) = e_n + ... + e_{n+v-1} = q j_v(n) + r_v(n), p <= r_v(n) <= q-p (j_v = gap index). For e of period P and
block sum R: rotation time t(e) = R/(qP), jbar_v = mean of j_v, rbar_v = mean of r_v/q, jump set
J(e) = {v : j_v not constant}, bad_d(t) = {v : ||vt|| < d}.

## Step 1. Theorem F (mean-index law)
For every periodic e in Y_V(q,p;a,m), every m >= 1, every v in V:  **v t(e) = jbar_v + rbar_v, rbar_v in [d, 1-d].**
Proof. Each letter of a period lies in exactly v of the P windows of length v, so sum_{n<P} S_v(n) = vR. Divide by
qP and use p <= r_v(n) <= q-p. []  The law is linear in e and blind to the alphabet width, hence to the jitter.

## Step 2. Corollaries
**F1 (jump-set principle).** dist(jbar_v, Z) >= d - ||v t(e)|| for all v. So bad_d(t(e)) is inside J(e), and e is a
linear witness min ||v t(e)|| >= d on the subset V \ J(e).
Proof. Write vt = N + s, |s| = ||vt||. For |s| >= d nothing to prove. Else Step 1 puts jbar_v in [N-1+s+d, N+s-d],
which lies in [N-1, N] with both ends at distance >= d-|s| from {N-1, N}. A constant j_v has integral mean. []
**F2 (imbalance >= excess).** If d > L(V), every periodic word of every Y_V(q,p;a,m) has a speed with
dist(jbar_v, Z) >= d - L(V). (Some v has ||v t(e)|| <= L(V). Apply F1.)
**F3 (balanced-jump compression).** If all jbar_v are integers then t(e) is d-lonely, so L(V) >= p/q and a
two-letter word exists (Theorem B). Jumps are allowed if they balance: V = {1,3,5}, (q,p,a,m) = (4,1,1,3),
e = (1,1,1,3,3,3) has j_3 = 0,1,1,2,1,1 with mean 1. Hence: L(V) >= p/q iff some periodic word, of any alphabet
width, has integral mean gap indices. Jump-free is sufficient, not necessary.
**F4 (where the flip sits).** The flip word of `THM_W13B_LADDER_2ADIC`(a) has t = 1/2, J = even speeds E and
jbar_v = v/2 - 1/2 on E: the midpoint between integers, the largest possible imbalance. Every word with integral
mean indices has |t - 1/2| >= d/min E.

## Step 3. Why a binary word can exist while the flip word cannot be compressed
In the (t, jbar_v) plane Step 1 confines every word of every alphabet to the corridor vt-1+d <= jbar_v <= vt-d of
slope v. The corridor contains an integer exactly when ||vt|| >= d. Binary words sit at corridor corners for all v
at once. The flip word sits mid-corridor for every even v. Going from one to the other moves t by at least d/min E,
through times where even speeds are still bad and so still jump (F1). LRC on the class is the lattice question
"do the k corridors contain integers at one common t". The ternary shift adds words, not corners.

## Step 4. Proposition G (the minimal separating cycle)
Cycle notation of `THM_W13A_BALANCED_CYCLES`: R speed edges, P unit pairs, integer K, inequality R d <= K + P w.
(a) A balanced cycle with P >= 1 has R >= 2. Without backtracking, (R,P) = (2,1) is the unit square
n -> n+v -> n+v+1 -> n+1 -> n with K = 1 -/+ kappa, kappa = j_v(n+1) - j_v(n). It binds iff v jumps at n: 2d <= w.
(b) For w < 2d the squares force kappa = 0. Flat systems are decided by two-speed cycles with P = 0,
R = (u+v)/g, K = (u(j_v+1) - v j_u)/g, g = gcd(u,v) (1-D Helly, Theorem A). They do not involve w.
(c) So between m = 2p (w = (2p-1)/q) and m = 2p+1 (w = 2d) exactly one cycle type changes status: the jumping
square, which becomes tight. In Y_V(q,p;a,2p+1), |kappa| <= 1, and an up-jump of v at n forces
(e_n, e_{n+v}) = (a, a+2p) and (r_v(n), r_v(n+1)) = (q-p, p). A down-jump is the mirror image.
Proof of (c). S_v(n+1) - S_v(n) = e_{n+v} - e_n lies in [-2p, 2p] and consecutive bands are 2p apart. []
On {1,3,4,7} at d = 1/4, 2/9, 3/14, 3/13 the separating squares sit on v = 3 (t = 5/8, 3/8) or v = 4 (t = 1/2), and
J(e) = bad_d(t(e)) in all five witnesses. The square does not see the arithmetic of V. For a pairwise-coprime set
the m = 2 obstruction is the family of flat two-speed cycles in (b), which is LRC itself. No shortcut appears.

## Step 5. Split cells (exact SFT data at q = k+1 = 5, flip cell with letters {1,2,3})
| V | L(V) | flip component | its rotation interval | binary words inside the cell |
|---|---|---|---|---|
| {1,3,4,7} | 1/5 | 77 of 85 states | [16/45, 23/45] | (1) at t=1/5, (2) at t=2/5: no path to or from the flip component |
| {1,3,4,5} | 2/9 | 26 of 31 | [9/25, 14/25] | (3,2,2,2,2) at t=11/25: other component, no path either way |
| {1,4,5,7} | 1/3 | 202 of 202 | [7/25, 23/45] | (1,1,2,2,1,2,2) at t=11/35: same component |
| {3,4,5,7} | 3/10 | 48 of 48 | [9/25, 23/45] | none (binary words exist only in cell a=0) |
**Barrier.** A compression scheme that stays in the irreducible component of the flip word fails on {1,3,4,7} and
{1,3,4,5}. One that stays in the flip cell fails on {3,4,5,7}. The rotation interval does not detect the split:
2/5 and 11/25 lie strictly inside the flip component's interval. The integrality of jbar_v (Step 2) does.

## Step 6. Lemma H (linear deformation of a flip) and why it adds nothing on coprime sets
Let 2 <= b <= k, B = {v in V : b | v} nonempty, d = 1/(k+1). If max B <= k min B and
b max(V \ B) <= (k+1-b) min B, then t = 1/b + 1/((k+1) min B) is d-lonely.
Proof. For v in B, vt = v/((k+1) min B) mod 1 lies in [d, 1-d]. For v notin B, ||v/b|| >= 1/b and the shift is at
most max(V \ B)/((k+1) min B) <= 1/b - d. []
With b = 2 this is the deformation t = 1/2 + eta of the flip word that removes all jumps at once. For
pairwise-coprime V (B a singleton) it is `THM_COPRIME_DIV_REDUCTION`, so the coprime sets it misses are exactly
the known core. Only |B| >= 2 is new: of 3,662 small primitive sets it is the only route for 418 (370 get none).

## Step 7. Consequence for Strike 1
On the homogeneous class LRC_3 is free and LRC_2 is LRC. The obstruction to 3 -> 2 has no local part beyond the
tight square, the flip cell need not reach a binary word, and linear deformation is the audited coprime reduction.

## Step 8. Theorem I (evasion): answer to Strike 2
Tools at q = k+1: (G) 1 in V, so every proper colouring avoids increment 0 and m <= k; (P_b) `THM_W13A_PALETTE`:
2 <= b <= q and b(1+N_b) <= q, N_b = #{v in V : b | v}; (F1) `THM_W13B_FLIP_RAMP` at clearance 1/q: a time t0
with B(t0) = {v : v t0 in Z} nonempty, of one 2-adic valuation, and ||v t0|| >= 2/q off B (m <= 4);
(F2) `THM_W13B_LADDER_2ADIC`(b): 2^(r+1) <= q for r distinct valuations of even speeds.
(a) P_b applies iff N_b <= floor(q/b) - 1. So V evades every palette iff N_b(V) >= N_b([k+1]) for 2 <= b <= k+1.
(b) If V evades all four tools then: 1 is not in V; V dominates the divisor profile of [k+1] as in (a); for every
2 <= b <= q/2 the multiples of b in V carry at least two 2-adic valuations; V has at least floor(q/2) even speeds.
So no pairwise-coprime set (k >= 3), and no set with fewer than floor(q/2) even speeds, is an evader.
(c) **U_k = {2,...,k+1} evades all four tools for every k >= 3.** It is the only palette-evading k-subset of [k+1].
Hence Flip + palette cannot break greedy (m <= k) for all k-sets.
(d) Evasion is not hardness: L(U_k) >= 2/(k+3) > 1/(k+1) at t = 1/(k+3), so U_k has m = 2 by a linear witness.
Proof. (a) is arithmetic. (b) At t0 = 1/b with b <= q/2, non-multiples are at distance >= 1/b >= 2/q and B is
nonempty by (a), so F1 fails only if B has two valuations. Base 2 in (a) gives the even count.
(c) N_b(U_k) = floor(q/b). Evens of U_k carry valuations 1..floor(log2 q), so 2^(r+1) > q. Let t0 = a/b in lowest
terms. b = 1: B contains 2 and 3. 2 <= b <= q/2: b and 2b are in B. q/2 < b <= q: B = {b}, b >= 3, and the other
speeds cover every nonzero residue mod b except at most one, so some v has va = +-1 mod b and
||va/b|| = 1/b < 2/q. Otherwise B is empty. (d) v/(k+3) lies in [2/(k+3), (k+1)/(k+3)]. []

## Verification (`bash reproduce.sh`, exact int/Fraction, `python3 -O -B`, failures raise ValueError)
- Q1: Step 1 and F1-F3 on 7,355 periodic words of 1,471 subshifts (24 sets, alphabets 2, 2p, 2p+1, and 4 at p=1).
- Q2: 855,823 unit squares on 1,887 subshifts: 0 jumps at m = 2p, 21,320 at m = 2p+1, each tight as in G(c); J = bad on the five {1,3,4,7} witnesses.
- Q3: Step 5 table asserted entry by entry (SCCs, exact Karp intervals, reachability); F4 on 216 homogeneous sets.
- Q4: Lemma H, 1,856 deformation times on 3,662 primitive sets (k = 3..6), all exactly lonely. 2,674 sets have a
  base with no multiples (t = 1/b), 200 more need a singleton B, 418 more need |B| >= 2, 370 are not reached.
- Q5: U_k and the second family {2..k} u {2k+2} for 3 <= k <= 40 (no palette base, no flip time a/b, also not for
  the layered analogue of F1), uniqueness in [k+1] for k <= 9, L(U_k) = 2/(k+3) for k <= 12. Census: 468 of 5,735
  small primitive k-sets (k = 3..6) evade all four tools, and every one of them satisfies LRC.

## Not claimed
- No new set or family for which LRC was unknown. Lemma H and U_k give only elementary linear witnesses.
- No reduction of general LRC to the homogeneous class: m = 3 -> 2 equals LRC on that class, nothing more.
- Step 5 is data on four sets at q = 5. I do not have a criterion for when the flip cell splits.
- F3 is an implication only. Balanced jumping words were found for {3}, {1,3}, {1,3,5}; F2 forbids them when L < d.
- A universal rung m <= k for all k-sets without 1 stays open. The "layered analogue" in Q5 is a test, not a theorem.
