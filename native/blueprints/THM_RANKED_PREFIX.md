# THM_RANKED_PREFIX

[THM_RANKED_PREFIX](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_RANKED_PACKET].** Fix $`A>0`$, finite lists $`W`$ with $`k_{\mathrm{eff}}(W)\le AN`$, and arbitrary label colors in a compact metric space including $`v_f=v\in K=\widehat{\mathbb Z}`$. There is no bound on $`|W|`$. At uniform $`t`$ modulo $`N!`$ take all pairs $`(v,n)\in W\times\mathbb Q`$ and group by center $`-n/v`$. Give a letter coordinates $`(z,n)=(N(vt+n),n)`$ in the real line times the finite adèles and the color. A gate $`(q,b,d,R)`$, $`q\in\mathbb Q^\times,b\in\mathbb Q,d\in\mathbb N,R\in\mathbb Q_{>0}`$, reads letters with

```math
|qz|\le R,\qquad qn-bv_f\in d^{-1}K.
```

Keep the first $`r`$ letters by increasing speed separately in each gate, for every $`r`$. Keep also their identifications and speed order across gates at each center. A packet is all these data at one center. Use finite cylinder scores $`F`$ on a packet, bounded and continuous on each discrete pattern, zero unless meeting at least one of the tested gates. Write $`X_F`$ for the sum over packets.

2. **Step 2 [uses 1, THM_EFFECTIVE_SQUARES]. Theorem.** Suppose

```math
\sup_g |W\cap g[CN]|=o_C(N)
  \quad\text{for every fixed } C.
```

Then for two cylinder scores and any fixed bounded product $`H`$ of regular marked chart tests at finitely many separated integral steps, in [the first moment setup](../../archive/legacy/grid-remainder/moment.md#1-setup),

```math
\mathbb E\sum_{P\ne P'} F(P)G(P')=\mathbb E X_F\,\mathbb E X_G+o(1),
  \qquad \mathbb E X_F H=\mathbb E X_F\,\mathbb EH+o(1). \tag{1}
```

Packet counts meeting finitely many gates have uniformly integrable squares even without sparsity. Indeed a common gate $`(1,0,D,S)`$ contains them for fixed $`D,S`$ and its count is the ordinary winner count at time $`Dt`$, radius $`DS/N`$. Apply [Effective Squares](THM_EFFECTIVE_SQUARES.md).

3. **Step 3 [uses 1]. Ranks.** At an integral numerator $`m`$ put

```math
B_{v,r}(m)=1_{\{\#\{w\in W:w<v,\ v\mid wm\}<r\}},
  \qquad \alpha_{v,r}=\mathbb E_{m\bmod v}B_{v,r}(m).
```

These masks are nonincreasing under gcd divisibility and retain at most $`r`$ per center. We have $`\sum_v\alpha_{v,r}\le r k_{\mathrm{eff}}(W)`$ since the lengths $`2/(Nv)`$ decrease along each ordered center. For any fixed $`r`$ these weights satisfy [Retained Pairs (1)](THM_RETAINED_PAIRS.md) under Step 2. In its Step 4 the sole use of uniqueness is to charge lengths to a divisor window, now with factor $`r`$. All mixed pairs of fixed ranks follow by taking the larger rank.

4. **Step 4 [uses 1,3].** Work at $`t'=Dt`$, $`h=Dn\in\mathbb Z`$, $`x=N(vt'+h)`$ with fixed $`D`$ chosen so that for each tested gate

```math
c=D/(d|q|)\in\mathbb N,\qquad a=Db/q\in\mathbb Z.
```

Its tests are $`c\mid h-av`$, $`|x|\le DR/|q|`$. A cylinder score is a sum of scores requiring positive prefix lengths in some nonempty collection of gates and reading exactly those prefixes. This follows by inclusion-exclusion on the next ranks to encode exact lengths, ignoring unwanted extra letters. Take as anchor the largest speed $`v`$ among the required entries, breaking ties by gate index. In its gate the anchor necessarily satisfies

```math
h=av+cm,\qquad B_{v,r}(m)=1 \tag{2}
```

for the required rank $`r`$. Indeed $`w<v`$ belongs at the same center in that gate iff $`v\mid wm`$, and then it meets the error test whenever the anchor does.

5. **Step 5 [uses 2–4].** At $`(v,h)`$ read the list of $`w\le v`$ with $`v\mid wh`$ and $`wh/v`$ modulo a fixed common level $`M`$ divisible by all $`c`$, chosen large enough for finite-coordinate tests. This suffices to find every required prefix up to $`v`$ prior to its real cutoff. Each cutoff then just tests the final required speed, because errors are $`(w/v)x`$. Thus one may mesh $`x`$ and use finite linear combinations of terms counting anchors in (2), with $`x`$ in a bounded interval and an additional Boolean predicate of this list, including all speeds and colors. For each numerator data set, crossing a cutoff costs at most twice the mesh width per prescribed rank in $`x`$, so the total expected error is $`O(\text{mesh width})`$ by Step 3. Other errors tend to zero by uniform continuity on finitely many compact patterns and finite simple approximation. Bounded anchor counts satisfying (2) are dominated in number by $`r`$ times the common-gate count: at most $`r`$ at a center, since $`m/v=(h/v-a)/c`$ is fixed there. Thus the approximations, taken bounded before simple expansion, are valid in second moments by Step 2.

6. **Step 6 [uses 3–5]. Fixed residue costs.** Every term has period dividing $`Mv`$ in $`h`$. Outside primes of $`M`$ only the valuations capped at $`v`$ are used. At primes of $`M`$ first discard anchors with $`p^k\mid h`$, at first moment cost $`O_M(\sum_{p\mid M} p^{-k})`$ uniformly. Indeed the mask is dominated by $`B_{v,r}`$ using the off-$`M`$ data of $`h`$ and setting all $`M`$-prime valuations to zero. By conditioning outside $`M`$, this envelope has mean at most $`\alpha_{v,r}\prod_{p\mid M}p/(p-1)`$. Use Step 5 to remove this discard in second moments. After discarding, all $`M`$-prime data read are known modulo a fixed level $`L`$ with the same prime support, for instance $`M\prod_{p\mid M}p^k`$, as denominators of $`w/v`$ of higher order cannot occur.

7. **Step 7 [uses 6, THM_RETAINED_PAIRS].** For the pair calculation replace time by $`t'/L`$, labels by $`Lv`$, keeping error $`x`$ unchanged. For labels $`Lv,Lw`$ the reduced height is unchanged. At nonzero determinant $`D_0`$ the local inputs of [Retained Pairs Steps 7–11](THM_RETAINED_PAIRS.md) suffice away from $`L`$. At primes of $`L`$ also use $`D_0\bmod L`$. Indeed the representatives of the determinant equation, reduced modulo $`L`$, run uniformly over its solution coset because their count is $`L(v,w)`$ and the two reduced coefficients are coprime. Taking $`D_0`$ uniform modulo $`L`$ gives independent numerator residues. For the other local inputs the replacement by independent Haar valuations is unchanged. For clarity:

   * The large-prime telescoping costs its (5) up to fixed factors using $`\alpha_{v,r}\alpha_{w,r'}`$. The tested masks need not be monotone. In each absolute difference use total variation times the maximum at that prime of the product of the **envelopes** of Step 6, which are monotone. Thus the same prime-by-prime bound applies, as does the crude $`J(ab)`$ bound in its notation.
   * The small-prime input bound there uses these same envelopes. In the prefix discrepancy proof omit primes dividing $`L`$ from the valuation list and split by residues modulo $`L`$. This leaves the truncation estimate unchanged in total. Each retained inclusion-exclusion divisor is coprime to $`L`$, so its count in one residue class has main term divided by $`L`$ and error at most one. Hence the displayed discrepancy in Step 10 there changes at most by a fixed factor. Exceptional pairs and the two signs of the determinant are handled as there, using the residue of the signed determinant on each side.

   Thus the two-interval overlap trapezoid gives the first formula of (1) after Step 5. Its normalization uses $`L(v,w)`$ representatives, so the shorter length times the representative count times the reduced height divided by $`N`$ remains $`O(1/N^2)`$.

8. **Step 8 [uses 3–5, THM_RETAINED_GRIDS].** For the second formula use the **untruncated** Boolean terms of Step 5, with the original weights $`\alpha_{v,r}`$. Reindex rational horizontal columns by $`u'=u/D`$ at time $`t'`$, retaining the same fixed steps and multiplying back by $`D`$ in the horizontal observations. All tests now use fixed periods. In [Retained Grids Steps 2–3](THM_RETAINED_GRIDS.md), counts in $`[-K_0,K_0]/p`$ for these anchors have the same $`O(1/p)`$ bounds as there for mean and second moment by Step 5 and Retained Size on the common gate. The fixed-window intersection estimate (3) holds up to fixed constants by Step 7 with one unrestricted grid (separation by Retained Pairs Step 5). For the common centers in that argument, use multiplicity at most $`r`$ on the anchor side. To check the divisor-window estimate for $`h`$, a divisor $`d_0\mid v`$ divides $`h=av+cm`$ iff $`d_0/(c,d_0)`$ divides $`m`$. This changes the window by at most the fixed factor $`c`$, and monotonicity applies to $`B_{v,r}(m)`$.

9. **Step 9 [uses 5,8].** For each nonempty centered product of steps in Retained Grids Step 4 select the same positively correlated sublist if cancellation fails, using $`\alpha_{v,r}`$ as envelope weights and freezing the predicates. Take primes $`p\equiv1`$ modulo a common level divisible by $`M`$. In Steps 5–6 there, let $`e`$ be the minimum grid valuation, and use shifts $`Mj/p^{e+1}`$: the minimizing step still gives a uniform $`p`$-grid, so marked separation gives (4) for the regular tests. For $`\nu_p(v)>e`$ a shift changes $`h`$ by a multiple of $`Mv/p^{e+1}`$. Whenever old and new $`h`$ are units at $`p`$, the entire earlier list and its residues agree: $`v\mid wh`$ forces $`p^{\nu_p(v)}\mid w`$ there, so $`wh/v`$ changes by a multiple of $`M`$. On the other inputs a Boolean change costs at most $`2\alpha_{v,r}/(p-1)`$ in mean, using (2) and conditioning on all other primes. Indeed at fixed outside data the value of the rank envelope on local units bounds both values, and the exceptional fraction is at most $`2/p`$. For signed scores one may double the bound. This proves (6) there.

10. **Step 10 [uses 8,9].** For $`\nu_p(v)\le e`$ the exact identity in Retained Grids Step 7 holds as well. Average $`h`$ over its $`p`$-primary coordinate modulo $`mv`$ with $`m`$ there a fixed common period divisible by $`M`$. On the remaining modulus multiplication by $`p`$ preserves all gcd data away from $`p`$ and every read residue of $`wh/v`$ for eligible $`w`$ since $`p\equiv1\bmod M`$. Keeping the primary coordinate fixed therefore preserves the whole predicate, while the chart product is insensitive to that coordinate. Thus (7) there holds. The proof in Steps 8–9 there for unshifted regular marked tests applies verbatim, with the bounds of Step 8 above and consecutive prime ranges for each fixed error interval. The observations use all fixed principal levels and arbitrary bounded horizontal marks by [marked separation](../../archive/legacy/grid-independence/separate.md#1-phases-and-observations). This gives the second formula of (1) and allows bounded mean-square approximation by these tests. No arbitrary measurable tests varying with $`N`$ on chart shape are used.
