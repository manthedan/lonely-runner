# Full congruence labels for the conditional first moment

[Main results and proof index](README.md)

## 1. Conditional counts

We use one presentation and the notation of [Bases §1](bases.md). Write $`q=(j,n,k)`$ for a column of coefficients in a chosen frame. The observation retains the lattice and all congruences.

Fix a denominator $`b_0\ge1`$. Let $`S_N`$ be arbitrary indices $`(j,k)`$ with $`j\in b_0^{-1}\mathbb Z^d`$, $`k\in b_0^{-1}\mathbb Z^r`$, $`|B j|,|k|\le C`$, and $`a B j+h^T k`$ nonzero and integral. If $`d=1`$ assume $`k\ne0`$ throughout. At each relevant layer take a weak limit of the form

```math
\frac1N\sum_{j:(j,k)\in S_N}\delta_{(B j,j)}
\ \Longrightarrow\ f_k(x,u)\,dx\,du
  \quad\text{on }\mathbb R^d\times\mathbb A_f^d.
\tag{1}
```

The second coordinate records the original rational coefficients at the finite primes. The density lies in $`[0,1]`$ and vanishes off the fixed bounds and denominators, by Riemann sums on fixed residue classes in the shrinking mesh. For example, the mass of one residue class modulo $`m\mathbb Z^d`$ inside $`b_0^{-1}\mathbb Z^d`$ per unit real volume tends to $`m^{-d}`$, exactly its finite-prime measure.

**Formula.** Let $`X`$ be the raw number of hits on the indicated indices at radius $`1/N`$, with each selected sign counted. In any joint weak limit with the observation,

```math
\mathbb E[X\mid M,\gamma]=
  \sum_{q=(j,n,k)\in\mathbb Q^{D+r}\setminus\{0\}}
f_k(x,u)\,\mathbf1_{s\in\widehat{\mathbb Z}}\,\mathbf1_{|z|\le1},
  \qquad
Mq=(x,z,k),\quad \gamma q=(u,s,k).
\tag{2}
```

Take absent $`f_k`$ to be zero. Here the indices in the sum refer to the chosen basis, whereas $`u,s`$ use the original coefficient system. The integrality of $`s`$ is necessary because the added vertical integer in the runner test is integral. Only $`q\in b_0^{-1}\mathbb Z^{D+r}`$ can contribute by local invertibility of $`\gamma`$. The whole expression is invariant under change of basis. For a fixed profile there are thus only finitely many relevant points on compact lattice ranges. The proof will also give the formula at finite levels by conditional expectation.

**Uniform integrability.** To see why full point counts may dominate the argument, multiply all columns by $`b_0`$ and enlarge the compact windows correspondingly. It suffices to count all nonzero integral lattice points there in finitely many integral layers. For rectangular windows the expected counts tend to their volumes in the first $`D`$ coordinates, by integrating over the vertical integer for each horizontal index and using the shrinking mesh. In bounded windows zero speeds are eventually excluded by the absence of bounded relations, apart from pure vertical points which escape or are the omitted origin. The limiting Haar counts have these same means by [Siegel's formula](https://arxiv.org/pdf/2310.03459#page=1) for layer zero and uniform translation otherwise. Boundaries have probability zero by the same argument. Thus the full counts converge in law and in first moment and are uniformly integrable. This also justifies passing to limits of the marked incidence integrals below by subsequences. On compact frame sets the sums in bounded windows have a bounded number of terms, and outside an exhaustion the integrals are uniformly small.

## 2. A primitive incidence and its congruence orbit

Take a fixed integral layer $`k_0`$ and a primitive integral point $`u_0`$ of the extended lattice there. For the homogeneous layer require $`d\ge2`$. We use primitive in the full free module, so the gcd includes all coordinates of the layer. Fix a full level $`m`$ and one admissible residue $`\eta`$ of the point in original coordinates modulo $`m`$. For every fixed real position $`(x,z,k_0)`$ other than the origin, the unmarked incidence law has the uniform invariant probability on the fiber with these data. This is by unfolding the sum on primitive points, or by invariance and transitivity as detailed below. The position measure is a constant multiple of $`dx\,dz`$. Indeed the real group is transitive on the nonzero positions when $`k_0=0`$, and on the entire fixed layer when $`k_0\ne0`$, preserving Lebesgue measure. For nonzero layers full point intensity follows also by uniform translation on the torus. All these claims apply on compact position and lattice sets, where incidence counts are bounded, and extend by exhaustion.

For $`k_0=0`$ a canonical integer representative is $`(e_D,0)`$. For $`k_0\ne0`$ an integral layer basis change permits $`k_0=l e_1`$ with $`l>0`$. A canonical representative has linear component $`e_1\in\mathbb Z^D`$, fixed by $`J_p=\operatorname{diag}(1,\ldots,1,p)`$, and layer $`k_0`$. The group $`\Gamma`$ acts transitively on all primitive representatives at either layer. For the latter case, the linear component is primitive modulo $`l`$, so first prescribe it modulo $`l`$ by a linear matrix and then add multiples of $`l`$.

The stabilizer of the canonical vector in $`\Gamma`$ surjects onto its stabilizer modulo $`m`$. For $`k_0=0`$ this follows from the block form and elementary matrices. In the other case, in addition to the unrestricted offset columns, the condition is $`A e_1+l Y_1=e_1`$. Given a solution modulo $`m`$, lift $`A`$ to determinant one modulo $`lm`$ with prescribed first column $`e_1-lY_1`$ there. At primes dividing $`l`$ this column is primitive and agrees with the prescribed one at the old level. Complete it while preserving the other columns at the old level, correcting the determinant by a unit congruent to one at that level. At primes outside $`l`$ the original solution suffices. Lift the resulting special linear matrix integrally, and then set $`Y_1=(e_1-Ae_1)/l`$. This proves the assertion. Consequently fixing $`\eta`$ gives a single homogeneous fiber. In coordinates carrying the canonical vector to the prescribed real point its model is $`H/(H\cap\Gamma(m))`$, where $`H`$ is the real stabilizer of the canonical vector, with the orientation at the canonical vector fixed as a reference. The choice of the reference uses an integral basis change as above.

Indeed two orientations giving the same old point residue differ by a stabilizer element modulo $`m`$ after passage to canonical coordinates. Correct by the integral stabilizer lift to leave an element of the principal kernel. The same argument shows transitivity on higher primitive lifts of a given point residue. The incidence probabilities just used are disintegrations of Haar measure summed over the designated primitive points, normalized on the fibers. For example the position intensity in the homogeneous layer before prescribing residues is $`1/\zeta(D)`$ by the [primitive Siegel formula](https://arxiv.org/pdf/2310.03459#page=2).

At an additional prime $`p\nmid m`$ the distinguished vector $`w=N e_D`$ modulo $`p`$ is uniform nonzero in the linear lattice conditional on the real observations and old levels. This remains so when summing the unmarked incidences since the chosen point and its old residue are data at the old level. Distinct new primes are independent.

## 3. Mixing a prime step on the incidence fiber

Take primes $`p\equiv1\pmod m`$, also $`p\equiv1\pmod l`$ in the nonzero-layer case, using $`p\equiv1\pmod{lm}`$ there. Their reciprocals have divergent sum by Dirichlet's theorem. Under multiplication of time by $`p`$, the new linear lattice is $`J_p(L+\mathbb Z\widetilde w_p/p)`$ and every offset is multiplied by $`J_p`$ in the resulting torus. The marked point is sent to $`(x,pz,k_0)`$. Old coordinates on the original integral module change by multiplication of the vertical integer by $`p`$, hence old congruences are unchanged. In the homogeneous case discard the exceptional line of $`w_p`$ parallel to the point modulo $`p`$, of conditional probability $`O(p^{-d})`$, where the image point ceases to be primitive. One may give this term value zero. For nonzero layer and $`p\nmid l`$ no exception exists.

For a bounded continuous incidence test $`F`$ supported on compact position and lattice sets, let $`T_p^{\mathrm{inc}}F`$ denote its conditional mean at the transformed lattice and point, over the extra prime. For each fixed target position $`(x,z',k_0)`$ and old residue, its difference from the **target fiber mean** tends to zero in $`L^2`$ of the source fiber at $`(x,z'/p,k_0)`$. We justify this statement next. Equivalently one can use any fixed bounded square-integrable test on the target fiber.

**Nonzero layer.** After using the canonical vector the stabilizer has coordinates $`A\in\mathrm{SL}_D(\mathbb R)`$ and $`r-1`$ free offset columns, the omitted column forced to be $`(e_1-Ae_1)/l`$. It suffices to prove the assertion on the full principal cover of level $`lm`$ in these coordinates, which covers the indicated quotient. The maps carrying the canonical vector to the source and target may be taken to be translations in the first offset column only, compatible with $`J_p`$. Thus the correspondence in these coordinates is the ordinary one of [Bases §3](bases.md). To check this on full levels choose an oriented basis $`C`$ of $`\mathbb Z^D+\mathbb Z v/p`$ for each line $`v\bmod p`$, with $`C\equiv I\pmod{lm}`$, as follows. Normalize a pivot to one and lift all other entries to multiples of $`lm`$. Replace just the pivot column of $`I`$ by this lift divided by $`p`$. Congruences here and below are local at primes in the indicated modulus. Complete $`C`$ by the first offset column $`(e_1-Ce_1)/l`$ and zero other columns. This column belongs to the enlarged lattice since its coordinates have denominator dividing $`p`$, and modulo $`p`$ its numerator lies in the line of $`v`$, since $`p\nmid l`$. The full map fixes the canonical vector and is identity modulo $`m`$. It represents exactly the desired change of basis. The mixing proof of [Bases §3](bases.md) works on principal covers as well, since the input congruence basis and the new ordered distinct lines still form one orbit. This gives the assertion.

**Homogeneous layer.** Choose real determinant-one linear frames sending $`e_D`$ to the source and target points. Between these frames $`J_p`$ fixes $`e_D`$ and has determinant $`p`$. It is the product of $`D_p=\operatorname{diag}(p^{1/d}I_d,1)`$ and an element of the linear stabilizer on the right. The latter can be absorbed by changing the source variable by a Haar-preserving left translation in the fiber, with the same action on the offsets. It suffices to prove the assertion for $`D_p`$.

Ignore the free offsets first. The stabilizer matrices are

```math
\begin{pmatrix}A&0\\ \xi&1\end{pmatrix},
  \quad A\in\mathrm{SL}_d(\mathbb R),\quad \xi\in\mathbb R^{1\times d},
```

and the fiber above the principal level-$`m`$ base has $`\xi\bmod m\mathbb Z^d`$. Nonexceptional lines project to a uniform line in $`\mathbb F_p^d`$, each with $`p`$ possible lifts. For a projected line choose $`C`$ as before in dimension $`d`$, congruent to the identity modulo $`m`$. Choose an integral row $`\lambda`$ with

```math
C n\in\mathbb Z^d\quad\Longleftrightarrow\quad
\lambda n\equiv0\pmod p\qquad(n\in\mathbb Z^d).
```

The transformed base and shear for the $`p`$ lifts are

```math
A'=p^{1/d} A C,\qquad \xi'=\xi C+(ma/p)\lambda,\quad 0\le a<p.
```

Indeed the rows on the right prescribe all homomorphisms from the cyclic horizontal enlargement quotient to $`p^{-1}\mathbb Z/\mathbb Z`$ while preserving the old level. These are exactly the lifts. For tests independent of the shear, mixing follows from the base proof in [Bases §3](bases.md) in dimension $`d\ge2`$.

For a nonzero Fourier mode $`n`$ in the shear, in a compact target base chart choose $`\delta\in\Gamma_d(m)`$ reducing $`A'`$ to this chart. Averaging over $`a`$ kills the mode unless $`C\delta n`$ is integral. For each fixed source $`A`$ this is eventually impossible since

```math
0<|C\delta n|\le p^{-1/d}\|A^{-1}\|\,O_{\mathrm{chart}}(|n|).
```

This proves the assertion for compact chart tests with finite shear frequencies, then by bounded convergence and density for all tests. The correspondences preserve Haar on the fibers when normalized on the nonexceptional lines, by equivariance for conjugation by $`D_p`$ and transitivity.

Finally the free offset columns do not change the conclusion. Use the Fourier argument of [Bases §3](bases.md), now with pullback $`D_p^T`$. A tuple of nonzero pulled-back target frequencies of bounded original length can have all entries in $`pL^*`$ only if $`L^*`$ contains a nonzero vector of norm $`O(p^{1/d-1})`$. This is eventually impossible at each fixed source lattice. Otherwise annihilating the chosen line has probability $`O(1/p)`$ even after excluding the one exceptional line. For a principal congruence cover the offset tori have periods $`mL`$ and frequencies in $`m^{-1}L^*`$, so apply the same argument after multiplying frequencies by $`m`$, a fixed factor. The argument works on individual base charts and proves the incidence-fiber assertion.

## 4. Prime averaging at a marked incidence

In a fixed integral layer $`k_0`$, multiply the primitive point incidence measure by arbitrary zero-one marks on the **original** horizontal integer column $`j_0`$, unchanged by the vertical integer. Marks may vary with $`N`$. They may be restricted to a fixed bounded real horizontal window. We claim that, conditional on the real position and the residue $`\eta`$ of the point at a fixed level, every limiting marked density is constant on the corresponding fiber.

It suffices to test against bounded continuous compactly supported incidence functions $`F`$ of mean zero on the fiber over each position and old residue. Indeed fiber means of continuous compact tests are continuous in local frame charts by translation continuity and dominated convergence. Subtracting such a mean leaves a bounded test which may not have compact lattice support. One can either use this bounded test directly in the argument below, or approximate on compact lattice sets and then subtract the corresponding fiber averages. All relevant point counts in a fixed bounded window are uniformly integrable by the first-moment convergence of the full counts, by §1.

Write $`I(F)`$ for the marked primitive incidence integral and $`I_p(F)`$ for the analogous integral at the original time but with $`F`$ evaluated on the transformed data at $`pt`$, with the transformed point $`J_p u_0`$ and zero contribution if that point ceases to be primitive. Only $`|z|\le K/p`$ matters for a fixed bound $`K`$ on the test's target height. For the indicated primes up to a cutoff $`P`$, with $`H_P`$ their reciprocal sum, one has

```math
\left| I(F)-\frac1{H_P}\sum_{p\le P} I_p(F)\right|
  \ll_F H_P^{-1/2}. \tag{3}
```

Here the bound is uniform for sufficiently large $`N`$ with $`m\mid T_N`$. To see this fix an original horizontal index $`j_0`$ and put $`v_0=a B j_0+h^T k_0`$. The zero index in the zero layer contributes nothing in bounded windows eventually, and otherwise $`v_0\ne0`$. Under $`t\mapsto pt\bmod T_N`$ the target vertical integer is $`p`$ times the former integer, up to a multiple of $`T_Nv_0`$. For a target integer $`n\bmod T_N|v_0|`$ there is one source if $`p\nmid T_N v_0`$, and $`p\mathbf1_{p\mid n}`$ otherwise. Every preimage of a primitive target is primitive since any common divisor of the original coordinates divides $`v_0`$ as well. Old residues and marks are preserved. Integrating in target height at most $`K`$ therefore gives a discrepancy bounded by the mean absolute value of

```math
H_P^{-1}\sum_{p\le P,\ p\mid T_Nv_0}
(\mathbf1_{p\mid n}-1/p)
```

over **all** target integers modulo $`T_N|v_0|`$, times the sup norm and the total window weight. The factor $`1/p`$ in the pushforward comes from the change in height. We have dropped the restriction to primitive targets after taking the absolute value. By the Chinese remainder theorem and Cauchy–Schwarz the mean absolute value is at most $`H_P^{-1/2}`$. Each index has weight $`O_F(1/N)`$ before this discrepancy and there are $`O_F(N)`$ indices. This proves (3).

For fixed $`p`$ replace each transformed test by its conditional mean $`T_p^{\mathrm{inc}}F`$ on the old observations and the original point. In the absolute integral of the latter we may drop the marks. The upper limit as $`N\to\infty`$ is bounded by the unmarked Haar incidence integral of the absolute value. Indeed the finite-level transformations are continuous in local lattice frames with the specified residues, and point counts in bounded windows are uniformly integrable. By Section 3 and $`z'=pz`$ this last integral is $`o(1/p)`$, by bounded convergence over the compact target positions. This argument also applies to a bounded continuous fiber mean of compact position support.

For the centered differences sum over a dyadic prime block $`Q\le p<2Q`$, allowing partial blocks. At each original point take the absolute value of the sum of the differences and then discard the original mark. Only the window $`|z|\le K/Q`$ contributes. For fixed $`Q`$ the resulting unmarked integral passes to the joint Haar limit as before. Conditional on all old observations and this point, the differences are centered independent bounded variables because the extra labels are independent. Their summed absolute first moment is $`O_F(\sqrt Q)`$ by the second moment. The unmarked incidence mass of the window is $`O_F(1/Q)`$. Thus the upper limits cost $`O_F(Q^{-1/2})`$ per dyadic block, summable. Apply (3) first at each fixed prime cutoff and then let it tend to infinity. This proves the claimed conditional constancy. In particular no step assumes that all labels are individually prime to many primes.

## 5. Identification of the density

Decompose a rational point in the selected sum uniquely as $`c`$ times a primitive integral point, where $`c>0`$ is rational with denominator dividing $`b_0`$. In each fixed compact lattice and position range only finitely many $`c`$ occur. For fixed $`c,k_0`$ the mark at a primitive original point $`(j_0,n_0,k_0)`$ is

```math
\mathbf1_{S_N}(c j_0,c k_0)\,\mathbf1_{c n_0\in\mathbb Z}.
```

The second condition is an old congruence condition once the level contains the denominator of $`c`$. The first is a mark of Section 4. Its limiting density, conditional on the entire observation and this primitive point, is $`f_{c k_0}(c x,c u)`$, where $`x`$ is the real horizontal position of the primitive point and $`u`$ its original finite-prime horizontal coordinates. We give details of this last identification.

First forget the lattice while retaining the real point and the residue of the original column modulo a fixed integer $`m`$. At an original $`j_0`$ the vertical integers in one period of length $`T_N`$ are uniform modulo $`T_N|v_0|`$ when integrating in height, with total density $`dz/N`$. Thus residues modulo every fixed modulus are uniform for sufficiently large $`N`$. The horizontal Riemann sum with the mark tends to

```math
f_{c k_0}(c x,c u)\,dx\,du\qquad (u\in\widehat{\mathbb Z}^d).
```

Indeed restrict (1) first to the finite-prime condition that the original horizontal column belongs to $`c\widehat{\mathbb Z}^d`$, exactly equivalent to divisibility by $`c`$ on rational columns with bounded denominator. Then change variables by $`c`$ simultaneously in real and finite coordinates. The Jacobians cancel. These comparisons hold after any further fixed residue restriction.

Primitivity can be imposed by finite congruence restrictions with a vanishing tail. For $`k_0\ne0`$ only its prime divisors matter. Otherwise, for each prime $`p`$ the number of nonzero $`j_0\in p\mathbb Z^d`$ in a fixed horizontal window is $`O(N/p)`$, uniformly. In fact count the nonzero lattice vectors in a ball of radius $`C/p`$. If any exist, an integral multiple of a shortest vector has length between $`3C/p`$ and $`4C/p`$. Translate the small ball by its first $`p`$ multiples to obtain disjoint copies inside a fixed larger ball containing $`O(N)`$ lattice points. When $`p\mid j_0`$ we have $`p\mid v_0`$, and hence the vertical integer is divisible by $`p`$ with probability $`1/p`$. The total omitted cost from primes $`p>P`$ is $`O(\sum_{p>P}p^{-2})`$. The same tail is immediate under the limiting residue measures.

It follows that the marked position and residue marginal equals the unmarked one weighted by the conditional average of the stated density given these data. Section 4 lifts this identity to the **whole lattice observation at that level**. Indeed the unmarked higher residue of the primitive column, conditional on the old orientation and given point, is uniform among all primitive lifts of its old residue with the fixed layer. This follows by the same orbit and stabilizer lifting as in Section 2, or by the transitive action of the principal kernel on those lifts. Thus its conditional average depends only on the old point residue and position. Let the congruence levels exhaust all integers. This proves the asserted density, including the condition on $`c n_0`$. Summing the primitive decompositions gives (2). Truncation to compact lattice ranges and then exhaustion is legitimate by domination by the full counts in the $`b_0^{-1}`$-scaled lattice, with first moments converging by Riemann sums and the Haar point intensity.

## 6. Other independent observation factors

Equation (2) persists when we condition also on any number of the other noncomparable observations of [Bases §2](bases.md). For finitely many at fixed levels take $`m`$ a common multiple and use the same time period. In §4 allow $`F`$ to depend on all those observations, subtracting the mean over the product of the incidence fiber with the other observations. Indeed the unmarked product law follows from joint Haar convergence and uniform integrability. At each prime the additional lines are independent over the old information. The operator of §3 on this larger fiber is the product of the original operator with the operators of [Bases §3](bases.md). These converge to the mean on every fixed target fiber by approximation with finite sums of products and contraction. The centered dyadic bound is unchanged since the incidence still has mass $`O_F(1/Q)`$ on the source window. The identification in §5 uses the same marginal and thus holds on this larger observation too.

One may likewise add any fixed number of further offsets in the same class satisfying the hypotheses, padding the original layer vectors by zeros. Take conditional expectations on increasing finite systems to include countably many factors, levels and offsets.
