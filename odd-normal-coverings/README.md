# Normal coverings of alternating groups of odd degree

**Computational preprint for independent review, 16 December 2026.** AI-assisted research. The proof below includes 1,265 finite inequalities verified by an [integer checker](check.py) with [certificates](ranks.json.gz). The surrounding argument is a mathematical proof on paper. This result has no Lean verification at present.

The normal covering number $`\gamma(G)`$ is the minimum number of proper subgroups of $`G`$ whose conjugates cover $`G`$. We obtain

```math
\boxed{\displaystyle\liminf_{\substack{n\to\infty\\ n\ \mathrm{odd}}}
                   \frac{\gamma(A_n)}n=\frac4{15}.}
```

[Eberhard and Mellon, Theorem 1.1](https://arxiv.org/pdf/2410.06999#page=2) give the interval $`[1/6,4/15]`$ and suggest the additive bound $`7/15`$ in the discussion of Problem 1.2. We prove this bound, identify its equality case, and show that it persists with a vanishing proportion of exceptional pairs. The last point permits the group-theoretic application.

The idea came from studying common divisors of pairs of indices in the Lonely Runner problem. We assign each residue class a cost determined by its proportion of missing elements. A pair of indices is allowed to escape the constraint when a prime divides both. The choice of cost makes it possible to average out one prime at a time despite that exception.

## 1. Additive statement

Write $`G_n=\mathbb Z/n\mathbb Z`$. Call $`(x,y)`$ primitive if $`\gcd(x,y,n)=1`$. For $`X\subseteq G_n`$ put

```math
D_n(X)=n^{-2}\#\{(x,y)\in G_n^2:x,y,x+y\in X,\ \gcd(x,y,n)=1\}.
```

Repetitions are allowed. A set with $`D_n(X)=0`$ is *coprime-sum-free*.

**Theorem 1.** For every odd $`n`$ and every coprime-sum-free $`X`$, we have $`|X|\le 7n/15`$. Equality holds precisely when $`15\mid n`$ and $`X`$ is the union of the multiples of three and the multiples of five. No symmetry assumption is needed.

**Theorem 2.** Along any sequence of odd orders, if $`D_n(X)=o(1)`$ then $`|X|/n\le 7/15+o(1)`$.

One may replace $`n`$ by $`\operatorname{lcm}(n,15)`$ and take the full inverse image of $`X`$. Its density stays the same and its value of $`D`$ can only decrease, since primitive pairs project to primitive pairs. Thus we can assume $`15\mid n`$. In the equality case integrality already forces this divisibility.

## 2. Averaging with one exception

For a vacant proportion $`t\in[0,1]`$ define

```math
T(t)=\max\{5t/8,(5t-3)/2\}.
```

The two lines meet at $`t=4/5`$. The function is strictly increasing, with endpoint values zero and one.

**Lemma 3.** Let $`p\ge5`$ be prime. Suppose three arrays $`a,b,c:\mathbb F_p\to[0,1]`$ satisfy

```math
 T(a_i)+T(b_j)+T(c_k)\ge1\qquad(i+j=k)
```

with at most one exceptional triple. Then $`T(\bar a)+T(\bar b)+T(\bar c)\ge1`$ for their uniform averages. When $`p\ge7`$, equality forces each array to be constant. Separate translations of the indices are allowed.

**Proof.** Sort the three arrays separately in increasing order, using ranks from zero. If $`i+j+k\ge p`$, the three entries at these ranks still satisfy the cost inequality. Indeed take the initial sets of indices of cardinalities $`i+1,j+1,k+1`$. Use a set of cardinality at least two as target, changing signs as necessary. With the target listed last, Cauchy–Davenport gives at least

```math
 \min(k+1,i+j+k+2-p)\ge2
```

target elements represented by the other two sets. At least one representation survives. Monotonicity proves the assertion about ranks. Cauchy–Davenport here also follows from [Kneser's addition theorem](https://www.sfu.ca/~mdevos/notes/misc/kneser.pdf).

For $`p=5,7,11,13`$ keep all the ranks, and set $`d=h=p`$. For $`p\ge17`$ keep the eight ranks $`\lfloor pj/8\rfloor`$, $`0\le j<8`$, and set $`(d,h)=(8,9)`$. A triple of sample indices summing to nine has original rank sum strictly greater than $`9p/8-3>p-1`$. The sample mean is at most the original mean. The fraction of sample ranks in an initial segment of length $`l`$ is $`\lceil 8l/p\rceil/8\ge l/p`$.

For clarity, here is the complete finite calculation required. Write $`x_{ri}`$ for the sorted samples, with $`0\le r<3`$ and $`0\le i<d`$. Put $`Z_r=T(d^{-1}\sum_i x_{ri})`$. For each row of samples choose a cut $`u_r`$ separating the lower branch from the upper branch. By symmetry assume $`0\le u_0\le u_1\le u_2\le d`$. All the constraints have the direction $`\ge`$.

* Entries are nondecreasing and lie in $`[0,4/5]`$ before their cut and $`[4/5,1]`$ from the cut onwards. Endpoint bounds for each nonempty part suffice.
* Impose $`8dZ_r\ge5\sum_i x_{ri}`$ and $`2dZ_r\ge5\sum_i x_{ri}-3d`$.
* For every triple of indices summing to $`h`$ use one entry from each row. Give a lower entry coefficient five and an upper entry coefficient twenty. Their weighted sum is at least eight plus twelve times the number of upper entries. This is exactly eight times the cost inequality.

In every case a nonnegative integer combination of these inequalities proves

```math
 10000\sum_r Z_r-\mathbf1_{d\ne5}
 \sum_r(x_{r,d-1}-x_{r,0})\ge10000.
```

The [certificates](ranks.json.gz) give a positive common multiplier for this target and the list of nonzero row multipliers. The [checker](check.py) reconstructs all rows, iterates over all cuts, and verifies the coefficients and right side using integers. The counts for $`d=5,7,11,13,8`$ are respectively 56, 120, 364, 560 and 165.

Monotonicity now gives the result for the original means. At equality for $`p\ge7`$ each sampled range vanishes and every original mean equals its sampled mean. Since the sample includes the minimum, each whole array is constant. $`\square`$

## 3. From residue classes to a density bound

For $`m\mid n`$ write $`f_m(r)`$ for the proportion of the class $`r\bmod m`$ in $`X`$. A profile $`f`$ on $`G_m`$ will be called admissible if

```math
 T(1-f(r))+T(1-f(s))+T(1-f(r+s))\ge1
 \qquad\text{whenever }\gcd(r,s,m)=1. \tag{1}
```

If $`m=pm'`$ is squarefree, $`p\ge5`$ and $`f`$ is admissible, so is its average on $`G_{m'}`$. Fix a primitive pair modulo $`m'`$. The Chinese remainder theorem gives three arrays of vacancies over $`\mathbb F_p`$. Only the triple of zero indices can escape (1). Apply Lemma 3. At equality for this pair and $`p\ge7`$ each of the three specified classes has constant density over its lifts.

Suppose first that $`D_n(X)=0`$. Start at $`m=\operatorname{rad}(n)`$, the product of the distinct prime divisors. For a primitive pair modulo $`m`$, the three restricted sets in the corresponding cosets have no solutions to the sum equation. On identifying the cosets with the subgroup of order $`L=n/m`$, translate the third set to absorb the carry. Denote the resulting sets by $`A,B,C`$.

If one is empty its cost is one. Otherwise $`A+B`$ misses $`C`$ and its stabilizer is proper, hence of order at most $`L/3`$ because $`L`$ is odd. Kneser's theorem gives

```math
 |A|+|B|+|C|\le 4L/3.
```

Thus the three costs sum to at least $`(5/8)(5/3)=25/24`$. This proves admissibility. It also shows that a tight triple at this initial level must have one empty set and two full sets.

Average down to $`m=3`$. For **any** admissible profile there, write its occupied proportions as $`a,b,c`$ on $`0,1,2`$, exchanging the last two by negation so that $`b\ge c`$. If $`b\le1/5`$ then $`a+b+c\le7/5`$. Otherwise, if $`a\ge1/5`$, use $`0+1=1`$. All three costs now equal $`5/8`$ times the corresponding vacancies, so $`a+2b\le7/5`$. If $`a<1/5`$ and $`c\le1/5`$, the conclusion is strict. In the remaining case use $`1+1=2`$ to get $`2b+c\le7/5`$, again giving strict inequality for $`a+b+c`$. Dividing by three proves the asserted bound.

## 4. Equality

Equality requires $`b=c\ge1/5`$, $`a+2b=7/5`$ and tightness at both $`0+1=1`$ and $`0+2=2`$. In the descent of Section 3 average out five first. We can therefore undo the averages over all primes at least seven before reintroducing five.

Write $`m=3D`$ with $`D`$ a product of the primes already reintroduced. At every such stage each class $`(0,r)`$ has proportion $`a`$, and each $`(1,r),(2,r)`$ has proportion $`b`$, using coordinates modulo three and $`D`$. Indeed this holds initially when $`D=1`$. Each class occurs in a tight triple of type $`0+1=1`$ or $`0+2=2`$ primitive modulo $`3D`$, since the other summand can be given label one modulo $`D`$. The equality assertion of Lemma 3 proves the induction.

Now $`15D=\operatorname{rad}(n)`$. At the last step, reintroducing five, each vacancy in each of the three arrays for a tight parent triple must be zero or one. Otherwise a strictly intermediate entry could not occur in any tight child inequality, by the initial-level observation in Section 3. Decrease this entry slightly in that array, holding the other two arrays fixed. The finitely many required child inequalities persist, while the parent cost sum strictly decreases below one, contradicting Lemma 3. This argument treats the three arrays as independent variables even if two were originally identical.

Consequently $`5a,5b`$ are integers. Since $`a\ge1/5`$, $`b\ge1/5`$ and $`a+2b=7/5`$, the options for $`(5a,5b)`$ are $`(5,1),(3,2),(1,3)`$. The last is impossible by $`1+1=2`$, which gives $`3b\le7/5`$.

For $`(3,2)`$ consider the two occupied labels modulo five in the class $`(1,1)`$ modulo three and $`D`$. Their two nonzero differences and zero all have to be absent from $`(0,0)`$. Indeed use the equation $`(0,0)+(1,1)=(1,1)`$. For the zero difference repeat a nonzero occupied label, so that all pairs used are primitive. This excludes three of the five labels from a class requiring three occupied labels.

For $`(5,1)`$ all classes of type zero are full. Compare any two classes $`(1,r),(1,r+1)`$ via the full class $`(0,1)`$. Their unique occupied labels modulo five must both be zero, since otherwise the difference in the full class gives a primitive solution. The same argument works for type two. Thus $`X`$ is exactly the claimed union. Conversely that union has density $`7/15`$ and is coprime-sum-free. Among three elements of the union, two must share a divisor three or five, which then divides all three in a sum equation. This completes Theorem 1.

## 5. Sparse exceptions

We give the counting details so that the application does not require a removal theorem with a changing modulus.

**Lemma 4.** Let $`A,B,C`$ be subsets of a finite abelian group of odd order $`L`$, of densities $`\alpha,\beta,\gamma`$. If $`\alpha+\beta+\gamma>7/5`$, the number of solutions $`x+y=z`$ in the three sets is at least

```math
  \frac{L^2}{200}\min(\alpha,\beta,\gamma,1/20).
```

**Proof.** Let $`t=L/200`$, a real number. Write $`r_{A+B}`$ for the representation count and $`S_t(A,B)=\sum_x\min(t,r_{A+B}(x))`$. For $`|A|,|B|\ge t`$ we claim

```math
 S_t(A,B)\ge t\min(L,|A|+|B|-L/3-3t). \tag{2}
```

Assume $`|A|\ge|B|`$ and induct on the smaller cardinality. We always have $`S_t\ge t|A|`$ since $`r_{A+B}\le |B|`$. This suffices if $`|A|=L`$ or $`|B|\le L/3+3t`$.

If some translate $`B'=B+e`$ satisfies $`t\le |A\cap B'|<|B|`$, replace the pair by $`A\cup B',A\cap B'`$. The total cardinality is unchanged. Each representation by the new pair injects into one by $`A,B'`$. Swap the summands if the first is outside $`A`$. The swapped representations have second entry outside $`A`$, so no collision occurs. Translation preserves $`S_t`$, and induction proves (2).

Otherwise put $`E=\{e:B+e\subseteq A\}`$. Summing $`|A\cap(B+e)|`$ over $`e`$ gives $`|E|\ge |A|-Lt/|B|\ge |A|-3t>0`$. But $`E+B\subseteq A`$ is proper, so Kneser's theorem gives $`|A|\ge |E|+|B|-L/3`$, a contradiction. This proves (2).

By changing signs in the sum equation and permuting the sets, assume $`\alpha\ge\beta\ge\gamma`$. Then $`\beta>1/5`$. Subtract $`t(L-|C|)`$ from (2) to lower-bound representations in $`C`$. The result follows because $`7/5-1-1/3-3/200>1/20`$. $`\square`$

**Proof of Theorem 2.** Let $`R\ge5`$ be an integer, and take $`m`$ to be the product of the primes up to $`R`$ dividing $`n`$. For a fixed primitive pair $`r,s\bmod m`$, sample independently in the two cosets. The conditional probability of a solution in $`X`$ is at most

```math
 \delta=m^2D_n(X)+1/R. \tag{3}
```

The first term bounds primitive solutions. Any other solution requires a prime divisor $`p>R`$ of $`n`$ to divide both entries. Its conditional probability is $`1/p^2`$ by independence and the Chinese remainder theorem. The sum of these probabilities is at most $`1/R`$.

When $`\delta<1/4000`$, replace every $`f_m(r)\le200\delta`$ by zero. This costs at most $`200\delta`$ in overall density. The resulting profile satisfies (1). In fact, a changed entry contributes cost one. If all entries exceed $`200\delta`$, Lemma 4 on the underlying subgroup, with the carry absorbed as before, forces their sum to be at most $`7/5`$. Their costs therefore sum to at least one. Averaging to three gives

```math
 |X|/n\le 7/15+200\delta .
```

First fix a sufficiently large $`R`$ and take the upper limit in $`n`$, using $`m\le R!`$. Then let $`R`$ tend to infinity. $`\square`$

## 6. Normal coverings

**Theorem 5.** For odd $`n`$ tending to infinity,

```math
 \gamma(A_n)\ge 4n/15-O(n/\log n).
```

For odd multiples of fifteen, $`\gamma(A_n)\le4n/15+2`$. In particular the lower limit in the introduction is $`4/15`$.

**Proof.** We use [Eberhard and Mellon, Lemmas 3.1 and 3.2](https://arxiv.org/pdf/2410.06999#page=7) for the possible three-cycle-length partitions in transitive subgroups, and their [Proposition 2.4](https://arxiv.org/pdf/2410.06999#page=5) for the upper bound. We include how the exceptional partitions are counted, since here all primitive pairs must be controlled together.

Fix odd $`n>36`$. Enlarge the subgroups of a minimum normal covering to maximal proper subgroups. Let $`K\subseteq\{1,\ldots,n-1\}`$ consist of the subset sizes whose set stabilizers occur up to conjugacy among the intransitive members. Such a member is the full stabilizer of a proper nonempty subset by maximality. It has two orbits on the letters, so it accounts for at most two sizes. Put $`X=\{1,\ldots,n-1\}\setminus K`$ in $`G_n`$. Thus $`X=-X`$ and

```math
 \gamma(A_n)\ge(n-1-|X|)/2.
```

A primitive solution in $`X`$ gives a partition $`x+y+z=n`$ with all three parts in $`X`$ and $`\gcd(x,y,z)=1`$. Indeed use positive representatives of the summands and negate both first if their sum exceeds $`n`$. A sum equal to $`n`$ is excluded. Set $`z=n-x-y`$ after this choice. Each ordered partition arises from at most two ordered pairs. A permutation of these three cycle lengths is even since $`n`$ is odd. No intransitive member can cover it, since the nonempty proper unions of its cycles have sizes in $`X`$.

* In an imprimitive transitive subgroup, Lemma 3.1 requires, after permuting the parts, that $`s/\gcd(s,n)`$ divide $`x,y`$, where $`s=x+y`$. For each $`s`$ this gives at most $`\gcd(s,n)`$ choices. Summing gives at most $`n\tau(n)`$ before permuting, by summing over divisors of $`n`$, where $`\tau`$ counts divisors.
* In a primitive proper subgroup, Lemma 3.2, cases (3)–(5), gives $`O((\log n)^2)`$ additional partitions. The first two cases each have at most one unordered type. In case (5), $`n=1+q+\cdots+q^{d-1}`$, and each split $`d=d_1+d_2`$ determines the type once $`q`$ is fixed. Here $`d\le1+\log_2 n`$ and each $`d`$ determines at most one $`q`$.

Consequently $`D_n(X)=O(n^{-1/2})`$ by $`\tau(n)\le2\sqrt n`$. We may again enlarge the order by a factor at most fifteen to make it divisible by fifteen. In (3) take $`R=\lfloor(\log n)/100\rfloor`$ with natural logarithm. The product of the primes through $`R`$ is at most $`4^{2R}`$. Indeed the product in $`(k,2k]`$ divides $`\binom{2k}{k}\le4^k`$, and we may round $`R`$ up to a power of two and multiply these estimates. Hence $`\delta=O(1/\log n)`$. Section 5 now gives the claimed lower bound. When the two smallest prime divisors are three and five, Proposition 2.4 gives the upper bound $`(n/2)(1-1/3)(1-1/5)+2`$. $`\square`$

## 7. Reproduction and credit

Run from this directory with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

Expected final line is `Verified 1,265 integer certificates.` The checker uses the standard library. The optional [generator](generate.py) uses NumPy and SciPy to find supports and solves for the multipliers by rational elimination. The proof does not rely on solver tolerances. Different solver versions may find different combinations.

OpenAI Codex and collaborating AI agents produced this argument, its code and its exposition under human direction. The additive question, the predicted constant and the reduction through cycle types come from Sean Eberhard and Connor Mellon, [*Normal covering numbers for* $`S_n`$ *and* $`A_n`$ *and additive combinatorics*](https://doi.org/10.1112/blms.70154). The numbered references above use [their arXiv version](https://arxiv.org/abs/2410.06999). Their Proposition 2.4 credits Bubboloni, Praeger and Spiga. The sorted-array method is related to [Shao, Lemma 2.2](https://arxiv.org/pdf/1206.6139#page=5). We welcome independent scrutiny of both the argument and its implementation.
