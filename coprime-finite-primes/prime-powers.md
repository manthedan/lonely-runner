# Geometric convergence along prime powers

**AI-assisted preprint for independent review, 16 December 2026.** This is a written argument. There is no formal verification.

Let $`M(n)`$ be the largest size of a subset of $`\mathbf Z/n`$ avoiding $`x,y,x+y`$ with $`\gcd(x,y,n)=1`$. The [finite-prime theorem](README.md) reduces the supremum of the density for orders coprime to 30 to a fixed finite list of primes. Here we bound the cost of truncating their exponents.

**Corollary.** Write $`T_*=\sup_{n>1,\ (n,30)=1} M(n)/n`$. There are a squarefree $`r>1`$ coprime to 30 and a constant $`0<\rho<1`$ such that

```math
0\le T_*-\frac{M(r^a)}{r^a}=O(\rho^a)
  \qquad (a\to\infty).
```

The same holds for the analogous supremum after excluding an additional fixed finite set of primes above five. The constants and the prime list are ineffective. A [subsequent proof](../coprime-eleven/) gives $`T_*=4/11`$ at order eleven. Geometric convergence here also applies after excluding eleven.

The proof uses an extremal set in a product of $`p`$-adic groups. Every time a quotient leaves a substantial part of its membership undecided, a bounded further refinement determines a fixed fraction of that uncertainty. Section 3 proves the rate. Sections 4–7 study exact descent and the boundary of the extremal set.

## 1. Setup

Use a nonempty finite list $`B`$ of primes above five, and a procyclic group
$`G`$ formed from one finite cyclic $`p`$-group or one copy of
$`\mathbf Z_p`$ at each of these primes. All factors are nontrivial.
For $`d`$ a finite quotient order divisible by $`r=\prod_{p\in B}p`$
write $`D_d=\mathbf Z/d`$ with normalized measures and use the same
letter for a subset of $`D_d`$ and its inverse image. Call an additive
triple primitive if no prime of $`B`$ divides both inputs, a condition
determined at level $`r`$. Take $`T>1/3`$ to be an upper bound on
$`M(d)/d`$ at all finite quotients of $`G`$. Here $`M(d)`$ is the largest
size of a subset without primitive triples. Suppose that a measurable
$`A\subset G`$ has measure $`T`$ and almost no primitive triples, meaning that the set of input pairs giving such a triple has product measure zero.
Assume also that $`G`$ admits a cofinal chain of quotients with
$`d\equiv1\bmod3`$. This last condition may be achieved by adjoining
cyclic factors at one or two extra primes congruent to two modulo
three, or extending a finite exponent, provided the new quotient
bounds $`M(d)/d\le T`$ are known. If a prime congruent to two modulo
three has infinite exponent in $`G`$, simply increase its exponent
by one on any given quotient of order two modulo three. Otherwise
it suffices that the order of the product of all finite factors
be one modulo three.

This setup includes an extremizer for the corollary. By [the finite-prime theorem](finite-prefix.md), the reduction to a finite prime list is uniform in the exponents. Indeed the
supremum $`T>1/3`$ over one of those prime lists is approached along
a subsequence by maximizers at full prefixes, taking arbitrarily
large powers on every fixed prime. All those maximizers descend
to the common finite set of primes $`B`$ by that theorem. The
approximation in §6.1 of that proof, taking the conditional majority on the
intersection of the approximating quotient with these factors as
in §6.2 of that proof, gives convergence in measure to an indicator on
$`G=\prod_{p\in B}\mathbf Z_p`$ after passing to a subsequence.
For clarity, choose the approximations in symmetric difference
within $`2^{-j}`$ for every $`j`$, each valid for all sufficiently
late members, passing to subsequences and diagonalizing. All
members live on $`G`$ by pullback. The resulting sequence is
Cauchy in symmetric difference. Every finite member has almost
no primitive triples for the tests in $`B`$, since it is an
independent set on the denominator retaining all the powers
in $`B`$, and the integral passes to the limit. Enlarge $`B`$ if necessary to include a prime $`\ell`$ congruent to two modulo three from the permitted list. The ordinary middle third at that prime gives $`T\ge (1+1/\ell)/3>1/3`$. Take $`r`$ to be the product of the resulting primes. For this application $`T`$ is the supremum over the permitted orders.

## 2. Supports

Write $`f_d`$ for the conditional density of $`A`$ on $`D_d`$.
In this note a sufficiently fine level means any quotient refining a fixed finite level. Suppress the subscript $`d`$ where clear.
Put

```math
W=\{f>0\},\quad X=\{f>1/2\},\quad S=W\setminus X,
  \qquad V=\int\min(f,1-f),\quad E=\int f(1-f).
```

On every primitive triple in $`W`$ the densities on any two
positions sum to at most one. To see this choose a typical point
of $`A`$ in the third position and use disjointness up to measure
zero after translation or reflection within the kernel. This
argument counts repeated positions with multiplicity. Thus $`X`$ is independent, meaning that it contains no primitive triple. No primitive triple in $`X\cup S`$ has two positions in $`X`$.

By martingale convergence $`V`$ tends to zero as the quotient is
refined, and $`\mu(A\triangle X)=V`$. For every sufficiently fine
quotient [the unit gap](units/) gives a fixed positive lower bound on the
mass of units in $`X`$. Indeed the primes are fixed and
$`\mu(X)\ge T-V`$. Since also $`3\mu(X)-1`$ is bounded below, the
augmentation in §5 of [the finite-prime proof](finite-prefix.md)
gives a constant $`C`$ independent of this quotient such that

```math
\mu(W)-T\le\mu(S)\le C(T-\mu(X))\le CV. \tag{1}
```

For the last one-third sampling there, zero is absent from
$`W`$ since $`X`$ contains a unit. Thus the elementary multiplier
estimate alone suffices, without a prior strict gain. In particular
$`A`$ equals its topological support up to a null set. In fact
the latter is the intersection of these decreasing clopen
supports $`W`$, and (1) gives convergence of their measures to $`T`$.

There is a fixed level $`m\equiv1\bmod3`$ on which $`W`$ excludes
zero and the unit part of $`W`$ has no additive triple. For a unit
$`u\in W`$ the sets $`X,X+u`$ are disjoint by the pair constraints.
Consequently for $`u,v,u+v`$ units in $`W`$ the three sets
$`X,X+u,X-v`$ would be pairwise disjoint, impossible for
$`\mu(X)>1/3`$. Fix a sufficiently fine such $`m`$. By §4 of [the finite-prime proof](finite-prefix.md) there
is a $`\delta>0`$ such that any $`R\subset W`$ on any refinement
of $`m`$ has an independent subset of measure at least
$`(1/3+\delta)\mu(R)`$.

Consequently any $`0\le h\le1`$ supported on $`W`$ satisfying the
density-sum bound one on every all-positive primitive triple
obeys

```math
\int\min(h,1-h)\le(1+1/\delta)(T-\int h). \tag{2}
```

Indeed use [ternary rounding](units/README.md#2-ternary-rounding-with-nested-supports) with the retention argument in §§2 and 5 of [the finite-prime proof](finite-prefix.md). Here the sum bound is required on triples where all three values of $`h`$ are positive. If the random constituent is $`1_I+1_R/3`$, its
mean plus $`\delta\mu(R)`$ is at most $`T`$, and retaining isolated
vertices forever still gives mean at most $`T`$. For each vertex
the minimum of its original value and its complement is bounded
by the time spent at $`1/3`$ plus the time inserted by retention.
This proves (2).

## 3. Geometric convergence

There are fixed constants $`L\in\mathbf N`$ and $`0<c<1`$ such that
for every sufficiently fine $`d`$ divisible by $`m`$, if $`d'`$ is
the largest divisor of $`Ld`$ available in $`G`$, then

```math
E_{d'}\le(1-c) E_d. \tag{3}
```

In particular $`E_d`$ and $`V_d`$ decay geometrically along the
successive levels obtained by increasing every unsaturated
exponent by one. For finite $`G`$ the constants are independent
of the exponents once $`B,T,m`$ and the initial small bound for
$`V_m`$ are prescribed. The constants can use a fixed positive
lower bound for $`T-1/3`$. Indeed $`\int\min(f_d,1-f_d)`$ is
nonincreasing under refinement by concavity.

For the proof let $`\epsilon>0`$ be small and mark all vertices
$`Z`$ in primitive triples in $`W`$ on which the three values of
$`f`$ sum to more than $`1+\epsilon`$. Each marked value is
strictly between $`\epsilon`$ and $`1-\epsilon`$ by the pair
constraints. On the unmarked vertices set

```math
h=\left(\frac{f-\epsilon/2}{1-\epsilon/2}\right)_+,
```

and put $`h=0`$ on the marked ones. Then $`h`$ satisfies (2).
The loss on each unmarked vertex of $`W`$ is at most
$`\epsilon(1-f)`$ for $`0<\epsilon\le1`$. Therefore

```math
T-\int h\le\mu(Z)+C\epsilon V_d
```

by (1). As the map $`t\mapsto\min(t,1-t)`$ is 1-Lipschitz,

```math
V_d\le(2+1/\delta)(\mu(Z)+C\epsilon V_d).
```

Fix $`\epsilon`$ small enough to absorb the last term. Then
$`\mu(Z)\ge c_1 V_d`$ for a fixed $`c_1>0`$.

Here is the period argument for a marked triple. In the kernel
of the projection to $`D_d`$, translate the three positive fibers
of $`A`$ so that the forbidden relation has the form $`a+b=c`$.
Write them as $`A_1,A_2,A_3`$, of relative measures $`t_1,t_2,t_3`$.
They have almost no solutions. Replace each by the set of
its density points using a nested sequence of open subgroups
of the kernel. There are now no exact solutions, since a
solution through density points would give positive solution
density in small cosets. These density-point sets are Borel
and have the original measures. Approximate the three density-point sets from within by increasing compact subsets with measures tending to $`t_i`$. For each sufficiently late stage the three measures sum to more than $`1+\epsilon`$. In a sufficiently fine common finite quotient, the images of the three compact sets still have no solution. Otherwise compactness would produce a solution in the kernel. The images have at least their original relative measures.

Apply [Kneser's theorem](https://www.sfu.ca/~mdevos/notes/misc/kneser.pdf) in this finite quotient to the sum of the first two images. Its stabilizer has index $`k<1/\epsilon`$, since the sum misses the third image and its measure is at least the sum of the first two measures less $`1/k`$. Passing to the quotient by the stabilizer preserves the absence of solutions. Pass to a fixed $`k`$ occurring infinitely often. The kernel is procyclic so its quotient of this index is unique up to isomorphism. Each positive-measure cell of an original fiber meets all its sufficiently late compact approximations. Hence the three supports on the quotient of order $`k`$ still have no solution.

Each of these three supports therefore omits at least one
of the $`k`$ classes. Take $`L=\operatorname{lcm}(1,\ldots,\lceil1/\epsilon\rceil)`$, enlarged if necessary to include all
the primes in $`B`$. For every marked vertex the conditional
law of $`f_{d'}`$ has mass at least $`\epsilon`$ at zero, while
its mean is at least $`\epsilon`$. The conditional variance
is thus at least $`\epsilon^3`$. By the variance identity

```math
E_d-E_{d'}=\int(f_{d'}-f_d)^2
  \ge\epsilon^3\mu(Z)\ge c_1\epsilon^3 E_d.
```

This proves (3), since $`E_d\le V_d\le2E_d`$.

To see the rate in the corollary, choose a fixed $`a_0`$ with $`m\mid r^{a_0}`$ and a fixed integer $`b`$ at least the largest exponent in $`L`$. The refinement in (3) from $`d=r^a`$ is contained in the refinement to $`r^{a+b}`$. Conditional variance therefore decreases by a factor at most $`1-c`$ every $`b`$ levels after $`a_0`$. At level $`d`$ the independent majority set $`X`$ gives

```math
0\le T-M(d)/d\le T-\mu(X)\le V_d\le2E_d.
```

This proves the corollary, for instance with $`\rho=(1-c)^{1/b}`$.

## 4. A sufficient criterion for exact descent

Write $`J_d=\{0<f_d<1\}`$. If every subset of $`J_d`$ contains an
independent subset comprising at least half its size, then
$`M(d)/d=T`$. In fact use a uniform threshold $`0<t<1/2`$ and
take

```math
I=\{f_d>1-t\},\quad R=\{t<f_d\le1-t\}.
```

The pair constraints exclude primitive triples in $`I\cup R`$
meeting $`I`$. Also $`R\subset J_d`$. Thus

```math
T\ge M(d)/d\ge\mu(I)+\tfrac12\mu(R).
```

Averaging, the right side is exactly $`\int f_d=T`$. If every
nonempty subset has an independent subset of strictly larger
than half its size, all fibers are full or empty.

For compact $`G`$ one may also verify this sufficient criterion
on the boundary. Let $`A`$ now be its compact support as in §2.
Suppose there is a finite level $`b`$ with the property that
the images of its boundary points can be fractionally colored
with two colors for the hypergraph of **actual** primitive
triples on that boundary. Precisely, there is a probability
distribution on subsets of those labels avoiding every edge
and including every such label with probability at least $`1/2`$.
Then the same criterion holds at all sufficiently fine $`d`$
divisible by $`b`$. Indeed any partial cells at arbitrarily fine
levels have all limit points in the boundary. Thus every label
of $`J_d`$ projects to a boundary label for all sufficiently fine
$`d`$, and any primitive triple in $`J_d`$ projects to an edge in
that fixed hypergraph. Otherwise by a compactness subsequence
the three cells would converge to an actual boundary triple
with the allegedly missing label pattern. Pull back the random
choice to $`J_d`$. This proves the criterion. In particular,
if the boundary has no actual primitive triple, $`A`$ is clopen.

## 5. Matching the partial cells

At every level $`d`$ there is a matching of

```math
H=\{1/2<f_d<1\}
  \quad\text{into}\quad
S=\{0<f_d\le1/2\}
```

in which the two entries of each matched pair lie in a primitive
triple of $`W`$.

First, the bound $`T`$ applies to any measurable subset of $`G`$ with
almost no primitive triple. Indeed the majority cells on a refining
sequence of finite quotients are independent by the pair constraints
and their total measure tends to the measure of the set.
For $`U\subset H`$, let $`\Gamma(U)`$ be its neighbors in $`S`$, using
adjacency in all-positive primitive triples. Fill all cells in $`U`$,
leaving $`A`$ unchanged elsewhere except for deleting $`\Gamma(U)`$.
This creates no primitive triples in positive measure. A projected
triple touching $`U`$ could not have a second high position by the
pair constraints. Thus both its other positions would have to be
in $`\Gamma(U)`$. By maximality

```math
\sum_{i\in U}(1-f_i)
  \le\sum_{j\in\Gamma(U)} f_j.
```

By weighted Hall, or the finite max-flow theorem, there exist
nonnegative numbers $`\lambda_{ij}`$ on the adjacent pairs whose
row sums are $`1-f_i`$ on $`H`$ and whose column sums are at most $`f_j`$
on $`S`$. On each edge $`f_j\le1-f_i`$. Dividing every row by $`1-f_i`$
therefore gives a fractional matching saturating $`H`$. Ordinary Hall
gives the claimed matching.

As a result, writing $`S_d=S`$ at level $`d`$,

```math
\mu(J_d)\le2\mu(S_d)\le2CV_d,\qquad
\int_{J_d}f_d\le\frac12\mu(J_d).
```

The second assertion follows by summing the pair bounds on the
matching and using $`f_j\le1/2`$ on the remaining labels.

Every cell meeting the boundary of the compact support of $`A`$ is
partial. Thus the boundary has measure zero, and (3) implies that
at levels increasing every infinite prime exponent by one each
time it meets a fraction $`O(\rho^a)`$ of all cells for some
$`\rho<1`$ at depth $`a`$. For example when the group is a product of
$`p`$-adic integers over $`B`$, with balls of depth $`a`$ taken to be
the cosets of $`r^a G`$ and radius $`r^{-a}`$, this gives upper box
dimension strictly below one for the boundary.

## 6. Stronger matching and a strict gap below one half

Let $`p=\min B`$, $`k=1/p`$, $`\theta=(1+k)/3`$. In §5 one may match
**every** $`i`$ with $`\theta<f_i<1`$ into a distinct $`j`$ with
$`0<f_j\le\theta`$, subject to

```math
f_j\le\min(1-f_i,(1-f_i+k)/2).
\tag{4}
```

Indeed every all-positive primitive triple has total density at
most $`1+k`$, by the same Kneser argument as §3. All nontrivial
quotients of the kernel have order at least $`p`$. Thus a triple
meeting $`i`$ contains another position $`j`$ as in (4), using the
smaller of the two remaining densities, and this density is
strictly less than $`\theta`$. Fill any subset of the indicated
high labels after deleting all their neighbors satisfying (4).
The weighted Hall argument of §5 applies verbatim with this
smaller neighborhood relation.

For all sufficiently fine $`d`$ there is a fixed $`\eta>0`$ such that

```math
\int_{J_d} f_d\le(1/2-\eta)\mu(J_d). \tag{5}
```

To prove it, return to the original matching $`H\to S`$ of §5.
There is a random subset $`S'\subset S`$ with each vertex included
with probability at least a constant $`\epsilon>0`$, such that
$`X\cup S'`$ is independent. The constants are uniform over
sufficiently fine levels. Here use the augmentation argument in
§5 of [the finite-prime proof](finite-prefix.md) in its pointwise form. With
probability one half pick a uniform prime of $`B`$ and keep all
members of $`S`$ divisible by that prime. This takes care of
every nonunit. With the remaining probability use the two
witnesses $`v\pm u`$ in $`X`$ for each unit $`u\in S`$ with a common
random $`v`$. The chance that both belong is at least $`3\mu(X)-1`$.
Their prime masks are disjoint, so the random prime-sign test
succeeds with conditional probability at least $`2^{-|B|}`$.
Use the further unit witness $`z+u\in X`$ with common independent
uniform $`z`$, at probability at least the positive lower bound on
the mass of units in $`X`$. The final one-third multiplier chooses
each nonzero remaining label with probability $`1/3`$. The sum and
difference exclusions are as in that note.

Now for $`U\subset H`$ we may fill $`U`$ while deleting only
$`\Gamma(U)\setminus S'`$ and leaving the rest unchanged. Any
new triple would project to a triple meeting $`U`$ whose other
two labels belong to $`S'`$, impossible. Taking expectations,

```math
\sum_{i\in U}(1-f_i)
  \le(1-\epsilon)\sum_{j\in\Gamma(U)} f_j.
```

The normalized flow $`\lambda_{ij}/(1-f_i)`$ in §5 can therefore
be taken to have column sums at most $`1-\epsilon`$. Summing the
pair bounds against this flow and using $`f_j\le1/2`$ on the
unused column weights,

```math
\int_{J_d} f_d\le\frac12\mu(J_d)-
  \epsilon\int_{S_d}(1/2-f_d).
```

At least half the partial labels have $`f_j\le\theta`$ by (4).
This proves (5) with $`\eta=\epsilon(1/2-\theta)/2`$.

In particular any nonempty partial region at these levels has
independence ratio at most $`1/2-\eta`$. The same holds for the
coarse hypergraph of actual boundary triples in §4, with weights
given by any weak limit of the normalized measures on the
partial regions. To see the latter assertion, fix a finite
coarse level and an independent label selection for that
hypergraph. Pull it back to all sufficiently fine partial regions
as in §4. Its relative size is bounded by (5), since full cells
remain independent of all partial ones in their positive
support. Pass to the weak limit on the fixed clopen labels.

## 7. A two-prime criterion for exact descent

Here is one way to use the strict deficit in (5). Suppose that for some $`L_0\subseteq B`$ of size at most two,

```math
\sum_{p\in B\setminus L_0}\mu(A\cap pG)<3T-1. \tag{6}
```

Then $`A`$ agrees up to null sets with a union of cells at a finite level. In particular $`M(d)/d=T`$ at that level. One sufficient numerical test is to replace each summand on the left by $`1/p`$.

**Proof.** For sufficiently fine $`d`$ condition (6) still holds with $`X`$ in place of $`A`$ and $`3\mu(X)-1`$ on the right, by convergence in measure. Suppose that $`u,v,u+v`$ is a primitive triple of $`W`$ with all three labels prime to the primes in $`L_0`$. Consider

```math
X,\quad X+u,\quad X-v.
```

The sum of their three pairwise intersection measures is at least $`3\mu(X)-1`$ by inclusion-exclusion. For a pair at difference $`w=u,v`$ or $`u+v`$, both endpoints in $`X`$ must be divisible by some common prime of $`B`$ dividing $`w`$. Indeed the two high densities and the positive density at $`w`$ exclude primitivity, as in Section 2. Thus the corresponding intersection has measure at most $`\sum_{p\mid w,\ p\in B}\mu(X\cap pD_d)`$. Primitivity of the original triple makes the three lists of primes disjoint. This contradicts (6).

Partition $`J_d`$ by whether the label is divisible by some prime of $`L_0`$. The labels avoiding these primes are independent by the preceding paragraph. The other labels are also independent since three pairwise disjoint nonempty subsets of $`L_0`$ are impossible. Hence at least half of $`J_d`$ is independent. Section 6 rules this out if $`J_d`$ is nonempty. This proves the claim.
