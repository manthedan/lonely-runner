# Affine spaces for rows of a general event law

[Overview](README.md) · [Projective completion](completion.md) · [Using the rows](transfer.md)

Use the setting of [Projective completion](completion.md), with $`q\ge2`$. As in [the binary row construction](../panel-spectrum/latent.md#1-setting), assume a countable group $`\Gamma`$ acts measurably on the marks preserving the marked tuple intensities with their ranks, with finite nonempty sets $`F_n`$ such that $`|gF_n\triangle F_n|/|F_n|\to0`$ for every fixed $`g\in\Gamma`$. Use a countable collection of finite positive measure windows $`K`$ and bounded real tests on them, closed under the group. Write $`b=\mu(K)`$ when $`K`$ is the window in use. We give the analogues of §§2–4 of that construction for arbitrary $`q`$. The new issue is to equip rows with extra points consistently under taking marginals and changing marks.

## 1. A row and its completion

For any finite list of probability densities take an ordered independent tuple $`H`$ with these weights, as in [Completion §1](completion.md#1-a-consistent-random-basis). For now we just use the original point process with this tuple weighting. A row $`C`$ is a nonloop parallel class after contracting $`H`$, retaining all its **original** points and marks. For any $`y\in C`$ it consists of the original points of $`\operatorname{cl}(H,y)\setminus\operatorname{cl}(H)`$, a finite set. A row rooted at $`y`$ can thus be read in the marked span of $`H,y`$.

Sum over all rows under the tuple weighting to give $`\widetilde P`$. Put $`A=A_K(C)`$ for the set of points of $`C`$ in window $`K`$, $`m=|A|`$, $`P^K=m\widetilde P`$, and let $`\nu_C`$ be the empirical mark probability on $`A`$ when $`m>0`$. By the extension rule

```math
\int \nu_C(f)\,dP^K=\mu(1_K f),\qquad P^K(1)=b. \tag{1}
```

The row measure is sigma-finite, by exhausting the mark space by sets of finite measure.

For a row rooted at $`y`$, append a countably infinite set $`T`$ of auxiliary independent anchors with one strictly positive, finite probability density. They are appended in the sense of the consistent laws of Completion §1. In the simplified contraction $`M_T`$, use the finite flats

```math
J=\operatorname{cl}_{M_T}(H),\qquad
J_y=\operatorname{cl}_{M_T}(H,y).
```

The old row embeds in $`J_y\setminus J`$, since contracting $`T`$ preserves the ranks of the old span. These two entire flats are determined by the closure records of $`H,y`$ together with finite subsets of $`T`$, without using any further independent queries. One may add a countably infinite reserve of independent anchors with the auxiliary density to invoke [Completion §4](completion.md#4-the-projective-pieces). The reserve has no effect on the two flats.

This augments $`\widetilde P`$ consistently. More explicitly, integrate over $`H,y`$ with $`y`$ extending $`H`$ independently, then append $`T`$ and divide by $`|C|`$ to count each row just once. An unrestricted root sum uses the sigma-finite extension of the anchored law, obtained for instance by sampling its mark at a positive density and dividing out that factor. The distribution of the augmentation is independent of the root choice within $`C`$. Indeed when reading only a finite subset of $`T`$, one may replace $`y`$ in the summation by any other point of $`C`$. The independence condition on the anchors and the entire resulting span are unchanged, and one sums with equal weight on the roots. This proves invariance under averaging the root uniformly in $`C`$ even retaining the old marked row, its embedding and all these finite spans. It passes to the countable record. Equivalently one can sum over roots just in $`A`$, without dividing, to obtain $`P^K`$ with the augmentation. The assertions of (1) are unchanged.

By the projective decomposition, $`J_y\setminus J`$ is a finite affine space. Indeed $`y`$ lies in one class of the decomposition, and in that class the smaller flat is a hyperplane of the larger one, allowing an empty hyperplane for a singleton. The other classes contribute nothing to the difference. Call this affine space $`\overline C`$. Only the old points of $`C`$ have marks. Choose coordinates on the relevant projective flat with the indicated hyperplane at infinity and view the affine part also over its prime field $`\mathbb F_\ell`$, $`\ell\le q`$. A singleton can use dimension zero over $`\mathbb F_2`$. Choices can be made by finite enumeration with uniform random tie choices independent of the marks, given the two flats. Keep these choices under changes of marks. We use the augmented row measures with the same notation as before.

## 2. Averaging and stationarity

Write $`V(K,f)=\int|\nu_C(f)|^2\,dP^K`$. Appending any finite list of independent anchors to $`H`$ decreases $`V(K,f)`$. For this assertion ignore the augmentation, since the averages involve only the original rows. Use the joint law with an extra independent root $`y`$ in $`K`$, of mass $`b`$, and denote the new tuple and corresponding row by $`H',C'`$. The old rooted record has the former marginal by appending the extra anchors last and stripping them off. The new row is partitioned by the old rows. Indeed all its points are outside $`\operatorname{cl}(H')`$, and for any such point the entire old row lies in the new one by the equality of the old generated spans. Averaging over $`y`$ uniform on $`A_K(C')`$ now gives

```math
\int|\nu_C(f)-\nu_{C'}(f)|^2=V(K,f)-V'(K,f). \tag{2}
```

These values depend only on the list of densities up to permutation.

Use [the selection of anchor lists](../panel-spectrum/latent.md#3-choosing-the-anchor-lists) with (2). For the first $`n`$ windows and tests and their pullbacks by $`F_n`$, concatenate finite lists within $`1/n`$ of the respective infima of $`V`$, and include $`n`$ entries of density $`1_K/b`$ for each window concerned. Supersets of those lists keep the estimates. Now push **both this finite list and the auxiliary density** forward by the same uniform element of $`F_n`$. This gives the row measures indexed by $`n`$. For every fixed listed test, at every sufficiently large $`n`$, the right side of (2) is at most $`1/n`$ for every continuation, and every fixed listed window has at least $`n`$ corresponding entries.

The consistency argument in Completion §1 implies invariance of the recorded spans under simultaneous changes of marks and densities. It suffices to test finitely many of the auxiliary anchors first, then pass to the countable law. Since the coordinate choices above are preserved as well, for any augmented row test $`\Phi_n`$ bounded by one and fixed $`g\in\Gamma`$ we have

```math
\left|\int\Phi_n(gC)\,dP_n^K-\int\Phi_n(C)\,dP_n^{gK}\right|
  \le b\, |gF_n\triangle F_n|/|F_n|. \tag{3}
```

The same estimate holds with $`\widetilde P_n`$ on both sides and tests bounded by the number of $`gK`$ points of the tested row. Here $`g`$ changes every mark and leaves the entire space and the old points in place.

## 3. Four rows

Use four ordered distinct rows forming a circuit in the simplification after contracting $`H`$ in the original process. Write $`A_i,m_i,\nu_i`$ for their data. Weight by

```math
Q=\#\{(y_1,y_2,y_3,y_4)\in\prod_i A_i:
y_1,y_2,y_3,y_4\text{ form a circuit}\}.
```

Call the measure $`\rho_n`$. Its total mass is exactly

```math
\tau_K=C_4(1_K,1_K,1_K,1_K).
```

Indeed any counted circuit has $`H`$ extending its span independently, and conversely any such extension of a circuit produces the four indicated rows. Strip the anchors off by the extension rule.

Use a common $`T`$ to augment this measure. The first three roots extend $`H`$ independently and the entire fourth row lies in the span of $`H`$ and these roots. Append $`T`$ using this span. More precisely this uses the consistent law on the independent roots weighted by $`K`$, summing over fourth completions in that span. As in §1 the augmented span depends on the rows, with equal counting of the $`Q`$ witnesses, since each triple from any three of the four rows gives the same enlarged span when any finite part of $`T`$ is appended. For each row keep its own completed pair of flats as in §1 and make its coordinate choices from those flats with the same rule.

Each augmented row marginal is dominated by

```math
[3]_q b^2 P_n^K. \tag{4}
```

Indeed, keeping the first root, use just independent roots one, two and three and bound the number of fourth circuit completions by $`[3]_q`$ using their original rank-three closure. To strip roots two and three with a test of the first augmented row retained, first use a finite subset of $`T`$. Order the two roots last since the enlarged tuple is independent. The test uses only the span of $`H`$, root one and that finite subset, so the stripping gives $`b^2`$ by the extension rule. The resulting measure inequality passes to the countable record, in particular to the completed flats in §1. This works for any role. Also, for an arbitrary nonnegative test on the original circuit, replacing $`Q`$ in the row sum by its count with the test gives exactly its original intensity by the mass argument.

For each $`c>0`$, outside $`\rho_n`$-mass at most $`4c[3]_q b^3`$,

```math
Q\ge c\max_{i<j<k}m_i m_j m_k. \tag{5}
```

Indeed for any three independent rows modulo $`H`$, at most $`[3]_q`$ fourth rows can form a circuit with them, by the contraction bound. Integrating the corresponding threefold product over independent rows gives $`b^3`$. We will see in §4 that $`Q`$ is at most the smallest threefold product.

Each $`m_i`$ tends to infinity in $`\rho_n`$-measure. For the first role take three independent roots at density $`1_K/b`$ together with the anchors. Pair the second and third roots and form another $`\lfloor n/2\rfloor`$ pairs of anchors at that same density. These pairs are exchangeable for the test of whether they form a circuit with the first root and a fourth point in $`K`$. Each successful anchor pair supplies a point in the first row, and distinct pairs supply distinct points because their fundamental supports in the independent tuple differ. Thus on $`m_1\le M`$ at most $`M+1`$ pairs succeed. The latter bound is a symmetric event, on which we can apply exchangeability to a success of the root pair. Restoring weights and bounding the number of completions gives at most $`[3]_q b^3(M+1)/(1+\lfloor n/2\rfloor)`$ for this exceptional mass.

For any fixed listed test $`f`$ we have

```math
\int|\nu_1(f)-\nu_2(f)|^2d\rho_n=o(1).
```

Enlarge $`H`$ by roots three and four. The enlarged rows of one and two agree. Dropping the second root at cost $`[3]_q`$, then using (2) with roots three and four as the continuation, gives at most $`[3]_q b^2/n`$ for the squared difference of the first average from its enlarged value. The other difference has the same bound. Consequently for any fixed nonnegative $`h`$ on $`K^2`$ that is a finite linear combination of products of listed tests,

```math
\limsup_n\int(\nu_1\otimes\nu_1)(h)\,d\rho_n
  \le [3]_q b\int_{K^2} h\,d\mu^{\otimes2}. \tag{6}
```

Indeed replace the second factor by $`\nu_2`$ using the squared difference estimate, then bound $`Q`$ by $`m_1m_2m_3`$ as proved next and use the independent root intensity with at most $`[3]_q`$ choices of fourth row.


## 4. A common addition rule

Work on $`Q>0`$. Pick any one counted circuit $`y_1,y_2,y_3,y_4`$. In the augmented flat on $`H`$ and these roots the original ranks are unchanged. All four roots are in one projective piece by [Completion §4](completion.md#4-the-projective-pieces), since a circuit cannot cross pieces. In this piece represent the flat generated by the anchors in it by a vector space $`U`$ over $`\mathbb F_r`$ with $`r\le q`$, allowing $`U=0`$. Choose representatives $`e_i`$ of the four roots with

```math
e_4=e_1+e_2+e_3.
```

This is possible by the circuit relation, and $`e_1,e_2,e_3`$ are independent modulo $`U`$. The completed rows are exactly the projective points with representatives

```math
e_i+u,\qquad u\in U,\quad 1\le i\le4.
```

Each such representative is unique in its row. Therefore four original points, one per row, form a circuit if and only if

```math
u_1+u_2+u_3=u_4. \tag{7}
```

Indeed any relation on their representatives has the displayed coefficients up to a common scalar by reducing modulo $`U`$. This proves the claimed upper bound for $`Q`$. The addition rule also works with $`U`$ viewed over its prime field $`\mathbb F_\ell`$.

We may discard experiments of $`\rho_n`$-mass $`o(1)`$ with any $`m_i\le q`$, by §3. In the others $`\dim_{\mathbb F_r}U\ge2`$. The coordinates just obtained and the separate row coordinates in §1 give **the same affine subspaces over the prime field**. Here is a direct verification. The two projective charts have the same field order by the line sizes. Their change of affine coordinates preserves lines and parallelism, since their hyperplane at infinity is the same. Translate the origins to make the change $`f`$ fix zero. For linearly independent $`u,v`$ over the field of order $`r`$ we have $`f(u+v)=f(u)+f(v)`$ by intersecting the two parallel translates of the lines through zero. For dependent nonzero $`u,v`$, use a vector $`w`$ independent of their common direction and evaluate $`f((u+v)+w)=f(u+(v+w))`$ using the independent case and $`f(0)=0`$. This gives additivity also then. The change is therefore affine over the prime field. In particular the terminal subspaces used in a single row remain affine in the common coordinates of (7), even when selected before the other rows are observed.
