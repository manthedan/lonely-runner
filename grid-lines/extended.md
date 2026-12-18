# A second line extends the packing to $`8/3`$

[Main results and proof index](README.md)

## 1. Setup and result

We strengthen the [single-line estimate](packing.md) by allowing one more line in certain lattice windows. Take $`C=8/3`$. Let $`g_i=g_{i,N}`$ be pairwise separated grid generators as in [joint independence](independence.md), and take sets $`S_i=S_{i,N}\subset[1,CN]\cap\mathbb N`$. There may be finitely or countably many grids. Suppose the limiting populations

```math
\rho_i=\lim |S_i|/N,\qquad \sum_i\rho_i\le1
```

exist and the populations are tight, meaning $`\lim_{K\to\infty}\limsup_N\sum_{i>K}|S_i|/N=0`$. One may use disjoint assignments to grids. Additional $`o(N)`$ speeds do not affect almost coverage.

**Proposition.** If the lists $`\bigcup_i g_i S_i`$ almost cover, then $`\rho_i>1/2`$ for some $`i`$.

The same conclusion holds at any smaller $`C`$ by enlargement of the bounding window. The isolation step in [the one-line argument](packing.md) applies unchanged.

We give the proof in the limiting law of any fixed number of grids. Keep the ordinary observations $`Z`$ at all principal levels. In grid $`i`$ a lattice column has real coordinates

```math
(j/N,N(g_i jt+n))
```

and original horizontal residue $`\xi=j\in\widehat{\mathbb Z}`$ at all levels. A hit has its first coordinate in $`(0,C]`$, second in $`[-1,1]`$, and $`j\in S_i`$. We require the following facts about this law.

* The ordinary observations have product Haar law. In a real basis chart the pair of original horizontal coordinates of a unimodular basis has Haar distribution conditioned to be primitive in $`\widehat{\mathbb Z}^2`$, independently of the real basis. This follows at each finite level by transitivity on primitive rows, and on all levels since $`\prod_p(1-p^{-2})>0`$.
* With Lebesgue measure times Haar probability on $`\mathbb R\times\widehat{\mathbb Z}`$, write $`F_i(x,\xi)`$ for the density of the limit of the measures assigning mass $`1/N`$ to $`(j/N,j)`$ for $`j\in S_i`$. Pass to a common subsequence for these densities and chart mark laws. The full integer mesh converges to the reference measure, so $`0\le F_i\le1`$, $`\int F_i=\rho_i`$, and $`F_i=0`$ outside $`[0,C]`$ up to null sets. At an integral chart column with real horizontal coordinate $`x>0`$ and original horizontal residue $`\xi`$, the conditional probability of selection given $`Z`$ is $`F_i(x,\xi)`$, by [the pair law](pairs.md) and its one-column input. This holds also at fixed positive multiples, with arguments $`(kx,k\xi)`$.
* Occupancy indicators on one line in each of up to three different grids are conditionally independent given $`Z`$, by [joint independence](independence.md) and [the pair law](pairs.md). We allow all horizontal marks on multiples in forming each line event. We use no conditional independence of two lines in one grid.

These laws are used on ordinary charts, permitting measurable choices of the lines from $`Z`$. All hit tests transfer to the limit by compact chart exhaustion. The real window boundary is null for each nonzero column, and on each compact chart only finitely many columns can meet the window.

## 2. At most two lines in a grid

In a single grid write $`F=F_i`$. We construct patches of lattices on which hits are possible on one primary line and at most one further line. On these patches let $`a,c`$ be the conditional probabilities given $`Z`$ of occupancy of the respective lines, putting $`c=0`$ when only one is used. We will show that for any $`\eta>0`$ the patches can be chosen so that on a positive-measure set of ordinary data of this grid

```math
a+2c\le \tfrac32\rho_i+\eta. \tag{1}
```

The patches concern only this grid, and the bound persists on observing all the other ordinary grids in the finite system.

Take a basis $`p=(x,z)`$ and $`q=(y,(zy-1)/x)`$ of determinant $`-1`$, with $`0<x<1`$, $`0<z<1`$. Write $`\xi,\upsilon`$ for their original horizontal residues. Choose $`x+Cz<2`$. For a point $`(u,w)`$ in the window $`0<u\le C,\ |w|\le1`$, its determinant against $`p`$ satisfies

```math
-2<xw-zu<1.
```

Thus a candidate is a positive multiple of $`p`$ or of the form $`q+np`$ for some integer $`n`$. In the latter case $`u=y+nx`$ must be in $`[L,C]`$ where $`L=(1-x)/z`$. If

```math
z<\frac{1-x}{C-x},
```

this interval has length less than $`x`$ or is empty. An open set of choices of $`y`$ then avoids it. We call this a one-line choice.

Restrict $`\xi`$ to even $`\nu_2(\xi)`$, a set of Haar mass $`2/3`$. Ignore the finitely many real endpoints in the following rules. Put

```math
A=\{1/6<x<1/3\},\qquad
B=\{4/9<x<2/3,\ 3\mid \xi\}.
```

Use the following sets $`T`$ of allowed positive multipliers of $`p`$.

* For $`x<1/3`$ use $`T=\{1,2\}`$.
* For $`x>1/3`$ use $`T=\{1,2,3\}`$ except that $`4`$ is also allowed when $`4/9<x<2/3`$ and $`3\nmid \xi`$.

Outside $`A,B`$ one-line choices work for these sets. Take $`z`$ slightly above $`1/3`$ for $`x<1/6`$, above $`1/4`$ for $`1/3<x<4/9`$, and above $`1/5`$ for $`4/9<x<7/12`$. For $`x>7/12`$ take $`z`$ sufficiently small, using $`5x>C`$ there and $`4x>C`$ for $`x>2/3`$. Each choice outside $`A,B`$ satisfies the strict tests above and permits only the stated multipliers.

On $`A`$ or $`B`$ we allow the second line through $`q`$. For a small positive $`\epsilon`$ use

```math
\begin{array}{c|c|c|c}
  &y&z&\text{allowed }\upsilon\\\hline
  A & 3-2x-\epsilon & \text{slightly above }1/3
  & U_A=\{(\upsilon,6)=1\}\cup\{\nu_2(\upsilon)\text{ odd}\}\\
  B & 8/3-x+\epsilon & \text{slightly above }1/4
  & U_B=U_A\cap\{3\nmid\upsilon\}.
\end{array} \tag{2}
```

Use compact subintervals in each range of $`x`$ first. For all sufficiently small $`\epsilon>0`$ and then all sufficiently small increases of $`z`$ we have

```math
2<y<C,\qquad y-x<L<y,\qquad y+x>C,\qquad x+Cz<2.
```

Indeed, at $`\epsilon=0`$ and the threshold value of $`z`$, in $`A`$ the only equality is $`y-x=L`$ and in $`B`$ it is $`y+x=C`$. The indicated signs make these strict. Also $`zy<1`$, so $`q`$ lies in the window. Exactly $`q`$ among the columns $`q+np`$ can hit. The allowed primary multiples are as above.

Write $`m=(x,\xi)`$, $`v=(y,\upsilon)`$ for horizontal data. Conditional on ordinary observations, a union bound and the single-column formula give

```math
a+2c\le \sum_{k\in T}F(km)+2\,1_{A\cup B} F(v). \tag{3}
```

## 3. Disjoint integration

Give $`m`$ the product measure on the chosen set, of total mass $`2/3`$. The primary images $`km`$ in (3) are disjoint for different $`k`$ up to null sets.

* For $`k=1,3,4`$ the real intervals are separated at one for $`k=1`$ versus $`k=3,4`$. Also $`3m`$ has horizontal residue divisible by three, whereas $`4m`$ is used only with $`3\nmid\xi`$.
* Only $`2m`$ has odd 2-adic valuation.

Each multiplication by $`k`$ sends the reference measure to its restriction to the image, since the real density $`1/k`$ cancels the compact index $`k`$. Thus the sum of the primary integrals costs at most the integral of $`F`$ over the union of their images. The second line uses no point of this union. Its real coordinate is above two, excluding $`m,2m`$. Its compact coordinate is in $`U_A`$, excluding $`3m`$ (divisible by three with even 2-adic valuation) and $`4m`$ (positive even 2-adic valuation).

We specify a measure on basis patches to justify integrating (3), including the primitivity constraint. Restrict the intervals of $`x`$ away from their endpoints by arbitrarily small amounts. In (2) choose $`\epsilon`$ uniformly in a sufficiently small interval of positive values, keeping the two images of $`y`$ in $`(7/3,8/3)`$ and $`(2,7/3)`$ respectively. Take $`z`$ from open intervals satisfying the tests, with a density. In the one-line regions choose $`(z,y)`$ with a density on the allowed open sets, for instance by using small bounded rectangles locally in $`x`$. The real basis measure is then absolutely continuous with respect to Haar measure since $`(x,z,y)`$ are smooth coordinates for bases of determinant $`-1`$ here.

Couple the horizontal residues so that $`\xi`$ keeps its prescribed distribution and on $`A,B`$ the other coordinate $`\upsilon`$ has normalized Haar distribution on $`U_A,U_B`$ respectively. We need an absolutely continuous coupling supported on primitive pairs. At every prime $`p\ge5`$, use the density relative to two Haar coordinates given by

```math
\begin{cases}
  0 &\text{both divisible by }p,\\
  p/(p-1)&\text{exactly one divisible by }p,\\
  p(p-2)/(p-1)^2&\text{neither divisible by }p.
\end{cases}
```

This has both marginals Haar, and its $`L^1`$ distance from one is $`4/p^2`$. The independent product over these primes is absolutely continuous, since the finite products are Cauchy in $`L^1`$ by telescoping and have integral one.

At two, $`\xi`$ is divisible with probability $`1/4`$ under the even valuation restriction. The probabilities for $`\upsilon`$ on $`U_A,U_B`$ are $`1/2,2/5`$ since the two sets have Haar mass $`2/3,5/9`$. Couple the divisibility indicators disjointly, then use their prescribed conditional 2-adic distributions. At three, condition on these indicators. On $`A`$, $`\xi`$ is unrestricted at three and $`\upsilon`$ is either unrestricted or a unit. In the unrestricted pair use the preceding density for $`p=3`$. On $`B`$, $`\upsilon`$ is a unit. Whenever one coordinate is required to be a unit, take the two specified marginals independently. This keeps both desired compact distributions and gives absolute continuity. In the one-line regions simply take $`\upsilon`$ a unit at two and three. Thus our basis measure is supported on primitive horizontal data and absolutely continuous relative to the ordinary observation law on charts.

For each fixed $`\epsilon`$ the second line has real slope of absolute value two on $`A`$ and one on $`B`$. The respective compact masses of $`\xi`$ are $`2/3`$ and $`2/9`$. Consequently the measure on $`v`$ with the factor two in (3) is bounded by the reference measure, since

```math
\frac{2(2/3)}{2}=\frac23=|U_A|,\qquad
  \frac{2(2/9)}{1}=\frac49\le\frac59=|U_B|.
```

This remains true after averaging in $`\epsilon`$. The integral of the right side of (3) over all these patches is therefore at most $`\int F=\rho_i`$. Exhausting the open intervals of $`x`$ makes the mass of the tested bases tend to $`2/3`$. This proves (1) on a set of positive measure. To select the lines as functions of the observation, cover the tested bases by countably many local charts, keeping one positive-measure set on which the basis choice is fixed in the chart. The upper bound in (3) involves only this grid's data.

## 4. A probability estimate

Consider any finite number of groups with two indicators $`A_i,C_i`$ per group, allowing $`C_i=0`$. Assume any two or three indicators from different groups are mutually independent when at most one is taken per group. Write $`a_i,c_i`$ for their probabilities and suppose

```math
a_i+2c_i\le \tfrac32\rho_i,\qquad
0\le\rho_i\le\tfrac12,\qquad \sum_i\rho_i\le1.
```

Then the probability that no indicator is one is at least $`1/144`$.

Indeed put $`X_i=A_i+C_i`$, $`b_i=a_i+c_i`$, $`r_i=\min(a_i,c_i)`$ and $`s=\sum b_i`$. In particular $`s\le3/2`$ and $`b_i\le3/4`$. Write

```math
Q(b)=1-e_1(b)+e_2(b)-e_3(b)
```

with $`e_j`$ the elementary symmetric functions.
We have $`\mathbb E Q(X)=Q(b)`$. Pointwise $`Q(X)`$ is at most the indicator of a complete miss, with the sole exception of exactly two positive groups both having value two. In that case the excess is one. For up to three positive entries this follows from the product formula. After three positive entries adding a further entry cannot increase $`Q`$, since $`1-e_1+e_2\ge0`$ on three or more entries at least one. The latter inequality holds at all ones and increases in each entry.

For each exceptional pair of groups their two less probable indicators must both occur. Hence the probability of a complete miss is at least

```math
Q(b)-e_2(r)
\ \ge\ Q(b)-\tfrac12\min(s/2,3/2-s)^2. \tag{4}
```

Here $`r_i\le b_i/2`$ and $`\sum r_i\le\sum c_i\le3/2-s`$.

For an upper bound $`u`$ on $`s`$ append extra entries in $`[0,3/4]`$ to $`b`$ until their total is $`u`$. This can only decrease $`Q`$, since $`1-e_1+e_2`$ is nonnegative for probabilities by the second Bonferroni inequality. On the enlarged vector we have

```math
Q=1-u+u^2/2-u^3/6+
  \sum_i b_i^2\big((u-1)/2-b_i/3\big).
```

If $`s\ge7/6`$, take $`u=3/2`$. Each summand is nonnegative, giving $`Q\ge1/16`$. The error in (4) is at most $`1/18`$.

If $`s\le7/6`$, take $`u=7/6`$. The total negative contribution is bounded in magnitude by

```math
\tfrac13\sum_i b_i^2(b_i-1/4)_+.
```

The summand is convex, so the maximum is attained by concentrating the entries at $`3/4,5/12`$ and zeros. Indeed any two interior entries can be moved at fixed sum until one reaches a boundary, without decreasing the total. Both nonzero entries then exceed $`1/4`$, giving $`Q\ge(1-3/4)(1-5/12)=7/48`$. The error in (4) is at most $`1/8`$. This proves the probability estimate.

## 5. Finishing the argument

Suppose every $`\rho_i\le1/2`$. Fix $`K`$ sufficiently large that $`2\sum_{i>K}\rho_i<1/576`$. With finitely many grids one can simply use them all. Take $`\eta>0`$ sufficiently small for these first $`K`$ grids. By continuity and compactness, the estimate $`Q(b)-e_2(r)\ge1/144`$ in §4 remains at least $`1/288`$ when the bounds $`a_i+2c_i\le(3/2)\rho_i`$ are relaxed by $`\eta`$ each.

Choose the patches (1) in these grids. The intersection of the resulting sets of ordinary observations has positive probability by product Haar. On this event apply §4 conditionally, using the primary line and possible second line in each grid. The conditional probability of missing all first $`K`$ grids is at least $`1/288`$.

For clarity take a diagonal joint limit over all finite sets of grids, retaining the observations, line marks and hit counts. Conditional on the ordinary observations of the first $`K`$ grids, the limiting raw hit count in grid $`i>K`$ has mean $`2\rho_i`$. Indeed, adjoining this one grid, the single-column formula of §1 computes its mean given the enlarged ordinary data from grid $`i`$ alone. The product law and the Haar lattice first moment give $`2\int F_i=2\rho_i`$ on averaging that grid. To see the compact factor explicitly, the intensity of columns of content $`d`$ is $`1/(\zeta(2)d^2)`$ times Lebesgue measure in the physical lattice plane. This is also the probability of content $`d`$ for two independent Haar coordinates in $`\widehat{\mathbb Z}`$. Given the content, the two coordinates divided by $`d`$ have the primitive Haar law in both descriptions. Summing over $`d`$ thus gives the full horizontal Haar law, using monotone exhaustion for the nonnegative count. Thus the conditional cost of all later grids on the chosen event is at most $`2\sum_{i>K}\rho_i`$. The limiting law has positive probability of missing every grid.

This contradicts almost coverage. For every finite truncation the limiting probability of missing that truncation is at most the upper limit of twice the omitted proportion, by the raw first moment before passage to the limit. Tightness makes these upper bounds tend to zero. This proves the proposition.

The [finite checks](check_extended.py) test the geometric ranges, the primary exclusions, the compact couplings and the probability comparisons by exact rational arithmetic. The proof is independent of these examples.
