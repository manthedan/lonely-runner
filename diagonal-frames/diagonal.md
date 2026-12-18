# Diagonal frames on a tight grid

[Main results and proof index](README.md)

## 1. Statement

Let $`A_N\subset\mathbb N`$ be a set of at most $`N`$ positive integers with

```math
\lim_{C\to\infty}\limsup_N N^{-1}|A_N\setminus[1,CN]|=0. \tag{1}
```

Multiplying the entire list by an arbitrary positive integer does not change the probabilities below. Suppose

```math
\Pr_\theta(\|j\theta\|>1/N\text{ for all }j\in A_N)
  \longrightarrow 0
```

for uniform $`\theta`$ modulo one.

Here is the extra assumption. It permits ordinary horizontal dependence, dependence on the residues at **one** prime $`p`$ to arbitrary depth, and dependence on independent polynomial nilmanifold marks. It also permits an unstructured remainder, tested on all fixed lists of multiples together. Write $`b_N(j)=1_{j\in A_N}`$. Use any finite list of horizontal functions of the form

```math
f_{D,N}(j)=\prod_{d\in D}(1-b_N(dj)),
```

where $`D`$ is a finite nonempty set of positive integers.

**Test assumption.** On every fixed box $`1\le j\le CN`$, for every such finite list and every $`\eta>0`$, we have simultaneous approximations

```math
H_{D,N}(j)=H_D\big(j/N,\ j\bmod p^a,\ u_N(j)\Gamma\big),\quad
u_N(j)=\exp\bigg(\sum_l\theta_{l,N}j^{b_l}Y_l\bigg). \tag{2}
```

Here $`a\ge0`$ is fixed, the $`H_D`$ have values in $`[0,1]`$ and are Lipschitz on each residue class, and the nilmanifold, the rational directions $`Y_l`$ and degrees $`b_l\ge1`$ are fixed, common to the list. The scalar coefficients are independent in the sense of [Nilpotent coefficients](../nil-marks/reduction.md#2-independent-scalar-coefficients). In this dimension it suffices that in each degree $`b`$ every fixed nonzero integral combination $`\omega_N`$ of the coefficients of that degree satisfy $`N^b\|\omega_N\|\to\infty`$. The trivial mark is permitted. The box, list and accuracy may affect all the choices in (2).

Require for **each** fixed-complexity polynomial nilmanifold test $`\psi_N`$ of absolute value at most one

```math
\limsup_N\frac1N\left|\sum_{1\le j\le CN}
(f_{D,N}(j)-H_{D,N}(j))\psi_N(j)\right|\le\eta. \tag{3}
```

Use the test class in [Colored factors](../colored-factors/one.md#1-splitting-a-horizontal-test). In particular the test in (3) has no restriction on the primes or polynomial coefficients it uses. The order of quantifiers requires a single approximation working against every fixed complexity. We can equally allow extraction on a further subsequence of each subsequence for the simultaneous countable choices above.

**Theorem.** Under (1) and the test assumption, the limiting lower fraction of labels is strictly greater than $`.801`$. When (2) can always omit its congruence input, this fraction is strictly greater than $`.912`$.

For instance the hypothesis applies if membership can be approximated on each box in normalized $`L^1`$ by (2) at each accuracy. Indeed at the multiple $`dj`$ the scalar coefficient of degree $`b_l`$ acquires the factor $`d^{b_l}`$. Take the product of the finitely many targets and absorb the factors into the rational directions, keeping the same list of independent scalars. The error on the multiples is at most the original sum of absolute errors. This covers measurable profiles of real position and one $`p`$-adic index obtained by limits of fixed box and congruence tests in normalized symmetric difference. It permits, for example, tests on several independent irrational polynomial phases, with continuity boundaries of measure zero in the corresponding joint law.

The restriction on primes is substantial. The argument does not transfer to an unrestricted system of congruence tests or to masks with arbitrary dependence on every principal level.

## 2. Diagonal inequality

We deduce an inequality on the ordinary density profile. Along any subsequence pass further so that the measures

```math
N^{-1}\sum_{j\in A_N}\delta_{(j/N,j)}
```

converge weakly on compacta of $`\mathbb R_{>0}\times\mathbb Z_p`$. Their limit is $`F(x,a)\,dx\,da`$ with $`0\le F\le1`$ and $`da`$ Haar probability, by comparison with unrestricted Riemann sums on fixed residue classes. Its total mass is the limiting label fraction by (1) and the trivial estimate near zero. When (2) omits congruence inputs we use just the real profile $`F(x)`$.

Write $`\alpha`$ for a Haar unit in $`\mathbb Z_p^\times`$. We prove

```math
\sum_{m\ge1}\mathbb E_\alpha F(ms,m\alpha)
\ \ge\ \min(13,\lfloor 1/s\rfloor)
  \quad\text{for a.e. }0<s<1. \tag{4}
```

The argument in the case without congruence inputs omits the $`p`$-adic variables throughout.

### One-line information

Use the usual unimodular frame on the columns $`(j,n)`$ with physical coordinates $`(j/N,N(j\theta+n))`$, including all principal levels. Take uniform time modulo $`N!`$ as in the cited observation results. Take a joint limit in compact charts, with the original colors $`b_N`$ and the structured extension of [Colored factors, Theorem 1](../colored-factors/README.md#2-joint-observations). Include the coefficient observations at sufficiently divisible levels for all the approximations (2), using a countable family of boxes and accuracies. They can be included by [interpolation](../ray-colors/colors.md#4-reading-coefficient-tests-as-column-colors). Call all the ordinary and structured data $`\mathcal Z`$.

Given $`\mathcal Z`$ the colors on distinct rational lines are independent, with multiples on each line read jointly. For a primitive integral position $`c`$ of positive physical horizontal coordinate $`x_c`$ in a chart, let $`G_D(c)`$ be the conditional probability that every multiple $`dc`$, $`d\in D`$, has bit zero. On a compact chart where $`x_c\in(0,C)`$ this probability is approximated in $`L^1`$, to a cost tending to zero with $`\eta`$, by the limiting observation of (2) at $`c`$.

Indeed the splitting in [Colored factors §1](../colored-factors/one.md#1-splitting-a-horizontal-test) gives a bounded function $`g_N`$ approximable in box $`L^2`$ by polynomial nilmanifold tests of fixed complexity at every accuracy, and $`f_{D,N}-g_N`$ is orthogonal to every such test. The conditional probability is the limit of $`g_N`$ by [the conditional bit calculation](../colored-factors/one.md#5-conditional-bits). We have

```math
\limsup_N N^{-1}\sum_{1\le j\le CN}|g_N(j)-H_{D,N}(j)|^2\le2\eta. \tag{5}
```

To see this, test their difference against $`g_N`$ and $`H_{D,N}`$, approximating $`g_N`$ by $`[0,1]`$-valued tests to arbitrarily small fixed box error. Real position in a box and fixed congruence classes can themselves be read by Lipschitz tests on tori, embedding the position interval strictly inside one period. Use (3) on each of the two tests and the residual orthogonality. The same box-to-chart argument as in the cited source gives the $`L^1`$ claim by Cauchy–Schwarz. The identical conclusion holds at any fixed positive integral multiple of $`c`$, with $`G_D`$ there meaning $`G_{d D}(c)`$ for that multiple $`d`$. Indeed the residual remains orthogonal after restriction to multiples, by imposing a congruence and substituting the index divided by $`d`$, and the box error on multiples is bounded by the error on the larger box.

In particular $`G_D(c)`$ is measurable from the ordinary horizontal information and the restrictions of these countably many coefficient observations to that line. In frame coordinates let $`a_c`$ be the original $`p`$-adic horizontal index of $`c`$. In the ordinary chart the observation of (2) has the form

```math
H_D(x_c,a_c\bmod p^a,z(c)\Gamma) \tag{6}
```

for the coefficient polynomial $`z`$ expressed in frame coordinates. This is [Nilpotent coefficients, formula (3)](../nil-marks/coefficients.md#2-the-observation), with no outer corrections. In particular its only ordinary inputs are $`x_c,a_c`$.

### One-line marginals

For an approximation let $`h_D(x,a)`$ be the average of (6) over the coefficient variable. Conditional on the ordinary frame and all its levels, $`z`$ has Haar probability on $`U/\Lambda`$ by [the joint coefficient law](../nil-marks/coefficients.md#3-the-limiting-measure). For a primitive $`c`$, its restriction $`R_c z`$ to the whole line $`X=v c`$ has Haar law on a one-variable quotient $`U'/\Lambda'`$ by [restriction to a line](../line-blocking/fibers.md#1-restricting-a-polynomial-to-a-line). Thus $`h_D`$ is independent of the position, with only the displayed inputs. This holds for a multiple $`rc`$ too, since substitution $`v\mapsto rv`$ is a surjective group homomorphism taking $`\Lambda'`$ into itself, hence preserves quotient Haar measure.

For clarity, $`h_D(x,a)\,dx\,da`$ is also the weak limit of the original horizontal measures with weights $`H_{D,N}`$ on the box. To verify this, multiply a test compactly supported in the horizontal interior by a continuous compactly supported function of the vertical coordinate of integral one. Sum over all lattice points and integrate in time. For each original positive $`j`$ the sum over vertical indices has mean $`1/N`$ by the uniform time choice. These sums can pass to the lattice limit. On compact frame sets they are bounded sums on charts. To bound the discarded part, suppose a shortest nonzero vector has length less than $`\epsilon`$ and the window has bounded norm and horizontal coordinate at least $`c_*>0`$. For small $`\epsilon`$ all window vectors lie on that line by the integral determinant, and are positive multiples $`r\ge c_*/\epsilon`$ of some lattice vector. For fixed $`r`$ the expected number of such multiples is $`O(1/r^2)`$ by shrinking both window coordinates by $`r`$, using at most $`O(N/r)`$ positive indices and vertical expectation $`O(1/(Nr))`$ per index. This gives uniform integrability. Now average the limiting mark at each position and use the same uncolored calculation with the continuous test multiplied by $`h_D`$. This proves the assertion, first on finite congruence levels and then for all continuous tests.

Write $`L_D(x,a)\,dx\,da`$ for the weak limit of the horizontal measures with weights $`f_{D,N}`$, passing further for the countable list. By (3) and approximation of bounded measurable tests in $`L^1(dx\,da)`$ by continuous real and finite-level tests of the same bound,

```math
\int_0^C\int |h_D-L_D|\,da\,dx\le\eta. \tag{7}
```

Here both densities are bounded by one, and real Lipschitz functions and finite residue tests can be used in (3). In particular $`L_{\{1\}}=1-F`$. The collection $`L_D(x,a)`$ gives the joint void probabilities of a law on the bits indexed by positive integers for almost every $`(x,a)`$. This follows by inclusion-exclusion and positivity of the corresponding horizontal pattern measures, followed by consistency. The mean of bit $`m`$ is $`F(mx,ma)`$ when the mean is taken at the original horizontal input $`(x,a)`$. In the no-congruence case, this last statement uses approximation at the multiple as below.

Indeed for every position $`c`$ with positive physical horizontal coordinate we have

```math
\mathbb E(G_D(c)\mid\text{ordinary data})=L_D(x_c,a_c).
\tag{8}
```

At a fixed position in a compact chart, the marginal density of $`x_c`$ is bounded by smooth coordinates, and $`a_c`$ has bounded density relative to Haar measure. For a primitive $`c`$ the index is the first coordinate of a uniform primitive $`p`$-adic vector. For a multiple $`rc`$ this distribution is multiplied by $`r`$ and still has bounded density. This proves (8) by (5) and (7) on compact horizontal subintervals. At a primitive position, this density is also bounded below by a positive constant, since the other coordinate can be a unit. Any given compact horizontal interval in $`(0,\infty)`$ can be treated with ordinary charts whose combined density of $`x_c`$ is bounded below there, by varying the real frame around each value. Apply (8) to $`c`$ and $`mc`$ to get $`L_{\{m\}}(x,a)=1-F(mx,ma)`$ almost everywhere in both versions.

One further point is needed for errors. For any fixed approximation (6), the conditional mean absolute error given ordinary data depends only on $`x_c`$ and the **full** profinite original horizontal index $`\widehat a_c`$. Indeed replace $`G_D(c)`$ by the limit of finer (6) observations. For any two approximations use [joint reduction](../nil-marks/reduction.md#3-reduction-along-the-lower-central-series) of their product. All additional ordinary inputs are functions of $`x_c`$ or residues of $`\widehat a_c`$. The remaining restriction is Haar, by the same coefficient law. This proves measurability by passage to the $`L^1`$ limit. In particular the error bound $`O(\sqrt\eta)`$ transfers to any ordinary distribution for which $`(x_c,\widehat a_c)`$ has density bounded by a fixed multiple of

```math
1_I(x)\,dx\,d\nu_c,
```

where $`I`$ is a fixed compact horizontal subinterval of $`(0,C)`$ and $`\nu_c`$ is the ordinary unrestricted law of $`\widehat a_c`$ at that position. Indeed combine finitely many compact charts with horizontal density bounded below on $`I`$, including all principal levels. Their joint index law is independent of the real coordinates. This argument needs no lower bound on the density of $`\nu_c`$ relative to unrestricted profinite Haar.

## 3. Concentrating a coefficient fiber

In a chosen chart fix a finite list of simultaneous approximations from (2) and the corresponding coefficient law on $`U/\Lambda`$. Use [the scaled logarithm coordinates](../line-blocking/fibers.md#1-restricting-a-polynomial-to-a-line) grouped in increasing lower central depth. Thus in each degree $`b`$ the monomials in $`X_1,X_2`$ occur with every basis direction of $`V_b`$, and the lattice uses integral coordinates. Haar measure is obtained by independent coordinates uniform in $`[0,1)`$. For $`0<\xi<1`$ leave all the coordinates of $`X_1^b`$ uniform in $`[0,1)`$ and take every other coordinate independent uniform in $`[0,\xi)`$. This is an absolutely continuous change of measure, with density $`h(z)`$ say, in frame coordinates.

For every primitive $`c=(m,n)`$ with $`m\ne0`$, the law of $`R_c z`$ is unchanged. In a central block the reduced output coordinates, modulo one, have the contributions $`m^b`$ times independent uniform coordinates, plus terms determined by the other monomials and earlier blocks. Thus every output block is uniform independently of all predecessors. At the same time, as $`\xi\downarrow0`$, the evaluations at $`(m,n)`$ and $`(m,0)`$ become arbitrarily close for all positions in a fixed finite set. Use representatives on the closed coefficient cube and the continuity of evaluation.

The change of law also preserves the joint conditional law given the ordinary data of **all** the observations (6) on this one line and its multiples, including every finer approximation. To see this, include finitely many other approximations. In the joint reduction keep the independent scalar list of our chosen approximation first and keep its expression unchanged. This is possible by [retention of previous scalars](../nil-marks/reduction.md#2-independent-scalar-coefficients), performing the lower central reductions in the added factors alone. Write $`\widetilde U`$ for the joint coefficient group. Its projection $`\sigma:\widetilde U\to U`$ is surjective since the generators project to the original generators. Use sufficiently divisible levels that the projection maps the joint lattice into $`\Lambda`$ and all required marks are readable. These joint observations may be included for the countably many choices at the initial subsequence extraction.

Restriction to $`c`$ maps either lattice onto its corresponding one-variable lattice. A section is obtained by composing with an integral linear form $`\ell`$ with $`\ell(c)=1`$. Moreover

```math
\sigma(\ker R_c|_{\widetilde U})=\ker R_c|_U.
```

Indeed lift an element of the latter kernel and multiply on the right by the inverse of the section of its restriction. The section commutes with projection. On either quotient the left action of the kernel is transitive on every restriction fiber, since one may first adjust representatives on the right using lattice surjectivity. Consequently, conditional on the restricted joint polynomial, the projected variable $`z`$ has uniform law on its own restriction fiber. For details, disintegrate quotient Haar measure first over the joint restriction. Almost every resulting conditional probability is invariant by a countable dense subgroup of the joint kernel, hence by that kernel. Its projection is invariant under the whole coarse kernel and therefore is the unique invariant probability on that compact homogeneous fiber. The same holds for the original coarse disintegration.

It follows that

```math
\mathbb E[h(z)\mid R_c\widetilde z,\text{ordinary data}]=1.
```

Indeed the corresponding conditional average on the coarse fiber is one by preservation of the coarse restriction law. All the added marks on that line are functions of the joint restriction and ordinary inputs. This proves the assertion, passing to the countable family by cylinder sets. In particular the change preserves (8), all the one-line error bounds, and the full joint law of the $`G_D`$ on each given line conditional on ordinary data. It need not preserve the joint law across distinct lines. Because the density is measurable in $`\mathcal Z`$, conditional laws given $`\mathcal Z`$ are unaltered.

## 4. Ordinary frame changes and the tail

Fix $`0<s_0<s_1<1`$. Take $`s,t`$ independent uniform on $`[s_0,s_1]`$ and $`[0,1]`$ and $`u`$ independent uniform on $`[0,\xi]`$, for $`\xi>0`$ sufficiently small in terms of $`s_0`$. Use the frame

```math
M=\begin{pmatrix}1&u\\0&1\end{pmatrix}
\begin{pmatrix}s&0\\t/s&1/s\end{pmatrix},\qquad
M\binom mn=\binom{ms+u z}{z},\qquad z=\frac{mt+n}{s}. \tag{9}
```

Here $`z`$ in (9) denotes a vertical coordinate. This law is absolutely continuous relative to real Haar, since these three parameters give smooth coordinates on the positive bottom-right chart. Its image is compact. Use local frame lifts on finitely many charts, allowing repeated projected frames with their specified lifts.

The profinite horizontal indices of the two basis columns are the first row of a Haar integral determinant-one matrix at every level. Thus they have the product over primes of uniform primitive row laws. At the prime $`p`$ only, replace this row by independent $`\alpha`$ uniform on $`\mathbb Z_p^\times`$ and $`\gamma`$ uniform on $`p^L\mathbb Z_p`$, with $`L\ge1`$. Keep the ordinary conditional law of all other coordinates. This remains absolutely continuous for every fixed $`L`$, and the index at $`c=(m,n)`$ is now $`a_c=m\alpha+n\gamma`$. Omit this change when there is no congruence input.

A candidate column has positive horizontal coordinate and $`|z|\le1`$. Necessarily $`m\ge1`$, since $`m=0`$ with $`n\ne0`$ would have $`|z|>1`$. Conversely all $`m\ge1`$ with $`|mt+n|\le s`$ are candidates. For any fixed such position the ordinary comparison from §2 applies uniformly as $`\xi\downarrow0`$ and $`L\to\infty`$, restricting to the event of candidacy. Indeed $`x_c=ms+uz`$ is in a compact interval in $`(0,\infty)`$ and $`\partial_s x_c=m-u z/s\ge m/2`$ there. The $`p`$-adic variable $`m\alpha+n\gamma`$ has density at most $`2p^{v_p(m)}`$ by convolution, supported on multiples of $`\gcd(m,n)`$. On this support the original $`p`$-density is bounded below by a positive constant as in (8), and all other prime laws are unchanged. The same comparison holds for $`(m,0)`$ even when its vertical coordinate is unrestricted, by taking $`\xi`$ small enough that $`s+ut/s`$ has derivative at least $`1/2`$.

With the ordinary change made, we may still apply the coefficient change of §3 in this frame. Write $`\mathbb E_*`$ for expectation under both changes. For every fixed $`T`$ the following comparisons hold simultaneously with arbitrarily small mean total error on the candidate events for $`1\le m\le T`$.

```math
G_D((m,n))\ \simeq\ G_{mD}((1,0)). \tag{10}
```

Here the positions $`(m,n)`$ can be taken primitive and the $`D`$ range over any fixed finite family. Indeed apply (6) on one sufficiently large fixed box to the readings at $`(m,n)`$ and $`(m,0)`$, with one common approximation, and use its coefficient change. The mean errors are $`O_T(\sqrt\eta)`$ for a given family by the preceding comparison and §3. For fixed approximations the two readings become equal in the limit as $`\xi\downarrow0`$ and $`L\to\infty`$. Their horizontal coordinates approach $`ms`$, their residues eventually agree and the coefficient evaluations approach each other. Choose the approximation accuracy first and then the two change parameters. No uniform bound on the change-of-measure density is needed.

### A uniform tail bound

The expected number of actual hits at candidates with $`m>T`$ under these changes is $`o_{T\to\infty}(1)`$ uniformly in the approximations, $`L`$ and small $`\xi`$. By (8) and §3 the summands conditional on the ordinary data are exactly $`F(ms+u z,m\alpha+n\gamma)`$. Let $`\rho_{m,n,L}`$ be the density of the second input with respect to Haar. For fixed $`m,n`$ the possible $`t`$ have length at most $`2/m`$, and $`-m-1\le n\le1`$. Integrating in $`s`$ first, the derivative bound above gives an upper bound for the tail of the form

```math
C\int_{x>cT}\int F(x,a)
\sum_{m\asymp x}\frac{1}{m^2}
\sum_{n=-m-1}^{1}\rho_{m,n,L}(a)\,da\,dx, \tag{11}
```

with constants depending only on $`s_0,s_1`$. In the case with no congruences use density one.

The double sum is uniformly bounded. Put $`h=L+v_p(n)`$, with $`v_p(0)=\infty`$. If $`v_p(m)<h`$, then

```math
\rho_{m,n,L}(a)\le2p^{v_p(m)}1_{v_p(a)=v_p(m)}.
```

For any fixed finite depth $`e=v_p(a)`$ there are at most $`O(x/p^e)`$ possible $`m`$, which pays for the density, and $`O(x)`$ choices of $`n`$. If $`v_p(m)\ge h`$, then $`h<\infty`$ and the density is at most $`p^h`$. For each $`h\ge L`$ there are $`O(x/p^h)`$ choices of $`m`$ and $`O(x/p^{h-L})`$ of nonzero $`n`$. Sum the resulting geometric bound. This proves the claim by integrability of $`F`$.

## 5. A common list of multiples

In the lattice limit there is a hit almost surely. Indeed the finite-$`N`$ miss probability tends to zero, the candidate tests for a bounded horizontal window pass to the limit by ordinary boundary nullity, and the expected number outside that window tends uniformly to zero by (1). Also the expected count is finite by the uniform bound $`2|A_N|/N\le2`$ and monotone convergence. Given $`\mathcal Z`$, rational lines are independent and their conditional hit probabilities have finite sum almost surely. Therefore some line has conditional hit probability one almost surely. Otherwise the product of the line miss probabilities would be positive. All these almost-sure assertions persist under the absolutely continuous changes made above.

Truncate the candidate list at $`m\le T`$. Group the resulting positions by primitive line representatives $`c=(m_0,n_0)`$ with $`m_0>0`$, and write $`D_c`$ for the positive multiples of $`c`$ present on that line. The minimum of $`G_{D_c}(c)`$ over the represented lines, with empty minimum one, is bounded by the conditional expected number of tail hits. Indeed on any conditionally certain line an initial miss needs a tail hit. This also applies if that line has no initial candidate.

Put $`P=(1,0)`$ and

```math
J_T(s,t)=\{1\le m\le T:\|mt\|\le s\}.
```

Every $`m_0D_c`$ lies in $`J_T`$. Thus $`G_{J_T}(P)`$ is at most the minimum of $`G_{m_0 D_c}(P)`$ over those same lines, taking $`G_\emptyset=1`$. By (10) and (11) its changed expectation is at most the uniform tail bound plus arbitrarily small error. By (8) and §3 this expectation is exactly

```math
\mathbb E L_{J_T(s,t)}(s+ut/s,\alpha).
```

Let the horizontal displacement tend to zero with $`T`$ fixed, using the order of choices in (10). The last expression converges to $`\mathbb E L_{J_T(s,t)}(s,\alpha)`$. This follows by $`L^1`$ approximation by continuous functions for the finitely many $`J_T`$, using the derivative bound for $`s+ut/s`$ and the bounded density of the unit law. Sending $`T`$ to infinity, the resulting expectations tend to zero.

Consequently, for almost every $`s,\alpha`$, a bit sequence with the joint law of §2 selects a subset of the positive integers such that

```math
\|mt\|\le s\quad\text{for some selected }m
  \quad\text{for almost every }t.
```

Indeed take $`t`$ uniform independently of the bit sequence conditional on $`s,\alpha`$ and use monotone convergence and Fubini. Its expected cardinality at $`s,\alpha`$ is $`\sum_{m\ge1}F(ms,m\alpha)`$. This is integrable on the chosen interval of $`s`$ by the same first case of the calculation for (11), now summing the densities of $`m\alpha`$ with weights $`1/m`$ after the change $`x=ms`$.

We invoke the computer-assisted finite cases of the Lonely Runner conjecture through twelve nonzero speeds as an external input [Sungkawichai and Trakulthongchai, Theorem 1.3](https://arxiv.org/pdf/2604.23906#page=2). For $`k\le12`$ selected speeds there is a time with distance at least $`1/(k+1)`$ for all of them. If $`k<\min(13,\lfloor1/s\rfloor)`$, then $`1/(k+1)>s`$ except at reciprocal integers, giving an open interval of misses. An empty list misses everywhere. Thus almost every list has at least the required size. Taking expectations and exhausting $`0<s<1`$ proves (4).

The [weight calculation](weights.md) converts (4) to the claimed lower bounds.
