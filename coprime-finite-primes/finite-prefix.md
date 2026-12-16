# Stabilization on products of primes

All measures on finite groups are
normalized. For $`n>1`$ write $`M(n)`$ for the maximum cardinality of
a set $`A\subset\mathbf Z/n`$ with no $`x,y,x+y\in A`$ satisfying
$`\gcd(x,y,n)=1`$. We call these sets coprime-sum-free.

## 1. Statement

Fix any infinite collection of primes $`\mathcal P`$ above five, with
a fixed finite positive exponent $`a_p`$ at every prime. Write

```math
N(t)=\prod_{p\in\mathcal P,\ p\le t}p^{a_p}.
```

Assume that for all sufficiently large $`t`$ there is a squarefree
$`m\mid N(t)`$ with $`m\le t`$, every prime factor $`2\bmod3`$, and

```math
\prod_{p\mid m}\frac{2p}{p+1}\ge(\log t)^{25}.
\tag{1}
```

**Theorem.** There exists a finite $`t_0`$ such that for every
$`t\ge t_0`$, every maximizing set modulo $`N(t)`$ is the full inverse
image of a maximizing set modulo $`N(t_0)`$. In particular the ratios
$`M(N(t))/N(t)`$ are eventually constant.

This applies, for example, to all primes above five taken once
each, or excluding a finite list. Indeed by the prime number theorem
in arithmetic progressions there are $`\gg(\log t)^{1/2}/\log\log t`$ primes
congruent to two modulo three below $`(\log t)^{1/2}`$. Use any
$`\lceil50\log\log t\rceil`$ of these for (1) when $`t`$ is large.
The product is at most $`t`$, and each factor on the left exceeds
$`e^{1/2}`$.

Consequently for fixed exponents $`a_p`$ and a cofinite prime list,
the supremum of $`M(n)/n`$ over all $`n>1`$ with prime support and
exponents bounded by that list and those exponents is attained at
finite order. Any finite $`n`$ in the collection divides some $`N(t)`$,
and pullback preserves the condition. The argument makes no
assumption that the ordinary sum-free maximum is correct for any
of the base orders. It does not identify the eventual value.

The tools are the one-third multiplier law in
[multipliers.md](multipliers.md), the [rank lemma](../coprime-thirds/rank.md)
and the [quantitative unit gap](units/README.md). The augmentation argument in Section 5 is included in full. Every logarithm without a base is natural.

## 2. Concentration in successively larger quotients

Fix $`n=N(t)`$ with $`t`$ sufficiently large and let $`A`$ be a maximizer.
Write $`T=M(n)/n`$. There is a fixed $`\lambda>0`$ with
$`3T\ge1+\lambda`$. For instance use a fixed prime $`l\in\mathcal P`$
congruent to two modulo three and lift the interval
$`[(l+1)/3,(2l-1)/3]`$ modulo $`l`$, giving $`\lambda=1/l`$.
Pullback gives $`M(d)/d\le T`$ whenever $`d\mid n`$ and $`d>1`$.

Let $`d\mid n`$ be divisible by $`N(y)`$ for sufficiently large
$`y\le t`$, and let $`f`$ on $`D=\mathbf Z/d`$ count the densities
of $`A`$ in the fibers. A function $`h:D\to[0,1]`$ is feasible if the
three values on each primitive triple sum to at most one whenever
all three are positive. Put

```math
h=\left(\frac{yf-1}{y-1}\right)_+.
```

This is feasible. All primes of $`n/d`$ exceed $`y`$.
As in §4 of [the unit gap](units/README.md), use the rank lemma
with parameter $`y`$ on successive digits of the kernel. For primes
dividing $`d`$ as well, every quotient-primitive triple already
passes the prime test. On each further digit the output index is
translated by a fixed carry and there is no exception. Thus the
same rank argument applies without needing $`(d,n/d)=1`$.
Clearly $`0\le h\le f`$ and

```math
T-\mathbb E h\le 1/y. \tag{2}
```

Use the exact ternary rounding of §2 of the unit gap. Each
constituent of $`h`$ is

```math
1_X+\tfrac13 1_R
```

with $`X,R`$ disjoint and no primitive triple in $`X\cup R`$ meeting
$`X`$. The points assigned positive values in each constituent
form decreasing sets as the rounding parameter increases.

Apply the one-third multiplier on the quotient of order $`m`$ in (1),
conditioned to be nonzero. It samples an ordinary sum-free set and
each nonzero label has inclusion probability $`1/(3(1-\kappa))`$, with

```math
\kappa=\prod_{p\mid m}\frac{2}{p+1}.
```

Adjoining the sampled part of $`R`$ to $`X`$ is coprime-sum-free.
The zero label in this quotient has mass $`1/m`$. Hence if
$`r=\mu(R)`$ and $`b=\mu(X)+r/3`$,

```math
T\ge b+\frac{\kappa r-1/m}{3(1-\kappa)}.
```

In particular averaging over the rounding parameter gives

```math
\mathbb E r\le\frac{1/m+3/y}{\kappa}
  \le4(\log y)^{-25}. \tag{3}
```

We give a rounding detail to deal with isolated vertices that have
arbitrary original weights. At a point $`i`$ of original value $`h_i`$
the amount of time spent at $`1/3`$ before isolation is $`\tau_i`$,
possibly the full duration before disappearance. After isolation,
the rounding assigns ones for precisely $`h_i-\tau_i/3`$ time.
Whenever a point is isolated it remains so in the decreasing
supports, and it can be retained with value one through all remaining
time. More precisely, take the first isolation times **within the
active set** $`\{i:3h_i>t\}`$ as in §2 there. Retain forever every
point from its first isolation, leaving the nonisolated entries
unchanged. This is feasible because a triple meeting any retained
isolated point would already have been present at the earliest of the
three points' isolation times, a contradiction. For each resulting
ternary function the mean is at most $`T+1/(3d)`$ by one-third sampling
on $`D`$ itself. Thus the integral of the mass inserted by this
retention is at most $`1/y+1/(3d)`$ by (2). If the point ever became
isolated, then $`1-h_i=2\tau_i/3`$ plus its inserted time. Otherwise
$`h_i=\tau_i/3`$. As $`\mathbb E_i\tau_i=\mathbb E r`$, this proves

```math
\mathbb E_i\min(h_i,1-h_i)\ll(\log y)^{-25}.
```

Here $`d\ge m\ge(\log y)^{25}`$ by (1). By (2), writing
$`Y_d=\{i:f_i>1/2\}`$ and using the same letter for inverse images,
we obtain

```math
\mu(A\triangle Y_d)\ll(\log y)^{-25}. \tag{4}
```

All estimates are uniform in $`n,d`$ above these cutoffs.

## 3. A fixed quotient of the support

Choose a dyadic starting point $`y_0=2^h`$ large enough in terms
of the fixed list. For $`i\ge0`$ put $`y_i=2^iy_0`$, $`d_i=N(y_i)`$,
stopping once $`d_i=n`$ and shortening the last step if necessary.
Write $`Y_i=Y_{d_i}`$. For a fixed $`s\in A`$ consider

```math
b_i(s)=\mu\{x:\ x,x+s\in Y_i,\ \gcd(x,s,d_i)=1\}.
```

At the final step this is zero. Write
$`u_i=\prod_{p\mid d_i}(1-1/p)`$. Passing to the next level,
the new prime tests retain at least $`u_{i+1}/u_i`$ of the preceding
witnesses, by the Chinese remainder theorem. The change from $`Y_i`$
to $`Y_{i+1}`$ costs at most twice their symmetric difference. Thus

```math
\frac{b_i(s)}{u_i}\le
  \frac{b_{i+1}(s)}{u_{i+1}}+
  \frac{2\mu(Y_i\triangle Y_{i+1})}{u_{i+1}}.
```

We have $`u_{i+1}^{-1}\ll(1+\log y_{i+1})^3`$. One elementary proof
takes $`\sigma=1+1/\log y_{i+1}`$ and bounds the sum of reciprocals
of primes up to $`y_{i+1}`$ by
$`e\log(\sum_{k\ge1} k^{-\sigma})\le e\log(1+\log y_{i+1})`$.
The higher terms in $`-\log u_{i+1}`$ are bounded by a convergent
sum. By (4) and summing over $`i`$ we get

```math
b_0(s)\ll h^{-21}. \tag{5}
```

This estimate holds for every single $`s\in A`$, including very
sparse exceptional points.

We claim the projection of $`A`$ to order $`d_0`$ excludes zero.
By the unit gap at $`n`$ this may not be immediate if only the small
prime tests are considered. Instead, $`Y_0`$ is within $`O(h^{-25})`$
of $`A`$. The unit gap on $`d_0`$ applies to a feasible function on
that quotient. Use the clipped density function $`h_i`$ from §2 at
$`y_0`$, whose mean is at least $`T-1/y_0`$. Off the units its mean
contribution is at most $`T-c(1+h)^{-10}`$ by the unit gap, since
setting its values on units to zero preserves feasibility.
Consequently $`Y_0`$ contains units of mass $`\gg h^{-10}`$ by (4)
and (2). If $`s\in A`$ projected to zero, then all these units
would contribute to $`b_0(s)`$, contradicting (5).

Further, the unit labels in the projection of $`A`$ to $`d_0`$ have
no ordinary additive triple. For each such unit label $`a`$,
the overlap of $`Y_0`$ with $`Y_0+a`$ has density $`O(h^{-21})`$ by (5).
If $`a,b,a+b`$ were all such labels, the three sets

```math
Y_0,\quad Y_0+a,\quad Y_0-b
```

would have every pairwise overlap $`O(h^{-21})`$. Their densities
sum to at least $`1+\lambda-O(h^{-25})`$, a contradiction.

Both properties persist in every finer quotient. We can therefore
fix a finite divisor $`m_0`$ of all the later $`N(t)`$ with $`d_0\mid m_0`$
and $`m_0\equiv1\bmod3`$, using one extra prime congruent to two
modulo three if necessary.

## 4. A strict gain for the residual labels

There exists $`\delta>0`$ depending only on $`m_0`$ such that for
every divisor $`d`$ of $`n`$ divisible by $`m_0`$ and every $`R`$ supported
on the projection of $`A`$ in $`\mathbf Z/d`$, there is a
coprime-sum-free subset of $`R`$ of density at least
$`(1/3+\delta)\mu(R)`$.

To see this, give the projection of $`R`$ to order $`m_0`$ its
probability masses (the empty case being immediate). We show that
some subset of labels, containing no primitive triple on the primes
of $`m_0`$, carries strictly more than a third of this weight. The
labels of positive weight omit zero and among unit labels have no
additive triple. There are only finitely many possible support sets
inside this fixed quotient. For any allowed support set use the
compact simplex of probability weights, allowing some zero weights.
The maximum of the finitely many subset weights in question is
continuous. Thus strict improvement implies a uniform positive
improvement. Pulling the selected labels back to $`R`$ suffices.

Suppose first a unit label $`a`$ has positive weight. Every nonzero
label has inclusion probability $`1/3`$ under the multiplier law on
$`m_0`$. Take a unit multiplier sending $`a`$ to $`k=(m_0-1)/3`$.
This choice has positive probability. We can additionally include
$`a`$ in this outcome. Indeed in the normalized coordinates the chosen
labels lie in $`[k+1,2k]`$. The only extra triple made possible by
inserting $`k`$ is $`k+k=2k`$, excluded since $`a`$ and $`2a`$ cannot
both have positive weight. This gives the strict improvement.

Next assume no unit has positive weight and there is a label
whose mask of zero primes consists only of primes one modulo
three. Choose an inclusion-minimal such mask $`S`$. Remove from
$`m_0`$ the full prime powers at the primes in $`S`$, calling the
remaining order $`m`$. If $`m=1`$, every positive label has the same
nonempty mask and the whole set can be taken. Otherwise $`m\equiv1`$
modulo three. Any positive label projecting to zero modulo $`m`$
is isolated from primitive triples of positive labels. Indeed
the other two masks would have to be disjoint subsets of $`S`$,
both necessarily equal to $`S`$ by minimality. Adjoin all such
isolated labels to the one-third sample on $`m`$. Also, a specified
label of mask $`S`$ projects to a unit. For a unit multiplier sending
it to the adjacent outside endpoint, we can include this label as
well. The only possible new relation away from the isolated labels
needs two copies of the added endpoint. They share the primes
of the nonempty mask $`S`$ and so are harmless. Again this gives
strict improvement.

Finally, if every positive label has some prime two modulo three in
its mask, project onto the product of the prime powers in $`m_0`$
at these primes. Labels projecting to zero are isolated since
they share some prime with every positive label. All other labels
have sampling probability strictly above $`1/3`$ by conditioning
the multiplier on this quotient to be nonzero. This completes the
proof.

## 5. Removing the largest prime

Let $`p`$ be the largest prime factor of $`n`$ and $`d=n/p`$. We
may assume $`p`$ sufficiently large in terms of the fixed list, so
$`m_0\mid d`$. With $`a_i`$ the number of points of $`A`$ above $`i`$
modulo $`d`$, use $`f_i=a_i/p`$ and put

```math
X=\{i:a_i>(p+1)/2\},\qquad
S=\{i:1\le a_i\le(p+1)/2\},\qquad x=\mu(X),\quad s=\mu(S).
```

Then $`X`$ is coprime-sum-free and no primitive triple has two
positions in $`X`$ and the third in $`S`$. Indeed for any fixed
occupied point over the third position, the two other fibers have
at least $`p+3`$ points in total. They give at least three lifts of
the relation, of which at most one can fail the extra prime test
when $`p\nmid d`$. When $`p\mid d`$ there is no further test.
In particular $`x\le T`$.

Put $`h=((pf-1)/(p-1))_+`$, feasible by the rank lemma. Its exact
gap from $`f`$ is

```math
\Delta=T-\mathbb E h=\mathbb E(f-h)
  =(x+s-T)/(p-1)\le s/(p-1). \tag{6}
```

Indeed the nonempty fibers pay $`(1-f_i)/(p-1)`$, the empty pay
zero, and $`x\le T`$.

In the rounding of §2 every constituent is supported above $`m_0`$
on labels permitted in §4. Thus every residual set $`R`$ gives
$`T\ge b+\delta r`$ in the notation there. The retention of isolated
vertices from §2 is now also bounded by $`T`$, since the support
never leaves the original one. Therefore

```math
\mathbb E_i\min(h_i,1-h_i)\le (1+1/\delta)\Delta.
```

In particular, for a constant $`C`$ depending only on $`m_0`$,

```math
0\le T-x \le C\Delta\le Cs/(p-1). \tag{7}
```

To check the middle inequality, $`h_i>1/2`$ exactly on $`X`$, and
the total contribution of $`h_i`$ outside $`X`$ is bounded by
the preceding estimate.

For completeness, we give the augmentation estimate that rules out
$`s>0`$. By (7) we have $`3x\ge1+\lambda/2`$ for large $`p`$.
By the unit gap the mass $`\beta`$ of $`X`$ on units is at least
$`c(\log p)^{-10}`$, with an absolute $`c>0`$, using $`M(d)/d\le T`$.
Put $`L=1+\sum_{q\mid d}1/q\ll1+\log\log p`$, summing over primes.
For $`u\in S`$ write $`W(u)=\sum_{q\mid(u,d)}1/q`$ and set
$`\eta=\lambda/10`$. If at least half of $`S`$ has $`W(u)>\eta`$, some
prime divides at least $`\eta|S|/(2L)`$ elements of $`S`$. They can
all be adjoined at once, since two of them cannot participate in
a primitive triple.

Otherwise for each $`u`$ with $`W(u)\le\eta`$ take a common random
$`v\in\mathbf Z/d`$. We have

```math
\Pr_v[v+u,v-u\in X]\ge3x-1-2\eta\ge3\eta.
```

Indeed the overlaps of $`X`$ with $`X+u`$ and $`X-u`$ are at most
$`\eta`$ since a pair at that difference must be imprimitive.
The stated bound follows by inclusion-exclusion.

Independently color the primes dividing $`d`$ by the two signs,
uniformly and independently. Retain $`u`$ if both witnesses lie in
$`X`$ and every prime dividing $`v+u`$ has positive color and every
prime dividing $`v-u`$ has negative color, considering only primes
of $`d`$. The two lists of primes intersect with probability at most
$`\eta`$ since this requires a prime dividing both $`v`$ and $`u`$.
Their combined length has mean at most $`2L`$. Hence with probability
at least $`\eta`$ both witnesses lie in $`X`$, their lists are disjoint
and the total length is at most $`2L/\eta`$. The chance of passing
the color test conditional on these properties is at least
$`2^{-2L/\eta}`$. For retained $`u,w`$ their sum cannot belong to $`X`$,
because the witnesses $`v+u,v-w`$ in $`X`$ share no prime.

Finally keep only those $`u`$ with $`z+u`$ a unit in $`X`$, for a common
independent uniform $`z`$. Each survives with probability $`\beta`$.
No difference of two survivors belongs to $`X`$ by these unit
witnesses. Use §4 to select at least a third of the survivors with
no internal primitive triple. Adjoin this subset to $`X`$. All routes
to a primitive triple have been excluded. Thus in both cases

```math
T-x \ge c_\lambda s(\log p)^{-B_\lambda}
```

for constants $`c_\lambda,B_\lambda>0`$. This contradicts (7) for
large $`p`$ unless $`s=0`$.

Consequently $`x=T`$ and $`A`$ is the complete lift of $`X`$, a
maximizer modulo $`d`$. All steps apply again with one fewer prime
factor, including when the top prime power has been shortened.
More explicitly, (1) and (4) at earlier cutoffs are unchanged, and
at the final digit we use the full group directly. All constants
are independent of the shortened largest power. Thus we may
continue until the largest prime is below a fixed threshold.
This proves the theorem.

## 6. Uniform restriction on the largest prime, with arbitrary powers

This section removes the hypothesis that the exponents are fixed,
at the price of not bounding the surviving exponents. Keep the
same prime list satisfying (1), which depends only on the primes
available and not on their powers.

**Theorem.** There is a bound $`P_0`$ depending only on the prime
list with the following property. Given any $`t`$ and arbitrary
positive exponents at the primes through $`t`$, every maximizing set
modulo $`\prod_{p\in\mathcal P,\ p\le t}p^{a_p}`$ is a complete inverse
image from

```math
\prod_{p\in\mathcal P,\ p\le\min(t,P_0)}
p^{a_p}.
```

Consequently the supremum of $`M(n)/n`$ over all $`n>1`$ supported
on this prime list is unchanged on restricting to a fixed finite
subset of the primes. In particular this applies to *all* orders
prime to 30 at once. The bound on the prime support is ineffective.

We show it is impossible to have a sequence of maximizing sets
failing to factor through removal of one copy of the largest prime,
when these primes tend to infinity. The full result follows by
iteration as before, since after removing a single copy one has
the same class of orders until all the powers of that prime are
gone, and then the preceding prefix. The assertion for arbitrary
subsets of the prime list follows by pulling back to an order
supported on a whole prefix.

The only problem in §§2–5 with varying powers is that the
quotient $`m_0`$ found in §3 may grow along a sequence, putting
the gain $`\delta`$ in §4 at risk. We show how to obtain a fixed
$`m_0`$ using compactness.

### 6.1. A profinite approximation lemma

Take a sequence of such orders $`n_j`$ with largest prime tending to
infinity. Let $`A_j`$ be maximizing sets. Restrict to a subsequence
with $`T_j=M(n_j)/n_j\to T_\infty`$. We claim that on a further
subsequence, for every $`\epsilon>0`$ the $`A_j`$ can be approximated in
symmetric difference density to within $`\epsilon`$ by inverse images
from a **fixed finite cyclic quotient** for all sufficiently large $`j`$.

Construct the Fourier compact limit $`K`$ as in
[uniform primitive removal](primitive-removal.md), including
the fixed prime labels and the Fourier lists for restrictions to
multiples of each finite squarefree product of primes on our list.
Thus $`K`$ is compact metrizable abelian, each continuous finite
quotient cyclic, and the prime labels on it are precisely those
in $`\mathcal P`$. Fixed finite quotient characters and their
relations are realized at all sufficiently late finite stages.
The limiting measure for the sets has a density $`0\le f\le1`$
of integral $`T_\infty`$, and its positive support $`A`$ has almost
no additive triple primitive on the entire list. Indeed the
triple integral using just the primes through $`L`$ is bounded by
$`\sum_{p>L}p^{-2}`$ by the same Fourier passage and union bound.

Write $`C`$ for the connected component of zero in $`K`$ and $`F=K/C`$
for its profinite quotient. All prime tests factor through $`F`$.
A measurable subset $`B`$ of $`F`$ with almost no primitive triple
satisfies

```math
\mu_F(B)\le T_\infty. \tag{8}
```

To see this approximate it in symmetric difference by clopen
sets, hence inverse images from finite cyclic quotients. Transfer
these sets to the finite stages. At each fixed finite collection
of prime tests, the triple density for the transferred sets is
exactly the one in $`F`$ once all the fixed quotient relations
hold. The density for $`B`$ at tests through $`L`$ is at most
$`\sum_{p>L}p^{-2}`$, so that for a clopen approximation with error
$`\epsilon`$ we have the same bound plus $`3\epsilon`$. Letting
$`L`$ increase and $`\epsilon`$ decrease sufficiently slowly gives
transferred sets with density tending to $`\mu_F(B)`$ and
$`o(n_j^2)`$ primitive triples in the original groups. Uniform
primitive removal proves (8).

Let $`h(x)`$ be the density of $`A`$ in the fiber over $`x\in F`$.
It is feasible for almost all primitive triples of $`F`$. Indeed
Haar disintegration and the zero triple integral give almost
no signed solutions in the three corresponding fibers in $`C`$
at almost every such pair, with a fixed translation in the sum
condition. If $`C`$ is trivial the assertion is immediate. Otherwise,
when all three densities are positive, the connected Kneser
inequality bounds their sum by one. To pass from almost no
solutions to exact avoidance for the three sets in $`C`$, discard
null sets by the translated neighborhood argument in the
[removal lemma](primitive-removal.md) with no prime tests. More
explicitly, retain points of the first set with zero overlap
between the translate of the second and the third set. Retain
points in the last two sets having density one along a common
sequence of shrinking neighborhoods. A surviving solution would
force a positive overlap. Apply the [connected Kneser inequality](https://arxiv.org/pdf/1112.6403#page=1)
to compact subsets approximating the cleaned sets in measure.
This works separately for every typical fixed triple.

We show $`h`$ is an indicator. Here is a direct measurable form of
the retention rounding of §2. At $`x\in F`$ let $`u(x)`$ be the
maximum over its three possible roles of the essential supremum
of $`\min(3h(y),3h(z))`$ over the remaining positions in a primitive
triple. Use Haar in either remaining position and zero when the
domain is null. This is measurable by using rational threshold
tests and Fubini. Almost everywhere with $`h(x)>0`$,

```math
u(x)\le\tfrac32(1-h(x))
```

by feasibility. Put $`\tau(x)=\min(1,3h(x),u(x))`$.
At times $`0\le s<\tau(x)`$ assign value $`1/3`$.
At $`\tau(x)\le s<1`$ assign one if $`\tau(x)<3h(x)`$, and otherwise
zero. The time mean dominates $`h(x)`$, since an entry that becomes
one has mean $`1-2\tau(x)/3`$.

At each time the positive labels lie in $`\{3h>s\}`$ except for
retained ones. Almost no primitive triple of positive entries
can meet a one. In such a triple take the earliest time at which
one of the three became one. At that time all three original
values multiplied by three were strictly above the time, which
contradicts the defining essential supremum for the earliest
retained position. The simultaneous essential-supremum comparisons
for a.e. triple hold by Fubini in each of the three parameterizations.

Thus at any time the one set can be enlarged by the intersection
of the $`1/3`$ set with any ordinary sum-free set. Apply (8) to
these sets, using the quotient of order $`m`$ in (1) and the same
conditioned one-third multiplier as before. Writing $`r_s`$ for
the measure of the $`1/3`$ set and $`b_s`$ for the mean of the
ternary function, we have

```math
T_\infty\ge b_s+\frac{\kappa r_s-1/m}{3(1-\kappa)}.
```

Yet $`\int_0^1 b_s\,ds\ge\int h\ge\int f=T_\infty`$.
Hence $`\int_0^1r_s\,ds\le1/(m\kappa)`$, tending to zero by (1).
Thus $`\tau=0`$ almost everywhere. The retained mean is now
$`1_{\{h>0\}}`$ and has integral at most $`T_\infty`$. All inequalities
are equalities, so $`f`$ is exactly the lift of an indicator on $`F`$
up to null sets. Approximate this indicator by clopen sets and use
weak convergence on their fixed quotient coordinates. This proves
the approximation claim.

### 6.2. Bounded order in §3

Choose the starting exponent $`h`$ of §3 large but fixed.
The dyadic estimates there hold unchanged for each member of
the sequence with varying exponents and give $`Y_0`$ on a quotient
of order $`d_0`$ that may now depend on the member. By §6.1 we also
have a set $`B`$ on a quotient of bounded order $`b`$ with
$`\mu(A_j\triangle B)\le h^{-25}`$. There is a set $`Z`$ on the
quotient of order $`\gcd(b,d_0)`$ differing from $`Y_0`$ in density
$`O(h^{-25})`$. Indeed the two quotient coordinates are independent
conditional on their common residue. Use the majority value of
$`B`$ in that residue. For each value of the $`d_0`$ coordinate
where this differs from $`Y_0`$, the chance of disagreement between
$`B`$ and $`Y_0`$ was at least half.

Enlarge this bounded quotient by including all the first
prime digits of $`d_0`$, taking their least common multiple with
$`\gcd(b,d_0)`$. Call its order $`e`$. The estimate (5) remains
valid with $`Z`$ in place of $`Y_0`$ up to an extra $`O(h^{-25})`$.
All primitivity tests in $`b_0(s)`$ already factor through $`e`$.
Thus $`Z`$ still contains units of mass $`\gg h^{-10}`$ for these
tests. The same proof as in §3 now excludes zero and unit-only
triples in the projection of $`A_j`$ to $`e`$. The orders $`e`$ are
bounded, so we may pass to a fixed $`e`$ and add the same extra
prime if necessary to make $`m_0\equiv1\bmod3`$.

The uniform gain of §4 and the contradiction of §5 now apply
to this sequence with a fixed $`m_0`$. This proves the theorem.
