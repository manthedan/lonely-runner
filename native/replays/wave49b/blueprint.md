# Wave 49B · Referee report on Wave 48B

Independent review of [Wave 48B](../wave48b/blueprint.md) at base commit `f0b26af7`. Every proof step was rederived by hand. The accompanying `verify.py` shares no code with the Wave 48B verifier and checks parameter inequalities, finite instances and negative controls in exact arithmetic or fifty-digit decimals. The asymptotic theorems rest on the written proofs, not on the replay.

Notation follows Wave 48B: $`N=k+1`$ where stated, $`Y=\log k`$, $`H=kb^{20}`$, $`X=k^{3b}`$, $`z=k^{1/(8b)}`$, $`F=Y^3`$, $`U=b^{10b}\le Y^{1/1000}`$.

## Verdicts

| Card | Verdict | Card status | Main finding |
|---|---|---|---|
| `THM_W48B_WALK` | AUDITED | `AUDITED` | Complete. No height or coprimality assumption is hidden |
| `THM_W48B_RELATIONS` | AUDITED | `AUDITED` | Complete. Total loss $`b^{O(b)}`$ is absorbed by $`Y\ge b^{10000b}`$ |
| `THM_W48B_AVOID` | AUDITED | `AUDITED` | Complete, uniform in $`\lambda`$ and in fixed phases |
| `THM_W48B_SUMSET` | AUDITED | `AUDITED` | Constants 8 and 4 correct. Informative only for small $`\eta`$ (§4) |
| `THM_W48B_RESIDUES` | AUDITED | `AUDITED` | Both hypotheses of the alternative case are needed for the stated time |
| `THM_W48B_CUTS` | AUDITED | `AUDITED` | Complete. The listed dependency on SUMSET is not used |
| `BARRIER_W48B_TRIPLES` | AUDITED-WITH-REPAIR | `AUDITED` | Normalization and quantifier made explicit (§7) |
| `BARRIER_W48B_RECIPROCALS` | AUDITED | `AUDITED` | Table recomputed by a different method |
| `OPEN_W48B_PRESCRIBED` | OPEN | `OPEN` | Not settled. Orbits for $`q=2,3,4,5`$ are all strict |

No claim was falsified and no unresolved gap was found.

## 1. WALK

**Counting lemma.** From $`a f_i w_i=\sum_j c_{ij}u_j`$ divide by $`f_i`$. With multiplicities $`0\le n_i\le k^{1/(2b)}`$ the vectors $`\sum_i n_ic_i/f_i`$ have at most $`\prod f_i\le z^{2t}=k^{t/(4b)}`$ classes modulo the integer lattice, since they lie in a sum of cyclic groups of orders dividing $`f_i`$. The integer parts and the length take at most $`k^{13bm}`$ values. Inputs exceed $`k^{t/(2b)}`$, and $`t=100b^2m`$ gives $`t/(4b)=25bm>13bm`$. Equal length is recorded, so the collision is between two multisets of the same length at most $`k^{1/b}\le h`$. This is exactly where $`h\ge k^{1/b}`$ enters. Lengths fit because $`200b^3Y^2\le k^{1/(2b)}`$.

**Harmonic sums.** The bounds $`30b^2`$ (all rough numbers through $`X`$) and $`Y^{-9/10}`$ (windows of ratio at most $`Y^{20}`$ above $`z`$) follow from unique products and Chebyshev. The sum of $`1/n`$ over assigned lists with $`d\mid n`$ is at most $`U/d`$. In the large smooth part case the stripped factor satisfies $`F<f\le Fz\le z^2`$, as the counting lemma requires.

**Matching step.** Disjoint pairs with integers at most $`Y^5`$ give $`2^m\ge Y^{69}`$ subset totals in a range of size $`2mY^5+1`$. A collision is a nonzero balanced relation of positive mass at most $`2mY^5\le h`$, contradicting uniqueness. Disjointness prevents cancellation.

**Signs, repeats and cancellation on the walk.** Speeds are positive, so all ratios are positive and orientation only swaps numerator and denominator. Vertices may repeat. The proof counts fraction sequences, not paths. For a prime $`p>z`$ let $`A_p`$ be its total exponent in the denominators.

- The first exclusion forces every occurrence of $`p`$ in a denominator to precede its first occurrence in a numerator.
- Hence if $`p`$ is the witness of the second exclusion at $`n_p\ge1`$ steps, each such numerator has exponent at least $`A_p+1`$.
- The reduced numerator then keeps exponent at least $`n_p(A_p+1)-A_p\ge n_p`$. Summing gives at least $`l=32b`$ protected primes, so it exceeds $`z^l=k^4`$.

Dropping either exclusion makes this false (both failures occur in the replay). A rough numerator part equal to one is impossible on surviving edges, since it would force both integers to be at most $`Y^5`$.

**Contradiction.** The logarithm of the upper bound is $`-3Y+O(b\log Y+b^2\log b)`$ against $`-O(b\log Y)`$ for the lower bound. The decimal check at the smallest allowed $`Y`$ for $`b=100,1000,10^5`$ confirms each of these inequalities, taking the Chebyshev constant to be four.

## 2. RELATIONS

- **Rank and minors.** Positivity gives $`1\le r\le s-1`$, so there is always at least one anchor. The span is intersected with the integer lattice, so its maximal minors have gcd one. The minors of the box rows are a common nonzero integer multiple of them, which bounds them by $`r!H^r\le k^bb^{21b}\le X`$.
- **Packing.** The count is at most $`(2(r+1)H)^r/n`$ by disjoint translates within each coset. Zero coordinates are included since the whole box of the tuple is counted.
- **Single active exchange.** Maximality of $`n`$ gives numerator at most the denominator $`a\mid n`$, so the edge weight is exactly $`1/a`$ and WALK yields $`UY^{-1/3}`$.
- **Bézout.** The multipliers have total size at most $`1+2X^2`$, hence coefficients at most $`3X^3\le k^{10b}`$ on active anchors only.
- **Second moment.** Two index choices that share $`i<j`$ indices leave a fresh active position. Exchanging it with $`x`$ replaces $`1/n`$ by $`1/n'\ge1/n`$, where $`n'`$ is a nonzero minor. The new pivot list has $`r`$ speeds and recovers the tuple. This gives $`k^{j-i-1}U/k^{j-i}=U/k`$. The support bound $`200Db^3R`$ is deterministic, so Cauchy–Schwarz applies inside the expectation. The result is $`200b^3U(R^{1-j}+DR/k)=O(b^3U/Y^2)`$ for $`j\ge2`$ and $`D\le k/Y^5`$, over $`O(Y)`$ bands.
- **Order of selections.** The gcd $`d`$ is defined from the anchor list and $`x`$ within a fixed pivot and activity pattern. The upper bounds drop these restrictions, so no circularity arises.
- **Factor ledger.** Pattern count $`4^b`$, list multiplicity $`b^{4r}`$, rough factor $`30b^2`$ and packing $`2(2(b+1)b^{20})^b\le b^{23b}`$ cost at most $`Y^{1/20}`$ in the last step, giving $`Y^{-3/10+1/20}=Y^{-1/4}`$.

## 3. AVOID

With $`N=2k/\lambda`$ each hit arc has length $`\lambda/k`$, so $`kq=\lambda`$ and $`p_k`$ corresponds to $`\lambda=2`$.

- **Kernel.** Degree $`b(J-1)<H`$. The normalized tail is at most $`(\pi/2)^{2b}(2b^{18})^{1-2b}/(2b-1)<b^{-10b}`$. The errors $`\lambda\tau`$ and $`kq_-\tau`$ remain negligible after multiplication by $`e^{b/10}`$.
- **Fourier coefficients.** No $`L^1`$ norm to the power $`b`$ is lost. Each smoothed arc has all coefficients at most its mean $`q`$, so an $`s`$-fold moment differs from $`q^s`$ by at most $`q^s`$ times the number of nonzero box relations. RELATIONS averages exactly this count over $`s`$-subsets.
- **Phases.** A fixed phase multiplies the coefficient at $`c`$ by a unimodular number. The zero relation has no phase, so the estimate is unchanged for every nonzero mode.
- **Truncation.** After multiplying by $`e^\lambda`$ the two errors are at most $`Y^{-1/4}e^{b/5+2/b}`$ and $`(e^{11/10}(1+20/b^2)/10)^b`$. Both tend to zero uniformly on $`1\le\lambda\le b/10`$.
- **Clearance.** At $`\lambda=b/10`$ the radius is $`b/(20k)`$ and $`p>0`$, which gives strict $`L>b/(20k)`$.
- **Choice of order.** If $`b=\lfloor\log\log k/(10000\log\log\log k)\rfloor`$ then $`\log b\le\log\log\log k`$, so $`Y\ge b^{10000b}`$ holds.

## 4. SUMSET

- **Normalization.** The relative bias $`\eta`$ is the one in `THM_W42B_UNIFORM` (character sum divided by $`k`$, all nonzero $`r`$).
- **Constant 4 and half of 8.** With $`g=L/2`$ and $`m=\lfloor M/2\rfloor`$, comparing $`g(m+1)^2`$ with $`(m+1)(1+2n)`$ gives $`n\ge L(m+1)/4-1/2\ge LM/8-1/2`$. This holds at every real time with its own clearance in place of $`L`$.
- **Wraparound.** Sums from $`A+A`$ lie in $`[2,M]`$ and $`V\subset[1,M]`$, so congruence modulo $`M`$ is equality, including at $`M`$ itself. Without the restriction to the half interval the disjointness fails modulo $`M`$ (example $`V=\{1,2,4\}`$, $`M=7`$, $`t=1/3`$).
- **Spectral step.** Fourier inversion gives $`n^2/M\le\eta(n-n^2/M)`$, hence $`n\le\eta M/(1+\eta)`$ and the claim. Only orthogonality is used, so composite $`M`$ and $`\gcd(r,M)>1`$ need no separate treatment. This is the Hoffman ratio bound for an independent set in a Cayley sum graph. The replay confirms every step for all subsets with $`2\le M\le8`$ and for translated and dilated algebraic sets.
- **Rates.** $`k^2\eta^2`$ is $`q`$ for Singer, at most $`2q-3`$ for Bose–Chowla and at most $`3p-5`$ for Ruzsa. Thus $`L=O(k^{-1/2})`$ in all three families, improving the audited exponent $`1/3`$.
- **Range.** The bound is below the trivial value $`1/2`$ only when $`\eta<1/15`$. For Ruzsa sets it is already nontrivial at $`p=1009`$. At the tabulated small moduli it says nothing.

## 5. RESIDUES

- **Canonical lifts.** For Bose–Chowla, $`\theta^j`$ is a scalar iff $`(q+1)\mid j`$. The $`q`$ elements $`\theta+x`$ are pairwise nonproportional and nonscalar, so they fill the $`q`$ nonzero classes. For Ruzsa, $`x\equiv g^x`$ fills the nonzero classes modulo $`p`$. Class zero is empty, so the residue $`0\bmod M`$ never occurs, and $`N\mid M`$ keeps this true under unit dilations and translations by multiples of $`N`$. The cases $`q=2`$ and $`p=3`$ are included.
- **Alternative case.** In units of $`1/N`$ class $`i`$ starts at $`ai`$ and advances by $`v_i(1+1/(2M))/v_0`$. From $`2v_0\ge M+1`$ the advance is at most $`(2M+1)/(M+1)<2`$. The class starting at $`N-2`$ is $`2r`$, distinct from $`0`$ and $`r`$ as $`r`$ is a unit and $`N\ge3`$. Its advance is at most $`1-1/v_0+1/(2M)<1`$. All phases end strictly inside $`(1,N-1)`$.
- **Controls.** The set $`\{2,4,9\}`$ with $`M=9`$ violates only $`2v_0>M`$, and $`\{1,4,6\}`$ with $`M=6`$ violates only $`v_{2r}<v_0`$. The stated time fails for both, although $`L>1/4`$ in each case.
- **Replay.** Canonical lifts were checked for every primitive root at each odd prime $`p\le61`$ and for all prime powers $`q\le32`$. The alternative case applied to 3288 of 11182 dilated translates at small parameters and never failed.

## 6. CUTS

- **Zero residue.** Representatives lie in $`[1,M]`$, so $`0`$ becomes $`M`$. A window reaches $`M`$ only if $`q\mid M`$, and such $`q`$ are excluded. The equivalence between empty windows and reciprocal witnesses is exact.
- **Cell uniformity.** For $`M\sim k^2`$ the second moment gives squared $`\ell^1`$ distance $`(M+dJ)(1/(kJ)+1/k^2)-1=o(1)`$. The first hypothesis is also a special case of the second by the audited `THM_W42B_DENSE`.
- **Transfer.** A frequency resonant for a positive proportion of denominators satisfies $`r/M=a/d+O(1/M)`$ with bounded $`d`$, using $`M\le C_0k^2`$. So only boundedly many frequencies matter for fixed $`\epsilon,\delta,D`$, and the limits are taken as $`k\to\infty`$, then $`T\to\infty`$, then $`\epsilon\to0`$.
- **Common factors.** Denominators $`q`$ need not be coprime to $`M`$ or to each other. All that is used is period at least $`2M/q`$, true whenever $`q\nmid M`$ and false otherwise.
- **Multiplicity.** An ordinary Sidon set can repeat a directed difference modulo $`M`$ twice ($`\{1,2,5,7\}`$ modulo 7). For $`q=2`$ the starts 5 and 7 there share gap length one, so the bound of two starts per gap length is attained. Each cut is charged at most $`2|X_q-1|`$ times.
- **Choice of constants.** The order $`n,\gamma,\delta,T`$ has no circularity. The lower bound $`\gamma\beta/(4C_0)`$ exceeds the upper bound $`\gamma\beta/(25C_0)`$.
- **Dependency.** The argument uses bias only as a hypothesis, so `THM_W48B_SUMSET` is not a logical dependency. The card keeps the edge as metadata. Removing it would be harmless.
- **Finite illustration.** Cuts of Ruzsa sets with no reciprocal witness number 15 of 20, 32 of 110, 28 of 506, 14 of 1806 and 0 of 6806 for $`p=5,11,23,43,83`$. The theorem gives no rate, and these counts are not used in the proof.

## 7. Triple barrier, repaired statement

The hexagon count, the bound $`Hy/w`$ on the third coordinate and the count of $`2(\lceil\cdot\rceil-1)`$ distinct vectors are correct. Two points in the statement need precision.

**Normalization.** Here $`R_3(H)`$ is the mean over triples, as in `THM_W41B_TRIPLES`. The object `OBJ_W37A_SHORT_RELATIONS` is instead a sum over triples at cutoff $`2000(k+1)`$, equal to $`\binom k3R_3(2000(k+1))`$, with threshold $`\binom k3/30`$ in `THM_W37A_SHORT_TRIPLES`. At that cutoff the same proof gives leading constant $`2\cdot\frac34\cdot2000^2=6000000`$ for $`M\sim k^2`$. Hence the mean has liminf at least $`5999998`$, and at least $`8999998`$ for Sidon sets. Both repository tests are therefore obstructed.

**Quantifier.** "The 1/30 test cannot pass" holds in an explicit range. If every speed is at most $`120000(k+1)^2+600(k+1)`$ then the hexagon has more than $`w`$ points for each triple. So each triple has at least two nonzero relations and $`R_3(400(k+1))\ge2>1/30`$. This covers all large $`k`$ when $`M\sim k^2`$.

The Sidon improvement uses $`\mathbb E(M/w)\to3/2`$ from the maximum of three uniform variables. Only the lower bound is needed, so small $`w`$ causes no difficulty, and $`240000\cdot\frac32-2=359998`$.

## 8. Reciprocal barrier and open bridge

The three rows, including $`R_3`$ values $`2068706`$, $`7048797/5`$, $`1811309/2`$, maxima $`3/10`$, $`3/11`$, $`3/10`$, earliest times and all histograms, were reproduced. The recount loops over the coefficient of the largest speed and walks the solution line. The maximum also tests difference denominators. Each row was matched to an independently built algebraic family up to translation and unit dilation.

For the open bridge, the least maximum over all translates and unit dilations is $`2/7`$, $`1/4`$, $`4/17`$, $`1/5`$ for $`q=2,3,4,5`$, always above $`1/(q+2)`$. This is evidence only.

## 9. Objects and prior art

- `OBJ_W48B_WINDOW` is correct, with both invariants verified. `EX_W48B_RECIPROCALS` is correct.
- AVOID strengthens the audited `THM_W43D_POWER` for large $`k`$. It does not replace `THM_W42B_PRODUCT`, whose bound of order $`k^{-1/2}`$ for $`h\ge k`$ is larger. It is consistent with `THM_W42B_COVER`.
- SUMSET supersedes the rate in `THM_W42B_UNIFORM`. CUTS supersedes the positive proportion in `THM_W43D_CUTS` for large $`k`$ at quadratic height.
- [Perarnau and Serra](https://arxiv.org/html/2409.20160v3) ask about Sidon sets in Problem 10. [Bedert](https://arxiv.org/html/2511.16636v1) proves LRC for dissociated sets with a gap much larger than $`1/n`$. Neither hypothesis contains the other: $`\{2,5,7\}`$ is Sidon with $`2+5=7`$, while $`\{2,3,4\}`$ is dissociated with $`2+4=3+3`$. A brief search found no published version of the Wave 48B theorems, which is not a novelty certificate.
