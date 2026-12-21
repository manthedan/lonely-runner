# Wave 39B — how many runners must collide at the origin

AI-assisted proof for independent review. **Verdict: Path A, with a sharp Path B complement.** One displaced runner can never beat the
2-torsion points (Steps 2–5, unconditional). The same statement is false for two displaced runners, and the zero-scale collision count,
although smallest at the origin, does not separate $`L(V)`$ from $`L_{\mathrm{half}}(V)`$ (Steps 6–11).

**Brief check.** Four ids in the brief are not in `native/claims.jsonl`. The cards read verbatim were `BARRIER_W31A_REFLECTION_SYMMETRY`,
`THM_W31A_HALF_COSET_DICTIONARY`, `BARRIER_W29B_RADIAL_ELLIPSOID`, `THM_W22B_SPAN_INTEGRALS`, and `BARRIER_W31A_SHIFT_INVARIANCE`,
`OPEN_W31A_HALF_RANGE`, `THM_W29B_ORDER_HIERARCHY`, `THM_W20B_POISSON_IFF_LOWER`, `THM_W15C_INDEX2_COSET_PACKING`, `THM_W16C_MOD_FLOW_DICT`,
`THM_W22B_PAR_GE_2`, `THM_W31A_ORIGIN_PEAK_CONE`, `THM_W31A_HALF_SURVIVAL`. `EX_F_KILL` is a profinite function, not a speed set, so the
objects below do not apply to it.

Step 1 [setting, `OBJ_W31A_LHALF`]. $`V=\{v_1<\dots<v_k\}`$ distinct positive integers, $`\alpha\in\mathbb T^k`$, $`\|x\|`$ the distance to
$`\mathbb Z`$, and

```math
f_\alpha(t)=\min_i\|v_it+\alpha_i\|,\qquad L(V;\alpha)=\max_t f_\alpha(t),\qquad
C_i(\alpha)=\{p\in\mathbb R/\mathbb Z:\ v_ip+\alpha_i\in\mathbb Z\}.
```

The gauge $`\alpha\mapsto\alpha+t_0v`$ shifts time and fixes $`L`$. The *collision number* $`c(V;\alpha)=\max_p\#\{i:p\in C_i(\alpha)\}`$
and the *defect* $`k-c`$ are gauge invariant; defect $`0`$ is exactly the class of $`\alpha=0`$, the $`k`$-way origin collision.

Step 2 [pointwise fold lemma]. For all $`x,a\in\mathbb R/\mathbb Z`$,

```math
\max(\|x+a\|,\|x-a\|)\ \ge\ \min\bigl(\|x\|,\ \tfrac12-\|a\|\bigr). \tag{1}
```

Proof. Both sides are even in $`x`$ and in $`a`$, so take $`x,a\in[0,\tfrac12]`$. If $`x+a\le\tfrac12`$ then $`\|x+a\|=x+a\ge x`$. Otherwise
$`\|x+a\|=1-x-a\ge\tfrac12-a`$. ∎

Step 3 [fold identity, `OBJ_W39B_FOLDED_RUNNER`]. Let $`\beta\in\{0,\tfrac12\}^k`$, fix a runner $`j`$ and put
$`g(t)=\min_{i\ne j}\|v_it+\beta_i\|`$. Since $`2\beta\in\mathbb Z^k`$, $`g(-t)=g(t)`$ and $`\|-v_jt+\beta_j+a\|=\|v_jt+\beta_j-a\|`$. Hence
$`f_{\beta+ae_j}(-t)=f_{\beta-ae_j}(t)`$ and

```math
L(V;\beta+ae_j)=\max_t\max\bigl(f_{\beta+ae_j}(t),f_{\beta+ae_j}(-t)\bigr)
  =\max_t\min\Bigl(g(t),\ \max\bigl(\|v_jt+\beta_j+a\|,\|v_jt+\beta_j-a\|\bigr)\Bigr). \tag{2}
```

The displaced runner acts as the larger of its two mirror images. This uses that all others sit on 2-torsion points.

Step 4 [`THM_W39B_ONE_DEFECT_FOLD`]. Insert (1) with $`x=v_jt+\beta_j`$ into (2), then repeat at $`\beta'=\beta+\tfrac12e_j`$ with
$`a-\tfrac12`$, using $`\tfrac12-\|a-\tfrac12\|=\|a\|`$:

```math
L(V;\beta+ae_j)\ \ge\ \max\Bigl(\min\bigl(L(V;\beta),\tfrac12-\|a\|\bigr),\
\min\bigl(L(V;\beta'),\|a\|\bigr)\Bigr)\ \ge\ \min\bigl(\tfrac14,\,L(V;\beta),\,L(V;\beta')\bigr). \tag{3}
```

So every half-integer point is the exact minimum of $`L`$ on each coordinate arc $`\|a\|\le\tfrac12-L(V;\beta)`$ through it. This is global
on the arc and needs no simple-peak hypothesis, unlike the local statement of `THM_W31A_ORIGIN_PEAK_CONE`. The cap is needed
(`EX_W39B_QUARTER_CAP`): on $`\{2,3,4\}`$ with runner 3 at $`\tfrac14`$, $`L=\tfrac3{10}<\tfrac13=\min(L(V),L(V;\tfrac12e_3))`$.

Step 5 [one-defect corollaries]. (a) With $`k-1`$ runners at the origin and one runner anywhere,
$`L(V;ae_j)\ge\min(\tfrac14,L(V),L(V;\tfrac12e_j))`$. (b) If $`\alpha`$ differs from a point of $`\{0,\tfrac12\}^k`$ in at most one
coordinate in some gauge, then $`L(V;\alpha)\ge\min(\tfrac14,L_{\mathrm{half}}(V))`$. With `THM_W31A_HALF_SURVIVAL` (c),(d) this gives
$`L(V;\alpha)\ge 1/(k+1)`$ for all such $`\alpha`$ on $`[k]`$ for $`3\le k\le16`$ and $`k\equiv1\bmod4`$, and on the gcd-1 3-subsets of
$`[1,20]`$, 4-subsets of $`[1,16]`$, 5-subsets of $`[1,20]`$ and 7-subsets of $`[1,13]`$. (c) For $`k\ge3`$ a counterexample to the shifted
conjecture (`BARRIER_W31A_SHIFT_INVARIANCE`) has at least two runners off the 2-torsion points in every gauge, unless a half-integer shift
already fails. (d) On the five sets of `EX_W31A_HALF_K6` the floor in (a) is $`\tfrac15,\tfrac15,\tfrac15,\tfrac2{13},\tfrac15`$, which is
$`L(V)`$ itself: every one-defect start keeps $`L\ge L(V)>\tfrac17`$. The failing classes have collision numbers $`2,3,2,2,3`$, so defects
$`4,3,4,4,3`$; they are also minima of their coordinate circles, with value $`\tfrac3{22}`$.

Step 6 [collision count, `OBJ_W39B_COLLISION_COUNT`]. Each centre $`p\in\bigcup_iC_i(\alpha)`$ carries the nested arcs of the runners
through it, whose union has half-width $`d/\min\{v_i:p\in C_i(\alpha)\}`$. Define

```math
k_{\mathrm{eff}}(V;\alpha)=\sum_{p\in\bigcup_iC_i(\alpha)}\frac1{\min\{v_i:\ p\in C_i(\alpha)\}}
  =\sum_{m=1}^{k}\Bigl(\frac1{v_m}-\frac1{v_{m+1}}\Bigr)\Bigl|\bigcup_{i\le m}C_i(\alpha)\Bigr|,
  \qquad \frac1{v_{k+1}}:=0. \tag{4}
```

The second form is the layer-cake formula for $`\max_i v_i^{-1}1_{C_i}(p)`$. Then
$`\lambda\{f_\alpha<d\}\le 2d\,k_{\mathrm{eff}}(V;\alpha)`$ with equality for small $`d`$, so
$`L(V;\alpha)\ge 1/(2k_{\mathrm{eff}}(V;\alpha))`$, and $`k_{\mathrm{eff}}(V;0)`$ is the $`k_{\mathrm{eff}}(V)`$ of `THM_KEFF_BOUND`
(`oracle.exact_k_eff`).

Step 7 [coset compression lemma]. Let $`H_i=\tfrac1{v_i}\mathbb Z/\mathbb Z`$ and $`x_i\in\mathbb R/\mathbb Z`$. Then
$`|\bigcup_i(x_i+H_i)|\ge|\bigcup_iH_i|`$. Proof. Cosets with $`x_i-x_{i'}\notin\mathbb Q/\mathbb Z`$ are disjoint, and
$`\sum_{\text{classes}}|\bigcup H_i|\ge|\bigcup_{\text{all}}H_i|`$, so assume all $`x_i`$ lie in the cyclic group
$`G=\tfrac1N\mathbb Z/\mathbb Z=\prod_pG_p`$. Each coset is a box $`\prod_p(x_{i,p}+H_{i,p})`$ and the subgroups of $`G_p`$ form a chain.
Fix a prime $`p`$ and write the boxes as $`B_i\times R_i`$ with $`B_i\subset G_p`$. Over each point $`y`$ of the other factors the fibre
$`\bigcup_{i:y\in R_i}B_i`$ has at least $`\max_{i:y\in R_i}|H_{i,p}|=|\bigcup_{i:y\in R_i}H_{i,p}|`$ points. Replacing every $`B_i`$ by
$`H_{i,p}`$ therefore does not increase the union. Do this for each prime. ∎ Cyclicity is needed: in $`(\mathbb Z/2)^2`$ the three subgroups
of order 2 cover 4 points, while $`\langle e_1\rangle,\langle e_2\rangle,e_1+\langle e_1+e_2\rangle`$ cover 3.

Step 8 [`THM_W39B_COLLISION_COUNT_MIN`]. By Step 7 every prefix union in (4) is smallest at $`\alpha=0`$, and the weights are positive, so
for every $`\alpha\in\mathbb T^k`$

```math
k_{\mathrm{eff}}(V;\alpha)\ \ge\ k_{\mathrm{eff}}(V),\qquad
  \sup_\alpha\frac1{2k_{\mathrm{eff}}(V;\alpha)}=\frac1{2k_{\mathrm{eff}}(V)}. \tag{5}
```

The $`k`$-way origin collision minimises the zero-scale bad measure over all starts. The argument uses collisions of every order at once and
is not a bounded-order Fourier certificate in the sense of `THM_W29B_ORDER_HIERARCHY`.

Step 9 [`BARRIER_W39B_ZERO_SCALE_TWO_DEFECT` (a): zero scale]. On the five sets of `EX_W31A_HALF_K6`, in the order $`\{1,2,3,4,6,9\}`$,
$`\{1,2,3,4,7,9\}`$, $`\{1,2,3,4,8,12\}`$, $`\{1,3,4,5,6,9\}`$, $`\{2,3,4,5,6,9\}`$:

| | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $`k_{\mathrm{eff}}(V)`$ | 11/3 | 88/21 | 11/3 | 253/60 | 119/30 |
| $`k_{\mathrm{eff}}(V;\alpha_{\mathrm{fail}})`$ | 50/9 | 362/63 | 11/2 | 256/45 | 241/45 |
| $`1/(2k_{\mathrm{eff}}(V))`$ | 3/22 | 21/176 | 3/22 | 30/253 | 15/119 |
| $`L(V)`$, $`L(V;\alpha_{\mathrm{fail}})`$ | 1/5, 3/22 | 1/5, 3/22 | 1/5, 3/22 | 2/13, 3/22 | 1/5, 3/22 |

The count separates the origin from the failing class, but its bound, already maximal at the origin by (5), satisfies
$`1/(2k_{\mathrm{eff}}(V))\le\tfrac3{22}=L_{\mathrm{half}}(V)<\tfrac17`$ on all five, with equality on two. The origin is also not the only
minimiser: $`8,8,4,8,8`$ of the 64 half-integer shifts attain $`k_{\mathrm{eff}}(V)`$. On $`\{1,2,3,4,6,9\}`$ these move a subset of the
runners $`1,3,9`$ and have $`L\in\{\tfrac15,\tfrac14\}`$. The zero-scale profile neither singles out the origin nor reaches $`1/(k+1)`$
there.

Step 10 [(b): two defects, `FALSE_W39B_TWO_DEFECT_FOLD`]. The analogue of (3) for two displaced runners is false, and the origin can be a
strict saddle. `THM_W31A_ORIGIN_PEAK_CONE` gives $`L(V;\alpha)=L(V)+\Phi_V(\alpha)`$ near $`0`$. For $`V=\{1,2,4\}`$ the top peaks are
$`t=\tfrac13`$ ($`R=\{1,4\},F=\{2\}`$) and $`t=\tfrac23`$, so
$`\Phi_V(\varepsilon(e_1+e_2))=\max(\min(\tfrac\varepsilon3,-\tfrac{2\varepsilon}3), \min(-\tfrac\varepsilon3,\tfrac{2\varepsilon}3))=-\tfrac\varepsilon3`$.
For $`V=\{1,2,3,5\}`$ the peaks are $`t=\tfrac14`$ ($`R=\{1,5\},F=\{3\}`$) and $`t=\tfrac34`$, so
$`\Phi_V(\varepsilon(e_1+e_3))= \max(\min(\tfrac\varepsilon2,-\tfrac{5\varepsilon}8),\min(-\tfrac\varepsilon2,\tfrac{5\varepsilon}8))=-\tfrac\varepsilon2`$.
Exact replay, at $`\varepsilon\in\{\tfrac1{12},\tfrac1{48},\tfrac1{1000}\}`$ and $`\varepsilon\in\{\tfrac1{24},\tfrac1{48},\tfrac1{1000}\}`$
respectively:

```math
L(\{1,2,4\};\varepsilon(e_1+e_2))=\tfrac13-\tfrac\varepsilon3,\qquad
L(\{1,2,3,5\};\varepsilon(e_1+e_3))=\tfrac14-\tfrac\varepsilon2.
```

On $`\{1,2,4\}`$ all four corners $`(a,b)\in\{0,\tfrac12\}^2`$ of runners 1,2 have $`L=\tfrac13`$. On $`\{1,2,3,5\}`$ the corners of runners
1,3 are $`\tfrac14,\tfrac13,\tfrac27,\tfrac14`$, while $`L(V;\tfrac1{12}(e_1+e_3))=\tfrac{17}{72}<\tfrac14`$ (`EX_W39B_TWO_DEFECT_SADDLE`);
it stays above $`\tfrac15`$. The fold (2) needs the same runner on both mirror branches; with two displaced runners $`t`$ and $`-t`$ can be
covered by different ones.

Step 11 [(c): defect ledger, `OPEN_W39B_DEFECT_NUMBER`]. For a start below $`1/(k+1)`$: defect $`0`$ is LRC. Defect $`1`$ is impossible for
$`k\ge3`$ exactly when LRC and the *single half defect* bound $`L(V;\tfrac12e_j)\ge1/(k+1)`$ hold (Step 5a). Defect $`3`$ occurs at $`k=6`$:
$`\{1,2,3,4,7,9\}`$ with $`B=\{2,3,4\}`$ and $`\{2,3,4,5,6,9\}`$ with $`B=\{4,6,9\}`$ (`BARRIER_W31A_REFLECTION_SYMMETRY`). Defect $`2`$ is
open. Replay: no single half defect is below $`1/(k+1)`$ on the gcd-1 $`k`$-subsets of $`[1,N]`$ for
$`(k,N)=(3,24),(4,20),(5,18),(6,15),(7,14),(8,13)`$ or on $`[k]`$, $`k\le16`$. The stronger floor $`1/k`$ is false:
$`L(\{1,2,4\};\tfrac12e_4)=\tfrac3{10}<\tfrac13`$. Outside the replay, a floating-point scan (one shift on a grid of 600, the other solved)
found no two-defect start below $`1/(k+1)`$ for $`k=4,5`$ in $`[1,12]`$ or $`k=6`$ in $`[1,11]`$; this is evidence only.

**Barrier ledger.** B1 zero-scale collision counts: smallest at the origin, but tied by other half-integer shifts and bounded by
$`L_{\mathrm{half}}`$ on the witnesses (Step 9). B2 reflection folding: exact for one displaced runner, false for two (Step 10). B3 nothing
here settles `OPEN_W31A_HALF_RANGE` (i)–(iii), and the novelty of Steps 4 and 8 against the literature was not searched.

**Replay.** `reproduce.sh` runs `python3 -OB verify.py` (exact int/Fraction, a few seconds): (1) on 9216 grid points; (2)–(3) on 50
configurations and 9000 one-defect shifts, including the origin and the failing class of each set of `EX_W31A_HALF_K6`, $`[k]`$ for
$`k\le7`$, $`\{1,3,4,7\}`$, `EX_W11A_QUARTER` and 30 seeded sets with $`k=4,\dots,8`$; (4)–(5) on 1500 seeded rational shifts and all 320
half-integer shifts of the five sets; Steps 9–11 exactly; then the merged-graph validation with `query_graph.py --validate --assurance`.
