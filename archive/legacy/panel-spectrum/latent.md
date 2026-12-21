# Finite affine spaces for binary circuit laws

[Overview](README.md) · [Finite checks](check_latent.py)

## 1. Setting

Use the hypotheses of [the circuit representation](profiles.md#1-hypotheses), including its extension rule (1), for a binary matroid at $`q=2`$. We use the same symbols $`L,\mu,C_r`$. Suppose a countable group $`\Gamma`$ acts measurably on $`L`$ preserving $`\mu`$ and the intensities of marked tuples with their binary matroids. Assume it has nonempty finite sets $`F_n`$ with

```math
|gF_n\triangle F_n|/|F_n|\longrightarrow0
  \qquad(g\in\Gamma).
```

Fix countably many measurable sets $`K`$ of finite positive measure, called windows, and bounded measurable real tests $`f`$ on them. Close both collections under $`\Gamma`$. Put $`b=\mu(K)`$ for the window in use. We construct finite affine spaces carrying partial mark records, with three properties.

* They satisfy an asymptotic change of variables for each fixed $`g\in\Gamma`$, even for tests changing with $`n`$.
* A measure of mass $`C_4(1_K,1_K,1_K,1_K)`$ sees additive energy in the spaces, with bounds for single marks and pairs of marks.
* A bounded number of affine subspaces suffice to cover the points seen within any bounded number of comparable affine subspaces, up to a small exceptional set and a term tending to zero. Different chosen subspaces are separated in direction.

Here comparable size and all bounds on numbers of subspaces refer to constants fixed as $`n\to\infty`$. We give the precise assertions below.

## 2. Rows

Take a finite list of probability densities $`w_i`$ with respect to $`\mu`$. Sample ordered independent points $`x_1,\ldots,x_d`$ by summing over such tuples with weight $`\prod_i w_i(x_i)`$ and taking expectation. These points, called anchors, have total weight one. Use $`H=\langle x_1,\ldots,x_d\rangle`$ with coordinates given by the anchors. A row is any coset $`C\ne H`$ of $`H`$ containing at least one point. It carries a record of which vectors are points and their marks when present. We may choose an independent uniform origin in each row, so that finite optimization problems can use a fixed tie rule in these coordinates. No arbitrary choice of representatives in an ambient vector space affects the law.

Write $`\widetilde P`$ for the measure obtained by summing over rows under this anchor law. In a row write $`A=A_K(C)`$ for the set of points with mark in $`K`$, $`m=|A|`$ and $`\nu_C`$ for the empirical mark probability on $`A`$ when $`m>0`$. Put $`P^K=m\widetilde P`$. Thus $`P^K`$ has mass $`b`$ and

```math
\int\nu_C(f)\,dP^K=\mu(1_K f). \tag{1}
```

Indeed each root $`y\in A`$ extends the anchor tuple independently in the sense of the extension rule. Arbitrary probability densities in that rule are allowed by monotone approximation. The row measure is sigma-finite by exhausting $`L`$ by windows of finite measure.

We spell out two uses of the rule. For an independent tuple, tests may read the entire record in its span. For any nonempty subset of the tuple the sum is either absent or a unique point. Its presence, if the subset has size at least two, is tested by adjoining that point and checking the circuit on this subset and the point. Read multiple sums by adjoining all requested points. Absences follow by inclusion and exclusion since there are finitely many possible sums. All expectations in this argument can first use bounded tests over a tuple with finite total weight, since completion is unique. This proves both invariance of record intensities under simultaneous action on all marks and the extension identity when further points are required to extend that span, for arbitrary measurable record tests. In particular a row rooted at $`y`$ can be read in the span of the anchors and $`y`$. The same applies to any finite collection of rows with specified roots.

If the anchor list is extended by any other list, let $`H'`$ be its new span. Use the joint law of all anchors and an extra independent root $`y`$ of mark in $`K`$, of total mass $`b`$. Write $`C=y+H`$ and $`C'=y+H'`$. The old rooted record has its original marginal by appending the new anchors last. Given the anchors and the enlarged row, $`y`$ is uniform among its $`K`$ points, by the defining sum. Partitioning this row into old cosets therefore gives

```math
\int|\nu_C(f)-\nu_{C'}(f)|^2
  = V(K,f)-V'(K,f),\qquad
V(K,f)=\int|\nu_C(f)|^2\,dP^K. \tag{2}
```

The prime denotes the enlarged list. Thus adjoining anchors decreases each of these quantities. Their values do not depend on the order of the list.

## 3. Choosing the anchor lists

For the first $`n`$ windows and tests, and all their pullbacks by elements of $`F_n`$, concatenate lists realizing $`V`$ within $`1/n`$ of its infimum over all finite lists for each respective pair. Include also $`n`$ copies of $`1_K/b`$ for each window concerned, including each pullback. The same accuracy holds for the concatenation by (2). Push all densities forward by a uniform element of $`F_n`$. Since the infima are invariant under relabeling, each resulting list enjoys both conclusions below for any fixed test and window once $`n`$ is sufficiently large.

1. The right side of (2) is at most $`1/n`$ for **every** continuation.
2. The list includes at least $`n`$ anchors at density $`1_K/b`$.

Use this mixture henceforth, with subscript $`n`$ on the row measures. By invariance of record intensities, for any row test $`\Phi_n`$ bounded by one, each fixed $`g`$ satisfies

```math
\left|\int\Phi_n(gC)\,dP_n^K
  -\int\Phi_n(C)\,dP_n^{gK}\right|
  \le b\, |gF_n\triangle F_n|/|F_n|. \tag{3}
```

Here $`gC`$ keeps all affine coordinates and acts on every mark. Uniform auxiliary origins can be kept fixed as well. Equivalently we may use $`\widetilde P_n`$ on both sides and tests bounded in absolute value by the number of $`gK`$ points in the tested row. The dimension at stage $`n`$ is the same throughout the mixture.

## 4. Rows seen by circuits

Sum over ordered cosets $`C_1,C_2,C_3`$ linearly independent modulo $`H`$, and put $`C_4=C_1+C_2+C_3`$. Use $`A_i,m_i,\nu_i`$ for the data in these cosets. Weight by

```math
T=\#\{(y_1,y_2,y_3,y_4)\in\prod_i A_i:
y_1+y_2+y_3+y_4=0\}.
```

The resulting measure $`\rho_n`$ on four rows has mass exactly

```math
\tau_K=C_4(1_K,1_K,1_K,1_K).
```

Indeed a counted tuple is a circuit with anchors extending its span. Conversely every circuit and sequence of such extensions occurs once, so the identity follows by stripping the anchors off with the extension rule. All four roles are symmetric. Each marginal is dominated by $`b^2P_n^K`$. To see this use $`T\le m_1 m_2 m_3`$ and sum over independent roots in rows two and three by the rule, retaining the record in row one.

For any $`\epsilon>0`$, outside $`\rho_n`$-mass at most $`4\epsilon b^3`$ we have

```math
T\ge \epsilon\max_{i<j<k}m_i m_j m_k.
```

Indeed each product on the right, summed over the corresponding independent three rows, has expectation $`b^3`$. Since $`T`$ is bounded above by the smallest product, $`\min m_i\ge\epsilon\max m_i`$ there.
By Fourier expansion on $`H`$ followed by Hölder,

```math
T\le \prod_{i=1}^4 E(A_i)^{1/4}, \qquad
E(A)=\#\{(x,y,z,w)\in A^4:x+y+z+w=0\}.
```

Choose the fourth origin as the sum of the first three for this computation. Since $`E(A_i)\le m_i^3`$ and the largest threefold product is at least $`(\prod_i m_i)^{3/4}`$, each $`E(A_i)\ge\epsilon^4 m_i^3`$ there.

Also each $`m_i\to\infty`$ in $`\rho_n`$-measure. To count the first role use three independent roots in $`K`$ in addition to the anchors and retain the event that their sum is present in $`K`$. Pair the second and third roots, and form another $`\lfloor n/2\rfloor`$ disjoint pairs of anchors at density $`1_K/b`$. Before retention these pairs are exchangeable for the tests of whether the first root plus both entries of the pair is present in $`K`$. Successful anchor pairs give distinct points in the first row. Thus the mass where $`m_1\le M`$ after retention is at most $`b^3(M+1)/(1+\lfloor n/2\rfloor)`$.

For any fixed listed test $`f`$ we have

```math
\int|\nu_1(f)-\nu_2(f)|^2\,d\rho_n=o(1).
```

Enlarge $`H`$ by the third and fourth roots. Then the first and second enlarged rows agree on the counted circuits. For the difference between the first row average and its enlarged average, bound the squared integral by dropping the circuit requirement, using just independent roots one, three and four. This gives at most $`b^2/n`$ by (2). The second row has the same estimate.

Consequently for any fixed nonnegative $`h`$ on $`K^2`$ which is a finite linear combination of products of listed tests,

```math
\limsup_n\int(\nu_1\otimes\nu_1)(h)\,d\rho_n
  \le b\int_{K^2} h\,d\mu^{\otimes2}. \tag{4}
```

Indeed replace the second factor by $`\nu_2`$ by the last estimate. Then bound $`T`$ by $`m_1m_2m_3`$ and apply the independent tuple identity to all three roots. For a subset of $`A_1`$ containing at least $`\delta m_1`$ points, its empirical probability satisfies the same bound up to a factor $`\delta^{-2}`$ on restricting to the event of this size bound. This last assertion uses only positivity and permits arbitrary choices of the subset.

## 5. Covering by affine subspaces

Fix a window $`K`$. Pass to a common subsequence for all countably many windows when necessary. Given $`\epsilon>0`$ we can choose the following data from each row's record using only its set $`A`$ and its coordinates.

* A set $`B\subset A`$ with $`\limsup_n\int |B|\,d\widetilde P_n\le\epsilon`$.
* At most $`s`$ affine subspaces $`L_j`$, each of size at most $`D m`$, where $`s,D`$ are fixed. Their directions $`U_j`$ are separated in the sense that for a deterministic $`r_n\to\infty`$,

```math
|U_i\cap U_j|\le\min(|U_i|,|U_j|)/r_n
  \qquad(i\ne j). \tag{5}
```

For every fixed $`D'<\infty`$,

```math
\int\max_{P:\,|P|\le D'm}
|(A\cap P)\setminus(B\cup\bigcup_j L_j)|
\,d\widetilde P_n=o(1), \tag{6}
```

where $`P`$ ranges over affine subspaces, with an empty maximum taken as zero. Further, at most one $`L_j`$ can meet such a $`P`$ in more than $`o(m)`$ points, uniformly in $`P`$ for fixed $`D'`$. Indeed if two intersections have size at least $`\delta m`$, their directions inside the direction of $`P`$ have intersection of size at least $`\delta^2 m/D'`$ by the product formula for finite subgroups. This contradicts (5) eventually for any fixed $`\delta>0`$.

To prove these claims let $`F_t`$ be the largest fraction of $`A`$ covered by at most $`t`$ affine subspaces each of size at most $`tm`$. Use a fixed maximizing choice at each positive integer $`t`$. Empty sets require no choices. By passing to a subsequence let $`\alpha_t=\lim_n\int F_t\,dP_n^K`$ exist for all $`t`$. They increase to a limit $`\alpha\le b`$. Take $`s`$ with $`\alpha_s>\alpha-\epsilon/3`$ and $`t_n\to\infty`$ sufficiently slowly that the integrals for both $`t_n`$ and $`2t_n`$ tend to $`\alpha`$.

Put into $`B`$ all points covered at $`t_n`$ and missed at $`s`$. Their number is at most $`m(F_{2t_n}-F_s)`$ for $`t_n\ge s`$, by taking the union. For any $`P`$ as in (6), the number of points there missed at $`t_n`$ is at most $`m(F_{2t_n}-F_{t_n})`$ eventually, by adding $`P`$ to the choice at $`t_n`$. Thus (6) holds for the choice at $`s`$, with the cost of $`B`$ so far at most $`\epsilon/3`$ in the limit. Remove from that choice all spaces smaller than $`\eta m`$, adding their points in $`A`$ to $`B`$, with $`s\eta b<\epsilon/3`$.

For each pair of remaining directions define

```math
j(U,V)=\log_2\frac{\max(|U|,|V|)}{|U\cap V|}.
```

Taking a further subsequence, the finite measures on $`\mathbb N_0\cup\{\infty\}`$ obtained by counting these pair indices under $`P_n^K`$ converge weakly on this one-point compactification. Choose an integer $`J`$ so the limiting mass of finite values greater than $`J`$ is below $`\epsilon/3`$. There exist integers $`J_n\to\infty`$ sufficiently slowly that the limsup mass of $`(J,J_n]`$ is at most $`\epsilon/3`$. On any row with a pair in this range discard all spaces and put $`A`$ in $`B`$. The total cost satisfies the asserted bound.

Join spaces with $`j\le J`$ and replace each connected component by its affine span. Starting from any member, adjoining a space adjacent to a member already included increases size by at most $`2^{J+1}`$, allowing one dimension for the translation. Thus $`D=s2^{s(J+1)}`$ suffices. Directions of different components have intersection of size at most $`2^{2s(J+1)}s m\,2^{-J_n}`$, by intersecting before enlargement and accounting for both indices. This gives (5), since each remaining direction has size at least $`\eta m`$. All subsequences above can be taken before fixing $`\epsilon`$, by diagonalizing over $`s`$ and rational $`\eta>0`$.

## 6. Comparing two windows

Use (5)–(6) for a window $`K'`$ with count $`m'`$ in the same row as $`K`$. Consider a subspace $`P`$ of size at most $`Dm`$ chosen by any rule. For every fixed $`M>1`$ the integral under $`\widetilde P_n`$ of the number of points in $`P`$ with marks in $`K\cap K'`$ and $`m'<m/M`$ is bounded by $`b/M`$. For $`m'>Mm`$ the corresponding bound is $`\mu(K')/M`$. On the remaining rows (6) applies with $`D'=DM`$, and (5) lets us retain just one intersecting subspace for each $`P`$ at additional integrated cost $`o(1)`$. The exceptional points $`B`$ must still be charged separately. They are chosen using $`K'`$ alone, so if $`K'=g^{-1}K_0`$ the choices for $`K_0`$ can be pulled back by $`g`$, with the errors in (3) tending to zero for each fixed $`g`$.
