# A scalar parity classification and the diagonal case

[Results and proof index](README.md)

## 1. The two patterns

**Scalar parity theorem.** For all sufficiently large odd primes $`p`$, let $`a_i,b_i,c_i\in\mathbb F_p^\times`$ for $`1\le i\le p`$. Suppose that for every nonempty subset of positions, the sums in the three coordinates vanish in either zero or two coordinates. Then, after independent nonzero scalings of the three coordinates and permutations of coordinates and positions, the columns consist of

- $`p-t`$ copies of $`(1,1,1)`$, and
- $`t`$ distinct permutations of $`(1,1/2,1/2)`$,

where $`t=2`$ or $`3`$. Conversely, both patterns satisfy the condition.

Here $`1/2`$ denotes the inverse of two in the field. We write $`a(T)`$ for the sum on a set $`T`$ of positions and similarly for other lists. To prove necessity, assume counterexamples along primes tending to infinity. We take subsequences whenever needed.

The proof first finds one coordinate constant on all but $`o(p)`$ positions. The parity condition then forces a common triple on almost all positions. Doubling the exceptional entries allows small signed integer representatives, where a second parity calculation leaves exactly the two patterns.

In [§6](#6-the-diagonal-application) we use the classification to prove the cofactor-two zero-sum theorem when the projection contains $`p-1`$ copies of each basis vector and the sum of the three basis vectors. The [full-stock theorem](full-stocks.md) removes the latter hypothesis by a separate argument.

## 2. Three facts about one list

We use Cauchy–Davenport in $`\mathbb F_p`$. For nonempty sets $`A,B`$,

```math
|A+B|\ge\min(p,|A|+|B|-1).
```

For completeness, if $`|A|+|B|>p`$ then $`A`$ intersects every translate of $`-B`$. Otherwise set $`m=|A|-1`$, $`n=|B|-1`$. If $`A+B`$ lies in a set $`C`$ of size $`m+n`$, the polynomial $`\prod_{c\in C}(X+Y-c)`$ vanishes on the grid $`A\times B`$. Yet its coefficient of $`X^mY^n`$ is $`\binom{m+n}m\ne0`$ in the field. Reducing by the monic vanishing polynomials of $`A`$ and $`B`$ in their respective variables preserves this coefficient since every reduction lowers total degree. The remainder of separate degrees at most $`m,n`$ vanishes on the grid and is identically zero, a contradiction.

In particular $`m`$ nonzero terms have at least $`\min(p,m+1)`$ subset sums including zero, by adding the two-point sets one at a time. Any $`p`$ terms have a nonempty zero sum by comparing the $`p+1`$ partial sums including zero.

### A nearly full zero-sum-free list

A zero-sum-free list of $`p-o(p)`$ terms has $`p-o(p)`$ copies of one nonzero element. Indeed, two unequal terms have four subset sums since they cannot be opposites. For a maximal collection of $`k`$ disjoint unequal pairs, omit one term, retaining at least $`k-1`$ pairs. The subset sums on the remaining $`m`$ terms miss the negative of the omitted term. Applying Cauchy–Davenport to the pairs and the leftover singletons gives at least $`\min(p,1+m+k-1)`$ sums. Thus $`k=o(p)`$ and the unmatched terms all agree.

### Avoiding short zero sums forces repetition

Fix $`\rho,\delta>0`$. A list of between $`\rho p`$ and $`p`$ terms with no nonempty zero sum of length at most $`\delta p`$ has some element of multiplicity at least $`c(\rho,\delta)p`$ for a positive constant and all large $`p`$.

Suppose instead that the maximum multiplicity is $`o(p)`$. As long as at least $`\rho p/2`$ terms remain, the number $`u`$ of distinct available values has a lower bound $`u_{\min}\to\infty`$. No term is zero. Start with the subset-sum set $`Y=\{0\}`$ and select terms until $`|Y|\ge p/4`$. At a step with $`z=|Y|<p/4`$, take $`A`$ to be the current support together with zero and put $`k=\lceil 2z/u\rceil`$. The sum of $`k`$ copies of $`A`$ contains at least $`2z`$ distinct values. Some such translation $`w`$ satisfies $`|Y\cap(Y+w)|\le z/2`$, since the sum of the intersection sizes over all translations is $`z^2`$.

The loss $`|(Y+w)\setminus Y|`$ is subadditive in $`w`$, as half the symmetric-difference distance between translates. Hence one available nonzero term in a representation of $`w`$ enlarges $`Y`$ by at least $`z/(2k)`$, which is at least a fixed positive multiple of $`\min(z,u)`$. Only this one term is used. Repeated copies of the support served to locate a translation. Geometric growth up to $`u_{\min}`$ and then additive growth give $`O(\log p+p/u_{\min})=o(p)`$ selections. This bound also ensures the reserve of $`\rho p/2`$ terms persists.

Build five such sets on disjoint positions and retain one further term. The five sets sum to the entire field by Cauchy–Davenport for large $`p`$. Thus the extra term can be canceled by a subset of the selected terms, a nonempty zero sum of length $`o(p)`$. This is a contradiction.

### Fixed integer representatives after scaling

For lists of length $`p`$ with the same prohibition on short zeros, we can pass to a subsequence and scale so the frequencies at fixed positive integer values, divided by $`p`$, have limits summing to one.

Order the values by decreasing multiplicity, with absent values counted as zero frequencies. Take a diagonal subsequence on which each ranked frequency divided by $`p`$ converges. If these limits summed to less than one, deleting any fixed number of leading values would leave at least $`\rho p`$ terms for a common $`\rho>0`$. The preceding fact gives the next value a uniform positive limiting frequency, impossible for infinitely many ranks.

Scale the first value to one and let its limiting frequency be $`\alpha>0`$. Fix $`0<\epsilon<\min(\alpha,\delta)/8`$ and an integer $`H>2/\epsilon`$. For any other rank of positive limiting frequency $`\gamma`$, write $`x`$ for its current field value. By pigeonholing $`0,x,\ldots,Hx`$ in equal subintervals of the residue circle, some $`1\le h\le H`$ has

```math
0<\|hx\|_p\le p/H,
```

where the norm is distance to $`p\mathbb Z`$. Its signed representative $`r`$ is positive, since a negative one could be canceled with copies of one. Fix $`0<\beta<\min(\gamma,\delta)/4`$. For $`1\le j\le\lfloor\beta p/h\rfloor`$ the residues $`jr`$ avoid the last $`\lfloor2\epsilon p\rfloor`$ positive residues before zero, again by completion with ones. The step $`r<\epsilon p`$ cannot cross that gap. Hence $`\lfloor\beta p/h\rfloor r<p`$, so $`r`$ is bounded in terms of $`\beta,H`$.

The common factor $`\operatorname{lcm}(1,\ldots,H)`$ now scales every such rank to a bounded positive integer, with the bound allowed to depend on the rank. This factor is independent of how many ranks we retain. Extracting fixed values diagonally proves the assertion.

## 3. One nearly constant coordinate

The three total sums are nonzero. Otherwise exactly two vanish, say those of $`a,b`$. A nonempty $`c`$-zero subset exists by partial sums and is proper since the $`c`$ total is nonzero. It vanishes in exactly one of $`a,b`$. Its nonempty complement then vanishes in just that coordinate, impossible.

Suppose a nonempty subset $`Q`$ of size $`o(p)`$ is a zero in one coordinate. It vanishes in exactly two, say $`a,b`$. The remaining $`c`$ list outside $`Q`$ is zero-sum-free. Indeed any nonempty $`c`$-zero subset there vanishes in exactly one further coordinate, and adjoining $`Q`$ would leave only that coordinate zero. The first fact of §2 gives a nearly constant coordinate.

Otherwise, after passing to a subsequence, some fixed $`\delta>0`$ excludes nonempty zeros of length at most $`\delta p`$ in each list. Apply the last fact of §2 separately to the three lists, then take joint limiting frequencies $`\mu_v`$ for all fixed positive integer triples $`v=(a_v,b_v,c_v)`$. They sum to one since finite sets of values capture arbitrarily large fractions of each marginal. Call $`v`$ occupied when $`\mu_v>0`$.

If all $`a_v`$ on occupied triples agree, the desired concentration follows. Otherwise divide their common gcd out of the first coordinate, scaling by its inverse modulo $`p`$ for all large $`p`$. Now $`\gcd_v a_v=1`$ and $`\sum_v\mu_v a_v>1`$. Choose finitely many occupied triples with gcd one in this coordinate and weighted sum above one. Further occupied triples may be added. The hyperplane

```math
\sum_v a_v t_v=1,\qquad 0<t_v<\mu_v
```

has a nonempty relatively open piece on this finite list. Every point of it is approximated by normalized selection counts $`k_v/p`$ with $`\sum_v a_v k_v=p`$. Indeed round $`pt_v`$ to integers and correct the bounded error by a fixed Bézout relation. The strict inequalities guarantee that the corrected counts are available.

Since this choice has zero first sum in the field, either $`\sum_v b_v t_v`$ or $`\sum_v c_v t_v`$ must be an integer in the limit. Only finitely many integers are possible on the box. A finite union of proper affine subspaces cannot cover an open piece of the hyperplane, so one of $`b,c`$ must be proportional to $`a`$ on the finite list. The same conclusion holds on all occupied triples. Otherwise we could add finite witnesses to both failures of proportionality.

Thus two lists are proportional over the field with the same nonzero ratio on $`p-o(p)`$ positions. The ratio is a fixed positive rational number reduced modulo $`p`$, and arbitrarily large finite portions of the limiting support give the asserted number of positions. On those positions the remaining coordinate must be zero-sum-free, since two proportional sums vanish together. The first fact of §2 again gives concentration.

## 4. From one coordinate to a common triple

After relabeling and scaling, let $`A`$ be the positions with $`c_i=1`$ and $`D`$ their complement, with $`m=|A|=p-t`$, $`t=o(p)`$. We have $`t\ge1`$ by the nonzero total. For each nonempty $`U\subseteq A`$,

```math
a(U)=0\quad\Longleftrightarrow\quad b(U)=0, \tag{1}
```

because $`0<|U|<p`$.

### Interior correction counts

For $`J\subseteq D`$ put $`r=[-c(J)]_p`$, using least nonnegative residues. Suppose some such $`r`$ belongs to $`[2,m-2]`$. Then every $`r`$-subset $`U`$ of $`A`$ satisfies

```math
(a(U)+a(J))(b(U)+b(J))=0.
```

Take two disjoint pairs in $`A`$ and complete one position from each pair with a common set of $`r-2`$ other positions. Alternating the four choices gives

```math
d_a e_b+d_b e_a=0,
```

where $`d,e`$ are the differences of the $`(a,b)`$ coordinates on the two pairs. If some pair has both differences nonzero, all differences outside it lie on one line with neither coordinate zero on a nonzero vector. Two disjoint nonconstant pairs there would give nonzero proportional differences on that line, contradicting the displayed identity since $`p`$ is odd. Removing at most two more positions therefore leaves a constant pair of coordinates.

If no pair has both differences nonzero, one coordinate is constant on $`A`$. Indeed two differing in $`a`$ must agree in $`b`$, and any other position differs from at least one of those two in $`a`$. By (1) the other coordinate is zero-sum-free there, so the first fact of §2 applies. In both cases all three coordinates equal a common triple on $`p-o(p)`$ positions.

### Endpoint correction counts

It remains that no such interior $`r`$ occurs. Some $`J`$ has $`r=1`$ or $`m-1`$. An exceptional $`c_i=-1`$ works immediately. Otherwise every exceptional representative lies in $`[2,t+1]`$, since the remaining values would give an interior count. Their total is at least $`2t`$. A partial sum first reaching $`t+1`$ is at most $`2t+1`$. As $`t=o(p)`$ and interior counts are unavailable, that sum must equal $`t+1`$, giving $`r=m-1`$.

Fix this $`J`$. For each $`i\in A`$, the set $`J`$ together with $`U=\{i\}`$ if $`r=1`$, or $`U=A\setminus\{i\}`$ if $`r=m-1`$, has zero third sum. Exactly one of $`a_i=u`$ or $`b_i=v`$ must hold, with the constants obtained by setting the respective sum on $`J\cup U`$ to zero. Let $`P,Q`$ denote these two parts of $`A`$. If either part has size $`o(p)`$, one coordinate is constant on $`p-o(p)`$ positions of $`A`$, and (1) and §2 give the common triple as before.

Otherwise both parts have sizes bounded below by a fixed positive fraction of $`p`$ on a subsequence, and $`u,v\ne0`$. We claim that some $`R\subseteq Q`$ has $`[-a(R)/u]_p\in[1,|P|-1]`$. If not, the subset sums of $`a_i/u`$ on $`Q`$ all lie in the interval

```math
I=[0,p-|P|]=[0,|Q|+t].
```

No opposite pair occurs, since by (1) its two $`b`$ entries would have to sum to zero, yet both equal $`v`$. Applying Cauchy–Davenport to disjoint unequal pairs and all remaining singletons now gives at most $`t`$ disjoint unequal pairs, by the upper bound $`|I|=|Q|+t+1<p`$ on the subset sums. Thus $`L=|Q|-o(p)`$ values agree with some $`w`$, and the progression $`0,w,\ldots,Lw`$ lies in $`I`$.

The progression misses only $`o(p)`$ points of $`I`$ and loses at most one point under translation by $`w`$. Hence $`|(I+w)\setminus I|=o(p)`$. This loss for an interval on the residue circle is $`\min(\|w\|_p,|I|,p-|I|)`$, so $`\|w\|_p=o(p)`$ because the interval and its complement both have linear size. A small negative representative lies outside $`I`$. If the positive representative were at least two, the progression would cross the upper endpoint before its last term, without wrapping at the crossing. Thus $`w=1`$, contradicting the definition of $`Q`$. This proves the claim.

For this $`R`$, every choice of the prescribed number from $`P`$ gives an $`a`$-zero with $`R`$ and hence a $`b`$-zero. Exchanging one position shows $`b`$ is constant on $`P`$. Interchanging the roles gives constant $`a`$ on $`Q`$. The two resulting $`(a,b)`$ types are proportional because the mixed subset has both sums zero with both counts nonzero modulo $`p`$.

Write $`a_i=\alpha w_i`$, $`b_i=\beta w_i`$ on $`A`$ with $`\alpha,\beta\ne0`$. The endpoint test gives two prescribed residues $`-a(J)/\alpha`$ and $`-b(J)/\beta`$ for $`w(U)`$. They are distinct since exactly one additional coordinate vanishes on the tested sets. Conversely, at either residue exactly one of the first two coordinates vanishes on $`J\cup U`$. The parity rule forces the third coordinate to vanish, hence $`|U|=r`$ since $`m<p`$. If $`r=m-1`$, complement inside $`A`$ to obtain the corresponding two residues for singletons.

Thus the two adjusted residues occur precisely on singleton subsets. Delete one fixed position of $`A`$. A nonempty zero sum of the remaining $`w`$ list would give, upon adjoining the deleted position, a nonsingleton with a singleton sum. The remaining list is therefore zero-sum-free. The first fact of §2 gives the common triple on $`p-o(p)`$ positions.

## 5. Small lifts and half residues

Scale independently so the most frequent triple is $`(1,1,1)`$, occurring $`p-t`$ times. Redefine $`D`$ to be the $`t`$ exceptional positions, where $`1\le t=o(p)`$. Call a residue small if its representative belongs to $`[1,t-1]`$. For every nonempty $`X\subseteq D`$, each nonsmall residue occurs an even number of times among the three coordinate sums of $`X`$. Indeed its negative can be supplied by between zero and $`p-t`$ unit triples. Thus either all three sums are small or two equal nonsmall sums accompany a small one.

### Doubling gives small signed representatives

Suppose a nonempty subset has sums $`(r,r,c)`$ with $`\|2r\|_p>4t`$ and $`c`$ small. Then every disjoint subset of $`D`$ has its first two sums equal. Otherwise take a disjoint subset with sums $`(u,v,w)`$ and $`u\ne v`$, arranging $`u`$ small by interchanging the first two coordinates if necessary. On the union, $`r+u`$ is nonsmall. It cannot equal $`r+v`$, so it must equal $`c+w`$. Now $`w=r+u-c`$ is nonsmall, forcing $`v=w`$. Thus $`r+w`$ must be small. The identity $`2r=(r+w)+(c-u)`$ contradicts $`\|2r\|_p>4t`$.

If any doubled singleton sum had norm above $`4t`$, this argument would make two coordinates agree everywhere. The third would then be zero-sum-free at length $`p`$, impossible. So every doubled singleton coordinate has norm at most $`4t`$. If some subset had a doubled sum of norm above $`8t`$, the same argument would force equality of the corresponding two coordinates outside it. Removing any one term from the subset leaves both of those sums nonsmall, by the singleton bound. They must still agree, proving equality on the removed term too. This is again impossible.

Take signed integer representatives of the doubled entries on $`D`$. Ordinary sums on all subsets are the signed representatives of the corresponding doubled sums. Indeed each intermediate sum has norm at most $`8t`$ and each step at most $`4t`$, with $`12t<p/2`$ eventually. In every nonempty subset sum each integer outside

```math
\{2,4,\ldots,2t-2\}
```

must therefore occur an even number of times among the three coordinates.

### There must be odd entries

If all entries were even, halve them to integer columns $`w_i`$. On the Boolean cube of the $`t`$ positions consider

```math
\sum_{j=1}^3\binom{\sum_i X_i w_{ij}-1}{t-1}\pmod2.
```

This is one at the empty set since $`\binom{-1}{t-1}=(-1)^{t-1}`$. Elsewhere every sum in $`[1,t-1]`$ kills its binomial and pairs of equal outside values cancel. Yet the degree is at most $`t-1`$. Each binomial is the coefficient of $`z^{t-1}`$ in

```math
(1+z)^{-1}\prod_i\left(1+X_i((1+z)^{w_{ij}}-1)\right),
```

which works also for negative exponents. This contradicts the full Boolean degree $`t`$ of the empty-set indicator, witnessed by its alternating sum.

### Classifying the odd pairs

Every singleton with an odd entry has exactly two equal odd entries and a third entry $`2a`$ with $`1\le a\le t-1`$. If the odd pair always occupied the same coordinates, adding such a singleton to each all-even singleton would force those coordinates to agree on the latter as well. Two coordinates would then agree everywhere. Thus at least two different pairs occur.

Write two different types as $`(A,A,2a)`$ and $`(B,2b,B)`$. The two odd entries in their sum are equal, so $`A-2a=B-2b`$. Comparing across different types gives a common odd integer $`C`$ for all these columns. Their odd entries are $`2a+C`$ when their even entry is $`2a`$. Each pair type occurs only once. Indeed two columns of one type plus one of another would have odd entries differing by $`2C`$, impossible over the integers.

All remaining exceptional columns have three equal entries by adding them to columns with two different odd pairs. The entries of each such column are $`2b`$ with $`2\le b\le t-1`$, since the unit triple was excluded. Let $`s\in\{2,3\}`$ be the number of odd-pair columns, $`d=t-s`$ the number of equal-coordinate columns and $`B`$ the sum of their $`b`$ parameters, so $`B\ge2d`$.

- If $`s=2`$, one odd-pair column together with all equal-coordinate columns gives $`a+B\le t-1=1+d`$. Hence $`d=0`$ and both $`a`$ values equal one. The two odd-pair columns together have unique even entry $`2(2+C)`$, so $`2+C=1`$.
- If $`s=3`$, any two odd-pair columns give $`a_i+a_j+C\ge1`$ from their unique even entry. All three together with the equal-coordinate columns have three equal entries, giving $`a_1+a_2+a_3+C+B\le t-1=2+d`$. Subtracting the bound for each complementary pair gives $`a_i+2d\le1+d`$. Thus $`d=0`$, all $`a_i=1`$ and again $`C=-1`$.

Halving in $`\mathbb F_p`$ gives exactly the stated permutations of $`(1,1/2,1/2)`$. Conversely, selecting one exception gives two equal halves and a one. Two exceptions give two entries $`3/2`$ and a one. Three give three twos and can occur only for $`t=3`$. In each case all nonsmall residues occur in pairs. Adding any available number of unit columns thus preserves the condition. A nonempty subset of units alone has no zero coordinate. This proves the scalar parity theorem.

## 6. The diagonal application

**Corollary.** For all sufficiently large primes $`p`$, a tuple of length $`4p-2`$ in $`\mathbb F_p^3\oplus C_2`$ has a nonempty zero sum if its projection contains $`p-1`$ copies apiece of a basis $`e_1,e_2,e_3`$ and one copy of $`e_1+e_2+e_3`$. The marks are arbitrary.

Assume a counterexample. Every nonempty projected zero has mark one and no two are disjoint. Thus their lengths lie in $`[p+1,3p-2]`$ by $`D(\mathbb F_p^3)=3p-2`$, as in the [elementary length argument](dense-notes.md#1-projected-zeros-and-the-odd-positions). Set aside the $`3(p-1)`$ basis positions, called stocks, and the diagonal position. The remaining list $`B`$ has $`p`$ positions.

### Two corrections of the same subset

For each nonempty $`T\subseteq B`$ write $`x_j(T)`$ for its $`j`$th coordinate sum. We can correct to a projected zero using $`[-x_j(T)]_p`$ copies of $`e_j`$ in each coordinate. We can also use the diagonal and take $`[-x_j(T)-1]_p`$ copies instead. If some position of $`B`$ is nonzero in coordinate $`j`$, apply these choices to that singleton. At least one count is strictly between zero and $`p-1`$. Thus the entire stock at $`j`$ must have a common mark, since exchanging copies cannot change the mark sum. Call such a coordinate active. For an inactive coordinate the two corrections use none and all of its stock respectively.

Let $`L`$ be the active coordinates whose common stock mark is one. The diagonal together with all stocks is itself a projected zero with mark one. Comparing this with the difference of the two corrections of $`T`$ gives

```math
\#\{j\in L:x_j(T)\ne0\}\equiv1\pmod2.
```

Indeed the count difference in a coordinate is $`p-1`$ for a zero sum there, and $`-1`$ for a nonzero sum, a change of $`p`$.

The set $`L`$ is nonempty. For $`|L|=1`$ the sole coordinate would be zero-sum-free at length $`p`$. For $`|L|=2`$ every singleton projects on precisely one of the two axes. Testing pairs shows all must use the same axis, again impossible. Hence all three stocks have mark one, and so does the diagonal. Every singleton of $`B`$ has three nonzero coordinates. A singleton supported on just one coordinate could be corrected to a projected zero of length at most $`p`$.

### The repeated vector

Apply the scalar theorem to $`B`$. In the original basis let $`u=(u_1,u_2,u_3)`$ be its repeated vector on $`p-t`$ positions, $`t=2`$ or $`3`$. The exceptions are coordinatewise products of $`u`$ with the half-residue patterns. All copies of $`u`$ have a common mark by comparing their singleton corrections.

For $`1\le k\le p-1`$ set

```math
L(k)=k+\sum_{j=1}^3[-ku_j]_p.
```

For $`k\le p-t`$ this is an actual corrected length. Choose $`k`$ with both $`k,p-k\le p-t`$, possible for all large $`p`$. These two selections can overlap. Each corrected set has odd mark, and each pair of complementary basis counts sums to $`p`$. If $`m_u`$ denotes the common mark, adding these two mark equations gives $`p m_u+3p\equiv0\pmod2`$. Hence $`m_u=1`$.

Thus all available $`L(k)`$ are odd. As $`L(k)+L(p-k)=4p`$, complementary counts extend oddness to every index and give $`p+1\le L(k)\le3p-1`$ throughout. Put $`r=1-u_1-u_2-u_3`$. This is nonzero because $`L(1)`$ is odd and the only multiple of $`p`$ in the interval is even. The odd value in the interval congruent to $`kr`$ modulo $`p`$ is unique, so

```math
L(k)=p+2[kr/2]_p.
```

Let $`k_0=[2/r]_p`$, giving $`L(k_0)=p+2`$. If $`k_0\le p-t`$, add the diagonal to that choice. All three basis counts decrease by one and the new length is $`p`$, impossible. Hence $`k_0=p-1`$ or $`p-2`$, the latter only if $`t=3`$. At $`p-1`$ the three positive basis counts sum to three, forcing $`u=(1,1,1)`$. At $`p-2`$ they sum to four, forcing $`u`$ to be a permutation of $`(1,1/2,1/2)`$.

### The final pair

In either case take two exceptions exchanged by transposing two equal coordinates of $`u`$. For $`u=(1,1,1)`$ any pair of different exceptions works. Otherwise $`t=3`$ and we choose those with the undivided coordinate in the equal pair of $`u`$. The two exceptions have the same mark, by the identical totals in their singleton basis corrections. The sum of their projections has one coordinate equal to one and the other two equal to one another, respectively $`3/2`$ or $`3/4`$ in the two cases. Its correction uses $`p-1`$ copies on the first coordinate and equal numbers on the others, giving mark zero. This contradiction proves the corollary.

The [finite check](check_scalar.py) exhausts the normalized scalar lists for $`p=3,5,7`$ and tests both patterns and the final pair at every prime from 5 through 997.
