# Offsets and polynomial observations

[Main results and proof index](README.md)

The theorem of [the linear case](README.md) holds on the full observations of [pair-sparse](../pair-sparse/README.md#1-statement), still with the same assumptions on the sparse list. Horizontal dimensions may be one. We include offsets, coefficient groups from [nilmanifold marks](../nil-marks/coefficients.md) and all principal levels. In the primary factor take one primitive extended column at any fixed layer $`k`$. The mark may depend arbitrarily on its original horizontal index and the layer. In writing the primary speeds as

```math
s_N j+h_N^T k
```

take limits $`s,h`$ of the integral coefficient rows in the profinite integers. The hypothesis replacing (1) is

```math
\sum_{p:s=0\bmod p,\ h^T k=0\bmod p}\frac1p<\infty.
\tag{13}
```

One can partition by layer. At any one chosen line the mark may include countably many tests on rational multiples as before.

## 1. Affine incidence

At zero layer the primitive incidence is unchanged. At $`k\ne0`$ make an integral change of layer coordinates to write $`k=a_0 e_1`$, $`a_0>0`$. Prescribe all original finite coordinates $`(u,l)`$, requiring primitivity of $`(u,l,k)`$. Before this restriction the intensity of the real and finite positions is $`dx\,dz\,du\,dl`$. Indeed at each fixed level $`M`$, retain the linear frame at level $`M a_0`$ and prescribe the original column residues modulo $`M a_0`$. The first offset is determined at level $`M`$ by the position and those residues. Its intensity for each residue class is $`(M a_0)^{-D}dx\,dz`$, $`D=d+1`$, leaving the linear lattice with the full Haar law. These are [the offset and linear fiber calculations](../pair-incidence/fiber.md#4-determining-the-required-offsets). The other offsets, called free, are uniform and independent conditionally on the linear lattice. At zero layer all offsets are free. Use local representatives throughout.

Put $`v_*=su+h^Tk`$ and use the group $`G_P`$ of the [incidence calculation](incidence.md#1-incidence-and-coordinates), omitting also the finitely many primes dividing $`a_0`$ when present. Its complement in the primes has finite reciprocal sum almost surely by (13) and integral Haar in $`u`$. At zero layer the earlier frame choices apply for $`d\ge2`$. For $`d=1`$ use the real matrix with columns $`(x,z),(0,x^{-1})`$ and the finite matrix $`\operatorname{diag}(u_p,u_p^{-1})`$ after removing the finite shear at good primes. In these adapted frames the time operation is still diagonal, and the finite last linear coefficient in the one-dimensional quotient of the stabilizer is exactly one. At nonzero layer the marker is primitive at the varying primes because $`a_0`$ is a unit there. In every factor the finite action is

```math
(u',l',k')\longmapsto
(u',\rho l'+(1-\rho)\tau(s_i u'+h_i^T k'),k').
```

It preserves the disintegration and the affine column by exactly the multiplicity calculation (4) with the indicated speeds and fixed layers. At a rational ratio $`\rho=A/B`$ all operator lifts use finite levels. In fact the new extended module has denominators dividing $`A`$ and contains $`B`$ times the old integral module. It projects onto the full layer lattice. For the last assertion, in the local coordinates the linear orientation is invertible, so for each layer one can arrange integrality of the transformed linear part by adjusting the rational linear coordinates locally, then combine the finitely many congruences by CRT. Thus a change of basis from the source before the real scaling has the form

```math
C_{\mathrm{ext}}=\begin{pmatrix}C&U\\0&I\end{pmatrix}
```

where $`C`$ is the linear module basis. These operations recover the actual observations at each fixed target level. In particular the linear matrix of a target follows from the linear module alone.

In dimension one with zero layer, the lower linear group of [Hecke §2](hecke.md#2-a-torus-of-shears) is trivial. The shear conclusion still holds, because the lower module is $`(B/A)\mathbb Z`$ and a fixed nonzero frequency $`m`$ in it requires $`B\mid m`$, giving a bound $`O_m(1/B)`$. At nonzero layer the full primary linear group is retained and has dimension $`D\ge2`$ for its defining representation, so [Hecke §1](hecke.md#1-the-linear-action) applies without any marked linear column. Other linear factors are unchanged.

## 2. Free offsets

We give the finite distribution details used both for the offsets and for polynomial data below. Work at a fixed old level, with $`A B`$ coprime to that level and $`a_0`$ if present. At any $`p^j\parallel AB`$, remove the finite shear by $`\tau(s_i,h_i^T)`$ on the given factor as in [Incidence §3](incidence.md#3-fixed-horizontal-and-finite-variables). The transformed coordinates at the chosen column in the primary factor have vertical entry zero. Write the resulting finite orientation on each extended source frame as

```math
\begin{pmatrix}\Gamma&T\\0&I\end{pmatrix}.
```

Without a prescribed column $`\Gamma`$ has the uniform special linear law and $`T`$ is uniform independently. In the primary factor condition on mapping the prescribed integral column $`(c,k)`$ to the specified finite coordinates. These laws follow from the product Haar lifts at each prime. Concretely when $`k=a_0 e_1`$ the first column of $`T`$ is determined by $`\Gamma`$ and the prescribed data, leaving $`\Gamma`$ and the other columns unrestricted. When $`k=0`$ choose $`c=e_1`$ and finite coordinates adapted as before. Then $`\Gamma`$ fixes $`e_1`$ and has uniform lower special linear block and independent uniform top row after its first entry. The free columns of $`T`$ are again independent uniform. These choices at distinct new primes are conditionally independent given the old data. They can be made in any fixed old source chart at fixed integral column index. This describes the distribution over the new lifts without selecting a new real chart.

Consider Fourier tests in the free offsets, represented by a matrix $`Y`$ of their coordinates in the linear frame, uniform modulo $`M`$. In a target linear chart their coordinates are $`C^{-1}(Y+U_{\mathrm{free}})`$. The target linear chart depends on the linear module and frame, independently of the real free offset lift. The rational lifts $`U_{\mathrm{free}}`$ are chosen by the finite orientation, also independently of this real lift. Condition on the finer orientation, allowing the latter real coordinates to range uniformly over cells of the finer level divisible by $`MAB`$. Indeed the free offsets consist of real and finite coordinates modulo simultaneous integral changes of lifts. On enlarging the cells one uses the corresponding fixed finite representatives of their residue classes. This is the same averaging as for the shear row.

Thus a source frequency column $`m\ne0`$ for one free offset can pair with a target column $`m'`$ only if $`m=C^{-T}m'`$. In particular $`m`$ is integral on the linear module. For $`p^j\parallel A`$ it must annihilate $`\Gamma^{-1}e_D`$ modulo $`p^j`$. Except at a prescribed homogeneous column this is a uniform primitive vector. At such a column its last $`D-1`$ entries form a uniform primitive vector when $`D-1\ge2`$, and the first entry is independent uniform by the top row. When $`D-1=1`$ the last entry is one and the first entry is still uniform. In the last case, if the first coefficient of $`m`$ is zero, the whole condition just requires $`p^j`$ to divide its other coefficient. In every case the total probability is $`O_m(1/A)`$. For a uniform primitive block of dimension $`n\ge2`$ this follows, as for the shear, by paying at most $`(1-p^{-n})^{-1}`$ beyond the ordinary linear congruence bound. For a uniform unrestricted entry one uses that bound directly. These products converge apart from the displayed $`1/A`$ and fixed divisors of the frequency coefficients. Thus free offsets give the required power decay on compact ratio intervals. Modes present on only one side pair to zero.

## 3. Transverse polynomial modes

Use the existing coefficient groups with their full sequence of levels. Their transport on rational changes is substitution of $`J_\rho^{-1}`$ in physical extended space, or equivalently substitution of $`C_{\mathrm{ext}}`$ in local frames. This is the [prime operation](../nil-marks/prime.md#2-changing-time-by-a-prime) with denominators now dividing $`A`$ on substitution and $`B`$ on inversion. Raising source levels by factors of $`(AB)^{d_0}`$ suffices in addition to the ordinary changes of level, where $`d_0`$ bounds the homogeneous degrees. The source physical polynomial ignores vertical coordinates, so this is the actual operation also at the recentered times. The coefficient groups are unchanged by the constant shifts in time in this sense. In particular the incidence action includes these observations, with exactly the same calculation (4). At fixed ordinary data their conditional law is invariant probability by [the coefficient lemma](../nil-marks/coefficients.md#3-the-limiting-measure).

In the primary factor retain the restriction to the chosen primitive extended line at all levels. Its law is independent of the remaining ordinary variables since an integral frame can start with that column and every integral polynomial on the line extends integrally. It is invariant under the action because the marked column goes to the marked column. Include this restriction among the invariant parameters. In all factors use the [transverse subgroups](../pair-incidence/plane.md#2-transverse-frequencies) $`K_b`$ consisting of logarithms with degrees at least $`b`$ and, in the primary factor, vanishing on the line. Then $`K_b/K_{b+1}`$ is central modulo $`K_{b+1}`$. At level $`M`$ its periods are the integral homogeneous polynomials of degree $`b`$ in these spaces times $`ML`$, where $`L`$ is the fixed lattice factor. Use the respective bases of the multiplicity spaces. We claim power decay for a bounded local function in the quotient by $`K_{b+1}`$ transforming under a nonzero Fourier character of this torus. Use one fixed source character at one fixed level and test its self-correlation. Equivalently one can localize the source and target separately in ordinary charts.

In a chosen multiplicity component write the nonzero source character on logarithm polynomials $`P`$ in the extended frame as

```math
e\big(Q(P)/(ML)\big).
```

Thus $`Q`$ is integral on degree-$`b`$ homogeneous polynomials with integer coefficients, vanishing on the marked line in the primary factor. Here it is the polynomials that vanish, and $`Q`$ is a functional on that subspace. In a target chart write the corresponding functional as $`Q'`$. A nonzero integral of the two tests against one another requires

```math
Q(P)=Q'(P\circ C_{\mathrm{ext}})
\tag{14}
```

for every real polynomial $`P`$ in this transverse space. Indeed translate by the indicated central subgroup in the source coefficient fiber. Its transport is the target translation with the substituted polynomial. Conditional Haar is invariant under this translation even with the restriction to the line fixed. This can be read on an arbitrarily fine common source level above the old and target levels. At all levels the same central translations fix the full line restriction, and ordinary frames do not change. The pairing with conjugation is therefore unchanged after multiplication by every character ratio, proving (14).

For each $`p^j\parallel B`$ let $`w`$ be the last linear row of $`(\Gamma,T)`$ at that prime in the finite coordinates of §2. It annihilates the source column modulo $`p^j`$ in the primary factor. It also annihilates the new extended module modulo $`p^j`$ locally since the last coordinate is being divided by $`p^j`$ up to a unit. Lift $`w`$ integrally to a row vanishing exactly on the prescribed line if required, possible by primitivity. For any integral degree-$`(b-1)`$ monomial $`R`$ in the source frame use

```math
P(X)=p^{-j}(wX)R(X).
```

The substituted polynomial in (14) is $`p`$-integral since $`C_{\mathrm{ext}}`$ is $`p`$-integral and $`w C_{\mathrm{ext}}\equiv0\bmod p^j`$. It lies in the target transverse space. Its value under $`Q'`$ is $`p`$-integral, as is clear in an integral target basis beginning with the primitive line in the primary case. Hence

```math
Q((wX)R(X))=0\bmod p^j. \tag{15}
```

There is a fixed choice of $`R`$ for which the left side is a nonzero linear form on the allowed rows $`w`$. In fact every integral homogeneous polynomial transverse to a primitive line is a sum of products of integral linear forms killing that line with degree-$`(b-1)`$ polynomials. This follows by starting an integral basis with the prescribed column and omitting the pure power. With no line the corresponding statement uses all rows.

The rows in (15) have exactly the distributions in §2. Without a prescribed homogeneous column the linear part is uniform primitive in dimension at least two. For $`k=a_0e_1`$ the first offset entry is then determined by annihilation of $`(c,k)`$ and all other offset entries are uniform. This solves for the constrained entry over the rationals with fixed denominator $`a_0`$, a unit at the primes in question. For $`k=0`$ the first linear entry is zero and the rest of the linear part is uniform primitive in dimension $`D-1`$ when $`D-1\ge2`$, or is the scalar one when $`D-1=1`$. All free offset entries are independent uniform. Therefore the probability of (15) at all these primes is $`O_Q(1/B)`$, by the linear congruence bound of §2. In the scalar-one case use any nonzero free coefficient if present, otherwise the fixed nonzero value must be divisible by $`B`$. All constants may depend on the fixed source column and chart. The operator correlation is bounded by this probability times the two suprema.

Fourier approximation in the successive central tori and conditional expectations onto the nested quotients now give the dense family of centered tests needed in [the operator argument](proof.md#2-the-operator). For clarity, the difference between levels of this quotient filtration is spanned densely by the indicated nonzero modes. One may take finite ordinary and coefficient levels first and multiply by arbitrary bounded functions of the invariant restriction. Higher levels project to the same conditional Haar law at each old level, by extending integral coefficients from the line in an adapted integral basis. Ordinary chart tests, central Fourier approximations and exhaustion then work on almost every such fiber. After the last quotient only the line restriction and the ordinary data remain. The other nonconstant parts have the decay of §2 and the linear argument. Finite sums are sufficient since absolute continuity of the spectral measure is a closed subspace condition for the restricted group. We may omit the finitely many primes at the chosen levels of each test, exactly as in the linear proof.

## 4. Applying the argument

The conditional Gram proof in [bounded groups §2](../dilation-groups/groups.md#2-the-cross-moment-at-two-dilations) works with all the coefficient observations. Use the [conditional pair theorem with marks](../marked-pairs/README.md#1-the-result), with [the endpoint](../three-omissions/applications.md#1-at-the-endpoint), for every combined integer list, and [pair-sparse](../pair-sparse/README.md#1-statement) with trivial added weight for the one-group inclusion-exclusions at arbitrary fixed bounded radii. Each resulting list in those first moments is a fixed rational multiple of a sublist, so the sparse hypotheses persist. All conditional tests remain bounded and all numerical errors there are unchanged. Clearing denominators and the covariance construction now proceed as in [the proof](proof.md), with the invariant polynomial restriction fixed in the base of the disintegration.

For the first moment given an arbitrary weight on the column, use [pair-sparse](../pair-sparse/README.md#1-statement) with a second column in another factor if necessary. A dummy noncomparable factor can always be adjoined in a new horizontal dimension larger than all the others. Take basis $`N^{-1/d'}I_{d'}`$ and row $`(1,N,\ldots,N^{d'-1})`$. This has no bounded-window relation since for fixed windows all the coefficients in a putative relation are $`O(N^{1/d'})=o(N)`$, and the speeds are polynomially bounded. Pass to a joint limit, take the second column by a countable choice of charts, then forget this factor. The product bound and deletion argument are unchanged. This proves the claimed extension.
