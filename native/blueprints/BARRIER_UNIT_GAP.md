# A sparse centered grid without long gaps

[BARRIER_UNIT_GAP](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_UNIT_GAP].** Write $`[y]=\{1,\ldots,\lfloor y\rfloor\}`$. For $`G=G_N\subseteq[N]`$, $`N\ge4`$, on the unit circle put

```math
H_N=\{t:\exists v\in G,\ \|vt\|\le1/N\},\quad
D_N=N^2\sup_t\operatorname{dist}(t,H_N),\quad
p_N(T)=\Pr_t(\operatorname{dist}(t,H_N)>T/N^2).
```

Use uniform $`t`$ and distance $`+\infty`$ to the empty set. Suppose $`G`$ contains all $`v\le N`$ coprime to a fixed integer $`Q\ge1`$. Then
* $`\limsup_N D_N<\infty`$ iff some $`\epsilon>0`$ has $`[\epsilon N]\subseteq G`$ eventually.
* $`\liminf_N p_N(T)>0`$ for every fixed $`T>0`$ iff $`\liminf_N |[\epsilon N]\setminus G|/N>0`$ for every fixed $`\epsilon>0`$.

In particular even arbitrarily small fixed positive density of a centered grid can rule out every sufficiently long gap at this scale.

**Step 2 [uses 1].** Without any assumption on $`Q`$, each omitted $`q<N/2`$ gives disjoint open gaps immediately to the right of every reduced $`a/q`$:

```math
t=a/q+y/(Nq),\qquad 1/2<y<1-q/N.
```

Indeed, if $`v=mq`$ then $`m\ge2`$ and $`1/N<my/N<1-1/N`$. Otherwise $`\|vt\|\ge (1-y)/q>1/N`$. The intervals are disjoint even across different $`q`$, since two reduced fractions of denominators $`q,r`$ are separated by at least $`1/(qr)`$. Thus $`2D_N\ge N/(2q)-1`$, giving necessity in the first criterion.

**Step 3 [uses 2].** Take $`0<\epsilon<1/(4+8T)`$. Each of these gaps with $`q\le\epsilon N`$ still has length at least $`1/(4Nq)`$ after removing $`T/N^2`$ at both ends. For $`S=[\epsilon N]\setminus G`$, this gives

```math
p_N(T)\ge\frac{1}{4N}\sum_{q\in S}\frac{\varphi(q)}q
  \ge \frac{|S|^2}{4C N^2},\qquad
C=\prod_{p\ {\mathrm{prime}}}\left(1+\frac1{p(p-1)}\right)<\infty.
```

Here Cauchy uses $`\sum_{q\le N}q/\varphi(q)\le CN`$ by expanding $`\prod_{p\mid q}(1+1/(p-1))`$. This proves sufficiency in the second criterion.

**Step 4 [uses 1].** Assume $`[\epsilon N]\subseteq G`$, $`0<\epsilon\le1`$, as well as the $`Q`$-unit hypothesis. We prove

```math
D_N\le K=\max(2,4/\epsilon+8Q,32Q^3).
```

Place $`t`$ between consecutive Farey fractions $`a/q,b/r`$ of order $`N`$, so $`q+r>N`$ and $`bq-ar=1`$. If $`q\le\epsilon N`$, the part beyond the hit at $`a/q`$ has length at most

```math
1/(qr)-1/(Nq)=(N-r)/(Nqr)\le1/(Nr).
```

Use this argument at the smaller denominator if it is $`\le\epsilon N`$. The other denominator then exceeds $`N/2`$, giving the bound. Henceforth $`q,r>\epsilon N`$.

**Step 5 [uses 4].** Start $`z,w`$ at the two denominators in decreasing order. While $`w>N/(4Q)`$ replace $`(z,w)`$ by $`(w,z\bmod w)`$. At termination $`z>N/(4Q)`$, $`0\le w\le N/(4Q)`$ and $`(z,w)=1`$. Choose sign $`\sigma=1`$ for $`z\le N/2`$, $`-1`$ otherwise. Some $`0\le j<Q`$ makes $`v=z+\sigma jw`$ coprime to $`Q`$, by avoiding at most one residue modulo each prime divisor. Then $`N/(4Q)\le v\le N`$, so $`v\in G`$.

If no division occurred, $`\|zt\|\le1/w`$, $`\|wt\|\le1/z`$ and $`v>N/4`$, giving $`N^2\|vt\|/v\le4/\epsilon+8Q`$. Otherwise write $`q=Az+Bw,\ r=C'z+Dw`$ with $`AD-BC'=\pm1`$, $`A\ge B\ge0,\ C'\ge D\ge0`$. Indeed after each division of quotient $`h\ge1`$ each nonnegative row $`(i,k)`$ becomes $`(hi+k,i)`$. Inverting, and using $`|qt-a|\le1/r,\ |rt-b|\le1/q`$, gives

```math
\max(\|zt\|,\|wt\|)\le C'/r+A/q\le 2/z.
```

Thus $`N^2\|vt\|/v\le32Q^3`$. This bounds the distance to a hit and proves Step 4.

**Step 6 [uses 3–5].** If some $`[\epsilon N]`$ lacks only $`o(N)`$ labels along a subsequence, add those labels. By Step 4 every origin is then within $`K/N^2`$ of a hit. The added labels account for at most $`o(N)(2+2K)/N=o(1)`$ of all origins at that enlargement. Hence $`p_N(K)\to0`$ there, finishing both criteria.

Taking exactly the union of $`[\epsilon N]`$ and the $`Q`$-units gives limiting density $`\epsilon+(1-\epsilon)\varphi(Q)/Q`$. Make this arbitrarily small by taking $`\epsilon`$ small and $`Q`$ a large fixed primorial, using $`\prod_{p\le h}(1-1/p)^{-1}\ge\sum_{j\le h}1/j`$. In particular even an uncovered fraction arbitrarily close to one by the union bound need not give long missed blocks.

**Step 7 [checks].** `verify_unit_gap` replays the unimodular lifting, unit choice and distance on 19,256 Farey denominator pairs using 78,994 divisions. It tests 625 omitted-denominator intervals against every other speed and computes exact maximum gaps on 18 unions.
