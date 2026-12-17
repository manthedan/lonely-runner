# A sparse winner count times a marked progression count

[Results and proof index](README.md)

## The mixed identity

Take $`N\to\infty`$ and $`W=W_N`$ a set of at most $`N`$ distinct positive integer speeds. Assume **progression sparsity**. For each fixed rank and $`C`$, uniformly over generalized arithmetic progressions of that rank and volume at most $`CN`$, the intersection with $`W`$ has size $`o(N)`$. Volume means the product of the side lengths. At a center $`m/v`$, $`v\in W`$, keep the speed if it is the least one having that center in a fixed containing list, which may be $`W`$ itself. Write $`R_v(m)`$ for this winner indicator. Selections of sublists always keep these original indicators.

For a bounded interval $`I`$ count the winners with $`N(vt-m)\in I`$, denoting the count by $`A=A_1`$. More generally $`A_p`$ uses $`pN(vt-m)\in I`$. Let

```math
\omega_v=\frac1v\sum_{m\bmod v}R_v(m),\qquad
M=\lim_N\frac{|I|}N\sum_{v\in W}\omega_v.
```

Pass to a subsequence for this limit. Each $`A_p`$ has limiting mean $`M/p`$. Use a common uniform time modulo an integer $`T_N`$ divisible by every fixed positive integer eventually. This gives the same count laws as a period of one and permits us to retain congruences in the observations below.

Use the product $`Z`$ of lattice observations from [Bases §§1–2](../progressions/bases.md) with the restrictions of [External](../progressions/external.md). In each factor $`B`$ is a shrinking horizontal basis of determinant $`1/N`$, $`a`$ a real linear functional and $`h`$ an offset vector with $`r`$ entries. The form

```math
x=a B j+h^T k,\qquad j\in\mathbb Z^d,\quad k\in\mathbb Z^r
```

takes integer values and has no nonzero relation with $`(B j,k)`$ bounded as $`N\to\infty`$. Different horizontal bases are noncomparable in the sense of Bases (1) on every further subsequence. When $`d=1`$ include only the linear lattice, so $`r=0`$. At $`d\ge2`$ the offsets are allowed. Write $`D_0=d+1`$, with vertical unit vector $`e_{D_0}`$. The linear lattice $`L`$ has basis with columns $`(B_j,Nt a B_j)`$ and $`w=N e_{D_0}`$. Adjoin the offset columns $`Y_j=N t h_j e_{D_0}`$ and an identity matrix in the layer coordinates. The point with original coefficients $`(j,-n,k)`$ has position

```math
(y,k)=(B j,z,k),\qquad z=N(xt-n).
```

The minus sign gives the convention in [Incidence](../progressions/incidence.md) with vertical integer $`-n`$. Retain the full principal levels of the extended basis. Level $`m_0`$ remembers the original coordinates modulo $`m_0`$ and gives offset periods $`m_0 L`$. The unmarked limiting observations have product Haar law. One can take countably many factors, levels and offsets by finite projections, with the assumptions imposed on every finite system.

**Theorem.** On a factor of horizontal dimension $`d\ge2`$, take a marked count $`X`$ as in [Incidence §1, formula (2)](../progressions/incidence.md). Thus we select arbitrary indices $`(j,k)`$ of fixed bounded denominator, with $`(B j,k)`$ bounded and $`x`$ nonzero integral, and count their raw hits with $`|z|\le1`$ and $`n\in\mathbb Z`$. In every joint weak limit,

```math
\boxed{\mathbb E[A X\mid Z]=M\mathbb E[X\mid Z].} \tag{1}
```

This holds for each of finitely many fixed sparse sublists and intervals with its own mean, with no size bound on the speeds. We may retain the designated structural point and test the limiting incidence measure by bounded measurable functions of its position and $`Z`$. In particular one may use a different bounded height band with null boundary for the unmarked intensity. We may also use a bounded observable of the joint membership marks at rational multiples of **one** observed primitive point, in bounded windows with fixed denominators. Section 6 explains the selection of such a point.

The proof first controls a product with the **full unmarked** count. It then identifies the marked product by averaging over primes. The claim concerns one structural incidence at a time. It gives no joint independence for marks on several rays.

## 1. Distinct centers and uniform integrability

### Reduction and cross pairs

We may delete labels of total winner mass $`o(1)`$ to obtain

```math
\#\{(v,w)\in W^2:\max(v,w)/\gcd(v,w)\le L_0 N\}
  =o_{L_0}(N^2)
```

for every fixed $`L_0`$. Apply [Scale mass §2](../scale-mass/) to $`W`$ with its internal winners. Sparsity excludes a positive proportion in a short grid, and a winner inherited from any containing list is also an internal winner. Thus the deleted mass is negligible for either convention. In any fixed finite collection of bounded error windows the chance of changing any sparse count tends to zero by the first moment. Keep the original masks on all remaining labels and call the remaining set $`W`$ again.

The same pair bound holds between $`W`$ and **any** list of $`O(N)`$ nonzero integers of bounded absolute multiplicity, using absolute values. To see this, split the other list into boundedly many sets of distinct magnitudes of size at most $`N`$. In the dyadic argument of [Scale mass §1, (5)](../scale-mass/), use separate normalized part sizes $`x_i,y_j`$ for the two sides. At fixed $`i-j`$ the sum of $`\sqrt{x_i y_j}`$ is at most one by Cauchy–Schwarz. The refinement when one part has size below $`\eta N`$ still gains $`\eta^{1/2-1/q}`$ with $`q=5/2`$. Positive cross density at the indicated heights therefore gives a pair of dense dyadic parts with $`\gg N^2`$ edges. By (4) there, $`\gg N`$ labels of $`W`$ have the form $`z_0 r_v/s_v`$ with $`s_v\asymp D_1`$ and $`r_v\ll N/D_1`$ for common parameters $`z_0,D_1`$. In each mutual ratio both $`r_v s_w`$ and $`r_w s_v`$ are $`O(N)`$. This contradicts the reduction. The same dyadic bound (5) also gives the exceptional-prime estimate of Scale mass §3 between the two lists.

In a bounded horizontal box on a fixed integral layer the number of rows is $`O(N)`$ by the shrinking mesh. Two different rows with equal signed value would give a bounded nonzero relation by subtraction. Thus the absolute multiplicity is at most two. We omit the origin throughout. A zero row at $`j=k=0`$ yields no other points in a bounded window for large $`N`$.

### Arithmetic in a pair integral

For $`v\in W`$ and a row $`x\ne0`$ write

```math
g=\gcd(v,|x|),\qquad a_0=v/g,\qquad b_0=x/g,\qquad
D=a_0 n-b_0 m.
```

Use numerators $`m,n`$ in the real lift near time $`t`$. Sum over ordered pairs of hits at **distinct centers**. At fixed bounded scaled error intervals $`I,J`$, the raw integral per pair of labels is $`O_{I,J}(N^{-2})`$ by enlargement to centered windows and the elementary overlap bound in [Coincidence](../progressions/coincidence.md).

For the more precise replacement we use [Scale mass §3, (6)–(7) and the appendix](../scale-mass/). In the integral at distinct centers we may replace the numerator data by two independent Haar integers in $`\widehat{\mathbb Z}`$, assigning weight $`|I||J|/N^2`$ per ordered label pair, with total error $`o(1)`$ after summation. The data allowed are the two gcd marks, fixed congruences and finitely many shifted valuations at fixed primes truncated at the corresponding speed orders. Uniformly bounded functions of these data and deterministic pair weights are allowed, including shifts depending on the pair. This replacement is also used for two sublists of $`W`$.

The following details justify the windows, period and extra tests. In the unit variable $`s=t/T_N`$ the speeds become $`T_N v,T_N|x|`$ with gcd $`T_Ng`$. A negative sign of $`x`$ reflects its numerator and its interval. The common multiplier leaves the reduced entries and all reduced-ratio exclusions unchanged. The overlap kernel as a function of signed separation is trapezoidal, possibly triangular or zero. Its height and total variation are bounded by a constant depending on $`I,J`$ times the shorter of the two standard lengths $`2/(NT_N v),2/(NT_N|x|)`$, and its support lies within a fixed multiple of the longer length from zero. Its integral over signed separation equals the product of the two actual lengths in $`s`$. Use both directions in (6), omitting zero determinant. Multiplication by $`T_N^2v|x|`$ gives the indicated main weight.

Choose $`u_0,z_0`$ with $`a_0z_0-b_0u_0=1`$. At determinant $`D`$ the representatives are

```math
(m,n)=(u_0D+a_0 j',\,z_0D+b_0 j'),\qquad j'\bmod T_Ng.
```

The matrix in $`(D,j')`$ has determinant $`-1`$. For any fixed modulus $`Q`$ we have $`Q\mid T_N`$ eventually. Record $`D\bmod Q`$ together with the small-prime valuations outside the prime divisors of $`Q`$. The sieve error in the prefix estimate (7) increases by at most a constant depending on $`Q`$, since the remaining sieving divisors are coprime to $`Q`$. The representative parameter supplies its full residues. Unimodularity then gives independent model numerators. The total variation comparison and partial summation are uniform over bounded tests, even with label-dependent values of the test.

For a shifted valuation at $`p`$ truncate at precision $`k'`$ first. An error requires a prescribed residue modulo $`p^{k'}`$, of model probability $`p^{-k'}`$. The same integrated upper bound, times the window weight and summed over pairs, holds in upper limit by the fixed-residue estimate. This is an average over determinants. The conditional error at an individual determinant can be large. Let $`k'`$ increase last. All uses keep the set of primes and number of shifts fixed before the $`N`$ limit.

For passage to position limits use regular boxes for domination and continuous position tests as a determining class. Step approximation in scaled error is justified by the interval calculation. Arbitrary deterministic horizontal weights may enter the arithmetic comparison, but passage through a weak empirical limit requires a convergence argument. For example, the union over $`N`$ of the horizontal meshes has full empirical mass and zero Lebesgue measure. Measurable position tests in (1) apply **after** the limiting measures are identified.

### The first moment for translated intervals

[External (1)](../progressions/external.md) gives $`\mathbb E[A_p\mid Z]=M/p`$ in any joint limit for each fixed $`p\ge1`$, including on every selected sublist with its own mean. We detail the extension from centered to arbitrary fixed intervals. It suffices to take a bounded $`I\subset[-K,K]`$ and use $`I/p`$ as needed. With a prime $`l`$ in the averaging argument, the narrow condition is $`lN(vt-m)\in I`$. The preimage multiplicities in External (8) are unchanged and the target length per center is $`|I|/(Nv)`$. Thus the Chinese remainder estimate there is $`O_I(H^{-1/2})`$ for reciprocal prime sum $`H`$.

In a block $`Q\le l<2Q`$, membership for each fixed $`(v,m,t)`$ cuts out an interval of primes. The sum of the centered terms there is bounded by twice the maximum of the absolute prefix sums. Charge this to the centered winner count in $`[-K/Q,K/Q]`$. Its second moment is $`O_K(1/Q)`$ by the distinct-center bound and uniqueness at each center. Since it is integer valued, its $`L^{4/3}`$ norm is $`O_K(Q^{-3/4})`$. The conditional fourth-moment maximal bound of External §1 gives the same summable $`O_K(Q^{-1/4})`$ cost per block. All absolute estimates of External §§1–4 use the enlarged centered windows. In its coincidence bounds take radius parameter $`l/K`$ for $`l\ge K`$, adjusting the other width by the fixed factor. The finitely many early primes have negligible normalized cost. This proves the extension.

### Domination by the unmarked count

Let $`R_{p,N}`$ be the full unmarked count on a fixed integral layer with horizontal position in a bounded box of null boundary and $`|z|\le K/p`$. Its limit $`R_p`$ is an integrable function of $`Z`$ with convergence of means by [Incidence §1](../progressions/incidence.md). At finite $`N`$ use

```math
U_{p,N}=(A_{p,N}R_{p,N})_{\ne}
```

where the subscript restricts the product to distinct centers. The probability of any omitted common hit tends to zero by [Coincidence (1) and its lattice-window application](../progressions/coincidence.md). At any fixed enlarged radius the coincident contribution there still vanishes, since the relevant concentric intervals can be enlarged together by a fixed factor. Thus, on a joint extraction,

```math
U_{p,N}\Longrightarrow A_p R_p,\qquad
  \lim_N\mathbb E U_{p,N}=(M/p)\mathbb E R_p=\mathbb E[A_p R_p].
```

The arithmetic replacement gives the first equality of means. The second uses the conditional first moment just proved, truncating $`R_p`$ and then using monotone convergence. Nonnegativity and convergence of means give uniform integrability of $`U_{p,N}`$.

For a bounded unmarked incidence test $`\Phi`$ in this box, continuous off a null set for the limiting incidence law, the corresponding distinct-center product with the sum of $`|\Phi|`$ therefore has limiting integral

```math
\frac M p\,\mathbb E\sum_{\text{unmarked points}}|\Phi|. \tag{2}
```

Indeed the lattice sum converges locally in frames off its discontinuities and the product is dominated by $`\|\Phi\|_\infty U_{p,N}`$. This works at all fixed additional levels, for sublists and for any fixed enlarged windows with the corresponding means. We will drop marks in absolute estimates and use (2). We need no convergence of the expectation of the raw product at coincident centers.

## 2. Centered incidence tests

Designate a primitive integral point on layer $`k_0`$ of the chosen factor, called the primary factor. Primitivity means that the coordinates $`(j,-n,k_0)`$ together have gcd one. Give the point a mark $`r_N(j)\in[0,1]`$ depending only on its original horizontal column. Test its incidence against a bounded continuous function $`F`$ of the point and finitely many lattice observations at an old common principal level $`m_0`$. The integral $`I_N(F)`$ sums the marked incidences multiplied by $`A`$ at distinct centers. The position support is compact, avoiding the origin for $`k_0=0`$. In a nonzero layer use a unimodular change of offset basis to write $`k_0=l e_1`$, $`l>0`$. Put $`l=1`$ on the zero layer. Use primes $`p\equiv1\pmod{l m_0}`$.

We first show $`I_N(F)\to0`$ whenever $`F`$ is centered on the unmarked fiber at each primary position and old point residue. This fiber has the invariant probability of [Incidence §2](../progressions/incidence.md) on the primary factor and independent Haar laws on the others. Finite sums of products suffice. Expand each other factor into its constant and centered parts. We thus use products with centered tests on all other active factors, requiring the primary test itself to be centered when no other factor is active.

Use continuous compact chart tests, allowing also subtraction of their fiber means or constant means. In a nonzero layer the first offset has only finitely many lifts once the point and linear data are fixed, since $`lY_1`$ is fixed modulo the lattice. Expand in the remaining free offset columns. For the zero layer all offsets are free. A character in a linear base chart has the form

```math
\mathrm e\!\left(m_0^{-1}\sum_j\langle\nu_j,Y_j\rangle\right),
  \qquad \nu_j\in L^*,\qquad \mathrm e(s)=\exp(2\pi i s).
```

The integer coordinates of the frequencies in the local dual basis are fixed. Take an integral basis of their generated subgroup to write the sum as $`\sum_a\langle \nu'_a,Yc_a\rangle`$, with independent covectors and integral combinations of the free columns. A fixed nonzero minor makes the $`\nu'_a`$ independent modulo all sufficiently large primes. The coefficients of the modes depend on linear data and, for the primary factor, the position, old residue and constrained first offset if present. Nonzero modes already have zero fiber mean. These tests suffice by compact exhaustion, local Fourier approximation and (2). Subtracting a fiber mean is legitimate since it is bounded and continuous in local position frames by translation and dominated convergence. Equivalently the limiting marked product measure is dominated by the unmarked measure in (2), and fiber centering is continuous in its $`L^1`$ norm.

At each prime $`p`$ let $`e_i`$ be the minimum $`p`$-adic order in factor $`i`$ of the following integers.

* Include every coefficient of the horizontal row $`a_i B_i`$.
* On the primary factor with $`k_0\ne0`$ include the constrained offset $`h_1`$.
* Include all $`h_i^T c_a`$ of the free offset mode in this factor.

Use order $`+\infty`$ for zero. Write $`e=\min_i e_i`$ over the primary and other active factors. Let $`e_*`$ be the corresponding primary minimum using just the first two bullets. These orders can depend on $`N`$ and the mode. The horizontal rows are nonzero eventually. In the primary factor $`v_p(x)\ge e_*`$, with strict inequality on at most $`O(N/p)+o_p(N)`$ rows of the bounded box. Indeed $`p^{-e_*}x`$ modulo $`p`$ is a nonzero constant or a nonconstant affine form in $`j\bmod p`$, since $`p\nmid l`$. The shrinking basis gives the residue count for each fixed $`p`$. Likewise $`j\equiv0\bmod p`$ costs $`O(N/p^d)+o_p(N)`$ rows. Both estimates concern the entire box and require no equidistribution of selected rows.

In estimates at a fixed finite set of primes one may pass to further subsequences fixing all relevant order comparisons between observation coefficients, normalized residues at the specified finite precision and limiting masses of the sublists used. The sparse sublists themselves may vary with $`N`$. We take the $`N`$ limit first throughout.

## 3. Pairs with large orders of divisibility

Consider the part of $`I_N(F)`$ with $`e_*>e`$ and $`v_p(v)>e`$. We show that its absolute value tends to zero in the iterated limit, taking $`\limsup_N`$ first and then $`p\to\infty`$. Average over the $`p`$ time shifts

```math
t\longmapsto t+\frac{m_0 u}{p^{e+1}}\pmod{T_N},
  \qquad 0\le u<p. \tag{3}
```

The pair persists with the same locations relative to $`t`$ and with integers added to $`m,n`$. Distinctness is unchanged. In the primary linear frame and constrained offset the change is an integral shear congruent to the identity at level $`m_0`$. The primary position, old residue, primitivity and horizontal mark persist. The winner mask at $`v`$ can change only in the $`p`$-part of $`m`$, requiring $`p`$-divisibility before or after translation. The combined model probability is at most $`2/p`$. By §1 the absolute integral cost is $`O_F(1/p)+o_N(1)`$ at each fixed $`p`$.

### Reading the shifted tests at a fixed level

Project first to the tested combinations of offset columns, retaining also the constrained column when needed. For integral $`C`$ the map $`(g,Y)\mapsto(g,YC)`$ carries each extended principal kernel into the corresponding kernel. In this projection the shift is right multiplication of the original extended frame by

```math
S=I+(m_0 u/p)e_{D_0}\alpha,
```

where $`\alpha`$ is the integral row of horizontal and projected offset coefficients divided by $`p^e`$, with zero vertical entry. Here the dimension $`D_0`$ is that of the relevant linear lattice. Both $`pS`$ and $`pS^{-1}`$ are integral. Hence

```math
S^{-1}\Gamma(m_0p^2)S\subseteq\Gamma(m_0).
```

Indeed conjugating the difference from the identity loses at most $`p^2`$ in divisibility. Changing $`\alpha`$ by a multiple of $`p^2`$ also gives the same old-level output. Thus the shifted tests are functions on fixed extra levels even when $`e\to\infty`$. Projection first permits omitted offsets to have smaller orders. In local frames these functions are continuous with the finite orientations retained.

### Cancellation under the shifts

Suppose first that no linear lattice changes, so all horizontal rows are divisible by $`p^{e+1}`$. At least one active free character acquires a nontrivial phase. In that factor the phase has the form $`\mathrm e(u c/p)`$ where

```math
c=\sum_a (p^{-e}h_i^T c_a)\langle\nu'_a,w\rangle\pmod p.
```

At least one coefficient is nonzero modulo $`p`$, so $`c`$ is a nonzero linear functional of $`w\bmod p`$. Conditional on the old observations and the designated unmarked point, the latter is uniform nonzero in $`L/pL`$ by [Incidence §2](../progressions/incidence.md). The largest atom of $`c`$ is $`O(1/p)`$. Changes on other factors add independent phases so the same bound holds for the sum. Averaging over $`u`$ kills every nonzero total phase. This gives a vanishing $`L^1`$ bound for the shifted average in the unmarked incidence law.

If a linear lattice changes, it occurs on another centered factor since $`e_*>e`$. The correlation of its test at two distinct shifts is $`o(1)`$ uniformly as $`p\to\infty`$. To check this one may rebase the first shift to zero by invariance of uniform time in that factor's integral. The linear change for the difference of shifts is

```math
I+\frac{m_0(u'-u)}p e_{D_0}\,(p^{-e}a_i B_i,0).
```

The reduced horizontal row is nonzero modulo $`p`$. For a centered linear test, the joint law of the two outputs is Haar on a single diagonal orbit. This follows by equivariance from the Haar input frame at the extra level. Their intersection has index $`p`$ in each lattice, since integrality requires one nontrivial linear congruence modulo $`p`$. The diagonal-orbit proof of [Bases §3](../progressions/bases.md) gives product convergence along every sequence of these rows and unequal shifts, also on the old finite cover. This yields the stated uniform vanishing.

For a free nonzero mode, integrate the common offsets over periods $`m_0p^2 L`$ with the linear extra-level frame fixed. The two tests differ in their offset inputs by constant translations on the tested combinations. Orthogonality requires the same physical frequencies in each original free column for a nonzero integral. In particular a nonzero old chart frequency $`\nu`$ belongs to both dual lattices. Pairing with the changed basis at a horizontal entry which is a unit after normalization forces $`\langle\nu,w\rangle\equiv0\bmod p`$. The old frequency is fixed given the old linear observation and nonzero modulo $`p`$ for all sufficiently large primes. The condition thus costs $`O(1/p)`$. This reasoning uses the common extra cover of the **original** offsets, even when the tests only involve a projection.

Expand the squared absolute value of the shift average. The other factors have bounded correlations independent of the changing factor in the unmarked limit. The primary incidence window has finite mass and equal shifts cost $`O(1/p)`$. This gives a vanishing $`L^2`$ bound and hence a vanishing $`L^1`$ bound. Finally take the absolute value of the average, discard the primary mark and use (2) for the relevant sublist. This proves the claimed estimate in both cases.

## 4. A determinant condition on the other pairs

Let $`\mathcal P`$ consist of the indicated primes up to $`P`$, omitting any fixed finite prefix, and $`H=\sum_{p\in\mathcal P}1/p`$. We have $`H\to\infty`$ by [Dirichlet's theorem in reciprocal-sum form](https://math.mit.edu/classes/18.785/2021fa/LectureNotes18.pdf#page=7). For each $`p`$ call a sparse label usable if $`e_*=e`$ or $`v_p(v)\le e`$. This depends on $`v`$ alone once the mode is fixed. Write $`I_{\mathrm{use},p}`$ for the corresponding part of $`I_N`$ and $`I_{\mathrm{det},p}`$ for this part with the additional restriction $`p\mid D`$. Then

```math
\limsup_N\frac1H\left|
\sum_{p\in\mathcal P}\big(I_{\mathrm{det},p}(F)-p^{-1}I_{\mathrm{use},p}(F)\big)
\right|\ll_F H^{-1/2}. \tag{4}
```

For each pair take the absolute value of the sum of centered indicators before dropping marks and bounding the test by its norm. In the independent integer model the primitive linear form $`D`$ is Haar, so its divisibility indicators are independent across the fixed primes. The variance of their centered sum over any usable subset is at most $`H`$. Apply §1 with $`O(N^2)`$ pairs of window weight $`O_F(N^{-2})`$. No independence of $`F`$ from the determinant is needed.

### The inverse maps

Discard primary rows with $`v_p(x)>e_*`$ or $`j\equiv0\bmod p`$ from $`I_{\mathrm{det},p}`$ at cost $`O_F(1/p^2)+o_N(1)`$. These rows have proportion $`O(1/p)`$ in upper limit and $`p\mid D`$ has probability $`1/p`$ for each label pair in the same model. On the remaining usable pairs put

```math
\beta=\min(v_p(v),e_*)=v_p(g)\le e.
```

Use the $`p`$ maps

```math
t'=pt+\frac{m_0 u}{p^\beta}\pmod{T_N},\qquad 0\le u<p. \tag{5}
```

For a target pair at $`t'`$ the condition for a common inverse in the narrow windows is

```math
(m,n)\equiv m_0u(v/p^\beta,x/p^\beta)\pmod p.
```

The vector on the right before scaling is a unit multiple of $`(a_0,b_0)`$ modulo $`p`$. Thus a solution exists precisely for $`p\mid D`$, and then $`u`$ is unique. Since $`p m_0\mid T_N`$ eventually, all $`p`$ inverse branches for this $`u`$ have integral source numerators

```math
(m',n')=p^{-1}\big((m,n)-m_0u(v,x)/p^\beta+j'T_N(v,x)\big),
  \qquad 0\le j'<p.
```

Their determinant is $`D/p`$. Each map preserves uniform measure, with branch multiplicity canceled by the Jacobian. The factor $`p`$ below comes from summing shifts. Distinct centers persist in either direction, since the source separations are $`O_F(1/(pN))`$ in the chosen real lift.

Heights are multiplied by $`p`$, the original horizontal indices persist and the point retains its old residue since $`p\equiv1\bmod m_0`$. The additional translation gives an old-level integral shear on the linear, constrained and tested offset columns, by $`\beta\le e`$. Thus the transformed test is precisely that for time $`pt`$ in [Incidence §3](../progressions/incidence.md) and [Bases §3](../progressions/bases.md). Away from $`p`$ the shear and unit scaling preserve primitivity. At $`p`$ use $`j\not\equiv0`$. In particular we have excluded the exceptional line in the homogeneous incidence correspondence.

Let $`I'_p(F)`$ be the source integral over distinct centers with usable sparse winners in $`I/p`$, the same primary mark on the narrow window and the test transformed at $`pt`$. Give value zero on the exceptional line where the transformed primitive point loses primitivity. We claim

```math
\limsup_N H^{-1}\sum_{p\in\mathcal P}
|I_{\mathrm{det},p}(F)-p I'_p(F)|
  \ll_F H^{-1/2}+H^{-1}. \tag{6}
```

Restoring the omitted source rows with that convention costs $`O_F(1/p^2)+o_N(1)`$ after summing the shifts. Their windows cost $`O_F(1/(p^2 N^2))`$ per label pair. It remains to compare the masks.

### The mask discrepancy

The winner indicator $`R_v(m')`$ is a function of $`\gcd(v,m')`$, decreasing under divisibility enlargement of that gcd. Indeed a smaller label sharing the center continues to share it under such an enlargement. Compare $`R_v(m')`$ with $`R_v(pm'+m_0 u v/p^\beta)`$ at a source numerator. The term from period reduction is immaterial. Away from $`p`$ all gcd data agree.

If $`\beta=v_p(v)`$, averaging over the $`p`$ choices of $`u`$ makes the second argument uniform modulo $`p`$ and the first is uniform in the model. A difference requires one argument divisible by $`p`$, costing at most $`2/p`$. If $`\beta<v_p(v)`$ write the second argument as $`p(m'+c)`$ with $`c=m_0u v/p^{\beta+1}`$. Replacing $`R_v(m')`$ by $`R_v(m'+c)`$ costs at most $`2/p`$ for the same reason. The mean absolute difference in the remaining step equals

```math
\Delta_{v,p}=\mathbb E_{m'\bmod v}\big[R_v(m')-R_v(pm')\big]\ge0.
```

This uses monotonicity and uniformity of $`m'+c`$. Section 1 permits the shifted valuations even if $`\beta`$ depends on both labels, as will occur in [Pairs §4](pairs.md).

For $`p\nmid v`$ the difference vanishes. If $`p\mid v`$, multiplication by $`p`$ sends a uniform numerator modulo $`v`$ to a uniform one conditioned to be divisible by $`p`$. Thus

```math
\sum_{p\in\mathcal P}\frac{\Delta_{v,p}}p
  =\mathbb E_{m'\bmod v}\left[
  R_v(m')\sum_{\substack{p\in\mathcal P\\p\mid v}}
(1/p-\mathbf1_{p\mid m'})\right]\le\sqrt H
```

by the Chinese remainder theorem and Cauchy–Schwarz. The narrow pair weight and the sum over $`p`$ shifts give total mask cost at this prime

```math
\ll_F \frac1p\left(\frac1p+\frac1N\sum_{v\in W}\Delta_{v,p}\right)+o_N(1).
```

Sum and normalize by $`H`$ to prove (6).

## 5. Mixing on the source

By §3 the high-divisibility parts omitted in $`I_{\mathrm{use},p}`$ have vanishing reciprocal-weighted average, taking the upper limit in $`N`$ first. By (4) and (6) it therefore suffices to show

```math
\lim_{P\to\infty}\limsup_N H^{-1}
  \left|\sum_{p\in\mathcal P}p I'_p(F)\right|=0. \tag{7}
```

First replace the transformed test by its mean over the extra prime orientations conditional on the old observations and the unmarked point. Call the mean $`T_pF`$. It uses the incidence correspondence on the primary factor and the ordinary prime correspondences elsewhere. Its unmarked absolute incidence integral is $`o(1/p)`$. With another active factor use centered mixing there and independence. Otherwise apply centered incidence mixing at each fixed target position and old residue. These are [Bases §3](../progressions/bases.md) and [Incidence §3](../progressions/incidence.md). The change of variable $`z'=pz`$ supplies $`1/p`$ and bounded convergence applies on the fixed target window. By (2) the narrow sparse count supplies another $`O(1/p)`$, so the contribution to $`p I'_p`$ is $`o(1/p)`$.

For the centered differences consider a dyadic block $`Q\le p<2Q`$, permitting partial blocks. Partition $`W`$ by its binary pattern $`b`$ of usability in this block. At this fixed block extract limiting means $`M_b`$ of each sublist for a common centered sparse interval $`[-K,K]`$ containing $`I`$. Their sum is bounded by $`2K`$. For one unmarked primary point let $`D_p`$ be the transformed test minus $`T_p F`$, setting it to zero at unusable primes of the pattern. In the Haar model these differences are centered, independent and uniformly bounded conditional on the old observations and this point.

At finite $`N`$ fix a sparse center and a primary point of distinct center. The sparse condition $`pN(vt-m)\in I`$ cuts out an interval of primes. The source mark on the primary point is independent of $`p`$. Thus the absolute sum for this pair is at most

```math
2\max_{Q\le R<2Q}
  \left|\sum_{Q\le p\le R}pD_p\right|.
```

This is needed only with the sparse error in $`[-K/Q,K/Q]`$ and with $`|z|\le K/Q`$ on the primary factor, increasing $`K`$ to cover the position support. The conditional $`L^2`$ maximal inequality bounds the norm of the maximum by $`O_F(Q^{3/2})`$ since the sum of squared bounds is $`O_F(Q^3)`$. For fixed $`Q`$ these are tests on the finite additional levels. Apply (2) with the sublist, sum over primary points and use their unmarked intensity. The upper limiting cost per pattern is at most

```math
O_F\big((M_b/Q)Q^{-1}Q^{3/2}\big)=O_F(M_b Q^{-1/2}).
```

Sum the pattern masses first, then sum the convergent dyadic series. Division by $`H`$ proves (7). No estimate on the number of patterns or rate of convergence at growing levels is required.

## 6. Identification and rational multiples

By (7) the mixed marked incidence measure vanishes on all the centered tests of §2. Its position and old residue marginal is $`M`$ times the ordinary marked incidence marginal. Without primitivity this follows from §1 at each fixed congruence precision, including the vertical residue, by comparing with integration over one numerator on the structural side. Indeed this numerator has uniform residues since every fixed modulus divides $`T_N`$ eventually. The structural label weights can vary arbitrarily with $`N`$.

Impose primitivity at finitely many primes first. On a nonzero layer only the prime divisors of $`l`$ matter. On the homogeneous layer, bound the excess over genuine primitivity by the unmarked difference of the count primitive up to a cutoff and the fully primitive count. Both are lattice counts continuous off the boundary in local frames. They are dominated by the full count. Their difference decreases to zero in the limiting incidence law. Formula (2) controls this tail for the mixed measure and [Incidence §1](../progressions/incidence.md) for the ordinary one.

The ordinary marked measure has the unmarked conditional fiber probabilities by [Incidence §§4–6](../progressions/incidence.md). Its proof for indicator marks also covers $`[0,1]`$ marks by uniform step approximation. Fiber centering and equality of marginals up to $`M`$ now identify the entire mixed marked measure. This argument can be made on every subsequence with a limiting marked point process. In a compact frame and position range the point counts are bounded, so the extra marks admit joint extractions there, followed by exhaustion. The coincident hits disappear in probability and the remaining products have the domination of §1. Thus the identified measures compute the products in the joint weak limit.

Finally write each bounded-denominator point uniquely as $`c`$ times a primitive integral point for a positive rational $`c`$ with denominator dividing the fixed one, as in [Incidence §5](../progressions/incidence.md). Vertical integrality of $`cn`$ is a fixed congruence condition. Membership of $`(cj,ck_0)`$ is a mark of the original horizontal column $`j`$ on the fixed layer. Summing these identities gives (1), using monotone convergence for nonnegative counts. A full count on the enlarged integral window after clearing denominators dominates the sum.

For any finite collection of such multiples of a single primitive point, separate the finitely many vertical congruences. Every joint membership pattern is then one horizontal mark, so the same identity holds for its indicator. A monotone class argument gives bounded measurable observables of countably many such marks in the limiting law. To choose one ray, use an indicator depending on the unmarked observation and the designated point, selecting at most one primitive point. The resulting observable may be set to zero when no point is selected. A selection using marks on unrelated rays is outside this argument. Increasing finite systems and conditional expectations give the assertion for all permitted observations and levels. $`\square`$
