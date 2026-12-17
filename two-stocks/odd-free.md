# Two odd stocks with an unrestricted scalar quotient

[Main results and proof index](README.md)

**Theorem K.** Suppose along a sequence of odd primes tending to infinity that a zero-sum-free list of length $`4p-2`$ in $`\mathbb F_p^3\oplus C_2`$ contains $`p-o(p)`$ copies of each of two distinct terms $`(A,1),(B,1)`$. Write $`h`$ for the scalar projection to the quotient by the span of $`A,B`$. On a subsequence there is a nonzero scaling of $`h`$, allowed to depend on $`p`$, whose signed representatives on the remaining $`2p+o(p)`$ positions are bounded in probability.

We use the [length and line bounds and cyclic concentration](../parity-planes/tools.md), [Theorem D](../parity-planes/plane.md) on planes through zero, [Theorem H](../parity-planes/three.md) on three near-full projections and the [odd-count bounds](../parity-planes/README.md). A projected zero is a nonempty selection of indexed positions summing to zero in $`\mathbb F_p^3`$. Its mark, the sum of the $`C_2`$ coordinates, must be odd. Its length is between $`p+1`$ and $`3p-2`$.

A line through zero contains at most $`p-1`$ positions. This makes $`A,B`$ independent. In fact **no line can carry residual mass one**, where mass means the limiting number of positions divided by $`p`$ and the residual list $`E`$ omits both stocks. Otherwise the positions on that line are zero-sum-free in projection by the length bound. Cyclic concentration gives one projected value repeated $`p-o(p)`$ times. It differs from both stocks by the line bound, contradicting H. The argument also applies when the line varies with $`p`$, and when the mass is obtained by taking increasing finite sets of limiting types.

## 1. Two rational coefficients

Suppose that no tight scaling as in K exists on any subsequence. Complete $`A,B`$ to a basis and write residual terms in the convention

```math
x_i=a_i A-b_i B+h_i C,\qquad c_i\in\{0,1\}.
```

Apply the [conditional phase lemma](../parity-planes/conditional-phases.md) to the low half-rows $`a/2,b/2`$ and the mark, with distinguished coordinate $`h`$. Changing the choice of $`C`$ adds multiples of $`h`$ to the two low rows, as allowed in that lemma. Keep the notation $`a,b`$ for the resulting rows. The occupied rational types have masses $`\lambda_i`$ summing to two. In tests we prescribe arbitrary fractions $`0<\theta_i<\lambda_i`$ on finite lists of types, count residues modulo a fixed even multiple of all relevant denominators, and the free phases. Include any required finite witnesses for rank or denominators. We may add auxiliary counts of total size $`o(p)`$, divisible by the modulus on each type, with negligible rational phases and unchanged mark. The height sum is exactly zero in the field.

For a residual choice $`J`$ the required numbers of copies of $`A,B`$ are $`[-a(J)]_p,[b(J)]_p`$, using least nonnegative representatives. Both are available if their limiting ratios to $`p`$ are strictly between zero and one. Call such counts interior. Their sum plus $`c(J)`$ must then be odd. An integral cut is a point where a real lift of a correction phase takes an integer value. As in [Theorem G, §1](../parity-planes/three.md), the parity of each actual count is the carry in doubling its least half-coordinate. Crossing just one integral cut at fixed count residues changes that parity and leaves the exterior mark unchanged. Thus any interior cut of one correction must coincide locally with a cut of the other.

Neither low gradient vanishes. Otherwise the adjusted field row would vanish on every occupied type, putting $`2p-o(p)`$ residual terms and the other stock in a plane through zero, contrary to D. Here and below an exact relation on all occupied types applies on all but $`o(p)`$ positions by diagonal truncation.

Suppose the gradients are proportional. They have rational entries in the fraction and free variables, so we can write the forms as $`u f,v f`$ for relatively prime fixed nonzero integers $`u,v`$. An integer Bézout combination of the two rows gives $`f`$, with the identities exact on occupied types by the [phase tools](../parity-planes/phases.md). If $`f`$ has a free part then every phase of $`f`$ is available. For rational $`f`$ its nonzero coefficients have mass strictly above one. Otherwise the types with $`a_i=b_i=0`$ have mass at least one on the line of $`C`$. Thus with $`m`$ the least common denominator of the coefficients of $`f`$ we have

```math
\sum_i\lambda_i|f_i|>1/m.
```

A finite open box already gives an interval of length above $`1/m`$. The residue centers fill the grid of spacing $`1/m`$ after including the denominator witnesses, so again every phase is attained in the interior, even with both signs present.

Every cut of $`uf`$ must be matched by a cut of $`vf`$, and conversely. Testing $`f=1/\max(|u|,|v|)`$ modulo one gives $`|u|=|v|`$. If the two raw correction rows are equal, interior choices with zero count residues give even total mark. If opposite, the stock counts add to $`p`$. Prescribing residue one on any given type and zero elsewhere, with generic interior parameters, makes that type even. This leaves only $`2p+o(p)`$ odd positions, contrary to the lower odd-count bound. Therefore the gradients are independent.

### The two residue centers

An interior cut could now be crossed away from all other cuts. Hence neither row has one. This excludes every free component and forces the rational coefficients of each row to have one weak sign. At small positive fractions with zero count residues, precisely one raw correction is negative by parity. Interchange $`A,B`$ if necessary so that $`a_i,b_i\ge0`$. The grid bound of the phase tools gives

```math
\sum_i\lambda_i a_i\le1/m_a,\qquad
\sum_i\lambda_i b_i\le1/m_b,
```

where $`m_a,m_b`$ are the least common denominators. The bound uses the full range of each form on the box of mass two.

For small positive fractions and arbitrary prescribed count residues, parity reads

```math
[a(J)]_p-[b(J)]_p+c(J)\equiv0\pmod2.
```

For either positive row let $`d(r)`$ denote its half-center for count residue vector $`r`$ and $`z(r)=\{2d(r)\}`$ its center, using representatives in $`[0,1)`$. At sufficiently small positive fractions the least residue has parity $`\pi(r)=\lfloor2d(r)\rfloor`$, including at a cut of the center because the perturbation is positive. Additivity of $`d`$ modulo one gives

```math
\pi(r)+\pi(s)-\pi(r+s)\equiv\lfloor z(r)+z(s)\rfloor\pmod2.
```

Apply the parity equation at $`r,s,r+s`$ separately. The exterior mark is additive, so the two center carries agree, including equality at one. Repeated addition of any element gives equal floors of all positive multiples of the two centers. Thus the centers agree. By their formula in the phase tools, $`a_i-b_i\in\mathbb Z`$ on every occupied type and $`m_a=m_b=m`$.

The same test at residue one on a given type and zero elsewhere gives

```math
c_i\equiv a_i-b_i\pmod2.
```

Indeed the half-centers differ by $`(a_i-b_i)/2`$ modulo one since $`p`$ is odd. The doubles have equal fractional parts, so their integer parts differ by $`a_i-b_i`$ modulo two.

## 2. A cyclic list of mass one

The mass at $`a_i=0`$ is at least one since $`\sum_i\lambda_i m a_i\le1`$ and the residual mass is two. On this part $`b_i`$ is a nonnegative integer. Keep these terms with total $`b`$ at most the $`B`$ stock size. Indeed by first taking finite lists of types, then increasing them sufficiently slowly, the normalized $`b`$ sum converges to the corresponding type mean, at most one. Delete any excess by dropping $`o(p)`$ positive terms. The retained $`h`$ list is cyclic zero-sum-free. A nonempty zero would use no $`A`$ and correct with $`b(J)`$ copies of $`B`$, giving even total mark. Thus this part has mass exactly one, and $`h_i=h_0\ne0`$ throughout it up to $`o(p)`$ deletions by cyclic concentration.

On the remaining mass one we must have $`a_i=1/m`$. If $`m>1`$ then $`b_i\ge1/m`$ there by the congruence, consuming the full second mean bound. Hence $`b_i=0`$ on the first part, giving a third stock at $`h_0 C`$, impossible. Therefore $`m=1`$ and all $`b_i`$ are nonnegative integers. We obtain two rows $`R,D`$ of $`p+o(p)`$ positions each, with

```math
R:\quad h_0 C-b_i B,\qquad
D:\quad A+h_i C-b_i B,\qquad
c_i\equiv\mathbf 1_{i\in D}+b_i\pmod2.
```

Write $`\rho_R,\rho_D`$ for the respective type means of $`b`$ in units of $`p`$. Then

```math
0<\rho_R,\qquad \rho=\rho_R+\rho_D\le1.
```

The strict inequality holds because $`b`$ cannot be constant on $`R`$ by H. Keep a diagonal truncation for which both normalized $`b`$ sums converge to these means. Thus any $`o(p)`$ of the retained positions have total $`b=o(p)`$, by first bounding the sum on the tail outside a finite set of types. When $`\rho_D=0`$ keep only terms with $`b_i=0`$ on $`D`$. All these deletions together cost $`o(p)`$ positions and preserve absence of a tight scaling of $`h`$.

## 3. Shifts from exceptional positions

Adjoin minus the total, including its mark. The augmented list has length $`4p-1`$ and total zero. Every proper nonempty projected zero still has odd mark and length between $`p+1`$ and $`3p-2`$ by taking complements. All positions outside the two stocks and the two retained rows, including the adjoined term, form an exceptional set of $`o(p)`$ positions.

For an exceptional subset $`T`$ let $`u(T)`$ and $`v(T)`$ denote its field sums in the $`A,-B`$ coordinates. They have integer lifts satisfying

```math
u(T)=o(p),\qquad
  -o(p)\le v(T)\le(1-\rho)p+o(p) \tag{1}
```

uniformly over all exceptional subsets.

To prove this, take any sequence of $`T`$ and pass to limits of its phases, fixing its mark. The scalar covering construction in [the conditional phase lemma, §4](../parity-planes/conditional-phases.md) applies to the retained rational rows. It permits arbitrary prescribed interior fractions with even count residues and height sum exactly $`-h(T)`$ in the field. Indeed its final pool covers every scalar target after the main counts have been rounded. The first low row measures the $`D`$ count and ranges over $`(0,1)`$ in the limit. The second ranges over $`(0,\rho)`$. Both ranges are exhausted on increasing finite boxes, and the gradients are independent since $`b`$ is positive on a positive part of $`R`$. An interior integral cut of either translated row could be crossed alone, violating parity with $`T`$ unchanged. A translate of $`(0,1)`$ missing the integers has integral shift, and the corresponding shifts for $`(0,\rho)`$ are in $`[0,1-\rho]`$ modulo one. This proves (1), since any failure of uniformity would give a violating sequence. The lifts of $`u`$ add as integers on disjoint subsets, because the additive discrepancy is $`o(p)`$ and divisible by $`p`$.

For a projected zero with exceptional subset $`T`$ write

```math
W=\#A+\#D+u(T),\qquad Q=\#B-\sum_{i\text{ selected on }R,D} b_i-v(T),
```

with the counts taken on the selection. These are multiples of $`p`$ by projection. The bounds give

```math
W\in\{0,p,2p\},\qquad Q\in\{-p,0,p\}.
```

The full augmented selection has $`W=2p`$. For every proper nonempty projected zero,

```math
W/p+Q/p\equiv1\pmod2. \tag{2}
```

Indeed its mark is $`W+Q-u(T)+v(T)+c(T)`$ modulo two. With this same $`T`$ choose interior row fractions having normalized $`D`$ count strictly between zero and one and normalized $`b`$ sum strictly between zero and $`\rho`$. By (1) both stock corrections are interior, with $`W=p,Q=0`$. Comparing the two odd marks gives (2). The comparison works along a subsequence of any proposed violating sequence and so proves (2) uniformly.

## 4. The two extreme weights

Suppose first $`\rho_D=0`$. The $`h`$ list on $`D`$ is diffuse, meaning no value occurs $`p-o(p)`$ times even on a subsequence, by H. It contains a nonempty zero subset with size in $`[\delta p,(1-\delta)p]`$ for some fixed $`\delta>0`$, even after ignoring $`o(p)`$ positions. Otherwise on a subsequence there are $`\delta_p\downarrow0`$ for which no zero has size in that interval. Trim to a size strictly below $`(1-\delta_p)p`$, losing only $`o(p)`$ positions. Greedily remove disjoint zeros. Their union is itself zero, so its size is at most $`\delta_p p`$. The remainder is cyclic zero-sum-free of size $`p-o(p)`$ and hence concentrated.

A proper nonempty projected zero with $`W=0`$ uses $`o(p)`$ copies of $`A`$ and $`o(p)`$ terms on $`D`$. Append such an $`h`$-zero subset from the unused $`D`$ positions. Increase the $`A`$ count by $`p`$ minus the appended count, giving an available interior count. This preserves projection and changes the mark by one, since $`b_i=0`$ on $`D`$. The contradiction excludes $`W=0`$, and complementation excludes $`W=2p`$.

Now suppose $`\rho_D>0`$. A proper nonempty projected zero with $`W=0`$ cannot have $`Q=-p`$. Its selected $`D`$ terms number only $`o(p)`$ and have total $`b=o(p)`$. By (1) the selected $`b`$ sum plus $`v(T)`$ is at most $`(1-\rho_D)p+o(p)`$, below $`p`$. Thus $`Q=p`$ by (2).

If $`\rho>1/2`$ the lifts of $`v`$ add on disjoint subsets. By (1) the difference of a sum of two lifts and the lift on the disjoint union is a multiple of $`p`$ of absolute value below $`p`$. The full tuple has $`Q=0`$ since its $`B`$ count is $`p+o(p)`$ and its full $`b`$ sum plus the exceptional lift lies between $`\rho p-o(p)`$ and $`p+o(p)`$. Complementation pairs $`W=0,Q=p`$ with $`W=2p,Q=-p`$, and $`W=p`$ already implies $`Q=0`$. Thus the additive weight $`W+Q`$ equals $`p`$ on every proper nonempty projected zero.

Finally let $`\rho\le1/2`$. The two rows supply at least $`(2-\rho)p-o(p)`$ positions with $`b_i=0`$, since $`b_i`$ are integers. Each row supplies a positive fraction of $`p`$ such positions. Suppose there is a proper nonempty projected zero with $`W=0`$. Keep all terms with positive $`b`$, all exceptional terms and the $`B`$ count fixed. Rechoose the terms with zero $`b`$ so that their $`h`$ sum remains the same and the new $`D`$ count is interior.

If a positive fraction of zero-$`b`$ positions on $`D`$ has $`h=0`$, simply adjoin some of them, since the old $`D`$ count is $`o(p)`$. Otherwise, passing to a subsequence, the combined zero-$`b`$ set has more than $`(1+\delta)p`$ nonzero heights with multiplicities for some $`\delta>0`$, since $`h=h_0\ne0`$ on $`R`$. Require a small fixed fraction of the $`D`$ zero-$`b`$ positions to be selected and another such fraction to be omitted. The remaining optional heights have subset sums covering the field, since each nonzero summand grows a proper nonempty set of subset sums by at least one. Adjust the $`A`$ count to bring $`W`$ to $`p`$, possible since the new $`D`$ count is interior. This changes the mark by one while preserving projection, a contradiction. Again $`W=p`$ on all proper nonempty projected zeros by complementation.

### The degree contradiction

In every case there is an additive integer weight $`w`$ equal to $`p`$ on all proper nonempty projected zeros of the augmented tuple. On the original tuple multiply the degree-$`3(p-1)`$ indicator of projected zero by $`1-\binom{w}p`$ in $`\mathbb F_p`$. As in [G, §5](../parity-planes/three.md), the binomial has Boolean degree at most $`p`$ by extracting degree $`p`$ from

```math
\prod_i\bigl(1+X_i((1+z)^{w_i}-1)\bigr)
```

in the formal variable $`z`$, including for negative integer weights $`w_i`$. The product of the two functions represents the empty-set indicator in degree at most $`4p-3<4p-2`$, impossible by uniqueness of the multilinear representation. This proves K.

**Reuse with rational rows.** Starting from independent rational low rows in §1, the rest of the proof only needs exact height correction on finite interior tests with prescribed count residues. On each type the auxiliary count must be divisible by twice the common denominator. The total number of auxiliary positions and the sum of the absolute values of their low labels must be $`o(p)`$. This property must be available both initially and inside the retained rows of §2 for the arbitrary targets in §3. In §4 diffuseness when $`\rho_D=0`$ follows directly from H.
