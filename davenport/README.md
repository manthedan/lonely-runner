# The limiting distribution of the Davenport defect

**AI-assisted preprint for independent review, 17 December 2026.** The Davenport constant $`D(G)`$ of a finite abelian group is one more than the maximum length of a tuple having no nonempty zero-sum subsequence. Repetitions are allowed. For $`G=C_{n_1}\oplus\cdots\oplus C_{n_s}`$ in invariant factors $`1<n_1\mid\cdots\mid n_s`$ put

```math
D^*(G)=1+\sum_i(n_i-1),\qquad \Delta(G)=D(G)-D^*(G).
```

Here $`C_b=\mathbb Z/b`$. Repeating each basis element $`n_i-1`$ times gives $`\Delta\ge0`$. We use $`D^*(0)=D(0)=1`$ for the trivial group.

**Theorem 1.** Choose $`[G]`$ uniformly from the isomorphism classes of nontrivial finite abelian groups of order at most $`X`$. Then $`\Delta(G)`$ converges in total variation to a computable probability law on $`\mathbb Z_{\ge0}`$. For every $`\varepsilon>0`$ the error is

```math
O_\varepsilon\big((\log X)^{-2+\varepsilon}\big).
```

The law has unbounded support and all its moments of nonnegative order below one are finite. The moments of the finite distributions converge in that range.

[Han and Zhang, §4](https://arxiv.org/pdf/2610.15102#page=11) prove tightness and positive lower density above every fixed threshold in this counting model. The input for convergence is a structural assertion for **each** fixed small summand. The fixed-summand argument uses elementary block exchanges, an estimate of Olson and integral linear algebra. The [counting supplement](count.md) gives an exact eventual formula for the numbers of long ordered zero-sum-free tuples. The [finite checks](check.py) exercise the reductions and counts.

## 1. The fixed summand theorem

Fix any finite abelian group $`T`$ of order $`t`$ and exponent $`m`$ (both one for the trivial group). Let $`e`$ be any multiple of $`m`$ and write

```math
G_e=C_e\oplus T,\qquad R=mt,\qquad L=10mR.
```

Then $`D^*(G_e)=e+D^*(T)-1`$.

**Theorem 2.** The following statements hold.

1. If $`e\ge10L`$ and $`e'\mid e`$ with $`m\mid e'`$ and $`e'>L`$, then
   $`D(G_e)-e\le D(G_{e'})-e'`$.
2. There are effectively computable $`E,Q`$ and a table $`F_T`$ on the divisors of $`Q`$, nonincreasing under divisibility, with

```math
\Delta(G_e)=F_T(\gcd(e,Q))\qquad (e\ge E,\ m\mid e).
\tag{1}
```

One may take $`B=(D_0+1)! (3L^2)^{D_0+1}`$ with $`D_0=\lceil3\sqrt t\rceil`$, $`E=\max(10L,B+1)`$ and $`Q=\operatorname{lcm}(1,\ldots,B)`$. Only divisors that can occur in (1) matter. In particular, whether $`D=D^*`$ holds for **all** multiples of the exponent with a given $`T`$ can be decided in finite time. These bounds are intended for decidability.

[Bhowmik, Halupczok and Schlage-Puchta, Theorem 1](https://arxiv.org/pdf/0711.1262#page=2) proved a finite decision and eventual gcd theorem for $`C_k^\ell\oplus C_n`$ with $`\gcd(k,n)=1`$, equivalently $`T=C_k^{\ell-1}`$ and $`e=kn`$ in this coprime range. We allow arbitrary invariant factors of $`T`$ and arbitrary common factors of $`m`$ and $`e/m`$. The direct reduction in part 1 also gives an explicit range for transfer to a smaller exponent.

## 2. Almost the entire tuple can be replaced by one element

All the arguments in this section are for $`e\ge10L`$. Write $`q=e/m\ge100R`$. In any zero-sum-free tuple over $`G_e`$, group entries in each class of $`G_e/mG_e`$ into disjoint blocks of $`m`$, with fewer than $`m`$ unused entries in each class. There are $`R`$ classes, and the block sums form a zero-sum-free tuple in $`mG_e\simeq C_q`$. Thus there are at most $`q-1`$ blocks by distinct partial sums, and the original length is less than $`e+mR`$.

**Lemma 3.** For a zero-sum-free tuple of length $`e+k`$ with $`|k|\le mR`$, all but at most $`8mR`$ entries have the same value under multiplication by $`m`$. That common value generates $`mG_e`$.

*Proof.* The number $`b`$ of blocks is at least $`q-2R`$. Put $`K=2R`$. In any ordering of the blocks the $`b+1`$ partial sums including zero are distinct. If there are $`j`$ disjoint pairs of different block sums, put each pair consecutively in the ordering. Swapping the two entries of any one pair gives a new value for the intermediate partial sum, outside the original list. All $`j`$ new values are distinct since all swaps can be made simultaneously. Hence $`j\le q-b-1<K`$.

In a maximal matching of unequal pairs all unmatched terms agree, so one value $`c`$ occurs at least $`b-2K`$ times. In fact all but at most $`K`$ terms equal $`c`$ since the minority can be paired with equally many majority terms. Its order exceeds $`q/2`$, hence is $`q`$. This applies to every grouping.

Consider the blocks with sum $`c`$. Within each class of $`G_e/mG_e`$, match disjoint pairs of these blocks whenever two entries, one from each block, are different. If at least $`K`$ pairs could be matched in total, interchange such two entries in each of $`K`$ pairs. Both sums in each pair change, and the blocks are still within their classes. More than half the sums still equal $`c`$, but now at least $`2K`$ sums differ, impossible by the preceding argument applied anew.

Discard the unused entries, the blocks with other sums, both members of each pair in a maximal matching, and any lone remaining block of its class. This discards at most $`m(R+K+2K+R)=8mR`$ entries. In any class with two or more remaining blocks all their entries are identical, by maximality. Each such entry $`x`$ has $`mx=c`$. $`\square`$

**Lemma 4.** If such a tuple exists, there is one of the same length in which a single element $`w`$ of order $`e`$ occurs in all but at most $`L`$ positions.

*Proof.* The fiber $`mx=c`$ has $`R`$ elements. By Lemma 3 one value $`w`$ on it occurs at least $`m`$ times. Whenever another value $`x`$ in that fiber occurs at least $`m`$ times, replace $`m`$ copies of $`x`$ by $`m`$ copies of $`w`$. Any zero sum in the new tuple could be realized before the replacement. If it uses fewer than $`m`$ copies of $`w`$ they were already available. Otherwise use the original $`m`$ copies of $`x`$ in place of $`m`$ of the selected copies of $`w`$, since $`mx=mw`$. The other copies needed are all available. This also preserves nonemptiness.

After all replacements at most $`8mR+R(m-1)<L`$ entries differ from $`w`$. Its multiplicity exceeds $`e/2`$, so its order, a divisor of $`e`$, must be $`e`$. $`\square`$

Any element of order $`e`$ admits coordinates $`(1,0)`$ in $`C_e\oplus T`$. Indeed in each primary part it has a unit coordinate on a largest cyclic factor. Use that coordinate for a surjection onto the largest cyclic factor taking the element to one. Combining these maps gives a retraction onto its cyclic group, and the complement is isomorphic to $`T`$ by cancellation of invariant factors.

## 3. Finite systems with small right sides

For $`0\le a\le mR`$ test $`D(G_e)-e\ge a`$, equivalently existence at length $`e+a-1`$. By Lemma 4 we may seek $`e+a-1-r`$ copies of $`(1,0)`$ and $`r\le L`$ further terms $`(x_i,y_i)\in C_e\oplus T`$. Necessarily $`r\ge a`$ since there are at most $`e-1`$ copies in the first group.

For fixed $`a\le r\le L`$ and $`y\in T^r`$ form the zero-one matrix $`A_y`$ with one row for every nonempty subset of the $`r`$ positions summing to zero in $`T`$, using the indicator vector of that subset. The necessary and sufficient condition is

```math
A_y x\equiv s\pmod e
  \quad\text{for some integral column }s
\text{ with }1\le s_i\le r-a.
\tag{2}
```

Indeed a subset on a row can be completed to zero by the available copies of $`(1,0)`$ exactly when its first coordinate is zero or lies between $`r-a+1`$ and $`e-1`$. No nonempty sum of those copies alone vanishes. A matrix with no rows imposes no conditions, including when $`r=a`$.

A solution reduces modulo $`e'`$ in part 1 of Theorem 2. All the required representatives remain in $`[1,r-a]`$ because $`e'>L`$, and $`e'+a-1-r\ge0`$. This gives the claimed transfer.

### Reducing the number of variables

We can keep the number of variables as low as $`D_0=\lceil 3\sqrt t\rceil`$. Work with a fixed right side $`s`$ in (2), regardless of whether the system is soluble. First group positions with the same $`y_i`$.

* If any row selects some but not all positions of the group, every pair can be separated by such a row by permuting those positions. Subtract the row obtained by exchanging the pair. Relative to one fixed representative variable, every other variable in that group is given by adding an explicit integer of magnitude at most $`L`$ modulo $`e`$. Substitute these expressions into **all** original rows, retaining every consistency test. This gives an equivalent system.
* If no row separates the group, replace all variables in it by a single variable for their sum, which may be prescribed freely. This includes singletons.

Let $`A`$ be the set of distinct $`y_i`$, and choose an inclusion-maximal zero-sum-free subset $`J\subseteq A`$. The classical bound of [Olson on nonempty subset sums](https://chaol.org/math/pdfs/Sums_of_sets_of_abelian_group_elements.pdf#page=2) gives $`|J|^2/9\le t`$. For each $`y\in A\setminus J`$ some subset of $`J`$ sums to $`-y`$. Use the row consisting of one fixed representative for $`y`$ and one fixed representative for each member of this subset. Every repeated group it touches must be separable, so this row actually expresses the representative variable at $`y`$ in terms of those from $`J`$ only. Its right side is an original entry of $`s`$. This includes $`y=0`$ with the empty subset of $`J`$.

Substitute all these expressions into all rows. At most $`D_0`$ variables remain. Each original column now contributes at most one in magnitude to any given coefficient and at most $`2L`$ in constant terms. Thus the reduced matrix and right side have entries bounded in magnitude by $`3L^2`$. All operations preserve solvability for every modulus.

For part 2 of Theorem 2 take $`e>B`$. If a reduced system is soluble modulo $`e`$, it is consistent over the rationals. Otherwise some augmented minor of size one more than the rank of the reduced matrix would be nonzero and divisible by $`e`$. Its magnitude is at most $`B`$ by permutation expansion. The same bound applies to all minors of the reduced matrix.

For a rationally consistent system, Smith normal form gives positive diagonal factors $`b_i`$ and transformed right sides $`s'_i`$. The only tests are

```math
\gcd(b_i,e)\mid s'_i.
```

The product of the diagonal factors divides every nonzero minor of full rank, so each is at most $`B`$. Thus each test uses only $`\gcd(e,Q)`$ and becomes weakly harder as this gcd increases under divisibility. Taking the finite union of the systems and then the largest achievable $`a`$ proves (1), after subtracting $`D^*(T)-1`$. The block bound at the start of §2 ensures this range of $`a`$ suffices. $`\square`$

## 4. Distribution across all finite abelian groups

Every nontrivial finite abelian group has a unique presentation up to isomorphism as $`C_e\oplus T`$ with $`m=\exp(T)`$ dividing $`e`$, by deleting the largest invariant factor. The trivial summand is allowed. In the following sums take one copy of each isomorphism class of finite abelian $`T`$, including zero. Define

```math
Z=\sum_{[T]}\frac1{tm},\qquad
\mathcal L=\frac1Z\sum_{[T]}\frac1{tm}
\operatorname{Law}\big(F_T(\gcd(mU_T,Q))\big),
  \qquad U_T\text{ uniform in }\{1,\ldots,Q\},
\tag{3}
```

where $`Q`$ is the modulus for that $`T`$. This is the asserted limit.

For $`0\le s<1`$ we have

```math
\sum_{[T]}\frac{t^s}{tm}
  =\prod_p\prod_{j\ge1}(1-p^{-1-(1-s)j})^{-1}<\infty. \tag{4}
```

Indeed in the partition of the primary exponents at $`p`$, write the lengths of its columns as the parts of the conjugate partition. A column of length $`j`$ costs $`p^{-1-(1-s)j}`$, and the columns can have arbitrary multiplicities. The double product converges by comparison with the sum over all integers at least two in place of primes. This comparison bounds the product effectively, for instance using the geometric series in $`j`$ and the integral test. Consequently the weight in (3) above $`t>Y`$ is $`O_s(Y^{-s})`$ for every $`s<1`$ with $`s\ge0`$, proving computability once a finite summand is computable.

Write $`A(X)`$ for the number of classes under consideration. For each $`T`$ the number of choices is $`\lfloor X/(tm)\rfloor`$ before omitting the trivial group once. At fixed $`T`$ these are the consecutive multiples $`e=m u`$, and the formula of Theorem 2 applies outside a fixed finite beginning. Thus $`A(X)/X\to Z`$ and the limit law is (3) by (4). In fact the convergence is in total variation by truncating to finitely many $`T`$. For moment convergence use the uniform bound $`\Delta(G_e)\le t-1`$ of [Han and Zhang, Lemma 4.4, from Bhowmik and Schlage-Puchta](https://arxiv.org/pdf/2610.15102#page=12). Then (4) gives uniformly small moment tails. By [Han and Zhang, Proposition 4.11](https://arxiv.org/pdf/2610.15102#page=17) every fixed upper tail has positive lower density, so $`\mathcal L`$ has unbounded support.

Here is a direct illustration of this support claim, also included in the finite checks. For each $`s\ge1`$ take $`T=C_2^{4s}`$ and $`e=2k`$ with $`k>s`$ odd. In each disjoint block of four binary coordinates choose seven vectors by reading
$`1,2,4,8,7,11,13`$ in binary. Every nonempty selection summing to zero has size four. Indeed the last three choices determine the first four, and each nonempty selection of those three requires respectively three, two or one more vectors according to its size. Give each of the seven terms first coordinate $`(k+1)/2`$. A nonempty subset of these $`7s`$ terms summing to zero in $`T`$ then contributes $`2j`$ modulo $`e`$ for some $`1\le j\le s`$. Adding $`e-2s-1`$ copies of $`(1,0)`$ yields a zero-sum-free tuple of length $`e+5s-1`$. Consequently $`\Delta(G_e)\ge s`$ on this positive-density family.

## 5. Comparing all the divisibilities at once

To get the rate, we estimate the distribution of the small-prime part of $`u`$ directly. Counting complete periods in $`Q`$ would lose a logarithm.

Fix $`0<\delta<1/5`$. For $`t\le Y=(\log X)^{2-5\delta}`$ we have $`L\le10Y^3`$ and $`\log B\ll\sqrt{Y}\log(2Y)`$. Thus, for large $`X`$,

```math
B\le \exp((\log X)^{1-2\delta}),\qquad
Z_0=\lfloor X/(tm)\rfloor\ge X^{9/10}.
```

For uniform $`u\in[1,Z_0]\cap\mathbb Z`$ let $`A`$ be the full part of $`u`$ supported on primes at most $`B`$. Compare this with $`A'`$ constructed from independent valuations with $`\Pr(v_p\ge j)=p^{-j}`$ for all $`j\ge0`$. Then $`\gcd(m A',Q)`$ has exactly the law used in (3) by the Chinese remainder theorem. We claim

```math
d_{\mathrm{TV}}(A,A')=O_{\delta,D}((\log X)^{-D})
  \quad\text{for every fixed }D>0. \tag{5}
```

Use $`\alpha=1/\log B`$. The moments $`\mathbb E A^\alpha,\mathbb E (A')^\alpha`$ are bounded by

```math
\prod_{p\le B}\frac{1-1/p}{1-p^{\alpha-1}}=O(1).
```

For the finite experiment expand $`p^{\alpha v_p}`$ as one plus a nonnegative sum of increments times indicators of divisibility by prime powers. Every joint divisibility probability is bounded above by its independent counterpart. For the product bound, take logarithms and use $`p^\alpha-1\ll\alpha\log p`$ and $`\sum_{p\le B}(\log p)/p\ll\log B`$, the latter following from the binomial coefficient bound on $`\sum_{p\le B}\log p`$ by dyadic summation. Thus the probabilities above $`X^{1/4}`$ are $`O(\exp(-(\log X)^{2\delta}/4))`$.

For each positive integer $`a\le X^{1/4}`$ supported on these primes, $`A=a`$ asks that $`a\mid u`$ and $`u/a`$ be prime to their product. Put $`J=\lceil(\log\log X)^2\rceil`$. Use the two consecutive inclusion-exclusion truncations of orders $`J-1,J`$. Replacing their counts by real volumes costs at most $`O((J+1) B^J/Z_0)`$ per $`a`$ by rounding. The corresponding real main term lies between the same alternating bounds for $`\Pr(A'=a)=a^{-1}\prod_{p\le B}(1-1/p)`$, with bracket of width at most

```math
\frac1a\frac{(\sum_{p\le B}1/p)^J}{J!}.
```

Here $`\sum_{p\le B}1/p=O(\log\log B)=O(\log\log X)`$ by partial summation from the same prime estimate. Summing the bracket costs over $`a`$ adds at most a factor $`1+\log X`$ to the factorial ratio. Since $`B^J=X^{o(1)}`$, the rounding costs also satisfy (5). This proves the claim.

For the unnormalized measures with mass $`A(X)/X`$ and $`Z`$ from §4, (5) costs $`O_{\delta,D}((\log X)^{-D})`$ after summing against the weights $`1/(tm)`$. Rounding the weights and omitting the ranges $`e<E`$ cost $`X^{-1+o(1)}`$ since there are $`O(Y^2)`$ small summands $`T`$ by (4) and $`\max E=X^{o(1)}`$ there. The two tails at $`t>Y`$ cost $`O_s(Y^{-s})`$. Normalization changes the bound by at most a constant factor. Take $`s`$ sufficiently close to one and $`\delta`$ sufficiently small. For a moment of fixed order $`u\in[0,1)`$, the same estimates with the additional weight $`t^u`$ give error $`O_{u,\varepsilon}((\log X)^{-2(1-u)+\varepsilon})`$, since the tail bound becomes $`O_s(Y^{u-s})`$ for $`u<s<1`$. This proves Theorem 1. $`\square`$

The distribution in (3) can be approximated to any prescribed total variation tolerance by finite computations. The moduli can be very large. This proof gives no short numerical table for that distribution.
