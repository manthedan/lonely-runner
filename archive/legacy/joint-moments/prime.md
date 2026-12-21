# Prime averages for two sparse hits

[Main results and proof index](README.md)

Use the hypotheses of [the third-moment bound](triples.md#2-uniform-integrability) for $`W`$, and any fixed finite collection of pairwise noncomparable presentations satisfying [the window hypotheses](triples.md#3-an-additional-lattice-window). The observations at a fixed common principal level $`m`$ are the lattices with offsets, with extended vectors

```math
M_i(t)\begin{pmatrix}j\\ n\\ k\end{pmatrix}
  =\begin{pmatrix}B_i j\\N((a_i B_i j+h_i^T k)t+n)\\ k\end{pmatrix},
  \qquad j\in\mathbb Z^{d_i},\quad n\in\mathbb Z,\quad k\in\mathbb Z^{r_i},
```

with their displayed levels. Use uniform time modulo $`m`$. Write $`Z_N(t)`$ for the joint observation. The joint Haar law of [Progressions, Bases §2](../progressions/bases.md#2-joint-haar-law) applies at all fixed levels, including larger levels when time is taken over an integer number of their periods.

Put $`A_q`$ as in [the uniform integrability bound](triples.md#2-uniform-integrability). We show for every bounded continuous $`F`$ on the joint observation space that

```math
\mathbb E (A_1)_2 F(Z_N)
  =(\mathbb E A_1)^2\,\mathbb E F(Z_N)+o(1). \tag{1}
```

By uniform integrability and the joint Haar law it is enough to show a vanishing expectation on products

```math
b(t)=\prod_i f_i(M_i(t))
```

with at least one factor present, each factor centered and of sup norm at most one. Take each $`f_i`$ to be either a compactly supported continuous linear lattice test with its Haar mean subtracted or a nonconstant offset Fourier mode with continuous compact coefficient in a linear base chart. Indeed finite sums of these products and constants approximate compactly supported continuous functions by local trivialization and Fourier approximation on the offset tori. The constant case of (1) follows from [the pair estimate](triples.md#2-uniform-integrability). Uniform integrability and tightness permit passage to bounded continuous tests.

We can suppose in a nonconstant offset mode that the columns of the frequency matrix in the chosen dual chart frame are linearly independent. Take the saturation of the span of the rows in $`\mathbb Z^{r_i}`$ and complete an integral basis of it to a unimodular basis. Retain only the corresponding offset combinations from that span. This represents the same mode, with full column rank in the new offsets. For a purely linear test drop all offsets in the factor. These changes preserve the absence of bounded relations and [the window hypotheses](triples.md#3-an-additional-lattice-window). All notation below uses the resulting presentations.

Use primes $`p\equiv1\bmod m`$ and put $`H_P=\sum_{p\le P}1/p`$ on these primes, tending to infinity by Dirichlet's theorem. Define

```math
e=e(p)=\min_i \nu_p(\gcd(a_i B_i,h_i^T)).
```

For a pair $`v,w\in W`$ of different labels put $`g=\gcd(v,w)`$. Separate the ordered pairs into classes

```math
I_p=\{(v,w):\nu_p(g)\le e\},\qquad
J_p=\{(v,w):\nu_p(g)> e\}.
```

Write $`D_q^I,D_q^J`$ for the respective restricted counts in $`(A_q)_2`$ at this prime. The second is the factorial pair count in the sublist of multiples of $`p^{e+1}`$ with the original masks. Thus for every fixed $`p`$,

```math
\mathbb E D_p^I=p^{-2}\mathbb E D_1^I+o(1),\qquad
\mathbb E D_p^J=p^{-2}\mathbb E D_1^J+o(1) \tag{2}
```

by [the same pair estimate](triples.md#2-uniform-integrability). Both counts decrease pointwise as their radius parameter $`q`$ increases, for a fixed choice of the class.

## 1. Pairs with greater common divisibility

We first show that for any restrictions $`\mathcal R_N`$ on the ordered pairs of labels,

```math
\lim_{p\to\infty}\limsup_N
  \sup_{\mathcal R_N} |\mathbb E D_1^{J\cap\mathcal R_N} b(t)|=0.
\tag{3}
```

For this class the time shifts $`t\mapsto t+s m/p^{e+1}`$ with integral $`s`$ preserve the two raw hits and their errors. Their numerators change by $`s m v/p^{e+1},s m w/p^{e+1}`$. All prime parts of the two winner tests away from $`p`$ remain unchanged. Each winner test excludes divisibility by $`v/\gcd(v,u)`$ for every smaller competing label $`u`$. Temporarily ignore the exclusions whose tested divisor contains $`p`$, always requiring distinct centers. The resulting pair count is invariant under the shifts. The expected increase is $`O(1/p)`$ since one of the numerators must be divisible by $`p`$. For instance at $`v`$ this means a hit at $`v/p`$ with phase radius $`1/(pN)`$, and the [distinct-center bound](../short-relations/moments.md#1-two-nearby-times) costs at most $`4/(pN^2)`$ at each pair. Hence for

```math
\overline b_p(t)=p^{-1}\sum_{s=0}^{p-1}
b(t+s m/p^{e+1})
```

we have

```math
\mathbb E D_1^{J\cap\mathcal R_N} b(t)=
  \mathbb E D_1^{J\cap\mathcal R_N}\overline b_p(t)+O(1/p).
```

The mean square of $`\overline b_p`$ tends to zero in the order of (3). This is the [shift calculation for sparse pairs](../sparse-pairs/pairs.md#2-removing-observations-by-shifts) on the reduced product. We detail why there is no residual term here, including in horizontal dimension one.

Write $`D=d_i+1`$. The shift of the frame at index $`i`$ is right multiplication by

```math
C_s=I+(s m/p)e_D u,\qquad
u=p^{-e}(a_iB_i,0,h_i^T).
```

The evaluations are functions on the extra principal level $`m p^2`$ since conjugation by $`C_s`$ loses at most two powers of $`p`$. Only the indicated rows modulo $`p^2`$ matter. For fixed $`p`$ we may use joint Haar convergence at this level by increasing the time period. The original product of evaluations has period $`m`$.

If any horizontal row has a unit after dividing by $`p^e`$, evaluate the square at two distinct shifts. The correlation on that factor is $`o(1)`$ uniformly as $`p\to\infty`$ by [the transvection and offset calculation](../sparse-pairs/mixed.md#cancellation-under-the-shifts). Indeed the two linear lattices have intersection of index $`p`$ in each, and the induced pair law is the single compatible diagonal orbit from [Bases §3](../progressions/bases.md#3-qualitative-mixing-of-one-prime-step). This handles a centered linear factor. For a nonconstant mode, orthogonality over the common extra offset cover requires a nonzero old chart frequency to belong also to the other dual lattice. Pairing with the changed horizontal entry forces annihilation of the distinguished vector modulo $`p`$, of probability $`O(1/p)`$. The other factors have independent bounded correlations, and equal shifts cost $`O(1/p)`$.

If all horizontal rows are divisible by $`p^{e+1}`$, some retained offset row after division by $`p^e`$ is nonzero modulo $`p`$. Its frequency matrix has full column rank over $`\mathbb F_p`$ for all sufficiently large primes. Thus its shift phase is given by a nonzero linear form on a uniform nonzero orientation vector modulo $`p`$, conditionally on the old observations. Its largest atom is $`O(1/p)`$. Phases from other factors add independently, and averaging in $`s`$ kills every nonzero total phase. These arguments only require $`D\ge2`$. This proves the mean square assertion. By (4) of [the third-moment bound](triples.md#2-uniform-integrability), the weights $`(A_1)_2`$ are uniformly integrable in the limit. This proves (3).

## 2. One common restriction for all the primes

The sets $`I_p`$ can vary with $`p`$, so the counts $`D_p^I`$ need not decrease with $`p`$. We choose a fixed restriction suitable for summation by parts. Starting with any subsequence take further limits of the sizes divided by $`N^2`$ of all finite Boolean combinations of the pair classes $`J_p`$. Fix $`0<\delta<1`$ and a lower prime cutoff large enough that the upper limit in (3) is at most $`\delta^2`$ for every prime thereafter.

Start with all pairs as the remaining set $`\mathcal R`$. While some prime beyond this cutoff has

```math
\lim_N N^{-2}|\mathcal R\cap J_p|>\delta,
```

delete those pairs from $`\mathcal R`$. At most $`1/\delta`$ deletions are possible. The primes chosen are fixed on the subsequence. By (3) the aggregate effect on the original expectation against $`b`$ is at most $`\delta`$ in upper limit. Let $`D_q`$ count the remaining pairs at radius parameter $`q`$. It decreases with $`q`$. For every fixed prime beyond the cutoff the remaining pairs in $`J_p`$ have contribution at most $`4\delta/q^2`$ in upper limit for every fixed $`q\ge1`$, by the elementary distinct-center bound. In particular the contribution is small in both the original and the narrowed counts.

## 3. Simultaneous prime lifts

For prime averages we can omit all primes below the fixed lower cutoff, defining $`H_P`$ accordingly. For any measurable $`|f|\le1`$ of the joint observation at time $`t`$, allowed to vary with $`N`$, we claim

```math
\limsup_{P\to\infty}\limsup_N
  \left|\mathbb E D_1(t) f(t)
  -\frac1{H_P}\sum_{p\le P} p\,\mathbb E D_p(t) f(pt)\right|
  \ll\delta. \tag{4}
```

We explain the factor $`p`$ in this identity.

Begin with $`0\le f\le1`$, and first take only pairs in $`\mathcal R\cap I_p`$. For an ordered pair of winning hits at the target time $`t'`$, with labels $`v,w`$ and numerators $`n_v,n_w`$, define

```math
d=|v n_w-w n_v|/g,\qquad g=\gcd(v,w).
```

We count only positive $`d`$. Under $`t'=pt`$ modulo $`m`$ the possible source times are $`t=(t'+s m)/p`$, $`0\le s<p`$. The target errors divide by $`p`$ at the source precisely for the choices satisfying

```math
n_v+s m v\equiv n_w+s m w\equiv0\pmod p.
```

A winning target has winning preimages since any slower label sharing a preimage center also shares its image. Distinct centers remain distinct in these lifts. The Jacobian $`1/p`$ cancels the factor $`p`$ in the sum.

If $`p\nmid g`$ there is exactly one such choice when $`p\mid d`$ and none otherwise. If $`r=\nu_p(g)>0`$, then $`r\le e`$. In this case temporarily ignore winner exclusions containing $`p`$ in the source, still requiring distinct centers. In the term multiplied by $`p`$ the cost summed over pairs is $`O(1/p^2)`$. Indeed a new hit at $`v`$ requires a hit at $`v/p`$ at phase radius $`1/(p^2N)`$, alongside the other hit at radius $`1/(pN)`$. The same estimate applies with the labels exchanged.

Use the same relaxed tests on the target. The remaining divisibility conditions, at primes different from $`p`$, agree on every lift. Thus the lift count is $`p\,1_{\{p\mid n_v,\ p\mid n_w\}}`$. Average the target time over the shifts $`t'\mapsto t'+s m/p^r`$, $`0\le s<p^r`$. These preserve the relaxed tests, the errors and the distinctness condition, and they change the numerators by $`s m v/p^r,s m w/p^r`$. At least one of $`v/p^r,w/p^r`$ is a unit modulo $`p`$. Hence the averaged lift count equals $`1_{\{p\mid d\}}`$. These shifts preserve every observed lattice with its level because the entries of $`a_i B_i`$ and $`h_i^T`$ are divisible by $`p^r`$. Thus this argument applies to functions $`f`$ of the joint observation, including constants. Restoring the true target elections can only decrease the resulting nonnegative integral.

The resulting lower bound in (4) uses the indicator $`1_{\{p\mid d\}}`$ on each target pair in $`\mathcal R\cap I_p`$. We can replace this indicator by $`1/p`$ after averaging. Indeed for any pair with height $`H(v,w)`$ put $`R=H(v,w)/N`$. The [individual displacement estimate](../long-paths/reduction.md#3-weights-and-displacements) bounds the probability of any prescribed positive displacement by $`4/(N^2R)`$ and gives $`d\le2R`$. For fixed $`P`$ the sum

```math
\sum_{\substack{p\le P\\(v,w)\in I_p}}
(1_{\{p\mid d\}}-1/p)
```

has mean square at most $`H_P+o_P(1)`$ over integers $`1\le d\le 2R`$ as $`R\to\infty`$, by the Chinese remainder theorem, uniformly for the possible subsets of primes. Drop the target tests in the absolute error and use Cauchy. The exceptional $`o(N^2)`$ pairs of small height can be omitted at fixed $`P`$ by [the pair hypothesis](triples.md#2-uniform-integrability). Thus the upper limit of the error after division by $`H_P`$ is $`O(H_P^{-1/2})`$. The costs $`O(1/p^2)`$ are summable. Restoring $`\mathcal R\cap J_p`$ on the target side with multiplier $`1/p`$ costs at most $`4\delta`$ in the normalized upper limit. This proves that the prime average in (4) is at least the target expectation up to an error $`O(\delta)`$ in the indicated order of limits.

For $`f=1`$ the two sides agree up to $`o(1)`$ at every fixed $`P`$. Indeed $`\mathcal R`$ is the complement of a finite union of sets of pairs both of whose labels lie in a given sublist. Inclusion-exclusion and (5) of [the pair estimate](triples.md#2-uniform-integrability) give $`\mathbb E D_p=p^{-2}\mathbb E D_1+o(1)`$ for fixed $`p`$. Complementation gives the other inequality for nonnegative tests, and splitting into positive and negative parts proves (4). Split real and imaginary parts for complex tests.

## 4. The centered prime terms

Apply (4) with $`f=b`$. For each prime write

```math
b(pt)=T_p b(Z_N(t))+Z_{p,N}(t),
```

where the first term averages independently over one extra prime line in each old lattice as in [Progressions, Bases §3](../progressions/bases.md#3-qualitative-mixing-of-one-prime-step). In the Haar law the remainders have conditional mean zero, are bounded by two and are conditionally independent for different primes. At every fixed prime cutoff, all moments of bounded continuous functions of these terms pass to this law. Indeed the actual transformation is the specified one at the extra level and the old period $`m`$ of the tests allows integrating time over a common multiple of the larger levels.

On a dyadic interval $`Q\le p<2Q`$, summation by parts bounds the absolute sum of $`p D_p(t) Z_{p,N}(t)`$ by

```math
6Q\, D_Q(t)
\max_{Q\le R<2Q}\left|\sum_{Q\le p\le R}Z_{p,N}(t)\right|.
```

This uses the monotonicity of $`D_q(t)`$ with fixed $`\mathcal R`$. The sixth moment norm of the maximum is $`O(\sqrt Q)`$ in upper limit, by the martingale maximal inequality conditionally in Haar probability and expansion of the sixth moment using conditional independence.

The $`6/5`$ norm of $`D_Q 1_{\{A_Q\le L_0\}}`$ in upper limit, uniformly in fixed $`L_0`$, is $`O(Q^{-5/3})`$. In fact an integer $`a\ge0`$ satisfies

```math
\big((a)_2\big)^{6/5}
  \ll (a)_2+\sum_{j\ge0} 2^{2j/5}(a)_2\,1_{\{a>2^j+1\}}.
```

For $`a\le L_0`$ only finitely many terms are needed. Apply (4) and (5) of [the third-moment bound](triples.md#2-uniform-integrability) at $`q=Q`$ to obtain the stated estimate after taking the $`5/6`$ power. At fixed $`Q`$ the part with $`A_Q>L_0`$ in the original sum has vanishing contribution as $`L_0\to\infty`$ after $`N\to\infty`$, by (4) there and the trivial bound for the maximum. Thus Hölder gives an upper limit

```math
O(Q^{1+1/2-5/3})=O(Q^{-1/6})
```

for the absolute expectation on the block, uniformly for partial blocks. This is summable on dyadic $`Q`$, so the centered terms vanish after dividing by $`H_P`$ and increasing $`P`$.

## 5. The prime means

It remains to show

```math
\limsup_N \mathbb E D_p |T_p b(Z_N)|=o_{p\to\infty}(p^{-2}).
\tag{5}
```

For fixed $`p`$ let $`B_p=D_p1_{\{A_p\le2\}}`$. Then $`B_p\le A_p`$ and the loss in the expectation in (5) from this restriction is $`O(p^{-3})`$ in upper limit by [the sparse factorial bound](triples.md#2-uniform-integrability). Extract a joint weak limit of $`B_p,A_p`$ and the observations at this prime, using the same symbols in the limit and writing $`Z`$ for the observation. The conditional first moment of $`A_p`$ given $`Z`$ is at most $`2/p`$ by [the sparse first-moment theorem](../progressions/external.md) with [the plane extension](../polynomial-marks/plane.md). The narrower window version follows also by applying the prime identity of [External §1](../progressions/external.md#1-reducing-to-a-conditional-prime-step) to the fixed smaller window. Its count at every further prime is dominated by the original one, so all centered remainder and absolute transformed-test estimates apply unchanged. Thus with $`g_p=\mathbb E[B_p\mid Z]`$,

```math
0\le g_p\le 2/p,\qquad \|g_p\|_1\le4/p^2,\qquad
\|g_p\|_2\ll p^{-3/2}. \tag{6}
```

Use the event $`E_R`$ of [the prime-mean estimate](escape.md). Its boundary is Haar null since each nonzero lattice vector or affine lattice point has zero probability of lying on the prescribed sphere. On $`E_R`$ the integral with $`g_p`$ costs $`O_R(p^{-3})`$. Indeed in each finite observation a witness means a hit in [the additional window](triples.md#3-an-additional-lattice-window) with $`|k|\le R`$, phase tolerance $`R/(pN)`$ and horizontal position in the radius-$`R`$ ball. A pure vertical lattice vector cannot witness this for large $`N`$. Sum (6) of that chapter over the finitely many factors and use $`B_p\le(A_p)_2`$.

Off $`E_R`$ we have for any $`\varepsilon>0`$,

```math
\int_{E_R^c}g_p |T_p b|\,d\mu
  \le 4\varepsilon/p^2+
  \|g_p\|_2\left\|1_{E_R^c}(|T_p b|-\varepsilon)_+\right\|_2,
```

where $`\mu`$ is joint Haar probability. The last product, multiplied by $`p^2`$, has vanishing upper limit as $`p`$ and then $`R`$ tend to infinity, by (6) and [the prime-mean estimate](escape.md) since $`b`$ has Haar mean zero. This works in every joint limit. The fixed-prime transformed test is bounded continuous, so this proves (5) after sending $`\varepsilon`$ to zero.

The prime means therefore tend to zero in the normalized average of (4). By (3) and the finite removals of §2 the original expectation against $`b`$ has absolute upper limit $`O(\delta)`$. Since $`\delta>0`$ was arbitrary and we started from any subsequence, this proves (1).

## 6. Arbitrary intervals and sublists

Fix $`K\ge1`$. At every label $`v\in W`$ take two intervals $`I_v,J_v\subset[-K,K]`$, possibly empty. They may vary arbitrarily with $`v,N`$. Keep the initial winner choices. For a hit with numerator $`n`$ write its scaled error as $`N(vt-n)`$. Let $`Y_q`$ count ordered pairs at distinct centers with first error in $`I_v/q`$, second in $`J_w/q`$. Define

```math
\mu_I=\frac1N\sum_{v\in W}\omega_v|I_v|,\qquad
\mu_J=\frac1N\sum_{v\in W}\omega_v|J_v|
```

where $`\omega_v`$ is the fraction of numerators won at $`v`$. Then for every fixed bounded continuous test $`F`$ as above,

```math
\mathbb E Y_1 F(Z_N)
  =\mu_I\mu_J\,\mathbb E F(Z_N)+o(1). \tag{7}
```

For all sufficiently large $`N`$, two hits at the same label in this range use the same numerator. Thus sublists may overlap, and removal of identical centers gives the stated pair count with no diagonal.

Here are the changes to the proof.

* For each fixed $`q>0`$ the two-label estimate is $`\mathbb E Y_q=\mu_I\mu_J/q^2+o(1)`$, also on arbitrary sublists with the same masks. Indeed [the marked estimate](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) uses overlap kernels on the two signs of the displacement. The two intervals here have translated trapezoidal overlaps whose suprema, variations and support ranges obey the same bounds with constants depending on $`K,q`$. Alternatively use [the arithmetic of sparse pairs](../sparse-pairs/mixed.md#arithmetic-in-a-pair-integral) for fixed intervals after approximating endpoints on a fixed mesh. The cost of mesh error tends to zero by the same marked estimate on upper and lower bands. This gives (2) with the new intervals and masks.
* The shifts of §1 preserve each error, with the relaxed-mask discrepancy bounded using the centered radius $`K/N`$. The finite restrictions of §2 continue to work. In §3 the lift divides both errors by $`p`$. The displacement range increases to $`2K R`$, and the single-displacement and mask bounds acquire only constants depending on $`K`$. This proves (4) for the new pair counts.
* At fixed time on a block $`Q\le p<2Q`$, every contributing pair belongs to the centered count $`(A_{Q/K})_2`$. Within this block its two possible numerators are fixed once the pair of labels is fixed, and the requirement on $`p`$ is an interval since both scaled errors multiplied by $`p`$ must lie in the prescribed intervals. Thus summation by parts on that interval gives the same bound of §4 up to an absolute factor with $`(A_{Q/K})_2`$ in place of $`D_Q`$. The $`6/5`$ estimate and tail removal follow from (3)–(5) of [the third-moment bound](triples.md#2-uniform-integrability) at $`Q/K`$.
* In §5 clip to $`A_{p/K}\le2`$, at cost $`O_K(p^{-3})`$. The estimate (6) holds with constants depending on $`K`$. For $`E_R`$ use the centered count at $`p/K`$ and the lattice window at that same parameter, increasing its tolerance to $`KR/(pN)`$. Its bound is still $`O_{R,K}(p^{-3})`$.

This proves (7). The centered domination also gives uniform integrability, so every joint weak limit records these conditional means. For countably many factors and levels take increasing finite observations and apply the characterization of conditional expectation on the generated sigma algebra.
