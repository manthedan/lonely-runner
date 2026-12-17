# Short height intervals for two odd stocks

[Main results and proof index](README.md)

Continue the [compact model](odd-tight.md) with two near-full odd stocks $`A,B`$. Suppose all three absolute first moments of the residual labels $`(a_i,b_i,h_i)`$ are finite. We prove that the remaining range

```math
1<D=\sum_i\lambda_i |h_i|\le 2
```

is impossible. The strict lower bound follows from [Theorem D](../parity-planes/plane.md) since the nonzero heights have mass greater than one. [Proposition L](layers.md) already excludes $`D>2`$.

Use the notation and the testing conventions of §§1–2 of Proposition L. In particular the height interval is $`J=(-L,U)`$, the lattice splits as $`\Gamma=\Lambda\oplus\mathbb Z C`$ with $`C`$ of height one, and the low grid $`G=\Lambda/\mathbb Z^2`$ has order $`d`$. Both projections of $`G`$ are injective. The proof of this fact in Proposition L uses just one interior integral level for the empty exceptional subset. Such a level exists since $`D>1`$. The two projected lattices in coordinates $`(h,d a)`$ and $`(h,d b)`$ are therefore both $`\mathbb Z^2`$, including the corresponding stock. Neither admits a lattice point represented by open residual fractions spanning the plane. We call such a point a forbidden cut.

In the full three-dimensional model each line through zero has residual mass strictly below one by the [line argument in Theorem K](odd-free.md). The marks induce a character $`\chi`$ on $`\Gamma`$ with $`\chi(A)=\chi(B)=1`$. Whenever a construction uses infinitely many coefficients with two independent interior directions in a projected plane, we can truncate and adjust those two coefficients using the finite first moments. We use the analogous observation on height slices with one interior nonzero-height coefficient.

## 1. Positive mass at height zero

Suppose the types of height zero have positive mass. On each such type both low coefficients are nonzero by the line bound with a stock.

Consider any nonempty finite nonnegative rational combination of residual types cancelling height. Its two low sums cannot both be nonpositive. Clearing denominators and adding bounded stock counts would give a projected zero of bounded length, contrary to the [length bound](../parity-planes/tools.md). They cannot both be positive either. Take a small fixed fraction in those proportions, using even multiples of the cleared combination. The two positive low sums are then even integers strictly between zero and $`p`$, with both complementary stock counts available. The corrected selection has even mark.

Thus every such combination has one low sum strictly positive and the other nonpositive. The positive coordinate is the same for all of them. Otherwise combining two with different orientations in a suitable positive rational ratio gives either a forbidden sector or the zero vector. Interchanging the stocks if necessary, assume the first sum is always strictly positive. In particular every zero-height type has $`a_i>0,b_i<0`$.

### The first projected quotient

The projected list $`(h_i,a_i)`$ has no nontrivial finite nonnegative relation. A real relation would give a rational one because the columns are rational. Since the total residual mass is two, the [rank-two open selection lemma](../parity-planes/pointed.md) and the forbidden cut condition give a ray of mass at least one. Its height is nonzero because the mass at height zero is below one. Orient the height so that this ray has positive height. Write $`R`$ for its types and $`S`$ for the other residual types.

Let $`g`$ be the gcd of the heights on $`R`$. Suppose the weighted height on $`R`$ exceeds $`g`$. Take open fractions on a finite subset of $`R`$ of total height $`g`$, including gcd witnesses and two types with distinct $`b_i/h_i`$. These two slopes exist since otherwise all of $`R`$ would lie on one line in three dimensions. Round to actual counts of integer height $`pg`$. More explicitly, prescribe count residues modulo an even multiple of the low denominators using $`p`$ times a Bézout representation of $`g`$ on $`R`$. After rounding, correct the bounded height error by multiples of this modulus on the witnesses. The first stock correction is zero since $`a_i`$ is proportional to $`h_i`$ on this ray. We can arrange the second correction strictly interior by varying the real fractions at fixed height with the chosen residues, using the distinct slopes.

Append a sufficiently small fixed fraction of a zero-height type, with count divisible by twice the low denominators. The first correction changes from zero to an interior count by wrapping once. The other correction remains interior without wrapping. The total mark changes by one, impossible for two projected zeros.

It follows that the weighted height is at most $`g`$. Every height on $`R`$ is at least $`g`$, so the mass of $`R`$ is exactly one and every height there equals $`g`$. Some types of $`S`$ have nonzero height, whence $`g=1`$ by $`D\le2`$. Choose $`C`$ to be a label on $`R`$. In these new coordinates

```math
R:\qquad h_i=1,\qquad a_i=0,\qquad b_i\in\mathbb Z.
```

Integrality follows from injectivity of the first grid projection, and the $`b_i`$ vary by the line bound.

In the first quotient the open contribution of $`R`$ now runs through $`(0,1)`$ in height at transverse coordinate $`d a=0`$. All $`d a_i`$ off the ray are nonzero because there is no nonnegative relation. They must be positive. Indeed the zero-height types give positive values, and opposite transverse signs could be combined in arbitrarily small amounts to cancel that coordinate. The resulting height would be nonzero and could be made nonintegral, so the ray would complete it to a forbidden cut. Next, if the total transverse range exceeded one, choose open fractions on $`S`$ at transverse coordinate one. Their height can vary because $`S`$ contains both zero and nonzero heights. Again we can complete by $`R`$. Thus the transverse range is at most one and the mass of $`S`$ is one. Positivity and integrality give

```math
S:\qquad a_i=1/d.
```

### The low grid and a mixed flag

Write $`B_i=-b_i`$, reserving $`B`$ for the second stock. The grid is anti-diagonal. Indeed choose two disjoint selections on one zero-height type, each at a sufficiently small positive fraction, allowing all count residues. The first grid coordinate $`1/d`$ of this type generates the grid. The two low coefficients are nonzero, so we can avoid the cuts of both corrections on the selections and their union for all shifts. As in §2 of Proposition L, adding the stock counts must produce exactly one carry. The two corrected grids have reverse orders in their two coordinates, giving

```math
G=\{(j/d,-j/d)\bmod\mathbb Z^2:0\le j<d\}.
```

Consequently $`B_i\equiv1/d\pmod1`$ on $`S`$.

These same tests give $`\chi(x,y,0)\equiv x+y\pmod2`$ for $`(x,y)\in\Lambda`$. To see this, let $`v_i`$ denote the chosen zero-height type and $`\theta`$ its fixed fraction. With count residue $`n`$, the corrected site $`xA+yB+\theta v_i`$ has fractional part $`p^{-1}n v_i`$ modulo the integer low lattice, where the inverse is taken modulo the common denominator. Hence this site has an integer representation on $`A,B,v_i`$ alone. By [rounding on the selected support](odd-tight.md) it has odd character. Adjacent corrected sites in the reversed order differ by $`(1/d,-1/d,0)`$, on which $`\chi`$ therefore vanishes. Together with the two stocks this proves the formula, including $`d=1`$.

A zero-height type with $`B_i=1/d`$ would now be an even term with projection $`(A-B)/d`$. Apply the [mixed-order flag lemma](../parity-planes/tools.md#2-cancellation-along-mixed-rows) with generators

```math
((A-B)/d,0),\qquad (B,1),\qquad (C,0)
```

of orders $`p,2p,p`$. The first row has positive mass. Both stocks lie in the second row since they are congruent modulo the first generator. The last row contains all of $`R`$ since the first two generators span the marked plane of the stocks. Thus the sum of the capped deficits is below $`p`$, impossible. Since $`B_i>0`$ at height zero, this proves

```math
h_i=0\quad\Longrightarrow\quad B_i\ge 1+1/d. \tag{1}
```

### The second projected quotient

We claim that the list $`v_i=(h_i,d B_i)`$ has a line of mass at least one. This list may have nonnegative relations, so we give the argument in the full projected lattice $`\mathbb Z^2`$. The residual columns alone could generate a smaller lattice.

Suppose all line masses were below one. Use the isotropic inner product from [the nearest-site argument](../parity-planes/pointed.md), which up to the neighbor comparisons only requires this mass condition, total mass two and finite first moment. Put $`w=\tfrac12\sum_i\lambda_i v_i`$. For a nearest $`x\in\mathbb Z^2`$ to $`w`$ that argument gives

```math
t_i(x)=\lambda_i/2+\lambda_i\frac{\langle x-w,v_i\rangle}{\|v_i\|^2},
  \qquad 0\le t_i(x)\le\lambda_i,
  \qquad \sum_i t_i(x)v_i=x.
```

At any fixed zero-height type $`j`$ we have $`v_j=(0,m)`$ with $`m\ge2`$ by (1). Comparison with $`x\pm(0,1)`$ gives

```math
|t_j(x)-\lambda_j/2|\le \lambda_j/(2m).
```

Thus $`t_j(x)`$ is strictly interior for every nearest point.

If the height of $`x`$ is an endpoint of $`[-L,U]`$, the coefficient on a fixed type $`k`$ of $`R`$ is zero at the lower endpoint and $`\lambda_k`$ at the upper endpoint. Equality in the neighbor comparison makes $`x+v_k`$ or $`x-v_k`$, respectively, another nearest point. Its height is interior because $`h_k=1`$ and $`D>1`$. We may therefore take $`x`$ at an interior height.

Interpolate between the two extreme height selections to obtain strictly interior fractions of this same height, putting zero-height fractions at their midpoints. Mix $`t(x)`$ slightly toward these fractions and restore the second coordinate by an arbitrarily small change on $`j`$. The coefficients at $`j,k`$ are now interior in two independent directions, giving a forbidden cut after truncation. This proves the claim.

The heavy line has nonzero height and meets $`R`$ in positive mass because $`S`$ has mass one and includes zero-height types. It has primitive direction $`(1,d m)`$ for an integer $`m`$ by integrality on $`R`$. Change coordinates to

```math
(h_i,z_i)=(h_i,d(B_i-m h_i)).
```

The open height interval along the line is $`(-P,Q)`$ for some $`P,Q\ge0`$ with $`P+Q\ge1`$. To complete an off-line height $`y`$ to an integer it suffices to avoid $`y\equiv P\pmod1`$.

All off-line $`z_i`$ are positive. They are positive at zero height, and combining a negative one with such a type to cancel $`z`$ would give an interval of possible heights $`y`$, allowing completion to a forbidden cut. Also the transverse range is at most one. Otherwise at transverse value one the off-line height can vary, since the zero-height types and a positive part of $`R`$ are off the line. The latter assertion uses variability on $`R`$. Again completion would be possible.

If $`d>1`$, all of $`S`$ is off this line by its nonintegral $`B_i`$. Its mass one already consumes the entire transverse range, leaving no room for the off-line part of $`R`$. Thus $`d=1`$. Replace $`B_i`$ by $`B_i-m h_i`$ and adjust $`C`$ accordingly. We obtain two rows with actual projection $`a_i A-B_i B+h_i C`$ and data

```math
\begin{array}{c|ccc|c}
  &a_i & B_i & h_i &\text{mass}\\ \hline
  R  &0 & \text{nonnegative integer} &1 &1\\
  S  &1 & \text{nonnegative integer} &\text{integer} &1
\end{array}
\qquad
\mu=\sum_R\lambda_i B_i,\quad
\nu=\sum_S\lambda_i B_i,\quad
\rho=\mu+\nu\le1. \tag{2}
```

Here $`\mu>0`$ by variability on $`R`$ and $`\nu>0`$ by (1).

## 2. Opposite unit heights of equal mass

If there is no zero-height mass, $`D\le2`$ forces every height to be $`1`$ or $`-1`$. Suppose first that each sign has mass one. The argument at the beginning of §1 for combinations cancelling height still applies. Orient the stocks so that the first low sum is strictly positive on these combinations and the second nonpositive.

The first projected quotient has no nontrivial nonnegative relation. The open selection lemma therefore gives a heavy ray, necessarily a whole sign class $`R`$. Orient its height to be one and choose $`C`$ on that class. As before $`a_i=0`$ there, and $`B_i=-b_i`$ is integral and variable. The other class $`S`$ has height $`-1`$ and $`d a_i`$ a positive integer, by combining any of its types with one on $`R`$. If its total transverse sum exceeded one, taking the reciprocal proportion of both classes would give the forbidden cut $`(h,d a)=(0,1)`$. Thus $`a_i=1/d`$ throughout $`S`$.

Use the one-carry rule of Proposition L at two ordinary zero levels and their union. The grid is anti-diagonal, so $`B_i\equiv 1/d\pmod1`$ on $`S`$. The minimum $`m`$ of the $`B_i`$ on $`R`$ exists because they are integers and $`B_i+B_j\ge0`$ whenever $`i\in R,j\in S`$. Replace $`B_i`$ by $`B_i-mh_i`$, making them all nonnegative. At height zero the same proportion of both classes sweeps the whole open range from zero to the weighted total of $`d B_i`$. This total is at most one by the forbidden cut condition. If $`d>1`$, $`S`$ alone consumes this range, contradicting variability on $`R`$. We again have (2), with $`d=1`$. Both $`\mu`$ and $`\nu`$ are positive since $`B_i`$ varies on each class by the projected line bound.

## 3. Excluding the two rows in (2)

Keep the main positions with convergence of all three absolute first moments and adjoin minus the total, as in Proposition L. With $`\xi=\chi(C)`$, the marks on the two rows satisfy

```math
c_i\equiv a_i-B_i+\xi h_i\pmod2.
```

For an arbitrary subset $`T`$ of the exceptional positions denote its field sums in coordinates $`A,B,C`$ by $`u(T),-v(T),h(T)`$. In limiting tests pass to subsequences on which the three phases and the mark of $`T`$ converge. All normalized field phases are read modulo one.

### The first coordinate and a simultaneous choice of rows

Write $`r,s`$ for the selected count fractions on $`R,S`$, respectively. Our first aim is to arrange that $`u(T)=o(p)`$ in signed representatives, uniformly for all $`T`$. If the limiting phase of $`u(T)`$ is nonzero, there is an interior first correction cut at

```math
s=s_0=-\lim(u(T)/p)\pmod1,\qquad 0<s_0<1.
```

For any interior choice on $`S`$ of this count fraction, the required $`r`$ is prescribed modulo one by the height equation since all heights on $`R`$ are one. If this $`r`$ is nonintegral we can choose it interior and vary the $`B_i`$ sum on $`R`$ at fixed count, so the second correction can avoid its cut. The first cut is then forbidden by the parity comparison of Proposition L. All choices can be made on finite lists including the required witnesses, since both count fractions are interior.

In §1 the height on $`S`$ can vary at fixed $`s=s_0`$, as zero and nonzero heights both occur. Thus we can avoid integral $`r`$, proving uniform smallness of $`u(T)`$ by considering any sequence of proposed violations.

In §2 we have $`r-s=-\lim(h(T)/p)\pmod1`$. At $`s=s_0`$ the obstruction $`r=0\pmod1`$ means precisely that the phase of $`u(T)+h(T)`$ is zero. Let $`\|x\|_{\mathbb R/\mathbb Z}`$ denote distance to the nearest integer, and put

```math
\epsilon_p=\max_T\min\left(
  \left\|\frac{u(T)}p\right\|_{\mathbb R/\mathbb Z},
  \left\|\frac{u(T)+h(T)}p\right\|_{\mathbb R/\mathbb Z}
\right).
```

The limiting argument gives $`\epsilon_p=o(1)`$. In fact one of the two distances is at most $`4\epsilon_p`$ simultaneously for all $`T`$. Otherwise choose a witness to each failure and split their union into the intersection and the two set differences. Among these three disjoint sets one has first distance above $`2\epsilon_p`$ and another has second distance above $`2\epsilon_p`$, by the triangle inequality. They are distinct. Each has its other distance at most $`\epsilon_p`$, so their union contradicts the definition of $`\epsilon_p`$.

On a subsequence the same alternative thus holds uniformly. In the second alternative replace $`(a_i,h_i)`$ by $`(a_i+h_i,-h_i)`$. This exchanges $`R,S`$, leaves $`B_i`$ unchanged and replaces $`C`$ by $`A-C`$, sending $`\xi`$ to $`1-\xi`$. It preserves (2) and variability on both classes. We now have $`u(T)=o(p)`$ uniformly in both cases.

The signed lifts of $`u`$ are additive on disjoint subsets since the discrepancy is $`o(p)`$ and divisible by $`p`$. For every projected zero define

```math
W=\# A+\# S+u(T),
```

where the counts refer to selected positions. Projection and the bounds on the counts give $`W\in\{0,p,2p\}`$. The full augmented tuple has $`W=2p`$. Any test with an interior first stock count has $`W=p`$.

### The height character and the second coordinate

Write $`k_i`$ for the selected main counts. Each generic corrected test with exceptional subset $`T`$ proposes a lift

```math
v=\# B-\sum_i B_i k_i,\qquad H=\sum_i h_i k_i.
```

Here $`v`$ lifts $`v(T)`$ and $`H`$ is the actual integer main height. The limiting value of $`v/p`$ is strictly between $`-\rho`$ and one, since the second stock count is interior. Two tests on the same $`T`$ have identical odd marks and $`W=p`$, so

```math
\Delta v+\xi\Delta H\equiv0\pmod2.
```

Both differences are multiples of $`p`$. Thus the lifts agree eventually if $`\xi=0`$ or if the tests are at the same limiting height. Indeed in the latter case $`\Delta H=o(p)`$ and hence $`\Delta H=0`$. In either case $`\Delta v`$ is a multiple of $`2p`$ of absolute value strictly below $`2p`$. This comparison only requires both normalized stock counts to be interior in the limit.

If some height on $`S`$ is positive, ordinary level one is interior. Choose a generic test there with $`T=\varnothing`$. Its selected $`B_i`$ sum is strictly between zero and $`p`$ by (2), so $`v=0`$. Its mark is $`W+v+\xi H`$ modulo two, with $`W=H=p`$. Oddness forces $`\xi=0`$.

Suppose then that $`\xi=1`$, so all heights on $`S`$ are nonpositive. Put

```math
N=\sum_S\lambda_i |h_i|\in(0,1],\qquad J=(-N,1).
```

For each limiting height target $`z=\lim(-h(T)/p)\pmod1`$, represented in $`[0,1)`$, we claim $`z\le 1-N`$. Otherwise both $`z-1`$ and $`z`$ are interior levels. We have $`\nu>\mu(1-N)`$. Indeed in §1 the mass of height zero is at least $`1-N`$, and on it $`B_i\ge2`$ by (1). In §2 we have $`N=1`$ and $`\nu>0`$.

We exhibit proportional fractions of the two rows at these different heights with the same second sum. Put

```math
c=\frac{1-z}{N},\qquad
\delta=\frac{\mu}{\mu N+\nu}.
```

Both numbers are strictly between zero and one. Take

```math
\max(0,c-\delta)<s<\min(c,1-\delta).
```

This gives strictly interior row fractions

```math
(r,s)=(z+Ns,s),\qquad
(r',s')=(z-1+N(s+\delta),s+\delta).
```

Their heights are $`z,z-1`$ respectively, and $`\mu r+\nu s=\mu r'+\nu s'`$. Vary $`s`$ to avoid the translated second cut. The first corrections are already interior. Approximate these choices by finite tests at the same levels. The difference of the proposed lifts divided by $`p`$ can be made strictly smaller than one in absolute value, since the second sums coincide and the corrections avoid the cut. Thus the lifts agree, whereas the actual integer heights differ by $`p`$ for large $`p`$, contradicting $`\xi=1`$. This proves the claim.

In §2 the claim gives $`h(T)=o(p)`$ in signed representatives uniformly. The row exchange above now retains $`u(T)=o(p)`$ and gives $`\xi=0`$. In §1 if $`\xi=1`$ the interval $`0\le z\le 1-N`$ gives a unique interior test level in $`J`$ for each limiting target. We conclude that the lift $`v`$ agrees eventually between any two tests on the same exceptional subset with both stock counts and main height interior in the limit.

### Uniform bounds on the lifts

At each prime and for each $`T`$ use an actual corrected test maximizing the least clearance of the normalized stock counts from $`0,1`$ and of $`H/p`$ from the two endpoints of $`J`$. This clearance is uniformly positive for large $`p`$. Otherwise a sequence of offending subsets would have limiting phases and an interior level since $`D>1`$. The generic construction at that level would supply a test of positive limiting clearance. The preceding comparison therefore applies to the maximizing test as well, even if some limiting main fractions are at endpoints. Use its proposed lift for $`v(T)`$.

We prove uniformly that

```math
-o(p)\le v(T)\le (1-\rho)p+o(p). \tag{3}
```

The types with $`B_i=0`$ have total absolute height at least $`2-\rho\ge1`$, since they all have nonzero height and the other types have mass at most $`\rho`$. In §1 the absolute height exceeds one even if $`\rho=1`$ because of (1) and the positive mass at zero height.

To approach a selected $`B_i`$ sum of zero or of $`\rho`$ in normalized units, use none or all of the positive-$`B_i`$ types, respectively. In each case use the remaining types to supply the prescribed height modulo one. If their absolute height exceeds one, their open height interval suffices. Equality can occur only in §2. There both rows have positive mass at $`B_i=0`$ by $`\mu,\nu<1`$, and also at $`B_i>0`$ by $`\mu,\nu>0`$. Thus the closed height interval of the zero-$`B_i`$ types has length one and both endpoints are interior to $`J`$, even after translating by the total height on the positive-$`B_i`$ types.

At the resulting interior level, perturb the closed selection toward open fractions with the same height and use independence of the two low gradients modulo height to avoid the cuts. Truncation preserves arbitrarily close approximations. Every such test on $`T`$ gives the common lift. The second stock count is between zero and $`p`$, so approaching zero selected sum gives the lower bound of (3), and approaching $`\rho`$ gives the upper bound. Applying this to an arbitrary sequence of proposed violations proves uniformity.

### The degree obstruction

For projected zeros put

```math
Q=\#B-\sum_i B_i k_i-v(T).
```

Then $`Q\in\{-p,0,p\}`$ by (2), (3) and divisibility by $`p`$. Consider proper nonempty projected zeros with $`W=0`$. They use only $`o(p)`$ positions on $`S`$ and on the $`A`$ stock. The selected $`B_i`$ sum on $`S`$ is $`o(p)`$ by uniform integrability.

First let $`\xi=1`$, so we are in §1 with all heights on $`S`$ nonpositive. The normalized $`B`$ stock count must tend to one. Otherwise append a small fixed fraction of a zero-height type of $`S`$, decreasing the $`A`$ count by the number appended and increasing the $`B`$ count by the corresponding $`B_i`$ sum. The $`A`$ count wraps once and the $`B`$ count does not. Both new counts are interior and the single wrap changes the mark, impossible.

With the $`B`$ count tending to one in normalized units, (3) gives

```math
\nu-o(1)\le Q/p\le 1+o(1).
```

Thus $`Q=p`$, and the selected $`B_i`$ sum on both rows is $`o(p)`$. If a positive fraction of $`R`$ is selected, exchange some of its selected zero-$`B_i`$ terms for a small fixed fraction of a positive-$`B_i`$ type on $`R`$. The height is unchanged and the $`B`$ count wraps once to an available interior count, contradicting parity. Hence only $`o(p)`$ terms of $`R`$ are selected. Both $`R`$ and $`S`$ have positive mass at $`B_i=0`$ by $`\mu,\nu<1`$. These terms have strictly opposite height signs by (1). Append a small fixed fraction of them in exact integer proportions cancelling height. Only the $`A`$ stock count changes, with one wrap again impossible. This excludes $`W=0`$ for $`\xi=1`$.

Now let $`\xi=0`$. For any proper nonempty projected zero its mark is $`W+Q-u(T)+v(T)+c(T)`$ modulo two, where $`c(T)`$ denotes the exceptional mark. Comparison with the defining test for $`v(T)`$, which has $`W=p,Q=0`$, gives

```math
W/p+Q/p\equiv1\pmod2.
```

If $`\rho\le1/2`$, suppose a proper nonempty projected zero has $`W=0`$. Keep the $`B`$ stock count, the exceptional subset and the positive-$`B_i`$ selections fixed. The terms with $`B_i=0`$ give at least $`(2-\rho)p-o(p)`$ nonzero heights with multiplicities, with positive mass on $`S`$. Indeed each such height is a nonzero integer, and uniform integrability makes every individual main label $`o(p)`$. Require a small positive fraction of these $`S`$ terms to be selected and another such fraction omitted. The remaining optional heights cover the field by [cyclic subset growth](../parity-planes/tools.md), since more than $`p`$ nonzero terms remain. Thus we can preserve the height modulo $`p`$ while making the $`S`$ count interior. The old $`S`$ count was $`o(p)`$, so the unchanged positive-$`B_i`$ terms do not affect interiority. Adjust the $`A`$ count to give $`W=p`$. This leaves $`Q`$ unchanged and changes the mark by one, impossible.

Finally let $`\xi=0`$ and $`\rho>1/2`$. The lifts of $`v`$ add on disjoint subsets by (3), since their additive discrepancy is divisible by $`p`$ and has absolute value below $`p`$. The full augmented tuple has $`Q=0`$ since its $`B`$ stock count is $`p+o(p)`$ and its full $`B_i`$ sum together with the lift lies between $`\rho p-o(p)`$ and $`p+o(p)`$. When $`W=0`$, (3) and the negligible selected $`B_i`$ sum on $`S`$ give $`Q/p\ge-1+\nu-o(1)`$. Thus a proper nonempty projected zero with $`W=0`$ has $`Q=p`$ by parity. Complementation pairs it with $`W=2p,Q=-p`$, and $`W=p`$ implies $`Q=0`$ by parity.

Consequently in the first two cases $`W`$ alone equals $`p`$ on every proper nonempty projected zero, by complementation. In the last case the additive weight $`W+Q`$ does so. Either conclusion contradicts [the degree bound of Theorem K](odd-free.md).

## 4. Opposite unit heights of unequal masses

Now suppose both signs occur, with unequal masses. Orient the height so that $`U>1`$. Then $`J=(-L,U)`$ with $`L>0`$ and $`L+U=2`$. We use [Proposition L](layers.md) with a change to the choice of levels. Its grid argument uses two ordinary tests at zero height, and the step-one recurrence is available since $`1\in J`$.

To combine tests for two disjoint exceptional subsets, choose their levels in the closed interval $`[-L/2,U/2]`$ of length one, wholly inside $`J`$. If the sum is an endpoint of $`J`$, both representatives are the same endpoint of the half interval. Move one to the opposite endpoint. This preserves its residue modulo one and puts the sum in $`J`$. The one-carry rule therefore gives the same additive offsets as in §3 of Proposition L. For the uniform choice of the integer lift, maximize stock clearance using heights in any closed interval of length strictly greater than one inside $`J`$. This supplies the same positive uniform clearance and weight $`p`$ on generic tests. Complementation at level one gives weight $`2p`$ on the full tuple.

The interior argument of §4 of Proposition L now applies unchanged. In §5 there is a sign class of mass strictly above one, with absolute total height strictly above its gcd, even after any reversal used to orient a proposed failure. Thus the unit-height comparisons and the gcd argument exclude endpoint failures without needing the final case of two constant heights. The degree contradiction follows.

## 5. All heights one

After a possible reversal suppose all heights are one, so $`J=(0,2)`$. At ordinary level one the range of sums of the integer labels $`d a_i`$ on selections of mass one has no integer in its interior, by the forbidden cut condition. The same holds for $`d b_i`$.

Take an integer median $`m`$ of the $`d a_i`$, with mass at most one on each strict side. On the closed mass-one slice the minimum and maximum sums are

```math
m-\sum_i\lambda_i(m-d a_i)_+,\qquad
m+\sum_i\lambda_i(d a_i-m)_+,
```

where $`v_+=\max(v,0)`$. Indeed take all terms strictly below the median and fill to mass one with median terms, then do the same from above. Every value strictly between these extrema is realized with two independent interior directions by mixing the extremal selections and perturbing within the slice. If both strict sides were nonempty, $`m`$ itself would give a forbidden cut. Thus deviations from the median have one weak sign, with weighted absolute total at most one since otherwise $`m+1`$ or $`m-1`$ would give a cut. The same conclusion holds for the second coordinate.

There is positive mass at the two medians simultaneously. Otherwise the deviations would occur on disjoint masses of one each, all of magnitude one. Each part would be a single projection of mass one, impossible. Choose $`C`$ at the common medians. If $`d>1`$, each nonzero pair $`(d a_i,d b_i)`$ now has absolute coordinate sum at least two, since a lone nonzero coordinate is divisible by $`d`$ by injectivity of the other grid projection. This forces mass at least one at the common medians, again impossible. We have proved $`d=1`$. Put

```math
X=\sum_i\lambda_i |a_i|,\qquad Y=\sum_i\lambda_i |b_i|.
```

Both coordinates vary by full rank, so $`0<X,Y\le1`$. Moreover $`X+Y>1`$ since the mass away from the common medians exceeds one.

### Adding the lifts when the two levels cannot be concatenated

Use the scalar construction of §3 of Proposition L. The grid is trivial, and the constant $`\alpha=F_\varnothing(1)`$ equals the number of positive signs among $`a,b`$, minus one. Indeed the open mass-one ranges of the two sums are $`(0,X)`$ or $`(-X,0)`$ and similarly for $`Y`$, according to their signs. An exceptional subset with nonintegral limiting height target modulo one has two interior levels $`r,r+1`$ with $`0<r<1`$, related by the ordinary level-one test. An integral target has just the interior level one. Thus the construction of $`F_T(r)=\alpha r+\delta_T`$ and the integer lift $`w(T)`$ with $`w(T)/p\to-\delta_T`$ still applies. For uniform clearance again use any closed interval of length above one inside $`J`$.

For two disjoint exceptional subsets choose their least strictly positive levels. These and their sum lie in $`J`$ unless both targets are integral. In the former case the one-carry rule gives additive offsets as before. In the latter case the target of the union is integral as well. We show that all three offsets lie in a common interval containing zero of length $`2-X-Y<1`$.

Indeed at level one the first contribution $`x+\sum_i a_i\theta_i`$, with $`x`$ the limiting first stock count fraction, is constant for a fixed exceptional subset. It is continuous on open fractions since there is no interior cut, and its value modulo one is fixed. Taking both ends of the mass-one range shows that the contribution lies in $`[X,1]`$ for the positive sign, or $`[0,1-X]`$ for the negative sign. The second contribution obeys the analogous bound with $`Y`$. Subtracting $`1+\alpha`$ from their sum gives the asserted interval for $`\delta_T=F_T(1)-\alpha`$. It contains zero by the case $`T=\varnothing`$.

The integer lifts have the prescribed field residues and mark parities by Proposition L, so their additive discrepancy is a multiple of $`2p`$. After division by $`p`$, its limiting magnitude is at most twice the interval length, strictly below two. The discrepancy therefore vanishes for large $`p`$. Considering any sequence of offending pairs proves uniform additivity.

The generic weight conclusion and the full weight $`2p`$ now follow as in Proposition L. Its interior argument applies unchanged. In the endpoint argument the sole sign class has mass two and both low coefficients vary, so the unit-height comparison already excludes a failure. The resulting degree contradiction completes the exclusion of all models with finite absolute first moments.
