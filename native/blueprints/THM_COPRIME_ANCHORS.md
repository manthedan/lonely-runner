# THM_COPRIME_ANCHORS

[THM_COPRIME_ANCHORS](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_COPRIME_WINDING].** Let $`C_k(n)`$ consist of clearances on connected $`k`$-subtori of $`\mathbb T^n`$ containing a circle $`t\mapsto tV`$ for **distinct, pairwise coprime positive** entries of $`V`$. Thus $`C_1(n)`$ is the ordinary coprime spectrum. Let

```math
h=4,\quad h=p\ge5,\quad\text{or}\quad h=2p\ge6
```

where $`p`$ is prime. Write $`I=(0,1/h)`$. Then for all $`k\ge1`$ on $`I`$,

```math
C_k(k+h-1)=C_1(h),\qquad
\operatorname{acc} C_k(k+h)=\operatorname{acc} C_1(h+1).
```

Here $`\operatorname{acc}`$ takes limits of distinct values. We give a finite residue test at each proposed lower-dimensional anchor, classify reciprocal accumulations and give a rule for higher derivatives.

**Step 2 [uses THM_VOLUME_ANCHOR].** We claim every such torus of codimension at most $`h-1`$ with clearance $`L\in I`$ has the same clearance on a parallel sublist $`F`$ of at most $`h`$ coordinate rows. Use integral character coordinates. As in [Codimension Spectrum](THM_CODIMENSION_SPECTRUM.md) maximize $`|F|-a\operatorname{rank}F`$ for $`h/2<a<1/(2L)`$. The chosen nonempty $`F`$ has clearance $`L`$. Indeed each outside sublist has size at most $`a`$ times its rank on a connected component of a fixed $`F`$-fiber, and the volume lemma clears the outside beyond $`L`$. At rank $`s`$ we have $`as\le|F|\le h-1+s`$, forcing rank one or rank two with exactly $`h+1`$ entries.

For $`h=4,5`$ if $`F`$ has rank two, apply [Five Forms](THM_FIVE_FORMS.md) Step 11 and [Six Forms](THM_SIX_FORMS.md) Step 11 to its plane. In the circle times free coordinate case retain just the parallel rows. The exceptional planes cannot occur. In the former, $`4aB+4bC`$ and at least one of $`B,C,B+C`$ take even values on any winding. In the latter, among four integers at least two unordered pairs have even difference. For prime $`h\ge7`$ apply [Prime Reduction](THM_CONIC_OWNERS.md) Step 8.

**Step 3 [uses 2, THM_TIE_PENCILS].** Let $`h=2p`$. The following needs only a winding with at most one even entry and a possibly different winding with at most one $`p`$-multiple. In a rank-two $`F`$ take an integral basis of its row lattice. This preserves clearance by surjectivity, and windings still give integral vectors in the new parameters. There must be one even entry on the first winding, by the half test. Its row $`e`$ must be divisible by $`p`$ in these parameters. Otherwise add to that half point a digit vector divided by $`p`$, nonzero on $`e`$. All odd entries still clear $`1/(2p)`$ by denominator parity, and now $`e`$ clears it too.

Thus there is exactly one heavy row $`pw`$, and the light directions miss the one annihilating the second winding modulo $`p`$. By [Tie Pencils](THM_TIE_PENCILS.md) Steps 1–5 some projective direction has at least $`p+2`$ rows counting the heavy one. This argument also works at $`p=3`$. In its Step 3 include $`t=1/(2p)`$ in the interval, so when $`|gu|\ge p`$ a half-open interval of length at least one suffices. No later steps are needed.

At most $`2p`$ rows lie in that direction by generation. These rows alone carry clearance $`L`$. At any better point take the $`p`$ digit translations fixing the class. Each other row spoils at most one digit at threshold $`L`$, and there are at most $`p-1`$ other rows. Maximize again within the class as in Step 2. Rank two is now impossible by size, proving the claim.

**Step 4 [uses 2–3].** Take the entries of the original coprime winding on $`F`$, calling them $`U`$. Their clearance is exactly $`L`$ by surjectivity onto the one-dimensional image. Write $`m=|U|`$. A union bound gives $`2mL\ge1`$. For $`L=a/b<1/2`$ reduced, every maximizing time is $`r/b`$ with $`r`$ a unit. Indeed at least two different entries are active by the nonzero slopes, and both give integral values after multiplying by $`b`$ at that time. Use their coprimality and then reduction of $`L`$. Rationality follows from the finite linear pieces of the distance functions.

We may enlarge $`U`$ to any desired finite size without changing $`L`$. Fix a maximizing time $`r/b`$. At each addition prescribe the new residue times $`r`$ equal to the unit $`a`$ modulo $`b`$ and the new residue at every old prime outside $`b`$ equal to one. CRT gives arbitrarily large choices. Conversely, append independent coordinates to any coprime $`h`$-speed circle and take distinct fresh primes on them. This proves the first equality.

**Step 5 [size].** In fact

```math
m\ge\lceil h/2\rceil+2.
```

For $`h=4,5`$ the three-speed and four-speed bounds suffice by Five Forms Step 3 and INPUT_FOUR_SPEEDS. For $`h=2p`$, if $`m=p+1`$, at most one speed is divisible by $`p`$. With none, use $`1/p`$. Otherwise write that entry as $`pw`$. At $`x=(y+\beta)/p`$ with $`\|wy\|\ge1/(2p)`$ the other $`p`$ entries each forbid at most one digit. It suffices to tie any one of them $`g`$, taking $`gy=1/2\bmod1`$. If no such test is possible then $`2g`$ divides $`w`$ for each $`g`$, since the image of each half-level set under $`w`$ is a coset contained in an arc of length $`1/p`$ about zero, necessarily the singleton zero. Now $`y=1/(2w)`$ makes every light row forbid only zero, again a contradiction.

**Step 6 [odd size, uses 4].** Let $`h=p\ge7`$ and suppose $`m\le(p+3)/2`$. Compare [Perarnau–Serra Proposition 22](https://pure-oai.bham.ac.uk/ws/portalfiles/portal/29405874/Perarnau_Correlation_among_runners_Journal_Combinatorics.pdf#page=20). We give an independent proof for coprime lists. Again exactly one speed $`H`$ is divisible by $`p`$. At any time with $`H`$ safe, translate by all multiples of $`1/p`$. Every other speed spoils at most two choices at threshold $`1/p`$, so $`m=(p+3)/2`$.

Let $`f`$ be the largest speed other than $`H`$. It exceeds $`p`$. Otherwise the $`(p+1)/2`$ distinct entries outside $`H`$ are below $`p`$, forcing an even one. But the only even entry must be divisible by every even $`d\le p`$ by testing time $`1/d`$. In particular it is divisible by $`p-1`$ and $`p-3`$, whose lcm exceeds $`p`$.

For any $`g`$ other than $`H,f`$ and any $`j`$ with $`\|g j/f\|<1/p`$, we must have $`\|Hj/f\|<1/p`$. Otherwise translate $`j/f`$ as before. The speed $`f`$ spoils only one choice, which is also spoiled by $`g`$, leaving at most $`p-1`$ spoiled. Consequently the unit $`Hg^{-1}`$ modulo $`f`$ sends $`\{-R,\ldots,R\}`$ into itself, where $`R=\lfloor f/p\rfloor\ge1`$. It must equal $`\pm1`$, since in centered coordinates successive products cannot wrap within this interval when $`3R<f`$. This requires $`(p-1)/2>2`$ different positive $`g<f`$ in only two residues.

**Step 7 [uses 2–6].** Suppose a connected torus $`T`$ with a coprime winding has $`L(T)=L\in I`$ on a parallel sublist $`F`$ of size $`m`$. Let $`T'`$ be any connected subtorus of $`T`$ with a coprime winding, of codimension at most $`h-1+j`$ in the ambient torus. Suppose

```math
j\le m-1-\lceil h/2\rceil.
```

The rows of $`F`$ on $`T'`$ still have rank one. Let $`C`$ include all rows parallel to them there. On each connected component of a $`C`$-fiber any remaining sublist $`J`$ has rank $`r`$ with $`|J|\le h+j+r-m`$, hence $`|J|\le\lfloor h/2\rfloor r`$ for nonempty $`J`$.
 Thus the volume lemma allows clearance beyond $`L`$ on those remaining rows. The clearance of $`T'`$ is exactly that on $`C`$, which has size at most $`h+j`$. By Step 4 it belongs to $`C_1(h+j)`$.

**Step 8 [uses 7].** For $`j\ge1`$, take a value of $`\operatorname{acc}^j C_k(k+h+j-1)`$ in $`I`$. It is the clearance of a connected torus $`T`$ of codimension at most $`h-1`$ containing a depth-$`j`$ tree of original tori. Indeed for a sequence of distinct values approaching it choose a corresponding sequence of tori, and pass to a subsequence along which every integer relation eventually holds or eventually fails. Those eventually holding form a saturated lattice. The connected torus cut out by that lattice contains the late tori by finite generation. Their Haar measures converge to its Haar measure by characters, so clearances converge to its clearance. The dimension strictly increases from the common dimension on a further subsequence, or the tori would eventually be equal. Induct on $`j`$, keeping at each vertex infinitely many children with distinct values approaching the parent and dimension dropping strictly on edges. Every vertex contains a coprime winding from a leaf.

Use Steps 2–6 on this root $`T`$. If $`j\le m-1-\lceil h/2\rceil`$, Step 7 puts all leaf values in $`C_1(h+j)`$. Hence the root value belongs to $`\operatorname{acc}^j C_1(h+j)`$. The reverse inclusion always holds by free coordinates. This proves the second equality of Step 1 by taking $`j=1`$.

**Step 9 [uses 4,7–8].** Here is an exact criterion for $`\lambda=a/b\in I`$ reduced to belong to this first accumulation set. Take a coprime scalar list $`U`$ of size $`m\le h`$ with clearance $`\lambda`$. Write

```math
D=\{r\bmod b:\min_{u\in U}\|ru/b\|=\lambda\}.
```

There must exist such a list and $`1\le l\le h+1-m`$ residues $`c_1,\ldots,c_l\bmod b`$ with

```math
\gcd(c_i,b,\prod U)=1,\qquad
\gcd(c_i,c_j,b)=1\quad(i\ne j),\qquad
\min_i\|c_i r/b\|<\lambda\quad(r\in D).
```

Indeed use a sequence for $`C_1(h+1)`$ and its limit $`T`$ of Step 8. The image on $`F`$ is a circle with primitive speed vector $`U`$ up to sign. The speeds at $`F`$ of each sufficiently late list equal this same $`U`$, since they are common integer multiples and are pairwise coprime. Every late value is at most $`\lambda`$ and eventually strictly less by distinctness. Use the other speeds modulo $`b`$.

Conversely take successively arbitrarily large new speeds in those residue classes. At primes dividing a previously chosen speed and not dividing $`b`$, require residue one. The displayed gcd conditions give pairwise coprimality. The enlarged list has clearance strictly smaller by Step 4. As all the new speeds tend to infinity it tends to $`\lambda`$. Indeed on any fixed short neighborhood of an old maximizer each new speed spoils a fraction $`2\lambda+o(1)`$, and $`2l\lambda<1`$ by Step 5. Pad to $`h+1`$ by Step 4 and pass to distinct values.

**Step 10 [uses 9].** In particular, for an integer $`b>h`$,

```math
\frac1b\in\operatorname{acc} C_k(k+h)
  \quad\Longleftrightarrow\quad
b=h+1\text{ prime and }\frac1b\in C_1(h).
```

Indeed for $`a=1`$ a residue hitting even one maximizer must be zero. Thus $`b`$ is coprime to the old product. If $`b`$ had a proper prime divisor $`q`$, then $`1/q`$ would already clear the old list beyond $`1/b`$. Thus $`b`$ is prime. For every nonzero $`r\bmod b`$ the old clearance at $`r/b`$ is at least $`1/b`$, hence maximal. Opposite slopes at these maxima force both $`1`$ and $`-1`$ among the residues $`ru\bmod b`$. So $`U`$ must represent every nonzero class, forcing $`m=h=b-1`$. Conversely at prime denominator no old speed can vanish modulo $`b`$ by Step 4. Use one zero residue. For $`h=4`$ the example $`1,3,4,7`$ gives $`1/5`$ as an accumulation value in every dimension.
