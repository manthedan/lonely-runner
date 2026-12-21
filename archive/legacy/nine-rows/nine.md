# Nine rows and two successive eliminations

[Main results and proof index](README.md)

We prove Theorem 1 of [the main results](README.md). The thresholds for two omissions from [the compatible sign argument](compatible.md) give

```math
\boxed{\displaystyle\beta=\frac{8+t_7+t_8}{5}
  =\frac{78718438967}{28679389425}},\qquad
  t_7=\frac{28193}{9665},\qquad t_8=\frac{1665778}{593469}.
```

We also use the [projected determinant](tangent.md#4-consequences) for a single omission, with

```math
\sigma_6=\frac{1859}{635},\qquad
\sigma_7=\frac{236321}{84021},\qquad
\sigma_8=\frac{65383}{23947}.
```

Here $`\sigma_8<\beta<t_8<t_7<3`$. We call a family large when its weight is at least $`N^{2-o(1)}`$. Write $`\mu,\alpha`$ for limiting exponents of triple height and relation height, taking joint dyadic bands and subsequences.

## 1. Weighted comparison

Assume a family of weight $`N^{2-o(1)}`$ with limiting exponents $`\mu>\beta`$, or $`\mu=\beta`$ and $`\alpha<1`$. Follow [the initial reduction](../height-cap/main.md#1-reduction-to-a-large-family) with the updated cutoff. Put

```math
d=3-\mu,\qquad t=1-\alpha,\qquad L=2\alpha+1-\mu=d-2t.
```

Thus $`0\le2t\le d<0.256`$. To work below $`11/4`$ we use the stronger cofactor bounds in [the prime calculation](../prime-cells/raw.md#2-a-prime-in-each-coefficient). If every cofactor exponent is positive, each is at most $`L/2`$. Otherwise each is at most $`t`$. Thus $`\gamma_b,\gamma_c<1/4`$. All estimates (2) in the initial reduction remain valid, with $`R_c\ge\mu-2>1/2`$, and the subpower gcd estimates hold. For the [ratio estimate](../height-cap/main.md#3-looking-from-the-columns) at a modulus of exponent $`U>L`$, the same proof bounds one residue after deletion of simultaneous repeats by an exponent

```math
v=\max(2\alpha-1+L-U,\gamma_b,\alpha-R_c+\gamma_c)<2\alpha-1.
```

Indeed $`2\alpha+2\gamma_b<5/2<\mu`$ ensures uniqueness in the case of a repeated numerator prime. Also $`2\alpha-1>1/2`$ and $`t+\gamma_c<1/2<R_c`$.

In particular no upper bound of $`1/4`$ on $`U`$ is required. We recall that at fixed $`x,G`$ the rows are $`y`$, the columns are $`z`$, the slope is $`R=B/C`$ and the scaled weights satisfy $`0\le g\le1`$ and $`\sum_y g\le N^{\alpha+o(1)}`$.

Here is the criterion used throughout. Take $`k`$ ordered row positions at $`x,G`$, with common column $`z`$ and weight given by the product of the $`k`$ scaled entries $`g(x,G,y_j,z)`$. Initially allow repetitions. By [the restriction on row tuples](tangent.md#1-a-restriction-on-the-row-labels) keep incidences of total weight at least $`N^{2+k\alpha-o(1)}`$ passing the tests there on every subtuple. Use these tests also when forming each local list, solely on the positions being considered and their subsets. Choose successive distinct primes with product $`Q`$ of limiting exponent $`U>L`$, retaining a fixed fraction of incidence weight with $`X`$ and all $`B,C`$ units, and fix distinct positions $`i,r`$. At each prime record some of the ratios $`R_j/R_r`$, never using $`j=i`$. The set of recorded positions at each prime must be fixed on the retained family. If the prime exponents are $`v_a`$ and at most $`s_a`$ ratios are recorded at step $`a`$, put $`S=\sum_a s_a v_a`$. It suffices that

```math
kt+S<1,\tag{1}
```

and that given $`x,G`$, all $`k`$ row labels and these records there are only boundedly many possibilities for $`R_i/R_r\bmod Q`$.

Indeed [the grouping argument](../jet-height/nested.md#4-comparing-rows-and-columns) now uses at most $`N^{k+S+o(1)}`$ groups, keyed by all the labels except $`y_i`$ and by the records. Each base column contributes to just one record given those $`k-1`$ labels. The weight over the groups after choosing one residue at each extension label is at least $`N^{2+k\alpha-o(1)}`$, by the power mean and bounded recovery. The corresponding base masses sum to at most $`N^{2+(k-1)\alpha+o(1)}`$. Consequently some group satisfies both

```math
D_0\ge N^{2-kt-S-o(1)},\qquad D_0\ge A_0N^{\alpha-o(1)}
```

in the notation there. For the base sum use the unrestricted $`k-1`$ positions, omitting all tests involving the missing position. Indeed summing the product of these $`k-1`$ weights over base tuples gives at most $`\sum_{x,G,z}(\sum_y g)^{k-1}\le N^{2+(k-1)\alpha+o(1)}`$. Here $`a_z`$ is that base product on the prescribed record, $`A_0=\sum_z a_z`$, and $`D_0=\sum_{y,z}a_z b_{yz}`$ with $`b_{yz}`$ the last row weight on the retained extensions. The first inequality makes simultaneous repeats of the two coefficient primes negligible in Cauchy's inequality, by the last bound of (2) in [the initial reduction](../height-cap/main.md#1-reduction-to-a-large-family). For each remaining pair of columns, all contributing rows give the same slope ratio modulo $`Q`$, determined by the reference row. Thus the second inequality contradicts $`D_0^2/(2N)\le A_0^2N^{v+o(1)}`$.

We use the [preparation of lists](../jet-height/nested.md#2-preparing-a-list-of-equations) for either determinant result. Each column is assigned an equation for which every active partial derivative is nonzero. The equation can be taken irreducible over $`\mathbb Q`$ by factoring during this preparation. Its support, meaning its set of active positions, has at least two elements. The entire list is bounded in size and degree with integer coefficients of polynomial magnitude. At each stage choose the new prime *after* assigning the current list members. As in [the successive covers](../jet-height/nested.md#3-three-successive-covers), averaging preserves a fixed fraction of the weight with all needed units and with every active derivative of each current equation a unit. One can impose this also on any bounded number of earlier equations. Every required nonzero value is a rational of polynomial height. All lists used for a new modulus are fixed once for the given row labels and the specified earlier projective class on the relevant rows. Thus a bounded list of possible earlier classes gives a bounded list of new equations. Given the normalized argument values at all but one active position of an equation modulo the new prime, there are boundedly many possible values at that position, by homogeneity and the unit derivative test.

## 2. The nine-row construction for $`0\le t\le1/128`$

Start with nine ordered positions. For each of their eight-position subsets apply the derivative determinant with $`P=1`$, since $`\mu>\sigma_8\alpha`$. After preparing the lists, each actual incidence is assigned one equation of support at most seven on each of these nine subsets.

**Initial alternative.** We can assign either a single prepared equation of support at most six, or an eight-position set $`S_0`$ with prepared equations on **each** of its seven-position subsets, using all seven positions there. The choices for fixed labels come from bounded lists.

To see this, assume each assigned support has size seven. Each possible seven-set lies in exactly two eight-sets of the nine. Therefore at least five distinct seven-sets occur among the assigned supports. Counting the two incidences of each with eight-sets gives at least ten incidences among nine eight-sets. Some eight-set $`S_0`$ thus contains two distinct assigned supports. Write these supports as $`S_0\setminus\{a\}`$ and $`S_0\setminus\{b\}`$. Their equations are irreducible and nonassociate over $`\mathbb Q`$, since they have different supports. For each $`j\in S_0\setminus\{a,b\}`$ eliminate position $`j`$ between these two equations. Their resultant is a nonzero homogeneous polynomial on $`S_0\setminus\{j\}`$ vanishing at this column. Indeed both depend on the eliminated variable and remain relatively prime over the rational function field in the others by Gauss's lemma. Prepare the resulting lists again. If at the column any resulting support has size at most six, use the first alternative. Otherwise this gives the second alternative. Taking all possible initial list choices gives bounded lists independent of the column.

Keep a single alternative at constant cost. Any finite pattern of supports and recorded positions used below can likewise be fixed on a constant fraction. All nine labels except the missing one are charged in the grouping criterion, even when fewer labels occur in the current equations.

### A support of at most six at the start

For small fixed $`\zeta>0`$ put

```math
u=(\sigma_6\alpha-\mu)_++\zeta,\qquad U=L+2\zeta.
```

Then $`0<u<U`$ since $`\mu+L=1+2\alpha>\sigma_6\alpha`$. Choose two primes of exponents $`u,U-u`$. Use the prepared equation on its support $`I`$ at the first prime. If $`|I|=6`$, apply the derivative determinant at the next step on $`I`$ with the first prime as modulus. It gives a prepared equation on at most five positions. Otherwise keep the earlier equation. Taking the missing and reference positions in the final support and recording the other active positions at each step gives bounded recovery by nesting. This costs $`S\le4u+3(U-u)=3U+u`$. At zero margin,

```math
9t+3L+(\sigma_6\alpha-\mu)_+
  \le 3(3-\beta)+\frac3{128}+\sigma_6-\beta<0.972.
```

Thus (1) holds for small enough $`\zeta`$.

### An equation on every seven-set of the same eight-set

Now take

```math
u_1=(t_8\alpha-\mu)_++\zeta,\qquad
u_2=(t_7\alpha-\mu)_++2\zeta,\qquad U=L+3\zeta.
```

Then $`0<u_1<u_2<U`$. Choose three primes $`\ell_1,\ell_2,\ell_3`$ of exponents $`u_1,u_2-u_1,U-u_2`$.

1. At the first prime require the unit tests on every assigned equation on the seven-sets of $`S_0`$.
2. In the projective class on $`S_0`$ modulo $`\ell_1`$, apply (1) of [the two-omission result](compatible.md) on eight positions, since $`\mu+u_1>t_8\alpha`$. Obtain a prepared equation $`J`$ on $`I\subset S_0`$ with $`|I|\le6`$. At $`\ell_2`$ require the unit tests on this equation and the seven-set equations from step 1.
3. If $`|I|=6`$, add one position $`a\in S_0\setminus I`$, giving $`K=I\cup\{a\}`$. In the projective class on $`K`$ modulo $`\ell_1\ell_2`$ apply the two-omission result on seven positions since $`\mu+u_2>t_7\alpha`$. This gives a prepared equation on $`I'\subset K`$ of size at most five. If $`|I|\le5`$, keep $`J`$ and set $`I'=I`$. Require the corresponding unit tests at $`\ell_3`$.

Choose distinct $`i,r\in I'`$ with $`r\in I`$. This is possible since $`|I'|\ge2`$ and at most one of its elements is outside $`I`$. We describe the records and bounded recovery, always normalizing by $`R_r`$.

* At $`\ell_1`$ choose any $`b\in S_0\setminus\{i,r\}`$ and record the ratios for the five positions of $`S_0\setminus\{b,i,r\}`$. The equation omitting $`b`$ recovers $`i`$ and that omitting $`i`$ recovers $`b`$. Thus the whole projective class on $`S_0`$ is known up to a bounded list, given all nine labels.
* At $`\ell_2`$ if $`|I|\le5`$ simply record $`I\setminus\{i,r\}`$ and recover $`i`$ by $`J`$. For $`|I|=6`$ and $`i\in I`$, record $`I\setminus\{i,r\}`$, recover $`i`$ by $`J`$ and then $`a`$ by the seven-set equation on $`K`$. If $`i=a`$, choose $`j\in I\setminus\{r\}`$, record $`I\setminus\{j,r\}`$, recover $`j`$ by $`J`$ and then $`i`$ by the equation on $`K`$. This uses at most four recorded ratios in every case. In particular if step 3 uses $`K`$ then its whole previous projective class is now available up to bounded lists.
* At $`\ell_3`$ record $`I'\setminus\{i,r\}`$ and use the final equation to recover $`i`$. This needs at most three recorded ratios. The Chinese remainder theorem gives bounded recovery modulo $`Q`$.

All pivots and reference choices can depend on the final support pattern before retaining one pattern on a fixed fraction of the weight. In particular no equation or label depending on the missing position needs to be recorded. The bounds here yield $`S\le3U+u_1+u_2`$. At zero margin the cost is

```math
3(3-\mu)+3t+(t_7(1-t)-\mu)_++(t_8(1-t)-\mu)_+.\tag{2}
```

It is strictly decreasing in $`\mu`$. At $`\mu=\beta`$ both positive parts are active throughout $`0\le t\le1/128`$, and (2) equals $`1-(t_7+t_8-3)t`$. Thus it is strictly below one in every case we need. Choosing $`\zeta`$ small gives (1).

## 3. The other coefficient exponents

For $`1/128\le t\le1/12`$ take the [eight-row construction](../jet-height/nested.md#3-three-successive-covers) using the local restrictions and projected determinant thresholds above, with

```math
u_1=(\sigma_7\alpha-\mu)_++\zeta,\qquad
u_2=(\sigma_6\alpha-\mu)_++2\zeta,\qquad U=L+3\zeta.
```

The ratio bound in Section 1 suffices here. The zero-margin cost is

```math
3(3-\mu)+2t+(\sigma_6(1-t)-\mu)_+
  +(\sigma_7(1-t)-\mu)_+.
```

It decreases with $`\mu`$ and is convex in $`t`$. At $`\mu=\beta`$ it is below $`0.988`$ and $`0.933`$ at the respective endpoints. Thus we have (1) for sufficiently small $`\zeta`$.

For $`t\ge1/12`$, $`\sigma_6\alpha\le11\sigma_6/12<\beta`$. Take six positions and the derivative determinant at modulus one to obtain a prepared equation on at most five positions. Use one prime of exponent $`U=L+\zeta`$, taking the missing and reference positions inside this support and recording at most three ratios. The zero-margin cost is $`6t+3L=3(3-\mu)<1`$, which again suffices.

This excludes every large family under consideration. The weighted upper-tail estimate with a fixed power saving follows by the same subsequence argument as in the preceding height bound. The proof includes the equality assertion.

## 4. A linear bound near the endpoint

For the [application to almost covers](endpoint.md) consider any large family with

```math
\beta-2^{-13}\le\mu\le\beta.
```

The projected determinant with eight rows remains available since $`\sigma_8<\beta-2^{-13}`$. The early small-support case, middle eight-row cases and six-row case remain strictly below cost one. Indeed each displayed zero-margin cost increases by at most $`5\cdot2^{-13}`$ from the bounds at $`\beta`$, and $`11\sigma_6/12<\beta-2^{-13}`$. The ratio argument still applies.

Thus we must have $`t\le1/128`$ and the main cost (2) at least one. Both positive parts are active since $`127t_8/128>\beta`$. Expanding the cost gives

```math
1\le1+5(\beta-\mu)-(t_7+t_8-3)t,\qquad
\boxed{\displaystyle 1-\alpha\le
  \frac{28679389425}{15623782232}(\beta-\mu)
  \le1.836(\beta-\mu).}
```

The same dyadic restriction argument as for the height bound gives a power saving in the weighted setting for every fixed positive violation of this last inequality.
