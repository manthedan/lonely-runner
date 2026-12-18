# Including offsets and horizontal dimension one

[Main results and proof index](README.md)

The [conditional pair theorem](README.md#2-result) holds also for any fixed number of affine offsets in each factor and a primitive point on any prescribed integral layer in the primary factor. All horizontal dimensions may be one. We supply the changes to the argument. We use the orthogonality in prime blocks from [the two-column argument](../pair-incidence/ordinary.md#3-free-offsets).

## 1. Observations and test functions

In addition to each horizontal matrix $`C`$ use an integral two-row matrix $`D_0`$ for the offsets and write

```math
b(j,k)=Cj+D_0 k,\qquad
(Pj,N(n b(j,k)t-m),k)
```

for an extended column. Use the same bounded-row condition and eventual exclusion of nonzero bounded kernel vectors, now with $`|Pj|,|k|`$ bounded. All observations use full principal covers of the [extended frame group](../progressions/bases.md#observations). The marked primitive point uses one given layer $`k_0`$. Its integer coordinates are $`(j,-m,k_0)`$ and its mark is still an arbitrary deterministic function of $`j`$.

If $`k_0\ne0`$ take an integral change of layer basis making it $`l e_1`$ with $`l>0`$. Call the corresponding offset required and all others free. For $`k_0=0`$ all offsets are free. At every other factor every offset is free. These changes preserve the presentation hypotheses.

At any level $`m`$ the required offset of the primary factor is determined by the primary linear observation at level $`m l`$, the real point and its original residue at level $`m l`$. Indeed with $`M`$ the linear frame at this higher level and $`c`$ the point index in this frame without the layer entries, the position $`y`$ without its layer has the form $`M c+l W_1`$ in that frame, with $`c`$ read modulo $`m l`$ from the original coordinates. Thus $`(y-Mc)/l`$ determines the old offset modulo $`m M\mathbb Z^{d+1}`$. We may omit that offset from our tests, keeping the larger level.

At every common level $`m_0`$ divisible by $`l`$ the unmarked incidence law for this nonzero layer at fixed real position and admissible old residue has the ordinary Haar linear base and the independent free offsets. To see this fix the linear frame, take the required offset uniform modulo $`m_0 M\mathbb Z^{d+1}`$ and sum over point indices $`c`$ in one class modulo $`m_0`$. The real intensity is then $`m_0^{-(d+1)}\,dy`$ by uniform translation. Primitivity is determined by that class since the layer is $`l e_1`$. This works on every finer cover. For the zero layer the conditioned law is the primitive linear incidence fiber with the same independent free offsets.

By local charts and Fourier approximation in the free offsets, use in each active factor of [the centered test](shifts.md) either a centered test on the linear base without offsets, or one nonconstant Fourier mode in free offsets, with compactly supported continuous coefficient on the base chart. In the primary factor the base test or coefficient may depend also on the real point and old residue. For the zero layer take centering on the usual linear incidence fiber, and for the nonzero layer take it on the whole linear base as just proved. In each nonconstant mode take the matrix of frequency columns to have full column rank and omit all unused offsets. This is possible by a fixed unimodular change of free offset basis using the saturation of the span of the rows of the frequency matrix, as in [the ordinary conditional pair calculation](../joint-moments/prime.md). This change may be made separately for every mode.

## 2. The ordinary prime calculation

We describe the calculation needed both for the ordinary first moment at a marked point and for the narrowed terms in [the torus argument](fiber.md). In the primary nonzero-layer case the linear and free-offset tests are ordinary tests at a given position and residue. For primes $`p\equiv1\bmod m_0`$ the primary point remains primitive, with unchanged residue.
 Thus prime mixing is exactly [the ordinary theorem with offsets](../progressions/bases.md#3-qualitative-mixing-of-one-prime-step). For a zero-layer point and $`d\ge2`$, use [the corresponding incidence calculation](../progressions/incidence.md#3-mixing-a-prime-step-on-the-incidence-fiber), including its offset argument.

When $`d=1`$ and $`k_0=0`$ the linear incidence fiber at a primitive point has just one shear variable, since the stabilizer of the first column in $`\mathrm{SL}_2`$ consists of upper shears, with integral stabilizer surjecting onto every reduction. In determinant-one frames adapted to the point, up to a translation of the source shear, the nonexceptional prime operation is

```math
X\mapsto (X+m_0 a)/p,\quad 0\le a<p
```

modulo $`m_0`$, with uniform $`a`$. Indeed the map between the adapted frames has determinant $`p`$ and fixes the first unit vector, and the line to enlarge is outside that vector with probability $`p/(p+1)`$. There are the indicated $`p`$ lifts of the quotient line. Averaging removes each fixed nonzero shear frequency for large $`p`$.

For an offset Fourier mode of frequency $`v/m_0`$ with $`v`$ in the target dual lattice, a nonzero pairing with the transformed point is a bounded nonzero integer on the compact target chart. The pulled-back dual vector under the vertical stretch therefore lies outside $`p`$ times the source dual. As in the cited offset argument, a given pulled-back frequency must annihilate the chosen prime line, with probability $`O(1/p)`$ also conditionally on excluding the exceptional line. Parseval and Cauchy give squared norm cost $`O(1/p)`$ for the prime mean when at least one frequency column has such a nonzero pairing.

For the remaining nonconstant modes the frequencies use only

```math
\tau_i=\det(y,W_i)/m_0\bmod 1,
```

since the primitive point begins a unimodular basis. These coordinates are jointly uniform given the linear observation and the primitive point, also given all higher linear levels and the other factors.
 The target $`\tau_i`$ equals $`p`$ times the source value since the real stretch has determinant $`p`$. Thus the transformed mode can be written as a bounded coefficient, independent of the primary free offsets, times $`e(p u\cdot\tau)`$ with $`u`$ a fixed nonzero integer tuple. Use a fixed local frame chart to fix $`u`$. This includes giving the exceptional prime line value zero. The functions at different primes are orthogonal on the offset torus under the stated conditioning.

For these modes use the block estimate in [the centered argument](fiber.md#3-centered-prime-differences) directly on the transformed terms. The maximum over partial sums of the terms weighted by $`p^2`$ now has $`L^2`$ norm $`O_F(Q^{5/2}\log(2Q))`$ on $`Q\le p<2Q`$. Indeed each initial interval is a union of at most $`O(\log(2Q))`$ dyadic intervals. At each dyadic length the norm of the maximum is bounded by the square root of the sum of the squared norms over the disjoint intervals, giving $`O_F(Q^{5/2})`$ by orthogonality. This applies on any fixed subcollection. The extra logarithm still gives a summable estimate on dyadic blocks. All other centered modes have the original estimates of [the prime mean calculation](fiber.md#2-conditional-prime-means) and its centered differences.

For clarity the same reasoning proves the [ordinary first-moment identity](../progressions/incidence.md#4-prime-averaging-at-a-marked-incidence) even on the zero layer when $`d=1`$. Its one-point prime averaging estimate uses only a nonzero speed at each tested horizontal index, the principal time levels and the divisibility of the point. It is unchanged here. Apply the calculations above on the incidence fiber. In the block sum there is no factor $`p^2`$ and no sparse pair test. For the exceptional offset modes orthogonality gives an absolute expected sum $`O(\sqrt Q)`$ before multiplication by the source incidence mass $`O(1/Q)`$.
 For all other modes the one-point centered prime terms have the same estimate by conditional independence, and the prime means give $`o(1/p)`$ by the fiber mixing just checked. This proves fiber vanishing and the position and residue identification is unchanged, including the primitive truncation by the $`O(N/p)`$ horizontal count there. In particular the ordinary marked law agrees in scalar and torus models also on this layer.

## 3. Reference and lift estimates

Use the same torus model, now evaluating $`b(j,k)`$ at $`s`$. The coupling with scalar times of very large generators also carries the affine frames by a small left shear, now including a small contribution in each offset. The [mixed formula for raw counts](../level-pairs/README.md#1-statements) includes each fixed layer. In the zero layer the primary truncation in [the reference calculation](reference.md#1-the-model) is unchanged. In a nonzero layer primitivity can be imposed using just the divisors of $`l`$. The test $`h\mid(j,n_3,k_0)`$ is then on a raw count at indices $`(j/h,k_0/h)`$ with its height rescaled. The unmarked conditional pair theorem already allows offsets in all dimensions. For the stricter masks its proof uses in addition [the first-moment argument with affine observations](../polynomial-marks/plane.md), where preimage retention and domination by the winner counts again suffice. The prime shifts in the pair argument affect the gcd masks only at numerators divisible by the indicated prime before or after shifting. Thus the [stricter-mask comparison](reference.md#2-stricter-masks) applies to the full unmarked affine observations.

All compact restrictions can still be imposed on the linear base. A lower bound for its minimum bounds the number of primary incidences by differences at the fixed layer. For the central shortest length use $`C`$ alone in [the compact transport argument](residues.md#1-a-compact-source-suffices), since it is testing the linear base. The packing step on primary incidences uses their differences. The remaining area and central deletion arguments are unchanged for a third row in a fixed layer, as in [the planar comparison](../planar-moments/mixed.md#4-a-marked-triple-comparison).

Take all old levels divisible by $`l`$ when applicable, and the new primes prime to that integer. Then the primary divisibility and lift statements apply with $`(j,k_0)`$ in place of $`j`$. In particular the exceptional set $`(j,k_0)\equiv0\bmod p`$ is empty for the nonzero layer. In [the residue identification](residues.md#3-identifying-the-numerator-residue) use the same test on the numerator, and restrict the additional primitive inclusion-exclusion to divisors of the layer when nonzero. Multiplication of the torus variable by the fixed divisor still changes the primary numerator and scales the height exactly as there. This gives the full position and residue identity.

## 4. Active factors and shifts

Use the centered test expansion of §1. In $`\mathcal R`$ include the horizontal columns of every active factor and exactly its retained free offset columns, omitting the required column when present. The primary point and its old residue are still tested, and the required offset has been removed using §1. Thus in [the lift](lifts.md#4-preserving-compact-exhaustion-when-observations-are-unchanged), whenever $`\mathcal R\subseteq G`$ we still obtain the ordinary prime transform on all the data in the test. The rectangle approximation and choice of the forms $`\alpha`$ in [the shift proof](shifts.md) work with affine linear forms of $`j`$ in place of linear forms. Take the minimum valuation including the constant coefficient. If a nonzero constant survives and all the linear coefficients vanish modulo $`p`$, the exceptional set is empty. The primitivity check on the translated point again uses the fixed layer. If the primary zero layer with $`d=1`$ is the only active factor, with no free offset retained, then $`j\not\equiv0\bmod p`$ implies $`C_0\in G`$ directly from $`b_3=C_0 j`$. So $`B_p`$ is negligible in that case, and the extension of a table on unreachable entries in the shift proof is unnecessary. In every other case one can extend it using a nonzero row in another active factor, a free offset, or a nonzero annihilating horizontal row in dimension at least two.

Write $`(L,0,T)`$ for the transvection row in an active factor, where $`L`$ is horizontal and $`T`$ acts on its retained free offset indices. Use (2) of [the shift proof](shifts.md#3-averaging-the-shift-on-a-triple), with the vertical unit vector in the linear block. In a primary zero layer $`Lj=0\bmod p`$. At a nonzero layer, after the required offset is omitted, there is no such constraint. In all cases at least one row $`(L,0,T)`$ is nonzero modulo $`p`$.

We check that the cancellation of [the incidence shift average](shifts.md#4-cancellation-on-the-incidence-fiber) still holds. Condition on the primary position and fine residue as there. For the primary nonzero layer, the remaining linear and free offset data are just ordinary Haar, even under this conditioning. In the primary zero layer ignore $`j\equiv0\bmod p`$ as before. Then the case $`d=1`$ can never have $`L\ne0\bmod p`$ there.

Suppose first some active $`L`$ is nonzero modulo $`p`$. Consider two distinct shifts. On this factor a centered purely linear test has vanishing correlation uniformly, by the same diagonal orbit calculation or the primary incidence calculation of [the shift proof](shifts.md#4-cancellation-on-the-incidence-fiber). For a nonconstant offset mode we claim vanishing by the dual intersection test. To see this, use the first shifted frame as the reference for the second shift. One may initially take the fine level $`m_0p^4`$ and pass to level $`m_0p^2`$ on the first shift, since frame conjugation loses at most two powers. Its projected law is Haar by left equivariance. In the primary zero layer this is the corresponding incidence-fiber Haar law at the transformed column residue. Indeed the position is fixed, the residue at level $`m_0p^2`$ is determined by the initial finer one, and transitivity holds as in the shift proof. The horizontal residue stays nonzero. Free offsets remain independent uniform in the fine tori given the finer linear data.

In the first shifted old chart write the finer linear orientation change as $`\gamma`$, in the old principal subgroup. Then the second linear lattice, expressed in this chart's linear coordinates, is

```math
\big(I+(a'-a)(m_0/p)\,\gamma e_{d+1}(L,0)\gamma^{-1}\big)
\mathbb Z^{d+1}.
```

As the common free offsets vary they enter both frames by the same physical translations, since the two frames differ by right multiplication by the relative shear, which fixes all layer coordinates.
 Integrating in the common fine offset tori therefore forces equality of physical frequencies. In particular one fixed nonzero first frequency column $`v`$ in integral linear coordinates must belong to the dual lattice of this display. This requires

```math
v^T\gamma e_{d+1}=0\bmod p.
```

In an ordinary factor $`\gamma e_{d+1}`$ is uniform among nonzero vectors modulo $`p`$. On a primary zero layer with $`d\ge2`$ it is uniform outside the span of the actual primitive column in the old chart. Indeed the finer orientation carries the original fine column to the old chart column. Modulo $`p`$ the original column is independent of the vertical unit by the nonzero horizontal residue. The stabilizer of one vector is transitive on the vectors off its line in dimension at least three and the integral lifting of that stabilizer applies. Thus the required event has probability $`O(1/p)`$ in either case.

Finally suppose all $`L`$ vanish modulo $`p`$. A nonzero $`T`$ is then present in a factor with an offset mode whose frequency matrix $`V`$ has full column rank. Given the old linear data the phase from this shift at parameter $`a`$ is

```math
e(a\,(\gamma e_{d+1})^T V T^T/p).
```

For large $`p`$, $`V T^T`$ is nonzero modulo $`p`$. Except for the primary zero layer with $`d=1`$, the phase numerator at $`a=1`$ has maximum atom $`O(1/p)`$ by the same orientation distributions. The factors are independent over the given primary residue and position, so if any such term is present the total phase numerator is zero with probability $`O(1/p)`$. In the exceptional case in dimension two the orientation vector runs uniformly on an affine line missing zero. Indeed its determinant with the prescribed primitive column is fixed and nonzero modulo $`p`$, and the stabilizer acts transitively there. Thus a nonzero linear functional of this vector is uniform or constant nonzero. If this is the only shifted factor, the probability of zero is still $`O(1/p)`$. Averaging over $`a`$ proves cancellation in this last case.

These bounds on compact chart modes imply the required vanishing of the shift average, uniformly over the finitely parametrized rows at each prime, with the same position exhaustion as before. The realization of the shifts on triples and compact transport are unchanged, since the real shear in every inspected free offset uses an integral evaluation on its column in $`\mathcal R`$. Hence [the centered calculation](fiber.md) proves the theorem in the torus model with the present observations, using the prime-block modification of §2 when needed.

## 5. Returning to scalar time

The argument of [the chart transfer](transfer.md) also applies to affine frames. At each original candidate frame column prescribe its layer vector $`k`$ by its position in the full extended frame, either zero or a fixed unit vector. The top two equations in (1) of that chapter now use $`C j+D_0 k`$. All Cramer numerators remain $`O(K)`$ since the physical columns are bounded on the chart. The physical determinant equals the linear block determinant because of the prescribed layer entries. In the separated Fourier expansion the fixed shift $`D_0k`$ contributes only a phase independent of the three labels. The marker equation uses its extended column and primitivity in the full module. The comparison of ordinary marked laws uses §2, while the unmarked pair identity already allows all affine observations. This completes the proof.
