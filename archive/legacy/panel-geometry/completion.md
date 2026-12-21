# Completing finite spans by contracting auxiliary anchors

[Overview](README.md) · [The finite rows](rows.md) · [Circuit representation](../panel-spectrum/profiles.md)

Use [the event and extension hypotheses](../panel-spectrum/profiles.md#1-hypotheses), with $`q\ge2`$ and nonzero intensity $`\mu`$. Set $`[k]_q=(q^k-1)/(q-1)`$. Every rank-$`k`$ closure has at most $`[k]_q`$ points. We will construct finite projective geometries containing the points in any fixed span sampled by the independent tuple law. The construction is compatible when the same auxiliary anchors are used for different spans. No representability of the original random matroid is assumed.

## 1. A consistent random basis

For a finite ordered list of nonnegative mark densities $`w_i`$ with $`\mu(w_i)=1`$, sum over ordered independent tuples of points with weights $`\prod_i w_i(x_i)`$ and take expectation. This has total mass one. Call the entries **anchors**. Record the entire marked matroid in their closure, with the ordered anchors distinguished.

These laws are consistent under restriction to any sublist and the closure it generates. Indeed the [extension rule (1)](../panel-spectrum/profiles.md#1-hypotheses) applies with tests reading the entire span of an independent tuple. To see this, one may sum over all ordered choices of $`j`$ further distinct points there and test the whole resulting tuple. The rule still applies since its closure is unchanged. Such tests give the distribution of the complete span by descending induction in $`j`$, subtracting the contributions of larger spans and dividing by the number of orderings. This is finite by the closure bound. Probability densities in the extension count are allowed by monotone convergence. Applying the rule repeatedly strips off the added anchors with this span test retained.

We may therefore take countably many anchors on disjoint countably infinite index sets $`B,T`$ and a single marked matroid $`M`$ consisting of the union of the finite spans. Initially use one fixed everywhere positive, finite probability density $`w`$ for every index. For definiteness one can give each original point an independent uniform tag on $`[0,1]`$ for the finite recordings. This preserves consistency, identifies points in nested spans and gives a standard Borel encoding. The countable extension theorem now gives the required joint records. All identities of finite spans hold simultaneously. In particular the law is invariant under finite permutations of the indices, and the anchors are a basis, meaning that every finite subset of them is independent and each point lies in a finite span. We use the index also for the corresponding point.

Write $`s(z)`$ for the finite fundamental support of a point $`z`$, the unique minimal subset of the anchors spanning $`z`$. For an anchor use its singleton. For a set $`D`$ of anchors, possibly infinite, contract $`D`$ and simplify by deleting loops and identifying parallel points. Denote the result by $`M_D`$. For a finite list $`S`$ of original points the contracted rank is

```math
r_D(S)=r_M(S\cup D_0)-|D_0|
  \qquad\text{if }D_0\subseteq D\text{ is finite and contains }
D\cap\bigcup_{z\in S}s(z).
```

Adding any further finite subset of $`D`$ leaves this value unchanged by independence of the original basis. This defines consistent ranks, with a point in the span of a set $`F`$ of remaining basis indices exactly when its support is contained in $`F\cup D`$, allowing loops before simplification. The same bound $`[k]_q`$ holds for rank-$`k`$ closures in $`M_D`$. For any finite proposed list in such a closure take a common $`D_0`$ and use the event law conditional on the events of $`D_0`$. Its exponents are precisely the contracted ranks. Apply the original closure bound to distinct nonloop classes.

In particular $`M_T`$ has basis $`B`$. Any finite span of anchors from $`B`$ embeds in $`M_T`$ with its original ranks, since $`T`$ extends it independently. The larger flat on those indices in $`M_T`$ includes classes represented by points using **also** finitely many indices of $`T`$. It is determined by the original spans of those indices of $`B`$ together with finite subsets of $`T`$. No other anchors in $`B`$ are needed for that determination.

## 2. A line meets the opposite flat

Fix a finite $`F\subset B`$ and $`x\in B\setminus F`$. Work in $`M_T`$ and denote its closure by $`\operatorname{cl}`$. Almost surely, for every

```math
z\in\operatorname{cl}(F,x)
\setminus(\operatorname{cl}(F)\cup\{x\}),
```

the line $`xz`$ meets $`\operatorname{cl}(F)`$.

To prove this, first use $`D=T\cup\{x\}`$. For every nonloop parallel class $`C`$ over $`D`$ in the span of $`F`$ in $`M_D`$, consider

```math
I_C=\bigcap_{y\in C}\big(s(y)\cap D\big),
```

where $`y`$ ranges over the original representatives in $`M`$. Their union $`\bigcup_C I_C`$ is finite. There are at most $`[|F|]_q`$ classes, and each intersection is finite. This union is exchangeable under finite permutations of the infinite set $`D`$, so is empty almost surely. Indeed on the event of size at most $`k`$, the probability of inclusion is the same for each index and must be zero by summing.

The point $`z`$ in the assertion gives one such nonloop class over $`D`$. Choose a representative $`y`$ of that class whose support avoids $`x`$. It lies in the span of $`F\cup T`$ in $`M`$. Thus in $`M_T`$ it gives a point in $`\operatorname{cl}(F)`$, different from $`z`$ and $`x`$, on their line since $`y,z`$ were parallel after contracting $`x`$. This proves the assertion simultaneously for all the indicated choices from $`B`$.

## 3. Changing the basis

The conclusion of §2 holds with $`F,x`$ **any** finite independent tuple in $`M_T`$. We include the absolute continuity argument because the points needed for a new basis can use auxiliary coordinates.

Take finite $`B_0\subset B`$, $`T_0\subset T`$, and replace the anchors on $`B_0`$ by any ordered tuple from $`\operatorname{cl}_M(B_0\cup T_0)`$ completing $`T_0`$ to a basis of this same span. Keep every other anchor. The resulting countable record, with all its finite spans computed in $`M`$, has a law absolutely continuous with respect to the former law even when we sum over all replacements. More precisely restrict to replacements for which

```math
\prod_{i\in B_0} w(x_i)\le L\prod_{i\in B_0} w(x'_i)
```

with a fixed finite $`L`$. For a nonnegative test of the new record on finitely many indices, include all of $`B_0,T_0`$ among those indices. In the original independent tuple sum count both the old and the new bases. Reverse their order of summation. The new tuple is independent with the same enlarged span, the other weights are unchanged and there are at most $`[|B_0|+|T_0|]_q^{|B_0|}`$ choices for the old entries. Thus the summed law is bounded by the original law times $`L[|B_0|+|T_0|]_q^{|B_0|}`$. The bound extends from cylinders to the entire countable record. Let $`L`$ increase and use the strict positivity and finiteness of $`w`$. This proves the absolute continuity. There are countably many choices of the two index sets.

Now take any finite independent tuple in $`M_T`$. Choose representatives, and take $`B_0,T_0`$ containing all their supports in the two parts. The representatives are independent over $`T_0`$ and can be completed with old anchors from $`B_0`$ to one of the replacement bases. Contracting $`T`$ still gives the same geometry. Apply §2 to the new basis. This proves the assertion.

## 4. The projective pieces

Every two coplanar lines in $`M_T`$ meet. Indeed for two distinct lines spanning rank three choose $`x`$ on the first off the second, and take for $`F`$ a pair generating the second. Apply §3 to any other point of the first line if a meeting is still needed.

Call distinct points related if their line contains a third point, and include equality. This is an equivalence relation. For transitivity in the independent case take $`u`$ interior to $`xy`$ and $`v`$ interior to $`yz`$. The line $`uv`$ meets $`xz`$ at a point different from $`x,z`$ by independence of $`x,y,z`$. The collinear case is immediate. Within any finite independent tuple its matroid closure is exactly the set generated by repeatedly taking all points on lines through known pairs. Indeed §3 gives this by induction adjoining the last member of the tuple. Hence the closure decomposes as the disjoint union of the closures of the parts of the tuple in individual equivalence classes. Every class contains a basis point, and every nonsingleton class contains at least two basis points, by applying this description to the finite supports.

On $`B`$ the equivalence relation is exchangeable. Almost surely there is no finite nonsingleton class there, since for each fixed $`x\in B`$ its other class members, on the event of bounded class size, form a finite exchangeable subset of $`B\setminus\{x\}`$. Thus each nonsingleton class has unbounded rank.

In such a class take $`k\ge4`$ independent points. Their finite closure is a projective space $`\mathrm{PG}(k-1,r)`$ for a prime power $`2\le r\le q`$. Indeed all lines there contain at least three points and the Veblen axiom follows from the meeting of coplanar lines. The dimension is at least $`k-1`$ by the strictly increasing chain obtained by adjoining basis points, and the tuple generates the space by lines. Apply the [finite projective space theorem as used in the earlier geometry argument](../panel-completion/geometry.md#3-projective-spaces-from-finitely-many-points). It gives the claimed dimension and a field order bounded by the line size bound $`[2]_q`$. Matroid ranks agree with projective ranks because closures are exactly the sets generated by lines. Smaller flats are obtained by extending a basis first. The order is common within the class since any two lines lie in a common such flat.

This proves a finite projective completion for every span in §1, with singleton classes allowed. All conclusions still hold if finitely many anchors are assigned arbitrary probability densities, by weighting the countable law by the finite product of their density ratios to $`w`$. This changes the finite anchored laws to the indicated ones by §1. The auxiliary density itself can be any strictly positive finite probability density.
