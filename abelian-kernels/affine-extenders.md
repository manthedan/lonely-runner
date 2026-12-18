# A common character for the last extension in rank two

[Main results and proof index](README.md)

This gives one further reduction for unequal invariant factors. It uses the known classification of minimal zero-sum sequences of maximum length in rank two, in the form stated by [Geroldinger and Zhong, Lemma 3.6](https://arxiv.org/pdf/1706.06907#page=13). No priority claim is made.

Let $`K=C_s\oplus C_{st}`$ with $`s\ge2`$ and $`t\ge1`$. Put $`D=s+st-1=D(K)`$. If $`B`$ is a zero-sum-free list of length $`D-2`$, define

```math
E(B)=\{x\in K:B\text{ followed by }x
\text{ is zero-sum-free}\}.
```

**Lemma.** There is a surjection $`\omega:K\to C_s`$ with $`\omega(x)=1`$ for every $`x\in E(B)`$.

This is sharp in the sense that $`E(B)`$ can be the entire fiber, for example on taking $`s-2`$ copies of the first basis generator and $`st-1`$ of the second. The missing negatives of subset sums are then exactly the elements with first coordinate one.

## 1. Completions

We work in $`Q=K/sK=C_s^2`$, denoting projections by bars, and write $`c=-\overline{\sum B}`$. For $`x\in E(B)`$ let $`y=-x-\sum B`$. The list $`B,x,y`$ is a minimal zero-sum sequence of length $`D`$. Indeed a proper zero sum or its complement would avoid $`y`$. In particular $`y\in E(B)`$ and $`\bar x+\bar y=c`$. Call this a completion. When $`E(B)`$ is empty any surjection suffices.

We record precisely what we need from the cited classification. For each completion we can choose a repeated generator $`f`$ occurring $`ks-1`$ times whose image $`u=\bar f`$ is part of a basis of $`Q`$. All other entries project to one line $`v+C_s u`$ with $`(u,v)`$ a basis. In particular their projections differ from $`u`$ and are nonzero. Here $`k`$ is an integer between one and $`t`$. The possible cases are as follows.

* In Type I, $`f,g`$ are a basis of $`K`$ of orders $`a,b`$ with $`\{a,b\}=\{s,st\}`$ as multisets. The copies of $`f`$ number $`a-1`$, and the other $`b`$ terms belong to $`g+\langle f\rangle`$.
* In Type II, $`f,g`$ generate $`K`$, $`g`$ has order $`st`$ and $`1\le k<t`$. There are $`(t-k)s+\varepsilon`$ copies of $`g`$ for $`1\le\varepsilon\le s-1`$. All other entries outside the $`ks-1`$ copies of $`f`$ are corrections $`g-j f`$ with positive integers $`j`$ totaling $`s-1`$. The classification additionally gives $`\varepsilon\ge2`$ whenever $`s f=s g`$, and if $`s f\ne s g`$ then $`k=1`$.

The projections of $`f,g`$ form a basis since they generate $`Q`$ of order $`s^2`$. Call $`u`$ the chosen distinguished point of the completion. Consider all such choices over all completions.

## 2. The case $`s\ge3`$

For a distinguished point $`u`$, the number $`r_u`$ of deleted entries $`x,y`$ projecting to $`u`$ is determined by the multiplicity of $`u`$ in $`\bar B`$ modulo $`s`$, since $`r_u\in\{0,1,2\}`$ and

```math
\#_{\bar B}(u)+r_u\equiv-1\pmod s.
```

Also the line of the other entries is fixed by $`u`$ and any non-$`u`$ entry of $`\bar B`$, of which at least $`s-2`$ remain. For any one $`u`$ all the possible deleted points are sent to one by some fixed linear form on $`Q`$. For $`r_u=0`$ take the form of value one along the line and zero on $`u`$. For $`r_u=1`$ the two points $`u,c-u`$ are a basis. For $`r_u=2`$ both deleted points are $`u`$.

A distinguished point absent from $`\bar B`$ can occur only when $`s=3`$ and $`r_u=2`$. In that case it equals $`c/2`$. Any linear form having value one on both entries of any completion has value one there too. Hence it suffices to treat the distinguished points present in $`\bar B`$, unless all choices are absent, in which case the unique such point is already handled.

Suppose now two distinct distinguished points $`u,v`$ occur in $`\bar B`$. Each lies on the other's line, so they form a basis of $`Q`$. Every other entry has to be in the intersection of the lines, namely $`w=u+v`$. There is no third distinguished point present, since $`w`$ could be distinguished only if a form sent both $`u,v`$ to one and $`w`$ to zero, requiring $`2=0`$ in $`C_s`$.

In the basis $`u,v`$,

```math
c=(2-r_v,2-r_u).
```

Indeed the second coordinate counts the two deletions off $`u`$, and the first counts those off $`v`$. If $`r_u=2`$ then $`c=2u`$ and $`r_v=0`$. The line for $`v`$ handles both choices. The reverse case follows by interchanging $`u,v`$. If $`r_u=r_v=1`$, both choices give just $`u,v`$. If $`r_u=0`$ and $`r_v=1`$, the choice $`v`$ gives $`v,w`$, both on the line for $`u`$. This also handles the reverse case.

It remains that $`r_u=r_v=0`$. In $`\bar B`$ the multiplicities of $`u,v,w`$ are all $`-1`$ modulo $`s`$ by the total length, so all are at least $`s-1`$.

If any completion with a present distinguished point has Type I and $`a=s`$, then $`B`$ contains $`s-1`$ copies of $`f`$ and $`st-2`$ terms in $`g+\langle f\rangle`$. Its subset sums fill every coset of $`\langle f\rangle`$ of the form $`jg+\langle f\rangle`$, $`0\le j\le st-2`$. Thus every element of $`E(B)`$ maps to one under the $`g`$-coordinate modulo $`s`$, as required for all completions. Type I with $`a=st`$ and $`b=s`$ would leave only $`s-2`$ terms outside the distinguished point, too few.

For Type II with distinguished point $`u`$, the projections of the other terms of $`\bar B`$ are $`v,w`$, each occurring at least $`s-1`$ times. At least one copy of $`g`$ remains since its multiplicity in the completion exceeds $`s`$. Whichever of $`v,w`$ differs from $`\bar g`$ needs at least $`s-1`$ corrections. Their positive coefficients total $`s-1`$. Thus exactly $`s-1`$ corrections occur, all of coefficient one and all still in $`B`$. This forces $`\bar g=w`$, since $`v-u\ne w`$ for $`s\ge3`$. Both deleted entries project to $`w`$. The same reasoning applies with $`u,v`$ interchanged. This finishes $`s\ge3`$.

## 3. The case $`s=2`$

All projections in any completion are nonzero. If $`c\ne0`$, then $`\bar x`$ avoids both zero and $`c`$, so the two remaining points are a basis and the result follows.

Suppose $`c=0`$. Then $`\bar x=\bar y`$. Fix one completion. In Type I with $`a=2`$ there is only one copy of $`f`$, so neither deleted term can equal it. The same filled-coset argument as above works.

In Type I with $`a=2t>2`$ the list has the form

```math
h^{2t-1},\ z,\ z',\qquad
\operatorname{ord}(h)=2t,\qquad z+z'=h.
```

The projections of $`h,z,z'`$ are pairwise distinct and nonzero. Type II has this form as well. Indeed $`\varepsilon=1`$ forces $`2 f\ne2 g`$ and hence $`k=1`$. Use $`h=g`$ and $`z,z'=f,g-f`$.

Thus $`B`$ contains $`2t-3`$ copies of $`h`$ and both $`z,z'`$. Its subset sums on $`\langle h\rangle`$ include $`0,h,\ldots,(2t-2)h`$, so at most one extender lies there. On the other coset they include the two translates by $`z,z'`$ of $`0,h,\ldots,(2t-3)h`$. Their complements in that coset are distinct adjacent pairs since $`z\ne z'`$ and $`2t\ge4`$. Thus at most one extender lies on that coset too. At most two distinct nonzero projections in $`C_2^2`$ admit a common form of value one. This proves the lemma.

## 4. A restriction for unequal invariant factors

Consider any exact sequence of finite abelian groups

```math
0\to K\to G\overset\pi\to C_n^3\to0.
```

A vector zero means a nonempty set of positions with sum in $`K`$. In particular one may take $`G=C_n\oplus C_{sn}\oplus C_{stn}`$.

**Corollary.** For every $`\epsilon>0`$ and all sufficiently large $`n`$ in terms of $`\epsilon`$ alone, any list of length greater than $`(D+2+\epsilon)n`$ which has $`D-2`$ disjoint vector zeros using at most $`(D-2+\epsilon/2)n`$ positions has a nonempty zero sum in $`G`$.

Indeed form the list $`B`$ of the $`D-2`$ sums. They must be zero-sum-free in a counterexample. Every vector zero on the remaining positions must have sum in $`E(B)`$. Pass to $`G/\ker\omega`$ using the lemma. The remaining list has more than $`(4+\epsilon/2)n`$ terms, while every vector zero there has kernel mark one. This contradicts the [uniform count](../uniform-count/README.md) at $`m=2`$, uniformly even in $`s,t`$.

The corollary only excludes lists with the indicated disjoint vector zeros. It does not settle the general case of unequal invariant factors.

## 5. Other consequences and finite checks

Writing $`\Sigma(B)`$ for sums of nonempty subsets, we have

```math
|\Sigma(B)|=|K|-1-|E(B)|\ge(s-1)st-1.
```

The example in the lemma shows that equality is possible. This is the case one below the maximal zero-sum-free length of the rank-two minimum-subsum problem. For related bounds see [Gao, Li, Peng and Sun, Sections 4 and 6](https://cfc.nankai.edu.cn/_upload/article/files/df/71/c19cfafd423ba2120480295ecad0/9286e0d6-5943-4d0c-afed-3ff00515abcb.pdf#page=8). Their [Lemma 2.1(2)](https://cfc.nankai.edu.cn/_upload/article/files/df/71/c19cfafd423ba2120480295ecad0/9286e0d6-5943-4d0c-afed-3ff00515abcb.pdf#page=3) records containment in a coset disjoint from its subgroup for arbitrary finite abelian $`p`$-groups. Consequently the corollary in Section 4 also holds with $`K`$ any nontrivial finite abelian $`p`$-group. In that argument use a cyclic quotient separating the image of the coset from zero in the quotient by its subgroup. Such a cyclic quotient exists by the direct sum decomposition.

Run [check_extenders.py](check_extenders.py) with standard Python 3 and assertions enabled. It enumerates the sets of subset sums of all zero-sum-free lists of length $`D-2`$ for thirteen rank-two groups. The run tested 5,850,092 allowed one-term extensions and 1,866 distinct final sets across the groups. Of the 1,855 with nonempty $`E(B)`$, every one has a common form of value one, and 105 give the full fiber.
