# Coprime sums and exact normal coverings at orders prime to six

**Computational preprint for independent review, 16 December 2026.** This AI-assisted paper addresses a case of [Eberhard and Mellon, Problem 1.2 and Remark 5.5](https://arxiv.org/pdf/2410.06999). It builds on [the rank method for odd groups](../odd-normal-coverings/). An [integer checker](check.py) verifies two collections of finite inequalities. The surrounding proof is a written argument without Lean verification.

**Theorem 1.** Write $`G_n=\mathbb Z/n\mathbb Z`$. Let $`X\subseteq G_n`$ contain no $`x,y,x+y`$ with $`\gcd(x,y,n)=1`$. Suppose $`\gcd(n,6)=1`$. Then

```math
                      |X|\le 2n/5.
```

Equality holds precisely if $`5\mid n`$ and $`X`$ is the inverse image modulo five of $`\{a,-a\}`$ for some nonzero $`a`$. If the density $`D_n(X)=n^{-2}\#\{(x,y)\in X^2:x+y\in X,\ \gcd(x,y,n)=1\}`$ tends to zero, the upper bound holds with error $`o(n)`$. This settles the exact maximum for the stated orders divisible by five. For orders without five this bound can exceed the usual sum-free density. We do not resolve the general comparison here.

**Theorem 2.** Let $`n`$ range over orders prime to six tending to infinity. If $`|X|/n\to2/5`$ and $`D_n(X)\to0`$, then eventually $`5\mid n`$ and

```math
   \min_{a=1,2}|X\triangle S_a|=o(n),\qquad
   S_a=\{r\in G_n:r\equiv\pm a\pmod5\}.
```

For all sufficiently large $`n`$ with $`\gcd(n,6)=1`$ and $`5\mid n`$,

```math
                 \gamma(A_n)=\frac{3n+5}{10}.
```

For these degrees every minimum cover by maximal subgroups has one transitive member. The intransitive members stabilize the subset sizes outside one of the two sets $`S_a`$, one per complementary pair. The first theorem relies on two families of integer certificates. Sections 5–7 turn its density bound into the exact covering formula.

## 1. Two inequalities in the fibers modulo 35

We can pull back to the least common multiple of the order with 35, preserving density and never increasing the probability of a primitive solution. This applies throughout, including Section 4. When five divides the original order, the symmetric difference from any pattern modulo five has unchanged relative size under this pullback. In the equality case the original order is already divisible by five. For each class $`i\bmod35`$ let $`t_i`$ be its vacant proportion and set

```math
               T(t)=\max(5t/9,2t-1).
```

For every triple $`i+j=k`$ with $`\gcd(i,j,35)=1`$, we have

```math
 T(t_i)+T(t_j)+T(t_k)\ge1,\qquad t_i+t_j\ge 1-t_k^{12}. \tag{1}
```

The distinguished index in the second inequality may be any of the three.

For the first inequality start at the squarefree kernel of the order. At each primitive pair of labels the corresponding three subsets, translated into the common subgroup, have no solution to the sum equation. Either one is empty or their densities add up to at most $`1+1/5`$, by [Kneser's theorem](https://www.sfu.ca/~mdevos/notes/misc/kneser.pdf). This gives the first inequality at this level. We can now average out each prime $`p\ge11`$ in turn, by the following lemma.

**Rank lemma.** For three arrays of vacancies in $`[0,1]`$ over $`\mathbb F_p`$, suppose the sum of the three costs is at least one on $`i+j=k`$ with at most one exception. For $`p\ge11`$ the costs of the three averages sum to at least one. Equality forces each array to be constant.

The proof follows [the odd-order rank lemma](../odd-normal-coverings/#2-averaging-with-one-exception). Sort increasingly with ranks from zero. The cost inequalities hold for all rank triples of sum at least $`p`$ by Cauchy–Davenport. Use all ranks for $`p=11,13,17,19`$ and put $`d=h=p`$. For $`p\ge23`$ take $`d=23,h=25`$ and the ranks $`\lfloor pj/23\rfloor`$, $`0\le j<23`$. For this last range a sample triple of sum 25 has rank sum strictly greater than $`25p/23-3\ge p-1`$. The sample mean is at most the original mean since an initial segment of length $`l`$ contains $`\lceil 23l/p\rceil`$ sampled ranks in this range.

Cut each sample row at $`9/13`$. Introduce $`Z`$ for the cost of each sample mean and use the two inequalities $`9dZ\ge5\sum t`$ and $`dZ\ge2\sum t-d`$. For each index triple of sum $`h`$, use coefficients five and eighteen on lower and upper entries and right side nine plus nine times the number of upper entries. Together with sorted order and branch endpoints, nonnegative integer combinations prove

```math
      2000\sum Z-\sum(\text{sample maximum}-\text{sample minimum})\ge2000
```

up to a common positive multiplier. Run `python3 -IB check.py` to verify all 6,204 combinations from [ranks.json.gz](ranks.json.gz). Equality for the original means forces all sample ranges to vanish, and all sample means to equal the corresponding original means. Every sample includes the minimum.

For the second inequality of (1) one can descend through the same primes. At the initial level either the distinguished set is empty or translating by any of its members forces the other two occupied proportions to sum to at most one. For a step at $`p\ge11`$, let $`z_b`$ be the distinguished vacancies on the $`p`$ lifts. There is a permutation $`\pi`$ of the field with $`\pi(0)\ne0`$ and

```math
 \frac1p\sum_v z_{\pi(v)-v}^{12}\le \bar z^{12}.
```

Indeed, if $`z_b\le\bar z`$ for some nonzero $`b`$, translate by $`b`$. Otherwise $`0\le z_0<\bar z`$. Pair the nonzero indices by negation. In one pair $`b,-b`$ the excesses above the mean sum to at most $`2(\bar z-z_0)/(p-1)`$. Swap $`0,b`$ and fix all other indices. For $`u=z_0/\bar z`$, convexity bounds the left side divided by $`\bar z^{12}`$ by

```math
 \frac{(p-2)u^{12}+1+(1+2(1-u)/(p-1))^{12}}p .
```

Here we put all the excess on one member of the pair. The expression is convex in $`u`$. It equals one at $`u=1`$ and is less than one at $`u=0`$ since $`(12/10)^{12}<10`$.

Change signs on the three labels as necessary so the distinguished label is a difference of the other two. Pair their lifts by this permutation and average the corresponding inequalities. They all apply because a triple of zeros is excluded. This proves the assertion by induction.

## 2. Deviations and the 35-point certificate

Call $`S=\{i:t_i<3/5\}`$ the low set. It contains no primitive triple, by (1). Define

```math
 d_i=1-5t_i/3\quad(i\in S),\qquad s_i=5t_i-3\quad(i\notin S).
```

We need $`\sum s_i\ge3\sum d_i`$. On the low set $`3T(t_i)-1=-d_i`$, and outside it $`3T(t_i)-1\le s_i`$ with equality only at $`3/5,1`$.

For a primitive triple containing two low entries, with multiplicity, we have $`s_k\ge d_i+d_j`$. Equality requires $`s_k=2`$ and $`d_i=d_j=1`$. With a single low entry we have the stronger strict inequality

```math
                      2(s_j+s_k)>3d_i. \tag{2}
```

Indeed let $`u=t_i<3/5`$ and $`3/5\le b=t_j\le c=t_k`$. If (2) fails then $`b+c\le1.5-u/2`$. Both cannot be on the lower branch, since then $`(5/9)(u+b+c)<1`$. If both are on the upper branch then $`u=0`$ by the first inequality of (1). In the mixed case the cost sum is at most

```math
       5u/9+5b/9+2(1.5-u/2-b)-1\le17/15-4u/9.
```

In either case $`u\le0.3`$. Since $`T(c)\ge(1-5u/9)/2`$, we also have $`0.7<0.75-5u/36\le c\le0.9-u/2`$. The second inequality of (1) gives $`c-c^{12}\le0.5+u/2`$. This is impossible by concavity in $`c`$. The reverse strict inequality holds at $`0.7`$, and at $`0.9-u/2`$ it reduces to $`0.4-u>(0.9-u/2)^{12}`$, true at both ends of $`[0,0.3]`$ and hence throughout.

For each nonempty low set, [packing.json.gz](packing.json.gz) gives nonnegative weights on the two types of inequalities just proved. They give coefficient at most one on each $`s`$ and at least three on each $`d`$ on the other side. Their sum proves the desired bound. The [checker](check.py) counts repeated entries separately and verifies the weights up to a positive common denominator. It lists every independent mask by adding labels in increasing order, rejecting a new label if it completes a primitive triple. The 15,059 weighted certificates cover the resulting 353,699 nonempty masks under multiplication by units. The same enumeration shows that the only independent masks of size at least fourteen are the two indicated lifts from five. For an empty low set the bound is immediate.

## 3. Equality

If $`S`$ is nonempty then every positively weighted inequality is tight. Thus no one-low inequality is used. Every low label occurs and every strictly positive $`s_i`$ occurs, by the coefficient conditions and equality. They all attain their maximum values. Write $`H=\{i:t_i=1\}`$, so $`2|H|=3|S|`$, with all other entries equal to $`3/5`$ or zero.

If $`S`$ contains a unit $`i`$, translation by $`i`$ sends $`B=G_{35}\setminus H`$ into $`H`$, by (1). Hence $`|H|\ge18`$, leaving $`|S|=12`$ or $`14`$. For twelve we have $`|B|=17`$. The difference set $`B-B`$ has at least 33 elements by Kneser's theorem. A proper nontrivial period of order five or seven would force at least $`(2\lceil17/p\rceil-1)p=35`$ elements. Thus at most two units could belong to $`S`$. Zero cannot belong to it since a unit is present. It would contain all ten nonzero nonunits, whose pairwise sums from the two different prime classes include every unit, a contradiction.

If $`S`$ contains no unit, zero is also impossible since it would force all 24 units into $`H`$. Translation by any remaining $`i\in S`$ has the same property $`B\to H`$ on the invariant set of labels prime to $`\gcd(i,35)`$. It follows that $`|H|\ge14`$, requiring all ten nonzero nonunits to be low. Then every unit is forced into $`H`$ by summing low multiples of five and seven. This too is impossible. Thus a nonempty $`S`$ has size fourteen and the classification follows from the enumeration. In this case the fourteen low classes are full and the other twenty-one are empty.

Suppose finally that $`S`$ is empty. Then every vacancy is $`3/5`$. This persists on reintroducing the remaining first digits one by one, since the rank lemma applies with equality to each pair $`r,1`$. Write $`m=\operatorname{rad}(n)`$ and $`L=n/m`$. Each class $`r\bmod m`$ contains a set $`A_r`$ of occupied labels of cardinality $`2L/5`$ in the subgroup of order $`L`$ using the coordinates $`r+mz`$, $`0\le r<m`$. In particular $`5\mid L`$.

The sumset $`A_r+A_1`$ misses a translate of $`A_{r+1}`$. Kneser's theorem forces a period of order at least $`L/5`$ and hence exactly $`L/5`$. The full Kneser inequality with the two summands enlarged by the period shows they are both unions of two cosets. In $`\mathbb F_5`$, two-element sets with sumset of size three have equal differences up to sign. Write the two sets as $`b_r+\{\pm a\},b_1+\{\pm a\}`$. The complement of $`\{0,2a,-2a\}`$ is $`\{\pm a\}`$. Thus, including the carry, the midpoints satisfy

```math
  B_{r+1}=B_r+B_1\quad\text{in }G_{5m},\qquad B_r=r+mb_r
```

with indices modulo $`m`$. This gives $`mB_1=0`$, impossible because $`B_1\equiv1\bmod m`$ and $`5\mid m`$. This eliminates the constant case. Conversely the indicated lifts avoid even ordinary sums.

## 4. Vanishing exceptional proportion

Fix $`R>400`$ and take $`m`$ to be the product of primes up to $`R`$ dividing $`n`$. At any primitive pair modulo $`m`$ the conditional probability of a solution is at most $`\delta=m^2D_n(X)+1/R`$, by [Section 5 of the odd-order argument](../odd-normal-coverings/#5-sparse-exceptions). For sufficiently large orders put $`w=\sqrt\delta<1/20`$. Add $`7w`$ to every vacancy at level $`m`$, truncating at one. We claim both inequalities (1) now hold at that level.

If a vacancy saturates this is immediate. Otherwise write the original three occupied densities as $`\alpha\ge\beta\ge\gamma>7w`$. For any translation in the distinguished set the two other sets meet positively whenever their densities add to more than one. More precisely, the product of the distinguished density and the positive part of that excess is bounded by $`\delta`$. Thus the excess is at most $`\delta/(7w)=w/7`$. After adjustment the two vacancies sum to at least one, which gives the second inequality of (1).

If $`\alpha+\beta+\gamma>6/5+7w`$ then $`\beta>1/10`$. Repeat the representation-count argument of Lemma 4 there with $`t=wL`$, where $`L=n/m`$, and with $`L/5+5t`$ in place of $`L/3+3t`$. This is valid since proper subgroups have order at most $`L/5`$, and in the induction step needing a large second set we have $`|B|>L/5`$. The solution probability is at least

```math
 w\min(\gamma,\alpha+\beta+\gamma-6/5-5w)>\delta,
```

a contradiction. Thus the adjusted occupied densities sum to at most $`6/5`$, giving the first inequality of (1). Average the adjusted profile down to 35 and use Section 2. The density loss is at most $`7w`$. First fix $`R`$ sufficiently large and take the upper limit over the sequence. Then let $`R\to\infty`$.

In particular [the same normal-covering reduction](../odd-normal-coverings/#6-normal-coverings) gives $`\gamma(A_n)\ge3n/10-o(n)`$ for $`\gcd(n,6)=1`$.

## 5. Stability for a single sum equation

Consider cyclic groups $`G`$ of order $`L`$ prime to six. Suppose $`A,B,C\subset G`$ each have density $`2/5+o(1)`$, and the proportion of pairs $`x,y`$ with $`x\in A,y\in B,x+y\in C`$ is at most $`\delta=o(1)`$. Then eventually $`5\mid L`$ and $`C`$ differs by $`o(L)`$ elements from a union of two cosets of the subgroup of index five. All errors are uniform as the three density errors and $`\delta`$ tend to zero. No growth hypothesis on $`L`$ is required.

Choose $`w>0`$ tending to zero with $`\delta/w\to0`$, and set $`t=wL`$. Arrange $`|A|\ge|B|`$. Whenever $`t\le |A\cap(B+e)|<|B|`$, replace

```math
 (A,B,C)\quad\text{by}\quad(A\cup(B+e), A\cap(B+e), C+e).
```

The representation injection from [Lemma 4 of the odd-order paper](../odd-normal-coverings/#5-sparse-exceptions) shows that the number of solutions cannot increase. We keep $`|A|\ge |B|\ge t`$, $`|A|+|B|=(4/5+o(1))L`$, and $`C`$ is always a translate of the original set. Also

```math
 |B|(|A|+|C|-L)\le\delta L^2,\qquad |A|\le(3/5+o(1))L.
```

Indeed each $`b\in B`$ gives at least $`|A|+|C|-L`$ solutions. The process terminates by strict decrease of $`|B|`$.

At termination $`|B|\le L/5+5t`$. Otherwise $`P=\{e:B+e\subseteq A\}`$ has size at least $`|A|-Lt/|B|\ge |A|-5t>0`$, by summing the intersections over all translates. But $`P+B\subseteq A`$ is proper, so Kneser's theorem gives $`|A|\ge|P|+|B|-L/5`$, a contradiction. Thus the terminal sets have $`|B|=(1/5+o(1))L`$ and $`|A|=(3/5+o(1))L`$.

Discard the $`o(L)`$ elements of $`B`$ for which $`|(A+b)\cap C|>wL`$. The remaining $`B_0`$ has size $`(1/5+o(1))L`$. For each $`b\in B_0`$ the translate $`A+b`$ differs from the complement of $`C`$ in $`o(L)`$ places, uniformly in $`b`$. Consequently $`|(C+e)\triangle C|=o(L)`$ uniformly on $`E=B_0-B_0`$.

Put $`H=\langle E\rangle`$. Write $`jE`$ for the sum of $`j`$ copies of $`E`$. We have $`H=12E`$ for all sufficiently small errors. Indeed $`0\in E`$ and $`|E|\ge |B_0|`$. Whenever $`jE\ne H`$ for $`j\ge2`$, its stabilizer $`K`$ in $`H`$ is proper. Since $`E`$ generates $`H`$, $`E+K`$ contains at least two cosets, so Kneser's theorem gives

```math
 |jE|-|(j-1)E|\ge |E+K|-|K|\ge |E|/2.
```

If $`12E\ne H`$ these increments exceed the available size. Hence $`C`$ differs from every one of its $`H`$-translates by $`o(L)`$ elements, uniformly. Averaging this difference over $`H`$ gives $`\sum_U 2|H|c_U(1-c_U)=o(L)`$, with $`c_U`$ the density on a coset $`U`$ of $`H`$. Rounding each $`c_U`$ to its nearest endpoint changes $`o(L)`$ elements. Thus $`H`$ is proper by the density of $`C`$. Its index is at most $`5+o(1)`$ and every prime divisor of $`L`$ is at least five. Its index must be five, and the rounded set consists of precisely two cosets. Undoing the translation proves the lemma.

## 6. Global stability

Pull back to $`\operatorname{lcm}(n,35)`$ as in [Section 1](#1-two-inequalities-in-the-fibers-modulo-35). We use $`n`$ for the resulting order in this section. On any subsequence pass to a further subsequence on which divisibility by each fixed prime stabilizes and all class densities on every fixed squarefree product of eventual prime divisors converge. The limit profiles are coherent under averaging. At every such product divisible by $`35`$ the two profile inequalities (1) hold. Indeed at the product of all eventual primes through any sufficiently large fixed $`R`$, Section 4 adjusts each vacancy by at most $`7\sqrt{m^2D_n(X)+1/R}`$, with $`m`$ this fixed product. Average down to the desired product and take the limit along the sequence, then let $`R\to\infty`$. The adjustment vanishes and the inequalities are closed.

By [Sections 2 and 3](#3-equality), the limiting profile at $`35`$ is binary of the stated form or is constant of density $`2/5`$. In the binary case convergence of the $`35`$ densities gives the symmetric difference conclusion. It also forces $`5`$ to divide the original orders eventually on this subsequence, since otherwise on the pullback the five classes modulo five have equal densities. The distance fraction descends unchanged to the original orders when $`5`$ divides them.

Suppose instead the profile is constant. The strictness assertion of the rank lemma applied to the pairs $`r,1`$ shows that the limit profile is constant at every fixed squarefree product above $`35`$. Choose $`R\to\infty`$ sufficiently slowly that, writing $`m`$ for the product of primes through $`R`$ dividing $`n`$, we have $`m^2D_n(X)=o(1)`$ and every class modulo $`m`$ has density $`2/5+o(1)`$ uniformly. For instance use successively the integer cutoffs $`R`$, starting each only after prime divisibility through that cutoff has stabilized, $`m^2D_n(X)<1/R`$, and every one of its finitely many class densities differs from the limit by at most $`1/R`$.

Put $`L=n/m`$ and identify class $`r`$ with $`G_L`$ by $`r+mz`$, $`0\le r<m`$. Write $`A_r`$ for its occupied coordinates. For each $`r`$, the number of solutions to

```math
 x+y+\lfloor(r+1)/m\rfloor=z,\qquad x\in A_r,\quad y\in A_1,\quad z\in A_{r+1\bmod m},
```

is at most $`(m^2D_n(X)+1/R)L^2=o(L^2)`$ since the pair of classes is primitive. The lemma in Section 5, with the carry absorbed in the target, implies $`5\mid L`$ and each $`A_j`$ is within $`o(L)`$ of a pair of cosets modulo five. This is uniform in $`j`$ by applying the lemma to any sequence of worst classes. For each $`j`$ the pair is unique, since two different pairs differ on at least $`2L/5`$ points.

Replacing all classes by these pairs changes the count in each equation by at most $`o(L^2)`$ uniformly. A single solution of the rounded equation modulo five would give $`L^2/25`$ solutions, so every rounded equation has no solution. The midpoint argument of Section 3 now applies exactly. Each pair has the form $`b_j+\{\pm a\}`$ with the same $`a`$ up to sign, from disjointness against the sumset of the pairs in classes $`r,1`$. The values $`B_j=j+mb_j`$ in $`G_{5m}`$ satisfy $`B_{r+1\bmod m}=B_r+B_1`$. Hence $`mB_1=0`$, contradicting $`B_1\equiv1\bmod m`$ and $`5\mid m`$. This eliminates the constant case. Every subsequence has a further subsequence with the desired conclusion.

## 7. The exact covering number

Write $`\gamma(A_n)`$ for the least number of proper subgroups whose conjugates cover $`A_n`$. For the upper bound take intransitive stabilizers for all sizes $`1\le j<n`$ outside $`S_1`$, one per complementary pair. A permutation with at least three cycles has a single cycle or a union of two cycles of a covered size, since $`\{\pm1\}`$ is sum-free modulo five. A permutation with two cycles is odd. All full cycles preserve systems of blocks of size five, given by the orbits of their $`(n/5)`$-th powers. These systems are conjugate under $`A_n`$, since an odd conjugator may be corrected by a transposition in one block. The same parity adjustment works for subset stabilizers. Thus for $`n>5`$ one additional proper block-system stabilizer suffices, giving the claimed upper bound.

For the lower bound consider a minimum cover enlarged to maximal subgroups as in [Section 6 of the odd-order paper](../odd-normal-coverings/#6-normal-coverings). Here $`X`$ consists of all sizes in $`\{1,\ldots,n-1\}`$ for which the corresponding intransitive stabilizer is absent up to conjugacy. At least one transitive member is necessary for the full cycles. With the upper bound just proved this symmetric set $`X`$ has $`|X|\ge2n/5`$ and $`D_n(X)=o(1)`$. By the sparse bound and stability there is $`S=S_a`$ with

```math
 d=|X\setminus S|/n=o(1),\qquad h=|S\setminus X|/n\le d.
```

For any outlier $`x\in X\setminus S`$, negate it if necessary to have $`0<x<n/2`$. Put $`g=\gcd(n,x)`$, $`l=(n-x)/g>1`$, and

```math
 W(x)=\prod_{p\mid g,\ p\ne5}(1-1/p).
```

Choose nonzero classes $`b,c\in\{\pm a\}`$ with $`b+c=-x\bmod5`$. This is possible since $`x\equiv0,\pm2a\bmod5`$. Count integers $`0<y<n-x`$ with $`y\equiv b\bmod5`$, $`\gcd(y,g)=1`$, $`l\nmid y`$. Before the last restriction the number is $`(n-x)W(x)/5+O(\tau(n))`$ by inclusion-exclusion, since $`5\nmid y`$. If $`\gcd(l,5g)>1`$ the last condition is automatic. Otherwise imposing $`l\mid y`$ divides the main term by $`l`$ with the same error bound. There remain at least $`nW(x)/20-O(\tau(n))`$ choices.

Of these, at most $`2hn`$ have either $`y`$ or $`z=n-x-y`$ missing from $`X`$. The remaining primitive partitions $`x+y+z=n`$ must be covered by transitive members. As in [the exact odd-order proof](../odd-normal-coverings-exact/#2-removing-every-outlier), the imprimitive case singling out $`x`$ is excluded by $`l\nmid y`$, and each of the other two choices allows at most $`\tau(n)\tau(x)`$ possibilities. The primitive case adds only $`O(\log^2 n)`$. This uses [Eberhard and Mellon, Lemmas 3.1 and 3.2](https://arxiv.org/pdf/2410.06999#page=7). Thus uniformly over the outliers $`W(x)\ll h+n^{-1+o(1)}`$.

On averaging $`W(x)^{-2}`$ over all residues the answer is

```math
 \prod_{p\mid n,\ p\ne5}\left(1+\frac{(1-1/p)^{-2}-1}{p}\right)\ll1.
```

Each outlier contributes at least a constant times $`(h+n^{-1+o(1)})^{-2}`$ to the sum. Consequently $`d\ll d^2+n^{-2+o(1)}`$. As $`d\to0`$, absorption and integrality give $`d=0`$ eventually. Hence $`X=S`$. At least $`(3n/5-1)/2`$ intransitive members and one transitive member are necessary, as required. In fact any optimal cover by maximal subgroups has exactly these intransitive sizes for some choice of $`a`$ and exactly one transitive member. Conversely, the same sum-free argument works for either choice of $`a`$. Any proper transitive member whose conjugates cover every full cycle works with those intransitive sizes.

## 8. Reproduction and credit

Run the following from this directory with Python 3.10 or later, with assertions enabled. The two checks use the standard library.

```sh
python3 -IB check.py
python3 -IB replay.py
```

Each checks 6,204 rank inequalities and 15,059 packings covering all 353,699 nonempty independent sets of labels. The [second implementation](replay.py) constructs the affine forms separately and uses a different enumeration of these sets. The optional [generator](generate.py) uses NumPy and SciPy to search for integer certificates. Run it in a separate copy of this directory if desired. It replaces the compressed data files, and different solver versions may produce different witnesses.

OpenAI Codex and collaborating AI agents generated this work under human direction. The additive problem and reduction through cycle types are due to [Eberhard and Mellon](https://doi.org/10.1112/blms.70154). Numbering follows [their arXiv version](https://arxiv.org/abs/2410.06999). We use the [rank argument for odd orders](../odd-normal-coverings/) and the [outlier estimate for multiples of fifteen](../odd-normal-coverings-exact/). The certificates cover the finite inequalities only. We welcome independent mathematical review.
