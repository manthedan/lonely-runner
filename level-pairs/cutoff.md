# Cutting off a lattice on the numerator levels

[Main results and proof index](README.md)

This chapter treats the rank-two representations of [short relations](collapse.md). We prove that in this situation one may use the level argument **after compact exhaustion**, with no raw escape hypothesis. The point is to retain only those congruence classes on a level plane which permit a compact lattice. This decision admits both changes of primes and motion on the real plane.

## 1. An elementary nondivergence estimate

Here are two forms of the estimate needed below. Use Euclidean norms on real spaces. Let $`\mathcal L`$ be a lattice of fixed rank $`d`$.

* In the real form take injective linear maps $`T_z`$ from the span of the lattice to a Euclidean space of fixed dimension. All but one row are fixed and the last depends affinely on $`z`$ in a closed box in $`\mathbb R^2`$. Use normalized Lebesgue measure on the box. Let $`\lambda_z`$ be the shortest nonzero length in $`T_z\mathcal L`$.
* In the congruence form fix the injective map $`T`$. On $`\mathcal L`$ let $`\phi_z`$ be an additive map into $`\mathbb Q_p`$, affine in $`z\in\mathbb Z_p^2`$. Use Haar probability and the convention $`|p|_p=1/p`$. Here $`\lambda_z`$ is the shortest nonzero length in

```math
T\{j\in\mathcal L:\phi_z(j)\in\mathbb Z_p\}.
```

Only residues to finite precision are needed, since there are finitely many lattice generators.

For every $`a>0`$, if $`\lambda_z\ge a`$ somewhere then

```math
\Pr(\lambda_z<\delta)\ll_a\delta \tag{1}
```

as $`\delta\downarrow0`$. Constants may depend on the dimensions, also on $`p`$ in the second case, and are uniform in the maps, lattice and real box. We include the short flag argument for this version of quantitative nondivergence.

For each nonzero primitive subgroup $`V`$ of $`\mathcal L`$ let $`F_V(z)`$ be its covolume in its own span after applying the map and imposing the constraint, if present. Primitive means the full intersection with its real span. In the real case $`F_V`$ is the Euclidean norm of a fixed number of affine functions, by exterior products. In the congruence case take a basis $`j_i`$ of $`V`$. Then

```math
F_V(z)=\operatorname{covol}(T V)
\max(1,\max_i|\phi_z(j_i)|_p),
```

since the image of $`V`$ modulo $`\mathbb Z_p`$ has exactly the order given by the maximum. In either case on each box $`B`$ of the repeated equal subdivisions in both coordinates, into two parts per coordinate or into $`p`$ residue subballs respectively,

```math
\Pr_B(F_V<t\sup_B F_V)\ll t\qquad (0<t<1). \tag{2}
```

In the real case take a component attaining at least a fixed fraction of the supremum and rescale to a unit square. If its variation is small compared to this value it is bounded away from zero. Otherwise a coefficient is comparable in size to the supremum and the bound follows by slicing. In the congruence case rescale to $`\mathbb Z_p^2`$. For an affine form of maximal norm the constant term either strictly dominates or one variable coefficient attains that norm. In the second case use uniform residues in that variable. A dominating floor of one needs no estimate.

All the suprema on the initial box are at least some $`\rho=\rho(a,d)>0`$ with $`\rho\le1`$, since at the point of length at least $`a`$ one may pack a ball of radius $`a/2`$ in each subgroup quotient in its span. For $`0<\delta<\rho`$ call a point marked for a subposet of these subgroups if there is a chain, possibly empty, with values in $`[\delta,\rho]`$ and with every other element of the subposet comparable to the entire chain having value at least $`\rho`$. We claim that on any subdivision box where every supremum for that subposet is at least $`\rho`$, the unmarked fraction is $`O(\delta/\rho)`$.

Induct on maximum chain length, the empty case being immediate. Take the maximal proper subboxes on which some function has supremum below $`\rho`$. They are disjoint up to null sets and cover every point where some value is below $`\rho`$, by continuity. On such a box choose one witnessing subgroup $`V`$. On its parent all suprema are at least $`\rho`$. Apply induction there to the subposet of groups comparable to $`V`$ other than $`V`$, and (2) there to $`V`$ itself. Outside an exceptional fraction $`O(\delta/\rho)`$ of the parent, hence also of the chosen box up to a fixed factor, the chain for the smaller subposet can be augmented by $`V`$ on the chosen box. This proves the claim by summing. The countable family of subgroups causes no measurability issue.

For the full poset a marked point has $`\lambda_z\ge\delta`$. Otherwise take a shortest vector in the constrained lattice, and the last chain member $`V`$ before the first one whose span contains it. Use the last member if none contains it and the zero subgroup with covolume one if needed. Adjoin the preimage of the vector to $`V`$ and saturate in $`\mathcal L`$. The new subgroup is comparable to the whole chain and has constrained covolume at most $`F_V(z)\lambda_z<\delta`$, by adjoining that vector to the constrained subgroup before saturation. This is impossible even if the new group is a chain member. This proves (1).

## 2. Two cutoffs

Use one layer of the presentation from [the one-selection argument](application.md). Consider any family of $`O(N^2)`$ pairs $`x,y`$ of sparse labels satisfying $`H(x,y)\ge N^{2.70}`$ and having the following representation for the entire layer. Let $`u_j`$ denote its speeds before sign restriction. As in [the rank-two reduction](collapse.md), write

```math
\begin{aligned}
  r(j)&=\sum_i j_i b_i,\qquad r_u=b_0+r(j),\\
  u=u_j&=(x,y)\cdot r_u,\qquad
    \mathbb Z^2\subseteq\Lambda\subseteq\mathbb Q^2,\qquad b_i\in\Lambda
    \quad(0\le i\le d),\\
  [\Lambda:\mathbb Z^2]&=N^{1+o(1)},\qquad
    \|b_0\|+\sum_i L_i\|b_i\|\le N^{o(1)}.
\end{aligned}
```

All subpower bounds are uniform and $`\prod L_i\asymp N`$. The rows and lattice can depend on the pair. Take $`\Lambda`$ generated by the rows and $`\mathbb Z^2`$, so that $`(x,y)`$ pairs integrally with it. This keeps the index lower bound since $`\gg N`$ distinct index rows of norm $`N^{o(1)}`$ use at least $`N^{1-o(1)}`$ cosets. The horizontal norm $`\|Bj\|`$ is uniformly comparable to $`\max_i |j_i|/L_i`$. Each fixed bounded window of linear indices has distinct speeds $`(x,y)\cdot r(j)`$ for large $`N`$.

Take any positive $`u`$ in the bounded window. With $`A=\Lambda/\mathbb Z^2`$ put $`c=\operatorname{ord}_A(r_u)`$, using the class of the row. The primitive relation

```math
\mathbf a=c(-r_u,1)
```

is the unique shortest relation up to sign. Indeed it has height at most $`N^{1+o(1)}`$. Any competing relation of this size must vanish on the rows, since clearing the lattice index otherwise gives a nonzero integral relation on $`x,y`$ of height at most $`N^{2+o(1)}`$. The same applies to nonzero linear speeds of either sign, with $`r(j)`$ in place of $`r_u`$.

At a time with the first two errors $`e'=(e_x,e_y)`$ bounded, define the character

```math
\chi(v)=v\cdot(n_x,n_y)\bmod1\qquad(v\in A).
```

The ordinary cutoff uses the shortest nonzero length $`\lambda`$ of the unimodular lattice of points

```math
(Bj,N((x,y)\cdot r(j)t-m)),\qquad (j,m)\in\mathbb Z^{d+1}.
```

Define the central length

```math
\lambda_C(e',\chi)=
  \min_{\substack{0\ne j\in\mathbb Z^d\\ \chi(r(j))=0}}
\|(Bj,r(j)\cdot e')\|. \tag{3}
```

It is at least $`\lambda`$, since one can use the numerator $`r(j)\cdot(n_x,n_y)`$. For any bounded linear hit whose index has $`\chi(r(j))=0`$, that numerator is forced for large $`N`$, because $`r(j)\cdot e'=N^{o(1)}`$ and other choices change the error by $`N`$. Thus any bounded linear hit with nonzero character has nonzero numerator level for its shortest relation.

On a fixed bounded box of three errors we claim

```math
\lim_{\delta\downarrow0}\limsup_N
\sum_{x,y,u}\Pr\big(\text{three hits},\
\lambda<\delta\le\lambda_C\big)=0. \tag{4}
```

No numerator masks or level exclusions are needed here. To see this take $`0<\eta<1`$ fixed and $`\delta<\eta/4`$ sufficiently small. If there are $`T`$ third hits, differences from one of them give $`T`$ distinct bounded linear lattice points in a ball of fixed radius. These lie in a subspace of dimension at most $`d`$ since otherwise one could form a full independent system using the vector of length below $`\delta`$ and $`d`$ bounded vectors, contradicting unimodularity. Cover the ball in that span by $`O(\eta^{-d})`$ sets of diameter at most $`\eta/2`$. Differences from one point in a most populated set give $`\gg\eta^d T`$ distinct linear points of length at most $`\eta/2`$.

The vector of length below $`\delta`$ has nonzero character, by the central cutoff. For each of the last points take either it or its translate by that vector, choosing nonzero character. Multiplicity is at most two. This gives $`\gg\eta^d T`$ noncentral linear hits with horizontal and vertical norms at most $`\eta`$. There are $`O(\eta^d N)`$ candidate indices for each fixed $`\eta`$ as $`N`$ grows. For each use [the noncentral bound](affine.md#2-a-congruence-on-two-numerators), equation (3) there with trivial congruence, for the two original errors and the third one restricted to $`[-\eta,\eta]`$. Its cost is $`O((\eta+N^{-.35})/N^3)`$. The upper limit of the sum in (4) is therefore $`O(\eta)`$, proving (4).

## 3. A decision on each level

Use the measure and notation $`L=|\mathbf a|_2/N`$ of [the level argument](transfer.md), with the two winner masks and third mask one. Take the actual noncentral hits as there. We compare cutoffs using total mass summed over any such family in the normalization $`N^{-3}\sum\mathcal M_{\mathbf v}`$. All comparisons can be made on each fixed bounded error box.

For $`\ell=\mathbf a\cdot\mathbf n\ne0`$ the real error plane has equation $`\mathbf a\cdot e=-N\ell`$. Parametrize it orthonormally with the foot from the origin at parameter $`z=0`$, using the same axes at all levels of a triple. Put

```math
\lambda_*(\chi,\ell)=\sup_{z\in[-1,1]^2}
\lambda_C(e'(z),\chi).
```

Keep the event $`\lambda_*\ge r`$ for small fixed $`r>0`$. We shall exhaust by sending $`r`$ to zero. The choice is even under $`\ell\mapsto-\ell`$, $`\chi\mapsto-\chi`$.

For a bounded box of errors, only $`|\ell|\ll L`$ occurs, so on the relevant nonzero levels $`L\gg1`$ and $`c\ge N^{1-o(1)}`$. The possible characters given $`\ell`$ satisfy

```math
\chi(r_u)=-\ell/c\bmod1.
```

There are at most $`|A|/c=N^{o(1)}`$ such characters, since any two differ by a character on $`A/\langle r_u\rangle`$. Moreover $`|\ker\chi|\le |A|\gcd(c,\ell)/c=N^{o(1)}`$ since $`|\ell|=N^{o(1)}`$. The bounds hold also under the uniform level congruence law, with moduli including $`|A|`$.

The slice formula (1) in [the level argument](transfer.md#1-a-measure-for-one-triple) holds with the additional restriction $`\lambda_*\ge r`$, by including this event in the congruence probability $`\rho(\ell)`$. Write the resulting probability as $`\rho_r(\ell)`$. In detail, a specified character imposes just linear congruences on the two numerators. Each divisor tuple and specified character still gives a coset or the empty set on the level. The acceptance is periodic along the shifts modulo $`G`$ because $`(x,y)`$ pairs integrally with every element of $`\Lambda`$. Thus summing the line errors over the extra $`N^{o(1)}`$ choices still costs $`o(1)`$ per triple. This reasoning applies with any additional fixed-prime tests used in the level argument.

The same slice calculation for a specified character can use a real restriction by $`\lambda_C<\delta`$ or its complement, $`0<\delta\le1`$. It now integrates over the appropriate part of the section. Indeed only $`j`$ with $`\|Bj\|\le1`$ need be checked. For a fixed character, the rows $`r(j)`$ in its kernel in this window have norm $`N^{o(1)}`$ and denominators dividing $`|\ker\chi|=N^{o(1)}`$. Hence there are at most $`N^{o(1)}`$ of them, and each occurs at most once by distinctness. The restriction is a union of at most this many parallel-sided strips of possibly different directions. The boundary lines split a bounded section into $`N^{o(1)}`$ convex pieces, by adding one line at a time. For a nonnegative Lipschitz test on each piece the line integrals have bounded variation uniformly. Indeed the endpoints of a convex piece on parallel lines are bounded convex and concave functions on the transverse interval, and the test varies at most by a constant times the transverse movement on common segments. Degenerate edges included or omitted can at worst cost an extra bounded jump per piece. Thus the mesh errors remain $`o(1)`$ after summing, as in the proof of (1) there. Continuous tests follow by uniform approximation.

We claim that the $`\lambda_*`$ exhaustion gives exactly the ordinary compact exhaustion, including after arbitrary further restrictions by triple labels. More precisely the total mass of the symmetric difference on bounded boxes tends to zero when both thresholds tend to zero, in upper limit in $`N`$. Here we use the uniform tail statement from [the compact calculation](application.md#1-the-compact-calculation-before-marking) for the ordinary cutoff. For clarity the tail statement needed is

```math
\lim_{a\downarrow0}\ \sup_{0<b<a}\ \limsup_N
\operatorname{mass}\{b\le\lambda<a\}=0. \tag{5}
```

In this formula $`b,a`$ are fixed before the limit in $`N`$. It follows by domination by the full unmarked winner pair times the third count, first on compact sets. The ordinary limiting weighted measure is finite on the bounded box. The thresholds have null boundaries by the ordinary lattice law, or can be approached from above and below. The same argument works on any subsequence by taking the limiting laws as in that calculation.

By (4) we can replace $`\lambda\ge a`$ by $`\lambda_C\ge a`$ with vanishing cost. If $`\lambda_*\ge r`$ at a level and character, the real form of (1) on the lattice of indices in the kernel of the character shows that the fraction of the section parameters in a fixed larger square with $`\lambda_C<b`$ is $`O_r(b)`$. Conversely, if $`\lambda_C\ge a`$ somewhere in a fixed larger square then $`\lambda_*`$ is bounded below in terms of $`a`$ and that square, since the unit square has fixed positive relative area. Take the larger square to cover all parameters in the box and the unit square. The first estimate gives an $`O_r(b)+o(1)`$ cost in the mass calculation, by the restricted slice estimate just proved. Here each section uses its absolute area and the number of relevant nonzero levels is $`O(L)`$.

Thus, given a small $`a`$, for all sufficiently small fixed $`r`$ the event $`\lambda\ge a`$ implies $`\lambda_*\ge r`$. For each such $`r`$ the latter implies $`\lambda\ge b`$ except for a cost tending to zero as $`b\downarrow0`$ in upper limit in $`N`$. Together with (5) this proves the claim, first comparing with threshold $`a`$, then also with arbitrary smaller fixed ordinary thresholds by (5). In particular the change of threshold from $`r`$ to any smaller fixed $`r'`$ has vanishing cost as $`r\downarrow0`$, uniformly in $`r'`$ after taking the upper limit in $`N`$.

## 4. Changing primes with the extra restriction

Fix distinct primes $`p,q`$. Compare the source level $`pj`$ to the target $`qj`$ as in [the prime comparison](transfer.md#changing-the-prime). Couple the uniform level laws by multiplying by $`q/p`$ on all prime parts except $`p,q`$, and use independent solutions there. Congruences may be read in the product of the $`l`$-adic integers over primes $`l`$. Primitivity of the relation gives a particular integral solution times the level plus two free integral basis columns with independent Haar coefficients at each prime. Reduction modulo any required modulus recovers the finite congruence law.

For any fixed $`r>0`$ and $`\gamma>0`$ there exists $`r'>0`$, which can be taken at most $`r`$, such that

```math
\Pr\big(\lambda_{*,\mathrm{source}}\ge r,\
\lambda_{*,\mathrm{target}}<r'\big)\le\gamma. \tag{6}
```

The choice is uniform in all data other than $`r,\gamma,p,q`$ and fixed dimensions. It also applies with the roles reversed, on reducing $`r'`$ further.

To prove this, fix the parts away from $`p,q`$, and any source solution with $`\lambda_*\ge r`$. Fix a point of its real plane with parameters in the unit square and central length at least $`r/2`$. At the prime $`p`$, vary the source solution keeping the other parts and this real point fixed. Use the congruence form of (1) with the lattice of indices already satisfying the other prime constraints. The map into $`\mathbb Q_p`$ is

```math
i\longmapsto r(i)\cdot(n_x,n_y)
```

evaluated on the varying $`p`$-part. The real map is $`i\mapsto(Bi,r(i)\cdot e')`$. Among the source solutions, a fraction $`p^{-2}`$ have all three numerator coordinates divisible by $`p`$, since the level is divisible by $`p`$. Thus we may choose one of these with central length bounded below by a positive constant depending only on $`r,p`$ and dimensions.

Multiply this solution at all primes by $`q/p`$. This gives an integral local solution at every prime of the target level. Any index meeting all target constraints, when multiplied by $`q`$, meets all the previous constraints. Multiply the real point by $`q/p`$ as well. The new central length is bounded below by the old one times $`\min(1,q/p)/q`$, and the real point lies in a parameter square of fixed size. Vary the target solution first at $`p`$, then at $`q`$, using (1) twice. Except for probability at most $`\gamma/2`$ at each step, the new central length still has a uniform positive lower bound, decreased in each use of (1) as necessary. Finally the real form of (1) on a square containing this point and the unit square gives a uniform positive lower bound somewhere in the unit square. This proves (6). In particular a coupling preserving the kernels of the two characters is unnecessary.

## 5. The prime comparison on compact exhaustion

We record precisely the resulting replacement for (3) and (8) of [the level argument](transfer.md#2-averaging-over-comparable-primes). In a family from §2 with $`\min L\to\infty`$ put

```math
D_{\mathbf v,r}(\psi)=\frac1L\sum_{\ell\ne0}
\rho_r(\ell)\psi(\ell/L).
```

Then for each $`s>0`$ and continuous compactly supported $`\psi`$,

```math
\lim_{r\downarrow0}\limsup_N\frac1{N^3}
\sum_{\mathbf v}
|D_{\mathbf v,r}(\psi)-D_{\mathbf v,r}(\psi^{[s]})|=0. \tag{7}
```

The notation is $`\psi^{[s]}(t)=s\psi(st)`$. As there we use the sparse winner masks and the raw third coordinate. We give the changes to the proof, in particular the order of the limits for the exceptional sets.

Work with nonnegative tests. Use the same prime sets, colors, weights and preliminary variance estimate (5) there. It applies to the restricted densities since they are at most one. For each fixed set of primes use (6) above for all pairs, with the same $`\gamma`$ and with common $`r'\le r`$. In the comparison (6) of the level argument use $`\rho_r`$ at the source, $`\rho_{r'}`$ at the target, add $`\gamma`$ to the right side and keep the source cutoff in the expectation charging mask changes. This follows from the very same coupling, since a loss due only to the new restriction is covered by (6) above. The total extra cost after the averaging is $`O_\psi(\gamma)`$ by counting $`j`$ in the test support with the original weights. Use the same changes for the reversed comparison.

For the source loss we have the marginal bound after discarding arbitrarily small mass, with constants independent of all sufficiently small fixed $`r`$ in upper limit in $`N`$. Indeed on the source event $`\lambda_*\ge r`$, §3 allows restriction to an ordinary compact set at arbitrarily small cost, with compact set fixed before the choice of the primes and $`r`$. On that set the number of raw third hits is bounded. Uniform integrability of the enlarged sparse winner pair count permits restriction to a bounded number of sparse winners as well. Each remaining label and numerator can be charged only a bounded number of times. The Cauchy–Schwarz estimate for the discarded part is unchanged, using the unrestricted noncentral second moment of the prime weight on the levels. The passage from the source congruence law to the integral with this cutoff is justified by §3, since only finitely many primes are involved before the limit in $`N`$. Thus (7) of the level argument applies with the same fixed truncation constants.

After removing the target prime weight by the variance estimate, replacing $`r'`$ back by $`r`$ costs $`o(1)`$ as $`r\downarrow0`$ in upper limit in $`N`$, uniformly in the smaller fixed $`r'`$. To see this for the one-dimensional test one can dominate it by the sections of a fixed nonnegative radial bump as in the source estimate. Now use §3 and positivity. The estimates also hold for any of the finitely many rescaled tests used in telescoping.

In detail, for a prescribed discarded mass choose the compact set and the count bound by §3 and the uniform integrability statement. Work at fixed prime range, $`\gamma,r,r'`$ as above and take the upper limit in $`N`$. Next send $`r`$ to zero with $`r'`$ chosen for each $`r`$, and discard the $`O_\psi(\gamma)`$ by sending $`\gamma`$ to zero. Increase the prime range with the count bound fixed, then send the discarded mass to zero, at fixed prime-bin width. The final width limit and the finite telescoping are exactly as in the level argument. This proves (7).

It follows that on compact exhaustion we may use the constant densities of (8) there for this family. More explicitly choose $`r_N\downarrow0`$ sufficiently slowly to realize the exhaustion for the bounded tests under consideration and (7) for a countable dense set of tests and rational dilations. This is possible by §3, (7) and diagonalization. Use the slice formula with $`\rho_{r_N}`$ and put

```math
c_{\mathbf v}=D_{\mathbf v,r_N}(\psi_0)
```

with a fixed nonnegative continuous compactly supported probability density $`\psi_0`$. The argument following (8) there applies without change, since the restricted densities remain even and bounded by one. It gives vanishing mean absolute error for each test with the restricted integral and this constant density. The same is true for any further label restrictions, with the same $`c_{\mathbf v}`$. Only exhaustion of compact sets has been used. In particular no equality with the unrestricted arithmetic mass in the cusp is asserted.
