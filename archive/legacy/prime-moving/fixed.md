# The remaining powers after division

[Theorem 1](README.md#1-the-count) · [The division](ranks.md) · [Scores](scores.md)

## 1. Normalizing a discrepancy

It suffices to work with fixed intervals in the two sparse positions on arbitrary sublists retaining the election of $`W`$, and a bit selection on one layer with fixed interval. We give the final passage in [Completion](completion.md). Suppose there is a nonzero discrepancy.

By (1) we may assume, for constants $`K\ge1`$ and $`Y_0`$ and a cutoff $`Y_N\to\infty`$, that every label of $`W`$ has

```math
\#\{p\le y:\nu_p(w)>e_{N,p}\}\le K b(\log\log y)
  \quad (Y_0\le y\le Y_N). \tag{8}
```

Indeed choose $`Y_0`$ large enough for $`b`$ to be increasing in this range. Outside an arbitrarily small limiting mass the bound holds at all $`y\ge Y_0`$ by (1), with $`K`$ sufficiently large. Use cylinder tests at finite cutoffs and let the cutoff tend to infinity sufficiently slowly in $`N`$. Delete the exceptional labels and use a fresh election. A deletion of $`\epsilon N`$ labels costs $`O(\sqrt\epsilon)`$ in the limiting formula by [the deletion argument](../marked-annuli/README.md#2-proof) with [the height-free inputs](height.md). Thus the discrepancy can be kept nonzero.

Use [the two rank parts and division](ranks.md#3-preserving-the-election), choosing the losses there small enough to keep the discrepancy nonzero again. As in [§4 there](ranks.md#4-proof-of-theorem-2), at each fixed prime the residual common power is either eventually fixed or tends to infinity. The latter primes have **finite reciprocal sum**. Otherwise take there the fixed thresholds $`k_p=2C_p+A_p+1`$ from that proof. The retained labels all miss the thresholds eventually at each such prime, and the fixed-power support condition contradicts the discrepancy.

Use the divided labels and coefficients henceforth and keep the same notation $`W,w,v_N`$. Condition (8) persists since a common division preserves the strict comparisons. Let $`\mathcal P`$ be the primes with eventually fixed common exponent, and denote that exponent by $`k_p\ge0`$. Every assertion about these primes in a sequence of labels is used first at fixed finite sets of primes, on the corresponding eventual tails in $`N`$.

Take a new discrepancy rectangle, this time with the profiles $`\min(\nu_p(w),k_p)`$ for $`p\in\mathcal P`$. As in [Summing projections §1](../prime-broad/support.md#1-the-rectangle), after restricting both tested sublists, still keeping the election in $`W`$, we have a nonzero pairing and, except for primes of finite reciprocal sum,

```math
\limsup_N N^{-1}\#\{w\in W_i:\nu_p(w)<k_p\}
  \ll 1/p\qquad (i=1,2). \tag{9}
```

Indeed zero thresholds are automatic. For positive thresholds the [opposite-bit comparison](../marked-annuli/profiles.md#2-the-typical-exponent-at-a-prime) gives a common typical clipped exponent with exceptional mass $`O(1/p)`$ in the two parts. The primes where that exponent falls short have finite reciprocal sum by [the fixed-power support proof](../prime-broad/support.md#1-the-rectangle). Remove them and all finite exceptions from $`\mathcal P`$.

## 2. The operator and its projections

Use the notation and reduction of [the prime-count theorem](../prime-telescope/incidence.md). Thus $`C`$ is half of the [incidence operator (14)](../marked-annuli/incidence.md#3-removing-the-diagonal), a contraction commuting with base multipliers and the simultaneous pullbacks (15) there. Write $`x,u,z,\ell`$ for the real and finite horizontal and vertical coordinates of the progression column, $`v=s_* u+h_*`$ for the profinite speed. The sparse variables are $`y,a`$ with measure $`dy\,da/N`$, using limiting Gram sequences. Extract all fixed affine copies and the additional sparse tests used below together. The assertions from this construction apply by [the height substitution](height.md).

By [the real frequency reduction](../marked-annuli/profiles.md#3-the-real-tests) it suffices to show $`\langle C f,g\rangle=0`$ on either sign of $`z`$ and disjoint compact frequency intervals $`I_R,I_L`$. Here the right and left inputs $`f,g`$ each have the form

```math
\widehat b_0(\tau)1_{m\widehat{\mathbb Z}}(\ell) F(\omega,a),
  \qquad F(\omega,a)=\sum_{w\in W_i}
\phi(w\omega)1_{\{wa\in\widehat{\mathbb Z}\}}R_w(wa). \tag{10}
```

Use $`\omega=y/z`$ and the Fourier transform with positive exponent in $`s=\log |z|`$ after the unitary weight $`|z|`$. Take the tests from [the frequency setup](../prime-telescope/incidence.md#1-lists-and-tests), with smooth compactly supported $`\phi`$, the original winner masks $`R_w`$ and $`\widehat b_0`$ supported in the indicated band, with $`|b_0(s)|\ll\exp(-c\sqrt{|s|})`$. The real dilation $`D_{1/d}`$ in those coordinates is multiplication by $`e^{i\tau\log d}`$.

For $`p\in\mathcal P`$ set

```math
a'_p=p^{k_p}a_p,\qquad v'_p=v_p/p^{k_p}.
```

Let $`E_p`$ be the projection averaging the pullbacks with $`q=1`$ over shifts supported at $`p`$ in $`p^{-k_p}\mathbb Z_p`$. The averaged translations have the form

```math
a'_p\mapsto a'_p+c,\qquad
\ell_p\mapsto\ell_p+v'_p c\qquad(c\in\mathbb Z_p).
```

These projections commute with one another, $`C`$, horizontal multipliers and frequency multipliers. For $`p\nmid m`$ they preserve the vertical factor of (10) and there act just by averaging in $`a'_p`$. By (9) and [the high-label projection estimate (17)](../marked-annuli/profiles.md#2-the-typical-exponent-at-a-prime),

```math
\|(1-E_p)f\|^2+\|(1-E_p)g\|^2\ll1/p. \tag{11}
```

At $`k_p=0`$ both terms vanish.

## 3. Pieces

Take large integers $`B,L`$ with $`L>2B`$, write $`t(p)=\log\log p`$, and put $`R=\exp(\exp B)`$. Take $`R`$ above the divisors of $`m`$ and $`Y_0`$. In the block $`\mathcal Q=\{p\in\mathcal P:B<t(p)\le L\}`$ use the orthogonal decomposition

```math
\Pi_A=\prod_{p\in A}(1-E_p)
\prod_{p\in\mathcal Q\setminus A} E_p.
```

Use also the horizontal partition according to
$`U=\{p\in\mathcal Q:v'_p\in\mathbb Z_p^\times\}`$. On each piece we will use the primes

```math
G=U\setminus A.
```

Keep only pieces with

```math
\sum_{p\in\mathcal Q\setminus G}1/p\le1,
```

and denote the sum of their projections by $`P_{B,L}`$. It costs $`O(1/R)`$ in squared norm to discard the others on $`f,g`$. Indeed (11) controls the sum weighted by $`1/p`$ for $`p\in A`$, and each $`p\notin U`$ has horizontal probability at most $`1/p`$ since the divided coefficients have at least one unit. Use $`\sum_{p>R}p^{-2}\ll1/R`$. At fixed $`B`$ the projections $`P_{B,L}`$ decrease with $`L`$ and thus tend strongly to a projection $`P_{B,\infty}`$ with the same bound. On kept pieces, uniformly in $`B\le i\le L`$,

```math
H_i=\sum_{p\in G,\ t(p)\le i}1/p=i-B+O(1). \tag{12}
```

On every $`p\in G`$ conjugate by adding $`\ell_p/v'_p`$ to $`a'_p`$ as in [the unit coefficient reduction](../prime-counts/application.md#2-the-good-primes-on-a-piece). The transformed $`C`$ acts independently of these $`\ell_p`$, which we drop. In these coordinates $`E_p`$ averages just the vertical translations by the integral ball, so restoring an integral indicator in $`\ell_p`$ is compatible with the piece. Indeed the conjugated operator commutes with vertical multipliers and all vertical translations by its affine commutations. At other primes the projections defining the piece remain unchanged.

On a piece, therefore, there are commuting unitaries $`U_p`$ for $`p\in G`$ commuting with $`C`$ and the frequency multipliers. On sequences at frequency $`\tau`$ their action is

```math
e^{-i\tau\log p}Z_p,\qquad Z_p F(a'_p)=p^{-1/2}F(p a'_p), \tag{13}
```

up to unit rotations at all other finite places. Those rotations commute with the other $`E_q`$ and preserve (10) on the sequences. In particular the scores on this reduced space can be used against $`C`$ separately for each piece.

## 4. Local functions and estimates on the original sequences

In the sparse $`p`$ variable take the normalized indicators

```math
h_0\ \text{of }\mathbb Z_p,\qquad
h_j\ \text{of }\{\nu_p(a'_p)=-j\}\quad(j\ge1)
```

in the $`a'_p`$ coordinate, with normalization in the **original** measure $`da_p`$. Thus all the volumes have the extra factor $`p^{k_p}`$, which cancels in local matrix entries. Use $`V_p`$ for their closed span, $`Q_p`$ for projection on the positive indices and $`L_p`$ for the operator taking $`h_1`$ to $`h_0`$ and zero on its orthogonal complement.

On (10) at each active $`p\in G`$, projection by $`E_p`$ makes the function a multiple of $`h_0`$ on the integral ball and preserves its constant values on each negative valuation shell. The constancy follows from the denominator test for the election. Thus the projected functions use $`V_p`$ there. The conjugation acts trivially on the resulting tests when restoring the integral indicators. By (8) the number of positive indices through stage $`i`$ is at most $`K b(i)`$ since $`p`$ can contribute only if $`\nu_p(w)>k_p`$. This support bound holds also after the other projections, since at each prime they preserve the sets inside and outside the integral ball. Before the decomposition the same count bound applies to the nonintegral coordinates, without any claim of constancy on the integral ball.

For $`B\le i\le L`$ write $`g^{(i)}`$ for the left test $`g`$ with the extra condition $`p\nmid n`$ at every $`p\in\mathcal Q`$ through stage $`i`$ with $`\nu_p(w)>k_p`$. By (8) and dyadic summation in $`t(p)`$,

```math
\|g^{(i)}-g\|\ll_K (B^3/R)^{1/2}. \tag{14}
```

Indeed each label loses at most $`\sum_{h>B} K b(h)\exp(-e^{h-1})\ll_K B^3/R`$ of its raw numerator probability. The [elected norm estimate](../marked-annuli/incidence.md#2-an-abstract-hilbert-space) applies.

For a subset $`D`$ of the primes through $`i`$ write $`d_D=\prod_{p\in D}p`$ and $`L_D=\prod_{p\in D}L_p`$. On $`g^{(i)}`$ the vector

```math
d_D^{-1/2} L_D g^{(i)} \tag{15}
```

is in the original Gram space, retaining just the labels with $`\nu_p(w)=k_p+1`$ at each $`p\in D`$. By [the annulus change](../marked-annuli/realization.md#2-realizing-a-change-of-annulus) use the reduced speed $`w/d_D`$, with the real test evaluated at $`d_D`$ times its new error, and include the scalar $`\prod_{p\in D}\sqrt{1-1/p}`$. The election is within

```math
\{w/d_D:w\in W,\ \nu_p(w)\ge k_p+1\ \text{for all }p\in D\}.
```

In fact the old candidate needed each competitor to have at least the indicated valuation, by the unit numerator. After reduction the new candidate has the smallest permitted valuation at these primes, making local availability automatic on its integral ball. The other numerator restrictions are unchanged. Include these tests and their affine copies in the Gram extraction.

On sequences with the integral vertical indicators one has

```math
L_p E_p=L_p=E_p L_p \tag{16}
```

since both $`h_0`$ and $`h_1`$ are invariant under integral translations in $`a'_p`$. Thus (15) commutes with taking pieces and vanishes on pieces with $`p\in D\cap A`$. In coordinates (13) the angular operations on these inputs have the sequence Gram identities, by polynomial approximation as in [the transfer of scores](../prime-prefixes/application.md#2-transferring-estimates). These identities only use local lowering on the specified vectors.

We will also use dense comparison tests from these fixed affine generators with fixed residue restrictions and simple base factors. Beyond an initial segment of primes depending on such a test, its affine factors at $`p`$ use unit dilations and integral translations. Thus projection again puts the test in $`V_p`$ on the active primes outside this segment. Reduced speeds in these generators cannot increase the positive index count. On each original unprojected sequence the $`L^1,L^\infty`$ norms of the sparse test are bounded by the election, using $`d\omega\,da/N`$ and omitting the scalar frequency and base weights. Indeed for each finite coordinate at most one label contributes, and for each label its real test length times its finite measure is bounded. Fixed real scalings, affine transformations and finite linear combinations preserve these bounds with constants depending on the tests.
