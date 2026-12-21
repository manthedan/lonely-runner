# Wave 22B Phase 2 blueprint: span integrals, R-2 gap bound, strict mean floor

Base: Phase 1 `blueprint.md` (P1). Replay: `./reproduce.sh` (exact int/Fraction, about 3 s).
Notation as in P1 N1-N5. Span_V(d) = sum over components B of {f_V<d} of span(B) (P1 Step 07).

## A. Span is a step function
- Step 01: critical levels = values of f_V at its breakpoints. Between consecutive critical
  levels no bad components merge and no boundary arc changes, so Span_V is constant there.
- Step 02: d_1(V) = first level at which two primitive arcs overlap. Span_V = 0 on (0, d_1],
  U_V(d) = 2 k_eff d there, and 0 <= Span_V <= U_V <= 1 everywhere.
- Step 03: distinct zeros a/q, a'/q' (lowest terms, q,q'<=H) are at distance >= 1/(q q') and
  have radii <= d/q, d/q'. They overlap only if d > 1/(q+q'); q=q'=H needs d > 1/2.
  Hence d_1(V) >= 1/(2H-1) for k >= 2.

## B. Exact span integrals (zero loss)
- Step 04 [uses P1 Step 07]: U_V is continuous and piecewise linear, and off critical levels
  U_V - d U_V' = Span_V, i.e. (U_V/d)' = -Span_V/d^2.
- Step 05 [uses 02, 04] I1: integrate from 0+ to L with U_V(d)/d -> 2 k_eff and U_V(L)=1:
  1/L(V) = 2 k_eff(V) - int_0^L Span_V(d)/d^2 dd.
- Step 06 [uses 04] I2: int_0^L U = [dU]_0^L - int_0^L d U' = L - int U + int Span, so
  int_0^L U = L/2 + (1/2) int Span and 2 L_bar(V) = L(V) - int_0^L Span_V(d) dd.
- Step 07 [uses 06] THM_W22B_SPAN_INTEGRALS: R(V) = 2L/(L - int_0^L Span_V) =
  2/(1 - mean of Span_V over [0,L]). R(V)-2 is exactly the mean span, renormalised.
- Step 08 [uses 05, P1 Step 14]: Span_V = 0 on (0,L) iff 2 k_eff L = 1 iff V={g} or {g,2g}.

## C. Quantitative gap (Question 2)
- Step 09 [uses 02, 05, 06]: on the support of Span_V we have d_1 <= d <= L, so
  d_1^2 (2 k_eff - 1/L) <= int_0^L Span_V <= L^2 (2 k_eff - 1/L).
- Step 10 [uses 03, 07, 09] THM_W22B_PAR_GAP_BOUND: for k >= 2,
  R(V) >= 2/(1 - (2 k_eff L - 1)/((2H-1) L)^2) >= 2 + 2(2 k_eff L - 1)/((2H-1) L)^2.
- Step 11 [uses 10]: if R(V_n) -> 2 then 2 k_eff(V_n) L(V_n) -> 1 (near tiling) or
  H(V_n) L(V_n) -> infinity. In the dense regime H L <= C a tiling defect
  2 k_eff L >= 1+delta forces R >= 2 + delta/(2 C^2).
- Step 12 [uses 10, THM_KEFF_BOUND]: on [k], 2 k_eff L -> 12/pi^2 and (2k-1)L -> 2, so the bound
  tends to 2/(1 - (12/pi^2 - 1)/4) > 2.11. True limit is pi^2/(6 ln 2) (P1 Step 21).
- Step 13 [uses 09]: the upper side gives L_bar >= L(1 - k_eff L) <= 1/(4 k_eff). It never
  beats P1 Step 10. Spans alone cannot raise the mean floor.
- Step 14 [uses 02, P1 Step 12]: d_1(V) <= min over u<v in V of gcd(u,v)/(u+v). A near
  tiling (d_1 ~ L ~ 1/(2 k_eff)) forces (u+v)/gcd(u,v) <= 2 k_eff (1+o(1)) <= 2k(1+o(1)) for
  all pairs. This is the extremal regime of Graham's gcd problem (literature, not replayed).

## D. Strict mean floor (Question 1)
- Step 15 [uses P1 Step 07]: U_V(d') <= (d'/d_0) U_V(d_0) for d' >= d_0. So F_V(d_0) >= c gives
  F_V(d') >= 1 - (d'/d_0)(1-c) on [d_0, d_0/(1-c)].
- Step 16 [uses P1 Step 03]: F_V(d) >= max(1 - 2kd, c) on [0, d_0] since F_V is nonincreasing.
- Step 17 [uses 15, 16] THM_W22B_MEAN_FROM_MEASURE: let x_0 = k d_0 >= 1/2, 0 <= c < 1 and
  F_V(d_0) >= c. Then k L_bar(V) >= 1/4 + c(x_0 - 1/2) + c^2/4 + x_0 c^2/(2(1-c)).
  Pieces: (1-c^2)/4 from [0,(1-c)/(2k)], c(x_0-(1-c)/2) up to d_0, x_0 c^2/(2(1-c)) beyond.
- Step 18 [uses 17, THM_GAIN55]: x_0 = 211/400, c = 10^-14 holds for every V with k >= 2. So
  k L_bar(V) > 1/4 + (11/400) 10^-14 for all k >= 2. k=1 gives exactly 1/4.
- Step 19 [uses 18] FALSE_W22B_MEAN_QUARTER_FAMILY: no family of k-sets, k >= 2, has
  k L_bar -> 1/4. Path B1 at the value 1/4 is closed. The certified margin is only 2.75e-16.
- Step 20 (lossy lemma): at x_0 = 3/5 the lemma reaches 0.26775 only if c >= about 11/100, but
  F_V(3/(5k)) = 73/750 on {1,3,4,5,7} and 1/10 on {1,2}. A single-level measure input at
  x_0 = 3/5 cannot certify the 0.26775 floor.

## E. Search data (not theorems)
- Step 21 (exact): k L_bar = 337642/1044225 > 32/99 on {1,5,6,7,8,11,13,19}, the best
  annealed 8-set. The record 32/99 at {1,3,4,5,7} stands.
- Step 22 (float screen, 2^14 grid, H <= 3k): annealed minima of k L_bar are about 0.327,
  0.331, 0.337 at k = 12, 16, 24. Nothing below 0.323 at any k tried.
- Step 23 (float screen, k = 20, 40, 80): [k] minus {2}, (k,2k], odds plus {4}, coprime-to-6
  plus {2,3}, squarefree, non-multiples of 3 plus {3} all have k L_bar >= 0.40. The family
  {v : v != 2 mod 4} has about 0.37 to 0.38 and beats [k] exactly at k = 8, 12, 16.
- Step 24 (float screen, H <= 2k+4): annealed minimisers of R at k = 8, 10, 12 are g[k].

## F. Barrier ledger
- B1 [uses 19]: k L_bar -> 1/4 is impossible for k >= 2. The route L >= 2 L_bar is not
  retired by a quarter family.
- B2 [uses 18, 20, 21]: inf over k >= 2 of k L_bar lies in (1/4 + 2.75e-16, 32/99]. The
  threshold 0.26775 sits inside this window. OPEN_W22B_MEAN_FLOOR is not settled.
- B3 [uses 13]: span sandwiches reproduce 1/(4 k_eff) at best. A floor above 1/4 needs
  measure input at levels d > 1/(2k), i.e. overlap control, not the union bound.
- B4 [uses 11]: R -> 2 needs a near tiling or H L -> infinity. No such family was found.

## G. Open bridges
- O1 OPEN_W22B_MEAN_WINDOW: is inf over k >= 2 of k L_bar(V) equal to 32/99? Is it above
  0.26775? Needs a lower bound on int_0^L (F_V - (1 - 2 k_eff d)_+) of size 0.018/k.
- O2 OPEN_W22B_NEAR_TILING: do sets with |V_n| -> infinity and 2 k_eff(V_n) L(V_n) -> 1 exist?
  If not, with H L bounded, Step 11 gives liminf min R > 2 there. Conjecture from Step 24:
  liminf_k min_{|V|=k} R(V) = pi^2/(6 ln 2), attained along g[k].
