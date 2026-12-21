# The scalar weight in a long interval of heights

[Main results and proof index](README.md)

Continue the [compact two-stock model](odd-tight.md), with two near-full odd stocks $`A,B`$ and residual columns $`v_i=(a_i,b_i,h_i)`$ of masses $`\lambda_i`$ totaling two.

**Proposition L.** If the three residual coordinates have finite absolute first moments, then

```math
D=\sum_i\lambda_i |h_i|\le2.
```

We prove this by assuming $`D>2`$. Combining two disjoint residual selections with interior stock corrections gives exactly one carry if the union also has interior corrections. This yields an additive integer weight on the individual positions. We first control the weight at interior heights, then compare the endpoints with selections of unit height.

## 1. Coordinates and the height interval

Retain main positions of the rational types by diagonal truncation so that the three absolute first moments converge to their type moments. For example increase a finite list of types sufficiently slowly that the errors of its empirical masses, weighted by $`1+\|v_i\|`$, have sum tending to zero. Thus the real sums on any $`o(p)`$ of these positions are $`o(p)`$, by first discarding the tail outside a fixed finite list. For arbitrary selections of main positions we can take a subsequence with the counts divided by $`p`$ tending to $`\theta_i\in[0,\lambda_i]`$ on each type. Their normalized real sums then tend to $`\sum_i\theta_i v_i`$.

All positions outside the two stocks and these main positions are exceptional. Adjoin minus the total including its mark as one further exceptional position. There are $`o(p)`$ exceptional positions. By the [length and mark bounds](../parity-planes/tools.md) every proper nonempty projected zero of this augmented list has odd mark and length in $`[p+1,3p-2]`$.

Set

```math
L=\sum_{h_i<0}\lambda_i |h_i|,\qquad U=\sum_{h_i>0}\lambda_i h_i,\qquad
J=(-L,U).
```

Reverse the sign of $`h`$ if necessary so that $`U>1`$. Choose a height-one lattice vector $`C`$ for the third basis vector, possible since the $`h_i`$ have gcd one. In the resulting coordinates the lattice splits as

```math
\Gamma=\Lambda\oplus\mathbb Z C,\qquad
\mathbb Z^2\subseteq\Lambda\subseteq M^{-1}\mathbb Z^2,
```

with $`M`$ a fixed even multiple of the denominators. Keep $`a_i,b_i`$ for the recentered low coordinates. Such shears preserve rank and the two projected lattice restrictions. The finite group $`G=\Lambda/\mathbb Z^2`$ records the fractional low shifts from integer combinations of the residual labels of height zero.

### Tests at a prescribed level

Allow arbitrary exceptional subsets $`T`$ varying with $`p`$. Pass to a subsequence where their three field sums normalized by $`p`$ converge modulo one and their marks are fixed. Write $`\zeta_T`$ for the limiting height phase. The levels for $`T`$ are

```math
r\in J,\qquad r+\zeta_T=0\pmod1.
```

At any such level we can choose finite open residual fractions with $`\sum_i h_i\theta_i=r`$, including witnesses for rank, the gcd and lattice generation. Indeed $`J`$ is exhausted by the intervals swept out on finite sets, and any extra witnesses can enter with arbitrarily small positive fractions. The lattice has a finite generating set among the columns since their denominators are bounded.

Choose integer heights $`n_p\equiv-h(T)\pmod p`$ with $`n_p/p\to r`$. A prescription of count residues $`m_i\bmod M`$ requires only

```math
\sum_i h_i m_i\equiv n_p\pmod M.
```

Round independently to these residues. The error in the height is $`o(p)`$ and divisible by $`M`$. Correct it exactly on the gcd witnesses by a fixed Bézout combination of multiples of $`M`$. This preserves the limiting fractions and residues.

Explicitly, if $`\tau_T`$ is the limiting pair of normalized low phases of $`T`$, the limiting stock fractions $`(x,y)`$ satisfy

```math
(x,y)\equiv -(a\cdot\theta,b\cdot\theta)-\tau_T+
  (p^{-1}\bmod M)(a\cdot m,b\cdot m)\pmod{\mathbb Z^2}.
```

Here we pass to a subsequence fixing the finite residue data. The plus sign occurs because stock counts negate the residual field sums.

For fixed real fractions the possible pairs of normalized stock corrections modulo one constitute one translate of $`G`$. To see this explicitly, let $`q`$ be the residual coefficients in an integer representation of $`C`$. Thus $`h\cdot q=1`$ and the two low sums on $`q`$ are integers. The count residues

```math
m=n_p q+p v\pmod M,\qquad h\cdot v=0,\quad v\text{ integral},
```

are compatible. By the [phase formula](../parity-planes/conditional-phases.md), the additive shift of the two **correction** phases is $`(a\cdot v,b\cdot v)`$ modulo $`\mathbb Z^2`$, giving all of $`G`$. Conversely, subtracting the height times $`q`$ from any count vector leaves the low sums unchanged modulo integers. Multiplication by $`p^{-1}\bmod M`$ permutes $`G`$, proving the assertion. This also shows that centers from any actual counts, even at closed limiting fractions, can be matched using just the fixed generation witnesses.

A **generic test** uses such open fractions at a level in $`J`$ with both limiting stock counts strictly in $`(0,1)`$. Its corrections give actual proper nonempty projected zeros for large $`p`$. We can avoid the low cuts for every shift at once by independence of the low gradients on the height slice. In fact no integral cut is possible there for any shift. Otherwise a single cut could be crossed away from the other by that independence. Fix $`T`$ and the count residues modulo $`M`$ on both sides. The raw low differences are even integers, so the single wrap would change parity. These comparisons persist under enlarging the finite type set by small perturbations at fixed height.

## 2. The carry and the low grid

Take disjoint exceptional subsets $`T,T'`$ at levels $`r,s`$, with $`r,s,r+s`$ in $`J`$. We can choose generic tests with disjoint main selections, generic union and arbitrary allowed shifts on each test. For levels of the same strict sign split an interior choice at $`r+s`$ proportionally. For opposite signs first work separately within the two sign classes and then perturb to open fractions. If zero is an interior level, tiny balanced choices handle one or both levels zero. All constructions permit positive slack in the joint capacity on finitely many witnesses, so the two roundings can be made simultaneously.

In each stock add the two individual correction counts and reduce modulo $`p`$ to get the corrected union. Only the main and exceptional selections need to be disjoint. We compare the stock counts arithmetically, using the fact that each of the three tests separately has available corrections. Each of their marks is odd. Each stock can carry at most once and each carry changes parity. Thus there is **exactly one carry**. It is visible on the limiting fractions since the union avoids both integral cuts.

Both coordinate projections of $`G`$ are injective. Indeed on an ordinary test ($`T=\varnothing`$) at level one, all the corrected real sites at fixed main fractions and varying shifts belong to $`\Gamma`$. Each has odd character by [the compact model, §2](odd-tight.md). If one projection had a kernel of order $`e\ge2`$, consecutive sites on a horizontal or vertical fiber would differ by one stock vector divided by $`e`$. That difference has character zero, contradicting character one on the stock vector.

Write $`d=|G|`$. Take two ordinary tests at levels $`r=s=1`$ if $`U>2`$, or $`r=s=0`$ otherwise, since in the latter case $`L>0`$. Each coordinate of each translated grid consists of $`d`$ equally spaced values. Fix a member of the first grid and vary the second. The upper set giving a first-coordinate carry is the complement of the upper set giving a second-coordinate carry. Every nontrivial upper set for the first coordinate occurs as the fixed member varies. Indeed, writing the two sorted first coordinates as $`(i+u)/d,(j+v)/d`$ for $`0\le i,j<d`$ and $`0<u,v<1`$, a carry occurs exactly when $`i+j+\lfloor u+v\rfloor\ge d`$. Equality $`u+v=1`$ is excluded by genericity of the union. Hence the second-coordinate order reverses the first-coordinate order, giving

```math
G=\{(j/d,-j/d)\bmod\mathbb Z^2:0\le j<d\}.
```

In particular $`a_i+b_i`$ is integral on every type. The restriction of $`\chi`$ to $`\Lambda`$ is the sum of low coordinates modulo two. Indeed adjacent corrected sites differ by $`(1/d,-1/d)`$ and are both odd. This vector together with the two stock vectors generates $`\Lambda`$. For $`d=1`$ the two stocks suffice.

For any $`T`$, all $`d`$ correction pairs on the same main fractions have the same real sum. To see this choose $`\xi\in\{0,1\}`$ lifting $`\chi(C)`$ and use preliminary integer weights $`a_i+b_i-\xi h_i`$ on the main positions and one on the stocks. On two such tests the difference of these totals belongs to $`2p\mathbb Z`$. It vanishes modulo $`p`$ by equality of the field projections outside $`T`$, and modulo two by the mark character and equality of the corrected marks. Divided by $`p`$ it tends to the difference of the two sums of stock fractions, strictly between $`-2`$ and $`2`$. This proves equality.

## 3. The additive scalar

For every level define

```math
F_T(r)=x+y+\sum_i(a_i+b_i)\theta_i-1,
```

where $`x,y`$ are the two limiting stock count fractions on a generic test. This is independent of the choice. We have handled the shifts, and at fixed shift there is no cut, so the linear parts cancel. To compare finite choices on two different supports take their convex combinations on the union, preserving the level.

The same formula applies to limits of actual selections on closed main fractions if the height and both stock fractions stay interior. Fix the low shift on a subsequence using the finite group $`G`$. Mix the closed fractions with an arbitrarily small proportion of open fractions at the same level containing the witnesses. Truncate to a large finite set and restore the height on an interior nonzero-height slot. Finite first moments make this correction and all errors in real sums arbitrarily small. The two stock fractions converge to their original values since they avoid cuts. This approximation also works at a stock endpoint if one allows either one-sided limit at a cut.

The one-carry rule gives

```math
F_{T\cup T'}(r+s)=F_T(r)+F_{T'}(s)
```

whenever the exceptional subsets are disjoint and $`r,s,r+s\in J`$ are compatible levels. Put $`\alpha=F_\varnothing(1)`$. The corrected ordinary lattice site has character one. Its low coordinates have integral sum $`1+\alpha`$ and its height is one. Thus $`\alpha`$ is an integer and $`\chi(C)=\alpha\bmod2`$. Recurrence by adding the ordinary level one gives

```math
F_T(r)=\alpha r+\delta_T
```

on all levels for $`T`$, which differ by integers. We have $`\delta_\varnothing=0`$. For any disjoint $`T,T'`$ the offsets add. Indeed the interval $`\tfrac12 J`$ has length greater than one, so each height target has a representative there, and the sum of the two representatives belongs to $`J`$.

Give the two stocks weight one and the main terms integer weights

```math
w_i=a_i+b_i-\alpha h_i.
```

These have the correct parity by the character. For each exceptional subset $`T`$ lift its residue in the same field linear form by setting

```math
w(T)=p-(\text{two stock counts})-\sum_i w_i k_i
```

in an actual corrected test with main counts $`k_i`$. Its parity is $`c(T)`$ by oddness of the corrected mark. On any sequence of tests with limiting interior height and stock counts, the formula for $`F_T`$ gives $`w(T)/p\to-\delta_T`$ after taking the indicated subsequences.

### Uniform choice of the lifts

Fix a closed interval of length greater than one inside $`\tfrac12 J`$. For each $`T`$ choose, among actual corrections with normalized main height in this interval, one maximizing the minimum distance of the two normalized stock counts from $`0,1`$. Such choices exist for all large $`p`$ and their stock clearance is bounded below uniformly. Otherwise take a sequence of violating subsets, pass to limiting phases and use a generic test at a compatible level strictly inside the chosen interval. This supplies positive clearance. The maximizing choices need not have interior main fractions, which is why we extended $`F_T`$ to closed fractions.

On any sequence of disjoint $`T,T'`$ take common subsequences of the phases, marks and selected main fractions for them and their union. Then

```math
\frac{w(T)+w(T')-w(T\cup T')}{p}\longrightarrow
  -\delta_T-\delta_{T'}+\delta_{T\cup T'}=0.
```

The left side is an integer by the field residue. Thus exact additivity holds eventually, uniformly over all disjoint pairs by the same violating-sequence argument. In particular the lifts are sums of integer weights on the individual exceptional positions.

Every actual projected zero with limiting interior height and stock counts has weight $`p`$ for all sufficiently large $`p`$ along that sequence. Its normalized weight tends to one by the same formula and belongs to $`\mathbb Z`$. The full augmented tuple has weight $`2p`$. Take a generic ordinary test at height one and its complement. The complementary height $`U-L-1`$ belongs to $`J`$ since $`U>1`$, and both complementary stock fractions are interior.

## 4. What a failure at an interior height would require

Every proper nonempty projected zero has weight an odd multiple of $`p`$, by the field linear form and the parity of each weight. Suppose along a sequence that the limiting main height is interior but the weight differs from $`p`$. Take complements as necessary so that the weight is at most $`-p`$. This preserves interiority of the height, since $`r\mapsto U-L-r`$ exchanges the endpoints of $`J`$.

Approximate the limiting main fractions by generic ones at the same height and the same low center shift, as in §3. The exceptional weight is unchanged. In units of $`p`$ the weight can change by at most two in the limit, since only the two stock fractions can change by full periods. As every generic choice gives weight one in these units, the original weight is $`-p`$, both original stock fractions tend to zero, and both nearby generic stock fractions approach one. The two limiting lengths differ by two, so the length bounds force the selected main mass to be exactly one.

### The flag of the complement

Write $`S`$ for the selected main mass and $`R`$ for its complementary mass one, splitting a type if necessary. The projected complement has length $`3p+o(p)`$ and is minimal. Indeed a decomposition into two nonempty projected zeros would make its mark even. Delete one term and apply [ordinary flag stability](../parity-planes/README.md) in rank three. On a subsequence the remaining projected terms have $`p+o(p)`$ positions in each row

```math
e_j+\langle e_1,\ldots,e_{j-1}\rangle
```

of a basis, up to $`o(p)`$ positions outside the rows.

The nearly full stocks $`A,B`$ each occupy one whole row up to $`o(p)`$ losses, because the rows are disjoint and all copies of one projection are in the same row. The two rows are distinct by their sizes. Every row earlier than the remaining row is a stock row. By triangular elimination the span of those earlier basis vectors is contained in the span of $`A,B`$, regardless of the ordering. Thus the remaining row has constant height in the quotient by the stock span. Each fixed type with positive mass in $`R`$ contributes linearly many positions there. One such type fixes the integer value $`g`$ of that height, and all others must have the same value. It is nonzero by [Theorem D](../parity-planes/plane.md). Reverse the sign of the height for this argument if needed so $`g>0`$.

### Comparing the slopes

At the closed choice $`S`$, both real low sums are minima on the feasible main fractions at that height. Indeed an arbitrarily small strict decrease of either sum would put its correction near zero instead of one. If a feasible decrease exists, first interpolate an arbitrarily short distance towards it, then perturb by a still smaller amount towards a generic choice, with the same low centers as above. The approximation of §3 makes this an open test.

No nontrivial finite nonnegative combination on $`S`$ can cancel height. Removing a small multiple of such a combination would show that both its low sums are nonpositive. We may take the combination rational, since the constraints are rational. Clearing denominators and adjoining the corresponding bounded stock counts then gives a projected zero of bounded length. Thus the heights in $`S`$ have a single strict sign. If negative, $`S`$ would contain all the negative mass and no positive mass, giving the lower endpoint. Hence all main heights are positive.

For $`i`$ on $`S`$ and $`j`$ on $`R`$, exchange a small fraction respecting height. Minimality gives

```math
a_i/h_i\le a_j/g,\qquad b_i/h_i\le b_j/g.
```

Equality in just one coordinate is impossible. On the actual selection remove $`g`$ copies of type $`i`$ and add $`h_i`$ of $`j`$, repeating a small positive fraction of $`p`$ times with repetition count divisible by $`M`$. Availability follows from the positive masses on the respective sides. The exterior mark is unchanged. The equal coordinate needs no change to its stock count, while the other real low sum increases by a small fixed fraction of $`p`$ in even integer units. Its correction wraps from near zero to an available count strictly inside the stock. This changes parity, a contradiction.

Both projected lists satisfy the cone hypothesis since all heights are positive. In each projection some ray has mass at least one, by the [rank-two open selection lemma](../parity-planes/pointed.md) and the projected lattice restrictions. Call such a ray heavy. If a cross-pair equality occurs, every label with its first boundary slope must share both boundary slopes. Indeed compare it to the member of the pair on the opposite side. Every strictly smaller first slope has mass below one since it occurs only on $`S`$ and omits the positive boundary mass there. The same holds for a larger slope on $`R`$. The first heavy ray would therefore give mass at least one on a single line in the original three-dimensional space, excluded in K.

With all cross-pairs strict, a heavy slope must contain the whole of $`S`$ or the whole of $`R`$. Heavy slopes in the two projections cannot contain the same part, again by the residual line bound. Thus after interchanging the low coordinates, $`S`$ is one ray in the first quotient and $`R`$ one ray in the second.

In the first quotient use integral coordinates in its projected lattice with the primitive direction of $`S`$ vertical. The segment on $`S`$ has length at least one in these units, and the transverse coordinates on $`R`$ have one nonzero sign. If their total weighted absolute value exceeds one, the transverse level $`1`$ or $`-1`$ is attained on open fractions. A segment on $`S`$ of length above one then adjusts the other coordinate to an integer. Even with length exactly one this works when the off-ray columns are not all proportional, since their vertical sum varies on the transverse level and can be chosen nonintegral. In either case use finite sets giving a strict crossing, as in [J, §4](../parity-planes/mixed-pair.md). This contradicts the projected restriction. Thus either all off-ray columns are proportional or their transverse range is at most one. In the latter case every transverse magnitude equals one by integrality and mass one. Since $`h_j=g`$ throughout $`R`$ and the vertical ray has nonzero height, either conclusion gives constant $`a_j`$ on $`R`$. Its second slope already gives constant $`b_j`$. Hence $`R`$ yields a third near-full projection, contrary to [H](../parity-planes/three.md).

This proves the weight assertion for all limiting interior heights, including when one or both stock fractions are endpoints.

## 5. Endpoints

Suppose there is a sequence of proper nonempty projected zeros with limiting height an endpoint and weight different from $`p`$. By passing to a subsequence, taking complements and reversing the sign of $`h`$, arrange that the endpoint is $`-L`$ and the weight is $`mp`$ with a fixed odd $`m\le-1`$. Only boundedly many $`m`$ occur by the finite moments and the construction of $`w(T)`$. Reversal changes $`\alpha`$ to $`-\alpha`$, leaving the weights fixed. The interior weight conclusion still holds even when the new $`U`$ is at most one.

In the limiting main fractions, all negative-height mass is selected and no positive-height mass is selected. The zero-height terms are unrestricted. Write $`x,y\in[0,1]`$ for the two limiting stock fractions.

If there is positive mass at height zero we may arrange $`0<x,y<1`$ while retaining the bad weight. On such a type neither low coefficient can vanish by the line bound with a stock. They have opposite signs. Two negative coefficients would give a bounded projected zero. Two positive coefficients would give an even projected zero by taking a small fixed fraction with count divisible by $`M`$ and correcting with the stocks, since both corrections wrap. Now at the proposed failure add or remove a small fixed fraction of one zero-height type in an available direction, again with count divisible by $`M`$. Both new stock counts are interior since the raw changes are nonzero. One wrap would contradict parity. If both wrap, their signs are opposite, so the weight stays unchanged, as it does when neither wraps.

### The comparison at one unit of height

Suppose $`U>1`$. Take a real selection $`P`$ among the positive types alone of total height one, using open fractions within this class on a sufficiently large finite list. Compare the following two choices.

* Use $`P`$ as an ordinary selection at level one, with limiting stock fractions $`x_o,y_o`$.
* Append $`P`$ to the endpoint fractions, keeping the exceptional subset $`T`$. This gives level $`-L+1`$, with limiting stock fractions $`x',y'`$.

Both levels are interior. Take limits of generic choices approximating these closed fractions separately. The choices can have compatible low centers. Indeed let $`e_p`$ be the actual main height of the endpoint selection and take its low shift on a subsequence. Use main heights $`p`$ and $`e_p+p`$ for the two comparisons. Give the ordinary test zero low shift by using the integer representation of $`C`$ in §1. Give the other test the shift of the endpoint selection. More generally we may give the first test any shift $`z\in G`$ if we also add $`z`$ to the endpoint shift in the second test. The construction in §1 realizes each prescription on fixed witnesses for all interior approximations.

The two discrepancies are therefore integers. Subtracting the original and ordinary weights from the combined weight, in units of $`p`$, gives

```math
x'-x-x_o,\quad y'-y-y_o\in\mathbb Z,\qquad
(x'-x-x_o)+(y'-y-y_o)=-m\ge1.
```

An integer on the left is nonpositive unless it is one, which requires $`x=0,x'=1,x_o=0`$ or the corresponding conditions in the second coordinate.

If $`L>1`$ take $`P`$ among the negative types alone at height $`-1`$. Compare it on its own with **removing** it from the endpoint fractions. The two actual main heights are $`-p`$ and $`e_p+p`$. Subtract the chosen ordinary shift from the endpoint shift for the remainder. The same reasoning gives

```math
x'+x_o-x,\quad y'+y_o-y\in\mathbb Z,\qquad
(x'+x_o-x)+(y'+y_o-y)=2-m\ge3.
```

Each integer is at most one except when both new counts tend to one and the original count tends to zero in that coordinate. In both comparisons one of the exceptional endpoint configurations must occur, and $`m=-1`$. Since $`D>2`$ at least one comparison applies. Either excludes a failure with interior $`x,y`$, settling the case with zero-height mass.

### A sign class of mass at least one

All main types now have nonzero height. Consider a sign class of mass at least one and total absolute height strictly above one. Such a class exists because the mass is two, the heights are nonzero integers and $`D>2`$.

On the unit-height slice within that class choose $`P`$ generically. Each low sum can avoid integer values unless its row is an integral multiple of height throughout the class. Indeed a row constant on the relative open slice must be proportional to height, and a nonintegral constant already avoids the cut. Include finite witnesses for each nonproportionality. With zero low shift for the ordinary test, the comparisons above require at least one ordinary stock fraction at a cut. Thus, say, $`a_i=c h_i`$ on the class with $`c\in\mathbb Z`$. The other low coefficient cannot be proportional to $`h`$ on this class, since otherwise a residual line has mass at least one.

Let $`g_0`$ be the gcd of the absolute heights on this class, and $`\sigma`$ their sign. Suppose their total weighted absolute height exceeds $`g_0`$. Choose integral coefficients $`n`$ supported on the class with $`h\cdot n=\sigma g_0`$. Take open fractions $`\theta`$ there of height $`\sigma g_0`$ on a finite list including this support and witnesses to variability of the second slope. Use [integer rounding](odd-tight.md) on the height row to obtain

```math
h\cdot k=\sigma p g_0,\qquad k\equiv pn\pmod M,\qquad k/p\longrightarrow\theta.
```

The first correction is exactly zero because $`a_i=c h_i`$. The second correction has limiting phase $`b\cdot n-b\cdot\theta`$ modulo one by the prescribed residues. The real sum $`b\cdot\theta`$ varies on this slice, so choose the fractions to avoid both the cut of this translated phase and the one phase that puts the combined or subtracted correction at a cut.

In the positive class take the actual selection disjoint from the proposed failure. In the negative class take it from the selected main positions. The endpoint fractions guarantee availability in either direction. The piece corrected on its own and its addition to, or removal from, the original are actual projected zeros with interior heights and one interior stock count. Therefore both have weight $`p`$ by §4. In the addition case combine the piece with the original, and in the removal case add it back to the remainder. There must be one carry by parity, and only the second stock can carry because the piece uses no first stock. Thus the weight of the original is $`p`$ as well, a contradiction.

### Two constant heights

A sign class of mass greater than one has total absolute height above its gcd, and for mass one equality requires constancy. Apply the preceding argument to every class satisfying its hypotheses. The only remaining possibility is that both signs occur with mass one each, with constant heights $`g,-j`$ for positive integers $`g,j`$. At least one of $`g,j`$ exceeds one.

On any nontrivial finite nonnegative rational combination cancelling height, the two low sums cannot both be nonpositive. Clearing denominators and adjoining stock counts would give a bounded projected zero. Nor can both be positive, since repeating a cleared block an even number of times equal to a small fixed fraction of $`p`$ gives two wraps and even mark. Thus the low vectors of these combinations have a common orientation, say first coordinate strictly positive and second nonpositive. Indeed if $`(r,-s)`$ and $`(-t,w)`$ both occurred with $`r,w>0`$ and $`s,t\ge0`$, their positive rational combinations would meet a forbidden region. If $`s/w<r/t`$ use a coefficient ratio strictly between them, interpreting $`r/0`$ as infinity. Otherwise use $`r/t`$ to make both coordinates nonpositive.

It follows that in the first quotient $`(h_i,a_i)`$ every positive-class slope $`a_i/h_i`$ is strictly larger than every negative-class slope. There is no nontrivial nonnegative relation, and the open selection lemma gives a heavy ray, necessarily an entire sign class. As in §4 the other class either lies on a single ray or has constant primitive transverse coordinate. Since its height is constant, $`a_i`$ is constant within each of the two classes. Both classes must have varying $`b_i`$ by the residual line bound.

If $`g>1`$, choose $`P`$ of total height one within the positive class with nonintegral second sum and use zero ordinary shift. An integral first sum is necessary by the positive-unit comparison. In the ordinary test approximate $`P`$ by mixing in a small amount from the negative class and increasing the positive amount to keep the height fixed. The strict first slope separation increases the first real sum. Thus its correction approaches one, whereas the addition comparison requires $`x_o=0`$. This excludes $`g>1`$.

We are left with $`g=1`$, $`j>1`$. For a negative-class $`P`$ of height $`-1`$ choose the second sum generic for every shift. The removal comparison now requires an integral first sum on $`P`$ when using zero ordinary shift. If $`d>1`$ choose a nonzero first shift from $`G`$ for the ordinary test instead, subtracting it from the endpoint shift for the remainder. Now neither ordinary low count is at a cut. This is impossible, so $`d=1`$ and both low coordinates are integral throughout. Write $`a_+,a_-`$ for the two class constants. Integrality of the first sum on $`P`$ means $`a_-/j`$ is integral.

Subtract $`a_+ h`$ from $`a`$. The new positive constant is zero and the negative one is $`kj`$ for some positive integer $`k`$ by strict slope separation. If $`k>1`$, take positive mass $`1/k`$ and negative mass $`1/(kj)`$, achievable on open fractions. They give the projected lattice point $`(h,a)=(0,1)`$ on two independent directions, a forbidden cut. Hence $`k=1`$. Adding $`h`$ to $`a`$ gives the normalization

```math
a_+=1,\qquad a_-=0.
```

Also subtract from $`b`$ the maximum of its positive-class values times $`h`$. The maximum exists since the values are integers and $`j b_i+b_\ell\le0`$ for every positive type $`i`$ and negative type $`\ell`$ by the common orientation. Then all resulting $`b_i`$ on both classes are nonpositive. Each class has some strictly negative values by variability.

Such changes adjust $`\alpha`$ by the change in $`a+b`$ per unit of height, preserving all weights. At ordinary height $`-1`$ the new first low sum lies strictly between zero and one on generic tests, and the second is negative. Consequently

```math
-\alpha=F_\varnothing(-1)=
  \left\lceil\sum_i a_i\theta_i\right\rceil+
  \left\lceil\sum_i b_i\theta_i\right\rceil-1\le0.
```

Increase the main height by one from the lower endpoint. Take proportions $`1-jt`$ of the positive class and $`1-t`$ of the negative class, with $`t>0`$ sufficiently small. This gives level $`1-j`$. The changes $`\Delta a,\Delta b`$ of the real low sums from the original endpoint satisfy

```math
\Delta a=1-jt<1,\qquad \Delta b<0,
```

since as $`t`$ decreases to zero the change in the second sum tends to the sum of $`b`$ on the positive class, which is strictly negative. Approximate on finite sets as in §3, preserving the strict inequalities and avoiding both cuts. Use the original exceptional subset. The new count fractions $`x',y'`$ are interior and give weight one in normalized units. Since the low grid is trivial, the two numbers

```math
x'-x+\Delta a,\qquad y'-y+\Delta b
```

are integers bounded above by one and zero respectively. Their sum is $`1-m+\alpha\ge2`$, impossible. This concludes the endpoint argument.

## 6. Degree obstruction

If any proper nonempty projected zero failed to have weight $`p`$ along a subsequence, compactness would put its limiting height in one of the cases excluded in §§4–5. Thus for all sufficiently large primes along the sequence the additive integer weight is $`p`$ on every such zero. On the original tuple multiply the projected-zero indicator by $`1-\binom{w}p`$ in $`\mathbb F_p`$. As in [K, §4](odd-free.md), the resulting polynomial represents the empty-set indicator in degree at most $`4p-3<4p-2`$. This contradiction proves Proposition L.
