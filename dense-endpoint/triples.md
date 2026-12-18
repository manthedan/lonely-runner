# The dense endpoint beyond four primes

[Main results and proof index](README.md)

Use [the weighted hypotheses](../fourth-stage/README.md#1-weighted-triples) with common height exponents $`\mu=[D]`$, $`\alpha=[h]`$, taking joint dyadic bands on subsequences. Here $`[v]`$ denotes the limiting logarithm of $`|v|`$ to base $`N`$, and a large family has weight at least $`N^{2-o(1)}`$.

**Claim.** There is no large family with $`\alpha=1`$ and $`\mu\ge2.708`$. In particular there is a strict gain on $`b=(5+c_6+c_7+c_8)/5=2.709974204\ldots`$ in the four-prime upper bound, as detailed in Section 6.

## 1. Preparation

The [four-prime estimate](../fourth-stage/recovery.md) already forces $`\mu\le b`$. Label $`x`$ as a largest speed, and put

```math
G=\gcd(x,y,z),\qquad X=x/G,\quad Y=y/G,\quad Z=z/G,
  \qquad AX+BY=CZ.
```

Here $`[X]=\mu`$, all pairwise gcds of $`X,Y,Z`$ are subpower and the coefficients are $`N^{1+o(1)}`$ in absolute value. Use the [weighted reduction](../branches/main.md#1-weighted-reduction). At $`\alpha=1`$ all three cofactor exponents agree by [cofactor comparison](../prime-cells/iteration.md#3-excluding-a-specified-prime), so the orientation with $`x`$ fixed and **either** order of $`y,z`$ is available. Keep all fixed-margin exclusions needed in both orientations, at a slowly vanishing margin. In particular $`(B,C)=N^{o(1)}`$. After common scaling and removing weights below a sufficiently slowly vanishing subpower, we have

```math
N^{-o(1)}\le g(x,G,y,z)\le1
```

on $`N^{3-o(1)}`$ entries, zero elsewhere. There are at most $`N^{1+o(1)}`$ settings of $`x,G`$, since $`G\mid x`$.

At any fixed $`x,G`$ call $`y`$ a row label, $`z`$ a column and $`R(y,z)=B/C`$ the slope on each entry. Fix any $`m`$. An incidence consists of $`x,G`$, an ordered list of $`m`$ row labels and a common column, with all $`m`$ entries present. It has weight the product of the scaled weights. We may equally count incidences, since this changes totals by subpower factors only. The sum of weights for each product-label atom $`BC/(B,C)`$ at a fixed $`x,G,z`$ is at most $`N^{o(1)}`$ as in the weighted reduction. Thus on any required fixed number of slots we may discard the exceptional incidences of [packing](../branches/packing.md) or the [preliminary tests](../branches/main.md#3-incidences-and-lists). Each exclusion with fixed parameters costs at most $`N^{m+2-\eta}`$ incidences for some $`\eta>0`$, also on any subtuple by extending trivially.

## 2. No concentration on six slots

Fix a degree bound $`E`$. Apart from at most $`N^{7-\eta}`$ ordered choices of $`x,G`$ and six rows, every nonzero homogeneous rational polynomial in their six slopes of degree at most $`E`$ vanishes at at most $`N^{1-\eta}`$ common columns, for some fixed $`\eta=\eta(E)>0`$. The same holds transposed. Indeed exchanging $`y,z`$ inverts the slopes, and multiplying by the product of their $`E`$th powers restores a nonzero homogeneous polynomial of bounded degree.

Suppose otherwise along a subsequence. There would be $`N^{7-o(1)}`$ choices of $`x,G`$ and six row labels, each with one vanishing polynomial on $`N^{1-o(1)}`$ common columns. Choose one such polynomial per tuple, with integral coefficients of polynomial height. This is possible by taking one in the nullspace of the relevant evaluation matrix, using a maximal independent row set and clearing the denominators in only these boundedly many rows. Reduce to the bounded [active lists](../jet-height/nested.md#2-preparing-a-list-of-equations) with these same data. Retain $`N^{8-o(1)}`$ incidences marked by the same active support pattern $`S\subseteq[6]`$ of size $`2\le s\le6`$. At each such incidence at least one polynomial on the local list has precisely this support with every participating partial nonzero. The lists depend on the six labels and anchor data only.

### Repetition on many positions

Fix a sufficiently large constant $`H`$. At $`N^{2-o(1)}`$ settings of $`x,G,z`$ we have $`N^{6-o(1)}`$ marked six-tuples. For each such setting replace each slot by $`H`$ labeled positions. There are $`N^{6H-o(1)}`$ choices of these positions for which **every** selection of one in each part is marked. Indeed replace the parts one at a time. For each assignment to the other parts raise the number of valid choices for the new slot to the $`H`$th power, then sum and use the power mean. Repetitions can be discarded at a power saving. Thus these incidences have total weight $`N^{m+2-o(1)}`$ with $`m=6H`$, and all fixed exceptional-tuple exclusions still apply.

### Three primes

Apply the comparison in [the branch argument](../branches/main.md#5-comparison) with successive cumulative prime exponents, before small increasing margins,

```math
c_7-\mu,\qquad c_6-\mu,\qquad 3-\mu.
```

Here $`c_7,c_6`$ are the [four-prime constants](../fourth-stage/README.md). Use respectively four, three and two recorded residues, or fewer. Indeed

```math
S_0=2(3-\mu)+(c_6-\mu)+(c_7-\mu)
  =6+c_6+c_7-4\mu<0.981.
```

With $`\alpha=1`$ there is no charge for fixed $`m`$ in the comparison. Choose distinct primes by averaging as in [the preparation](../branches/main.md#3-incidences-and-lists), requiring all needed units on the bounded lists, including derivatives for the active supports.

At the first prime recover the union of all parts indexed by $`S`$ with $`s-2\le4`$ recorded ratios. Use one support, normalize by one slot and solve for one other. Then change one participating label at a time. All labels are available for forming the lists, including those in the other parts. At the second prime use the [two-omission result](../fourth-stage/recovery.md#1-two-omitted-positions-on-six-rows) with $`k=7`$ on this union. On a sufficiently long fixed subblock there is a common active support pattern on every eight positions, using at most five positions. Indeed color every eight by the support of an available success there or on a contained seven, including a failure color. A long homogeneous failure block is impossible. By [sliding](../fourth-stage/recovery.md#2-the-record-and-the-missing-position) we recover an arbitrarily long fixed subblock with at most three ratios, by taking $`H`$ large enough. Now apply the same result with $`k=6`$ at the final prime, giving an active support on at most four positions and requiring at most two ratios. Local lists at each step use only earlier projective classes already recovered on their positions. All primes can be prepared before the Ramsey selections using the actual earlier classes, then the finite choices of positions and patterns fixed by pigeonholing.

Take the missing and reference positions on the last support. At each earlier stage solve for the missing slot on the initial support if present there and otherwise solve for any available slot, avoiding the missing one in the record. Once the support union is recovered we may change normalization to the chosen reference. This is precisely the missing-label convention in the linked sliding argument. Thus the comparison gives the impossible $`S_0\ge1`$, after taking margins to zero. This proves the claimed nonconcentration.

## 3. Equations on seven coordinates

Fix a large constant $`K`$ to be chosen. Choose one anchor $`x,G`$ with $`N^{2-o(1)}`$ entries at which the Section 2 exceptions cost at most $`N^{6-\eta(E)/2}`$ six-tuples in each orientation, for every fixed $`E`$. To justify the simultaneous choice use a sufficiently slow diagonal over the degree bounds. At each fixed bound the bad anchor settings number at most $`N^{1-\eta(E)/2}`$, negligible even with $`N^2`$ entries at each. For every fixed $`K`$ such an anchor admits $`N^{K+1-o(1)}`$ incidences of $`K`$ row labels and one common column by the power mean. Require each six of the labels to be nonexceptional for all fixed degree bounds by the same diagonal and the trivial extension bound. As usual these diagonal statements mean eventually for each fixed bound. The packing exclusions here hold at each fixed $`x,G,z`$ by the product-label estimate, and can be imposed at this anchor.

We will use $`N^{K-o(1)}`$ ordered $`K`$-tuples with $`N^{1-o(1)}`$ such common columns. On each tuple every list of boundedly many nonzero homogeneous equations of bounded degrees involving at most six slots may be avoided on these columns, with only a power saving cost for the excluded columns. Extend each support to six slots in the tuple and use nonconcentration. These statements are uniform for fixed parameters. We permit subsequences and use the usual interpretation by contradiction for uniform claims, selecting a failing sequence of tuples if necessary.

### A bounded local source

Use the [normal-space construction](../branches/normals.md#2-good-columns-and-short-vectors) at $`P=1`$ on every eight labels, taking fixed $`\mu-2<\delta_0<1`$ and width sufficiently large as in [the initial determinant](../branches/initial.md#1-short-vectors-from-the-first-determinant). There are no good columns since $`\mu>2416/893`$. At each removed column we have a nonzero integral vector of size at most $`N^{\delta_0}`$ from the transformed gradient span, annihilating $`h_i=B_i C_i/(B_i,C_i)`$ on those positions. The systems used have bounded degree and polynomial height with fixed constants. All transformations use the same diagonal on overlapping slots.

Take $`m_0`$ fixed sufficiently large for [packing](../branches/packing.md) with rank seven, subsets of size eight and cutoff $`\delta_0`$. This uses the height-free case with one omitted coordinate. On any $`m_0`$ positions, combine all the removal systems on contained eights at the column. By the [gradient criterion](../branches/normals.md#1-a-criterion-for-a-projected-equation) we may assume their joint transformed span has no nonzero vector on at most six slots. Otherwise one obtains a bounded list of nonzero projected equations, already excluded by Section 2. Include all choices of the bounded removal systems in these tests.

Color every eight by the support pattern of its chosen short vector and take a long homogeneous subblock by finite Ramsey, with the required length fixed before choosing $`K`$. Each selected support has size seven or eight. In the first case, pass to spaced positions with a spare slot in every gap, also at each end. Every seven in the spaced subblock supports a gradient combination using just one additional filler from the larger block. In the second case, on any $`m_0`$ positions the joint rank is between $`m_0-7`$ and $`m_0-6`$. The lower bound follows using the first seven with each further position, the upper by the six-slot exclusion. If the rank is $`m_0-7`$, the orthogonal kernel of dimension seven projects bijectively on each seven. In fact it does so on some seven. Any single replacement preserves this property, by the full-support short relation on their union. This kernel contains $`h`$ and the short vectors give dependences on each eight, contrary to the packing exclusion. Hence the rank is $`m_0-6`$ and every seven supports a nonzero gradient combination.

In both cases the gradient criterion followed by active reduction and factorization gives an irreducible homogeneous equation with nonzero partials in every position on each seven of the retained subblock. A shorter support was already excluded. Crucially the degrees and coefficient height exponents of these equations are bounded independently of $`K`$, as they were obtained on at most $`m_0`$ positions. On a fixed $`K`$-tuple all possible lists here, including choices of extra labels, have bounded size in terms of $`K`$.

### Ten-slot determinants

On every ten positions apply the normal-space procedure with $`\delta=0.2499`$ and the sufficiently large fixed width from [Conjugate branches](conjugates.md). Its good-column inequality is exactly (1) of that proof. All gradient spans used here or on the sevens may be combined at the same column. Continue to exclude their nonzero combinations on at most six slots by the gradient criterion on bounded lists. The seven-slot gradients give the kernel dimension at most six on any subblock having at least seven positions. Indeed the first six with each further position suffice. Hence it is exactly six, projecting bijectively onto every six.

By packing with rank six, ten slots and $`4\delta<1`$, it is impossible to have a sufficiently long subblock on which every ten is removed. The kernel there contains $`h`$ and all dependence conditions of packing hold by the removed short vectors. To check the height bound required now, choose a basis matrix with the first six rows equal to the identity. Solve each further row by one seven-slot transformed gradient. All entries of those gradients are of bounded polynomial height independently of the length of this block, by the preceding construction. Thus the packing length is fixed in advance.

Color the tens by removed or good, including all leading exponent sets on good tens. Color sevens by their ordered list of individual degrees. Use Ramsey to obtain a block of the length required in [Conjugate branches](conjugates.md#2-sign-choices) or the packing exclusion, whichever is larger, homogeneous in both colors. This is possible by first taking the subblock after the eight-slot step sufficiently long, hence taking $`K`$ sufficiently large. All tens on the final block are good.

At each fixed $`K`$-tuple retain $`N^{1-o(1)}`$ common columns with the same subblock and seven-equation choices by pigeonholing. The good-ten systems on these positions were already fixed by local data. Include the vanishing of all derivatives of orders below $`q`$ of the chosen basis elements of $`V_q`$ there, as well as all seven-slot equations. This finite system holds on all the retained columns.

### Independence and degree

By [elementary specialization](../tangent-rank/local.md#3-a-specialization-fact), the first six entries admit algebraically independent values over $`\mathbb Q`$ extending to a simultaneous complex solution. The alternative would be a nonzero homogeneous equation of bounded degree on those slots, contrary to Section 2. In this solution every six entries are independent. To see this, keep any five of an independent six and work over their rational function field. The irreducible equation for the seven obtained by adjoining one further slot is irreducible in the two remaining arguments and has positive degree in both. If the new slot were algebraic over the five, transcendence of the old sixth would make every coefficient in that argument vanish at the new value. Its minimal polynomial would divide the seven-equation, a contradiction. Any six are reached by single replacements.

Thus all hypotheses of [Conjugate branches](conjugates.md) hold, and all the equations on seven are multiaffine. We have proved that for $`N^{K-o(1)}`$ ordered $`K`$-tuples there is a subtuple of eight distinct row labels and $`N^{1-o(1)}`$ common columns satisfying irreducible homogeneous multiaffine equations on every seven of these labels. This gives $`N^{8-o(1)}`$ distinct eight-tuples since there are only $`O_K(N^{K-8})`$ extensions per tuple. Every six of each such eight are nonexceptional in Section 2, simultaneously at every fixed degree bound as discussed at the start of the section.

## 4. A common rational family

Fix the first six labels $`y_1,\ldots,y_6`$ and a seventh label $`y_0`$ from these eight-tuples, leaving $`N^{1-o(1)}`$ choices of the eighth label $`y_j`$. For each $`j`$ fix one witness family of equations and common columns as above. Index the latter by $`i`$ and write

```math
t_i=(R(y_1,z_i),\ldots,R(y_6,z_i)).
```

At every one of the selected incidences for $`j`$ we have

```math
R(y_j,z_i)=P_j(t_i)/Q_j(t_i),\qquad
R(y_0,z_i)=P_0(t_i)/Q_0(t_i)
```

using the two sevens containing the fixed six. At first the second equation may depend on $`j`$. The numerators and denominators are coprime homogeneous multiaffine polynomials of degrees $`h,h-1`$, with polynomially bounded integer coefficients. Their denominators are nonzero at the selected incidences by activity. Degrees may differ between the equations.

Only subpower many distinct rational functions can occur in the role of $`P_0/Q_0`$. Indeed for any two distinct functions the corresponding sets of $`N^{1-o(1)}`$ columns have intersection at most $`N^{1-\eta}`$ by cross multiplication and Section 2 on these six labels. For $`M`$ such sets of size at least $`N^{1-\epsilon_N}`$, $`\epsilon_N\to0`$, Cauchy gives

```math
M^2 N^{1-2\epsilon_N}\le MN+M^2 N^{1-\eta}.
```

Retain one common function and fix the degree $`h`$ of $`P_j`$ on $`N^{1-o(1)}`$ choices of $`j`$. Choose a representative of the common reduced fraction once and for all.

For each such $`j`$, any six entries of

```math
(t_1,\ldots,t_6,P_0(t)/Q_0(t),P_j(t)/Q_j(t))
```

generate the field $`\mathbb Q(t_1,\ldots,t_6)`$, where now $`t`$ consists of six independent variables. Indeed all seven-equations of this eight-tuple become identities by substitution. On clearing denominators any nonzero numerator would be a bounded-degree homogeneous equation on the original six, impossible by Section 2. Every six of the functions are independent by the same replacement argument as in Section 3. Solving linearly for each other slot is therefore legitimate, since its coefficient is a nonzero polynomial in an independent six.

Use [the two-variable pencils argument](pencils.md#1-a-common-base-point-on-each-surface) with the common reference function $`P_0/Q_0`$. That argument needs only the birationality just proved with each variable function separately. For each pair of initial slots, at least half the variable functions have one common base point with the reference pencil. Retain them successively, leaving $`N^{1-o(1)}`$ functions. By the [leading monomial argument](pencils.md#2-leading-monomials),

```math
r=\dim\langle P_j\rangle,\qquad s=\dim\langle Q_j\rangle,\qquad r+s\le7.
```

These remaining functions still account for $`N^{2-o(1)}`$ entries $`(i,j)`$.

In fact $`r+s=7`$. If $`r+s\le6`$, the functions all depend on at most five ratios of a basis of the two spans. For precision about degree and homogeneity, fix six of the remaining labels with $`N^{1-o(1)}`$ common selected columns, nonexceptional at a large fixed degree bound. Such choices number $`N^{6-o(1)}`$ by the power mean and Section 2. Take the central monomials of width $`D'`$ and total degree $`3D'`$ on these six slopes. On clearing denominators by their product to power $`D'`$, they become forms of bidegree $`(3D',3D')`$ in the $`r`$ and $`s`$ respective basis elements evaluated on $`t_i`$. This space has dimension $`O((D')^{r+s-2})=O((D')^4)`$, whereas the number of monomials is $`\gg(D')^5`$. For large enough fixed $`D'`$ this gives a forbidden homogeneous relation.

## 5. Integer representatives and the modular contradiction

Write $`t_i=T_i/b_i`$ with integral six-vectors $`T_i`$ of polynomial height and positive integers $`b_i`$ of polynomial height. The first coordinate is nonzero. The vectors $`T_i`$ obey homogeneous nonconcentration for every fixed degree by the choice of the first six labels. Apply the [common-divisor theorem](contents.md#1-a-common-divisor-theorem) to $`P_j,Q_j`$ and these vectors. We obtain positive row and column factors $`F_i,H_j`$ on a dense subgraph such that

```math
\gcd(P_j(T_i),Q_j(T_i))=F_i H_j.
```

The actual slope is $`P_j(T_i)/(b_i Q_j(T_i))`$. Any further common divisor after removing $`F_iH_j`$ divides $`b_i`$, so we may fix its value at each $`i`$ on a dense subgraph by the divisor bound. The original gcd of $`B,C`$ is subpower and can be fixed globally, as can the possible common sign. Thus the matrices of original coefficients $`B,C`$, on a common dense subgraph, agree with the evaluations of $`P_j,Q_j`$ respectively times nonzero row and column factors. In particular we have rational completions of ranks at most $`r,s`$.

The [modular minor lemma](minors.md#4-simultaneous-minors) now gives a complete $`rs`$ by $`rs`$ block on which $`B,C`$ have ranks exactly $`r,s`$, and their entrywise product has rank $`rs`$. Section 2 supplies both nonconcentration estimates needed there, on the original array at the chosen anchor. Ordered transposition in the proof is immaterial. Congruences

```math
YB\equiv CZ\pmod X
```

hold on the block, with $`\gcd(Y,X),\gcd(Z,X)=N^{o(1)}`$. After the row and column adjustment in the lemma the common modulus has exponent $`\mu`$, the entry heights are still $`N^{1+o(1)}`$ and the required units are available. Since $`\max(r,s)\ge4`$, the minor divisibility forces $`\mu\le8/3`$, the desired contradiction.

## 6. A uniform strict improvement

In particular there is an absolute $`\zeta>0`$ such that, under [the weighted hypotheses](../fourth-stage/README.md#1-weighted-triples), for some $`\eta>0`$ eventually

```math
\sum_{D>N^{b-\zeta}} w\le N^{2-\eta}.
```

The saving may depend on the fixed height and coefficient range. Indeed, if this fails for every $`\zeta=1/j`$, for each sufficiently large $`j`$ there is a large family with limiting $`\mu_j\ge b-1/j`$, by taking a diagonal sequence for that fixed range with candidate savings tending to zero. When taking the diagonal ensure all specified subpower losses are subpower. Joint dyadic restrictions and subsequences give the uniform exponents. The [four-prime bound](../fourth-stage/README.md#1-weighted-triples) gives $`\mu_j\le b`$ and $`\alpha_j\to1`$.

Now choose one sufficiently large $`N`$ per $`j`$ to obtain a diagonal family with $`\mu=b`$, $`\alpha=1`$ and all subpower losses still subpower, including the divisor counts on the original speeds. These latter counts are subpower on each fixed sequence by its polynomial height bound, so we can insist on $`N^{1/j}`$ on the diagonal. There are $`N^{3-o(1)}`$ triples of weight at least $`N^{-1-o(1)}`$. Give each speed one divisor label by independently choosing a uniform divisor of that speed. Keep a triple only if all three selected divisors equal its own $`G`$. By averaging, $`N^{3-o(1)}`$ triples remain for some assignment. If the divisor classes have sizes $`n_d`$, the sum of squared sizes is at most $`N^2`$, so some single class contains $`N^{3-o(1)}`$ retained triples. Indeed if the class counts are $`M_d\le n_d^3`$, then $`\sum M_d\le(\max M_d)^{1/3}\sum n_d^2`$. Divide the participating speeds there by this common divisor. They now have size at most $`N^3`$ and the coefficient height is at least $`N^{1/2}`$, with the same weighted conditions. This contradicts the dense endpoint proof in a fixed range.
