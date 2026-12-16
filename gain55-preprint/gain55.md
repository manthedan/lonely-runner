# A 5.5 percent gain in the Lonely Runner problem

*Lonely Runner project · 16 December 2026 · Computational preprint for independent review*

**Abstract.** Let $`n\ge2`$ runners with distinct positive integer speeds start alongside a stationary observer. We propose that for more than $`10^{-14}`$ of each unit period, all $`n`$ runners are simultaneously farther than $`211/(400n)`$ from the observer on the unit circle. This improves the elementary separation bound by a factor of $`1.055`$. We pair points inside and outside intervals of near encounters, then use prime-power translations to constrain which speeds can share a factor. An Euler product counts the distinct speeds compatible with those constraints. The proof uses finite inequalities checked in exact arithmetic.

**Review status.** AI systems generated the argument, code and exposition under human direction. The computations are reproducible. The general theorem awaits independent review and has no complete Lean formalization. The [formal supplement](lean/README.md) covers the small cases and selected necessary conditions.

## 1. Result and strategy

Let $`\|s\|`$ denote distance to the nearest integer, and give the circle $`\mathbb{T}=\mathbb{R}/\mathbb{Z}`$ normalized length. For a finite set $`V`$ of speeds write $`M(V)=\max_{t\in\mathbb{T}}\min_{v\in V}\|vt\|`$.

**Proposed theorem.** For every set $`V`$ of $`n\ge2`$ distinct positive integers,

```math
 \boxed{\displaystyle \left|\left\{t\in\mathbb{T}:
             \min_{v\in V}\|vt\|>\frac{211}{400n}\right\}\right|>10^{-14}.}
```

In particular $`M(V)>0.5275/n`$. The count $`n`$ excludes the stationary observer. The elementary union bound gives $`M(V)\ge 1/(2n)`$. The Lonely Runner Conjecture asks for $`M(V)\ge1/(n+1)`$.

Hu and Jing [1] proved an absolute multiplicative improvement over the elementary bound. Uyar [2] gave an explicit gain and a Lean proof. Ren [3, studies G1 and G3] investigates related endpoint arguments. Our earlier [formalized bound](https://github.com/manthedan/lonely-runner/tree/v0.1.1) [4] gives $`M(V)>0.51/n`$ and a good-time measure greater than $`10^{-6}`$ at that radius. The present proposal increases the radius and gives a smaller lower bound on the measure. We make no claim of priority.

### How the proof fits together

Suppose the intervals on which runners are close to the observer leave at most $`10^{-14}`$ of the circle uncovered. They have total length $`1.055`$, so there is little room for overlaps. We exploit this in three steps.

1. **From intervals to pairs.** Pair a point inside each interval with one just outside. Unless the outside point is uncovered, another runner must hit there. Either that runner already hits inside, using up part of the overlap allowance, or its interval begins between the two points. The possible positions of such an interval lie on an arithmetic grid. Sections 2 and 3 turn this observation into inequalities for pairs of speeds.
2. **From pairs to divisibility.** Translate by fractions of prime-power denominator and distinguish interval centers by their numerator modulo a prime. Sections 4 and 5 find an integer dividing most speeds and bound the weight on prime multiples after division.
3. **From divisibility to a contradiction.** Section 6 separates the divided speeds at a cutoff. Low speeds face a lattice constraint. Many pairs of high speeds must share a factor, and the size of that factor matters. Section 7 compares this demand for common factors with an Euler product for distinct integers. Section 8 shows that the two bounds are incompatible on the entire parameter range.

Sections 9 and 10 justify the geometric estimates used earlier. All terminating decimals are exact. The [referee guide](docs/referee-guide.md) maps the mathematical claims to the verification programs.

## 2. Accounting for an almost cover

Write

```math
 \eta=0.055,\qquad \mu=1+\eta,\qquad N=n/\mu,\qquad d=1/(2N).
```

Throughout the proof $`n`$ is an integer, while $`N=200n/211`$ is a real scale. We use $`t_+=\max(t,0)`$. Say that speed $`v`$ hits at $`t`$ if $`\|vt\|\le d`$. For $`U\subseteq V`$ put

```math
 f_v=\mathbf{1}_{\{\|vt\|\le d\}},\quad X_U=\sum_{v\in U}f_v,\quad
 B_U=\{X_U>0\},\quad D_U=\int_{\mathbb{T}}(X_U-1)_+ .
```

Mass of a set of speeds means cardinality divided by $`N`$. In particular $`|B_U|=|U|/N-D_U`$, with length on the left. Suppose for a contradiction that

```math
 X=X_V,\quad \mathcal{U}=\{X=0\},\quad \delta=|\mathcal{U}|\le10^{-14}.
```

Then $`D_V=\eta+\delta`$. Put $`J'=\int(X-2)_+`$ and $`J=\min(J',\eta)`$, so $`J\le J'\le J+\delta`$ and $`|\{X\ge2\}|=\eta+\delta-J'`$.

We will pay for certain inside points of an interval with the following three measures. Define $`c_v`$ as the measure of the hits of $`v`$ where another speed also hits. Let $`c_v^+`$ count only hits with a slower speed present. Let $`c_v^\to`$ count only hits with a later right endpoint present. For the last definition use the intervals on the real line containing a given lift of the point, and give the larger speed precedence when endpoints coincide. The order is unchanged on changing the lift. Write $`C_U=\sum_{v\in U}c_v`$. Then

```math
 C_V=2\eta+2\delta-J',\qquad
 \sum_v c_v^+=\sum_v c_v^\to=\eta+\delta. \tag{1}
```

Indeed, $`X\mathbf{1}_{\{X\ge2\}}=2(X-1)_+-(X-2)_+`$. Each of the last two counts omits exactly one hit at every covered point. We will also use $`0\le 1-Nc_v\le1`$, since the total measure of the hits of $`v`$ is $`1/N`$.

For $`u<v`$, put $`b'=v/\gcd(u,v)`$. If $`b'<N`$ then the common centers alone give $`\int f_u f_v\ge1/(Nb')`$. Otherwise condition on the phase of $`v`$. The phase of $`u`$ is uniform on a translated $`b'`$-grid, with at least $`\lfloor b'/N\rfloor\ge b'/(2N)`$ points hitting. Thus every intersection has measure at least $`1/(2N^2)`$. For fixed $`v`$ the sum of its intersections with other speeds is at most $`\int(X-1)_+=\eta+\delta`$. Hence $`(n-1)\mu^2\le 2(\eta+\delta)n^2`$, impossible for $`2\le n\le8`$. From now on $`n\ge9`$ and $`N>8`$.

### Pair coordinates

For an ordered pair with primary speed $`v`$ and partner $`w`$, set

```math
 g=\gcd(v,w),\quad L=vw/g,\qquad x=\frac{w}{Ng},\quad y=\frac{v}{Ng}.
```

We use two length units. In units of $`1/(2L)`$ the interval of $`v`$ has radius $`x`$ and the interval of $`w`$ has radius $`y`$. For centers $`i/v,j'/w`$, the displacement in these units is $`2j`$ where

```math
 j=j'(v/g)-i(w/g).
```

For each fixed integer $`j`$ there are exactly $`g`$ representations with $`0\le i<v`$ and $`j'\in\mathbb{Z}`$, by coprimality of the reduced speeds.

In units of $`1/L`$ the length of an intersection at displacement $`z`$ is

```math
 H(z)=(A-|z|)_+-(B-|z|)_+=\int_B^A\mathbf{1}_{|z|\le r}\,dr,
 \quad A=(x+y)/2,\quad B=|x-y|/2 .
```

We have $`\int_\mathbb{R} H=xy`$ and $`g/L=1/(N^2xy)`$. For $`\phi(a)=\{a\}(1-\{a\})`$, summing an arithmetic progression gives

```math
 \sum_{j\in\mathbb{Z}}(a-|j|)_+=a^2+\phi(a)\qquad(a\ge0). \tag{2}
```

## 3. Pairing inside and outside points

A hit interval of speed $`v`$ is centered at $`i/v`$ and has radius $`d/v`$. We compare a point in that interval with another point just outside it. The profile below specifies how far to move. The two points use the same parameter, so a partner covering just the outside point has relatively few possible positions.

A profile is a continuous nondecreasing piecewise linear function $`F`$ on $`[0,2]`$ with $`F(0)=0`$ and $`\alpha=F(2)>0`$. Extend by the endpoint values. Unless specified otherwise $`\alpha=1`$. For $`r\in\{1,2\}`$ define

```math
 \begin{aligned}
 H_{F,r}(x,y;z)&=x\left[F\left(\frac{z+y-x}{x}\right)-
  \max\left(F\left(\frac{z-y-x}{x}\right),\frac{\alpha(x+y-z)}{r x}\right)\right]_+,\\[0pt]
 R_{F,r}(x,y)&=\frac1{xy}\sum_{j\ge1} H_{F,r}(x,y;2j).
 \end{aligned} \tag{3}
```

Write $`R_F^+`$ for the version omitting the linear term in the maximum. Suppress $`F`$ when clear, and take $`r=1`$ unless specified. Let

```math
 K(x,y)=\frac{R(x,y)+R(y,x)}2,\qquad
 K^+(x,y)=\frac{R(x,y)+R^+(y,x)}2\quad(x\le y),
```

extending the latter by symmetry and using $`r=1`$ there. All these functions vanish on the diagonal of the speed matrix. There $`x=y=1/N`$ and $`3x+y<2`$, so no positive index can contribute.

**Lemma 1 (interval pairing).** Write $`c_{v,1}=c_v`$, $`c_{v,2}=c_v^\to`$. With $`e_v`$ the unpaid mass transported to $`\mathcal{U}`$ by the respective test below, weighted by $`\alpha`$, one has

```math
 \begin{aligned}
 \alpha/N&\le\alpha c_{v,r}+N^{-2}\sum_{w\ne v}R_{F,r}(x,y)+e_v,\\[0pt]
 \alpha/N&\le\alpha c_v^++N^{-2}
       \left(\sum_{w<v}R_{F,1}(x,y)+\sum_{w>v}R_F^+(x,y)\right)+e_v .
 \end{aligned} \tag{4}
```

*Proof.* With $`b`$ uniform on $`[0,1]`$ take $`a=F^{-1}(\alpha b)`$ using the generalized inverse. In units of the pair choose the inside point $`x(1-rb)`$ and the outside point $`x(1+a)`$ relative to the center of the primary interval. For $`r=1`$ use this on the right half and its reflection on the left half. For $`r=2`$ the inside point traverses the entire interval and the outside point is always on the right. These choices depend only on the primary interval and $`F`$. In physical units the two displacements are $`(d/v)(1-rb)`$ and $`(d/v)(1+a)`$, independent of the partner. Endpoints and the exceptional inverse values have measure zero. The outside point misses $`v`$ since $`3d<1/2`$.

![The inside point is missed by the partner. The outside point is covered by it.](figures/pairing.svg)

*Figure 1.* Take $`n=10`$, $`v=9`$ and $`w=11`$ with centers $`4/9`$ and $`5/11`$. In units of $`1/(2L)`$ the displacement is $`2j=2`$. The drawing uses $`r=1`$, $`F(t)=t/2`$ on $`[0,2]`$ and $`b=1/2`$. The intervals overlap, but this inside point misses the partner.

In the first test pay for the inside hits counted by $`c_{v,r}`$. Exclude unpaid points transported to $`\mathcal{U}`$, accounting for them in $`e_v`$. At any remaining unpaid inside point, the particular lifted partner interval containing the outside point must miss the inside point. For $`r=2`$ this holds because the partner's right endpoint is past the primary right endpoint. For a rightward test the partner's left endpoint therefore lies past the inside point. The two conditions are

```math
 b>\frac{x+y-2j}{rx},\qquad
 \frac{2j-y-x}{x}\le a\le\frac{2j+y-x}{x}.
```

They imply $`j\ge1`$. In fact the center is at least $`x(1+a)-y`$ and greater than $`x(1-rb)+y`$, and the sum of these two lower bounds is $`x(2+a-rb)\ge0`$. Since one inequality is strict, the center is positive. The length allowed for $`b`$, multiplied by $`\alpha`$, is $`H_{F,r}(x,y;2j)/x`$. For one displacement, count the $`g`$ representations and multiply by the inside length $`1/(Nv)`$ of a whole primary interval. The result is $`gH_{F,r}(x,y;2j)/(Nvx)=H_{F,r}(x,y;2j)/(N^2xy)`$. Summing over possible partners is an upper bound even when several cover the outside point. When $`r=1`$, reflection replaces $`j`$ by $`-j`$ and gives the same count, with the two halves weighted equally.

In the second test pay only $`c_v^+`$. For a slower partner use the first computation with $`r=1`$. Again exclude unpaid points transported to $`\mathcal{U}`$. For a faster partner $`x>y`$, so $`j\ge1`$ is still necessary. Discard the lower bound on $`b`$ from the inside point. This gives $`R_F^+`$, proving (4). $`\square`$

### Cost of the missed outside points

In a sum of the tests (4), use any subset of primary speeds of mass $`a`$ and allow positive multipliers on the individual intervals. Use one test per interval. Let $`\Lambda`$ be the maximum, over those intervals, of the product

```math
 \text{multiplier}\ \cdot r\cdot\sup |F'|.
```

Here $`r=1`$ for the second test of (4). On the right side of the summed inequality the total transported error is at most

```math
 \Lambda\sqrt{\delta(2a+9a^2)}\le3.6\Lambda\cdot10^{-7}. \tag{4a}
```

To prove this, consider only inside points which have not already been paid for by the corresponding $`c`$ term. At any repeated center only the interval of the slowest speed can contain such points. Every faster interval there is contained in the slower one. The latter also has the later right endpoint. This handles all three payment rules, including the use of $`c_v^\to`$. Discard any interval with no unpaid mass.

For a retained center of speed $`v`$ put $`b_v=d/v`$. Its outside points lie at distances between $`b_v`$ and $`3b_v`$. By the change of variable in (4) the density transported to these points, including the profile mass and multiplier, is at most $`\Lambda`$. In fact $`F^{-1}(\alpha b)`$ for uniform $`b`$ has density $`F'/\alpha`$, and the inside traversal has length $`r b_v`$ per side used. Restricting to unpaid points can only decrease this density.

Let $`Y`$ count these outer regions, including both sides even if the test uses only one. The diagonal of $`\int Y^2`$ is at most $`2a`$. Different centers of the same speed have disjoint regions. For speeds $`v\ne w`$ enlarge to the full intervals of phase radius $`3d`$, retaining only distinct centers. Each ordered speed pair contributes at most $`9/N^2`$. Indeed, with $`g=\gcd(v,w)`$ and $`P=vw/g`$, the differences lie on the $`1/P`$ grid with multiplicity at most $`g`$ and zero is absent. If $`H`$ is the overlap length of the two full intervals on the line, $`H`$ is even and nonincreasing on the positive ray. Thus

```math
 g\sum_{j\ne0} H(j/P)\le gP\int H
   =vw\frac{3}{Nv}\frac{3}{Nw}=\frac9{N^2}.
```

Use all periodic lifts in this bound. The omitted outside mass is at most $`\Lambda\int_{\mathcal{U}} Y`$, giving (4a) by Cauchy–Schwarz.

All multipliers and profiles used here satisfy $`\Lambda\le9`$, directly from the tables as checked by *weighted_slopes*. We use the common allowance $`\Delta=0.000005`$, which exceeds the error in (4a) plus $`30\delta`$. In particular summing the second inequality of (4) with $`\alpha=1`$ gives

```math
 1-\Delta\le N^{-2}\sum_{v,w\in V}K^+(x,y). \tag{5}
```

Indeed the summed left side is $`\mu`$, the charge is $`\eta+\delta`$, and grouping reverse orientations gives the symmetrized kernel. All double sums are ordered. The zero diagonal is included unless stated otherwise.

### Two profiles used for the speed cutoff

The arrays *MAIN* and *AUX* in [the data](gain55/data.py) specify the two profiles by linear interpolation at $`2i/k`$ for $`0\le i\le k`$, with $`k=16,8`$ respectively. All ordinates in that file are in millionths. For $`0<x\le y`$ the main profile satisfies

```math
 \begin{array}{rl}
 K,\ R(x,y)\le P=1.0004,&\quad  R(y,x)\le1.475,\\[0pt]
 K\le0.627 &\quad \text{if } x\ge4/3\text{ or }y\ge4,\\[0pt]
 K\le0.90 &\quad \text{if }y\ge1.9,\\[0pt]
 K\le0.55 &\quad \text{if }y\le2/3,\\[0pt]
 R(x,y)\le0.40 &\quad \text{if }x\le4/3,\ y\ge2 .
 \end{array} \tag{6}
```

The auxiliary profile satisfies

```math
 \begin{array}{rl}
 K^+,\ R(x,y)\le1.001,&\quad  R^+(y,x)\le1.38,\\[0pt]
 R(x,y)\le0.58 &\quad \text{if }x\le4/3,\ y\ge2 .
 \end{array} \tag{7}
```

Section 9 proves and certifies the profile estimates.

## 4. A common factor and prime power translations

The next three steps need the common starting point. A translation with denominator $`Q`$ fixes every hit set whose speed is a multiple of $`Q`$. It moves the other hit sets in a way that can be averaged exactly.

For a prime power $`Q=p^h`$ with $`h\ge1`$ let $`T_Q`$ average translations by $`j/Q`$ for units $`j`$ modulo $`Q`$. If $`Q`$ divides neither $`v`$ nor $`w`$, write $`i=h-\max(\nu_p(v),\nu_p(w))\ge1`$. The least common multiple $`L`$ has $`p`$-adic valuation $`h-i`$. Multiplication by $`L`$ therefore sends the shifts uniformly to the units of denominator $`p^i`$ modulo one. Reduction of the unit group from $`p^h`$ to $`p^i`$ has equal fibers, and the remaining factor of $`L`$ permutes those units. Thus the grid count of Section 2 gives

```math
 \langle f_v,T_Q f_w\rangle
 =\frac{g}{L(p^i-p^{i-1})}\sum_{p\nmid j} H(j/p^i)
 \le\frac{p}{(p-1)N^2}. \tag{8}
```

Indeed in the layer $`[-r,r]`$ the count is $`2(\lfloor p^ir\rfloor-\lfloor p^{i-1}r\rfloor)\le2p^ir`$. For $`i=1`$ subtract the integer grid and apply (2) to obtain

```math
 N^2\langle f_v,T_Q f_w\rangle-1=
 R_p^{\mathrm{sh}}(x,y)=\frac{d_p(B)-d_p(A)}{p(p-1)xy},
 \qquad d_p(t)=p\phi(t)-\phi(pt). \tag{9}
```

For clarity, the sum in (8) runs over all integers $`j`$ not divisible by $`p`$. When $`i=1`$, applying (2) to the two grids gives a main term $`xy`$ after averaging, and the remainder is $`(d_p(B)-d_p(A))/(p(p-1))`$. Multiplication by $`g/L=1/(N^2xy)`$ gives (9). Both formulas include $`v=w`$.

Let $`\mathcal{A}=\{v\in V:Q\mid v\}`$, $`\mathcal{W}=V\setminus\mathcal{A}`$ have masses $`q`$ and $`a=\mu-q`$. Put

```math
 I=\int_{B_{\mathcal{A}}}X_{\mathcal{W}},\qquad
 M_0=|B_{\mathcal{A}}\cap B_{\mathcal{W}}|,\qquad
 S_Q=\langle X_{\mathcal{W}},T_Q X_{\mathcal{W}}\rangle .
```

The complement of $`B_{\mathcal{A}}`$ is invariant under the shifts. There both copies of $`X_{\mathcal{W}}`$ are at least one except on a union of measure at most $`2\delta`$, for each shift. As $`|B_{\mathcal{A}}|=q-D_{\mathcal{A}}`$, we have

```math
 a-\eta+D_{\mathcal{A}}-2\delta\le S_Q\le \frac p{p-1}a^2. \tag{10}
```

Let $`b=0.063`$. Since $`b-2b^2>\eta+2\delta`$, by concavity of $`a-pa^2/(p-1)`$ we have $`a\le b`$ or $`a>1-1/p-b`$. For each prime choose $`k_p`$ maximal such that at most $`bN`$ speeds fail divisibility by $`p^{k_p}`$, allowing zero. Each $`k_p`$ exists since the exceptional mass is $`\mu`$ once $`p^h>\max V`$. Put $`G=\prod_p p^{k_p}`$. This product is finite because $`k_p>0`$ forces $`p`$ to divide some speed in $`V`$. Call the multiples of $`G`$ regular. Let $`Z`$ be the exceptional speeds and $`z=|Z|/N`$.

### Combining the failed prime powers

Order the finitely many positive powers $`Q_i=p_i^{k_{p_i}}`$ used in $`G`$. Group a speed by the first of these powers failing to divide it, with the regular group last. At every covered point assign the point to the last group having a hit. Let $`Y_i`$ indicate assignment to the finite group $`i`$, omitting the regular group. Then $`\sum_i\int Y_i\le z`$ and $`Y_j`$ is $`1/Q_i`$-periodic for $`j>i`$ since it depends only on its own and later groups.

Write $`T_i=T_{Q_i}`$. The functions $`Y_i-T_iY_i`$ are orthogonal in pairs. Indeed for $`j>i`$ the corresponding difference for $`j`$ is fixed by $`T_i`$, which is self-adjoint. Each operator is an average of isometries, so $`\|T_iY_i\|_2\le\|Y_i\|_2`$. Also $`\langle Y_i,T_iY_i\rangle\ge0`$ since both functions are nonnegative. Thus $`\|Y_i-T_iY_i\|_2^2\le2\int Y_i`$. On $`\mathcal{U}`$ all $`Y_i`$ vanish. Applying Cauchy–Schwarz to the sum of these orthogonal differences gives

```math
 \int_{\mathcal{U}}\sum_iT_iY_i\le\sqrt{2z\delta}.
```

Every unique hit of an exceptional speed is assigned to its own group. A unit shift by its failed power must give a hit of a nonmultiple of that power or land in $`\mathcal{U}`$, by invariance of all multiples. The first alternative costs at most $`2b/N`$ per speed by (8), since there are at most $`bN`$ nonmultiples and $`p/(p-1)\le2`$. For the second alternative the unique-hit sets in group $`i`$ are disjoint subsets of $`\{Y_i=1\}`$. Their total cost is bounded by $`\langle Y_i,T_i\mathbf{1}_{\mathcal{U}}\rangle=\int_{\mathcal{U}}T_iY_i`$. Consequently

```math
 z-C_Z\le2bz+\sqrt{2z\delta}.
```

Using $`z\le\mu`$ on the right and $`2\delta+\sqrt{2\mu\delta}<10^{-6}`$, we obtain

```math
 c=1-2b=0.874,\quad C_{V\setminus Z}\le C_0:=0.110001-J-cz,
 \qquad z<0.126. \tag{11}
```

### Retaining the overlap inside the invariant set

Write $`C=C_{\mathcal{A}}`$, $`D=D_{\mathcal{A}}`$ locally. Since

```math
 C=D+|B_{\mathcal{A}}\cap\{X\ge2\}|,
```

we have $`C\ge D+M_0`$ and $`D\ge(C-\eta+J-\delta)_+`$. Put $`J_{\mathrm{out}}=\int_{B_{\mathcal{A}}^c}(X-2)_+`$. For nonnegative integers $`r,s`$,

```math
 rs\ge\min(r,2)+\min(s,2)-1-\mathbf{1}_{r=0}-\mathbf{1}_{s=0}.
```

This follows by checking the cases with a zero and using $`(r-1)(s-1)\ge0`$ otherwise. On $`B_{\mathcal{A}}^c`$ use this inequality. On $`B_{\mathcal{A}}`$ keep the contribution from $`F_0=\mathbf{1}_{B_{\mathcal{A}}\cap B_{\mathcal{W}}}`$ in both copies. This gives

```math
 S_Q\ge 2(a-I-J_{\mathrm{out}})-(1-q+D)-2\delta+\langle F_0,T_QF_0\rangle.
```

For $`m\ge1`$ denote by $`P_m`$ the orthogonal projection averaging all translates by multiples of $`1/m`$. Then $`T_Q=(pP_Q-P_{Q/p})/(p-1)`$. The function $`P_Q F_0`$ has integral $`M_0`$ and is supported on $`B_{\mathcal{A}}`$, of measure $`q-D`$. Apply Cauchy–Schwarz to it and use $`\|P_{Q/p}F_0\|_2^2\le M_0`$. Thus

```math
 S_Q\ge a+\eta-D-2I-2J_{\mathrm{out}}+R_0-2\delta,\qquad
 R_0=\max\left(0,\frac{p M_0^2/(q-D)-M_0}{p-1}\right), \tag{12}
```

with $`R_0=0`$ if $`q=0`$. Every hit of $`\mathcal{W}`$ beyond the first inside $`B_{\mathcal{A}}`$ contributes to $`J'`$, so $`I+J_{\mathrm{out}}\le M_0+J+\delta`$. Also $`M_0-R_0\le p(M_0-M_0^2/q)/(p-1)\le pq/(4(p-1))`$ for $`q>0`$. Since $`D+M_0\le C`$,

```math
 S_Q\ge a+\eta-\min\left(2C+2J,\ C+2J+\frac{pq}{4(p-1)}\right)-4\delta. \tag{13}
```

An [alternative proof of (13)](docs/overlap.md) uses a pointwise score and a single finite-grid square. The Lean supplement follows that proof.

## 5. Weighted divisibility

For the rest of this section set $`Q=p^{k_p+1}`$. By maximality and (10), $`q\le q_{\mathrm{end}}=0.118+1/p`$. We need upper bounds on

```math
 q-C_{\mathcal{A}}=\frac1N\sum_{v\in\mathcal{A}}(1-Nc_v). \tag{14}
```

We will work on a strip $`J_0\le J\le J_1`$. The certified upper bound for (14) on that strip is denoted by $`\alpha_p`$. The summand $`1-Nc_v`$ is precisely $`N`$ times the measure of times at which $`v`$ is the only hit. This same weight will enter the count of distinct integers in Section 7.

### The four small primes

For $`p\in\{2,3,5,7\}`$ use a triple of profiles $`W,B,E`$ with masses $`1,\beta,\epsilon`$ and a common parameter $`r`$. They are the arrays in *JOINT* in [the data](gain55/data.py), with $`r`$ equal to one plus the flag. This use of $`B`$ is local to the profile construction. We do not require $`\beta+\epsilon=1`$.

For rows in $`\mathcal{W}`$ use $`W`$ in the first test of (4). For a row in $`\mathcal{A}`$ use $`B`$ at centers $`i/v`$ with $`p\mid i`$ and multiply the test there by $`p`$. At the remaining centers use $`E`$ and multiply by $`p/(p-1)`$. The proof of (4) works on each interval separately. Since $`p\mid v`$, the two classes contain $`v/p`$ and $`v(p-1)/p`$ intervals, respectively. The total left side is $`a+(\beta+\epsilon)q`$. Put $`C=C_{\mathcal{A}}`$ and $`H=\max(0,p\beta-1,p\epsilon/(p-1)-1)`$. The total charge is at most

```math
 \begin{cases}
 2\eta-J+2\delta+H C &\quad r=1,\\[0pt]
 \eta+\delta+H\min(\eta+\delta,C)&\quad r=2 .
 \end{cases} \tag{15}
```

Indeed the increase from the extra multipliers is at most $`H`$ times the original charge on $`\mathcal{A}`$. For $`r=2`$ this charge is bounded by both $`C`$ and $`\eta+\delta`$ by (1).

Suppose a primary speed $`v\in\mathcal{A}`$ has strictly larger $`p`$-valuation than its partner. The displacement formula in Section 2 shows $`p\mid i`$ if and only if $`p\mid j`$, in either direction. Thus the row entry, omitting the usual factor $`N^{-2}`$, is

```math
 R_z(x,y)=R_B(x/p,y/p)+\frac{p R_E(x,y)-R_E(x/p,y/p)}{p-1}.
```

Here $`R_B(x/p,y/p)`$ is the sum on multiples of $`p`$ with the extra factor $`p`$, by homogeneity in (3). If the primary valuation is no larger, then $`p\mid g`$ and $`p\nmid v/g`$. The $`g`$ numerators $`i`$ for a fixed displacement form an arithmetic progression with step $`v/g`$, so exactly $`g/p`$ are multiples of $`p`$. The row entry is then $`R_o(x,y)=R_B(x,y)+R_E(x,y)`$.

For each triple the data give $`k,u,d',m,l`$ in millionths. Section 9 checks the following bounds for all positive $`x,y`$, where $`K_W`$ denotes the symmetric kernel of $`W`$ with the indicated $`r`$.

```math
 \begin{aligned}
 K_W&\le u,\qquad K_W+kR_p^{\mathrm{sh}}\le d',\\[0pt]
 R_W(x,y)+R_z(y,x)&\le m,\\[0pt]
 R_i(x,y)+R_j(y,x)&\le2l\quad ((i,j)=(o,o),(o,z),(z,o)).
 \end{aligned} \tag{16}
```

The middle line applies across $`\mathcal{W},\mathcal{A}`$ and includes both orientations of the pair. In the last line the remaining combination $`(z,z)`$ is impossible.

Among pairs of $`\mathcal{W}`$ the shift formula (9) applies except when both fail divisibility by $`p^{k_p}`$. These exceptional pairs have mass at most $`b^2`$ in the normalized double sum. On them use $`K_W\le u`$ and (8). This is still a valid upper bound for the diagonal terms. Add $`k(S_Q-a^2)`$ to both sides of the summed row test. Let $`C'=\min(C,2\eta-J_0)`$ and define

```math
 T_1(C')=2\eta-J_0+H C',\qquad T_2(C')=\eta+H\min(\eta,C').
```

Using (10), (15) and (16), and relaxing $`J`$ to $`J_0`$, gives

```math
 \begin{aligned}
 a+(\beta+\epsilon)q +k(a-\eta-a^2)-d'a^2-maq-lq^2
 -b^2\left((u-d')_++\frac{k}{p-1}\right)\\[0pt]
 \le T_r(C')-k(C'-\eta+J_0)_+ +\Delta .
 \end{aligned} \tag{17}
```

In detail, $`0\le C-C'\le 2\delta`$ by (1), so (15) costs at most $`T_r(C')+(2+2H)\delta`$. The lower bound $`D\ge(C'-\eta+J_0)_+-\delta`$ and (10) cost at most $`3k\delta`$. The tables give $`k,H\le4`$, so (4a) and these errors fit within $`\Delta`$.

To upper bound $`q-C\le q-C'`$, subtract the right side of (17) from the left. The result is concave in $`q`$ since $`k+d'+l-m>0`$. Between successive break points in $`C'`$ it is jointly concave in $`(q,C')`$. To certify a bound $`\alpha`$ on $`q-C'`$, check strict positivity at

```math
 C'\in\{0,\eta-J_0,\eta,2\eta-J_0\},\qquad q\in\{\alpha+C',q_{\mathrm{end}}\}.
```

The certificate requires $`\alpha+2\eta-J_0\le q_{\mathrm{end}}`$, so these tests include all vertices. The search in millionths only proposes a value. The program checks the strict inequalities again at all eight vertices for that value. Concavity extends positivity from the vertices to each entire trapezoid. Take the smallest bound certified by any available triple.

### Primes at least eleven

For $`11\le p\le47`$, the profiles in *LARGE* and their constants $`k,u,d'`$ satisfy

```math
 K^+\le u,\qquad K^++k R_p^{\mathrm{sh}}\le d'. \tag{18}
```

Use (5) and add $`k(S_Q-a^2)`$, treating the possible $`b^2`$ exceptional pairs as before. Bound pairs outside $`\mathcal{W}^2`$ by $`u`$. This gives $`S_Q\le a^2+\rho_p(q)`$, where

```math
 \rho_p(q)=\frac{u\mu^2-1+\Delta+(d'-u)a^2+(u-d')_+ b^2}{k}
                +\frac{b^2}{p-1}.
```

For $`p>47`$ take $`\rho_p(q)=a^2/(p-1)`$ by (8). Let $`g_p(q)=q-(q-\eta)^2-\rho_p(q)`$. By (10), $`g_p(q)\le2\eta+2\delta`$. In the finite range the certificate checks concavity of $`g_p`$ and finds $`q_0`$ such that $`g_p(q_0),g_p(q_{\mathrm{end}})>2\eta+10^{-6}`$. For $`p\ge53`$ take $`q_0=0.1136+1/p`$. Indeed at $`q=\eta+t+1/p`$ we have $`g_p(q)=\eta+t-pt^2/(p-1)`$ and $`t=0.0586,0.063`$ both suffice. Since $`g_p`$ is concave, the interval from $`q_0`$ through $`q_{\mathrm{end}}`$ is excluded. This proves $`q\le q_0`$.

By (13),

```math
 g_p(q)\le\min\left(2C+2J,\ C+2J+\frac{pq}{4(p-1)}\right)+4\delta .
```

Thus $`q-C`$ is bounded by each of

```math
 \tfrac12\big(q+(q-\eta)^2+\rho_p(q)\big)+J+2\delta,\qquad
 (q-\eta)^2+\rho_p(q)+2J+\frac{pq}{4(p-1)}+4\delta.
```

Both are increasing for $`0\le q\le q_0`$. Indeed $`\rho'_p(q)\ge-2\mu(d'-u)_+/k`$ in the finite range and $`\rho'_p(q)\ge-2\mu/52`$ otherwise. Adding $`1/4-2\eta`$ makes both lower bounds positive. Substitute $`q_0`$ and use $`g_p(q_0)>2\eta+10^{-6}`$ to take

```math
 \alpha_p=\min\left(q_0-\eta+J_1,\ q_0-2\eta+2J_1+\frac{p q_0}{4(p-1)}\right). \tag{19}
```

All the finite comparisons of this section are in *joint* and *unselected* in [the scalar certificate](gain55/scalar.py).

## 6. The cost of high speeds

For each regular speed let $`u=v/G`$. These are distinct positive integers. Dividing both regular speeds by $`G`$ leaves $`x,y`$ unchanged. Call a regular speed high if $`u>4N/3`$, and low otherwise. Let $`h,\ell`$ be the high and low masses, so $`h+\ell=\mu-z`$.

Section 10 proves two estimates for these integers. First, let $`a_u`$ be any numbers in $`[0,1]`$ on the low integers with $`\sum a_u/N=0.72`$. For the auxiliary profile,

```math
 N^{-2}\sum_{\mathrm{low,low}} a_u a_{u'}K^+(x,y)\le 0.403. \tag{20a}
```

Second, for pairs across the cutoff take the high speed as primary and write $`R`$ for the main profile. Then

```math
 \begin{aligned}
 N^{-2}\sum_{\mathrm{high,low}}(R-r_0)_+ &\le e+0.05/N,\\[0pt]
 N^{-2}\sum_{\mathrm{high,low}}(R_{\mathrm{aux}}-0.58)_+ &\le0.0075+0.05/N .
 \end{aligned} \tag{20b}
```

The first line of (20b) holds for each column of the following table.

```math
 \begin{array}{c|rrrr}
 r_0&0.55&0.60&0.65&0.70\\ \hline
 e&0.010&0.0045&0.0016&0.0003
 \end{array}
```

### A lower bound on the mass of high speeds

If $`\ell\ge0.72`$, weights as in (20a) exist by scaling down. Use (5) with the auxiliary profile. For the part of the double sum with weights $`a_u a_{u'}`$ use (20a) and for the rest use (7). This gives the contradiction

```math
 1\le \Delta+0.403+1.001(\mu^2-0.72^2)<1 . \tag{21}
```

Thus $`\ell<0.72`$ and $`h>\mu-z-0.72>0.20`$.

Apply the second test of (4) with the auxiliary profile on the regular high rows. Internal pairs contribute at most $`1.001(h^2-h/N)`$ by symmetry. Exceptional partners cost at most $`1.38hz`$ by (7). The mixed pairs give at most $`0.58h\ell+0.0075+0.05/N`$ and the diagonal saving absorbs the last error. The charge is bounded by $`C_0`$.

We can also take all rows with $`v>4GN/3`$, including the exceptions in this range. Write $`h'`$ for their mass. Their internal pairs give at most $`1.001((h')^2-h'/N)`$. Each outside partner is slower, so each entry across this threshold is at most $`1.001`$ by (7). Retain the mixed saving just on regular high-low pairs. The charge is at most $`\eta+\delta`$. Since $`h'\le h+z`$, combining the two tests gives, with $`A=1.001\mu-1=0.056055`$,

```math
 0.421h\ell-0.0075\le \Delta+
 \min\left(A(h+z)+\eta,\ h(A+0.379z)+C_0\right). \tag{22}
```

Here the $`\Delta`$ allowance covers the outside loss and any $`\delta`$ in the charge.

Suppose $`h\le1/2`$. With $`\ell=\mu-z-h`$, the left side of (22) minus either upper bound is concave in $`h`$. Test the endpoints $`h=\mu-z-0.72`$ and $`1/2`$. For $`z\le0.0664`$ use the first bound, whose two differences decrease with $`z`$. For $`z\ge0.0664`$ use the second, relaxing $`J`$ to zero. At the same endpoints its differences increase with $`z`$, as their derivatives are at least $`c-0.421\cdot0.72-0.379(\mu-0.72)`$ and $`c-(0.421+0.379)/2`$, respectively. At $`z=0.0664`$ the four differences all exceed $`0.00012`$. Hence $`h>1/2`$. The first bound in (22) now gives $`\ell<0.46`$, by substitution using $`h+z=\mu-\ell`$. These comparisons are in *prelim*.

### A row bound for very high speeds

Fix a high integer $`u`$ and write $`V_*=u/N`$. For its low partners $`w`$ (also divided by $`G`$) we claim

```math
 \frac1N\sum_{w\ \mathrm{low}}R(x,y)
 \le\left(\frac14+\frac{1.8}{V_*}\right)\ell+\frac{0.80}{V_*}. \tag{23}
```

Write $`g=\gcd(u,w)`$, so $`x=w/(Ng)`$ and $`y=V_*/g`$. The one-interval count in Section 9 gives $`R\le(0.6x+1)/y`$. If $`4g\le V_*+4`$ this is at most $`1/4+1.8/V_*`$.

Otherwise $`3x+y<4`$ and only $`j=1`$ can contribute. For a positive term in (3) we need $`y<2`$ and $`2<3x+y`$, so

```math
 0<2g-V_*<3w/N\le4.
```

There are at most two such integers $`g`$. Set $`b_*=4/3`$. For a given $`g`$ the number of low partners is at most $`b_*N/g`$, and

```math
 R\le\frac{g}{V_*}\left(1-F\left(\frac{2g-V_*}{b_*}-1\right)\right).
```

The baseline $`1/4+1.8/V_*`$ is at least $`g/(2V_*)`$ since $`2g<V_*+4`$. For the larger $`g`$ if there are two we have $`2g-V_*\ge2`$, and $`F(1/2)\ge0.41`$ for the main profile. Hence the excess in (23) is at most $`b_*(0.5+0.09)/V_*<0.80/V_*`$, as claimed.

Take any lower bound $`\ell_0\le\ell`$ with $`\ell_0\ge0`$. Write $`\kappa=P-0.627=0.3734`$ and define the nondecreasing function

```math
 B_*(x)=\frac1\kappa\left[0.30\ell_0-\frac{1.8\ell_0+0.80}{x}\right]_+
 \qquad(x>0).
```

### A saving for mixed pairs that share no small prime

Let $`P_s,Y`$ be integers with $`11\le P_s\le300`$ and $`64\le Y\le1024`$. Define

```math
 P_*=\min(P_s,\lfloor0.95Y\rfloor),\qquad \rho=\frac4{3(P_*+1)},
 \qquad x_0=1.9Y,
```

and put

```math
 B(x)=\max\left(B_*(x),\ 0.4(\ell_0-\rho)_+\,\mathbf{1}_{x\ge2}\right).
```

For $`p\le P_s`$ prime write

```math
 e_p=N^{-1}\sum_{\substack{w\ \mathrm{low}\\p\mid w}}(1-Nc_{Gw}),
 \qquad C_L=\sum_{w\ \mathrm{low}} c_{Gw}.
```

Define the following nonnegative quantities for each high $`u`$, at $`x'=u/N`$,

```math
 E_u=\mathbf{1}_{x'\le x_0}\min\left(B(x'),\ 0.4\sum_{\substack{p\le P_s\\p\mid u}}e_p\right),
 \qquad \Pi_u=B(x')-E_u.
```

For each column of (20b) we claim

```math
 \begin{aligned}
 N^{-2}\sum_{\mathrm{high,low}}R(x,y)
 &\le r_0h\ell+e+0.05/N\\[0pt]
 &\quad-\frac{\kappa}{N}\sum_{u\ \mathrm{high}}\Pi_u+
                 0.4\kappa h C_L .
 \end{aligned} \tag{24}
```

For the $`B_*`$ term use (23). When $`B_*(x')>0`$ the coefficient $`0.30-1.8/x'`$ is positive, so the row saves at least $`\kappa B_*(x')`$ even from $`0.55\ell`$. When $`B_*(x')=0`$ just use $`R\le r_0+(R-r_0)_+`$.

To get the other term of $`B`$ suppose $`x'\ge2`$. For $`g=\gcd(u,w)`$ put $`x=w/(Ng)`$ and $`y=x'/g`$ as before. If $`y\ge2`$ then $`R\le0.40`$ by (6). Thus a partner with $`R>0.40`$ must have $`g\ge2`$ and $`x'<2g`$. If $`g\le P_*`$ then $`x'<2g\le x_0`$ and $`w`$ shares a prime at most $`P_s`$ with $`u`$. The total mass of such partners is bounded by

```math
 \mathbf{1}_{x'\le x_0}\sum_{\substack{p\le P_s\\p\mid u}} e_p + C_L .
```

Indeed the union bound applies to the weights $`1-Nc_{Gw}`$ and the discarded weights are counted only once.

Continue to restrict attention to $`R>0.40`$. For $`g>P_*`$ we have $`g\ge12`$ and $`y<2`$, so $`3x+y<4`$. Positivity again forces $`0<2g-x'<3w/N\le4`$. There are at most two such integers. If two exist, for the larger one $`2g-x'\ge2`$ and the bound from (23) gives

```math
 R\le(1-F(1/2))/y\le0.59/(2-4/g)<0.40 .
```

The other integer accounts for mass at most $`4/(3g)\le\rho`$. On every remaining partner the saving from $`r_0+(R-r_0)_+`$ is at least $`0.15\ge0.4\kappa`$. Since a saving can always be replaced by zero, this proves the row saving $`\kappa(\Pi_u-0.4 C_L)`$ when the second term of $`B`$ is the larger. Summing over rows and applying (20b) proves (24).

### A graph on the high integers

Define the symmetric edge weight

```math
 f(u,u')=\frac{(K(x,y)-0.627)_+}{\kappa}.
```

It lies in $`[0,1]`$ and vanishes on the diagonal. With $`g=\gcd(u,u')`$ and $`y_*=\max(u,u')/(Ng)`$, (6) implies

```math
 f>0\ \Longrightarrow\ g\ge2,\quad y_*<4,\qquad
 f\le0.273/\kappa\quad\text{when }y_*\ge1.9. \tag{25}
```

Indeed $`g=1`$ would make both arguments exceed $`4/3`$.

Use the first test of (4) on the regular high rows with the main profile. The internal sum is bounded by

```math
 0.627(h^2-h/N)+\kappa N^{-2}\sum_{u,u'\ {\mathrm{high}}} f(u,u').
```

For exceptional partners use $`1.475`$. For the mixed pairs apply (24). The diagonal saving $`0.627h/N`$ absorbs $`0.05/N`$. The charge is at most $`C_0-C_L`$, absorbing $`0.4\kappa h C_L`$ since $`0.4\kappa\mu<1`$. Put

```math
 \begin{aligned}
 A_*&=\max_{r_0,e}\big((P-r_0)h\ell-e\big),\\[0pt]
 \mathcal{D}&=h(0.055422+0.4746z)+C_0+\Delta-A_* .
 \end{aligned}
```

Since $`P\mu-1=0.055422`$, rearranging gives

```math
 N^{-2}\sum_{u,u'\ {\mathrm{high}}} f(u,u')-
 N^{-1}\sum_{u\ {\mathrm{high}}}\Pi_u\ge h^2-\mathcal{D}/\kappa.
```

Give each high integer $`u`$ weight $`1-Nc_{Gu}\in[0,1]`$. By (11) their total mass is at least $`m=h-C_0>0`$. Reduce weights proportionally to total mass exactly $`m`$ and call them $`w_u`$. For a subset $`S`$ of high integers define

```math
 s_S=N^{-1}\sum_{u\in S}w_u,\quad
 \mathcal{H}_S=N^{-2}\sum_{u,u'\in S} w_u w_{u'} f(u,u'),\quad
 \mathcal{B}_S=N^{-1}\sum_{u\in S} w_u \Pi_u.
```

Use a subscript $`*`$ for the full set. Since $`f\le1`$, weighting decreases the edge sum by at most $`h^2-m^2`$. The subtracted penalty itself can only decrease, since $`\Pi_u\ge0`$. Thus

```math
 \mathcal{H}_*-\mathcal{B}_*\ge m^2-\mathcal{D}/\kappa,\qquad
 N^{-1}\sum_{\substack{u\ \mathrm{high}\\p\mid u}}w_u+\widetilde{e}_p\le \alpha_p . \tag{26}
```

Here the last sum runs over all high $`u`$ divisible by $`p`$, and $`\widetilde{e}_p=e_p`$ for $`p\le P_s`$, zero otherwise. This bound follows from (14), since $`p\mid u`$ implies $`p^{k_p+1}\mid Gu`$.

## 7. Selection and the Euler product

The argument now uses the lower bound in (26) in two ways. A maximizing subset pays for vertices far out on the number line. At the same time, every expensive pair forces divisibility by shared prime powers. The resulting weighted count must fit among the distinct positive integers.

On each rectangle in $`(J,\ell)`$ choose $`\lambda\in[0,0.7]`$, $`T>0`$, $`d_0>1`$, the parameters $`Y,P_s`$ of Section 6, and a discount $`\xi\in[0,1/2]`$. Put

```math
 L(x)=\log_+(x/x_0),\quad L_u=L(u/N),\quad
 \gamma=\frac{d_0}{\lambda+B(x_0)},\quad b_0'=T-\gamma\log Y
```

where $`\log_+ t=\max(0,\log t)`$. We require a positive denominator and

```math
 b_0'\ge0,\quad 0.732\left(1+\frac{\gamma}{T}\log\frac4{1.9}\right)\le1,
 \qquad \gamma\alpha_p<1\quad\text{for all primes }p. \tag{27}
```

Section 8 will give a positive lower bound $`b_0`$ satisfying

```math
 m^2-\mathcal{D}/\kappa-\lambda m\ge b_0. \tag{28}
```

Choose a subset $`S`$ maximizing $`\mathcal{H}_S-\mathcal{B}_S-\lambda s_S`$, and put $`s=s_S`$. By (26), (28) and $`\mathcal{H}_S\le s^2`$,

```math
 \mathcal{H}_S-\mathcal{B}_S-\lambda s\ge b_0,\quad
 s^2-\lambda s\ge b_0,\quad s\le m=0.944999+J-\ell-0.126z . \tag{29}
```

Remove from $`S`$ all vertices with $`L_u>t`$, for $`t\ge0`$. Each removed vertex has $`\Pi_u=B(u/N)\ge B(x_0)`$, since $`u/N>x_0`$. Maximality implies the loss of edge weight is at least $`\lambda+B(x_0)`$ times the removed mass. An ordered pair disappears precisely for $`0\le t<\max(L_u,L_{u'})`$. Integrate this finite sum in $`t`$ and multiply by $`\gamma`$ to get

```math
 \frac{d_0}N\sum_{u\in S} w_u L_u
 \le\frac{\gamma}{N^2}\sum_{u,u'\in S} w_u w_{u'} f(u,u')\max(L_u,L_{u'}). \tag{30}
```

### Distributing the cost among primes

For $`j\ge1`$ define $`G_{pj}=\max(T,b_0'+\gamma j\log p)`$. For $`p\le P_s`$ choose a function of both the prime power and the endpoint position. Put

```math
 \begin{aligned}
 A_{p1}&=\max\big(G_{p1}-\xi T,T/2,\gamma\log p+b_0'/2\big),\\[0pt]
 A_{pj}&=\max(A_{p1},\gamma j\log p+b_0'/2),\\[0pt]
 M_{pj}&=\max\big(A_{pj},0.732(T+\gamma\log_+(4p^j/x_0))\big),\\[0pt]
 F_{pj}(x)&=
 \begin{cases}
 G_{pj}&\quad x\le1.9p^j,\\[0pt]
 M_{pj}&\quad 1.9p^j<x\le4p^j,\\[0pt]
 A_{pj}&\quad x>4p^j .
 \end{cases}
 \end{aligned}
```

By (27) we have $`A_{pj}\le M_{pj}\le G_{pj}`$. Thus $`F_{pj}(x)`$ is nonincreasing in $`x`$ and nondecreasing in $`j`$.

For $`p>P_s`$ use constants independent of $`x`$. Put $`d_p^*=\max(1,\lfloor\log Y/\log p\rfloor)`$,

```math
 \Gamma_{p1}=G_{p1},\quad
 \Gamma_{pj}=\begin{cases}0&\quad 2\le j\le d_p^*,\\[0pt]
                           \gamma\log p&\quad j>d_p^*,\end{cases}
 \qquad F_{pj}(x)=\sum_{i=1}^j\Gamma_{pi}.
```

This sum is at least $`G_{pj}`$. Indeed the first increment pays the maximum at $`j=1`$, and while further increments are zero we still have $`p^j\le Y`$. Past this range the maximum increases by at most $`\gamma\log p`$ per step. Set $`F_{p0}=0`$ for every prime.

For a high pair $`u,u'`$ let $`\nu=\nu_p(u)`$ and $`\nu'=\nu_p(u')`$ inside each prime summand. The key inequality is

```math
 f(u,u')\big(T+\gamma\max(L_u,L_{u'})\big)
 \le \sum_p\min\big(F_{p\nu}(u/N),F_{p\nu'}(u'/N)\big). \tag{31}
```

To prove it, suppose $`f>0`$ and $`g=\gcd(u,u')`$. By (25), $`g\ge2`$. Write $`x=\max(u,u')/N`$. If $`x\le1.9g`$, the left side is at most $`\max(T,b_0'+\gamma\log g)`$. If $`1.9g<x<4g`$ use $`f\le0.273/\kappa<0.732`$ and (27) to obtain the same bound. If $`g`$ has at least two distinct prime divisors, each prime power $`p^j`$ in its factorization contributes at least $`T/2`$ and at least $`\gamma j\log p+b_0'/2`$. These bounds sum to the desired estimate. If $`g=p^j`$, then both endpoint costs are at least $`F_{pj}(x)`$. This pays the left side by the two cases just given, using $`M_{pj}`$ for the second case at a small prime.

### Bounding the small prime terms

Put $`q_{pj}=N^{-1}\sum_{u\in S,\,p^j\mid u}w_u`$ and $`q_p=q_{p1}`$. For $`p\le P_s`$ write $`a=\alpha_p`$. The contribution of that prime in (31), summed over ordered pairs with weights $`w_uw_{u'}/N^2`$, is at most

```math
 A_{p1}q_p^2+
 \frac{a}{N}\sum_{\substack{u\in S\\p\mid u}} w_u
                   \big(F_{p,\nu_p(u)}(u/N)-A_{p1}\big).
```

Indeed one can use the cost at the first endpoint whenever both valuations are positive. In the second term we used $`q_p\le a`$. By definition of $`E_u`$,

```math
 \frac{T}{N}\sum_{u\in S} w_u E_u\le0.4T\sum_{p\le P_s}q_pe_p .
```

Take any $`\theta_p\ge0`$. Since $`q_p+e_p\le a`$ by (26) and $`A_{p1}\ge T/2`$, convexity on $`0\le q_p\le a`$ gives

```math
 A_{p1}q_p^2+0.4Tq_pe_p-\theta_p q_p
 \le \max(0,A_{p1}a^2-\theta_p a)=:R_p^* .
```

Thus define local exponents, with $`H_{p0}(x)=0`$,

```math
 H_{pj}(x)=
 \begin{cases}
 \theta_p+\alpha_p(F_{pj}(x)-A_{p1}) &\quad p\le P_s,\ j\ge1,\\[0pt]
 \theta_p+\alpha_p\sum_{i=2}^j\Gamma_{pi}&\quad p>P_s,\ j\ge1 .
 \end{cases}
```

For $`p>P_s`$ the cost is $`\sum_{j\ge1}\Gamma_{pj}q_{pj}^2`$, and $`q_{pj}^2\le\alpha_p q_{pj}`$. Combining (30), (31) and these estimates gives

```math
 \begin{aligned}
 T(\mathcal{H}_S-\mathcal{B}_S)+
   \frac1N\sum_{u\in S}w_u\big(d_0L_u+T B(u/N)\big)
 &\le \frac1N\sum_{u\in S} w_u\sum_p H_{p,\nu_p(u)}(u/N)\\[0pt]
 &\quad+\sum_{p\le P_s}R_p^*+\sum_{p>P_s}(G_{p1}q_p^2-\theta_p q_p).
 \end{aligned} \tag{32}
```

### The comparison with distinct integers

Fix a finite set of primes containing all $`p\le P_s`$ and all prime divisors of the selected integers. Until (34), products and sums over primes are restricted to this finite set. This convention avoids any a priori assumption about convergence of an infinite Euler product. A product over the prime divisors of an integer can be compared with an integral if its expansion in divisibility indicators has nonnegative, nonincreasing coefficients in the position variable. We obtain a suitable upper bound as follows.

At each $`p\le P_s`$ let

```math
 E_j(x)=\exp(\alpha_p(F_{pj}(x)-A_{p1})),\qquad
 D_j=\exp(\alpha_p(A_{pj}-A_{p1}))\quad(j\ge1),\qquad D_0=0 .
```

Here the dependence on $`p`$ is suppressed. For $`\nu\ge1`$,

```math
 \exp H_{p\nu}(x)\le e^{\theta_p}\sum_{j=1}^\nu(E_j(x)-D_{j-1})
```

by telescoping, since $`E_j(x)\ge D_j`$. For $`\nu=0`$ take one. Expanding from the constant one, the first increment is $`e^{\theta_p}E_1(x)-1`$ and each subsequent increment is $`e^{\theta_p}(E_j(x)-D_{j-1})`$. All are nonnegative and nonincreasing in $`x`$. Replacing each divisibility indicator by its density gives the local factor

```math
 V_p(x)=1-\frac1p+e^{\theta_p}\sum_{j\ge1}\frac{E_j(x)-D_{j-1}}{p^j}.
```

For $`p>P_s`$ expand the exact exponential by its nonnegative increments. The corresponding local factor is

```math
 V_p=1+\frac{B_p e^{\theta_p}-1}{p},\qquad
 B_p=1+\frac{(p^{\gamma\alpha_p}-1)p^{-d_p^*}}{1-p^{\gamma\alpha_p-1}} .
```

The geometric series converge by (27). For the constant factors the first increment is $`e^{\theta_p}-1`$, followed after the zero increments by a geometric tail with ratio $`p^{\gamma\alpha_p-1}`$. Now set

```math
 W(x)=\exp(-d_0 L(x)-T B(x)),\qquad
 Z_0=\int_0^\infty W(x)\prod_{p\le P_s} V_p(x)\,dx .
```

For each term in the expansion, with divisor $`d'`$ and coefficient $`A(x)`$, the function $`W(x)A(x)`$ is nonnegative and nonincreasing. Thus its sum over $`x=k/N`$ for positive multiples $`k`$ of $`d'`$ is at most $`(N/d')\int W A`$. Summing by nonnegativity gives

```math
 \sum_{k\ge1}W(k/N)\exp\left(\sum_p H_{p,\nu_p(k)}(k/N)\right)
 \le N Z_0\prod_{p>P_s} V_p.
```

Call the summand on the left $`b(k)`$. The selected integers are distinct and $`w_u\le1`$, so $`\sum_{u\in S}w_ub(u)\le\sum_{k\ge1}b(k)`$. Apply concavity of the logarithm to $`b(u)`$ with probabilities $`w_u/(Ns)`$ and multiply by $`s`$. Therefore

```math
 \frac1N\sum_{u\in S}w_u
 \left(\sum_p H_{p,\nu_p(u)}(u/N)-d_0L_u-T B(u/N)\right)
 \le s\log(Z_0/s)+s\sum_{p>P_s}\log V_p . \tag{33}
```

For $`p>P_s`$ and any enlarged cap $`a\ge\alpha_p`$ with $`\gamma a<1`$, let $`B_p(a)`$ be $`B_p`$ evaluated at $`a`$. Write

```math
 \Omega_p(s)=\max_{0\le q\le a}\ \inf_{\theta\ge0}
 \left(G_{p1} q^2-q\theta+s\log\left(1+\frac{B_p(a)e^\theta-1}{p}\right)\right).
```

These quantities are nonnegative by $`q=0`$, and nondecreasing in $`s`$. The infimum is upper semicontinuous in $`q`$ as an infimum of continuous functions, so the maximum exists on the compact interval. A value $`-\infty`$ for $`q>s`$ cannot affect the maximum. Combine (32) and (33), optimizing the large prime exponents independently. Enlarging the caps increases the local bounds. Extending the nonnegative sum to all primes gives

```math
 T(\mathcal{H}_S-\mathcal{B}_S-\lambda s)
 \le s\big(\log(Z_0/s)-T\lambda\big)+\sum_{p\le P_s}R_p^*+
                         \sum_{p>P_s}\Omega_p(s). \tag{34}
```

## 8. The final numerical contradiction

Each row of the [parameter file](gain55/boxes.txt) begins with ten integers, followed when needed by $`1000\theta_p`$ for primes $`p\le P_s`$ in increasing order. The ten integers are

```math
 10^6J_0,\ 10^6J_1,\ 10^6\ell_0,\ 10^6\ell_1,\
 1000\lambda,\ T,\ 100d_0,\ Y,\ P_s,\ 1000\xi .
```

The [scalar verifier](gain55/scalar.py) checks that the closed rectangles $`[J_0,J_1]\times[\ell_0,\ell_1]`$ partition $`[0,0.055]\times[0,0.46]`$ up to shared boundaries, by testing the active intervals on every strip between successive $`J`$ endpoints. There are 472 rectangles. It checks (27) wherever (34) is needed.

### Lower bound

The first bound in (22) gives $`z\ge Z(\ell)`$ for $`\ell>0`$, with

```math
 Z(\ell)=\mu-\ell-\frac{0.056055(\mu-\ell)+\eta+0.0075+\Delta}{0.421\ell}.
```

This is concave. If $`\ell_0>0`$ put $`z_0=\max(0,\min(Z(\ell_0),Z(\ell_1)))`$, and take zero otherwise. Discard the rectangle if $`z_0>0.126`$.

Use each column $`(r_0,e)`$ of (20b) separately in (28), replacing $`A_*`$ by $`(P-r_0)h\ell-e`$ in $`\mathcal{D}`$. In each such expression $`m^2-\lambda m-\mathcal{D}/\kappa`$ increases with $`J`$ and $`z`$. Indeed $`m=0.944999+J-\ell-0.126z>\lambda/2`$ on these ranges. The derivative of $`\mathcal{D}`$ in $`z`$ is

```math
 -0.055422+0.4746(\mu-\ell-2z)-c+(P-r_0)\ell<-0.4 ,
```

and $`0.4/\kappa>2\mu\cdot0.126`$. Hence substitute $`J_0,z_0`$. Minimize the resulting quadratic in $`\ell`$ on the closed interval using the endpoints and, for a convex quadratic, the stationary point if interior. Take the largest of the four lower bounds and round down to a millionth for $`b_0`$.

Use the positive root of $`s^2-\lambda s=b_0`$ rounded down to a millionth as lower endpoint, and $`0.945+J_1-\ell_0`$ as upper endpoint. Discard empty intervals. In total nine rectangles are excluded by these steps.

### The integral

Put $`Q_*=10^{14}`$. The verifier computes upper bounds in units of $`1/Q_*`$. For a small prime, sum through $`j=14`$ in $`V_p(x)`$, using the possible jumps at $`1.9p^j,4p^j`$. For $`E_j`$ compute three upper values using $`G_{pj},M_{pj},A_{pj}`$, and for $`D_{j-1}`$ a lower value. The upper values are checked to be ordered. Differences used to encode jumps are those of the **rounded upper values**. Rounding each jump upward in the representation by indicators of initial intervals preserves an upper bound. Since $`p^{14}\ge Y`$, the remaining sum before multiplication by $`e^{\theta_p}`$ is bounded by

```math
 \frac{\exp(\alpha_p(G_{p,14}-A_{p1}))}{p^{14}}
 \frac{p^{\gamma\alpha_p}}{p-p^{\gamma\alpha_p}}-\frac{D_{14}}{p^{15}},
```

using $`G_{pj}`$ in place of $`F_{pj}`$ and discarding subsequent subtractions.

In addition to these jump locations, split at $`2`$ and, when $`\ell_0>0`$, at

```math
 (1.1)^i\,\frac{1.8\ell_0+0.80}{0.30\ell_0},
 \qquad 0\le i\le89 .
```

On each interval use $`B`$ at its left endpoint, setting $`B(0)=0`$. This bounds $`e^{-TB}`$ from above. The integral of $`e^{-d_0L(x)}`$ from zero to $`t`$ equals $`t`$ for $`t\le x_0`$, and otherwise

```math
 I(t)=\frac{x_0}{d_0-1}\left(d_0-(x_0/t)^{d_0-1}\right).
```

The resulting nonincreasing step function multiplying this density is integrated by summing its downward jumps times $`I`$ at the jumps, plus its final value times $`I(\infty)`$. Thus all coefficients of $`I`$ are nonnegative.

### Primes above 2048

Use (19) evaluated at the integer $`P_0=2048`$ as the common cap $`a`$ for all larger primes. Both candidates decrease in this range. Write $`G(x)=T+\gamma\log(x/Y)`$, so $`G(p)=G_{p1}`$. The verifier checks

```math
 \begin{aligned}
 \gamma a&\le0.42,&G(P_0)&\le7.2\log P_0,&P_0a&\ge4,\\[0pt]
 4G(P_0)/P_0+1&<\log(4/1.016),&
 aG(P_0)+1&<\log(P_0a/1.016),&8G(P_0)/P_0&<0.22.
 \end{aligned}
```

These comparisons persist for $`x\ge P_0`$ in place of $`P_0`$, since $`G(x)/\log x=\gamma+b_0'/\log x`$ is nonincreasing and $`\gamma a<1`$. As $`2010^{0.58}>82`$, we have $`B_p(a)\le1+1.016p^{-0.58}`$ and $`sB_p(a)\le1.016`$.

For $`4/p\le q\le a`$ use $`\theta=\log(pq/(sB_p(a)))>0`$ in the definition of $`\Omega_p`$. By $`\log(1+u)\le u`$, the expression there is at most

```math
 q\big(G(p)q+1-\log(pq/1.016)\big)\le0.
```

The factor in parentheses is convex in $`q`$ and negative at both endpoints. For $`0\le q\le4/p`$ use $`\theta=2G(p)q\le0.22`$, so $`e^\theta\le1+1.13\theta`$. The expression is at most

```math
 -G(p)q^2+2(1.016)(1.13)G(p)q/p+1.016p^{-1.58}
 \le 10(\log p)/p^2+1.02p^{-1.58}.
```

Group integers in blocks of 30 beginning at 2040, with at most eight possible primes per block. Compare this decreasing bound with its integral over the preceding block. This gives

```math
 \sum_{p>2048}\Omega_p(s)
 \le\frac8{30}\left(\frac{10(\log2010+1)}{2010}
                    +\frac{1.02}{0.58\cdot82}\right)<0.0173 . \tag{35}
```

### Finite calculation and margins

Subdivide the range of $`s`$ in steps of at most $`0.005`$. For $`s(\log(Z_0/s)-T\lambda)`$ take the maximum over each subinterval of its tangent at the left endpoint, using the upper bound on $`Z_0`$. For $`\Omega_p`$ use the right endpoint, using the upper endpoint of the entire range when $`p>401`$.

For $`P_s<p\le2048`$ take $`a=\alpha_p`$ and restrict $`\theta`$ to $`i/8`$ for $`0\le i\le56`$. This can only raise the infimum. Form upper bounds $`l_i`$ on $`\log(1+(B_p e^{i/8}-1)/p)`$. The lines $`s l_i-iq/8`$ have consecutive crossings at $`q=8s(l_{i+1}-l_i)`$. The program checks that these are ordered even after rounding. Add an upper bound on $`G_{p1} q^2`$ to the lower envelope of these lines. This is convex between consecutive crossings, so its maximum on the cap interval occurs at zero, the cap or a crossing. The procedure *local_value* checks all such points, enlarging the cap by rounding up.

For logarithms and exponentials the program uses integer intervals in units of $`10^{-14}`$. To take logarithms, extract powers of two and use

```math
 \log\frac{1+t}{1-t}=2\sum_{j=0}^{17}\frac{t^{2j+1}}{2j+1}+\mathcal{R},
 \qquad 0\le\mathcal{R}\le\frac{2t^{37}}{37(1-t^2)}<10^{-14}
```

for $`0\le t\le1/3`$. For exponentials halve the nonnegative argument to at most one, sum through degree 20 with the tail bounded by $`2/21!`$, and square back. For the integral $`I(t)`$ use an upper bound on $`\log(t/x_0)`$ before bounding $`\exp(-(d_0-1)\log(t/x_0))`$ from below.

In the 463 remaining rectangles the verifier checks that the upper bound from (34) divided by $`T`$ and rounded up to a millionth is strictly below $`b_0`$. The smallest difference is $`90/10^6`$, attained in the calculation with $`0.023125\le J\le0.023437`$ and $`0.020\le\ell\le0.025`$, where the two bounds are $`0.132445`$ and $`0.132355`$. This contradicts (29). It remains to justify the profile and lattice estimates.

## 9. Proving the profile bounds

All arrays and the constants for (16) and (18) are specified in [data.py](gain55/data.py). For a profile with $`k+1`$ entries the knots are $`2i/k`$ for $`0\le i\le k`$. The number $`k`$ here is the number of pieces, unrelated to the multiplier of a shift. The joint tests and tests for primes from 11 to 47 all have 18 pieces.

### The three sampling rules

It suffices to work on $`0<x\le y`$ and test both orientations where required. We split the verification into an exterior estimate by integration and a bounded calculation on a line arrangement. Each row entry is a sum of contributions with nonnegative weights. Apart from the full grid $`2j`$ in (3), two other grids occur in $`R_z`$.

| Grid of indices $`j`$ | Weight | $`\delta_g`$ | $`\tau`$ |
|---|---:|---:|---:|
| All integers | 1 | 1 | 1 |
| Multiples of $`p`$ | $`p`$ | $`p`$ | $`p^2`$ |
| Nonmultiples of $`p`$ | $`p/(p-1)`$ | 2 | $`p(p+1)/(p-1)`$ |

The grid constants $`\delta_g,\tau`$ bound the counting and quadrature errors respectively. In any interval of length $`a`$ in index units the weighted count is at most $`a+\delta_g`$. For the last rule, $`k`$ nonmultiples span length at least $`k-1+\lfloor(k-1)/(p-1)\rfloor`$, which proves the stated bound.

Let $`V_F`$ be the total variation of the step function $`F'`$ on $`\mathbb{R}`$, including the endpoint jumps. With $`b`$ uniform on $`[0,1]`$ and $`a=F^{-1}(\alpha b)`$ set

```math
 T_*=(a+rb)/2,\qquad m_F=\alpha\mathbb{E} T_*=
 \alpha(1+r/4)-\tfrac12\int_0^2 F .
```

For a fixed $`b`$ the allowed interval of displacements for (3) is, up to endpoints,

```math
 [\max(x(1-rb)+y,x(1+a)-y),\ x(1+a)+y].
```

It has length $`\min(2y,x(a+rb))`$. For $`H^+_{F}(y,x;z)`$, defined by omitting the linear term, the interval has length $`2x`$. All intervals in these applications are nonnegative. The normalized integral $`I_F(x,y)=(2xy)^{-1}\int_\mathbb{R} H_{F,r}(x,y;z)\,dz`$ equals

```math
 \alpha\mathbb{E}\min(1,(x/y)T_*).
```

The same formula with $`x,y`$ exchanged applies to the reverse ordinary row. For the reverse plus row the integral is $`\alpha`$.

Counting the grid with the indicated weight gives the following upper bounds for a single component. Here $`\widetilde R`$ denotes that weighted sampling of the row.

```math
 \widetilde R(x,y)\le\frac{x m_F+\delta_g\alpha}{y},\qquad
 \widetilde R(y,x)\le\widetilde R^+(y,x)\le\alpha+\frac{\delta_g V_F}{y}. \tag{36}
```

The second bound follows by writing the plus row as the average over $`u\in[-x,x]`$ of the weighted sum

```math
 \frac2y\sum_{j\in\mathbb{Z}} F'((2j-y+u)/y).
```

Integrate the grid count over superlevel sets of the derivative. The integral over levels of the number of interval components is $`V_F/2`$, by counting upward jumps. This proves (36). In particular $`m_{\mathrm{main}}\le0.6`$ by summing trapezoids, as used in (23).

For a compactly supported continuous piecewise linear function $`H`$, the signed error of the trapezoid rule with mesh $`h`$ is a sum over derivative jumps. A jump $`v`$ at distance $`t`$ from the left end of a mesh interval contributes $`vt(h-t)/2`$. Thus the absolute error is at most $`h^2/8`$ times the sum of the upward jumps, since the upward and downward totals agree. For a plus row the derivative is the difference of two translated copies of a rescaled $`F'`$, so its upward total is at most $`V_F`$. For an ordinary or rightward row the total is at most $`V_F+\alpha/r`$. Before $`z=x+y`$, once the positive part becomes active, the derivative is $`F'((z+y-x)/x)+\alpha/r`$. The initial activation costs at most $`\alpha/r`$ plus the upward jumps of the first slope up to that point. At $`x+y`$ the switch of the lower term is downward in the derivative, and thereafter the two translated slopes apply. This also bounds the error if slopes change exactly at the switch.

For step two and normalization by $`2xy`$, the resulting error bound is

```math
 \widetilde R(x,y)\le I_F(x,y)+
      \frac{\tau(V_F+\alpha/r)}{4xy}, \tag{37}
```

and similarly in reverse, dropping $`\alpha/r`$ for a plus row. Sampling multiples of $`p`$ increases the error bound by $`p^2`$. The normalized omission of multiples takes $`p/(p-1)`$ times the full grid minus $`1/(p-1)`$ times the normalized multiple grid. Using the absolute errors gives $`\tau=p(p+1)/(p-1)`$. The functions being sampled vanish at zero in all these applications.

For the prime shift,

```math
 R_p^{\mathrm{sh}}\le\min\left(\frac{2}{py},\frac1{4(p-1)xy}\right). \tag{38}
```

The first bound follows from $`\lfloor pt\rfloor-\lfloor t\rfloor-(p-1)t\le1-1/p`$ in the layer count for (8) and $`A-B=x`$. The second uses $`0\le d_p(t)\le p/4`$ in (9). Indeed $`\phi(u+v)\le\phi(u)+\phi(v)`$, as is seen by separating the cases $`\{u\}+\{v\}\le1`$ and $`\{u\}+\{v\}>1`$.

### The unbounded part

For each test we take a bounded region inside $`0\le x\le y`$ defined by

```math
 x\le X,\qquad y\le Y,\qquad (x\le X_0\ \text{or}\ y\le Y_0).
```

These four numbers are local to this section.

| Test | $`X`$ | $`Y`$ | $`X_0`$ | $`Y_0`$ |
|---|---:|---:|---:|---:|
| Main | 14 | 30 | 4 | 14 |
| Auxiliary | 14 | 18 | 14 | 18 |
| Joint at 2 | 12 | 36 | 6 | 12 |
| Joint at 3 | 14 | 68 | 8 | 20 |
| Joint at 5 | 20 | 88 | 12 | 30 |
| Joint at 7 | 22 | 102 | 14 | 32 |
| Primes 11 through 47 | 14 | 16 | 14 | 16 |

Outside this region $`y\ge\min(X,Y_0)`$, so (36) suffices for all individual row bounds in (6) and (7). For a sum of two rows and a possible shift term, [profiles.py](gain55/profiles.py) finds a positive $`s_*`$ on a grid of tenths. When $`y>Y`$ and $`x\le s_*`$, add the bounds (36) with $`x`$ replaced by $`s_*`$ and $`y`$ by $`Y`$, and use the first estimate of (38). In every other exterior case,

```math
 xy\ge\min(X^2,X_0Y_0,s_*Y).
```

Use (37) and the second estimate of (38). For the main profile we check $`2K\le1.254`$ throughout the exterior. The other symmetric tests use twice the relevant cap and twice the shift multiplier as needed.

To bound the sum of normalized integrals in (37), split $`x/y`$ into 512 equal intervals and $`b`$ into 1024 equal intervals on $`[0,1]`$. Use the right endpoint of $`b`$ for both terms, and the right and left endpoints of $`x/y`$ respectively for the forward and reverse rows. At a zero denominator bound the truncated factor by one. The inverse at the right endpoint is the first point at which the specified value is achieved, which bounds the inverse almost everywhere in the interval. Round $`T_*`$ upwards in units of $`10^{-8}`$. This completes the unbounded checks. The [second implementation](review/profile_check.py) integrates the clipped quantiles exactly on each linear piece.

### The bounded regions

The program [profiles.cpp](gain55/profiles.cpp) multiplies the desired inequalities by $`xy`$ and uses the continuous extension to $`x=0`$. Subdivide each bounded region by its boundaries and by the lines

```math
 2j=(1+t_i)x\pm y,\qquad 2j=(1+t_i)y\pm x
```

for each knot $`t_i`$ and all positive integers $`j`$ where the line can meet the region. The switch at $`x+y=2j`$ is included. In the prime tests also use $`p(x+y)=2j`$ and $`p(y-x)=2j`$. In the main and auxiliary tests include the boundaries of each restricted inequality.

On each cell the residual, left side minus right side after multiplication, is a convex piecewise linear function minus $`Cxy`$. Each nonzero part of the sum in (3) is the positive part of an affine expression on the cell, since the maximum uses the linear term before the switch and the profile term afterwards. The three grid rules all have nonnegative weights. In an unshifted inequality $`C`$ is the cap. In a shifted inequality $`C=d'+k`$, because the quadratic part of $`d_p(t)`$ is $`p(p-1)t^2`$ and $`B^2-A^2=-xy`$.

On horizontal segments the residual is convex, so it suffices to check cell edges. On vertical edges and edges of nonpositive slope, convexity again reduces the problem to the endpoints. On a rising edge let $`-a,-b`$ be the endpoint residuals, with $`a,b\ge0`$. At fractional position $`t`$ the residual is at most

```math
 -a(1-t)-bt+C\Delta x\Delta y\,t(1-t).
```

This is nonpositive if $`C\Delta x\Delta y\le(\sqrt a+\sqrt b)^2`$. The program checks this by rational comparisons after isolating the square root, using the Euclidean algorithm to avoid large products. If inconclusive, it inserts an interior rational point, checks that point and repeats the test on the two subintervals. A depth limit is an assertion that must pass.

At $`(x,y)=(X'/q,Y'/q)`$ the function *row* uses units of $`1/(2q\cdot10^6)`$ for the sum of $`H`$ terms, including an extra factor $`p-1`$ for the two versions of the primary row in $`\mathcal{A}`$. The function *eval* multiplies each residual by $`4q^2\cdot10^6`$ and, where needed, by $`p-1`$ for tests involving $`\mathcal{A}`$ or $`p(p-1)`$ for shifted tests. In a joint test the seven residuals in order are the first two inequalities of (16), the two orientations of the mixed bound, and the three internal bounds. For these last three, the program first divides both sides by two. The code sorts all intersections along each line and checks consecutive rising edges inside the region. The compiler flags in [the verification script](gain55/verify.sh) enable signed overflow traps. This certifies (6), (7), (16) and (18). Counts in the transcript are incidences of points with individual lines. A vertex on several lines is counted on each of them.

## 10. Proving the lattice estimates

### Optimizing the low rows

We first prove (20a). For a nonnegative list, maximizing its sum with weights in $`[0,1]`$ of prescribed total amounts to taking the largest entries first, with fractional use of the last entry if necessary. This is the function *best* in [low.cpp](gain55/low.cpp), computed by partition around the relevant order statistic. It multiplies the answer by the denominator of the prescribed total. Extra zero entries can always be allowed.

For positive integers $`a,b'\le4N/3`$ denote their gcd by $`g`$. If $`g\ge3`$, the reduced arguments of $`K^+`$ are at most $`4/9`$, so $`3\max(x,y)+\min(x,y)<2`$ and the kernel vanishes. Accordingly use the following upper matrix. If both numbers are multiples of three take zero. Otherwise take the kernel at $`(a/(Ng'),b'/(Ng'))`$ where $`g'=2`$ for two even integers and $`g'=1`$ otherwise. This agrees with the true kernel whenever $`g\le2`$ and is nonnegative elsewhere. In the finite computation also set the entry to zero if both are multiples of four or both multiples of five.

For $`9\le n\le2215`$ write $`p=211`$, $`q=200n`$, so $`N=q/p`$. Compute the matrix, rounding each entry up in units of $`10^{-5}`$. First maximize each row allowing partner weights of total $`0.72N`$ independently of all other rows. Then maximize the resulting row values with primary weights of total $`0.72N`$. This relaxes the original problem. Divide by $`N^2`$. The largest upper bound after rounding is $`0.39865`$, at $`n=9`$.

For $`N\ge2100`$ separate integers into six residue classes modulo six. In each class replace each integer $`a`$ by an interval of length $`6/N`$ centered at $`a/N`$, with density $`1/6`$. These intervals in one class have disjoint interiors and each has mass $`1/N`$. An original weight becomes a constant weight on its interval. Thus the continuous set of possible rows is contained in six copies of

```math
 [-3/R_0,\ 4/3+3/R_0],\qquad R_0=2100,
```

each of density $`1/6`$, and likewise for partners. Allow weights between zero and one anywhere on these copies. Divide each copy into cells of length $`1/R_0`$. For a row cell and partner cell bound the kernel on the rectangle after enlarging each coordinate by $`3/R_0`$ and clipping to $`[0,4/3]`$, with the indicated divisor $`g'=1`$ or $`2`$ according to residue classes. This bounds the original integrand pointwise.

In a given row cell let $`c_1,c_2`$ be the lists of bounds over partner cells in a single copy using divisors one and two respectively. For each primary residue the list of nonzero contributions is contained in the following multiset, with repetitions as indicated.

| Primary residue | Copies of $`c_1`$ | Copies of $`c_2`$ |
|---|---:|---:|
| 1 or 5 | 6 | 0 |
| 2 or 4 | 3 | 3 |
| 3 | 4 | 0 |
| 0 | 2 | 2 |

Each entry has mass $`1/(6R_0)`$. As before maximize first over partner cells and then over primary cells, with total mass $`0.72`$ each time. For $`k`$ identical copies of a list the first optimization takes $`k`$ times the top $`0.72\cdot 6R_0/k`$ entries of one list, using fractional last entries. The two optimizations give the upper bound $`0.40141`$, proving (20a).

### Mixed pairs

For mixed pairs fix $`g`$ and use coprime $`a,b'`$ with $`x=a/N\le4/(3g)<y=b'/N`$. We need only $`y<2`$ by (6) and (7).

For the main profile $`g\ge8`$ gives $`x\le1/6`$. For the auxiliary profile $`g\ge5`$ gives $`x\le4/15`$. In either case $`3x+y<4`$, so only $`j=1`$ is possible. If $`y\ge2-x`$ then $`R\le1/y\le1/(2-x)`$. Otherwise put $`t=(2-y-x)/x`$. For $`t>2`$ the numerator vanishes. For $`0<t\le2`$ both profiles satisfy $`F(t)\ge0.4t\ge xt/(2-x)`$ by their knot values. Hence

```math
 R(x,y)\le (1-F(t))/y\le1/(2-x).
```

This is at most $`6/11<0.55`$ in the main case and $`15/26<0.58`$ in the auxiliary case. Thus it suffices to use the seven mixed rectangles $`1\le g\le7`$ for the main profile and the first four for the auxiliary profile.

For a given $`g`$, every actual pair determines unique reduced integers $`a,b'`$ and conversely the unrestricted coprime sum can only overcount. The calculations use [grids.cpp](gain55/grids.cpp). For $`9\le n\le2215`$ use coordinates $`x=211a/(200n)`$ and $`y=211b'/(200n)`$. Enumerate the mixed rectangles, discarding pairs sharing a factor two, three or five. This bounds the coprime sum since all summands are nonnegative. Terms with $`3x+y<2`$ are zero. Round kernel values upward in units of $`10^{-5}`$. The comparisons include the $`0.05/N`$ term in (20b).

For $`N\ge2100`$ use the following transport. Divide the positive integer grid into $`6`$ by $`6`$ blocks, each with indices congruent to $`1,\ldots,6`$ in both coordinates. In each block only the 24 points with $`\gcd(i,j,6)=1`$ can be coprime. Give each integer point a square of side $`1/N`$ centered at $`(i/N,j/N)`$ and divide each square into two halves. The array in *transport* assigns three half squares to each of the 24 possible points. It checks that every half square is used once and the assigned square centers are within $`1/N`$ in both coordinates. Thus every point of an assigned half square is within $`1.5/N`$ of the recipient.

Extend each nonnegative summand by zero off its own rectangle. Its coprime sum divided by $`N^2`$ is at most $`2/3`$ times the integral over the positive quadrant of its supremum within coordinate distance $`1.5/R_0`$. Indeed each recipient has area $`3/(2N^2)`$, and all these assigned sets are disjoint up to boundaries. Apply this separately at each $`g`$.

The function *continuous* in this file integrates upper bounds for the supremum on squares of side $`1/R_0`$. Enlarge each square by $`1.5/R_0`$ in both coordinates and clip to its mixed rectangle. The second coordinate starts at $`4/(3g)-1.5/R_0`$. The mesh extends at least $`1.5/R_0`$ above the upper boundaries. All coordinates have denominator $`6R_0`$.

### Bounding the kernels on rectangles

On a clipped rectangle $`[x_0,x_1]\times[y_0,y_1]`$, the top term $`F((2j+y-x)/x)`$ in (3) is largest at $`(x_0,y_1)`$. The two terms subtracted via the maximum are smallest at $`(x_1,y_1)`$ and $`(x_0,y_0)`$ respectively, using $`y\le2\le2j`$. At $`x_0=0`$ use one for the top term and zero for a lower bound on the linear term. Divide the sum of the positive parts by $`y_0`$. For a plus row omit the linear term. To bound $`K^+`$ for the low pairs, first enclose the sorted coordinates by intervals using the minima and maxima of the lower and upper endpoints. Use the global bound $`1.001`$ as a cap and on boxes touching an axis. Zero is valid when three times the larger upper endpoint plus the smaller is at most two. Round all bounds outwards.

After the factor $`2/3`$, the five mixed integrals rounded upwards in millionths are

```math
 9247,\qquad4085,\qquad1387,\qquad239,\qquad7435,
```

in the order of (20b). These suffice without the $`1/N`$ correction. This proves the lattice estimates and completes the argument. $`\square`$

## Reproduction and scope

Run the following command in the directory containing the paper.

    bash gain55/verify.sh --check

The [verification package](gain55/README.md) includes the profile tables, all 472 parameter choices and the [reference transcript](gain55/results.txt). The script compiles three programs in a temporary directory, runs the checks and compares the output with that transcript. The primary calculation uses integer and rational arithmetic, including outward enclosures for logarithms and exponentials. We tested it with GCC 13.3 and Clang 22.1 on Linux. It requires Bash, Python 3.10 or later with its standard library, and a compiler supporting signed 128-bit integers and overflow traps. OpenMP is optional.

The [additional checks](review/README.md) recompute the numerical comparisons with different implementations. The [Lean supplement](lean/README.md) proves the measure statement through eight speeds and necessary conditions for a putative counterexample of any size. The argument connecting the finite inequalities to the full theorem remains a mathematical proof for review.

The proof uses the common starting point and integer speeds. At the conjectured radius the excess allowance can approach one. The estimates above rely on a much smaller allowance, so the conjectured endpoint remains open in this argument.

## References

[1] Xiyu Hu and Yifan Jing, [Near optimal gap in the Lonely Runner Conjecture](https://arxiv.org/abs/2610.23790), arXiv 2610.23790, 2026.

[2] Ali Uyar, [An Explicit Universal Lonely Runner Gap of $`2^{-117}`$ and a Machine-Checked Proof in Lean 4](https://aliuyar.dev/math/lonely-runner-universal-gap/), 2026. [Archived materials](https://doi.org/10.5281/zenodo.24852175).

[3] Jiaxuan Ren, [Quantitative Bounds and Local Spectra for the Lonely Runner Problem](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/tree/1e0dd558a77ad718ff046ba786ff756b3c0e71a8), research report v1.1, December 2026. See [G1](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/blob/1e0dd558a77ad718ff046ba786ff756b3c0e71a8/papers/paired-gap.tex) and [G3](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/blob/1e0dd558a77ad718ff046ba786ff756b3c0e71a8/papers/large.tex).

[4] Lonely Runner project, [A two-percent gain in the Lonely Runner problem](https://github.com/manthedan/lonely-runner/blob/v0.1.1/paper/two-percent.md), version 0.1.1, 16 December 2026. [Lean sources and verification](https://github.com/manthedan/lonely-runner/tree/v0.1.1).
