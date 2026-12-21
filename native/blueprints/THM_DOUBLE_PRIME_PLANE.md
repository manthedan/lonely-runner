# THM_DOUBLE_PRIME_PLANE

[THM_DOUBLE_PRIME_PLANE](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_DYADIC_TIES].** Let $`p\ge5`$ be prime. Suppose $`V`$ consists of $`2p+1`$ integral rows on $`\mathbb T^2`$ generating $`\mathbb Z^2`$, none divisible by $`4`$ or $`2p`$. Then $`L(V)\ge 1/(2p)`$.

It suffices first to treat the case with at most $`p+1`$ rows in each projective direction modulo $`p`$, counting zero reductions (heavy rows) in every direction. Then $`t`$, the number of heavy rows $`pw`$, is at most $`p`$. All other rows are light. If the bound fails, write a test point as $`(y+\beta)/p`$ with $`\beta\in\mathbb F_p^2`$. Take $`y`$ with $`\|wy\|\ge1/(2p)`$ for all heavy rows. Each light row $`v`$ excludes precisely one affine line in $`\beta`$ unless $`vy=1/2\bmod1`$, called a tie, in which case it excludes none. The lines must cover the plane.

**Step 2 [uses 1].** A cover missing one projective direction but using all other directions needs at least $`2p-1`$ lines. At total degree $`\le2p-2`$ take the product of the equations in coordinates where the homogeneous parts are $`X-sY`$. Its leading homogeneous product contains

```math
(X^p-XY^{p-1})G(X,Y)
```

as its full expression with $`G`$ nonzero of degree $`\le p-2`$. The terms from $`-XY^{p-1}G`$ have both exponents below $`p`$. They survive reduction modulo $`X^p-X,Y^p-Y`$, impossible by interpolation on the whole plane. Allowing padding also shows that when a chosen singleton direction ties, the number of further deletions *short of losing the last row of each direction* cannot exceed one at $`t=0`$, and is zero at $`t=1`$ if all directions were present among the light rows. Indeed add a line in each other fully deleted direction.

**Step 3 [uses 1].** Suppose $`2\le t\le p`$ and put $`D=p+1-t<p`$. Pad to the $`p+D`$ light lines, one per row. The required $`y`$ exists since $`t`$ open strips of width $`1/p`$ cannot cover the connected torus by total measure and openness. As in Step 2 their leading product must have the form

```math
P=X^p A+Y^p B
```

with $`A,B`$ homogeneous of degree $`D`$. Each root of multiplicity $`m`$ has $`m\le D`$. At all except at most $`t`$ roots the cover also holds after deleting one copy of that direction. Indeed choose a light row $`v`$ in it nonparallel over the reals to all $`w`$ and take $`vy=1/2`$ modulo one. On any component circle the heavy tests have the same measure argument. Unavailable directions are represented by light rows parallel to a heavy one and each heavy real line accounts for at most one light direction.

**Step 4 [uses 3].** In the chart $`Y=1`$ at a root $`s`$ the polynomial $`sA+B`$ vanishes to order at least $`m`$. At each deletable root both $`A,B`$ vanish there, since the leading form after deletion has the same decomposition at degree $`D-1`$ and its multiplication back gives the unique decomposition of $`P`$. Thus $`A'B-AB'`$ vanishes to order at least $`m-1`$, improved to $`m`$ at each deletable root. The reversed chart at infinity gives the same bounds since these Wronskians transform up to sign with degree $`2D-2`$. The total required order is at least $`p+D-t>2D-2`$. Therefore $`A,B`$ are proportional since for nonzero terms the relatively prime polynomials of their reduced ratio each divide their own derivative, at degrees below $`p`$. This forces a factor of multiplicity at least $`p`$, impossible.

**Step 5 [uses 1,2].** For $`t=0,1`$ all $`p+1`$ light directions occur. At $`y=\xi/2`$, $`\xi\in\mathbb F_2^2`$, take any $`\xi`$ if $`t=0`$ and require $`w\xi=1`$ if $`t=1`$, possible by $`2p\nmid pw`$. All nontied lines then pass through a common point, since the affine intercepts are given by the same rational shift. Hence each direction has a nontied row for each permitted $`\xi`$. In particular every singleton is even (its two components are even). There is at least one singleton. A direction with only odd rows includes all three nonzero parity vectors for $`t=0`$, and at $`t=1`$ both nonzero vectors other than the parity of $`w`$.

**Step 6 [uses 5].** Fix a singleton $`2f`$ and put $`\alpha=f\bmod2\ne0`$. Take $`y=u/4`$ with $`\delta=u\bmod2`$ one of the two bits satisfying $`\alpha\delta=1`$, and with either choice of each higher bit. This singleton ties. For $`t=1`$ choose any repeated direction (there is one). If it contains an even row $`2g`$, choose $`\delta`$ with $`g\delta=1`$ as well. If needed choose the higher bits so $`wy\not\equiv0`$, which clears the heavy test. If it is all odd, pick in it a parity vector distinct from both $`w\bmod2`$ and $`\alpha`$, possible by Step 5. Take $`\delta`$ its nonzero perpendicular, so $`w\delta=1`$, then choose the higher bits to tie that row. In either case a further tie in a repeated direction contradicts Step 2.

**Step 7 [uses 2,5–6].** Henceforth $`t=0`$. Let $`r`$ count repeated directions. In the random Step 6 test with $`\delta`$ and the two higher bits uniform, each repeated direction has a tie with probability at least $`1/2`$. For an even row this follows from its nonzero half parity. Otherwise at every $`\delta`$ one parity is perpendicular, and a row of that parity ties in half the lifts. At most one repeated direction can have any tie by Step 2. Thus $`1\le r\le2`$.

For $`y=u/d`$ with $`d=4,8`$, in coordinates $`z=d\beta+u`$ over $`\mathbb F_p`$ the excluded line is

```math
vz=[vu]_d,
```

where the brackets denote the integer representative strictly between $`-d/2`$ and $`d/2`$, undefined at ties. Thus at $`d=4`$ only rows odd on $`\delta`$ give nonzero right sides. If any singleton ties, the $`p-1`$ nonzero points on its missing line through zero must be covered by these rows. In particular at least $`p-1`$ rows are odd on $`\delta`$.

**Step 8 [uses 7].** Suppose singleton half parities vary. Then every nonzero $`\delta`$ has a tied singleton. For $`r=2`$ take uniform nonzero $`\delta`$ and uniform higher bits. Each repeated direction with an even row has a tie with probability at least $`2/3`$, so both must be all odd and each tie probability exactly $`1/2`$. Within either direction, rows of any one parity must tie simultaneously whenever any does, by equality at their perpendicular $`\delta`$. Each direction has size at least three by Step 5, so two ties there are impossible by Step 2. Hence both have size three, incompatible with their total $`p+2`$.

For $`r=1`$ there are at most $`p+1`$ odd rows, all in this direction. Summing Step 7 over the three $`\delta`$ gives $`3(p-1)\le2(p+1)`$, hence $`p=5`$ with equality. The six odd rows are two per parity. Write them modulo $`p`$ as $`c_i v`$ in the common direction. At each $`\delta`$ the four active intercepts $`[v_i u]_4/c_i`$ must cover all four nonzero residues, to hit the nonzero points on a missing line. Adding twice a higher-bit vector can independently negate the intercepts for either active parity group. Thus each group's two intercepts form an opposite pair and the groups use different absolute classes of $`c_i`$ (classes modulo sign). Any two groups are active together somewhere, requiring three distinct classes when only two exist.

**Step 9 [uses 6–8].** Now all singletons have the same half parity $`\alpha`$. Both Step 6 choices of $`\delta`$ tie them all. A covering by at most two directions requires an entire parallel class of $`p`$ lines since omitted lines from two different directions intersect. For $`r=2`$ the two sizes sum to $`p+2`$ and are each at least two. Any size-$`p`$ class can be made to have a tie by Step 7, impossible.

Thus $`r=1`$ and the remaining $`p+1`$ rows form one direction. For either $`\delta`$, if an even row ties then no odd row can be perpendicular to $`\delta`$ modulo two. Otherwise a higher-bit lift makes two ties. But an integral evaluation is needed to cover the zero intercept, so in this case another even row is required. Each even row ties for at least one of the two choices, and there cannot be two ties. Consequently if any even row occurs here, there are exactly two with complementary tie choices, forcing every odd row to have parity $`\alpha`$. This contradicts generation modulo two.

**Step 10 [uses 9].** Thus the $`p+1`$ rows are all odd. Call their parity groups $`A,B,C`$ with $`A`$ of parity $`\alpha`$. In each Step 6 test exactly one of $`B,C`$ is perpendicular to $`\delta`$. This group must give at least one integral evaluation, and at most one tie, for every lift. The two counts interchange under a suitable lift change. Thus it has size two, with one tie and one integral evaluation. The active groups $`A,B`$ or $`A,C`$ must supply all $`p-1`$ nonzero intercepts.

As in Step 8 write the rows modulo $`p`$ as $`c_i v`$. Independent sign changes show that each active group uses complete opposite pairs of intercepts. Thus $`B,C`$ use the same single absolute class $`b`$ of $`c_i^{-1}`$, and $`A`$ uses every other class twice.

**Step 11 [uses 10].** For $`p\ge7`$ use $`d=8`$. Choose $`u`$ with nonzero parity perpendicular to $`\alpha`$ and $`fu=2\bmod4`$ for one singleton $`2f`$, tying that singleton. Each row in $`A`$ now gives intercept zero, no line, or a signed value $`2/c_i`$. Each row of $`B,C`$ gives an intercept in $`\{\pm b,\pm3b\}`$. Hence $`2b`$ is missing since $`p\ge7`$. The at most $`p-1`$ other singleton lines cannot cover this missing line.

For $`p=5`$ orient the two rows in $`A`$ so their scalars $`c_i`$ agree. They give opposite intercepts in both Step 6 tests. Their sum therefore vanishes modulo four when evaluated on two independent parity lifts, so it is zero modulo four as a vector. Take $`d=4`$ with $`u`$ nonzero modulo two perpendicular to $`\alpha`$ and higher bits tying both rows. The four other odd rows have nonzero intercepts, and all singleton lines pass through zero. The zero intercept of the repeated direction is missing and its nonzero points uncovered. This completes the capped case of Step 1.

**Step 12 [uses 1–11, THM_VOLUME_ANCHOR].** Let $`T`$ be any positive-dimensional connected subtorus of codimension at most $`2p-1`$, with no zero coordinate. Assume no coordinate is divisible by $`4`$ or $`2p`$ in its character lattice. Then $`L(T)\ge1/(2p)`$. This includes Step 1 without the cap. For a plane as there with no heavy rows, denominator $`8p`$ suffices by Steps 5–11, since if the cap fails a missing direction already gives a witness at denominator $`p`$.

Otherwise at $`p<a<1/(2L)`$ maximize $`|F|-a\,\operatorname{rank}F`$ over row sublists. On any component of any attainable $`F`$-fiber every remaining sublist has size at most $`a`$ times its restricted rank by maximality. Thus the [volume lemma](../../archive/legacy/torus-lines/volume.md#appendix-a-a-lower-bound-on-the-measure-of-avoidance) with arc widths just above $`2L`$ clears all remaining rows beyond $`L`$. Hence $`F`$ is nonempty with clearance exactly $`L`$. In rank one the multipliers of a primitive row avoid multiples of four and clear at phase $`1/4`$. From $`a s\le|F|\le s+2p-1`$ we therefore get rank $`s=2`$, size $`2p+1`$.

Take coordinates in a basis of the row lattice of $`F`$. Divisibility there would imply the same divisibility originally. By Steps 1–11 some projective direction modulo $`p`$ contains at least $`p+2`$ and at most $`2p`$ rows, counting zeros. These alone have clearance $`L`$, since at any better point at most $`p-1`$ other rows spoil at most one each of the $`p`$ orthogonal digit lifts fixing this class. Apply the same maximization within the class. Now rank two is impossible by size, proving the result.


**Step 13 [uses 7–11].** Already on the capped plane with $`t=0`$ the denominator $`8p`$ in those steps cannot be replaced by $`4p`$, for any prime $`p\ge7`$. Prescribe rows independently modulo four and $`p`$. In every direction except $`(1,0)`$ take one singleton congruent to $`(2,0)`$ modulo four. For two of them take actual rows $`(2,4),(2,8)`$. Put in the remaining direction the following rows, listed as (residue modulo four, first entry modulo $`p`$), all second entries zero modulo $`p`$:

```math
((0,1),1),\ ((2,1),1),\ ((1,1),1),\ ((3,1),1),
  \qquad ((\pm1,2c),c),\quad 2\le c\le(p-1)/2.
```

These generate since one minor is eight and another odd. For $`d=4`$ the singleton lines are all through zero when $`u_1`$ is even. Then one remaining line also passes through zero. For $`u`$ even this follows from the three parity groups, and if $`u_2`$ is odd take $`c=2`$ or $`3`$ to get $`[v_i u]_4=0`$. Thus all directions occur through zero. If $`u_1`$ is odd, the first four listed rows give intercepts zero and $`\pm1`$ plus one tie, and each later pair gives $`\pm1/c`$. This covers by parallel lines. The exact [verify_double_prime_plane](../oracle.py) tests both grids.

The replay also tests Steps 3–4 at five and seven after sending three largest multiplicities to zero, one and infinity. There are at least three occupied directions since $`p+D>2D`$, and projective changes permit any such triple. Among 1,439 normalized patterns 722 pass the leading-form test, accounting for 3,554 failures after a one-line deletion.
