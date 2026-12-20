# THM_RANKED_ATLAS

[THM_RANKED_ATLAS](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_RANKED_PACKET, THM_RANKED_PREFIX]. Theorem.** Let $`N\to\infty`$, $`V_N`$ finite sets of distinct positive integers with $`k_{\mathrm{eff}}(V_N)\le AN`$, for fixed $`A`$, without a cardinality, height or coverage assumption. Give arbitrary compact metric colors including the full profinite label. There is a joint subsequential limit of the ranked packet systems of [Ranked Prefix](THM_RANKED_PREFIX.md) and all occupied adelic charts, with affine symmetries, independent chart laws, and exact conditional first moments and unconditional second factorial moments for the remainder. More precisely the conclusions are Steps 5–11 below. In particular no second-moment loss is allowed even if $`|V_N|/N\to\infty`$.

2. **Step 2 [uses THM_RETAINED_GRIDS]. Extraction.** Put $`k(U)=k_{\mathrm{eff}}(U)/N`$ using elections **inside** $`U`$. It is monotone and subadditive by summing the longest lengths at each center. For each fixed $`j`$ select $`j`$ grids $`g[jN]`$ maximizing $`k`$ of the labels captured. Extract limits of these optima $`a_j\uparrow a\le A`$, of $`k(V_N)`$ and of every pair of step ratios (eventually fixed or escaping in reduced height). Group steps in this countable list by fixed rational ratio, with representatives $`g_i`$. Let $`D_j`$ now include all labels in the first $`j`$ classes (all if fewer) with

```math
v/g_i=r/s\ \text{reduced},\qquad s\le j,\quad r/s\le jN.
```

Each class here lies on one linear grid with step $`g_i/\gcd(g_i,j!)`$. For fixed $`j`$ these steps are separated. Their intersections have $`o(N)`$ labels by counting common multiples. Their $`k`$ values add up to $`k(D_j)+o(1)`$ by [Retained Grids Step 3](THM_RETAINED_GRIDS.md), as checked in [Effective Cover Step 10](THM_EFFECTIVE_COVER.md). Extract all fixed limits, including profinite step values. Then $`\lim_j\lim_N k(D_j)=a`$, since each fixed maximizing selection is eventually contained in some fixed enlargement and each fixed enlargement is covered by finitely many linear grids.

3. **Step 3 [uses 2].** Choose $`j_N\to\infty`$ slowly so $`S=D_{j_N}`$ has $`k(S)\to a`$. We may take the classes in order of first appearance. The remainder $`W=V_N\setminus S`$ satisfies

```math
\sup_g |W\cap g[CN]|=o_C(N)\qquad(C>0\text{ fixed}).
```

Indeed if a new grid contained $`\gg N`$ there, its step would separate from every fixed representative by further extraction, since any fixed ratio would be captured. Its labels alone have $`k`$ bounded below: divide by the step and count primitive numerators at the remaining indices $`i`$, charging $`\varphi(i)/i`$. Use Cauchy and $`\sum_{i\le CN}i/\varphi(i)\ll_C N`$ by the positive divisor expansion. Their $`k`$ would therefore add a fixed gain to each $`k(D_j)`$, impossible by definition of $`a`$.

4. **Step 4 [uses 2,3].** We have

```math
\lim_{j\to\infty}\limsup_N k(S\setminus D_j)=0. \tag{2}
```

Otherwise take a subsequence with $`k(S\setminus D_{l_N})`$ bounded below for some $`l_N\to\infty`$, $`l_N\le j_N`$. For each fixed $`j`$ those labels avoid every fixed aperture about the grids of $`D_j`$, hence satisfy [Retained Pairs (3)](THM_RETAINED_PAIRS.md) against their steps. By Retained Grids Step 3 their $`k`$ adds to $`k(D_j)`$ up to $`o(1)`$, again impossible. Likewise the $`k`$ of $`W`$ adds to that of each $`D_j`$ by Step 3. Thus $`\lim_N k(W)=\lim_N k(V_N)-a`$.

5. **Step 5 [uses 2–4].** Assign $`S`$ to its earliest eligible class in $`D_{j_N}`$, writing the classes $`U_i`$. Choose $`j_N`$ also slowly enough that all pairwise intersections of the growing class apertures have total size $`o(N)`$, possible by Step 2. Then $`k(U_i)\to\sigma_i`$ given by the increasing limit of its fixed-aperture masses, and $`\sum_i\sigma_i=a`$ by (2). The classes are tight in $`k`$ on horizontal compact sets: the additional low range $`v/g_i<N/B`$ at fixed denominator bound costs $`O_j(1/B)`$ by raw counting. Discard classes of zero limiting mass into $`W`$, taking the diagonal slowly enough that this costs $`o(1)`$ in $`k`$; Step 3 still holds by its primitive numerator bound. Denote the limiting $`k`$ of $`W`$ by $`\sigma_0`$.

6. **Step 6 [uses 3–5, THM_ADELIC_ATLAS].** At each retained step the normalized profiles on $`\mathbb R_{>0}\times\mathbb A_f`$ converge vaguely along further extraction to $`f_i`$ times Haar with $`0\le f_i\le1`$, using $`(v/(Ng_i),v/g_i)`$ and normalization $`1/N`$. We do not assume $`\int f_i<\infty`$. These charts exhaust all nonzero vague profiles up to fixed rational changes of step after extraction. Indeed an additional nonzero profile requires positive normalized raw count in one fixed aperture, hence positive $`k`$ there. Its intersection with each fixed $`D_j`$ has size $`o(N)`$ if its step separates from every $`g_i`$, contradicting (2) and Step 3. Conversely positive $`\sigma_i`$ gives positive raw profile by compact tightness in $`k`$. On compact apertures the original labels and the assigned ones agree up to $`o(N)`$ entries.

   Take the joint limits of the full marked rational frames of [Adelic Atlas Steps 1,3–5](THM_ADELIC_ATLAS.md) at these steps, using membership in $`U_i`$. The same assertions hold on compact horizontal apertures: the charts are independent, their ordinary data are Haar determinant-one frames at all levels, and conditionally on those data the mark arrays of distinct lines are pairwise independent with the one-line laws from unrestricted rational horizontal sampling. Only bounded-window counts and arbitrary bounded horizontal marks enter those proofs. Local raw intensities pass by the shortest-vector estimate there. Extract simultaneously on countably many apertures.

7. **Step 7 [uses 1,5,6, THM_RETAINED_GRIDS].** The full packet system is the union of the chart systems and the system of $`W`$, retaining multiplicities even at coincidences of limiting coordinates. Indeed for finitely many gates choose a common enclosing gate as in Ranked Prefix. Distinct classes and the remainder do not merge there with limiting positive probability. For fixed apertures this follows from Retained Grids Step 3 applied to their separate winning intervals at time $`Dt`$. Any omitted sublist $`U`$ costs probability at most $`2DR_*\,k(U)`$ in the common gate of real radius $`R_*`$, by its own election, even if a discarded letter was not a winner in the original list. This removes the aperture and class tails by Steps 4–5. In a chart the packets are the rational lines, retaining all marked members with positive horizontal coordinate and occupied label. The vertical coordinates are $`(z,n)`$ and the profinite label is $`(\lim g_i)y_f`$ at horizontal position $`y`$. Almost surely only finitely many chart letters occur in each gate: on each compact aperture this follows from the lattice bounds, and one can pass the omitted-sublist probability bound first to finite larger apertures and then exhaust them. The raw chart-letter intensity in vertical coordinates is $`\int f_i`$ times Haar, by monotone convergence.

8. **Step 8 [uses 1,7].** For any finite collection of gates and ranks the system modulo permutation of packets is tight by Ranked Prefix Step 2. At bounded packet count the discrete patterns form a finite set and letter coordinates lie in compact sets. Project by deleting unrequested entries and resulting empty packets. The extracted limits are consistent, giving countably many records by this inverse limit. Equivalently enumerate each finite configuration with auxiliary independent uniform packet labels retained under projections; in the limit labels remain distinct almost surely on each finite configuration. At any one gate and rank the retained real coordinate has no atoms in expected count. Indeed apply the rank test of Ranked Prefix Step 3 after $`t\mapsto d(qt+b)`$ at that gate: the rank only uses numerator data and its own scaled error is uniform on $`[-dR,dR]`$. Thus all gate boundary comparisons for all visible letters are valid almost surely. Each gate gives a finite or infinite word. The definition does not require a letter visible in a different gate to have finite rank in each infinite word where it qualifies. No assertion of listing all letters in one common increasing sequence is needed.

9. **Step 9 [uses 7,8].** Write $`\kappa_i`$ for the packet intensity of chart $`i`$ or the remainder ($`i=0`$), $`\kappa=\sum_{i\ge0}\kappa_i`$. At every gate $`(q,b,d,R)`$ the mass of packets meeting the gate is $`2dR\,\sigma_i`$ for $`\kappa_i`$ by election and uniform integrability. In particular a gate misses with limiting probability equal to its void probability in the full system. The joint law is invariant under changes

```math
(z,n)\mapsto (q_0z,q_0n-b_0v_f),\qquad
q_0\in\mathbb Q^\times,\ b_0\in\mathbb Q
```

with colors and order fixed, acting on the charts as in Adelic Atlas Step 8. This merely reindexes gates, and the prelimit law at each fixed level is preserved by $`t\mapsto q_0t+b_0`$ since the sampling period eventually sweeps complete periods. The packet law allows $`b_0\in\mathbb A_f`$ by simultaneous rational approximation, exact for any finite number of gates and finite residue tests since $`v_f\in K`$.

   Multiplying just the real error by $`a>0`$ and reading the corresponding rescaled gates gives $`(T_a)_*\kappa_i=a^{-1}\kappa_i`$. For rational $`a`$ integrate at each prelimit center over the displacement from it. All real errors vary linearly and all finite coordinates are unchanged; full-period wraps are invisible at every fixed residue level for large $`N`$. The cylinder identity passes by uniform integrability. For arbitrary real radii define prefixes from rational radii decreasing to them. On enlarging a radius the old word is an initial segment since absolute error increases with speed. Thus prefixes stabilize, and no letter of a fixed tested rank is on a prescribed boundary by Step 8. This passes the identity to real $`a`$.

10. **Step 10 [uses 2–9].** Write $`X^0_F`$ for the sum of $`F`$ on the remainder. For real bounded measurable packet scores supported on packets meeting one of finitely many gates we have

```math
\mathbb E[X^0_F\mid\text{all marked charts}]=\kappa_0(F),\qquad
\operatorname{Cov}(X^0_F,X^0_G)=\kappa_0(FG).
```

Indeed for cylinders use Ranked Prefix on $`W`$ by Step 3. First and second moments pass by uniform integrability there. Exhaust marked charts and pass to bounded measurable tests by the monotone class theorem on each fixed support, using finite gate counts of finite second moment.

11. **Step 11 [uses 6,7,10].** With $`X_F`$ the full sum we obtain

```math
\operatorname{Cov}(X_F,X_G)-\kappa(FG)=
  \sum_{i\ge1}\left(\mathbb E_A\sum_{\ell\ne\ell'}
  p_{i,\ell}(F)p_{i,\ell'}(G)-\kappa_i(F)\kappa_i(G)\right).
```

As in Adelic Atlas Step 9, $`p_{i,\ell}`$ means the one-line expected score given ordinary chart data $`A`$, zero for empty packets. Use independence of charts, conditional pairwise independence on distinct lines, and Step 10 tested against truncated chart sums. Absolute convergence follows by domination by gate-count squares and their finite means. This identifies the full covariance, without asserting independence of the remainder and the charts.
