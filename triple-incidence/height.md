# Removing the central levels

[Main results and proof index](README.md)

Use the presentation and high-pair assumptions of [the theorem](README.md#1-presentations-and-triple-counts). In the notation of [the early cuts](independent.md#3-the-two-early-cuts) let $`\mathcal M`$ be the complement of $`\mathcal D`$ with $`\epsilon\to0`$ sufficiently slowly. When all positions come from **one factor** we may instead take $`\mathcal M`$ to be **all** triples, $`\mathcal D`$ empty. Use either convention throughout this chapter.

For each triple choose a shortest nonzero integral relation

```math
\mathbf a\cdot\mathbf v=0,\qquad
H_0=\|\mathbf a\|_\infty,\qquad
\mathbf v=(v_1,v_2,v_3)^T,
```

breaking ties arbitrarily. At a simultaneous hit write $`\mathbf n=(n_1,n_2,n_3)^T`$ for the numerators. Call the level central when $`\mathbf a\cdot\mathbf n=0`$.

**Claim.** In a fixed common window $`[-R,R]`$, on every fixed compact cutoff, the expected number of independent triples from $`\mathcal M`$ with

```math
H_0\le C N,\qquad \mathbf a\cdot\mathbf n=0
\tag{8}
```

tends to zero for each fixed $`C`$.

## 1. Scores and bounded relations

Use [the two negligible deletions](independent.md#1-ordinary-intensity). All centers are distinct and every pair now satisfies (2) uniformly, so (8) requires all coefficients to be nonzero. We may split by signs whenever positive speeds are needed, reflecting the corresponding numerator and coefficient as well.

Use as score $`S_{\mathbf v}`$ the compact cutoff times the indicator of the required hits and restrictions in (8). At each time the sum over **all triples** is bounded by a fixed constant. Average the scores over integral translates of time to give periodic scores. The conditions of centered hits, distinct centers and the central equation are preserved by these translates. So is the total pointwise cap.

Write $`w=N^2\int S_{\mathbf v}/C_0`$ with $`C_0`$ a sufficiently large fixed constant. Then

```math
0\le w\le 1/H_0. \tag{9}
```

This follows from [the individual estimate](../short-relations/README.md#2-the-contribution-of-a-triple) at parameter $`N/R`$ for $`H_0\le CN`$. Equivalently the central slice has time mass $`O_R(1/(N^2H_0)+1/(N D_*))`$ by the [line calculation](../level-pairs/transfer.md#1-a-measure-for-one-triple), and $`D_*\ge N^{\widehat b-o(1)}`$.

For each fixed bound on $`H_0`$ the limiting contribution is zero. Indeed each central equation forces

```math
\mathbf a\cdot \mathbf z=0,\qquad
\mathbf z=N(t\mathbf v-\mathbf n).
```

Each of the finitely many such hyperplanes is null for the ordinary intensity of independent triples. We can therefore discard all $`H_0`$ below a sufficiently slowly diverging bound.

## 2. Divisors and subpower sizes

We recall the displacement calculation, including how it applies after a change of columns. For each pair, written in the first two positions, put

```math
u_3=\gcd(v_1,v_2)/G,\qquad
R_{12}=H(v_1,v_2)/N,\qquad
d_{12}=\frac{|v_1 n_2-v_2 n_1|}{\gcd(v_1,v_2)}.
```

Analogous notation applies to the other positions. Since $`\mathbf v/G`$ and $`\mathbf n`$ are independent integer vectors perpendicular to the primitive vector $`\mathbf a`$,

```math
\begin{gathered}
(\mathbf v/G)\times\mathbf n=k\mathbf a,\qquad
1\le |k|\le 2R D_* /(NH_0),\\
1\le d_{12}=|k|\,|a_3|/u_3\le 2R R_{12}.
\end{gathered} \tag{10}
```

Here $`u_3\mid a_3`$ by the original equation, since $`v_3/G`$ is coprime to $`u_3`$. For a fixed pair, each positive displacement has probability $`O(R/(N^2R_{12}))`$, by [the displacement bound](../long-paths/reduction.md#3-weights-and-displacements). Together with the pointwise cap and the at most $`2R R_{12}/m`$ possible positive displacements divisible by $`m`$, this gives

```math
\sum_{v_3:\,m\mid a_3/u_3} w
  \ll R^2/m\qquad (m\ge1). \tag{11}
```

Both other pair bounds hold too. The argument allows any bounded scores with the designated pointwise cap supported at different centers on the stated primitive central relations. With $`R=N^{o(1)}`$ the loss on the right is still subpower.

Suppose the remaining weight is $`\gg N^2`$. Either for some fixed $`\lambda>0`$ weight $`\gg N^2`$ has $`H_0\ge N^\lambda`$ on a subsequence, or by taking $`\lambda\downarrow0`$ slowly we can retain weight $`\gg N^2`$ with $`H_0=N^{o(1)}`$. In the latter case use [the subpower part of the central estimate](../joint-moments/triples.md#1-an-upper-bound-at-three-different-centers). To specify all inputs, split each signed list into boundedly many positive lists of size at most $`M=\lfloor N/R\rfloor`$ after reflections. The numbers $`M`$ and $`N`$ are comparable.

* For $`\log H_0\ge(\log M)^{1/2000}`$ use [the unequal-gcd path theorem](../freeze/README.md#1-the-setting), with $`\epsilon=1/2000`$, $`\nu=1/2`$. The labels have polynomial size, the pair heights suffice by (2), and (9) and (11) give the required bounds, including absolute pair loads.
* Below this range use [the three-pair estimate](../rescaled-triples/README.md#1-statement). Hits have radius at most $`1/M`$. The least height in use tends to infinity by §1, the scores are periodic with fixed pointwise caps and (9) holds.

Fixed factors are harmless by rescaling. Both results give $`o(N^2)`$ weight, a contradiction.

## 3. Positive powers on the middle family

We may now assume $`\gg N^2`$ weight has $`N^\lambda\le H_0\le CN`$. If (6) holds uniformly with $`\epsilon=o(1)`$, then for each pair

```math
D_*/H(v_i,v_j)=N^{o(1)}. \tag{12}
```

In particular $`u_i=N^{o(1)}`$ and the two largest absolute speeds agree up to subpower factors. Truncate the displacements from below at $`d_{ij}\ge R_{ij}/\log N`$, for all three positions. The aggregate loss is $`O(N^2/\log N)`$ by the fixed cap and the individual displacement estimate. Equation (10) now gives $`|a_i|=H_0N^{o(1)}`$ for all $`i`$. And (11) is the opposite divisor bound on $`a_i`$ itself with loss $`N^{o(1)}`$. To test $`m\mid a_i`$ use the union over divisors $`u\mid m`$, $`u\le\sup u_i`$, of tests $`m/u\mid a_i/u_i`$.

Thus the [five-prime theorem](../three-omissions/README.md#1-weighted-triples) and [its endpoint displacement estimate](../three-omissions/applications.md#1-at-the-endpoint) exclude this weight. Indeed the theorem applies to the union of the lists after fixed sign choices and a constant change of the size parameter. For any fixed $`\delta>0`$ only $`o(N^2)`$ weight can have $`D_*>N^{\widehat b+\delta}`$ or $`H_0<N^{1-\delta}`$, since $`D_*\ge N^{\widehat b-o(1)}`$. This follows by taking exponents on a converging subsequence of dyadic boxes with weight $`N^{2-o(1)}`$ if an exception persists. Thus we may restrict to

```math
D_*=N^{\widehat b+o(1)},\qquad H_0=N^{1+o(1)}.
\tag{13}
```

At the first pair, $`R_{12}=N^{\widehat b-1+o(1)}`$ and $`d_{12}`$ has a divisor $`|a_3|/u_3=N^{1+o(1)}`$. Only $`o(R_{12})`$ displacements in $`[1,2R R_{12}]`$ can do so by [the short divisor interval estimate](../triple-heights/divisors.md), as in [the endpoint proof](../fourth-stage/displacement.md#1-the-qualitative-endpoint). The complementary divisor on the retained range has exponent $`\widehat b-2>1/2`$. Using again the original absolute cap and per-displacement estimate contradicts the positive fraction of weight.

## 4. Mixing three positions in one factor

When the three positions belong to one factor we now prove the claim on **all** triples. Only the positive-power case remains. We shall force (13) by applying the weighted theorem to a change of the three columns. The final endpoint argument will still be made on the original triples.

Choose an integral $`3`$ by $`3`$ matrix $`U`$ with independent uniform entries in $`[-L,L]`$, $`L=\lceil\log N\rceil`$. Use

```math
\mathbf v'=U\mathbf v,\qquad \mathbf n'=U\mathbf n,\qquad
\mathbf c=\operatorname{adj}(U)^T\mathbf a,\qquad
\mathbf a'=\mathbf c/\gcd(c_1,c_2,c_3).
```

For any original triple the following tests pass with probability $`1-o(1)`$ uniformly. We take $`U`$ nonsingular and require, for all distinct $`i,j`$,

```math
\begin{aligned}
  |v_i'|&=\|\mathbf v\|_\infty N^{o(1)},&
  |a_i'|&=H_0N^{o(1)},\\
  \gcd(v_i',v_j')&=G N^{o(1)}. &&
\end{aligned} \tag{14}
```

For the size tests, normalize $`U`$ by $`L`$ and $`\mathbf v,\mathbf a`$ by their maximum norms. Along each subsequence of converging normalized vectors the limiting matrix has independent continuous uniform entries. The determinant, each relevant row evaluation and each coordinate of the transformed cofactor vector are nonzero polynomials of this matrix. For the latter this follows by completing a nonzero vector to a basis, since each coordinate is a signed determinant with two rows of the matrix. All their zero sets are null. Thus one may require each absolute value after normalization to exceed $`1/L`$ with probability tending to one. The content of $`\mathbf c`$ divides $`|\det U|`$ because $`U^T\mathbf c=(\det U)\mathbf a`$ and $`\mathbf a`$ is primitive. This proves the size assertions.

For the gcd assertion, condition on the first row of the pair giving a nonzero $`m=v_i'/G`$. Each prime power $`p^e\mid m`$ divides $`v_j'/G`$ with probability at most $`p^{-e}+1/(2L+1)`$, by varying one coefficient of the other row corresponding to a unit coordinate of $`\mathbf v/G`$. The same logarithmic sum as in [(5)](independent.md#2-layers-and-high-pairs) gives expected log gcd after division by $`G`$ of size $`o(\log N)`$, uniformly since $`|m|`$ has polynomial size. This gives (14) with a common subpower bound, by Markov's inequality.

Averaging over $`U`$, choose one matrix on which all but $`o(N^2)`$ weight passes, since the total original weight is $`O(N^2)`$ by the cap. Retain only the passing triples. Their transformed speed triples are distinct as ordered triples by invertibility, and the three entries have high pair heights by (14). Split by signs at this point. Each transformed position uses at most $`N^{1+o(1)}`$ labels of polynomial size. Indeed the layer in that position is fixed once $`U`$ is chosen. Its horizontal index ranges in the original lattice in a ball of radius $`O(L)`$, containing $`O(N(L+1)^d)`$ points by the shrinking fundamental cell. This step uses the common factor. The same horizontal count suffices even when the map to speeds in the larger window has collisions.

Keep the actual original score at each transformed triple. Both relations remain exact, on speeds and on numerators, and the transformed test radius is at most $`3LR/N`$. Centers are still distinct. In fact $`\mathbf v',\mathbf n'`$ are independent, so their cross product is nonzero and proportional to $`\mathbf a'`$, which has all coordinates nonzero by (14). Every transformed pair has an absolute pointwise completion cap, since all scores together had that cap. Thus (11) applied in the transformed lists with the enlarged radius gives the opposite divisor estimates with subpower losses. They apply to the transformed coefficients themselves since the three transformed $`u_i'`$ are subpower by (14), as in §3.

The new heights are $`D_*'=D_*N^{o(1)}`$, $`H_0'=H_0N^{o(1)}`$. Multiply the weights by a common $`N^{-o(1)}`$ if needed to have $`w'\le1/H_0'`$ by (9). The union of the transformed lists fits a size parameter $`N'=N^{1+o(1)}`$, increasing it to at least $`N`$. The weighted theorem now applies, with lower coefficient exponent for instance $`\lambda/2`$ and weight $`(N')^{2-o(1)}`$. Hence **on the original scores** we may restrict to (13). Indeed if a fixed violation of either exponent carried $`\gg N^2`$ original weight, one sign choice and then converging dyadic bands would still give $`(N')^{2-o(1)}`$ transformed weight violating the theorem. A slow diagonal restriction gives the desired subpower form.

Return now to the original scores. Each original pair has $`H(v_i,v_j)\ge N^{\widehat b-o(1)}`$ and $`H(v_i,v_j)\le D_*`$. Consequently (13) implies (12) on all three pairs. Apply §3 directly there, with the original fixed radius and absolute cap. This proves the claim also under the one-factor convention.
