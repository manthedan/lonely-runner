# Three fixed positions inside a cell

[Main results and proof index](README.md)

Fix $`A\ge1`$ and use points in $`[-Y^A,Y^A]^2\cap\mathbb Z^2`$, with $`Y\to\infty`$. As in [the concentration theorem](README.md), inequalities $`\lesssim`$ allow factors $`Y^{o(1)}`$. Let $`P`$ have size $`\lesssim Y`$. Suppose there are $`\gtrsim Y^2`$ ordered six-tuples of distinct points of $`P`$ on straight lines. The ordering follows one orientation of each line, and tuples on the same line use disjoint points. In particular, for each two positions any pair of points determines at most one tuple.

**Claim.** There are three positions and fixed positive integers $`t<s`$ such that $`\gtrsim Y^2`$ tuples read

```math
x,\quad x+t j,\quad x+s j
```

there, with $`j`$ the oriented primitive integer direction of that tuple.

## 1. Frequent steps

Write $`t(x,z)`$ for the step of [the sampling lemma](interpolate.md). It gives exactly the absolute coefficient of the primitive direction in $`z-x`$. Fix a small constant $`0<\eta<1/10`$ and call the ordered pair $`(x,z)`$ rare if the number of points $`z'\ne x`$ in $`P`$ with $`t(x,z')=t(x,z)`$ is less than $`Y^{1-\eta}`$. At $`x`$ there are $`\lesssim Y^\eta`$ steps occurring on nonrare pairs.

For each step $`t`$ let $`n_t`$ count the points listing it in this sense. We have $`\sum n_t\lesssim Y^{1+\eta}`$. On any two prescribed positions, pairs nonrare in both orders and having $`n_t<Y^{1-2\eta}`$ contribute at most

```math
\sum_{n_t<Y^{1-2\eta}} n_t^2
  \lesssim Y^{2-\eta}
```

tuples. Discard all such tuples over all position pairs. There remain only $`\lesssim Y^{3\eta}`$ possibilities for steps of pairs nonrare in both orders.

Let $`h=h(A,\eta)`$ and $`d=d(A,\eta)`$ bound the sample size and degree in the sampling lemma. Choose a constant $`\zeta>0`$ with $`\zeta<\eta/4`$, small enough in terms of these parameters as specified below. Call $`x`$ exceptional if at least $`Y^{1-\zeta}`$ points give rare pairs starting at $`x`$. Discard all tuples with a rare pair starting at a nonexceptional point, at cost $`\lesssim Y^{2-\zeta}`$.

If at least half of the surviving tuples have three nonexceptional positions, fix the positions in order and pigeonhole the two steps from the first point to the other two. This gives the required configuration on $`\gtrsim Y^{2-6\eta}`$ tuples.

## 2. Four exceptional positions

In the other case fix four positions, exceptional on $`\gtrsim Y^2`$ tuples. For any exceptional point $`x`$ the uniform law on its rare neighbors puts probability at most $`Y^{-\eta+\zeta}`$ on each step. Take a separate random sample of $`h`$ uniform points from $`P`$ for each of the four positions. By the [sampling lemma](interpolate.md) a given tuple has probability $`\gtrsim Y^{-4h\zeta}`$ that all four points lie on the respective output curves. These four samples are independent. Thus one choice gives at least $`\gtrsim Y^{2-4h\zeta}`$ such tuples, all on four specified curves of degrees at most $`d`$. Pigeonhole an irreducible component $`\Gamma_i`$ at each position. No constant nonzero polynomial can arise on a used position.

Discard tuples on lines contained in one of those components. There are at most four such lines and they carry $`O(|P|)`$ tuples. Every other line contains at most $`d`$ of the retained points at any prescribed position by restricting its polynomial to that line. Thus there are $`\gtrsim Y^{2-4h\zeta}`$ distinct lines. No two of the four components are identical straight lines, since the two distinct points on that component would force a discarded line.

We use [Elekes and Szabó, *On Triple Lines and Cubic Curves*, Theorem 4.1](https://arxiv.org/pdf/1302.5777#page=13). For three irreducible real plane curves of bounded degree, allowing repetition except for lines, take at most $`n`$ points per curve. If at least $`n^{2-\nu}`$ distinct lines meet the three sets in three distinct points, the union of the curves is cubic. Here one can take a fixed $`\nu=\nu(d)>0`$ by setting the constant in that theorem to one. Use $`n=|P|`$ and $`4h\zeta<\min(\nu/2,1/4)`$, which works for every three of our four positions.

Consequently all four components are distinct straight lines. To see this, one component can occur at most as often as its degree by restriction to a retained line. A cubic component could coexist with no other component, and cannot supply four intersections. A quadratic component could coexist only with a single straight line, so again there would be at most three intersections. Components of larger degree are excluded. This argument uses only the degree bound on each three-component union.

## 3. Integer points on four lines

All four lines are parallel. Indeed each contains at least two points of $`P`$, since a single fixed point at a position gives at most $`|P|`$ tuples by pairing it with another position. Thus every line has integer coefficients of polynomial size. Suppose two are nonparallel, with intersection $`O`$ and integer primitive directions $`u,v`$. In affine coordinates with origin $`O`$ and basis $`u,v`$, multiply both coordinates by a common polynomially bounded positive integer so all points of $`P`$ have integer coordinates of polynomial size. Such a multiplier exists by Cramer's rule.

Take any third line. For a fixed point $`(a,b)`$ of it off the first two lines, collinearity with $`(m,0)`$ and $`(0,n)`$ forces

```math
(m-a)(n-b)=ab.
```

There are subpower many choices by the divisor bound on the nonzero integer $`ab`$. At most two points of the third line lie on the first two lines and fixing any one costs at most $`|P|`$ tuples. This yields at most $`\lesssim Y`$ tuples in all, a contradiction.

For distinct parallel lines, the step of any pair across them divides the nonzero difference of their integer intercepts $`\det(u,p)`$ with common primitive direction $`u`$. That difference is polynomially bounded. Therefore the two steps from the first of any three of the four positions admit only subpower many possibilities. Pigeonholing retains $`\gtrsim Y^{2-4h\zeta}`$ tuples with two fixed steps.

In both cases the loss in the exponent can be made arbitrarily small. First choose $`\eta`$ sufficiently small, then choose $`\zeta`$ after $`h,d,\nu`$, also requiring $`4h\zeta<\eta`$. For a sequence of instances take these parameters to zero sufficiently slowly. Equivalently, a fixed power saving in the size of every common-position family along any subsequence contradicts one of the two bounds. This proves the claim.

## 4. The two endpoint sets

For the retained pairs put $`y=x+tj`$. Then $`(t-s)x+sy`$ takes at most $`|P|`$ values, being $`t`$ times the third selected point. Use [the walk count for dense pairs](../slope-kakeya/adjacent.md#3-two-sets-with-small-difference-sets) with $`X^2=Y`$ to choose two subsets $`A_1,B_1`$ of $`P`$ of sizes $`\asymp Y`$ retaining $`\gtrsim Y^2`$ pairs and satisfying

```math
|A_1-A_1|,\ |B_1-B_1|,\ |A_1+cB_1|\lesssim Y,
  \qquad c=s/(t-s).
```

The bound on $`s`$ is polynomial by the integer box. We take both sets inside one common residue class modulo $`t`$ in the two coordinates, as in that argument.

Suppose all directions in use satisfy $`J\le |j|<2J`$ for a common $`J`$. Tile by squares of side $`2tJ`$. Retain the first point in one square and the second in it or its neighbors, keeping $`\gtrsim Y^2`$ pairs. Indeed each second point has at most nine possible first squares. Thus first squares with fewer than a sufficiently small subpower fraction of $`Y`$ first points contribute negligibly, and only subpower many other first squares exist. The retained sets have combined diameter $`O(tJ)`$.

These are the two sets denoted by $`A,B`$ in [the additional-point argument](meso.md). Passing to the subsets preserved every line used by a retained pair, so the extra points on it in the surrounding cell remain available.
