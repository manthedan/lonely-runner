# An outside list with no prescribed structure

[Main results and proof index](README.md)

## 1. Conditional first moment

Use the [mixed system](companions.md#1-the-system-and-conclusion), initially without the extra shifted grids. The weight or family of weights $`\Omega`$ on $`Gt\bmod 1`$ is optional, subject to condition (1) there when used. As in [the relative incidence theorem](relative.md#1-relative-first-moments), write $`Z`$ for all ordinary data and $`\mathcal B`$ for the designated linear grids with all their marks. Let $`Z_0`$ be obtained from $`Z`$ by omitting the designated factors having **no offsets**. In particular when a designated grid also has offsets we retain its ordinary data in $`Z_0`$.

Take any list $`W`$ of at most $`N`$ distinct positive integers. As in [the outside first moment](../grid-remainder/moment.md#1-setup), elect the least speed at each center, either within $`W`$ or in a fixed containing list. Test only elected centers, taking any deterministic intervals

```math
N(vt-n)\in I_v\subseteq[-K,K]\qquad(v\in W)
```

for fixed $`K>0`$. The election is made before these interval restrictions. Let $`X_N`$ be the count. For each designated step $`g`$ assume

```math
\#\{v\in W:v\le CNg,\ g/\gcd(g,v)\le C\}=o_C(N)
  \qquad(C>0\text{ fixed}). \tag{1}
```

No analogous hypothesis is needed on any other factor.

**Theorem.** In every joint limit,

```math
\mathbb E[X\mid Z,\mathcal B,\Omega]
  =\mathbb E[X\mid Z_0,\Omega]. \tag{2}
```

Here $`X`$ is the limiting count. In particular any event in the designated grids without offsets is independent, in first moment for $`X`$, of the other ordinary factors and the weights. More explicitly, for a bounded test $`B`$ of those grids with their marks,

```math
\mathbb E[X B\mid Z_0,\Omega]
  =\mathbb E B\ \mathbb E[X\mid Z_0,\Omega].
```

For the proof first pass to fixed compact charts, bounded continuous ordinary weights and products of bounded horizontal marks at finitely many positions. These suffice by approximation, since the distinct-center estimate gives $`\mathbb E X_N^2=O_K(1)`$. Allow a further bounded test $`\Omega_N(Gt)`$ with absolute value at most one, including the constant one. This can incorporate any finite collection of the weight data. We show that all designated factors without offsets integrate out completely, and the linear marks in the other designated factors integrate out conditionally on their ordinary data. These are exactly the conditional laws given $`Z_0,\Omega`$ by [the mixed system](companions.md). This will prove (2). We give the changes to [the unweighted proof](../grid-remainder/moment.md), since the offsets can belong to a marked factor and the additional weights need not mix with $`X`$.

## 2. Structured observations

Work first with bounded-complexity nilsequence marks in the designated grids. Use [the structured observations](companions.md#2-structured-marks) and keep the coefficient data only on the zero layer. In any designated factor these data and the ordinary offsets have independent Haar laws given its linear frame. All these observations including the coefficients are independent of the weight at every fixed level by [the doubled calculation](companions.md#4-the-weight). This works for the whole vector

```math
(\Omega_N(pGt))_p \tag{3}
```

at any finite collection of primes. Pass to a subsequence as necessary for the law of that vector. Its entries may be dependent.

On a common level $`m`$ use primes $`p\equiv1\bmod m`$, with $`H_P`$ the sum of their reciprocals up to $`P`$. Write $`X_{p,N}`$ for the count with intervals $`I_v/p`$ and $`A_{Q/K}`$ for the count of winners at scaled radius $`K/Q`$. For any one-bounded test $`B_N`$, [prime averaging](../progressions/external.md#1-reducing-to-a-conditional-prime-step) gives

```math
\mathbb E X_N B_N
  =\frac1{H_P}\sum_{p\le P}\mathbb E X_{p,N}(t)B_N(pt)
  +O_K(H_P^{-1/2}). \tag{4}
```

This includes the stated individual intervals by [the interval argument](../ray-colors/primes.md#3-applying-the-bound-at-one-hit). All limits at fixed prime cutoffs below take $`N\to\infty`$ first.

Use $`B_N(t)=\Omega_N(Gt)F_N(t)`$, where $`F_N`$ is a bounded continuous test of the ordinary and coefficient observations at level $`m`$. Constants can be added to compact chart tests. For each $`p`$ write

```math
F_N(pt)=D_{p,N}(t)+R_{p,N}(t)
```

where $`D_{p,N}`$ is the conditional prime average at the old level as in [the coefficient lift](../nil-marks/prime.md#2-changing-time-by-a-prime). This is the evaluation of the finite Haar average, a function of the old observations. It uses the same new line for the linear lattice and the offsets of any one factor. The separate coefficient lifts on its linear lattice are independent of the new line and higher-level offsets, conditionally on the old observations. Indeed the finer-level ordinary Haar fiber splits into a uniform refinement of the linear frame and separate uniform offset lifts. The coefficient refinement uses only the old linear frame, by the periods in the cited calculation. Distinct primes have independent lift data conditionally on the old level by CRT. Thus in every fixed block the $`R_{p,N}`$ limit to bounded, conditionally independent centered variables given the old level and (3).

Consequently the remainders, including their weights from (3), have maximal partial sum of fourth norm $`O(\sqrt Q)`$ in upper limit on $`[Q,2Q)`$. Use the fourth moment expansion and the martingale maximal inequality conditionally. Each winning hit in $`A_{Q/K}`$ is tested on an interval of primes, so the block before normalization costs at most twice that maximal norm times $`\|A_{Q/K}\|_{4/3}=O_K(Q^{-3/4})`$, by integrality and the second moment. This is summable over dyadic $`Q`$.

Take a chart test transforming by a nonzero character of a final central coefficient layer at one designated factor, with the ordinary test allowed to use the offsets of that very factor. Conditional on the new lines and ordinary data, averaging over the coefficient lifts gives zero unless the source linear lattice $`L`$ at this factor satisfies

```math
\lambda_1(\operatorname{diag}(1,p)L)\le C_F
```

by [the central Fourier mode calculation](../nil-marks/prime.md#3-a-central-fourier-mode). Its cost against $`X_{p,N}`$ in upper absolute limit is $`O_{F,K}(p^{-2})`$ by [the grid comparison](../grid-remainder/moment.md#2-coincident-centers), which uses exactly (1). Hence these means are summable before division by $`H_P`$, even with the weight. All nonzero modes disappear in (4). Approximate on compact charts by finite Fourier sums and descend through the lower central terms as in [the completion of the mode argument](../nil-marks/prime.md#4-completing-the-first-moment-argument). Thus in the limiting first moment the coefficient data can be integrated out against their Haar fibers given the ordinary observations.

It remains to remove any designated factor with no offsets from ordinary tests. Use products with a centered compact chart function at that factor, meaning a compactly supported continuous function with its Haar mean subtracted. The mean $`D_{p,N}`$ is bounded by the absolute conditional prime average at that one factor, since all other factors' averages are bounded. The compactness argument in [the ordinary first moment](../grid-remainder/moment.md#3-ordinary-and-nilmanifold-data) gives

```math
\limsup_N \mathbb E A_{p/K}|D_{p,N}|=o(1/p).
```

In particular the exceptional short vector cost is $`O_K(\epsilon^2/p)`$ for fixed $`\epsilon>0`$ by the comparison at this same step. Again the extra weight can be dropped in absolute value. The remainders are covered above with trivial coefficient groups. Taking $`P`$ to infinity in (4) proves the required removal. Products suffice by density and the second moment bound.

## 3. Arbitrary horizontal marks

On each compact chart combine proportional columns into a single mark at the primitive representative. Use the [diagonal cyclic approximations and expansion](../grid-remainder/moment.md#4-arbitrary-marks). If all positions are approximations, §2 applies first at any fixed approximation stage and then by the limiting $`L^2`$ Cauchy estimate at the tested columns. We may pass to a common extraction of all fixed stages and the diagonal choice. The second moment bound transfers the Cauchy estimates to the integrals weighted by $`X_N`$.

Fix any term $`b_N`$ with a distinguished residual. It includes the ordinary test and the weight $`\Omega_N(Gt)`$. Its limiting conditional mean given $`Z_0,\Omega`$ is zero. Indeed for any additional finite test of these data, first apply [the mixed system](companions.md) to remove the weight and integrate out all other factors. Any ordinary offsets of the distinguished factor then leave a bounded function of its ordinary linear observations. At fixed levels this integration is over the uniform compact offset fibers. The unweighted cancellation on the distinguished rational line applies with all such ordinary weights by $`L^2`$ approximation. This is the fixed-forms calculation in [the outside first moment](../grid-remainder/moment.md#4-arbitrary-marks). It uses no bound on any uniformity order growing with $`N`$.

To show $`\mathbb E X_N b_N\to0`$ use (4) and the same [sixth moment proof](../ray-colors/primes.md#2-controlling-the-sixth-moment). Here are details of the conditional use. In the distinguished grid at prime $`p`$ omit the old short-vector case of §2 with a bound large enough for the marked primitive columns in the chart. The omission costs $`O_K(p^{-2})`$ against $`X_{p,N}`$ in upper limit, with chart-dependent constant. In the surviving product each marked primitive column in this grid pulls back as a primitive source column divided by $`p`$. Take a fixed tuple of six primes and form the graph of shared rational lines in this grid. At each fixed tuple all ordinary transformed tests are readings on finer-level ordinary observations, and the transformed marks occur at rational columns by [the pullback calculation](relative.md#2-a-centered-product).

If a prime occurring once has an isolated vertex, integrate out the vector (3), all other factors, and the ordinary offsets of the distinguished factor, using the mixed system at the finer levels. Only the ordinary products in the **unweighted** sixth moment are being integrated here, so the first moment being proved is not used. The offsets contribute only bounded ordinary weights on the linear observation, even when tested at all six primes. Now the distinguished residual is isolated on its rational line, and the same unweighted cancellation gives zero. For the remaining graphs the forest estimate costs $`O(Q^{-(l-c)})`$ on a block $`[Q,2Q)`$ with $`l`$ distinct primes in $`c`$ components. Indeed after discarding the bounded factors the new prime lines are uniform and independent conditionally on the old ordinary linear observation alone.

Thus the [maximal sixth norm bound](../ray-colors/primes.md#2-controlling-the-sixth-moment) remains $`O(\sqrt Q)`$ in upper limit. Pair it with $`\|A_{Q/K}\|_{6/5}=O_K(Q^{-5/6})`$ to obtain summable costs. Sending $`P`$ to infinity in (4) proves the required cancellation. Since each such term also has zero conditional mean given $`Z_0,\Omega`$, these replacements preserve both sides of the first moment identity tested against the original chart product. The all-approximations term is settled by §2. This proves (2).

## 4. Shifts of the designated grids

The conclusion (2) is unchanged if we add to the conditioning on the **left** any fixed finite family of observation tests on the designated grids at shifted phases $`g_i t+\phi_{i,N}`$. These include arbitrary horizontal marks and any fixed principal levels. No separation among these phases is required.

Use [the phase classes](../grid-remainder/shifts.md#1-phase-classes), always including the zero class. With principal levels take the representatives of the phases modulo the initial common level, or retain the integer parts modulo all needed levels by extraction. Integer shifts act by the corresponding vertical residue shears. At each step express the tests from equivalent phases at their representative by a rational column substitution and a bounded physical shear with convergent parameter. This works on compact charts exactly as for hit windows there. All approximation costs tend to zero in $`L^2`$ and hence in the first moment test. Take products $`D_N H_N`$, where $`D_N`$ includes the original tests, the zero classes, all ordinary observations and the weight, and $`H_N`$ uses the added nonzero classes. By [the extension to shifted factors](companions.md#5-extra-shifted-grids), $`H_N`$ and $`D_N`$ are asymptotically independent. This holds also when multiplying $`D_N`$ by any bounded continuous test of $`Z_0,\Omega`$ drawn from a fixed finite cylinder. We only need

```math
\mathbb E X_N D_N(H_N-\mathbb E H_N)\to0.
```

For each fixed finite set of primes, after omitting the finitely many exceptions in [the phase comparison](../grid-remainder/shifts.md#2-prime-dilations-of-the-nonzero-classes), the $`H_N(pt)`$ are asymptotically independent of one another and of the entire vector $`D_N(pt)`$. Indeed the additional phases are read at $`\phi_{i,N}/p`$ in their own grids on original time, by the pullback in §3. They satisfy the separation condition of the extension, since a rational dependence with prescribed ratio $`p/q`$ between two nonzero classes at the same step can occur for at most one pair of distinct primes. All entries of $`D_N(pt)`$ use only the original factors on finer levels, their linear marks and (3).

In (4), the transformed tests are now conditionally independent centered variables in the limiting law given that vector. The maximal fourth norm argument of §2 gives the result. This proves the asserted extension, including any common time translation in the added grid tests.
