# A prime-power shift with a diffuse miss and centered frames

[LEM_VOID_PROJECTION](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_VOID_CUT].** Use uniform time modulo $`N!`$, and finitely many [ordinary centered lattice frames](THM_PACKET_PAIRS.md) with steps $`g_i`$ of pairwise escaping reduced ratios. Fix a common principal level $`m`$. Let $`F=\prod_i f_i`$ use continuous tests of these frames at this level, between zero and one. Take a diffuse list $`H`$ of at most $`CN`$ distinct positive speeds, so $`\sup_{A>0}|H\cap[A,2A]|=o(N)`$. Write $`F_U`$ for no hit by $`U`$ at radius $`K/N`$, where $`K`$ is a fixed positive integer. Write $`m(U)`$ for the mean number of **distinct** centers hitting at this radius in $`U`$, with internal least-speed election.

**Step 2 [uses INPUT_VOID_EXCHANGE].** Take large primes $`p\equiv1\bmod m`$, first sending $`N`$ to infinity at fixed $`p`$. For $`h\ge1`$ possibly varying with $`N`$, split $`H`$ into $`L`$ of valuation below $`h`$ and $`H'`$ of valuation at least $`h`$. Assume all $`g_i`$ have valuation at least $`h-1`$. Retain in $`F'`$ the factors with valuation at least $`h`$ and replace every other factor by its Haar mean. Let

```math
\Pi_h B(t)=p^{-h}\sum_{j\bmod p^h} B(t+mj/p^h).
```

Then

```math
\big\|\Pi_h(F F_H)-F' F_{H'}e^{-m(L)}\big\|_1=o(1). \tag{1}
```

We can extract to fix which frames move for each prime. Constants are uniform in $`h`$ and sublists in these successive limits. Also $`\mathbb E F_H=e^{-m(H)}+o_N(1)`$. For the latter and the shifted comparisons below use [Diffuse Exchange, Shifts (7)](../../archive/legacy/diffuse-exchange/shifts.md#1-a-shifted-comparison). To use $`K/N`$ take parameter $`N/K`$, or round it to an integer at $`o(1)`$ cost by summing interval errors. Fixed multiples of $`N`$ in the permitted size are harmless.

**Step 3 [uses 2].** Separate $`L=L_0\sqcup L_1`$ at valuations $`<h-1`$ and $`=h-1`$. With $`j`$ fixed modulo $`p`$ in the average, only $`F_{L_0}`$ moves as the lift of $`j`$ varies. Its average differs from $`e^{-m(L_0)}`$ in $`L^2`$ by $`O(p^{-1/2})+o_N(1)`$. Indeed for $`h\ge2`$ this is the full projection at $`p^{h-1}`$ at a translated origin. In its square split two lifts according to whether they have equal residues modulo $`p`$, of probability $`1/p`$, and otherwise use the two-copy shifted comparison. Multiplication by $`m`$ only permutes the allowed shift classes. For $`h=1`$ the list is empty.

**Step 4 [uses THM_DIFFUSE_PACKETS].** For $`v\in L_1`$, the phase change at $`j`$ is $`(v/p^{h-1})mj/p`$ modulo one. At fixed $`p`$ these $`p`$ miss bits are functions of the complete diffuse packets with colors $`v/p^{h-1}\bmod p`$ and gate $`[-K,K]\times p^{-1}\widehat{\mathbb Z}`$. By [Diffuse Packets](THM_DIFFUSE_PACKETS.md) their vector is independent in the limit of the frames at all fixed levels. Split lists into boundedly many groups only if needed for notation. Equivalently for size $`CN`$ apply that theorem with parameter $`\lceil C'\rceil N`$, $`C'\ge\max(C,1)`$, rescaling the error window and applying the corresponding fixed diagonal to each frame. The $`N!`$ period already contains every required fixed multiple. By the shifted comparison distinct bits have product means up to $`o_N(1)`$, since uniform lifts in their two different residue classes give exactly these tests. Thus inside the remaining average of the shifted $`F`$ times the shifted $`F_{L_1}`$, replacing the latter by $`e^{-m(L_1)}`$ costs $`O(p^{-1/2})+o_N(1)`$ in $`L^2`$. The estimate is made before multiplying by the unchanged $`F_{H'}`$.

**Step 5 [uses INPUT_AFFINE_WITNESS].** The average of $`F`$ over these $`p`$ shifts approaches $`F'`$ in $`L^2`$. For each moving frame the changes are right shears with coefficients $`(g_i/p^{h-1})mj/p`$ at fixed enlarged levels. The residues of $`g_i/p^{h-1}`$ are units. The [frame shift calculation](../../archive/legacy/joint-moments/prime.md#1-pairs-with-greater-common-divisibility) applies to the expansion by constants and centered functions on the moving factors. Every nonconstant product tends to zero in averaged square norm. This also justifies the finite-level use in Step 4. The factors of $`F'`$ that remain unaveraged are pointwise fixed.

**Step 6 [uses 3–5].** To combine the two exponential factors use (7) again, for $`L`$ unshifted and for the parts. More explicitly $`\Pi_{h-1}F_{L_0}`$ averages to its mean with the Step 3 error, and $`F_{L_1}`$ is fixed by those shifts. Hence $`e^{-m(L)}=e^{-m(L_0)-m(L_1)}+o(1)`$, giving (1).

**Step 7 [uses 2].** Let $`D`$ be an ordered different-center count on lists of at most $`C' N`$ distinct speeds for a fixed $`C'`$, with weights between zero and one, the two labels divisible by $`p^h`$, bounded scaled error intervals, and at most one label per center in each role. Weights may use only the two labels, the scaled errors, the numerator residues modulo $`m`$ and tests of the entire set of co-labels $`w`$ satisfying $`v\mid wa`$ at $`a/v`$, with the associated $`wa/v\bmod m`$ and $`a\bmod m`$. Then

```math
\mathbb E[D F F_H]=e^{-m(L)}\mathbb E[D F' F_{H'}]+o(1). \tag{2}
```

Indeed the shifts preserve the two errors. Outside $`p\mid a`$ at either endpoint of a shift, all co-labels have valuation at least that of $`v`$, so membership and residues are unchanged. Exceptions cost $`O(1/p)`$ by the argument of [Joint Records Step 4](THM_PACKET_PAIRS.md). Thus one can average the multiplier first. The uniform integrability of $`D`$, by the enclosing distinct count with uniformly integrable square, now gives (2).
