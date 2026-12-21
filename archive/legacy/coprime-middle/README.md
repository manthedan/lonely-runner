# Coprime sums near the middle third

**AI-assisted preprint for independent review, 16 December 2026.**
This paper addresses [Eberhard and Mellon, Problem 1.2 and Remark
5.5](https://arxiv.org/pdf/2410.06999#page=13). We prove the exact
ordinary maximum for cyclic orders coprime to six with the fourth
distinct prime divisor sufficiently large. The number of large
prime divisors and all multiplicities are unrestricted. We classify
the maximizers for sufficiently large orders in this range.
There are nonordinary maximizers associated with the prime seven.

An independent local theorem gives an explicit neighborhood of the
middle third where the same conclusion holds for arbitrarily many
small primes. We also prove a compact equality theorem for up to
three tested primes. The arguments use a short [rational
checker](check.py) and earlier results with their own checks.
There is no proof-assistant verification.

## 1. Results

Let $`G=\mathbf Z/n\mathbf Z`$ with $`n>1`$ and $`\gcd(n,6)=1`$. A set
$`A\subseteq G`$ is **coprime-sum-free** if it contains no
$`x,y,x+y`$ with $`\gcd(x,y,n)=1`$. Equal summands are allowed.
Write $`\lambda=1/l`$ for the least prime divisor $`l`$ of $`n`$
congruent to two modulo three, or zero if none. Put

```math
B(n)=\left\lfloor\frac{(1+\lambda)n}3\right\rfloor.
```

This is the ordinary sum-free maximum by
[Diananda and Yap](https://projecteuclid.org/journals/proceedings-of-the-japan-academy/volume-45/issue-1/Maximal-sum-free-sets-of-elements-of-finite-groups/10.3792/pja/1195520891.pdf).
See also the [short proof](../coprime-three/#examples-and-the-ordinary-bound).
For the ordinary classification in groups with all prime divisors
one modulo three see
[Balasubramanian, Prakash and Ramana](https://arxiv.org/abs/0711.4317).

**Theorem 1.** There is an absolute $`R`$ such that whenever at most
three distinct prime divisors of $`n`$ are below $`R`$, the maximum
coprime-sum-free size is $`B(n)`$. In this range, if also $`n\ge R`$,
all maximizers are exactly the sets listed in §2. The proof does
not give an effective $`R`$.

**Theorem 2.** Let $`\pi:G\to\mathbf Z/m`$ be any cyclic quotient
of order $`m>1`$. Write $`m=3k+\epsilon`$ with $`\epsilon=1,2`$ and
$`I_m=[k+1,m-k-1]`$, the residue classes in the open middle third.
If $`A`$ is coprime-sum-free and

```math
|\pi^{-1}(I_m)\setminus A|\le n/25,
```

then $`|A|\le B(n)`$, with equality possible only for sets in §2.
For $`\lambda=0`$ the hypothesis may be weakened to $`n/20`$
vacancies. This result has no condition on the fourth prime divisor
or on $`n`$ beyond coprimality to six.

For $`5\mid n`$ the bound and equality cases already follow from
[Theorem 1 at orders prime to six](../coprime-six/). The rest of
Theorem 2 is the [local theorem](local.md), an elementary argument
with moment estimates. It applies even when $`m`$ is bounded and
when its middle third gives a smaller example than the ordinary
maximum. In fact at $`\lambda>0`$ and $`5\nmid n`$ equality forces
$`m=l`$ and $`A=\pi^{-1}(I_l)`$ for the very same quotient.

**Theorem 3.** In compact metrizable abelian groups whose continuous
finite quotients are cyclic of orders coprime to six, allow only additive
triples lying inside one of at most three prescribed subgroups
of prime index and open in the group. The same condition imposed almost everywhere
suffices. Then the normalized Haar measure of the set is at most
$`(1+\lambda)/3`$, with $`\lambda`$ defined from the prime divisors
of all finite quotients. Up to null sets, equality requires
an ordinary extremizer in the quotient of order $`l`$ if
$`\lambda>0`$, and an inverse image of the middle third under
a surjective circle character otherwise.

The [compact proof](compact.md) extends the
[three-tested-prime theorem](../coprime-three/) and uses compact
Kneser theory including
[Griesmer, Theorem 1.3](https://arxiv.org/pdf/1112.6403#page=2).
One finite consequence is the exact classification in §2 for
$`\lambda>0`$ at all orders with at most three distinct prime
divisors, including arbitrary multiplicities.

We do not settle the general comparison at orders with four or
more small prime divisors.

## 2. The examples

The list is given up to multiplication by a unit modulo $`n`$.
Some presentations may represent the same orbit. Any cyclic
quotient of order $`m`$ may be normalized to reduction modulo $`m`$
by such a multiplication, since units lift by the Chinese remainder
theorem.

* If $`\lambda>0`$, take the inverse image of $`I_l`$ modulo $`l`$.
  This finishes the list in this case.
* Suppose $`\lambda=0`$, so $`n=3k+1`$. Start from $`I_n=[k+1,2k]`$.
  Optionally exchange $`2k`$ for $`k`$, and independently exchange
  $`k+1`$ for $`2k+1`$. These choices give the ordinary examples.
* Still with $`\lambda=0`$, suppose $`7\mid n`$ and $`n>7`$. In the
  following three further examples write $`P_j=\{k+1+j,2k-j\}`$
  and $`Q_b=\{k-b,2k+1+b\}`$. Take one of

```math
\begin{aligned}
  &(I_n\setminus P_0)\cup Q_2,\\
  &(I_n\setminus P_1)\cup Q_2,\\
  &(I_n\setminus(P_0\cup P_2))\cup Q_0\cup Q_2.
\end{aligned}
```

* Finally, if $`\lambda=0`$, $`n=7m`$, $`m>1`$ and $`7\nmid m`$,
  take all classes of $`I_m`$ modulo $`m`$, and adjoin the two
  multiples of seven whose residues modulo $`m`$ are the adjacent
  outside endpoints $`(m-1)/3,(2m+1)/3`$.

All these sets have size $`B(n)`$. The ordinary examples are
sum-free by adding intervals. For instance among classes
$`[k,2k+1]`$ modulo $`3k+1`$ a sum in this range can only be
$`2k,2k+1,k,k+1`$, and the specified choices exclude each relation.

For each of the three exchanges at seven the set is symmetric
under negation, so an additive triple gives three points summing
to zero. Write them as $`k+a,k+b,k+c`$ with offsets in
$`[-2,k+3]`$. Here $`n\ge49`$, and we may negate to arrange
$`a+b+c=1`$, since the only other possibility is $`n+1`$.
Each offset is at most five. Within $`[-2,5]`$ the three possible
offset sets in list order are

```math
\{-2,2,3,4,5\},\quad \{-2,1,3,4,5\},
  \quad \{-2,0,2,4,5\}.
```

In each case only $`-2,-2,5`$ sum to one. These give only
multiples of seven, and such triples do occur. For the final
quotient example the same computation modulo $`m`$, now with
offsets in $`[0,(m-1)/3+1]`$, gives $`0,0,1`$ up to reflection.
The two endpoint positions are multiples of seven and hence
so is the third member of the actual relation. Doubling one
of the added endpoints does give such a relation. These examples
are all coprime-sum-free.

## 3. A concentration statement

Let $`n\to\infty`$ through orders prime to six such that the fourth
distinct prime divisor tends to infinity, using $`+\infty`$ if
there are fewer than four. Assume $`A\subseteq G`$ satisfies

```math
\begin{aligned}
  |A|&\ge B(n)-o(n),\\
  \#\{(x,y):x,y,x+y\in A,\ \gcd(x,y,n)=1\}&=o(n^2).
\end{aligned}
```

We claim that $`|A|=B(n)+o(n)`$ and that for suitable quotients
$`\pi:G\to\mathbf Z/m`$ of order $`m>1`$,

```math
|A\triangle\pi^{-1}(I_m)|=o(n). \tag{1}
```

After any subsequence on which the bounded prime divisors are
fixed and the rest tend to infinity, we can use the following
choices. If some fixed prime is two modulo three, take $`m=l`$.
Otherwise the quotient orders can be chosen tending to infinity.
We prove the assertions by extracting further subsequences, which
suffices by contradiction.

Let $`S`$ be the set of fixed prime divisors, with $`|S|\le3`$,
and $`Q`$ their product. For each $`d\mid Q`$ put
$`f_d=1_{A\cap dG}`$. The density of triples primitive on $`S`$
is at most the coprime triple density plus
$`\sum_{p\mid n,\ p\notin S}1/p^2=o(1)`$. By inclusion-exclusion
this density is

```math
\sum_{d\mid Q}\mu(d)\,\mathbb E_{x,y}
f_d(x)f_d(y)f_d(x+y), \tag{2}
```

with the Möbius function $`\mu`$.

### 3.1. A compact limit

For each $`f_d`$ list all characters of $`G`$ in decreasing order
of the magnitude of their normalized Fourier coefficient,
breaking ties arbitrarily. Pad the lists after the final
character by trivial entries. Map $`G`$ to a countable product
of circles using all these coordinates and one additional
character $`x\mapsto x/Q\bmod1`$. Pass to a subsequence on which
each fixed finite integral combination of the coordinates is
eventually trivial or eventually nontrivial. By weak compactness
pass again so both uniform probability and its restriction to
$`A`$ have weak limits.

The first limit is Haar probability $`\nu`$ on a closed subgroup
$`K`$ of the product, the common kernel of the eventually trivial
combinations. Indeed it is supported on that subgroup and its
Fourier coefficients are one for such combinations and zero
otherwise. Equivalently, in each finite list the eventually
trivial combinations form a lattice. The Haar measure on its
annihilator has these coefficients by Smith normal form, and
the projections are consistent. The second limit is $`f\nu`$
with $`0\le f\le1`$. Restricted measures for $`f_d`$ converge to
the corresponding restrictions of $`f`$, since the coordinate of
reduction modulo $`Q`$ takes values in a fixed finite group, in
which the labels divisible by $`d`$ form a clopen set.

Every character of $`K`$ is represented by a finite integral
combination of the coordinates. Indeed such combinations span
a dense algebra of continuous functions by Stone–Weierstrass,
so orthogonality forces every character to occur. A finite
subgroup of characters of $`K`$ embeds into the dual of $`G`$
for all sufficiently large indices by taking representatives
and checking its finitely many equalities and inequalities.
Consequently every continuous finite quotient of $`K`$ is cyclic
with prime divisors in $`S`$. Conversely every prime in $`S`$ occurs,
by the additional coordinate modulo $`Q`$, whose exact order is
preserved. The parameter of Theorem 3 on $`K`$ is therefore the
limit $`\lambda_0`$ of $`\lambda`$.

### 3.2. Passing the triple counts to the limit

For each $`d`$ separately the coordinates within its list are
distinct characters on $`K`$, since any two fixed ranks are distinct
for all large $`n`$. The ordinary triple density in (2) is
the sum of the normalized Fourier coefficients times their
squared absolute values. The contribution beyond rank $`r`$ is at
most $`1/\sqrt r`$ by Parseval. Each fixed coefficient converges
by weak convergence. Every nonzero coefficient of the limiting
restriction of $`f`$ occurs in the list. Indeed its character is
a fixed integral combination whose coefficients at the finite
stages stay bounded away from zero. Thus it occurs at bounded
rank by Parseval, and coincides with one fixed listed coordinate
on a subsequence. Equality then holds on $`K`$. This proves that
each triple density converges to the corresponding triple
integral on $`K`$.

By (2) the integral restricted to primitive pairs on $`S`$ vanishes.
By nonnegativity the support set $`\{f>0\}`$ has almost no additive
triples primitive on $`S`$. Its measure is at least
$`\int f\,d\nu\ge(1+\lambda_0)/3`$. Theorem 3 forces equality,
so $`f`$ is the indicator of this set almost everywhere. This
also proves the density assertion.

### 3.3. Identifying the quotient

If $`\lambda_0>0`$, the extremizer is the inverse image from
the quotient of prime order $`l`$. Its set of residues is a unit
multiple of $`I_l`$. Indeed at size $`(l+1)/3`$, Cauchy–Davenport
gives exact equality in the sumset bound and Vosper's theorem
gives an arithmetic progression. The sum and its complement
have the same field mean, so the progression's mean equals
twice that mean, forcing it to be zero. This determines the
progression once its step is fixed. The quotient can be taken
from the coordinate modulo $`Q`$, followed by a unit rescaling.
The finitely many labels give (1) by weak convergence.

If $`\lambda_0=0`$, the character giving the middle third is
surjective onto the circle. Take its representing integral
combination at the finite stages. The resulting cyclic
quotient orders tend to infinity, since any bounded subsequence
would force a fixed multiple to vanish on $`K`$. The endpoints
of the middle third have measure zero in the circle. Weak
convergence for the two measures therefore gives (1) again.
This argument allows a quotient whose order has no fixed
relationship to a growing least prime divisor congruent to two modulo three.

## 4. Deducing Theorem 1

If the assertions failed for arbitrarily large candidate
thresholds $`R`$, choose a sequence of such failures. For the size
assertion we already know the answer at orders with at most
three distinct primes by the [three-prime theorem](../coprime-three/).
Thus any failures of the size assertion have $`n\ge R`$ as well.
We may assume $`n\to\infty`$ and that the fourth distinct prime
divisor tends to infinity. Take a maximizer violating the size
bound or the list, as appropriate. The examples in §2 guarantee
the density lower bound needed for §3. Now (1) gives the hypothesis
of Theorem 2 for all sufficiently large indices, contradicting
the assumed failure.

## Checking the computation

Run the following from this directory with Python 3.

    python3 -IB check.py

The checker uses exact integers and fractions without external
packages. It proves the bounds on the four distribution values,
the eighth moment and the exceptional mass in each of the two
prime ranges used in [the local theorem](local.md). It does not
verify the surrounding written proofs. The separate finite checks
for the compact argument are those of the
[three-tested-prime theorem](../coprime-three/).

### Optional search for missing maximizers

[small.py](small.py) independently tests the list for all 42 orders
$`n`$ from 5 through 127 coprime to six. It generates the §2
examples and all their unit multiples, removes duplicates and checks
the size and coprimality conditions directly. The remaining question
is sent to a SAT solver. A Boolean variable records membership of
each residue, a cardinality constraint requires at least the target
size and a clause excludes each forbidden triple. The search blocks
only the exact listed sets. When a candidate contains a unit it can
be scaled to contain one, so the solver imposes that implication too.

The run found 2,554 sets in total and no additional solutions. At
order 49, 84 of the 147 maximizers are ordinary sum-free and 63
have additive triples. At order 91 the corresponding counts are
144 and 114. These are counts of distinct sets, before passing to
equivalence under multiplication by units. This experiment plays
no role in the proof. It uses the optional Python package
`python-sat` with CaDiCaL 1.9.5 support. To reproduce in an
environment with that package, run `python3 -B small.py`.
