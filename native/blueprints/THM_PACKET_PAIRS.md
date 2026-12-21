# Joint return records given centered lattices

[THM_PACKET_PAIRS](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_CENTER_PACKET, OBJ_CLOCK_RECORD].** Let $`|W|\le N`$ for distinct positive integer speeds. Assume

```math
\sup_{h\in\mathbb Z,\,g\in\mathbb N}|W\cap(h+g[CN])|=o_C(N)\qquad(C>0\ \text{fixed}).
```

Use the packets of [Prefix](LEM_ADELIC_PREFIX.md). At uniform $`t`$ modulo $`N!`$, group all

```math
(N(vt+n),n,\ell_v),\qquad v\in W,\quad n\in\mathbb Q
```

by equal $`-n/v`$, in increasing order of speed, with arbitrary compact metric labels $`\ell_v`$. Read them on finite gates $`[-R,R]\times d^{-1}\widehat{\mathbb Z}`$ with fixed $`R,d`$. In joint limits let $`\mathcal L`$ consist of the ordinary **centered** frames of any countable family of steps with pairwise escaping reduced ratios, with their principal levels. A step $`g`$ gives the lattice $`(j/N,N(gjt+n))`$ for integers $`j,n`$. For bounded measurable packet scores $`f,h`$ supported on meeting fixed gates let $`X_f=\sum_C f(C)`$ and $`\kappa(f)=\mathbb E X_f`$. Then

```math
\mathbb E[X_f\mid\mathcal L]=\kappa(f),\qquad
\mathbb E\left[\sum_{C\ne D} f(C)h(D)\ \middle|\ \mathcal L\right]
  =\kappa(f)\kappa(h). \tag{1}
```

The records may include many speeds at the same return. No growth bound is imposed.

**Step 2 [uses LEM_ADELIC_PREFIX, THM_ADELIC_ATLAS].** Use [Atlas Step 7](THM_ADELIC_ATLAS.md) for joint extraction, for deleting lists of negligible internal winning length to get $`o_L(N^2)`$ pairs of reduced height $`\le LN`$ at every fixed $`L`$, and for the first identity. Each fixed enlarged gate sees any deleted letter with probability $`o(1)`$. By [Prefix Steps 2–4](LEM_ADELIC_PREFIX.md), work at $`d=1`$ and with each role a downward test of a prefix of fixed rank at a label $`v`$. Indeed changing time to $`dt`$ reads the original centered frame on rational columns at a fixed enlarged level by dividing the vertical coordinate by $`d`$. A fixed column calculation uses a fixed finite level.

Write $`a=-n`$ for the integer numerator at $`v`$, and

```math
P_v(a)=\{(w,wa/v\bmod M):w\in W,\ w<v,\ v\mid wa\}.
```

Retain the label for $`|P_v|<j`$, or at $`|P_v|=j`$ on any prescribed test of $`v,a\bmod M,P_v`$, for fixed $`j,M`$. Enlarging $`P_v`$ with unchanged residues and unchanged $`a\bmod M`$ only decreases retention. At most $`j+1`$ labels are retained per center. The interval at each may be any deterministic $`I_v\subset[-K,K]`$ in $`N(vt-a)`$. In the prefix subtraction use the difference of the two counts **at each center**, so only different-center pairs enter (1).

**Step 3 [uses INPUT_MARKED_PAIRS, INPUT_DISTINCT_UI].** Write $`Y_s`$ for the ordered pair count for the two roles at different centers with intervals divided by $`s>0`$. Let $`A_s`$ count distinct centers for the whole list at enclosing phase radius $`K/(sN)`$. Then $`Y_s\le (j_1+1)(j_2+1)(A_s)_2`$ with $`(a)_2=a(a-1)`$. The latter majorant is uniformly integrable for fixed $`s`$. For restrictions $`\mathcal R`$ given by fixed finite Boolean combinations of label rectangles,

```math
\mathbb E Y_s(\mathcal R)=s^{-2}\mathbb E Y_1(\mathcal R)+o(1).
```

Indeed the unconditional marked product calculation of Prefix Step 6 applies before prefix subtraction to the individual masks in Step 2, also after label restriction. In particular it gives the required product for unrestricted pairs. The narrow tail of [Cusp Pairs §2](../../archive/legacy/cusp-pairs/lift.md#2-a-narrow-count-tail) concerns $`A_p`$ alone.

**Step 4 [uses 2–3].** We verify the two arithmetic steps of [Grid Witness, conditional moments](../../archive/legacy/grid-witness/conditional.md#2-prime-averages). Use a common principal level $`m`$ divisible by $`M`$, primes $`p\equiv1\bmod m`$, and a product of centered tests of finitely many frames. With $`e`$ the least $`p`$-valuation of the steps, pairs of labels both divisible by $`p^{e+1}`$ use shifts $`t\mapsto t+mu/p^{e+1}`$. If $`p\nmid a`$ before and after the shift, every member of either prefix must have valuation at least $`\nu_p(v)`$, and all memberships and read residues agree. Either exception costs $`O_K(1/(pN^2))`$ per pair of labels by dividing the affected speed and numerator by $`p`$ at the corresponding endpoint and using the [distinct-center bound](../../archive/legacy/short-relations/moments.md#1-two-nearby-times). This suffices in the [common divisor argument](../../archive/legacy/joint-moments/prime.md#1-pairs-with-greater-common-divisibility), uniformly under the label restrictions there.

**Step 5 [uses 2–4].** In the [simultaneous lift](../../archive/legacy/cusp-pairs/lift.md#3-a-common-restriction-for-one-product-of-tests) the target time is $`pt-mu/p^b`$ modulo $`m`$, where $`b`$ is the smaller valuation of the two labels. The target numerator at $`v`$ is $`pa-muv/p^b`$ modulo $`mv`$. For $`b=0`$ every source prefix member occurs at the target with the same residue. For $`b>0`$ this still holds unless $`p\mid a`$, since every source member then has valuation at least $`\nu_p(v)\ge b`$. Thus retention at the target implies retention at the source outside this exception. The exceptional source contribution is $`O_K(p^{-3})`$ before restoring the Jacobian, by the same distinct-center bound with phase radii $`K/(p^2N),K/(pN)`$ after division. This gives the upper comparison for nonnegative tests. The complement argument uses Step 3 for the identical common restriction. No equality of the two prefixes under lifting is required.

**Step 6 [uses 3–5, INPUT_AFFINE_WITNESS].** The rest of [Grid Witness §2](../../archive/legacy/grid-witness/conditional.md#2-prime-averages) now applies. Explicitly, use its large-common-divisor deletions and prime block identity with Steps 4–5. The cap $`A_p\le B`$ and the discarded tail use Step 3. In a dyadic prime block the eligible labels on the cap are among the first enclosing set of at most $`B`$ centers, with at most $`j_i+1`$ choices per role per center. Indeed the enclosing sets shrink and retention is fixed before the interval tests. Each fixed pair contributes on an interval of primes. Thus the maximal sixth-moment estimate in [Cusp Pairs §4](../../archive/legacy/cusp-pairs/lift.md#4-the-prime-means) changes only by fixed factors. Its estimate (4) uses the ordinary conditional mean of $`A_p`$ alone. Away from escape the remaining term requires $`A_p\ge2`$ and a small centered grid point, negligible by [Grid Witness Theorem 1](../../archive/legacy/grid-witness/README.md#1-a-grid-witness). This proves the second identity on the finite score tests. Uniform integrability passes it to joint limits. Exhaust frames and gates and use the finite-measure monotone class argument on packets meeting fixed gates, as in Prefix Step 7. This proves (1).
