# Rows at a threshold

[Main results and proof index](../../README.md)

Use the reductions and notation of [the statements](README.md). Put $`p=3k+1`$. For $`g\in G_0`$ let $`f(g)`$ be the density of $`A`$ in its fiber under $`G\to G_0`$. Then $`f(-g)=f(g)`$. For a label $`x\in H`$, use the row

```math
B_x(t)=\{g\in G_0:g\text{ lies above }x,\ f(g)>t\},\qquad 0\le t<1.
```

Write $`r(x,t)=|B_x(t)|`$. Unless otherwise indicated, statistics of rows refer to uniform independent $`x,t`$. Thus $`\mathbb E r=p\mu A\ge k+1/3`$ up to a term tending to zero in the sequential theorem. When needed, use coordinates in $`\mathbf F_p`$ on a row, using the same generator on every row, with the standard product coordinates at a simple prime. In particular $`B_x(0)`$ is the support in the whole row.

Call $`x,y`$ partners if $`\gcd(x,y,|H|)=1`$. At labels $`x+y+z=0`$ with $`x,y`$ partners, call a zero-sum in $`G_0`$ above these labels forbidden if its inputs are primitive. This excludes only the triple of zero vertical coordinates at a simple prime. At a repeated prime even this exception is absent.

## 1. Rank bounds

If the three rows at a partner triple each have designated subsets of their supports, and these subsets contain a forbidden zero-sum, let $`u,v,w`$ be the respective minimum densities on the subsets. Then

```math
L_{13}(u)+L_{13}(v)+L_{13}(w)\le1,\qquad
L_Q(s)=\min(Qs-1,(Qs-1)/(Q-1)). \tag{1}
```

Indeed the three fibers of the forbidden triple, identified with translates of the subgroup $`P`$, cannot give the prescribed sum. All lifts of the two inputs would still be primitive in $`G`$. Translate one fiber to absorb the carry, then use [rank averaging without exceptions](../../../coprime-sparse-seven/rank.md#1-stronger-rank-averaging-without-exceptions) over the $`p`$-digits of $`P`$. Monotonicity gives (1).

Apply this first to the [rank profile](../profile.md). Use the same numbers

```math
x_i=\Pr(r\ge i+1),\qquad 0\le i<p,\qquad x_p=0.
```

Each is the mean over labels of the $`i+1`$-st highest fiber density, including zeros. For nonnegative indices $`i+j+l\ge p`$ use the top $`i+1,j+1,l+1`$ columns of the respective rows at any partner triple. If one of the indicated densities vanishes, (1) already holds. Otherwise the three subsets contain a forbidden triple by the size argument of the profile proof, since their sizes sum to at least $`p+3`$. Thus (1) holds pointwise on partner triples for the three functions on $`H`$. They are nested and even in the label. One can now average over $`H`$ exactly as in §2 of the profile proof, beginning with (1) in place of the binary row test.

Also $`\chi`$ factors through $`G_0`$ and is nontrivial on its subgroup of order $`p`$. The Fourier coefficient in the hypothesis equals that of $`f`$ on $`G_0`$. Integrating over $`t`$ and using the triangle inequality gives exactly the same upper bound by $`F_p`$ in (3) of that proof. Thus

```math
E=\mathbb E(r-k)_+<
\begin{cases}
  1.12 & p=13,\\
  1.43 & p\ge19.
\end{cases}
```

## 2. Complementary thresholds and the excess estimate

Fix a label $`x`$ and a marker $`M\subseteq B_x(0)`$. On any partner triple with first label $`x`$, the rows

```math
M,\quad B_y(t),\quad B_z(1-t),\qquad 0<t<1,
```

give no forbidden zero-sum. Otherwise a fixed lift in $`A`$ of the marker entry would pair the two other fibers by reflection and translation, and the two densities sum to more than one. The same property holds for any two thresholds whose sum is at least one.

In particular translation by a label on its partners can now be used with the transformation

```math
(y,t)\longmapsto(y+x,1-t).
```

This preserves the distribution on partners and has finite cycles. The adjacent pair tests are precisely the same, using $`B_{-y}(t)=-B_y(t)`$. Arbitrary trimming can be done consistently at each state of the cycle. Consequently [the marker estimates](../marker.md) through §4 give

```math
T_1=\mathbb E(r-k-1)_+<10^{-5}. \tag{2}
```

For clarity, the conditional probabilities and expectations in the iteration are over both $`y,t`$, conditioning only on the label modulo seven. For any tested excess at $`x`$ and any threshold, its entries can serve as the fixed marker. The resulting upper bound on the partner fraction therefore bounds the probability of that excess by the same label tail. For the comparison at the two labels $`x,-x`$ in the proof of (4) there, use a common uniform threshold on those opposite rows, opposite trimmings, and the complementary threshold on both output rows. This gives the same equality restriction and mean inequality.

## 3. Orientation

Let $`Y`$ denote the event $`r\ge k+1`$, and $`D=\mathbb E(k-r)_+`$, so

```math
\Pr(Y)\ge1/3+D-T_1.
```

At a simple prime a corner means a row of size $`k+1`$ which is a progression starting at zero. At a repeated prime there are no corners for the following calculation. For each opposite pair of corner directions choose one of the two signs to discard as in [the orientation proof](../orientation.md#1-choosing-signs). Write $`X`$ for the event $`Y`$ after this deletion.

At a fixed label these two events are initial intervals of thresholds, since at size exactly $`k+1`$ the row is fixed until its size changes. Write $`X(x),Y(x)`$ for the lengths of the two intervals. Then

```math
X(x)\le Y(x)=Y(-x)\le X(x)+X(-x).
```

Moreover on partner differences, $`X(x),X(y),Y(x-y)`$ satisfy (1). If all three values are positive take the last qualifying row for each event. The minimum densities on them are exactly the three values. A difference avoiding forbidden triples would require three sizes exactly $`k+1`$ and opposite corners at the two inputs, impossible by the sign choice. This is [the equality statement for the row size bound](../marker.md#1-partner-cycles).

Thus the folded rank estimates in [the orientation proof](../orientation.md#1-choosing-signs) and [the small-prime geometry](../small/geometry.md#1-difference-ranks) apply to the means of these functions. In particular

```math
D<.244,\quad 3\Pr(Y)-\Pr(\text{corner})\le15/13.
```

For the second estimate, if either mean is below $`1/5`$ then $`\mathbb E X<1/5`$ and $`\mathbb E Y<2/5`$. Otherwise use (1) of the geometric estimate, noting the equal total weights of opposite corner directions. At a repeated prime this gives

```math
\Pr(Y)\le5/13,\qquad D<.0513. \tag{3}
```

At a simple prime let $`Z_0`$ be the original mean density in the zero column. The functions $`f(i,x), f(i,y), f(0,x-y)`$ at any $`i\ne0`$ satisfy (1) on partner differences by the same fiber argument. Hence the bound on $`Z_0`$ in (2) of the geometric estimate, and the further column bounds at thirteen, apply unchanged to the means of the columns. The latter bounds actually hold as soon as $`Z_0\ge1/5`$, by the same rank estimate.

## 4. Geometry and the common direction

Apply [§2 of the orientation proof](../orientation.md#2-most-large-rows-have-a-common-difference) with rows at uniform threshold. Explicitly, if $`r(x,t)=k+1`$ and

```math
\gamma_x=\sum_{q\mid\gcd(x,|H|)}1/q<\Pr(Y)-2D
```

over primes, choose a uniform pair $`y,u`$ making $`B_y(u)`$ of size at least $`k+1`$ and both output rows $`B_{x\pm y}(1-u)`$ of size at least $`k`$ at partners. The same sum and difference size bounds give a progression, using [§5 of the marker proof](../marker.md#5-finding-a-progression) from the two-set calculation onwards. Its preliminary existence argument for binary sets is unnecessary.

The progression mass and common direction bounds now hold as stated. In comparing two directions, the marker is a fixed progression and the other two rows are again taken at complementary thresholds. In particular the family $`J`$ of progression rows of size $`k+1`$ of the common direction satisfies

```math
\Pr(J)>.174+D,\qquad \Pr(J)>.25+D/2.
```

If $`D\le.10`$ we have the stronger $`\Pr(J)>.329+D`$. Choose the common direction as step one.

Every subsequent arc estimate obtained by using a fixed marker extends to support markers. Here are the specific forms needed.

* At $`p\ge31`$, every row at any threshold satisfying [the size and arithmetic requirements](../orientation.md#3-arcs-at-a-typical-label) has span at most $`k+2`$, and at most $`k+1`$ when $`\gamma_x\le.17`$. Use the current row as marker and the two other rows at complementary thresholds.
* For a repeated prime, if $`\gamma_x<.23`$, every row with at least $`k`$ entries has span at most $`k`$. Indeed some partner row at a threshold is in $`J`$ with complementary output size at least $`k`$, by $`\Pr(J)-D>.329`$. The sumset with $`[0,k]`$ has size at most $`p-k=2k+1`$, giving the claim by the same gap argument.
* For a simple thirteen or nineteen, over every $`\gamma_x<.295`$ the entire support $`B_x(0)`$ lies in an interval of span at most $`k`$. Apply [the geometric proof](../small/geometry.md#2-geometry) with the transformation in §2 above. In the cycle arguments one may always fix the marker in the support, use the trimmings on individual threshold rows, and charge the mean cost using (2). All progression and cardinality counts refer to the uniform threshold. In particular when the proof excludes a bad marker at an admissible label the exclusion holds on its full support.

These statements, including (2)–(3), are used on the original uniform distribution of thresholds. The next step changes this distribution only for constructing the character and its first angular estimates.
